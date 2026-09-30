#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Étape 3 — Filtrage amont, en régime C : il rend un verdict, il ne retire rien.

Produit dans `data/filtrage/<cible>/<jeu>/` :

- `verdicts.json`, un verdict par molécule avec le critère qui l'a rejetée ;
- `MANIFESTE.json`, avec empreintes, provenance, pouvoir discriminant mesuré, et
  `auc_artefactuelle_si_regime_a`.

**Le filtre n'est pas appliqué à l'amarrage, et le chargeur refuse qu'il le
soit.** La démonstration du 2026-09-30 établit qu'un filtre dont les rejets
reçoivent le rang le plus mauvais fabrique de l'AUC par arithmétique pure : le
gain vaut `f × (1 − A)`, soit 0,202 × f à A = 0,798, quelle que soit la justesse
du filtre. Le régime C le fait donc mesurer sans le faire agir.

Ce script ne modifie **aucun effectif** et ne touche **aucun dénominateur**. Les
verdicts qu'il écrit servent à un criblage prospectif, où il n'y a pas de
dénominateur à préserver, et à mesurer ici ce que le filtre discrimine.

Deux critères, tous deux sans paramètre réglable — c'est ce qui les rend
admissibles, un seuil choisi étant un réglage au sens du §10.1.

Codes retour : voir `codes_retour` du gel. Un filtrage partiel ne sort jamais en 0.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.amarrage.vina import boite_du_manifeste  # noqa: E402
from criblage.cible.pdbqt import TYPE_AUTODOCK, COORDONNEES, PREFIXES_ATOME  # noqa: E402
from criblage.filtrage import criteres  # noqa: E402
from criblage.filtrage.artefact import auc_artefactuelle_si_regime_a  # noqa: E402
from criblage.filtrage.configuration import CHEMIN as CONFIG, charger  # noqa: E402
from criblage import manifeste as mf  # noqa: E402
from criblage.erreurs import (  # noqa: E402
    Conclusion,
    DonneeIntrouvable,
    ErreurConformite,
    charger_gel,
    executer,
    verifier_accord_avec_le_gel,
)
from criblage.provenance import (  # noqa: E402
    Provenance,
    dossier_de_resultat,
    ecrire_json,
    empreinte_fichier,
)

CIBLES = RACINE / "data" / "cible"
LIGANDS = RACINE / "data" / "ligands"
FILTRAGE = RACINE / "data" / "filtrage"
BALAYAGE = RACINE / "data" / "balayage_marge"
REPRO = RACINE / "data" / "reproductibilite_amarrage"
GEL = RACINE / "protocoles" / "07_validation.gel.json"


def lire_pdbqt(chemin: Path, lourds_seulement: bool) -> tuple[list[list[float]],
                                                              list[str]]:
    """Positions et types AutoDock d'un ligand PDBQT."""
    positions: list[list[float]] = []
    types: list[str] = []
    for ligne in chemin.read_text(encoding="utf-8", errors="replace").splitlines():
        if not ligne.startswith(PREFIXES_ATOME):
            continue
        type_brut = (ligne[TYPE_AUTODOCK].strip()
                     if len(ligne) > TYPE_AUTODOCK.start else "")
        types.append(type_brut)
        if lourds_seulement and type_brut.upper() in ("H", "HD", "HS"):
            continue
        if type_brut.upper() in criteres.TYPES_PSEUDO:
            continue
        positions.append([float(ligne[c]) for c in COORDONNEES])
    if not positions:
        raise ErreurConformite(f"{chemin.name} : aucun atome retenu")
    return positions, types


def auc_de_base(cible: str, jeu: str, marge: float) -> tuple[float | None,
                                                             dict[str, Any] | None]:
    """AUC déjà mesurée sur cette cible et ce jeu, pour instancier l'artefact.

    Rien n'est inventé : sans mesure disponible, la borne reste symbolique. La
    source retenue est consignée, de sorte qu'on sache sur quoi l'artefact a été
    calculé.
    """
    repro = REPRO / cible / jeu / "MANIFESTE.json"
    if repro.is_file():
        contenu = json.loads(repro.read_text(encoding="utf-8"))
        aucs = list((contenu.get("auc_par_graine") or {}).values())
        if aucs:
            return sum(aucs) / len(aucs), {
                "source": str(repro.relative_to(RACINE)),
                "nature": "moyenne des AUC des réexécutions du §8",
                "n_valeurs": len(aucs),
                "sha256": empreinte_fichier(repro),
            }

    auc = BALAYAGE / cible / jeu / f"m_{marge:g}" / "auc_reglage.json"
    if auc.is_file():
        contenu = json.loads(auc.read_text(encoding="utf-8"))
        return contenu.get("auc"), {
            "source": str(auc.relative_to(RACINE)),
            "nature": f"AUC de réglage du balayage à m = {marge:g} Å",
            "sha256": empreinte_fichier(auc),
        }
    return None, None


def amarrages_reussis(cible: str, jeu: str) -> set[str]:
    """Molécules déjà amarrées avec succès, tous passages confondus.

    Sert au contrôle ci-dessous. Cherche dans les travaux du balayage et du
    diagnostic du §8 : ce sont les seuls endroits où des résultats d'amarrage de
    ce jeu peuvent exister.
    """
    reussis: set[str] = set()
    for base in (BALAYAGE / cible / jeu, REPRO / cible / jeu):
        for resultat in base.glob("*/*/resultats/*.json"):
            try:
                contenu = json.loads(resultat.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            if contenu.get("conclu"):
                reussis.add(resultat.stem)
        for resultat in base.glob("*/resultats/*.json"):
            try:
                contenu = json.loads(resultat.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            if contenu.get("conclu"):
                reussis.add(resultat.stem)
    return reussis


def verifier_contre_les_amarrages(verdicts: list[dict[str, Any]],
                                  reussis: set[str]) -> dict[str, Any]:
    """Refuse un rejet que l'expérience contredit.

    Un critère qui rejette une molécule que Vina a pourtant amarrée sans échec se
    trompe, et l'erreur est dans la DÉCLARATION, non dans la molécule. Ce
    contrôle rend le filtre falsifiable par les mesures déjà au dépôt, au lieu de
    le laisser affirmer sans preuve.

    C'est lui qui aurait attrapé seul l'omission de « CG » du 2026-09-30 : 56
    molécules rejetées, toutes amarrées avec succès lors des 7 650 amarrages du
    §8, alors que la preuve de l'erreur était déjà écrite sur le disque.
    """
    if not reussis:
        return {"applicable": False,
                "motif": "aucun résultat d'amarrage disponible pour ce jeu"}

    contredits = [v for v in verdicts
                  if not v["retenue"] and v["nom_fichier"] in reussis]
    if contredits:
        criteres_en_cause = sorted({c for v in contredits
                                    for c in v["criteres_rejetants"]})
        raise ErreurConformite(
            f"{len(contredits)} rejet(s) contredit(s) par un amarrage réussi",
            remede=(
                "un critère qui rejette une molécule que Vina a amarrée sans échec "
                "se trompe, et l'erreur est dans la déclaration, non dans la "
                "molécule. Pour « types_atomes_supportes », un amarrage réussi "
                "prouve que Vina paramètre le type : la liste déclarée est à "
                "compléter. Pour « tient_dans_la_boite », il faut vérifier le "
                "calcul du diamètre ou de la diagonale."
            ),
            details={
                "criteres_en_cause": criteres_en_cause,
                "n_contredits": len(contredits),
                "exemples": [
                    {"nom_fichier": v["nom_fichier"], "classe": v["classe"],
                     "motifs": v["motifs"]}
                    for v in contredits[:5]
                ],
            },
        )
    return {
        "applicable": True,
        "n_amarrages_reussis_connus": len(reussis),
        "n_rejets_contredits": 0,
        "portee": (
            "Aucun rejet n'est contredit par un amarrage réussi. Le contrôle rend "
            "le filtre falsifiable par les mesures déjà au dépôt : un critère qui "
            "rejette ce que Vina traite se trompe, et l'erreur est dans la "
            "déclaration."
        ),
    }


def est_jeu_de_reference(cible: str, gel: dict[str, Any]) -> bool:
    """Le gel fait foi : une cible qu'il déclare porte un jeu de référence.

    Aucun nom de jeu n'est codé en dur. Suivre le gel suffit, et la règle reste
    juste si une cible y est ajoutée ou retirée.
    """
    connues = set(gel.get("cibles", {}))
    developpement = gel.get("discipline_evaluation", {}).get("cible_developpement")
    if developpement:
        connues.add(developpement)
    return cible in connues


def verifier_taux_attendu(taux: dict[str, float | None], reference: bool,
                          attendu: float | None) -> dict[str, Any]:
    """Refuse un taux de rejet non nul sur un jeu de référence.

    **Pourquoi l'attente est déclarée par nature de jeu et non globalement.** Sur
    un jeu DUD-E, curé et dont les leurres sont appariés aux actifs, les deux
    critères ne visent que l'impossible : une molécule qui ne tient pas dans la
    boîte, un type qu'aucun paramètre ne couvre. Un rejet non nul y signale une
    déclaration fautive — l'omission de `CG` du 2026-09-30 en est le cas — non une
    molécule fautive.

    En criblage prospectif, rejeter est l'objet même du filtre. Y imposer zéro le
    rendrait inutilisable, et **un contrôle qu'il faut désactiver ne protège plus
    rien** : on aurait échangé un défaut silencieux contre un interrupteur.
    """
    if not reference or attendu is None:
        return {
            "applicable": False,
            "motif": ("jeu non issu d'une cible du gel : le taux de rejet n'est pas "
                      "contraint, rejeter étant l'objet du filtre en criblage "
                      "prospectif"),
            "est_jeu_de_reference": reference,
        }
    observes = {c: t for c, t in taux.items() if t is not None and t > attendu}
    if observes:
        raise ErreurConformite(
            "taux de rejet non nul sur un jeu de référence : "
            + ", ".join(f"{c} {100 * t:.3f} %" for c, t in sorted(observes.items())),
            remede=(
                "sur un jeu DUD-E, curé et apparié, les deux critères ne visent que "
                "l'impossible : un rejet signale une DÉCLARATION fautive, non une "
                "molécule fautive. Vérifier la liste des types AutoDock admis et le "
                "calcul du diamètre. L'omission de « CG » du 2026-09-30 a produit "
                "exactement ce symptôme, et rien ne l'avait arrêtée."
            ),
            details={"taux_observes": taux, "taux_attendu": attendu},
        )
    return {
        "applicable": True,
        "est_jeu_de_reference": True,
        "taux_attendu": attendu,
        "taux_observes": taux,
        "conforme": True,
        "bloquant_depuis": "2026-09-30",
        "portee": (
            "Contrôle BLOQUANT sur les jeux de référence, non contraint ailleurs. "
            "L'attente est portée par la nature du jeu, telle que le gel la "
            "détermine, et non par un seuil global qu'on finirait par lever."
        ),
    }


def analyser_arguments() -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description=(
            "Filtre amont en régime C (étape 3) : rend un verdict par molécule, "
            "mesure son pouvoir discriminant, et ne retire rien du jeu. Aucun "
            "paramètre ne s'ajuste ici."
        )
    )
    analyseur.add_argument("--cible", required=True)
    analyseur.add_argument("--jeu", required=True)
    analyseur.add_argument("--boite", default=None, metavar="MANIFESTE",
                           help="manifeste portant site.boite ; par défaut celui de "
                                "l'étape 1 pour cette cible")
    return analyseur.parse_args()


def principal() -> Conclusion:
    gel = charger_gel()
    verifier_accord_avec_le_gel(gel)
    arguments = analyser_arguments()
    configuration = charger()
    parametres = configuration.parametres

    cible, jeu = arguments.cible, arguments.jeu
    manifeste_boite = (Path(arguments.boite).resolve() if arguments.boite
                       else CIBLES / cible / "MANIFESTE.json")
    boite = boite_du_manifeste(manifeste_boite)

    index = LIGANDS / cible / jeu / "molecules.json"
    if not index.is_file():
        raise DonneeIntrouvable(
            f"index des ligands absent : {index.relative_to(RACINE)}",
            remede="lancer scripts/02_preparer_ligands.py",
        )
    molecules = json.loads(index.read_text(encoding="utf-8"))["molecules"]
    dossier_pdbqt = LIGANDS / cible / jeu / "pdbqt"

    print(f"--- filtrage régime {parametres.regime} : {cible} / {jeu} ---")
    print(f"  boîte lue de {manifeste_boite.name}, diagonale "
          f"{criteres.diagonale(boite.dimensions):.3f} Å")
    print(f"  {len(molecules)} molécule(s) à évaluer")

    verdicts: list[dict[str, Any]] = []
    for molecule in molecules:
        chemin = dossier_pdbqt / f"{molecule['nom_fichier']}.pdbqt"
        if not chemin.is_file():
            raise ErreurConformite(
                f"PDBQT absent pour {molecule['nom_fichier']}",
                remede="l'index et le dossier PDBQT divergent ; relancer l'étape 2",
            )
        positions, types = lire_pdbqt(chemin, parametres.atomes_boite == "lourds")
        verdict = criteres.evaluer(positions, types, boite.dimensions, parametres)
        verdicts.append({
            "nom_fichier": molecule["nom_fichier"],
            "identifiant": molecule["identifiant"],
            "classe": molecule["classe"],
            **verdict,
        })

    confrontation = verifier_contre_les_amarrages(
        verdicts, amarrages_reussis(cible, jeu))

    # Pouvoir discriminant, mesuré sur les PARENTES : une parente n'est rejetée
    # que si tous ses états le sont, le meilleur score d'un état survivant
    # suffisant à la faire scorer.
    par_parente: dict[str, dict[str, Any]] = {}
    for v in verdicts:
        entree = par_parente.setdefault(v["identifiant"], {
            "classe": v["classe"], "n_etats": 0, "n_etats_retenus": 0})
        entree["n_etats"] += 1
        entree["n_etats_retenus"] += int(v["retenue"])

    effectifs = Counter(p["classe"] for p in par_parente.values())
    rejetees = Counter(p["classe"] for p in par_parente.values()
                       if p["n_etats_retenus"] == 0)
    taux = {c: (rejetees[c] / effectifs[c] if effectifs[c] else None)
            for c in effectifs}
    f_leurres = taux.get("leurre") or 0.0
    g_actifs = taux.get("actif") or 0.0

    attente = verifier_taux_attendu(
        taux, est_jeu_de_reference(cible, gel), parametres.taux_attendu_reference)

    base, origine = auc_de_base(cible, jeu, boite.marge)
    artefact = auc_artefactuelle_si_regime_a(base, f_leurres, g_actifs, origine)

    motifs = Counter(m for v in verdicts for m in v["criteres_rejetants"])
    dossier = FILTRAGE / cible / jeu
    ecrire_json(dossier / "verdicts.json", {
        "schema": "criblage/verdicts-filtrage/1",
        "cible": cible, "jeu": jeu, "regime": parametres.regime,
        "avertissement": (
            "Verdicts non appliqués à l'évaluation (régime C). Ils ne modifient "
            "aucun effectif et ne touchent aucun dénominateur."
        ),
        "n_molecules": len(verdicts), "verdicts": verdicts,
    })

    contenu = {
        "schema": "criblage/manifeste-filtrage/1",
        "etape": "3 — filtrage amont",
        "cible": cible, "jeu": jeu,
        "regime": parametres.regime,
        "applique_a_l_evaluation": False,
        "decisions_appliquees": configuration.decisions,
        "parametres": parametres.en_dict(),
        "boite": {
            "manifeste": str(manifeste_boite.relative_to(RACINE))
            if manifeste_boite.is_relative_to(RACINE) else str(manifeste_boite),
            "sha256": empreinte_fichier(manifeste_boite),
            "dimensions": list(boite.dimensions),
            "diagonale_angstroms": round(criteres.diagonale(boite.dimensions), 3),
            "marge_m_angstroms": boite.marge,
        },
        "fichiers": mf.empreintes(dossier, ["verdicts.json"]),
        "source": {
            "index": str(index.relative_to(RACINE)),
            "sha256_index": empreinte_fichier(index),
        },
        "etats": {
            "n_etats": len(verdicts),
            "n_etats_retenus": sum(1 for v in verdicts if v["retenue"]),
            "n_etats_rejetes": sum(1 for v in verdicts if not v["retenue"]),
            "rejets_par_critere": dict(motifs),
        },
        "pouvoir_discriminant": {
            "unite": "molecule_parente",
            "regle": ("une parente n'est rejetée que si TOUS ses états le sont : "
                      "le meilleur score d'un état survivant suffit à la faire scorer"),
            "effectifs": dict(effectifs),
            "rejetees": dict(rejetees),
            "taux_de_rejet": {c: (round(t, 6) if t is not None else None)
                              for c, t in taux.items()},
            "enrichissement": (round(f_leurres / g_actifs, 3)
                               if g_actifs else None),
            "commentaire_enrichissement": (
                "Rapport du taux de rejet des leurres à celui des actifs. Non "
                "défini si aucun actif n'est rejeté, ce qui est le cas favorable. "
                "Un rapport inférieur à 1 signifierait que le filtre rejette "
                "préférentiellement les actifs."
            ),
        },
        "confrontation_aux_amarrages": confrontation,
        "taux_de_rejet_attendu": attente,
        "auc_artefactuelle_si_regime_a": artefact,
        "limites_declarees": [
            "Le filtre n'est pas appliqué à l'évaluation, et le chargeur refuse "
            "qu'il le soit. Ce refus n'a aucune clé de configuration qui le lève.",
            "Les deux critères sont sans paramètre réglable. Ils ne discriminent "
            "donc presque rien sur DUD-E, dont les leurres sont appariés aux actifs "
            "— et c'est le résultat attendu, non un échec du filtre.",
            "Le pouvoir discriminant mesuré ici ne vaut que pour ce jeu et cette "
            "boîte. Il ne se transpose pas à une chimiothèque prospective, qui est "
            "le cas d'usage du filtre.",
        ],
        "provenance": Provenance(
            script=Path(__file__), graine=None,
            motif_graine="filtrage déterministe : aucun tirage aléatoire",
            configurations=[CONFIG, GEL],
        ).en_dict(),
    }
    mf.ecrire(dossier, contenu)

    sortie = dossier_de_resultat(f"filtrage/{cible}",
                                 empreinte_config=empreinte_fichier(CONFIG))
    Provenance(script=Path(__file__), graine=None,
               motif_graine="filtrage déterministe : aucun tirage aléatoire",
               configurations=[CONFIG, GEL]).ecrire(sortie)
    ecrire_json(sortie / "rapport.json", contenu)

    print(f"  états retenus  : {contenu['etats']['n_etats_retenus']} / "
          f"{contenu['etats']['n_etats']}")
    print(f"  rejets par critère : {dict(motifs) or 'aucun'}")
    if attente.get("applicable"):
        print(f"  taux de rejet attendu sur jeu de référence : "
              f"{attente['taux_attendu']} — conforme")
    else:
        print(f"  taux de rejet non contraint : {attente['motif']}")
    if confrontation.get("applicable"):
        print(f"  confrontation aux amarrages : "
              f"{confrontation['n_rejets_contredits']} rejet(s) contredit(s) sur "
              f"{confrontation['n_amarrages_reussis_connus']} amarrage(s) réussi(s) connu(s)")
    for classe in sorted(effectifs):
        t = taux[classe]
        print(f"  parentes {classe:7s} : {rejetees[classe]} rejetée(s) sur "
              f"{effectifs[classe]} ({100 * (t or 0):.3f} %)")
    if artefact["auc_artefactuelle"] is not None:
        print(f"  auc_artefactuelle_si_regime_a : {artefact['auc_artefactuelle']} "
              f"(base {artefact['auc_de_base']}, gain "
              f"{artefact['gain_artefactuel']:+.6f}) — AUCUNE MESURE DE PERFORMANCE")
    else:
        print("  auc_artefactuelle_si_regime_a : non instanciée, aucune AUC de base "
              "disponible ; la borne reste symbolique")
    print(f"\nrapport : {sortie.relative_to(RACINE)}/rapport.json")

    return Conclusion(
        verdict="FILTRE_MESURE",
        message=(
            f"{contenu['etats']['n_etats_rejetes']} état(s) rejeté(s) sur "
            f"{contenu['etats']['n_etats']}, "
            f"{sum(rejetees.values())} parente(s) sur {sum(effectifs.values())}. "
            "Régime C : aucun verdict appliqué à l'évaluation, aucun effectif "
            "modifié."
        ),
        favorable=True,
        details={"taux_de_rejet": taux,
                 "auc_artefactuelle_si_regime_a": artefact.get("auc_artefactuelle")},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
