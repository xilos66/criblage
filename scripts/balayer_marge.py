#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Balayage de la marge de boîte `m` sur la cible de développement.

**Ce n'est pas une étape du pipeline**, c'est l'outil de réglage d'un paramètre.
Le nom est sans numéro pour cette raison.

Critère : AUC du score Vina brut sur le sous-échantillon 3:1 d'`esr1`, décision
du 2026-09-28. Grille et clause de raffinement sont **pré-déclarées** dans
`config/amarrage.json` ; ce script les lit, il ne les choisit pas.

Marche à suivre, par valeur de `m` de la grille :

1. la boîte est construite par le code de l'étape 1 et **consignée dans un
   manifeste propre à cette valeur**, avec l'empreinte de la configuration dont
   `m` est dérivée ;
2. `04_amarrer.py` lit cette boîte — il n'en construit jamais — et amarre le
   sous-échantillon, en reprenant ce qui a déjà été fait ;
3. l'AUC de réglage est calculée par `metriques_reglage`, qui n'est pas l'étape 7
   et le dit.

Le récepteur ne dépend pas de `m` : normalisation et corrections en sont
indépendantes. Il n'est donc pas repréparé par valeur, et le manifeste de chaque
valeur porte l'empreinte du récepteur employé pour qu'on puisse le vérifier.

Ce script ne choisit pas `m`. Il produit le tableau des AUC et **applique la
clause pré-déclarée** pour dire ce qu'il resterait à faire : raffiner à
l'intérieur, ou retenir une borne en déclarant l'optimum possiblement hors
plage. La décision reste à consigner au journal.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.amarrage.configuration import CHEMIN as CONFIG_AMARRAGE, charger  # noqa: E402
from criblage.cible.boite import construire_boite, lire_ligand_mol2  # noqa: E402
from criblage.cible.configuration import CHEMIN as CONFIG_CIBLE  # noqa: E402
from criblage.cible.configuration import charger as charger_cible  # noqa: E402
from criblage import manifeste as mf  # noqa: E402
from criblage.erreurs import (  # noqa: E402
    Conclusion,
    DonneeIntrouvable,
    Echec,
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
from criblage.validation.metriques_reglage import auc_du_balayage  # noqa: E402

CIBLES = RACINE / "data" / "cible"
LIGANDS = RACINE / "data" / "ligands"
BALAYAGE = RACINE / "data" / "balayage_marge"
GEL = RACINE / "protocoles" / "07_validation.gel.json"


def preparer_boite(cible: str, marge: float, parametres_cible: Any,
                   dossier: Path) -> Path:
    """Construit la boîte pour cette valeur de `m` et la consigne.

    La boîte est construite par le code de l'étape 1, non par une reproduction :
    `construire_boite` est la même fonction, avec les mêmes contrôles — garde-fou
    de dimension, refus si le ligand cristallin sort de la boîte.
    """
    ligand = CIBLES / cible / "ligand_cristallise.mol2"
    if not ligand.is_file():
        raise DonneeIntrouvable(
            f"{cible} : ligand co-cristallisé absent ; lancer l'étape 1 d'abord"
        )
    boite = construire_boite(
        lire_ligand_mol2(ligand), marge, parametres_cible.atomes_ligand,
        parametres_cible.dimension_max,
    )
    recepteur = CIBLES / cible / "recepteur.pdbqt"
    if not recepteur.is_file():
        raise DonneeIntrouvable(f"{cible} : récepteur PDBQT absent")

    contenu = {
        "schema": "criblage/manifeste-boite-balayage/1",
        "objet": "boîte d'une valeur de m du balayage — non une préparation de cible",
        "cible": cible,
        "marge_boite_angstroms": marge,
        "site": {"boite": boite.en_dict()},
        "recepteur": {
            "chemin": str(recepteur.relative_to(RACINE)),
            "sha256": empreinte_fichier(recepteur),
            "commentaire": (
                "Le récepteur ne dépend pas de m : normalisation et corrections en "
                "sont indépendantes. Il n'est donc pas repréparé par valeur, et son "
                "empreinte est consignée ici pour qu'on puisse le vérifier."
            ),
        },
        "ligand_cristallise": {
            "chemin": str(ligand.relative_to(RACINE)),
            "sha256": empreinte_fichier(ligand),
        },
        "configuration_de_reference": {
            "chemin": str(CONFIG_CIBLE.relative_to(RACINE)),
            "sha256": empreinte_fichier(CONFIG_CIBLE),
            "commentaire": (
                "Seule marge_boite_angstroms diffère de cette configuration ; tous "
                "les autres paramètres de boîte en sont repris."
            ),
        },
        "portee": (
            "Ce manifeste décrit une boîte de balayage, non une cible préparée. Il "
            "ne remplace pas data/cible/<cible>/MANIFESTE.json et ne doit pas être "
            "consommé comme tel."
        ),
        "provenance": Provenance(
            script=Path(__file__), graine=None,
            motif_graine="construction de boîte déterministe : aucun tirage",
            configurations=[CONFIG_CIBLE, GEL],
        ).en_dict(),
    }
    mf.ecrire(dossier, contenu)
    return dossier / mf.NOM


def amarrer(cible: str, jeu: str, manifeste_boite: Path, travail: Path) -> None:
    """Délègue à 04_amarrer.py plutôt que de refaire son travail.

    Le balayage n'a pas de raison de savoir amarrer : passer par le script de
    l'étape 4 garantit que le balayage mesure bien ce que le pipeline fera.
    """
    commande = [
        sys.executable, str(RACINE / "scripts" / "04_amarrer.py"),
        "--cible", cible, "--jeu", jeu,
        "--boite", str(manifeste_boite), "--travail", str(travail),
    ]
    execution = subprocess.run(commande, check=False)
    if execution.returncode != 0:
        raise ErreurConformite(
            f"l'amarrage sort en code {execution.returncode} pour "
            f"{manifeste_boite.parent.name}",
            remede="voir la sortie ci-dessus ; le balayage ne poursuit pas sur un "
                   "amarrage qui n'a pas conclu",
            details={"commande": commande},
        )


def lire_scores(travail: Path) -> list[dict[str, Any]]:
    resultats = sorted((travail / "resultats").glob("*.json"))
    if not resultats:
        raise ErreurConformite(f"aucun résultat d'amarrage dans {travail}")
    return [json.loads(p.read_text(encoding="utf-8")) for p in resultats]


def appliquer_clause(grille: tuple[float, ...], aucs: dict[float, float],
                     clause: dict[str, Any]) -> dict[str, Any]:
    """Applique la clause pré-déclarée. Ne choisit pas `m`, dit ce qui reste à faire."""
    optimum = max(aucs, key=lambda m: aucs[m])
    rang = grille.index(optimum)
    sur_borne_basse = rang == 0
    sur_borne_haute = rang == len(grille) - 1

    if sur_borne_basse or sur_borne_haute:
        borne = "basse" if sur_borne_basse else "haute"
        return {
            "optimum_angstroms": optimum,
            "auc_optimum": aucs[optimum],
            "position": f"borne_{borne}",
            "suite": "aucun_raffinement",
            "clause_appliquee": clause[f"si_optimum_sur_borne_{borne}"],
            "limite_declaree": (
                f"L'optimum tombe sur la borne {borne} de la plage pré-déclarée. La "
                "borne est retenue et l'optimum est déclaré POSSIBLEMENT HORS "
                "PLAGE. Ce n'est pas un raffinement à mener : descendre sous la "
                "borne basse contredirait son motif géométrique du 2026-09-27, et "
                "dépasser la borne haute élargirait après coup un plan "
                "pré-déclaré."
            ),
        }

    milieux = [round((grille[rang - 1] + optimum) / 2, 3),
               round((optimum + grille[rang + 1]) / 2, 3)]
    return {
        "optimum_angstroms": optimum,
        "auc_optimum": aucs[optimum],
        "position": "interieur",
        "suite": "raffinement_declare",
        "clause_appliquee": clause["si_optimum_interieur"],
        "milieux_a_balayer_angstroms": milieux,
        "rappel": (
            "Une seule passe supplémentaire, aux deux milieux adjacents. La clause "
            f"a été déclarée le {clause.get('declaree_le')}, avant tout amarrage."
        ),
    }


def analyser_arguments() -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description="Balaye m sur la cible de développement. Grille et clause de "
                    "raffinement sont lues de config/amarrage.json, non choisies ici."
    )
    analyseur.add_argument("--valeurs", nargs="+", type=float, default=None,
                           metavar="M",
                           help="sous-ensemble de la grille pré-déclarée à traiter ; "
                                "toute valeur hors grille est refusée")
    return analyseur.parse_args()


def principal() -> Conclusion:
    gel = charger_gel()
    verifier_accord_avec_le_gel(gel)
    arguments = analyser_arguments()
    configuration = charger(gel)
    for avertissement in configuration.avertissements:
        print(f"RÉSERVE : {avertissement}")

    balayage = configuration.balayage
    parametres_cible = charger_cible(gel).parametres
    cible, jeu = balayage.cible, balayage.jeu

    demandees = tuple(arguments.valeurs) if arguments.valeurs else balayage.grille
    hors_grille = [m for m in demandees if m not in balayage.grille]
    if hors_grille:
        raise ErreurConformite(
            f"valeur(s) hors de la grille pré-déclarée : {hors_grille}",
            remede=(
                f"grille déclarée : {list(balayage.grille)}. Balayer une valeur non "
                "déclarée serait étendre le plan après coup ; une extension se "
                "justifie au journal et se déclare en configuration."
            ),
        )

    aucs: dict[float, float] = {}
    par_valeur: dict[str, Any] = {}
    for marge in demandees:
        etiquette = f"m_{marge:g}"
        print(f"\n===== {etiquette} =====")
        dossier = BALAYAGE / cible / jeu / etiquette
        manifeste_boite = preparer_boite(cible, marge, parametres_cible, dossier)
        amarrer(cible, jeu, manifeste_boite, dossier / "amarrage")
        mesure = auc_du_balayage(lire_scores(dossier / "amarrage"))
        # Écrite à côté des données, non seulement en console et au rapport de
        # passage : le contrôle de concordance de signe doit rester lisible sur
        # le résultat lui-même, y compris des mois plus tard.
        ecrire_json(dossier / "auc_reglage.json", {
            "schema": "criblage/auc-reglage/1",
            "avertissement": (
                "AUC DE RÉGLAGE, sur sous-échantillon. Elle sert à ordonner des "
                "valeurs de m et n'est opposable à aucune référence."
            ),
            "cible": cible, "jeu": jeu, "marge_boite_angstroms": marge,
            **mesure,
        })
        aucs[marge] = mesure["auc"]
        par_valeur[etiquette] = {
            "marge_angstroms": marge,
            "manifeste_boite": str(manifeste_boite.relative_to(RACINE)),
            "auc_reglage": mesure,
        }
        print(f"  AUC de réglage : {mesure['auc']:.4f} "
              f"({mesure['n_actifs']} actifs, {mesure['n_leurres']} leurres, "
              f"{mesure['n_parentes']} parentes)")
        if mesure["incoherence_de_signe"]:
            print(f"  RÉSERVE : {mesure['incoherence_de_signe']}")

    complet = set(demandees) == set(balayage.grille)
    clause = (appliquer_clause(balayage.grille, aucs, balayage.clause_raffinement)
              if complet else {
                  "suite": "grille_incomplete",
                  "message": (
                      "La clause de raffinement n'est pas appliquée : la grille "
                      "pré-déclarée n'a pas été balayée en entier. "
                      f"Manque {sorted(set(balayage.grille) - set(demandees))}."
                  ),
              })

    sortie = dossier_de_resultat(
        f"balayage_marge/{cible}", empreinte_config=empreinte_fichier(CONFIG_AMARRAGE))
    Provenance(
        script=Path(__file__), graine=configuration.parametres.graine,
        configurations=[CONFIG_AMARRAGE, CONFIG_CIBLE, GEL],
    ).ecrire(sortie)
    rapport = {
        "objet": "balayage de m — réglage de paramètre, non un verdict",
        "cible": cible,
        "jeu": jeu,
        "critere": "AUC du score Vina brut, agrégée par identifiant DUD-E au "
                   "meilleur score (interprétation du 2026-09-28)",
        "grille_pre_declaree": list(balayage.grille),
        "valeurs_balayees": list(demandees),
        "grille_complete": complet,
        "auc_par_marge": {f"{m:g}": aucs[m] for m in sorted(aucs)},
        "par_valeur": par_valeur,
        "clause_de_raffinement": clause,
        "limites_du_reglage": [
            "m est réglé sur le score Vina brut, non sur le consensus des étapes 5 "
            "et 6 qui n'existent pas. Rien ne garantit que l'optimum se conserve.",
            "Le jeu amarré n'est pas filtré : l'étape 3 n'existe pas.",
            "Le sous-échantillon est à 3:1 quand le verdict sera à 54:1 ; rien "
            "n'établit que l'ordre des valeurs de m soit le même.",
            "Tout réglage de m postérieur aux étapes 3, 5 ou 6 est un SECOND "
            "réglage, avec post_hoc = true au sens du gel.",
        ],
        "code_retour": 0,
    }
    ecrire_json(sortie / "rapport.json", rapport)
    print(f"\nrapport : {sortie.relative_to(RACINE)}/rapport.json")
    print("\nAUC par valeur de m :")
    for marge in sorted(aucs):
        print(f"  m = {marge:>4g} Å : {aucs[marge]:.4f}")

    return Conclusion(
        verdict="BALAYAGE_FAIT" if complet else "BALAYAGE_PARTIEL",
        message=(
            f"{len(demandees)} valeur(s) de m balayée(s). "
            + (f"Optimum sur la grille : m = {clause['optimum_angstroms']:g} Å "
               f"(AUC {clause['auc_optimum']:.4f}), suite « {clause['suite']} ». "
               if complet else clause["message"] + " ")
            + "Le choix de m reste à consigner au journal ; ce script ne le décide pas."
        ),
        favorable=True,
        details={"auc_par_marge": {f"{m:g}": aucs[m] for m in sorted(aucs)},
                 "clause": clause},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
