#!/usr/bin/env python3
"""Vérification obligatoire de fin du point 4 — effectifs contre l'inventaire.

Les populations produites par les points 1 à 4 de `08_valider_externe.py`
doivent reproduire EXACTEMENT les effectifs de
`journal/inventaire_adaptyv_egfr.md`. Ce script les confronte un par un.

Il ne calcule AUCUNE AUC, aucun intervalle, aucune métrique : il compte des
designs. Il est séparé de `08_valider_externe.py` parce que celui-ci refuse de
s'exécuter tant que le gel est en `redaction`, et parce qu'un vérificateur
d'effectifs n'est pas un passage de validation : il n'écrit aucun `verdict.json`
et ne consomme pas le passage déclaré au registre.

**Si un chiffre diffère, même d'une unité, ce script le rapporte et sort en
code 1. Le code n'est pas retouché pour faire tomber les comptes juste** : un
écart signale un défaut du chargement, un défaut de l'inventaire, ou une clause
du gel qui ne dit pas ce qu'on croyait. L'écart est un résultat.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

DEPOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(DEPOT / "src"))

from criblage.erreurs import Echec  # noqa: E402


# Effectifs attendus, recopiés de journal/inventaire_adaptyv_egfr.md, section 7.
ATTENDU = {
    "R1": {
        "n_evalues": 127,
        "principale_positifs": 8,
        "principale_negatifs": 119,
        "sensibilite_positifs": 5,
        "sensibilite_negatifs": 122,
        "exclus_cas_a": 55,
        "exclus_cas_b": 20,
    },
    "R2": {
        "n_evalues": 380,
        "principale_positifs": 55,
        "principale_negatifs": 325,
        "sensibilite_positifs": 46,
        "sensibilite_negatifs": 334,
        "exclus_cas_a": 22,
        "exclus_cas_b": 0,
    },
}


def charger_module():
    chemin = DEPOT / "scripts" / "08_valider_externe.py"
    spec = importlib.util.spec_from_file_location("valider_externe_08", chemin)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def obtenus(module, tour: str) -> dict:
    # La table des colonnes de jointure est lue du gel : le vérificateur le
    # charge donc, sans passer par les quatre contrôles du point d'entrée.
    gel = json.loads(
        (DEPOT / "protocoles" / "08_validation_externe.gel.json").read_text(encoding="utf-8")
    )
    charges = module.charger_tour(tour)
    jointure = module.joindre_tour(tour, charges, gel)
    if tour == "R1":
        classement = module.classer_designs_r1(charges["result"], charges["replicate"])
    else:
        classement = module.classer_designs_r2(charges["result"])
    pop = module.populations(tour, charges["result"], classement, gel)
    return {
        "n_evalues": pop["n_evalues"],
        "principale_positifs": pop["regle_principale"]["n_positifs"],
        "principale_negatifs": pop["regle_principale"]["n_negatifs"],
        "sensibilite_positifs": pop["sensibilite_kd_strict"]["n_positifs"],
        "sensibilite_negatifs": pop["sensibilite_kd_strict"]["n_negatifs"],
        "exclus_cas_a": pop["exclus"]["cas_a"],
        "exclus_cas_b": pop["exclus"]["cas_b"],
        "_pop": pop,
        "_jointure": jointure,
    }


def main() -> int:
    module = charger_module()
    ecarts: list[str] = []

    for tour in ("R1", "R2"):
        print("=" * 78)
        print("TOUR %s" % tour)
        print("=" * 78)
        try:
            resultat = obtenus(module, tour)
        except Echec as echec:
            print("  [%s] %s" % (echec.nom, echec.message))
            if echec.details:
                print("  détails : %s" % echec.details)
            ecarts.append("%s : arrêt en %s" % (tour, echec.nom))
            print()
            continue

        pop = resultat.pop("_pop")
        jointure = resultat.pop("_jointure")

        print("  %-28s %10s %10s   %s" % ("effectif", "attendu", "obtenu", ""))
        print("  " + "-" * 62)
        for cle, attendu in ATTENDU[tour].items():
            obtenu = resultat[cle]
            conforme = obtenu == attendu
            marque = "OK" if conforme else "*** ÉCART de %+d ***" % (obtenu - attendu)
            print("  %-28s %10d %10d   %s" % (cle, attendu, obtenu, marque))
            if not conforme:
                ecarts.append("%s/%s : attendu %d, obtenu %d" % (tour, cle, attendu, obtenu))

        print()
        print("  designs distribués : %d" % pop["n_designs_distribues"])
        print("  censurés à 1,0e-5 parmi les évalués : %d"
              % pop["sensibilite_kd_strict"]["n_censures_au_seuil"])
        print("  designs sans aucun réplicat : %d" % pop["exclus"]["sans_replicat"])
        print("  somme évalués + cas a + cas b + sans réplicat = %d"
              % (pop["n_evalues"] + pop["exclus"]["cas_a"] + pop["exclus"]["cas_b"]
                 + pop["exclus"]["sans_replicat"]))
        print()
        print("  couverture par fichier (designs du tour non couverts) :")
        for role, infos in sorted(jointure["couverture"].items()):
            print("    %-28s %4d identifiants, %4d non couverts"
                  % (role, infos["n_identifiants"], infos["n_designs_non_couverts"]))

        print("  designs sur UN SEUL réplicat mesuré, par classe : %s"
              % pop["n_designs_sur_un_seul_replicat_mesure_par_classe"])
        marqueurs = pop["marqueurs"]
        print()
        print("  designs portant un marqueur : %d" % len(marqueurs))
        groupes: dict[str, list[str]] = {}
        for nom, marques in marqueurs.items():
            for marque in marques:
                groupes.setdefault(marque, []).append(nom)
        for marque, noms in sorted(groupes.items()):
            print("    %-46s %3d design(s)" % (marque, len(noms)))
            for nom in noms[:3]:
                print("        %s" % nom[:62])
        print()

    print("=" * 78)
    print("AMENDEMENTS DU POINT 4 — tranchés au gel en version 0.9.0")
    print("=" * 78)
    print("  A  nc_adjusted_expression gouverne ; divergence avec binding -> CONFORMITE")
    print("  B  un seul réplicat mesuré : concordant par défaut, et compté au verdict")
    print("  C  seuil de la sensibilité kd au niveau DESIGN")
    print("  D  un design exclu n'est jamais positif sous la sensibilité")
    print()
    print("  Une clause qui ne mord pas sur ce jeu n'est pas pour autant résolue :")
    print("  A, C et D sont sans effet sur les effectifs, un autre jeu les ferait mordre.")
    print()

    if ecarts:
        print("ÉCARTS : %d" % len(ecarts))
        for e in ecarts:
            print("  - %s" % e)
        print()
        print("Le code N'EST PAS retouché pour faire tomber les comptes juste.")
        return 1
    print("Tous les effectifs attendus sont reproduits exactement.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
