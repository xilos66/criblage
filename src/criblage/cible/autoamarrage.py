# -*- coding: utf-8 -*-
"""Contrôle d'auto-amarrage : ré-amarrer le ligand cristallin, mesurer le RMSD.

**Ce contrôle signale, il ne décide pas.** Un RMSD au-delà du seuil est écrit au
manifeste, affiché en console et porté au verdict ; il ne change pas le code
retour et n'arrête rien. Le motif est de discipline : un diagnostic qui
arrêterait `aces` ou `casp3` déciderait de leur sort au vu d'une mesure faite
sur elles, ce qui est un réglage sur cible d'évaluation (§10.1).

La distinction à tenir : le **verdict du diagnostic** n'est jamais bloquant,
mais l'**impossibilité de le rendre** l'est. Si Vina ne s'exécute pas, ou ne
produit aucune pose, le script n'a pas pu conclure et sort en code non nul —
ce n'est pas un diagnostic défavorable, c'est une absence de diagnostic.

Deux mesures de RMSD, dans cet ordre de préférence :

1. `obrms` (Open Babel), **corrigé de la symétrie** : un phényle retourné de
   180° est la même pose, un RMSD apparié par indice le compte pourtant comme un
   écart ;
2. à défaut, appariement par indice, légitime parce que Vina conserve l'ordre
   des atomes du PDBQT d'entrée, lequel décrit la pose cristalline elle-même.

Le repli est consigné (`symetrie_corrigee: false`) et ne se dissimule pas : il
**surestime** le RMSD, donc il peut déclencher l'alerte à tort, jamais la
masquer. Quand les deux mesures sont disponibles, les deux sont consignées.
"""

from __future__ import annotations

import math
import shutil
import subprocess
from pathlib import Path
from typing import Any, Sequence

from criblage.cible.boite import Atome, Boite
from criblage.cible.pdbqt import lire_atomes_pdbqt, poses_pdbqt
from criblage.erreurs import ErreurConfiguration, ErreurConformite

DECIMALES = 3


# --------------------------------------------------------------------------
# RMSD
# --------------------------------------------------------------------------

def rmsd_par_indice(reference: Sequence[Atome], pose: Sequence[Atome]) -> float:
    """RMSD sur atomes lourds, appariés par position dans le fichier.

    Refuse si l'appariement n'est pas établi : longueurs ou éléments divergents
    signifient que l'ordre des atomes n'a pas été conservé, auquel cas le RMSD
    calculé serait faux sans rien qui le signale.
    """
    lourds_ref = [a for a in reference if not a.est_hydrogene]
    lourds_pose = [a for a in pose if not a.est_hydrogene]

    if len(lourds_ref) != len(lourds_pose):
        raise ErreurConformite(
            f"appariement impossible : {len(lourds_ref)} atomes lourds à la pose "
            f"cristalline, {len(lourds_pose)} à la pose amarrée",
            remede="l'ordre des atomes du PDBQT n'a pas été conservé ; le RMSD "
                   "apparié par indice n'est plus légitime",
        )
    if not lourds_ref:
        raise ErreurConformite("aucun atome lourd : RMSD indéfini")

    divergents = [
        (i, a.element, b.element)
        for i, (a, b) in enumerate(zip(lourds_ref, lourds_pose))
        if a.element != b.element
    ]
    if divergents:
        raise ErreurConformite(
            f"appariement incohérent : {len(divergents)} position(s) d'élément "
            "divergent entre pose cristalline et pose amarrée",
            details={"exemples": divergents[:5]},
        )

    somme = sum(
        (a.x - b.x) ** 2 + (a.y - b.y) ** 2 + (a.z - b.z) ** 2
        for a, b in zip(lourds_ref, lourds_pose)
    )
    return math.sqrt(somme / len(lourds_ref))


def rmsd_obrms(commande: str, reference: Path, poses: Path,
               n_attendu: int) -> tuple[list[float] | None, str]:
    """RMSD corrigés de la symétrie, un par pose. Rend (valeurs, motif du repli).

    `-f` est indispensable et non facultatif : sans lui, obrms apparie les deux
    fichiers molécule à molécule et ne rend qu'une valeur, la pose cristalline
    n'en comportant qu'une. Avec, la référence unique est confrontée à chacune
    des poses.

    Rendre `None` n'est pas un échec silencieux : le motif remonte à l'appelant,
    qui le consigne au manifeste.
    """
    executable = shutil.which(commande)
    if executable is None:
        return None, f"exécutable « {commande} » absent du PATH"
    ligne_de_commande = [executable, "--firstonly", str(reference), str(poses)]
    try:
        execution = subprocess.run(
            ligne_de_commande, capture_output=True, text=True, timeout=300,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, f"obrms inexécutable ou trop lent ({e.__class__.__name__})"
    if execution.returncode != 0:
        return None, (
            f"obrms sort en code {execution.returncode} : "
            f"{(execution.stderr or '').strip()[-300:]}"
        )

    valeurs: list[float] = []
    for sortie in (execution.stdout or "").splitlines():
        morceaux = sortie.split()
        if not morceaux:
            continue
        # Le dernier champ porte la valeur ; les précédents portent les chemins,
        # qui contiennent des chiffres et ne doivent pas être lus comme tels.
        try:
            valeurs.append(float(morceaux[-1]))
        except ValueError:
            continue

    if len(valeurs) != n_attendu:
        # Une sortie dont le nombre de valeurs ne correspond pas aux poses n'est
        # pas interprétable : mieux vaut le repli documenté qu'un appariement
        # supposé.
        return None, (
            f"obrms rend {len(valeurs)} valeur(s) pour {n_attendu} pose(s) : "
            "sortie non interprétable"
        )
    return valeurs, ""


# --------------------------------------------------------------------------
# Amarrage
# --------------------------------------------------------------------------

def _executer_vina(commande: str, recepteur: Path, ligand: Path, sortie: Path,
                   boite: Boite, controle: Any) -> dict[str, Any]:
    executable = shutil.which(commande)
    if executable is None:
        raise ErreurConfiguration(
            f"exécutable introuvable : {commande}",
            remede="Vina est déclarée dans env/environment.yml ; activer "
                   "l'environnement « criblage »",
        )
    ligne = [
        executable,
        "--receptor", str(recepteur),
        "--ligand", str(ligand),
        "--out", str(sortie),
        "--center_x", f"{boite.centre[0]}",
        "--center_y", f"{boite.centre[1]}",
        "--center_z", f"{boite.centre[2]}",
        "--size_x", f"{boite.dimensions[0]}",
        "--size_y", f"{boite.dimensions[1]}",
        "--size_z", f"{boite.dimensions[2]}",
        "--exhaustiveness", str(controle.exhaustivite),
        "--num_modes", str(controle.n_poses),
        "--seed", str(controle.graine),
        "--cpu", str(controle.cpu),
    ]
    try:
        execution = subprocess.run(
            ligne, capture_output=True, text=True,
            timeout=controle.delai_max_secondes, check=False,
        )
    except subprocess.TimeoutExpired as e:
        raise ErreurConformite(
            f"contrôle d'auto-amarrage : Vina dépasse "
            f"{controle.delai_max_secondes} s",
            remede="le diagnostic n'a pas pu être rendu ; ce n'est pas un "
                   "diagnostic défavorable",
            details={"commande": ligne},
        ) from e
    except OSError as e:
        raise ErreurConfiguration(
            f"contrôle d'auto-amarrage : Vina inexécutable ({e})",
            details={"commande": ligne},
        ) from e

    if execution.returncode != 0:
        raise ErreurConformite(
            f"contrôle d'auto-amarrage : Vina sort en code {execution.returncode}",
            remede="le diagnostic n'a pas pu être rendu ; ce n'est pas un "
                   "diagnostic défavorable",
            details={
                "commande": ligne,
                "stderr": (execution.stderr or "").strip()[-2000:],
            },
        )
    return {"commande": ligne, "code_retour": execution.returncode}


def controler(recepteur_pdbqt: str | Path, ligand_pdbqt: str | Path,
              boite: Boite, controle: Any,
              dossier_travail: str | Path) -> dict[str, Any]:
    """Ré-amarre le ligand cristallin dans la boîte produite et mesure le RMSD.

    `controle` est un `configuration.ControleAutoamarrage`. La pose de référence
    est le PDBQT du ligand lui-même : Meeko ne déplace aucun atome, ses
    coordonnées sont donc la pose cristalline.
    """
    recepteur_pdbqt = Path(recepteur_pdbqt)
    ligand_pdbqt = Path(ligand_pdbqt)
    dossier_travail = Path(dossier_travail)
    dossier_travail.mkdir(parents=True, exist_ok=True)
    sortie = dossier_travail / "autoamarrage_poses.pdbqt"

    reference, pseudo_reference = lire_atomes_pdbqt(ligand_pdbqt)
    execution = _executer_vina(controle.commande_vina, recepteur_pdbqt,
                               ligand_pdbqt, sortie, boite, controle)
    poses = poses_pdbqt(sortie)

    par_indice = [rmsd_par_indice(reference, pose["atomes"]) for pose in poses]
    symetrique, motif_repli = rmsd_obrms(
        controle.commande_obrms, ligand_pdbqt, sortie, len(poses)
    )

    retenus = symetrique if symetrique is not None else par_indice
    methode = "obrms_symetrie_corrigee" if symetrique is not None else "apparie_par_indice"

    rmsd_pose_1 = round(retenus[0], DECIMALES)
    rang_meilleur = min(range(len(retenus)), key=lambda i: retenus[i])
    alerte = rmsd_pose_1 > controle.seuil_alerte_rmsd

    return {
        "effectue": True,
        "exhaustivite": controle.exhaustivite,
        "graine": controle.graine,
        "cpu": controle.cpu,
        "n_poses_demandees": controle.n_poses,
        "n_poses_obtenues": len(poses),
        "methode_rmsd": methode,
        "symetrie_corrigee": symetrique is not None,
        "motif_repli_rmsd": motif_repli or None,
        "rmsd_pose_classee_1_angstroms": rmsd_pose_1,
        "rmsd_meilleure_pose_angstroms": round(min(retenus), DECIMALES),
        "rang_meilleure_pose": rang_meilleur + 1,
        "rmsd_par_pose_angstroms": [round(v, DECIMALES) for v in retenus],
        "rmsd_apparie_par_indice_angstroms": [round(v, DECIMALES) for v in par_indice],
        "rmsd_symetrie_corrigee_angstroms": (
            [round(v, DECIMALES) for v in symetrique] if symetrique is not None else None
        ),
        "score_vina_pose_classee_1": poses[0]["score"],
        "scores_vina_par_pose": [pose["score"] for pose in poses],
        "seuil_alerte_angstroms": controle.seuil_alerte_rmsd,
        "alerte": alerte,
        "critere_compare_au_seuil": "rmsd_pose_classee_1_angstroms",
        "bloquant": False,
        "n_atomes_lourds_references": sum(
            1 for a in reference if not a.est_hydrogene
        ),
        "pseudo_atomes_reference": sorted(set(pseudo_reference)) or None,
        "fichier_poses": sortie.name,
        "commande": execution["commande"],
        "commentaire_seuil": (
            "Critère d'alerte, jamais bloquant : un RMSD au-delà du seuil est "
            "consigné et porté au verdict, il ne change pas le code retour. Un "
            "diagnostic qui arrêterait aces ou casp3 déciderait de leur sort au vu "
            "d'une mesure faite sur elles (§10.1). Il signale, il ne décide pas."
        ),
        "commentaire_exhaustivite": (
            "Exhaustivité égale à celle prévue pour l'étape 4 : le contrôle atteste "
            "que le montage retrouve la pose dans ses conditions réelles "
            "d'exécution, non dans des conditions plus favorables."
        ),
        "commentaire_methode": (
            "Le RMSD apparié par indice surestime l'écart pour les groupes "
            "symétriques : le repli peut déclencher l'alerte à tort, jamais la "
            "masquer." if symetrique is None else
            "RMSD corrigé de la symétrie par obrms. La mesure appariée par indice "
            "est consignée à côté, à titre de comparaison."
        ),
        "critere_compare_motif": (
            "La pose classée 1 est celle que l'étape 4 retiendrait ; c'est donc "
            "elle qui atteste du montage. Le meilleur RMSD toutes poses confondues "
            "est consigné, mais il suppose connue la réponse qu'on cherche."
        ),
    }


def non_effectue(motif: str) -> dict[str, Any]:
    """Relevé d'un contrôle désactivé en configuration. Le manifeste le porte."""
    return {
        "effectue": False,
        "motif": motif,
        "alerte": None,
        "bloquant": False,
        "commentaire": (
            "Le contrôle d'auto-amarrage n'a pas été exécuté. Le manifeste ne porte "
            "donc aucune attestation que la boîte permet de retrouver la pose "
            "cristalline."
        ),
    }
