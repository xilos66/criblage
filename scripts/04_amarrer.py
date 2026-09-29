#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Étape 4 — Amarrage d'un jeu de ligands dans une boîte, reprenable.

Produit dans `data/amarrage/<cible>/<jeu>/m_<marge>/` :

- `resultats/<nom>.json`, un relevé par ligand — c'est lui qui rend la reprise
  possible ;
- `poses/<nom>.pdbqt`, conservées pour l'étape 5 ;
- `MANIFESTE.json`, avec empreintes, provenance, boîte employée, échecs
  consignés et compte des amarrages repris.

**La boîte est LUE d'un manifeste, jamais construite ici** : celui de l'étape 1
en fonctionnement normal, celui d'une valeur de `m` lorsque le balayage la
fournit. L'amarrage doit porter sur la boîte effectivement consignée.

**Ce script ne calcule aucune AUC.** Il produit des scores. L'AUC de réglage est
calculée par `balayer_marge.py`, et l'AUC opposable par l'étape 7 : mêler les
deux ici ferait passer un chiffre de réglage pour un résultat.

Le dossier de travail est **stable**, non horodaté, parce que c'est ce qui rend
la reprise possible. Le compte rendu du passage, lui, est horodaté dans
`resultats/`.

Codes retour : voir `codes_retour` du gel. Un amarrage partiel ne sort jamais en 0.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.amarrage import vina  # noqa: E402
from criblage.amarrage.configuration import CHEMIN as CONFIG, charger  # noqa: E402
from criblage import manifeste as mf  # noqa: E402
from criblage.erreurs import (  # noqa: E402
    Conclusion,
    DonneeIntrouvable,
    ErreurConfiguration,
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
AMARRAGE = RACINE / "data" / "amarrage"
GEL = RACINE / "protocoles" / "07_validation.gel.json"
SCHEMA = "criblage/manifeste-amarrage/1"


def lire_index(cible: str, jeu: str) -> list[dict[str, Any]]:
    """Index des molécules écrit par l'étape 2. Sans lui, rien n'est amarrable."""
    chemin = LIGANDS / cible / jeu / "molecules.json"
    if not chemin.is_file():
        raise DonneeIntrouvable(
            f"index des ligands absent : {chemin.relative_to(RACINE)}",
            remede=(
                "l'amarrage refuse de consommer un jeu que l'étape 2 n'a pas "
                "consigné : sans index, la correspondance entre fichier et "
                "molécule parente n'est pas établie. Lancer "
                "scripts/02_preparer_ligands.py."
            ),
        )
    contenu = json.loads(chemin.read_text(encoding="utf-8"))
    molecules = contenu.get("molecules")
    if not isinstance(molecules, list) or not molecules:
        raise ErreurConformite(f"{chemin.name} : index vide")
    return molecules


def rassembler_ligands(cible: str, jeu: str) -> list[dict[str, Any]]:
    """Croise l'index de l'étape 2 avec les PDBQT présents, sans rien supposer."""
    dossier = LIGANDS / cible / jeu / "pdbqt"
    if not dossier.is_dir():
        raise DonneeIntrouvable(
            f"dossier PDBQT absent : {dossier.relative_to(RACINE)}"
        )
    ligands: list[dict[str, Any]] = []
    manquants: list[str] = []
    for molecule in lire_index(cible, jeu):
        nom = molecule["nom_fichier"]
        chemin = dossier / f"{nom}.pdbqt"
        if not chemin.is_file():
            manquants.append(nom)
            continue
        ligands.append({
            "nom": nom,
            "identifiant": molecule["identifiant"],
            "classe": molecule["classe"],
            "chemin": chemin,
        })
    if manquants:
        raise ErreurConformite(
            f"{len(manquants)} molécule(s) de l'index sans PDBQT",
            remede=(
                "l'index et le dossier PDBQT divergent : une molécule sortirait du "
                "criblage sans compter comme échec, ce que le §5 interdit. "
                "Relancer l'étape 2."
            ),
            details={"exemples": manquants[:5]},
        )
    return ligands


def _court(chemin: Path) -> str:
    """Chemin relatif à la racine du dépôt quand c'est possible, absolu sinon."""
    chemin = Path(chemin).resolve()
    return str(chemin.relative_to(RACINE)) if chemin.is_relative_to(RACINE) \
        else str(chemin)


def analyser_arguments() -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description=(
            "Amarre un jeu de ligands dans une boîte lue d'un manifeste (étape 4). "
            "Aucun paramètre ne s'ajuste ici : tout est déclaré dans "
            "config/amarrage.json, dont l'empreinte est consignée."
        )
    )
    analyseur.add_argument("--cible", required=True)
    analyseur.add_argument("--jeu", required=True,
                           help="nom du dossier de jeu sous data/ligands/<cible>/")
    analyseur.add_argument("--boite", default=None, metavar="MANIFESTE",
                           help="manifeste portant site.boite ; par défaut celui de "
                                "l'étape 1 pour cette cible")
    analyseur.add_argument("--graine", type=int, default=None, metavar="G",
                           help="graine d'amarrage, CHOISIE parmi celles déclarées "
                                "en configuration — la graine de production ou une "
                                "des cinq du §8. Toute autre valeur est refusée : "
                                "la ligne de commande choisit parmi des valeurs "
                                "déclarées, elle n'en invente aucune.")
    analyseur.add_argument("--limite", type=int, default=None, metavar="N",
                           help="n'amarre que les N premiers ligands, par ordre de "
                                "nom. Porte sur CE QUI est amarré, non sur la "
                                "manière : aucun paramètre n'en dépend. Consigné "
                                "au manifeste, qui devient un manifeste d'essai.")
    analyseur.add_argument("--travail", default=None, metavar="DOSSIER",
                           help="dossier de travail stable ; par défaut "
                                "data/amarrage/<cible>/<jeu>/m_<marge>")
    return analyseur.parse_args()


def principal() -> Conclusion:
    gel = charger_gel()
    verifier_accord_avec_le_gel(gel)
    arguments = analyser_arguments()
    configuration = charger(gel)
    parametres = configuration.parametres
    if arguments.graine is not None and arguments.graine != parametres.graine:
        if arguments.graine not in configuration.graines_admises:
            raise ErreurConfiguration(
                f"graine {arguments.graine} non déclarée",
                remede=(
                    f"graines admises : {list(configuration.graines_admises)}. Une "
                    "graine choisie hors de cette liste serait un tirage parmi des "
                    "tirages ; elle se déclare en configuration, avec son motif."
                ),
            )
        parametres = replace(parametres, graine=arguments.graine)
    for avertissement in configuration.avertissements:
        print(f"  RÉSERVE : {avertissement}")

    cible, jeu = arguments.cible, arguments.jeu
    # Résolus dès l'entrée : un chemin relatif donné en ligne de commande ne
    # doit pas faire échouer un affichage relatif à la racine du dépôt.
    manifeste_boite = (Path(arguments.boite).resolve() if arguments.boite
                       else CIBLES / cible / "MANIFESTE.json")
    boite = vina.boite_du_manifeste(manifeste_boite)

    recepteur = CIBLES / cible / "recepteur.pdbqt"
    ligands = rassembler_ligands(cible, jeu)
    n_total = len(ligands)
    if arguments.limite is not None:
        if arguments.limite < 1:
            raise ErreurConfiguration("--limite doit valoir au moins 1")
        ligands = sorted(ligands, key=lambda l: l["nom"])[:arguments.limite]

    travail = (Path(arguments.travail).resolve() if arguments.travail
               else AMARRAGE / cible / jeu / f"m_{boite.marge:g}")
    print(f"--- {cible} / {jeu} / m = {boite.marge:g} ---")
    print(f"  boîte lue de {_court(manifeste_boite)}")
    print(f"  travail dans {_court(travail)}")

    lot = vina.amarrer_lot(ligands, recepteur, boite, parametres, travail)

    affinites = [r["affinite_kcal_mol"] for r in lot["resultats"] if r.get("conclu")]
    contenu = {
        "schema": SCHEMA,
        "etape": "4 — amarrage",
        "cible": cible,
        "jeu": jeu,
        "marge_boite_angstroms": boite.marge,
        "source_de_la_boite": {
            "manifeste": _court(manifeste_boite),
            "sha256": empreinte_fichier(manifeste_boite),
        },
        "recepteur": {
            "chemin": str(recepteur.relative_to(RACINE)),
            "sha256": empreinte_fichier(recepteur),
        },
        "ligands": {
            "index": str((LIGANDS / cible / jeu / "molecules.json").relative_to(RACINE)),
            "sha256_index": empreinte_fichier(LIGANDS / cible / jeu / "molecules.json"),
            "n_ligands": len(ligands),
            "n_ligands_du_jeu": n_total,
            "limite_appliquee": arguments.limite,
            "essai": arguments.limite is not None,
            "commentaire_limite": (
                "MANIFESTE D'ESSAI : seuls les premiers ligands du jeu ont été "
                "amarrés. Il ne décrit pas un amarrage du jeu complet et ne doit "
                "pas être consommé comme tel."
            ) if arguments.limite is not None else None,
        },
        "amarrage": {k: v for k, v in lot.items() if k != "resultats"},
        "affinites_kcal_mol": {
            "n": len(affinites),
            "minimale": min(affinites) if affinites else None,
            "maximale": max(affinites) if affinites else None,
            "moyenne": round(sum(affinites) / len(affinites), 4) if affinites else None,
        },
        "aucune_auc_ici": (
            "Ce script produit des scores, pas de métrique. L'AUC de réglage est "
            "calculée par balayer_marge.py et l'AUC opposable par l'étape 7 : les "
            "mêler ici ferait passer un chiffre de réglage pour un résultat."
        ),
        "graine_employee": parametres.graine,
        "graine_de_production": configuration.parametres.graine,
        "provenance": Provenance(
            script=Path(__file__), graine=parametres.graine,
            configurations=[CONFIG, GEL],
        ).en_dict(),
    }
    mf.ecrire(travail, contenu)

    sortie = dossier_de_resultat(
        f"amarrage/{cible}", empreinte_config=empreinte_fichier(CONFIG))
    Provenance(script=Path(__file__), graine=parametres.graine,
               configurations=[CONFIG, GEL]).ecrire(sortie)
    ecrire_json(sortie / "rapport.json", {
        "cible": cible, "jeu": jeu, "marge": boite.marge,
        "travail": _court(travail),
        "amarrage": {k: v for k, v in lot.items()
                     if k not in ("resultats", "echecs")},
        "code_retour": 0,
    })
    print(f"\n  rapport : {sortie.relative_to(RACINE)}/rapport.json")

    return Conclusion(
        verdict="AMARRE",
        message=(
            f"{lot['n_conclus']} amarrage(s) abouti(s), {lot['n_echecs']} échec(s) "
            f"consigné(s) sur {lot['n_ligands']} ligand(s)"
            + (f" ; {lot['n_deja_amarres']} repris d'un passage antérieur."
               if lot["reprise"] else ".")
        ),
        favorable=True,
        details={"marge": boite.marge, "travail": str(travail)},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
