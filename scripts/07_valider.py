#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Étape 7 — Validation : le verdict, et les refus qui le précèdent.

**Ce script porte le critère de réussite du projet.** Il est écrit pour que les
conclusions qu'il rend soient contestables sur pièces, et pour qu'il refuse
plutôt que de conclure à moitié.

Ordre d'exécution, et il n'est pas indifférent :

1. **§0** — empreintes du gel et du protocole, cohérence entre les deux, statut
   du gel pour le rôle de la cible. Un écart arrête ici, avant tout calcul.
2. **§10.6** — empreintes du pipeline confrontées au registre. Un passage non
   déclaré sur cible d'étalonnage arrête ici, en code 7.
3. **lignes de base** — calculées et conservées **avant** l'AUC du pipeline,
   comme le §8 l'exige. Dans un script déterministe la précaution est faible,
   mais elle rend un passage interrompu lisible et interdit de lire le résultat
   avant ses repères.
4. **métrique primaire**, incertitude, métriques secondaires, contrôles de biais.
5. **verdict** — une seule fonction décide, et le schéma de sortie est validé
   avant toute écriture.

**Codes retour.** 0 signifie « a conclu », quel que soit le sens : un ÉCHEC
sort en 0. Tout code non nul signifie « n'a pas pu conclure ». La distinction
n'est pas entre succès et échec, elle est entre conclure et ne pas pouvoir.

**Aucun paramètre ne s'ajuste en ligne de commande.** Les options portent sur ce
qui est traité — cible, jeu, dossier de rescoring — jamais sur la manière.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.erreurs import (  # noqa: E402
    Conclusion,
    DonneeIntrouvable,
    ErreurConfiguration,
    ErreurConformite,
    executer,
)
from criblage.provenance import (  # noqa: E402
    Provenance,
    chemin_lisible,
    dossier_de_resultat,
    empreinte_fichier,
)
from criblage.validation import (  # noqa: E402
    biais,
    discipline,
    gel as mod_gel,
    incertitude,
    lignes_base,
    metriques,
    noyau,
    verdict as mod_verdict,
)

CONFIG = RACINE / "config" / "validation.json"
GEL = RACINE / "protocoles" / "07_validation.gel.json"
LIGANDS = RACINE / "data" / "ligands"
REFERENCES = RACINE / "data" / "reference"
REPRODUCTIBILITE = RACINE / "resultats" / "reproductibilite"

FONCTIONS_ADMISES = ("vina", "vinardo", "consensus_rangs",
                     "consensus_centres_reduits")
CONSENSUS = ("consensus_rangs", "consensus_centres_reduits")


# --------------------------------------------------------------------------
# Configuration
# --------------------------------------------------------------------------

def charger_configuration() -> dict[str, Any]:
    try:
        configuration = json.loads(CONFIG.read_text(encoding="utf-8"))
    except FileNotFoundError as e:
        raise ErreurConfiguration(f"configuration absente : {CONFIG}") from e
    except json.JSONDecodeError as e:
        raise ErreurConfiguration(f"configuration illisible : {e}") from e

    parametres = configuration.get("parametres", {})
    fonction = parametres.get("fonction_de_classement")
    if fonction not in FONCTIONS_ADMISES:
        raise ErreurConfiguration(
            f"fonction_de_classement « {fonction} » hors des valeurs déclarées",
            remede=f"valeurs admises : {', '.join(FONCTIONS_ADMISES)}")
    if fonction in CONSENSUS:
        raise ErreurConfiguration(
            f"fonction_de_classement « {fonction} » demande l'étape 6, qui "
            "n'existe pas",
            remede=(
                "la règle déclarée le 2026-10-04 retient l'étape 6 si et "
                "seulement si la borne basse de l'IC 95 % du gain apparié "
                "dépasse 0,002626. Tant qu'elle n'a pas tranché, le pipeline "
                "est figé au rescoring Vina seul. Ce refus est préférable à un "
                "consensus improvisé ici : il rendrait le verdict dépendant "
                "d'un code écrit après avoir vu le besoin."
            ))
    return configuration


# --------------------------------------------------------------------------
# Lecture des relevés de rescoring
# --------------------------------------------------------------------------

def lire_rescoring(dossier: Path, fonction: str) -> dict[str, Any]:
    """Lit un relevé de rescoring par état. Refuse si le schéma a changé.

    Le schéma est vérifié et non supposé : *vérifier la présence d'une clé ne
    suffit pas, la forme change dès qu'une décision change.*
    """
    racine = dossier if dossier.name == "resultats" else dossier / "resultats"
    if not racine.is_dir():
        raise DonneeIntrouvable(
            f"relevés de rescoring introuvables ({racine})",
            remede="lancer scripts/05_rescorer.py, puis passer --rescoring")

    fichiers = sorted(racine.glob("*.json"))
    if not fichiers:
        raise DonneeIntrouvable(f"aucun relevé dans {racine}")

    etats: list[dict[str, Any]] = []
    bruts: list[dict[str, Any]] = []
    schemas: set[str] = set()
    for chemin in fichiers:
        releve = json.loads(chemin.read_text(encoding="utf-8"))
        schemas.add(releve.get("schema", ""))
        conclu = bool(releve.get("conclu"))
        bloc = (releve.get("par_fonction") or {}).get(fonction) or {}
        score = bloc.get("score_classement") if conclu else None
        affinite = releve.get("affinite_amarrage") if conclu else None

        commun = {"identifiant": releve["identifiant"],
                  "classe": releve["classe"],
                  "nom_fichier": releve.get("nom", chemin.stem)}
        etats.append({**commun, "conclu": conclu and score is not None,
                      "score_classement": score})
        bruts.append({**commun, "conclu": conclu and affinite is not None,
                      "score_classement": (-affinite if affinite is not None
                                           else None)})

    if schemas != {"criblage/resultat-rescoring/2"}:
        raise ErreurConformite(
            f"schéma de rescoring inattendu : {sorted(schemas)}",
            remede=(
                "le schéma des relevés est versionné et vérifié. Un schéma "
                "différent peut porter les mêmes clés avec une autre "
                "signification, et l'accepter ferait calculer un verdict sur "
                "une grandeur qui n'est plus la même."
            ))

    n_sans_score = sum(1 for e in etats if not e["conclu"])
    return {"etats": etats, "etats_vina_brut": bruts,
            "n_fichiers": len(fichiers),
            "n_etats_sans_score": n_sans_score,
            "racine": chemin_lisible(racine),
            "fonction_de_classement": fonction}


def lire_echecs_amont(cible: str, jeu: str) -> dict[str, Any]:
    """Échecs de l'étape 2 : molécules sans conformère. Jamais exclues (§5)."""
    chemin = LIGANDS / cible / jeu / "MANIFESTE.json"
    if not chemin.is_file():
        raise DonneeIntrouvable(
            f"{cible}/{jeu} : manifeste de l'étape 2 absent ({chemin})",
            remede=(
                "sans lui, les molécules sans conformère seraient invisibles, "
                "donc exclues du dénominateur — ce que le §5 interdit"))
    manifeste = json.loads(chemin.read_text(encoding="utf-8"))
    echecs = [{"identifiant": e["identifiant"], "classe": e["classe"]}
              for e in manifeste.get("echecs", [])]
    conservation = manifeste.get("conservation_des_molecules", {})
    return {"echecs": echecs, "manifeste": manifeste,
            "n_echecs": len(echecs),
            "n_lues": conservation.get("n_lues"),
            "effectifs_etape_0": conservation.get("effectifs_etape_0")}


def sigma_reexecutions(cible: str) -> dict[str, Any]:
    """σ(AUC) entre réexécutions, lu des résultats du diagnostic du §8.

    **Non recalculé ici.** Le dispositif de mesure est déclaré au journal le
    2026-10-05 : sous-échantillon 3:1 par cible, les deux termes du critère sur
    la même population. S'il n'a pas été mesuré pour cette cible, le champ est
    `null` **avec son motif** — ce qui rend la dépendance visible au lieu de la
    laisser passer pour une absence de variabilité.
    """
    dossier = REPRODUCTIBILITE / cible
    rapports = sorted(dossier.glob("*/rapport.json")) if dossier.is_dir() else []
    if not rapports:
        return {"valeur": None,
                "motif": (
                    f"le diagnostic du §8 n'a pas été exécuté sur « {cible} ». "
                    "Dispositif déclaré au journal le 2026-10-05 : "
                    "sous-échantillon 3:1, les deux termes du critère sur la "
                    "même population. Lancer "
                    "scripts/diagnostiquer_reproductibilite.py après avoir "
                    "déclaré le passage au registre.")}
    dernier = json.loads(rapports[-1].read_text(encoding="utf-8"))
    critere = dernier.get("critere_du_gel", {})
    return {
        "valeur": critere.get("ecart_type_auc_entre_reexecutions"),
        "demi_largeur_ic": critere.get("demi_largeur_ic_bootstrap"),
        "rapport": critere.get("rapport_ecart_type_sur_demi_largeur"),
        "jeu_du_diagnostic": dernier.get("jeu"),
        "n_reexecutions": dernier.get("n_reexecutions"),
        "source": chemin_lisible(rapports[-1]),
        "portee": (
            "mesuré sur le jeu que « jeu_du_diagnostic » nomme, non "
            "nécessairement sur le jeu du verdict. Les deux termes du critère "
            "portent sur la même population, interprétation du 2026-09-28."),
    }


# --------------------------------------------------------------------------
# Incertitude d'une population
# --------------------------------------------------------------------------

def encadrer(scores_actifs: list[float], scores_leurres: list[float],
             gel: dict[str, Any], graine: int,
             verifier_jackknife: bool) -> dict[str, Any]:
    """Bootstrap stratifié, BCa, et arbitrage des deux bornes basses."""
    bloc = gel["incertitude"]
    tirage = incertitude.bootstrap_stratifie(
        scores_actifs, scores_leurres,
        bloc["n_replicats"], bloc["niveau_ic"], graine)
    bca = incertitude.ic_bca(tirage, scores_actifs, scores_leurres)
    arbitrage = incertitude.arbitrer_bornes(tirage["percentile"], bca)

    releve = {
        "auc": tirage["auc_observee"],
        "percentile": tirage["percentile"],
        "bca": {k: v for k, v in bca.items() if k != "replicats"},
        "arbitrage": arbitrage,
        "n_replicats": tirage["n_replicats"],
        "niveau_ic": tirage["niveau_ic"],
        "graine": graine,
        "stratification": tirage["stratification"],
        "effectifs": tirage["effectifs"],
        "portee": (
            "le bootstrap capture la variabilité d'échantillonnage du jeu. Il "
            "ne capture PAS la variabilité stochastique de l'amarrage, mesurée "
            "séparément au §8. Les deux ne s'additionnent pas dans cet IC."),
    }
    if verifier_jackknife:
        releve["controle_du_jackknife"] = incertitude.verifier_jackknife_exact(
            scores_actifs, scores_leurres)
    return releve


# --------------------------------------------------------------------------
# Point d'entrée
# --------------------------------------------------------------------------

def analyser(connues: list[str]) -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description=(
            "Étape 7 : validation. Aucun paramètre ne s'ajuste ici — tout est "
            "dans le gel et dans config/validation.json, dont les empreintes "
            "sont consignées au verdict."
        )
    )
    analyseur.add_argument("--cible", required=True,
                           help=f"cibles connues du gel : {', '.join(connues)}")
    analyseur.add_argument("--jeu", required=True,
                           help="nom du dossier de jeu sous data/ligands/<cible>/")
    analyseur.add_argument("--rescoring", required=True, metavar="DOSSIER",
                           help="dossier des relevés de l'étape 5")
    return analyseur.parse_args()


def roles_du_gel(gel: dict[str, Any]) -> dict[str, str]:
    connues = {cle: "etalonnage" for cle in gel.get("cibles", {})}
    developpement = gel.get("discipline_evaluation", {}).get("cible_developpement")
    if developpement:
        connues[developpement] = "developpement"
    return connues


def principal() -> Conclusion:
    configuration = charger_configuration()
    parametres = configuration["parametres"]

    # --- 1. §0 : empreintes, cohérence, statut ---------------------------
    controle_gel = mod_gel.charger_gel_verifie()
    gel = controle_gel["gel"]
    roles = roles_du_gel(gel)
    arguments = analyser(sorted(roles))

    cible = arguments.cible
    if cible not in roles:
        raise ErreurConfiguration(
            f"cible « {cible} » inconnue du gel",
            remede=f"cibles du gel : {', '.join(sorted(roles))}")
    role = roles[cible]
    print(f"--- étape 7 : {cible} ({role}), jeu {arguments.jeu} ---")
    print(f"  protocole {controle_gel['version_protocole']}, gel "
          f"« {controle_gel['statut_gel']} » — quatre empreintes du §0 "
          f"concordent, document et gel aussi")
    statut = mod_gel.exiger_statut_gele(gel, cible, role)

    # --- 2. §10.6 : le registre ------------------------------------------
    empreintes = discipline.empreintes_du_pipeline()
    autorisation = discipline.verifier(cible, role, "verdict", empreintes)
    concordance = discipline.controler_concordance_des_registres()
    print(f"  §10.6 : {autorisation['motif_autorisation']}"
          f"{' — POST HOC' if autorisation['post_hoc'] else ''}")
    if concordance["alerte"]:
        print(f"  ALERTE [registres] {concordance['message']}")

    # --- 3. Lecture ------------------------------------------------------
    rescoring = lire_rescoring(Path(arguments.rescoring).resolve(),
                               parametres["fonction_de_classement"])
    amont = lire_echecs_amont(cible, arguments.jeu)
    reference_manifeste = json.loads(
        (REFERENCES / cible / "MANIFESTE.json").read_text(encoding="utf-8"))
    print(f"  {rescoring['n_fichiers']} relevé(s) de rescoring, "
          f"{amont['n_echecs']} échec(s) de l'étape 2 réinjecté(s) au pire rang")

    agrege = noyau.agreger_par_parente(rescoring["etats"], amont["echecs"])
    agrege_brut = noyau.agreger_par_parente(rescoring["etats_vina_brut"],
                                            amont["echecs"])
    attendu = (amont["effectifs_etape_0"] or {})
    n_attendu = (reference_manifeste.get("parentes") or {}).get("n_parentes")
    if n_attendu and agrege["n_parentes"] != n_attendu:
        raise ErreurConformite(
            f"{cible} : {agrege['n_parentes']} parente(s) au calcul, "
            f"{n_attendu} attendue(s) d'après l'étape 0",
            remede=(
                "une observation a disparu entre le jeu de référence et la "
                "métrique. Le §5 interdit d'exclure un échec : il compte aux "
                "effectifs et reçoit le rang le plus mauvais."),
            details={"obtenu": agrege["n_parentes"], "attendu": n_attendu,
                     "n_echecs_amont": amont["n_echecs"],
                     "effectifs_etape_0": attendu})

    etats_normalises = metriques.normaliser_etats(rescoring["etats"],
                                                  amont["echecs"])
    jeux = metriques.classements(agrege["parentes"], etats_normalises)
    sur_sous_echantillon = arguments.jeu != "complet"

    # Le gel est explicite : le sous-échantillon « ne sert JAMAIS à produire une
    # AUC opposable, que le gel calcule sur les effectifs bruts du jeu complet ».
    # Sur cible d'étalonnage, un tel passage consommerait le passage unique du
    # §10.3 pour un chiffre inopposable. Refus structural plutôt que règle écrite.
    if sur_sous_echantillon and role == "etalonnage":
        raise ErreurConformite(
            f"{cible} : cible d'étalonnage et jeu « {arguments.jeu} » non complet",
            remede=(
                "le gel réserve l'AUC opposable aux effectifs bruts du jeu "
                "complet. Un passage sur sous-échantillon d'une cible "
                "d'étalonnage produirait un chiffre inopposable tout en "
                "comptant au registre. Pour éprouver le code, employer la cible "
                "de développement."),
            details={"cible": cible, "role": role, "jeu": arguments.jeu})
    print(f"  dénominateurs : parente {jeux['parente']['n']}, "
          f"état {jeux['etat']['n']}, "
          f"parente dédupliquée {jeux['parente_dedupliquee']['n']}")

    # Non-régression du noyau, là où une valeur de comparaison existe.
    non_regression = None
    if cible == "esr1" and sur_sous_echantillon \
            and parametres["fonction_de_classement"] == "vina":
        actifs_bruts = [p["score"] for p in agrege_brut["parentes"]
                        if p["classe"] == "actif"]
        leurres_bruts = [p["score"] for p in agrege_brut["parentes"]
                         if p["classe"] == "leurre"]
        non_regression = noyau.controler_non_regression(actifs_bruts, leurres_bruts)
        print(f"  non-régression du noyau : AUC du score brut "
              f"{non_regression['auc_recalculee']:.6f}, concorde")

    # --- 4. Lignes de base, AVANT l'AUC du pipeline (§8) ----------------
    print("  lignes de base (§8), calculées avant l'AUC du pipeline…")
    # La population des lignes de base est EXACTEMENT celle de la métrique
    # primaire. Sans cette restriction, un passage sur sous-échantillon
    # comparerait 1 532 parentes à 21 046 : la bonne grandeur sur la mauvaise
    # population. Défaut trouvé le 2026-10-05 avant le premier passage.
    evaluees = {p["identifiant"] for p in agrege["parentes"]}
    molecules = lignes_base.lire_molecules(cible, evaluees)
    print(f"    population : {molecules['n_parentes']} parente(s), "
          f"{molecules['population']}")
    if molecules["n_parentes"] != jeux["parente"]["n"]:
        raise ErreurConformite(
            f"{cible} : {molecules['n_parentes']} parente(s) aux lignes de base, "
            f"{jeux['parente']['n']} à la métrique primaire",
            remede=(
                "les deux populations doivent coïncider exactement, sinon "
                "l'écart du §7 entre le pipeline et la ligne « propriétés "
                "seules » compare deux jeux différents"))
    base_hasard = lignes_base.hasard()
    base_vina = lignes_base.vina_brut(agrege_brut["parentes"])
    base_similarite = lignes_base.similarite_2d(cible, molecules)
    base_proprietes = lignes_base.proprietes_seules(
        molecules,
        parametres["validation_croisee"]["n_plis"],
        parametres["validation_croisee"]["graine"])

    graine = parametres["graine_bootstrap"]
    for nom, bloc in (("vina_brut", base_vina),
                      ("similarite_2d", base_similarite),
                      ("proprietes_seules", base_proprietes)):
        bloc["incertitude"] = encadrer(bloc.pop("scores_actifs"),
                                       bloc.pop("scores_leurres"),
                                       gel, graine, verifier_jackknife=False)
        print(f"    {nom:18s} AUC {bloc['auc']:.6f} "
              f"[{bloc['incertitude']['arbitrage']['borne_retenue']:.6f} ; "
              f"{bloc['incertitude']['percentile']['ic_haut']:.6f}]")

    # --- 5. Métrique primaire et incertitude ----------------------------
    primaire = metriques.primaire(jeux["parente"])
    encadrement = encadrer(jeux["parente"]["scores_actifs"],
                           jeux["parente"]["scores_leurres"],
                           gel, graine,
                           verifier_jackknife=sur_sous_echantillon)
    borne_basse = encadrement["arbitrage"]["borne_retenue"]
    print(f"  AUC {primaire['valeur']:.6f}  IC 95 % "
          f"[{borne_basse:.6f} ; {encadrement['percentile']['ic_haut']:.6f}]"
          f"  (borne retenue : {encadrement['arbitrage']['source']})")

    # --- 6. Contrôles de biais (§9) -------------------------------------
    print("  contrôles de biais (§9)…")
    empreintes_2d = biais.empreintes_par_parente(molecules)
    grappes = biais.grappes_d_actifs(
        empreintes_2d, parametres["biais"]["seuil_grappe_tanimoto"])
    asymetrie = biais.asymetrie_chimique(empreintes_2d)
    ponderee = biais.auc_ponderee_par_grappe(agrege["parentes"], grappes)
    print(f"    {grappes['n_actifs']} actifs en {grappes['n_grappes']} grappe(s) ; "
          f"AUC pondérée {ponderee['auc_ponderee']:.6f}")

    # --- 7. Métriques secondaires ---------------------------------------
    a, l = jeux["parente"]["scores_actifs"], jeux["parente"]["scores_leurres"]
    auc_etat = noyau.auc_mann_whitney(jeux["etat"]["scores_actifs"],
                                      jeux["etat"]["scores_leurres"])
    auc_dedup = noyau.auc_mann_whitney(
        jeux["parente_dedupliquee"]["scores_actifs"],
        jeux["parente_dedupliquee"]["scores_leurres"])
    ecarts = mod_verdict.ecarts_de_denominateur(primaire["valeur"], auc_etat,
                                                auc_dedup)
    secondaires = {
        "ef_0.5pct": metriques.enrichissement(a, l, 0.005),
        "ef_1pct": metriques.enrichissement(a, l, 0.01),
        "ef_5pct": metriques.enrichissement(a, l, 0.05),
        "bedroc_alpha20": metriques.bedroc(a, l, 20.0),
        "bedroc_alpha80.5": metriques.bedroc(a, l, 80.5),
        "logauc_0.1pct": metriques.logauc(a, l),
        "auc_ponderee_par_grappe": ponderee,
        "ecarts_de_denominateur": ecarts,
        "portee": (
            "SANS POUVOIR DÉCISIONNEL. Le gel interdit d'en promouvoir une "
            "(promotion_metrique_secondaire_interdite). Aucune n'a de chemin de "
            "code vers le verdict."),
    }

    # --- 8. Verdict ------------------------------------------------------
    bloc_cible = gel["cibles"].get(cible, {})
    reference = bloc_cible.get("reference_auc")
    opposable = bool(bloc_cible.get("opposable"))
    decision = mod_verdict.decider(primaire["valeur"], borne_basse, reference,
                                   opposable, autorisation["post_hoc"])
    lecture = mod_verdict.condition_lecture_proprietes(primaire["valeur"],
                                                       base_proprietes["auc"])
    sigma = sigma_reexecutions(cible)

    taux_echec = {
        "actif": (agrege["parentes"] and sum(
            1 for p in agrege["parentes"]
            if p["classe"] == "actif" and p["score"] == noyau.SCORE_ECHEC)
            / max(1, jeux["parente"]["n_actifs"])),
        "leurre": sum(
            1 for p in agrege["parentes"]
            if p["classe"] == "leurre" and p["score"] == noyau.SCORE_ECHEC)
            / max(1, jeux["parente"]["n_leurres"]),
        "seuil_alerte_points": gel.get("traitement", {}).get(
            "seuil_alerte_ecart_echec_actifs_leurres_points"),
    }

    sortie = dossier_de_resultat(f"validation/{cible}",
                                 empreinte_config=empreinte_fichier(CONFIG))
    # Les champs légitimement nuls, chacun avec sa raison. Le reste du schéma
    # refusera tout autre nul : c'est la différence entre « cette grandeur
    # n'existe pas pour cette cible, voici pourquoi » et « le calcul n'a pas
    # abouti et personne ne l'a remarqué ».
    champs_nuls: dict[str, str] = {}
    if sigma["valeur"] is None:
        champs_nuls["ecart_type_auc_reexecutions"] = sigma["motif"]
    if reference is None:
        champs_nuls["reference_auc"] = (
            f"« {cible} » est la cible de DÉVELOPPEMENT : le gel ne lui attribue "
            "aucune référence externe, et le §10.1 lui réserve tout réglage. "
            "Aucune barre ne peut donc être franchie ni manquée, et le verdict "
            "est SANS_REFERENCE_OPPOSABLE par construction.")

    contenu = {
        "schema": "criblage/verdict/1",
        "cible": cible, "role": role, "jeu": arguments.jeu,
        "auc": primaire["valeur"],
        "ic95_bas": borne_basse,
        "ic95_haut": encadrement["percentile"]["ic_haut"],
        "reference_auc": reference,
        "reference_opposable": opposable,
        "verdict": decision["verdict"],
        "condition_plancher_hasard": {
            "applicable": False,
            "motif": (
                "§7 : la clause « > 0,5 » de la cruzaïne est devenue sans objet, "
                "les deux références étant largement au-dessus du hasard. Elle "
                "est remplacée par la condition de lecture sur les propriétés."),
        },
        "metriques_secondaires": secondaires,
        "lignes_base": {
            "hasard": base_hasard, "vina_brut": base_vina,
            "similarite_2d": base_similarite,
            "proprietes_seules": base_proprietes,
            "calculees_avant_le_pipeline": True,
        },
        "controles_biais": {
            "asymetrie_chimique": asymetrie,
            "redondance_actifs": {k: v for k, v in grappes.items()
                                  if k != "appartenance"},
            "auc_ponderee_par_grappe": ponderee,
            "portee": "contexte de lecture ; aucun effet sur le verdict (§9)",
        },
        "taux_echec_amarrage_par_classe": taux_echec,
        "ecart_type_auc_reexecutions": sigma["valeur"],
        "detail_ecart_type_reexecutions": sigma,
        "graine": graine,
        "sha256_code": empreintes["groupes"]["code_modules"]["agregee"],
        "sha256_config": empreintes["groupes"]["configurations"]["agregee"],
        "sha256_gel": empreintes["groupes"]["gel"]["agregee"],
        "versions_logiciels": versions(),
        "post_hoc": autorisation["post_hoc"],
        "ecart_effectifs_reference": (
            reference_manifeste.get("criteres_opposabilite", {})
            .get("4_effectifs_concordants")),
        "criteres_opposabilite": reference_manifeste.get("criteres_opposabilite"),
        "n_doublons_internes": reference_manifeste.get("n_doublons_internes"),
        "ecart_deduplication": ecarts["ecarts"].get("ecart_deduplication_auc"),
        "portee_du_passage": {
            "jeu": arguments.jeu,
            "sur_jeu_complet": not sur_sous_echantillon,
            "auc_opposable": (not sur_sous_echantillon) and opposable,
            "declaration": (
                "PASSAGE DE VALIDATION DU CODE, non une mesure opposable : le "
                "gel réserve l'AUC opposable aux effectifs bruts du jeu "
                "complet, et ce passage porte sur un sous-échantillon."
                if sur_sous_echantillon else
                "passage sur jeu complet"),
            "deduite_de": (
                "le nom du jeu, non d'une option de ligne de commande : la "
                "portée d'un résultat ne doit pas dépendre de ce que "
                "l'opérateur a déclaré en le lançant"),
        },
        "denominateur": {
            "retenu": "parente",
            "n_parentes": jeux["parente"]["n"],
            "n_etats": jeux["etat"]["n"],
            "n_parentes_dedupliquees": jeux["parente_dedupliquee"]["n"],
            "decision": "journal/decisions.md, 2026-10-05",
            "lecture": ("effectifs_bruts se lit « non dédupliqués », non « non "
                        "agrégés »"),
        },
        # Hors des 23 champs du gel, mais nécessaires pour contester.
        "decision_detaillee": decision,
        "condition_lecture_proprietes": lecture,
        "incertitude": encadrement,
        "coherence_de_signe": primaire["coherence_de_signe"],
        "controles_du_paragraphe_0": controle_gel["controles_du_paragraphe_0"],
        "statut_du_gel": statut,
        "discipline": {"autorisation": autorisation,
                       "concordance_des_registres": concordance,
                       "empreintes_par_groupe": {
                           g: b["agregee"]
                           for g, b in empreintes["groupes"].items()},
                       "perimetre_des_empreintes": empreintes["perimetre"]},
        "non_regression_du_noyau": non_regression,
        "agregation": {k: v for k, v in agrege.items() if k != "parentes"},
        "champs_nuls_motives": champs_nuls,
    }

    # Dernier filet : dire LESQUELS sont nuls et non motivés, pour qu'un refus
    # soit actionnable. Le refus lui-même reste celui de verdict.valider_schema.
    attendus = gel.get("sorties", {}).get("champs", [])
    orphelins = [c for c in attendus
                 if contenu.get(c) is None and c not in champs_nuls]
    if orphelins:
        print(f"  champs nuls SANS motif : {', '.join(orphelins)}")

    ecriture = mod_verdict.ecrire(sortie, contenu, gel)
    Provenance(script=Path(__file__), graine=graine,
               configurations=[CONFIG, GEL]).ecrire(sortie)
    entree = discipline.consigner_passage(
        cible, role, "verdict", empreintes, autorisation,
        decision["verdict"], chemin_lisible(sortie), graine)

    # --- 9. Compte rendu -------------------------------------------------
    print()
    print("=" * 72)
    print(f"  VERDICT {cible} : {decision['verdict']}")
    print(f"  {decision['motif']}")
    print(f"  {lecture['phrase']}")
    if sur_sous_echantillon:
        print("  PORTÉE : passage de VALIDATION DU CODE sur sous-échantillon. "
              "Cette AUC n'est opposable à aucune référence (gel).")
    if ecarts["a_signaler_en_toutes_lettres"]:
        print(f"  {ecarts['phrase']}")
    if sigma["valeur"] is None:
        print(f"  CHAMP NUL MOTIVÉ — ecart_type_auc_reexecutions : "
              f"{sigma['motif'][:120]}…")
    print("=" * 72)
    print(f"verdict : {ecriture['chemin']}")

    return Conclusion(
        verdict=decision["verdict"],
        message=(
            f"{cible} : AUC {primaire['valeur']:.6f}, borne basse "
            f"{borne_basse:.6f}, référence "
            f"{reference if reference is not None else 'aucune'} — "
            f"{decision['verdict']}."
            + (" Passage POST HOC : ne peut pas valoir réussite (§10.5)."
               if autorisation["post_hoc"] else "")
        ),
        favorable=decision["verdict"] == mod_verdict.REUSSITE,
        details={"verdict": decision, "entree_de_registre": entree,
                 "chemin": ecriture["chemin"]},
    )


def versions() -> dict[str, Any]:
    versions: dict[str, Any] = {"python": platform.python_version()}
    for nom, module in (("numpy", "numpy"), ("scipy", "scipy"),
                        ("rdkit", "rdkit"), ("sklearn", "sklearn")):
        try:
            importe = __import__(module)
            versions[nom] = getattr(importe, "__version__", "inconnue")
        except ImportError:
            versions[nom] = None
    return versions


if __name__ == "__main__":
    sys.exit(executer(principal))
