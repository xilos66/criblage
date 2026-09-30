#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Diagnostic du §8 : variabilité stochastique du chercheur de Vina.

**Ce n'est pas une étape du pipeline**, c'est un diagnostic. Le nom est sans
numéro pour cette raison.

Le gel pose cinq réexécutions à graines distinctes et consignées, mesure
l'écart-type de l'AUC entre elles, et prescrit : *si l'écart-type dépasse la
demi-largeur de l'IC bootstrap, l'exhaustivité de Vina est insuffisante et doit
être relevée.*

Portée fixée par l'interprétation du 2026-09-26 : la clause prescrivant un
**réglage**, elle s'exerce sur la seule cible de développement, sur le
sous-échantillon 3:1, et sur l'AUC du score brut de l'étape 4. Son verdict
s'applique ensuite aux trois cibles.

Les cinq graines sont **déclarées avant lancement** dans `config/amarrage.json`,
non tirées en cours de route, et la ligne de commande de l'étape 4 refuse toute
graine hors de cette liste. Une graine choisie après avoir vu un résultat serait
un tirage parmi des tirages.

Les deux termes du critère portent sur **la même population**, comme
l'interprétation l'exige : σ entre les cinq réexécutions du sous-échantillon, et
demi-largeur d'IC de ce même sous-échantillon.

La première graine est celle du balayage : ce passage donne donc au passage un
**contrôle de déterminisme** — même graine, même nombre de fils, mêmes scores
attendus qu'à `m` = 6,5 du balayage.
"""

from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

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
from criblage.validation.metriques_reglage import (  # noqa: E402
    SCORE_ECHEC,
    agreger_par_parente,
    auc_du_balayage,
    ic_bootstrap_pour_diagnostic,
)

CIBLES = RACINE / "data" / "cible"
LIGANDS = RACINE / "data" / "ligands"
TRAVAIL = RACINE / "data" / "reproductibilite_amarrage"
BALAYAGE = RACINE / "data" / "balayage_marge"
GEL = RACINE / "protocoles" / "07_validation.gel.json"


def echecs_amont(cible: str, jeu: str) -> tuple[list[dict[str, Any]], int]:
    """Échecs de l'étape 2 et nombre de parentes attendu. Voir §5."""
    chemin = LIGANDS / cible / jeu / "MANIFESTE.json"
    if not chemin.is_file():
        raise DonneeIntrouvable(
            f"manifeste de l'étape 2 absent : {chemin.relative_to(RACINE)}"
        )
    contenu = json.loads(chemin.read_text(encoding="utf-8"))
    echecs = [{"identifiant": e["identifiant"], "classe": e["classe"]}
              for e in contenu.get("echecs", [])]
    attendu = contenu.get("sous_echantillon", {}).get("n_total")
    if not isinstance(attendu, int):
        raise ErreurConformite(f"{chemin.name} : effectif du sous-échantillon illisible")
    return echecs, attendu


def amarrer(cible: str, jeu: str, graine: int, travail: Path) -> None:
    """Délègue à l'étape 4, pour que le diagnostic mesure ce que le pipeline fait."""
    commande = [
        sys.executable, "-u", str(RACINE / "scripts" / "04_amarrer.py"),
        "--cible", cible, "--jeu", jeu, "--graine", str(graine),
        "--travail", str(travail),
    ]
    execution = subprocess.run(commande, check=False)
    if execution.returncode != 0:
        raise ErreurConformite(
            f"l'amarrage sort en code {execution.returncode} pour la graine {graine}",
            remede="le diagnostic ne poursuit pas sur un amarrage qui n'a pas conclu",
            details={"commande": commande},
        )


def lire_scores(travail: Path) -> list[dict[str, Any]]:
    resultats = sorted((travail / "resultats").glob("*.json"))
    if not resultats:
        raise ErreurConformite(f"aucun résultat d'amarrage dans {travail}")
    return [json.loads(p.read_text(encoding="utf-8")) for p in resultats]


def controle_determinisme(scores: list[dict[str, Any]], graine: int,
                          graine_production: int) -> dict[str, Any]:
    """Compare à l'amarrage du balayage, à graine égale. Gratuit et informatif."""
    if graine != graine_production:
        return {"applicable": False,
                "motif": f"graine {graine} distincte de celle du balayage"}
    reference = BALAYAGE / "esr1" / "sous_echantillon_3_1" / "m_6.5" / "amarrage"
    if not (reference / "resultats").is_dir():
        return {"applicable": False, "motif": "amarrage du balayage introuvable"}

    attendus = {r["nom"]: r.get("affinite_kcal_mol") for r in lire_scores(reference)}
    obtenus = {r["nom"]: r.get("affinite_kcal_mol") for r in scores}
    communs = sorted(set(attendus) & set(obtenus))
    ecarts = [{"nom": n, "balayage": attendus[n], "diagnostic": obtenus[n]}
              for n in communs if attendus[n] != obtenus[n]]
    # BLOQUANT depuis le 2026-09-30. Une divergence à graine, nombre de fils et
    # boîte égaux signifie que la reproductibilité annoncée est fausse : il n'y a
    # rien à sauver en poursuivant, et le diagnostic du §8 perdrait son sens,
    # puisqu'il mesure une variabilité entre graines sur l'hypothèse qu'à graine
    # égale il n'y en a aucune.
    if ecarts:
        raise ErreurConformite(
            f"{len(ecarts)} score(s) divergent(s) à graine, cœurs et boîte égaux, "
            f"sur {len(communs)} comparé(s)",
            remede=(
                "la reproductibilité annoncée n'est pas obtenue. Le diagnostic du "
                "§8 mesure une variabilité ENTRE graines en supposant qu'à graine "
                "égale il n'y en a aucune : cette hypothèse étant fausse, son "
                "résultat n'a plus de sens. Vérifier que la graine est bien passée "
                "à chaque amarrage et qu'un seul fil est employé."
            ),
            details={"reference": str(reference.relative_to(RACINE)),
                     "exemples": ecarts[:5]},
        )
    return {
        "applicable": True,
        "reference": str(reference.relative_to(RACINE)),
        "n_compares": len(communs),
        "n_identiques": len(communs) - len(ecarts),
        "n_divergents": len(ecarts),
        "deterministe": True,
        "bloquant_depuis": "2026-09-30",
        "portee": (
            "Même graine, même nombre de fils, même boîte : les scores doivent être "
            "identiques. Une divergence signalerait que la reproductibilité "
            "annoncée n'est pas obtenue, ce qu'aucune autre mesure ne montrerait."
        ),
    }


def analyser_arguments(graines: tuple[int, ...]) -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description="Diagnostic du §8 : cinq réexécutions à graines déclarées. "
                    "Les graines sont lues de config/amarrage.json, non choisies ici."
    )
    analyseur.add_argument("--graines", nargs="+", type=int, default=None, metavar="G",
                           help=f"sous-ensemble des graines déclarées {list(graines)} ; "
                                "toute autre valeur est refusée")
    return analyseur.parse_args()


def principal() -> Conclusion:
    gel = charger_gel()
    verifier_accord_avec_le_gel(gel)
    configuration = charger(gel)
    for avertissement in configuration.avertissements:
        print(f"RÉSERVE : {avertissement}")

    bloc = configuration.reproductibilite
    if bloc is None:
        raise ErreurConfiguration(
            "aucun bloc « reproductibilite_amarrage » en configuration",
            remede="le diagnostic du §8 exige des graines déclarées d'avance",
        )
    arguments = analyser_arguments(bloc.graines)
    demandees = tuple(arguments.graines) if arguments.graines else bloc.graines
    inconnues = [g for g in demandees if g not in bloc.graines]
    if inconnues:
        raise ErreurConfiguration(
            f"graine(s) non déclarée(s) : {inconnues}",
            remede=f"graines déclarées : {list(bloc.graines)}",
        )

    cible, jeu = bloc.cible, bloc.jeu
    boite = CIBLES / cible / "MANIFESTE.json"
    if not boite.is_file():
        raise DonneeIntrouvable(f"{cible} : manifeste de l'étape 1 absent")
    marge = json.loads(boite.read_text(encoding="utf-8"))["parametres"][
        "marge_boite_angstroms"]
    echecs, n_attendu = echecs_amont(cible, jeu)

    print(f"--- diagnostic du §8 : {cible} / {jeu} / m = {marge} Å ---")
    print(f"  {len(demandees)} réexécution(s), graines déclarées {list(demandees)}")
    print(f"  {len(echecs)} échec(s) d'engendrement transmis ; "
          f"{n_attendu} parentes attendues")

    par_graine: dict[str, Any] = {}
    aucs: list[float] = []
    for graine in demandees:
        print(f"\n===== graine {graine} =====")
        travail = TRAVAIL / cible / jeu / f"graine_{graine}"
        amarrer(cible, jeu, graine, travail)
        scores = lire_scores(travail)
        mesure = auc_du_balayage(scores, echecs, n_attendu)
        determinisme = controle_determinisme(scores, graine,
                                            configuration.parametres.graine)
        aucs.append(mesure["auc"])
        par_graine[str(graine)] = {
            "graine": graine, "travail": str(travail.relative_to(RACINE)),
            "auc": mesure["auc"], "mesure": mesure,
            "controle_determinisme": determinisme,
        }
        print(f"  AUC : {mesure['auc']:.6f}")
        if determinisme.get("applicable"):
            print(f"  déterminisme contre le balayage : "
                  f"{determinisme['n_identiques']}/{determinisme['n_compares']} "
                  f"scores identiques — {'CONFORME' if determinisme['deterministe'] else 'DIVERGENCE'}")

    if len(aucs) < 2:
        raise ErreurConformite(
            f"{len(aucs)} réexécution(s) : un écart-type demande au moins deux valeurs"
        )
    ecart_type = statistics.stdev(aucs)

    # Second terme du critère, sur la MÊME population.
    premiere = str(demandees[0])
    parentes = agreger_par_parente(
        lire_scores(TRAVAIL / cible / jeu / f"graine_{demandees[0]}"), echecs
    )["parentes"]
    ic = ic_bootstrap_pour_diagnostic(
        [p["score"] for p in parentes if p["classe"] == "actif"],
        [p["score"] for p in parentes if p["classe"] == "leurre"],
        bloc.bootstrap["n_replicats"], bloc.bootstrap["niveau_ic"],
        bloc.bootstrap["graine"],
    )
    demi_largeur = ic["demi_largeur"]
    insuffisante = ecart_type > demi_largeur

    contenu = {
        "schema": "criblage/diagnostic-reproductibilite/1",
        "objet": "diagnostic du §8 — variabilité stochastique du chercheur de Vina",
        "cible": cible, "jeu": jeu, "marge_boite_angstroms": marge,
        "portee": (
            "Interprétation du 2026-09-26 : la clause du §8 prescrivant un réglage, "
            "elle s'exerce sur la seule cible de développement, sur le "
            "sous-échantillon 3:1, et sur l'AUC du score brut de l'étape 4. Son "
            "verdict s'applique ensuite aux trois cibles."
        ),
        "graines_declarees": list(bloc.graines),
        "graines_employees": list(demandees),
        "n_reexecutions": len(demandees),
        "auc_par_graine": {g: b["auc"] for g, b in par_graine.items()},
        "critere_du_gel": {
            "regle": gel["reproductibilite_amarrage"]["regle"],
            "ecart_type_auc_entre_reexecutions": round(ecart_type, 6),
            "demi_largeur_ic_bootstrap": demi_largeur,
            "rapport_ecart_type_sur_demi_largeur": round(ecart_type / demi_largeur, 4)
            if demi_largeur else None,
            "exhaustivite_insuffisante": insuffisante,
            "exhaustivite_employee": configuration.parametres.exhaustivite,
            "les_deux_termes_sur_la_meme_population": True,
            "commentaire": (
                "Les deux grandeurs portent sur le même sous-échantillon, comme "
                "l'interprétation du 2026-09-26 l'exige : comparer un σ mesuré sur "
                "un jeu à un IC calculé sur un autre comparerait deux populations."
            ),
        },
        "ic_bootstrap": ic,
        "dispersion": {
            "auc_minimale": min(aucs), "auc_maximale": max(aucs),
            "auc_moyenne": round(statistics.fmean(aucs), 6),
            "etendue": round(max(aucs) - min(aucs), 6),
        },
        "par_graine": par_graine,
        "limites_declarees": [
            "Le diagnostic porte sur le sous-échantillon 3:1, non sur le jeu "
            "complet : σ y est mesuré sur 1 532 parentes quand le verdict en "
            "comptera 21 068 pour esr1. Rien n'établit que σ s'y conserve.",
            "Il porte sur l'AUC du score Vina brut, non sur le classement consensus "
            "des étapes 5 et 6, qui n'existent pas.",
            "La demi-largeur d'IC employée est celle du sous-échantillon. Elle n'est "
            "pas l'IC du verdict, qui sera calculé sur le jeu complet avec contrôle "
            "BCa, lignes de base et métriques secondaires.",
        ],
        "provenance": Provenance(
            script=Path(__file__), graine=configuration.parametres.graine,
            configurations=[CONFIG, GEL],
            complements={"graines_reexecutions": list(demandees),
                         "graine_bootstrap": bloc.bootstrap["graine"]},
        ).en_dict(),
    }

    dossier = TRAVAIL / cible / jeu
    mf.ecrire(dossier, contenu)
    sortie = dossier_de_resultat(f"reproductibilite/{cible}",
                                 empreinte_config=empreinte_fichier(CONFIG))
    Provenance(script=Path(__file__), graine=configuration.parametres.graine,
               configurations=[CONFIG, GEL]).ecrire(sortie)
    ecrire_json(sortie / "rapport.json", contenu)

    print("\n===== critère du §8 =====")
    for g in demandees:
        print(f"  graine {g} : AUC {par_graine[str(g)]['auc']:.6f}")
    print(f"  σ(AUC) entre réexécutions        : {ecart_type:.6f}")
    print(f"  demi-largeur de l'IC bootstrap   : {demi_largeur:.6f}")
    print(f"  rapport σ / demi-largeur         : {ecart_type / demi_largeur:.4f}")
    print(f"  exhaustivité insuffisante ?      : {'OUI' if insuffisante else 'NON'}")
    print(f"\nrapport : {sortie.relative_to(RACINE)}/rapport.json")

    return Conclusion(
        verdict="EXHAUSTIVITE_INSUFFISANTE" if insuffisante else "EXHAUSTIVITE_SUFFISANTE",
        message=(
            f"σ(AUC) = {ecart_type:.6f} sur {len(demandees)} réexécutions, "
            f"demi-largeur d'IC = {demi_largeur:.6f}. "
            + ("σ dépasse la demi-largeur : le gel prescrit de relever "
               "l'exhaustivité de Vina." if insuffisante else
               "σ reste sous la demi-largeur : le gel ne prescrit aucun relèvement.")
        ),
        favorable=not insuffisante,
        details={"ecart_type": ecart_type, "demi_largeur": demi_largeur,
                 "auc_par_graine": {g: b["auc"] for g, b in par_graine.items()}},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
