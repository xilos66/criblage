#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Déclare au registre un passage à venir sur une cible d'étalonnage (§10.4).

**Ce script existe parce que `07_valider.py` ne doit pas écrire sa propre
autorisation.** Un script qui inscrirait lui-même l'entrée de registre que le
§10.6 lui réclame ne serait pas contraint : il suffirait de relancer pour que
l'autorisation apparaisse. La déclaration est donc un acte distinct, antérieur,
et portant un motif écrit à la main.

La déclaration enregistre les empreintes du pipeline **à l'instant où elle est
faite**. Si la configuration change ensuite, la déclaration ne vaut plus pour le
passage, et le §10.6 refusera : c'est voulu.

Codes retour : voir `src/criblage/erreurs.py`.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.erreurs import Conclusion, executer  # noqa: E402
from criblage.validation import discipline  # noqa: E402


def analyser() -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description=(
            "Déclare un passage à venir. Porte sur CE QUI sera fait et "
            "POURQUOI, jamais sur la manière."
        )
    )
    analyseur.add_argument("--cible", required=True)
    analyseur.add_argument("--nature", required=True, choices=discipline.NATURES,
                           help="« verdict » produit un verdict.json ; "
                                "« diagnostic » n'en produit pas et ne consomme "
                                "pas le passage unique du §10.3")
    analyseur.add_argument("--motif", required=True,
                           help="motif écrit, d'au moins vingt caractères : il "
                                "doit permettre de contester la décision plus "
                                "tard, ce qui est sa seule raison d'être")
    return analyseur.parse_args()


def principal() -> Conclusion:
    arguments = analyser()
    empreintes = discipline.empreintes_du_pipeline()
    declaration = discipline.declarer_passage(
        arguments.cible, arguments.nature, arguments.motif, empreintes)

    print(f"déclaration inscrite dans {discipline.REGISTRE_JSON.name}")
    print(f"  cible    : {declaration['cible']}")
    print(f"  nature   : {declaration['nature']}")
    print(f"  empreinte: {declaration['empreinte_globale'][:16]}…")
    for groupe, condense in sorted(declaration["empreintes_par_groupe"].items()):
        print(f"    {groupe:16s} {condense[:12]}…")
    print("\nATTENTION : cette déclaration ne vaut que pour cette empreinte. "
          "Toute modification de la configuration ou du code la périme, et le "
          "§10.6 refusera le passage.")
    print("Porter aussi une ligne datée dans journal/evaluations.md : le "
          "registre JSON fait foi pour le code, le Markdown pour le lecteur.")

    return Conclusion(
        verdict="PASSAGE_DECLARE",
        message=(f"passage « {declaration['nature']} » déclaré sur "
                 f"{declaration['cible']}"),
        favorable=True,
        details=declaration,
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
