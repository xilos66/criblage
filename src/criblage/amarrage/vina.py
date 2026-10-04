# -*- coding: utf-8 -*-
"""Amarrage par lot avec AutoDock Vina, reprenable.

Trois propriétés que ce module garantit, et qui ne vont pas de soi :

**Le score d'une molécule ne dépend ni de l'ordre ni du parallélisme.** La
graine est passée telle quelle à chaque amarrage et chaque amarrage tourne sur
un seul fil. `n_travailleurs` ne règle donc que la durée. Sans ces deux
conditions ensemble, deux exécutions du même jeu sur un nombre de cœurs
différent donneraient des scores différents, et les deux passages consigneraient
la même graine.

**Un échec n'est jamais une exclusion** (§5). Une molécule que Vina ne peut pas
amarrer est consignée avec son motif, compte aux effectifs, et reçoit le rang le
plus mauvais au moment du classement. Le module ne la retire pas.

**La reprise ne recommence que ce qui manque.** Un résultat déjà écrit et relu
avec succès n'est pas refait. Le relevé consigne combien d'amarrages ont été
repris, combien étaient déjà là, et le manifeste le porte : une reprise qui
recommencerait tout sans le dire ferait passer pour neuf un résultat ancien.

La boîte n'est jamais construite ici. Elle est reçue d'un manifeste, lue par
`boite_du_manifeste`. L'amarrage doit porter sur la boîte effectivement
consignée, non sur une boîte reconstruite qui pourrait différer d'un arrondi ou
d'une version de code.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Sequence

from criblage.erreurs import ErreurConfiguration, ErreurConformite

# Un score de classement plus grand vaut mieux. L'échec reçoit la pire valeur
# possible, ce qui lui donne le rang le plus mauvais sans cas particulier.
SCORE_ECHEC = float("-inf")

# Schéma des relevés par ligand. **La reprise l'exige**, et ne se contente pas de
# la présence d'une clé : la forme d'un relevé change dès qu'une décision change,
# et une reprise qui accepterait deux formes mêlerait deux définitions dans un
# même manifeste. Le cas s'est produit à l'étape 5 le 2026-09-30, où un taux
# sommé sur les seuls relevés du nouveau schéma portait sur une population
# sélectionnée par l'échec précédent — biaisée dans le sens exact du phénomène
# mesuré.
SCHEMA_RESULTAT = "criblage/resultat-amarrage/1"

# `None` désigne la forme sans champ « schema », antérieure au versionnage du
# 2026-09-30. Elle est **déclarée équivalente à la version 1** : les 7 650
# amarrages du §8 et les 9 180 du balayage la portent, et leur contenu est
# identique à ce que produit la version 1. Toute modification ultérieure de la
# forme incrémente la version et invalide ces relevés, ce qui est le but.
SCHEMAS_ACCEPTES = (None, SCHEMA_RESULTAT)


@dataclass(frozen=True)
class Boite:
    """Boîte lue d'un manifeste. Aucun calcul, aucune reconstruction."""

    centre: tuple[float, float, float]
    dimensions: tuple[float, float, float]
    marge: float
    origine: str

    def en_dict(self) -> dict[str, Any]:
        return {
            "centre": {a: self.centre[i] for i, a in enumerate("xyz")},
            "dimensions": {a: self.dimensions[i] for i, a in enumerate("xyz")},
            "marge_m_angstroms": self.marge,
            "origine": self.origine,
            "commentaire": (
                "Boîte lue d'un manifeste, non recalculée : l'amarrage porte sur la "
                "boîte effectivement consignée."
            ),
        }


def boite_du_manifeste(chemin: str | Path) -> Boite:
    """Lit `site.boite` d'un manifeste d'étape 1, ou d'un manifeste de balayage."""
    chemin = Path(chemin)
    if not chemin.is_file():
        raise ErreurConformite(
            f"manifeste de boîte absent : {chemin}",
            remede="l'amarrage refuse de construire une boîte lui-même ; elle doit "
                   "avoir été produite et consignée par l'étape 1 ou le balayage",
        )
    try:
        contenu = json.loads(chemin.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurConformite(f"{chemin.name} illisible : {e}") from e

    bloc = (contenu.get("site") or {}).get("boite")
    if not isinstance(bloc, dict):
        raise ErreurConformite(
            f"{chemin.name} : aucun bloc « site.boite »",
            remede="ce manifeste ne décrit pas de boîte d'amarrage",
        )
    try:
        centre = tuple(float(bloc["centre"][a]) for a in "xyz")
        dimensions = tuple(float(bloc["dimensions"][a]) for a in "xyz")
    except (KeyError, TypeError, ValueError) as e:
        raise ErreurConformite(
            f"{chemin.name} : bloc « site.boite » incomplet ({e})"
        ) from e
    return Boite(
        centre=centre, dimensions=dimensions,  # type: ignore[arg-type]
        marge=float(bloc.get("marge_m_angstroms", 0.0)),
        origine=str(chemin),
    )


# --------------------------------------------------------------------------
# Un amarrage
# --------------------------------------------------------------------------

def _lire_resultat(chemin: Path) -> dict[str, Any] | None:
    """Résultat déjà écrit, **du schéma accepté**. Sinon `None`, donc refait.

    Deux motifs de rejet, et le second est celui qui manquait :

    - un résultat **tronqué** par une interruption est traité comme absent,
      plutôt que tenu pour acquis ;
    - un résultat d'un **autre schéma** l'est aussi. Vérifier la seule présence
      d'une clé ne suffit pas : la forme change dès qu'une décision change, et une
      reprise qui accepterait deux formes mêlerait deux définitions.
    """
    if not chemin.is_file():
        return None
    try:
        contenu = json.loads(chemin.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(contenu, dict) or "conclu" not in contenu:
        return None
    if contenu.get("schema") not in SCHEMAS_ACCEPTES:
        return None
    return contenu


def _meilleure_affinite(sortie: Path) -> float | None:
    """Affinité de la pose classée 1, lue sur `REMARK VINA RESULT`."""
    if not sortie.is_file():
        return None
    for ligne in sortie.read_text(encoding="utf-8", errors="replace").splitlines():
        if ligne.startswith("REMARK VINA RESULT:"):
            champs = ligne.split(":", 1)[1].split()
            if champs:
                try:
                    return float(champs[0])
                except ValueError:
                    return None
    return None


def amarrer_un(travail: dict[str, Any]) -> dict[str, Any]:
    """Amarre un ligand. Rend son relevé, que Vina ait abouti ou non.

    Reçoit un dictionnaire plutôt que des arguments nommés pour être appelable
    par un exécuteur de processus sans fermeture.
    """
    nom = travail["nom"]
    resultat = travail["resultat"]
    poses = Path(travail["poses"])
    executable = travail["executable"]

    ligne = [
        executable,
        "--receptor", travail["recepteur"],
        "--ligand", travail["ligand"],
        "--out", str(poses),
        "--center_x", f"{travail['centre'][0]}",
        "--center_y", f"{travail['centre'][1]}",
        "--center_z", f"{travail['centre'][2]}",
        "--size_x", f"{travail['dimensions'][0]}",
        "--size_y", f"{travail['dimensions'][1]}",
        "--size_z", f"{travail['dimensions'][2]}",
        "--exhaustiveness", str(travail["exhaustivite"]),
        "--num_modes", str(travail["n_poses"]),
        "--seed", str(travail["graine"]),
        "--cpu", str(travail["cpu"]),
    ]

    poses.parent.mkdir(parents=True, exist_ok=True)
    releve: dict[str, Any] = {"schema": SCHEMA_RESULTAT, "nom": nom,
                              "classe": travail["classe"],
                              "identifiant": travail["identifiant"]}
    # Durée de CE processus, à un fil. Sommée sur les molécules elle donne un
    # coût en cœur-secondes, indépendant du nombre de travailleurs. Le temps
    # de mur d'un petit lot mesurerait la queue de distribution des durées et
    # non le débit — leçon consignée au journal le 2026-09-26.
    depart = time.monotonic()
    try:
        execution = subprocess.run(
            ligne, capture_output=True, text=True,
            timeout=travail["delai"], check=False,
        )
    except subprocess.TimeoutExpired:
        releve.update({"conclu": False, "motif": f"délai de {travail['delai']} s dépassé",
                       "affinite_kcal_mol": None})
    except OSError as e:
        releve.update({"conclu": False, "motif": f"Vina inexécutable : {e}",
                       "affinite_kcal_mol": None})
    else:
        if execution.returncode != 0:
            releve.update({
                "conclu": False,
                "motif": f"Vina sort en code {execution.returncode}",
                "stderr": (execution.stderr or "").strip()[-500:],
                "affinite_kcal_mol": None,
            })
        else:
            affinite = _meilleure_affinite(poses)
            if affinite is None:
                releve.update({"conclu": False,
                               "motif": "Vina sort en 0 mais aucune pose exploitable",
                               "affinite_kcal_mol": None})
            else:
                releve.update({"conclu": True, "affinite_kcal_mol": affinite,
                               "score_classement": -affinite})

    releve["duree_secondes"] = round(time.monotonic() - depart, 3)
    if not travail["garder_poses"] and poses.is_file():
        poses.unlink()
    Path(resultat).parent.mkdir(parents=True, exist_ok=True)
    Path(resultat).write_text(
        json.dumps(releve, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return releve


def _cout(durees: list[float], n_ce_passage: int, n_travailleurs: int) -> dict[str, Any]:
    """Coût en cœur-secondes, mesuré et non déduit d'un temps de mur.

    La distinction est celle que le journal consigne le 2026-09-26 : un lot dont
    le nombre de tâches n'excède pas de beaucoup le nombre de travailleurs a un
    temps de mur gouverné par sa molécule la plus lente, non par son débit. La
    somme des durées individuelles, elle, est un coût vrai quel que soit le lot.
    """
    if not durees:
        return {"mesure": False,
                "motif": "aucune durée relevée : tout a été repris d'un passage antérieur"}
    ordonnees = sorted(durees)
    total = sum(durees)
    return {
        "mesure": True,
        "n_amarrages_chronometres": len(durees),
        "coeur_secondes_total": round(total, 1),
        "coeur_secondes_par_molecule": round(total / len(durees), 2),
        "coeur_heures_par_molecule": round(total / len(durees) / 3600, 5),
        "duree_par_molecule_secondes": {
            "minimale": round(ordonnees[0], 2),
            "mediane": round(ordonnees[len(ordonnees) // 2], 2),
            "maximale": round(ordonnees[-1], 2),
        },
        "n_travailleurs": n_travailleurs,
        "portee": (
            "Coût en cœur-secondes, somme des durées individuelles. Il ne dépend "
            "pas du nombre de travailleurs. Une estimation de temps de mur s'en "
            "déduit en divisant par le nombre de travailleurs et par l'efficacité "
            "parallèle, mesurée à 97,1 % le 2026-09-26."
        ),
    }


# --------------------------------------------------------------------------
# Le lot
# --------------------------------------------------------------------------

def amarrer_lot(ligands: Sequence[dict[str, Any]], recepteur: str | Path,
                boite: Boite, parametres: Any, dossier: str | Path,
                afficher_tous: int = 100) -> dict[str, Any]:
    """Amarre un lot, en reprenant ce qui a déjà été fait.

    `ligands` est une suite de dictionnaires portant `nom`, `chemin`,
    `identifiant` et `classe`. Le nom sert de nom de fichier ; l'identifiant est
    celui de la molécule parente, et c'est lui qui servira à l'agrégation.
    """
    recepteur = Path(recepteur)
    if not recepteur.is_file():
        raise ErreurConformite(f"récepteur PDBQT absent : {recepteur}")
    executable = shutil.which(parametres.commande_vina)
    if executable is None:
        raise ErreurConfiguration(
            f"exécutable introuvable : {parametres.commande_vina}",
            remede="activer l'environnement « criblage »",
        )

    dossier = Path(dossier)
    (dossier / "resultats").mkdir(parents=True, exist_ok=True)
    if parametres.garder_poses:
        (dossier / "poses").mkdir(parents=True, exist_ok=True)

    travaux: list[dict[str, Any]] = []
    deja: list[dict[str, Any]] = []
    for ligand in ligands:
        resultat = dossier / "resultats" / f"{ligand['nom']}.json"
        connu = _lire_resultat(resultat)
        if connu is not None:
            deja.append(connu)
            continue
        travaux.append({
            "nom": ligand["nom"],
            "identifiant": ligand["identifiant"],
            "classe": ligand["classe"],
            "ligand": str(ligand["chemin"]),
            "recepteur": str(recepteur),
            "resultat": str(resultat),
            "poses": str(dossier / "poses" / f"{ligand['nom']}.pdbqt"),
            "centre": boite.centre,
            "dimensions": boite.dimensions,
            "exhaustivite": parametres.exhaustivite,
            "n_poses": parametres.n_poses,
            "graine": parametres.graine,
            "cpu": parametres.cpu_par_amarrage,
            "delai": parametres.delai_max_secondes,
            "garder_poses": parametres.garder_poses,
            "executable": executable,
        })

    print(f"  {len(ligands)} ligand(s) : {len(deja)} déjà amarré(s), "
          f"{len(travaux)} à faire")

    faits: list[dict[str, Any]] = list(deja)
    if travaux:
        with ProcessPoolExecutor(max_workers=parametres.n_travailleurs) as pool:
            en_cours = {pool.submit(amarrer_un, t): t["nom"] for t in travaux}
            for numero, futur in enumerate(as_completed(en_cours), 1):
                faits.append(futur.result())
                if numero % afficher_tous == 0 or numero == len(travaux):
                    echecs = sum(1 for r in faits if not r.get("conclu"))
                    print(f"    {numero}/{len(travaux)} — {echecs} échec(s)")

    durees = [r["duree_secondes"] for r in faits if r.get("duree_secondes")]
    conclus = [r for r in faits if r.get("conclu")]
    echecs = [r for r in faits if not r.get("conclu")]
    if not conclus:
        raise ErreurConformite(
            f"aucun amarrage abouti sur {len(ligands)} ligand(s)",
            remede="ce n'est pas un taux d'échec, c'est une incapacité à conclure",
        )

    return {
        "n_ligands": len(ligands),
        "n_deja_amarres": len(deja),
        "n_amarres_ce_passage": len(travaux),
        "n_conclus": len(conclus),
        "n_echecs": len(echecs),
        "schema_des_resultats": SCHEMA_RESULTAT,
        "schemas_acceptes_a_la_reprise": [
            "sans champ schema (antérieur au 2026-09-30, déclaré équivalent)",
            SCHEMA_RESULTAT,
        ],
        "reprise": len(deja) > 0,
        "cout": _cout(durees, len(travaux), parametres.n_travailleurs),
        "commentaire_reprise": (
            f"{len(deja)} amarrage(s) repris d'un passage antérieur, non refaits. "
            "Un résultat tronqué est traité comme absent et refait."
            if deja else "Aucun résultat antérieur : tout a été amarré ce passage."
        ),
        "echecs": [
            {k: v for k, v in r.items() if k != "stderr"} for r in echecs
        ],
        "resultats": faits,
        "boite": boite.en_dict(),
        "parametres": parametres.en_dict(),
        "convention_echec": (
            "L'échec est consigné et compte aux effectifs. Il reçoit le rang le "
            "plus mauvais au classement, jamais une exclusion (§5)."
        ),
    }
