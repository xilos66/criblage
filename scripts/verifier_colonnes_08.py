#!/usr/bin/env python3
"""Vérifie les listes de colonnes de l'étape 8 — SANS calculer aucune AUC.

Ce diagnostic répond aux questions vérifiables avant le gel :

  - les listes lues du gel comptent-elles 26 colonnes en R1 et 50 en R2 ?
  - chaque colonne déclarée correspond-elle à un fichier chargé ET à une colonne
    réellement présente dans l'en-tête de ce fichier ? combien se résolvent ?
  - chaque colonne a-t-elle une direction déclarée PAR COLONNE ?

Il est TOLÉRANT là où `colonnes_du_gel` est strict : il ne s'arrête pas au
premier défaut, il les compte tous, pour que leur nombre soit connu. Le script de
validation reste strict et sort en CONFIGURATION, ce qui est le comportement
voulu — ici on mesure l'ampleur du défaut, on ne le contourne pas.

Aucune AUC, aucun intervalle, aucune métrique : seulement des noms de colonnes
confrontés à des en-têtes de fichiers.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

DEPOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(DEPOT / "src"))

from criblage.erreurs import Echec  # noqa: E402

ATTENDU_PAR_TOUR = {"R1": 26, "R2": 50}
_MODULE = None
DIRECTIONS_ADMISES = ("plus_grand_est_mieux", "plus_petit_est_mieux")


def charger_module():
    chemin = DEPOT / "scripts" / "08_valider_externe.py"
    spec = importlib.util.spec_from_file_location("valider_externe_08", chemin)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def module_fichiers(tour):
    return _MODULE.FICHIERS_PAR_TOUR[tour]


def declarees(gel: dict, tour: str) -> list[dict]:
    """Toutes les colonnes déclarées au gel, avec leur direction TELLE QU'ELLE EST.

    Depuis la version 0.11.0 toutes les familles ont la MÊME forme : chaque
    entrée porte `nom`, `fichier` et `direction`. Cette fonction n'exige pas que
    la direction soit lisible — la valeur brute est conservée pour être jugée
    ensuite, et c'est ce qui permet de compter les défauts au lieu de s'arrêter
    au premier.
    """
    ce = gel["colonnes_evaluees"]
    nl = ce["normalisation_par_la_longueur"]
    sortie: list[dict] = []

    def ajouter(entree, famille, derivee=False, role_force=None, cible=None):
        role = role_force
        if role is None:
            for r, chemin in module_fichiers(tour).items():
                if entree.get("fichier") == chemin:
                    role = r
                    break
        sortie.append({
            "nom": entree["nom"], "role": role, "famille": famille,
            "direction": entree.get("direction"), "derivee": derivee,
            "cible": cible if cible is not None else entree["nom"],
            "fichier_au_gel": entree.get("fichier"),
        })

    if tour == "R1":
        for e in ce["liste_r1"]["colonnes"]:
            ajouter(e, "r1_distribuee")
        for e in nl["colonnes_derivees_r1"]["colonnes"]:
            ajouter(e, "r1_derivee", True, cible=e["nom"][: -len("_par_residu")])
    else:
        for e in ce["liste_r2"]["colonnes_alphafold_et_esm"]:
            ajouter(e, "r2_af_esm")
        dirs = ce["liste_r2"]["destress_directions"]
        exclues = ce["liste_r2"]["destress_colonnes_exclues_par_fichier"]
        for role in ("destress_binder_only", "destress_binder_with_egfr"):
            chemin = module_fichiers(tour)[role]
            for nom in ce["liste_r2"]["colonnes_destress"]:
                if nom in exclues.get(chemin, []):
                    continue
                ajouter({"nom": nom, "fichier": chemin, "direction": dirs.get(nom)},
                        "r2_destress", role_force=role)
        for e in ce["liste_r2"]["colonnes_foldseek"]:
            ajouter(e, "r2_foldseek")
        for e in nl["colonnes_derivees_r2"]:
            ajouter(e, "r2_derivee", True, cible=e.get("colonne_brute_associee"))
    return sortie


def main() -> int:
    global _MODULE
    module = charger_module()
    _MODULE = module
    gel = json.loads(
        (DEPOT / "protocoles" / "08_validation_externe.gel.json").read_text(encoding="utf-8")
    )
    defauts: list[str] = []

    for tour in ("R1", "R2"):
        print("=" * 78)
        print("TOUR %s" % tour)
        print("=" * 78)
        colonnes = declarees(gel, tour)
        attendu = ATTENDU_PAR_TOUR[tour]
        au_gel = gel["colonnes_evaluees"]["liste_%s" % tour.lower()]["nombre_de_colonnes"]
        conforme = len(colonnes) == attendu == au_gel
        print("  colonnes assemblées depuis le gel : %d  (attendu %d, déclaré au gel %d)  %s"
              % (len(colonnes), attendu, au_gel, "OK" if conforme else "*** ÉCART ***"))
        if not conforme:
            defauts.append("%s : %d colonnes pour %d attendues" % (tour, len(colonnes), attendu))

        charges = module.charger_tour(tour)
        entetes = {role: set(lignes[0]) if lignes else set()
                   for role, lignes in charges.items()}

        resolues, non_resolues = [], []
        avec_direction, sans_direction = [], []
        for c in colonnes:
            if c["role"] is not None and c["role"] in entetes and c["cible"] in entetes[c["role"]]:
                resolues.append(c)
            else:
                non_resolues.append(c)
            if c["direction"] in DIRECTIONS_ADMISES:
                avec_direction.append(c)
            else:
                sans_direction.append(c)

        print()
        print("  NOMS — colonnes dont le nom se résout dans son fichier : %d / %d  %s"
              % (len(resolues), len(colonnes), "OK" if not non_resolues else "*** %d NON RÉSOLUES ***" % len(non_resolues)))
        for c in non_resolues[:8]:
            motif = ("champ `fichier` illisible : %r" % c.get("fichier_au_gel")[:60]
                     if c["role"] is None else "colonne absente du fichier %s" % c["role"])
            print("      %-30s %s" % (c["nom"], motif))
        if non_resolues:
            defauts.append("%s : %d colonne(s) non résolue(s)" % (tour, len(non_resolues)))

        print()
        print("  DIRECTIONS — colonnes à direction lisible PAR COLONNE : %d / %d  %s"
              % (len(avec_direction), len(colonnes),
                 "OK" if not sans_direction else "*** %d SANS ***" % len(sans_direction)))
        par_famille: dict[str, int] = {}
        for c in sans_direction:
            par_famille[c["famille"]] = par_famille.get(c["famille"], 0) + 1
        for famille, n in sorted(par_famille.items()):
            print("      %-20s %3d colonne(s) sans direction par colonne" % (famille, n))
        if sans_direction:
            defauts.append("%s : %d colonne(s) sans direction par colonne" % (tour, len(sans_direction)))

        print()
        print("  le lecteur STRICT du script sur ce tour :")
        try:
            module.colonnes_du_gel(gel, tour)
            print("      passe — %d colonnes" % len(colonnes))
        except Echec as echec:
            print("      [%s] code %d — %s" % (echec.nom, echec.code, echec.message))
        print()

    print("=" * 78)
    if defauts:
        print("DÉFAUTS : %d" % len(defauts))
        for d in defauts:
            print("  - %s" % d)
        return 1
    print("Toutes les vérifications de colonnes passent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
