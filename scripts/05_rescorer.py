#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Étape 5 — Rescoring des poses d'amarrage par Vina et Vinardo.

Produit dans `data/rescoring/<cible>/<jeu>/<source>/` :

- `resultats/<nom>.json`, un relevé par molécule, toutes fonctions et toutes
  poses — c'est lui qui rend la reprise possible ;
- `MANIFESTE.json`, avec empreintes, provenance, contrôle de concordance, et le
  diagnostic de l'intérêt d'un consensus.

**Mode `score_only`** : la pose est évaluée telle que l'amarrage l'a produite. Le
désaccord entre les deux fonctions est donc un désaccord de **score sur une même
pose**, non un désaccord de géométrie.

**La boîte est LUE d'un manifeste**, jamais reconstruite — même discipline qu'à
l'étape 4.

**Deux fonctions seulement, et le critère est de méthode** : est admissible une
fonction dont la capacité de mémorisation est nulle, non une fonction qui
n'aurait pas vu nos cibles. Le critère écarte toute fonction apprise, quelle que
soit sa performance annoncée. Voir `journal/decisions.md`, 2026-09-30.

**Un contrôle bloquant** : l'API Python passe par des cartes de grille là où
`vina --score_only` calcule directement. La concordance est vérifiée sur un
échantillon tiré à graine consignée, et un écart au-delà du seuil déclaré arrête
le passage.

**Un diagnostic qui décide de l'étape 6** : la corrélation des rangs entre les
deux fonctions, et l'AUC de chacune séparément. Si les deux classements sont
quasi identiques, le consensus n'aura pas grand-chose à consenser — et cela doit
être écrit avant de le concevoir.

Codes retour : voir `codes_retour` du gel. Un rescoring partiel ne sort jamais en 0.
"""

from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.alertes import consigner  # noqa: E402
from criblage.amarrage.vina import boite_du_manifeste  # noqa: E402
from criblage import manifeste as mf  # noqa: E402
from criblage.rescoring import concordance, fonctions  # noqa: E402
from criblage.rescoring.configuration import CHEMIN as CONFIG, charger  # noqa: E402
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
    empreinte_arborescence,
    empreinte_fichier,
)
from criblage.validation.metriques_reglage import auc_du_balayage  # noqa: E402

CIBLES = RACINE / "data" / "cible"
LIGANDS = RACINE / "data" / "ligands"
RESCORING = RACINE / "data" / "rescoring"
GEL = RACINE / "protocoles" / "07_validation.gel.json"
SCHEMA = "criblage/manifeste-rescoring/1"

# Schéma des relevés par molécule. **Versionné, et la reprise l'exige à
# l'identique.** Il a changé le 2026-09-30 avec l'abandon du repli direct et
# l'exclusion géométrique : des relevés de l'ancien schéma, réutilisés par la
# reprise, auraient mêlé deux définitions dans un même manifeste — et le taux
# de poses écartées, calculé sur ceux qui portaient le champ, aurait été lu
# sur un sous-ensemble biaisé sans que rien ne le signale.
SCHEMA_RESULTAT = "criblage/resultat-rescoring/2"


def rescorer_lot(travail: dict[str, Any]) -> list[str]:
    """Rescore un lot de molécules. Appelée dans un processus séparé.

    Chaque processus construit ses propres rescoreurs : les cartes de grille sont
    un état qui ne se partage pas. Le surcoût est d'environ 1,4 s par fonction et
    par travailleur, une fois.
    """
    sys.path.insert(0, str(Path(travail["racine"]) / "src"))
    from criblage.rescoring.fonctions import Rescoreur, decouper_poses, resume

    from criblage.erreurs import ErreurConformite

    rescoreurs = {
        nom: Rescoreur(nom, travail["recepteur"], travail["centre"],
                       travail["dimensions"], travail["cpu"])
        for nom in travail["fonctions"]
    }
    ecrits: list[str] = []
    for molecule in travail["molecules"]:
        poses = Path(molecule["poses"])
        destination = Path(molecule["resultat"])
        modeles = decouper_poses(poses)
        par_fonction: dict[str, Any] = {}
        perdue: str | None = None
        for nom, rescoreur in rescoreurs.items():
            brut = rescoreur.scorer_poses(
                modeles, Path(travail["poses_decoupees"]) / nom, molecule["nom"])
            try:
                par_fonction[nom] = resume(
                    brut["scores"], brut["rangs_scores"], brut["marges_signees"],
                    brut["poses_ecartees"], brut["n_poses_lues"])
            except ErreurConformite as echec:
                # Molécule sans aucune pose scorable. Consignée plutôt que levée
                # ici : le script principal la compte et refuse, de sorte que le
                # nombre soit connu et non le seul fait qu'il y en ait au moins une.
                perdue = echec.message
                par_fonction[nom] = {
                    "aucune_pose_scorable": True, "motif": echec.message,
                    "n_poses_lues": brut["n_poses_lues"],
                    "n_poses_ecartees": len(brut["poses_ecartees"]),
                    "poses_ecartees": brut["poses_ecartees"],
                }
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps({
            "schema": travail["schema_resultat"],
            "conclu": perdue is None,
            "aucune_pose_scorable": perdue is not None,
            "motif": perdue,
            "nom": molecule["nom"],
            "identifiant": molecule["identifiant"],
            "classe": molecule["classe"],
            "n_poses": len(modeles),
            "affinite_amarrage": molecule["affinite_amarrage"],
            "par_fonction": par_fonction,
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        ecrits.append(molecule["nom"])
    return ecrits


def lire_resultat(chemin: Path) -> dict[str, Any] | None:
    """Résultat déjà écrit, **du schéma courant**. Sinon `None`, donc recalculé.

    **La vérification du schéma est le point.** Vérifier la seule présence d'une
    clé ne suffit pas : le 2026-09-30, l'abandon du repli direct a changé la forme
    des relevés, et une reprise qui aurait accepté les anciens aurait mêlé deux
    définitions dans un même manifeste. Le taux de poses écartées, sommé sur les
    relevés qui portaient le champ, se serait calculé sur un sous-ensemble biaisé
    — précisément les molécules restées à faire, donc les plus riches en poses
    hors boîte — et aurait déclenché une alerte sur un artefact.

    Un relevé d'un autre schéma est donc traité comme absent et refait, ce qui
    coûte un recalcul et garantit qu'un manifeste ne porte qu'une définition.
    """
    if not chemin.is_file():
        return None
    try:
        contenu = json.loads(chemin.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(contenu, dict) or "par_fonction" not in contenu:
        return None
    return contenu if contenu.get("schema") == SCHEMA_RESULTAT else None


def rassembler(cible: str, jeu: str, source: Path) -> tuple[list[dict[str, Any]],
                                                            list[dict[str, Any]]]:
    """Croise l'index de l'étape 2 avec les poses de l'étape 4.

    Rend (molécules à rescorer, échecs d'amarrage). Une molécule dont l'amarrage
    a échoué n'a pas de pose : elle n'est pas rescorable, et le §5 lui destine le
    rang le plus mauvais — elle est donc portée à part, non écartée.
    """
    index = LIGANDS / cible / jeu / "molecules.json"
    if not index.is_file():
        raise DonneeIntrouvable(
            f"index des ligands absent : {index.relative_to(RACINE)}",
            remede="lancer scripts/02_preparer_ligands.py")
    molecules = json.loads(index.read_text(encoding="utf-8"))["molecules"]

    if not (source / "resultats").is_dir():
        raise DonneeIntrouvable(
            f"résultats d'amarrage absents : {source}",
            remede="lancer scripts/04_amarrer.py sur ce jeu")

    rescorables: list[dict[str, Any]] = []
    echecs_amarrage: list[dict[str, Any]] = []
    manquants: list[str] = []
    for molecule in molecules:
        nom = molecule["nom_fichier"]
        amarrage = source / "resultats" / f"{nom}.json"
        if not amarrage.is_file():
            manquants.append(nom)
            continue
        releve = json.loads(amarrage.read_text(encoding="utf-8"))
        poses = source / "poses" / f"{nom}.pdbqt"
        if not releve.get("conclu") or not poses.is_file():
            echecs_amarrage.append({
                "nom": nom, "identifiant": molecule["identifiant"],
                "classe": molecule["classe"],
                "motif": releve.get("motif", "poses absentes"),
            })
            continue
        rescorables.append({
            "nom": nom, "identifiant": molecule["identifiant"],
            "classe": molecule["classe"], "poses": str(poses),
            "affinite_amarrage": releve.get("affinite_kcal_mol"),
        })

    if manquants:
        raise ErreurConformite(
            f"{len(manquants)} molécule(s) de l'index sans résultat d'amarrage",
            remede="l'index et les résultats d'amarrage divergent : une molécule "
                   "sortirait du criblage sans compter comme échec (§5)",
            details={"exemples": manquants[:5]})
    if not rescorables:
        raise ErreurConformite("aucune molécule rescorable")
    return rescorables, echecs_amarrage


def _consensus_ponderation_egale(resultats: list[dict[str, Any]],
                                 echecs: list[dict[str, Any]],
                                 noms_fonctions: tuple[str, ...]) -> dict[str, Any]:
    """AUC d'un consensus à pondération égale. **Deux variantes, aucune décidée.**

    « Pondération égale » ne désigne pas une opération unique, et le choix n'est
    pas neutre :

    - **moyenne des rangs** : chaque fonction classe les molécules, et les rangs
      sont moyennés. C'est la lecture naturelle d'un « classement consensus »
      (§6 du protocole) et elle est insensible aux échelles ;
    - **moyenne des scores centrés-réduits** : les scores sont ramenés à une
      échelle commune puis moyennés. Elle garde l'information d'écart que le rang
      perd, et donne plus de poids à la fonction de plus grande dispersion.

    Les deux sont calculées et **étiquetées**, parce que ne présenter que l'une
    ferait passer un choix pour un résultat. Vinardo ayant une étendue deux fois
    supérieure à Vina — mesuré le 2026-09-30 — les deux variantes ne coïncideront
    pas, et l'écart entre elles est lui-même une information.
    """
    from statistics import fmean, pstdev

    scores = {nom: [r["par_fonction"][nom]["score_classement"] for r in resultats]
              for nom in noms_fonctions}

    # Rangs par fonction : 1 = meilleur score de classement.
    rangs: dict[str, list[float]] = {}
    for nom, valeurs in scores.items():
        ordre = sorted(range(len(valeurs)), key=lambda i: -valeurs[i])
        r = [0.0] * len(valeurs)
        for place, indice in enumerate(ordre, 1):
            r[indice] = float(place)
        rangs[nom] = r

    moyennes_rangs = [fmean(rangs[nom][i] for nom in noms_fonctions)
                      for i in range(len(resultats))]
    centres = {}
    for nom, valeurs in scores.items():
        mu, sigma = fmean(valeurs), pstdev(valeurs) or 1.0
        centres[nom] = [(v - mu) / sigma for v in valeurs]
    moyennes_centrees = [fmean(centres[nom][i] for nom in noms_fonctions)
                         for i in range(len(resultats))]

    variantes: dict[str, Any] = {}
    for libelle, valeurs, sens in (
        ("moyenne_des_rangs", moyennes_rangs, -1.0),
        ("moyenne_des_scores_centres_reduits", moyennes_centrees, 1.0),
    ):
        observations = [
            {"nom": r["nom"], "identifiant": r["identifiant"], "classe": r["classe"],
             "conclu": True, "score_classement": sens * v}
            for r, v in zip(resultats, valeurs)
        ] + [
            {"nom": e["nom"], "identifiant": e["identifiant"], "classe": e["classe"],
             "conclu": False, "score_classement": None}
            for e in echecs
        ]
        variantes[libelle] = auc_du_balayage(observations)

    return {
        "auc_par_variante": {k: v["auc"] for k, v in variantes.items()},
        "detail_par_variante": variantes,
        "avertissement": (
            "« Pondération égale » ne désigne pas une opération unique. Les deux "
            "variantes sont calculées et étiquetées : ne présenter que l'une ferait "
            "passer un choix pour un résultat. AUCUNE n'est décidée ici — le §6 "
            "n'est pas conçu."
        ),
        "lecture": (
            "Si aucune variante ne dépasse la meilleure des deux fonctions prises "
            "seules, le consensus ne rapporte rien sur ce jeu. S'il la dépasse, "
            "l'écart est à comparer à l'incertitude d'échantillonnage avant d'y "
            "voir un gain."
        ),
    }


def compter_poses_attendues(rescorables: list[dict[str, Any]]) -> int:
    """Nombre de poses du jeu, compté **indépendamment** des relevés de rescoring.

    C'est le contrôle que le cas du 2026-09-30 a révélé manquant. Le taux de poses
    écartées s'y était sommé sur les seuls relevés portant le champ — 726 au lieu
    de 27 540 — c'est-à-dire sur une population sélectionnée par l'échec
    précédent, donc biaisée dans le sens exact du phénomène mesuré. L'alerte se
    serait déclenchée sur un artefact.

    **Un seuil ne protège rien s'il s'applique à une population non vérifiée.** Le
    dénominateur est donc établi en comptant les balises MODEL des fichiers de
    poses, sans lire aucun relevé de rescoring.
    """
    total = 0
    for molecule in rescorables:
        texte = Path(molecule["poses"]).read_text(encoding="utf-8", errors="replace")
        total += texte.count("\nMODEL") + (1 if texte.startswith("MODEL") else 0)
    if total == 0:
        raise ErreurConformite("aucune pose comptée dans les fichiers d'amarrage")
    return total


def diagnostic_consensus(resultats: list[dict[str, Any]],
                         echecs: list[dict[str, Any]],
                         n_attendu: int,
                         noms_fonctions: tuple[str, ...]) -> dict[str, Any]:
    """Corrélation des rangs entre fonctions, et AUC de chacune séparément.

    **C'est ce diagnostic qui décide de l'intérêt de l'étape 6.** Que les deux
    fonctions classent les POSES différemment ne garantit pas qu'elles classent
    les MOLÉCULES différemment, et c'est le second qui importe pour l'AUC. Si les
    deux classements sont quasi identiques, le consensus n'aura presque rien à
    consenser — et cela doit être écrit avant de le concevoir, non après.
    """
    from scipy.stats import kendalltau, spearmanr  # type: ignore

    par_fonction: dict[str, list[dict[str, Any]]] = {}
    for nom in noms_fonctions:
        observations = [
            {"nom": r["nom"], "identifiant": r["identifiant"], "classe": r["classe"],
             "conclu": True,
             "score_classement": r["par_fonction"][nom]["score_classement"]}
            for r in resultats
        ]
        observations += [
            {"nom": e["nom"], "identifiant": e["identifiant"], "classe": e["classe"],
             "conclu": False, "score_classement": None}
            for e in echecs
        ]
        par_fonction[nom] = observations

    aucs = {nom: auc_du_balayage(obs, echecs_amont=[], n_parentes_attendu=None)
            for nom, obs in par_fonction.items()}

    scores = {nom: [r["par_fonction"][nom]["score_classement"] for r in resultats]
              for nom in noms_fonctions}
    correlations: dict[str, Any] = {}
    for i, a in enumerate(noms_fonctions):
        for b in noms_fonctions[i + 1:]:
            rho, _ = spearmanr(scores[a], scores[b])
            tau, _ = kendalltau(scores[a], scores[b])
            meme_meilleure = sum(
                1 for r in resultats
                if r["par_fonction"][a]["rang_du_meilleur"]
                == r["par_fonction"][b]["rang_du_meilleur"])
            correlations[f"{a}_vs_{b}"] = {
                "spearman_rangs_par_molecule": round(float(rho), 5),
                "kendall_tau": round(float(tau), 5),
                "n_molecules": len(resultats),
                "meme_pose_retenue": meme_meilleure,
                "fraction_meme_pose_retenue": round(meme_meilleure / len(resultats), 5),
            }

    consensus = _consensus_ponderation_egale(resultats, echecs, noms_fonctions)

    return {
        "consensus_ponderation_egale": consensus,
        "portee": (
            "DIAGNOSTIC DE RÉGLAGE, sur sous-échantillon. Les AUC ici ne sont "
            "opposables à aucune référence : ni bootstrap, ni intervalle de "
            "confiance, ni ligne de base, ni règle de décision. Elles servent à "
            "juger si un consensus a matière à consenser."
        ),
        "auc_par_fonction": {nom: bloc["auc"] for nom, bloc in aucs.items()},
        "detail_par_fonction": aucs,
        "correlations": correlations,
        "n_parentes_attendu_du_jeu": n_attendu,
        "lecture": (
            "Une corrélation de Spearman proche de 1 signifie que les deux "
            "fonctions classent les molécules presque identiquement : le consensus "
            "de l'étape 6 n'aurait alors presque rien à corriger, et son apport "
            "serait mécaniquement faible. Une corrélation plus basse signifie que "
            "les fonctions se trompent sur des molécules différentes, ce qui est la "
            "condition pour qu'un consensus apporte quelque chose."
        ),
    }


def analyser_arguments() -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description=("Rescore les poses d'amarrage (étape 5), en score_only. "
                     "Aucun paramètre ne s'ajuste ici : tout est déclaré dans "
                     "config/rescoring.json.")
    )
    analyseur.add_argument("--cible", required=True)
    analyseur.add_argument("--jeu", required=True)
    analyseur.add_argument("--poses", required=True, metavar="DOSSIER",
                           help="dossier de travail d'un amarrage, portant "
                                "resultats/ et poses/")
    analyseur.add_argument("--boite", default=None, metavar="MANIFESTE",
                           help="manifeste portant site.boite ; par défaut celui "
                                "de l'étape 1 pour cette cible")
    analyseur.add_argument("--travail", default=None, metavar="DOSSIER")
    return analyseur.parse_args()


def principal() -> Conclusion:
    gel = charger_gel()
    verifier_accord_avec_le_gel(gel)
    arguments = analyser_arguments()
    configuration = charger()
    parametres = configuration.parametres

    cible, jeu = arguments.cible, arguments.jeu
    source = Path(arguments.poses).resolve()
    manifeste_boite = (Path(arguments.boite).resolve() if arguments.boite
                       else CIBLES / cible / "MANIFESTE.json")
    boite = boite_du_manifeste(manifeste_boite)
    recepteur = CIBLES / cible / "recepteur.pdbqt"
    if not recepteur.is_file():
        raise DonneeIntrouvable(f"{cible} : récepteur PDBQT absent")

    travail = (Path(arguments.travail).resolve() if arguments.travail
               else RESCORING / cible / jeu / source.name)
    rescorables, echecs_amarrage = rassembler(cible, jeu, source)

    print(f"--- rescoring {parametres.mode} : {cible} / {jeu} / {source.name} ---")
    print(f"  fonctions : {', '.join(parametres.fonctions)}")
    print(f"  boîte lue de {manifeste_boite.name}, m = {boite.marge} Å")
    print(f"  {len(rescorables)} molécule(s) rescorable(s), "
          f"{len(echecs_amarrage)} échec(s) d'amarrage porté(s) à part")

    a_faire = [m for m in rescorables
               if lire_resultat(travail / "resultats" / f"{m['nom']}.json") is None]
    print(f"  {len(rescorables) - len(a_faire)} déjà rescorée(s), "
          f"{len(a_faire)} à faire")

    if a_faire:
        taille = max(1, (len(a_faire) + parametres.n_travailleurs - 1)
                     // parametres.n_travailleurs)
        lots = [a_faire[i:i + taille] for i in range(0, len(a_faire), taille)]
        travaux = [{
            "racine": str(RACINE), "recepteur": str(recepteur),
            "centre": list(boite.centre), "dimensions": list(boite.dimensions),
            "cpu": parametres.cpu_par_fonction,
            "schema_resultat": SCHEMA_RESULTAT,
            "fonctions": list(parametres.fonctions),
            "poses_decoupees": str(travail / "poses_decoupees"),
            "molecules": [
                {**m, "resultat": str(travail / "resultats" / f"{m['nom']}.json")}
                for m in lot
            ],
        } for lot in lots]
        faits = 0
        with ProcessPoolExecutor(max_workers=parametres.n_travailleurs) as pool:
            en_cours = [pool.submit(rescorer_lot, t) for t in travaux]
            for futur in as_completed(en_cours):
                faits += len(futur.result())
                print(f"    {faits}/{len(a_faire)}")

    resultats = []
    for molecule in rescorables:
        releve = lire_resultat(travail / "resultats" / f"{molecule['nom']}.json")
        if releve is None:
            raise ErreurConformite(
                f"résultat de rescoring manquant pour {molecule['nom']}",
                remede="un travailleur a échoué sans le signaler")
        resultats.append(releve)

    attendues = compter_poses_attendues(rescorables) * len(parametres.fonctions)
    perdues = [r for r in resultats if r.get("aucune_pose_scorable")]
    n_lues = sum(r["par_fonction"][f].get("n_poses_lues", 0)
                 for r in resultats for f in parametres.fonctions)
    n_ecartees = sum(r["par_fonction"][f].get("n_poses_ecartees", 0)
                     for r in resultats for f in parametres.fonctions)
    if n_lues != attendues:
        raise ErreurConformite(
            f"dénominateur non conforme : {n_lues} pose(s) relevée(s) pour "
            f"{attendues} attendue(s)",
            remede=(
                "le compte des poses écartées porterait sur une population qui "
                "n'est pas celle du jeu. C'est exactement le cas du 2026-09-30 : "
                "726 relevées au lieu de 27 540, sur les seules molécules restées "
                "à faire — donc les plus riches en poses hors boîte. Un seuil ne "
                "protège rien s'il s'applique à une population non vérifiée. "
                "Vérifier que tous les relevés sont du schéma courant."
            ),
            details={"relevees": n_lues, "attendues": attendues,
                     "n_molecules": len(resultats),
                     "n_fonctions": len(parametres.fonctions)},
        )

    fraction_perdues = len(perdues) / len(resultats) if resultats else 0.0
    fraction_ecartees = n_ecartees / n_lues if n_lues else 0.0

    if fraction_perdues > parametres.hors_boite.fraction_perdues_maximale:
        raise ErreurConformite(
            f"{len(perdues)} molécule(s) sur {len(resultats)} sans aucune pose "
            f"scorable, soit {100 * fraction_perdues:.3f} %",
            remede=(
                "une molécule sans aucune pose scorable est une observation perdue, "
                "et le §5 l'interdit. Ce cas ne se tolère pas par un seuil : il "
                "demande de DÉCIDER si ces molécules relèvent du rang le plus "
                "mauvais, décision à prendre explicitement et à consigner. Toutes "
                "leurs poses sortent de la boîte, ce qui renvoie à l'étape 4."
            ),
            details={"n_perdues": len(perdues),
                     "exemples": [{"nom": r["nom"], "classe": r["classe"]}
                                  for r in perdues[:5]],
                     "seuil": parametres.hors_boite.fraction_perdues_maximale},
        )

    debordement_max = max(
        (max((p["depassement_angstroms"]
              for p in (r["par_fonction"][f].get("poses_ecartees") or [])),
             default=0.0)
         for r in resultats for f in parametres.fonctions), default=0.0)

    hors_boite = {
        "traitement": "ecartees",
        "n_poses_lues": n_lues,
        "n_poses_attendues": attendues,
        "denominateur_verifie_independamment": True,
        "n_poses_ecartees": n_ecartees,
        "fraction_poses_ecartees": round(fraction_ecartees, 6),
        "fraction_poses_ecartees_alerte": parametres.hors_boite.fraction_ecartees_alerte,
        "debordement_maximal_angstroms": round(debordement_max, 4),
        "n_molecules_sans_pose_scorable": len(perdues),
        "fraction_molecules_sans_pose_scorable": round(fraction_perdues, 6),
        "seuil_bloquant": parametres.hors_boite.fraction_perdues_maximale,
        "conforme": True,
        "portee": (
            "Les poses hors boîte sont écartées et comptées, non portées au rang le "
            "plus mauvais. Le seuil bloquant porte sur les molécules sans AUCUNE "
            "pose scorable, non sur le taux de poses écartées : une molécule qui "
            "perd trois poses sur neuf ne perd rien."
        ),
    }
    print(f"  poses hors boîte écartées : {n_ecartees} / {n_lues} "
          f"({100 * fraction_ecartees:.3f} %, alerte à "
          f"{100 * parametres.hors_boite.fraction_ecartees_alerte:.0f} %), "
          f"débordement maximal {debordement_max:.3f} Å")
    print(f"  molécules sans pose scorable : {len(perdues)} (seuil "
          f"{parametres.hors_boite.fraction_perdues_maximale})")

    controle = {"effectue": False, "motif": "désactivé en configuration"}
    if parametres.concordance.actif:
        echantillon = concordance.tirer_echantillon(
            [r["nom"] for r in resultats], parametres.concordance.n_molecules,
            parametres.concordance.graine)
        # Complété par les poses de plus FAIBLE MARGE INTÉRIEURE. C'est là qu'un
        # écart grille/direct apparaîtrait s'il existait, l'interpolation de
        # grille étant la plus sollicitée près des faces. Les poses hors boîte
        # n'y figurent pas : elles sont écartées, donc jamais scorées par la
        # grille, et il n'y aurait rien à comparer.
        bordures: list[tuple[float, str]] = []
        for releve in resultats:
            for fonction in parametres.fonctions:
                bloc = releve["par_fonction"][fonction]
                for marge in (bloc.get("marges_signees") or []):
                    if marge <= 0:
                        bordures.append((marge, releve["nom"]))
        bordures.sort(reverse=True)
        faible_marge = []
        for _, nom in bordures:
            if nom not in echantillon and nom not in faible_marge:
                faible_marge.append(nom)
            if len(faible_marge) >= parametres.concordance.n_molecules:
                break
        echantillon = list(echantillon) + faible_marge
        print(f"  concordance : {len(echantillon)} molécule(s) — "
              f"{parametres.concordance.n_molecules} tirée(s) au hasard, "
              f"{len(faible_marge)} de plus faible marge")
        paires = []
        for nom in echantillon:
            for fonction in parametres.fonctions:
                releve = next(r for r in resultats if r["nom"] == nom)
                bloc = releve["par_fonction"][fonction]
                for grille, rang in zip(bloc["scores"], bloc["rang_des_poses_scorees"]):
                    pose = travail / "poses_decoupees" / fonction / f"{nom}_pose{rang}.pdbqt"
                    if not pose.is_file():
                        raise ErreurConformite(
                            f"pose découpée absente pour la concordance : {pose.name}")
                    direct = concordance.score_direct(
                        parametres.concordance.commande, recepteur, pose, fonction,
                        boite.centre, boite.dimensions)
                    paires.append({"molecule": nom, "fonction": fonction,
                                   "pose": rang, "grille": grille, "direct": direct})
        controle = concordance.verifier(paires, parametres.concordance.seuil)
        print(f"  concordance grille/directe : {controle['n_poses_verifiees']} poses, "
              f"écart maximal {controle['ecart_maximal']} "
              f"(seuil {controle['seuil_kcal_mol']})")

    manifeste_ligands = LIGANDS / cible / jeu / "MANIFESTE.json"
    n_attendu = json.loads(manifeste_ligands.read_text(encoding="utf-8")).get(
        "sous_echantillon", {}).get("n_total")
    diagnostic = diagnostic_consensus(resultats, echecs_amarrage, n_attendu,
                                      parametres.fonctions)

    alertes: list[dict[str, Any]] = []
    for paire, bloc in diagnostic["correlations"].items():
        if bloc["spearman_rangs_par_molecule"] >= 0.95:
            alertes.append({
                "objet": "fonctions_quasi_redondantes",
                "mesure": bloc["spearman_rangs_par_molecule"],
                "message": (
                    f"Les rangs par molécule de {paire.replace('_vs_', ' et ')} "
                    f"corrèlent à {bloc['spearman_rangs_par_molecule']} (Spearman). "
                    "Le consensus de l'étape 6 n'aura presque rien à corriger : son "
                    "apport sera mécaniquement faible, et cela n'est pas un défaut "
                    "du consensus mais une propriété des deux fonctions."
                ),
                "bloquant": False,
            })
    if fraction_ecartees > parametres.hors_boite.fraction_ecartees_alerte:
        alertes.append({
            "objet": "poses_hors_boite",
            "mesure": round(fraction_ecartees, 5),
            "message": (
                f"{n_ecartees} pose(s) sur {n_lues} écartée(s) pour sortie de "
                f"boîte, soit {100 * fraction_ecartees:.2f} %, au-delà du seuil "
                f"d'alerte de {100 * parametres.hors_boite.fraction_ecartees_alerte:.0f} %. "
                f"Débordement maximal {debordement_max:.3f} Å. Aucune observation "
                "n'est perdue tant qu'il reste une pose par molécule, mais le taux "
                "a changé : c'est à l'étape 4 qu'il naît."
            ),
            "bloquant": False,
        })
    if echecs_amarrage:
        alertes.append({
            "objet": "echecs_amarrage_non_rescorables",
            "mesure": len(echecs_amarrage),
            "message": (
                f"{len(echecs_amarrage)} molécule(s) sans pose, donc non "
                "rescorable(s). Elles comptent aux effectifs au rang le plus "
                "mauvais et ne sont pas exclues (§5)."
            ),
            "bloquant": False,
        })

    contenu = {
        "schema": SCHEMA,
        "etape": "5 — rescoring",
        "cible": cible, "jeu": jeu, "source_amarrage": source.name,
        "mode": parametres.mode,
        "schema_des_resultats": SCHEMA_RESULTAT,
        "decisions_appliquees": configuration.decisions,
        "parametres": parametres.en_dict(),
        "boite": {
            "manifeste": str(manifeste_boite.relative_to(RACINE))
            if manifeste_boite.is_relative_to(RACINE) else str(manifeste_boite),
            "sha256": empreinte_fichier(manifeste_boite),
            "marge_m_angstroms": boite.marge,
        },
        "recepteur": {"chemin": str(recepteur.relative_to(RACINE)),
                      "sha256": empreinte_fichier(recepteur)},
        "source": {
            "dossier": str(source.relative_to(RACINE))
            if source.is_relative_to(RACINE) else str(source),
            "manifeste_amarrage": (
                empreinte_fichier(source / "MANIFESTE.json")
                if (source / "MANIFESTE.json").is_file() else None),
            "index_ligands": empreinte_fichier(LIGANDS / cible / jeu / "molecules.json"),
        },
        "effectifs": {
            "n_rescorables": len(rescorables),
            "n_rescorees": len(resultats),
            "n_echecs_amarrage_non_rescorables": len(echecs_amarrage),
            "echecs_amarrage": echecs_amarrage,
            "convention": ("un échec d'amarrage n'a pas de pose : il compte aux "
                           "effectifs au rang le plus mauvais, jamais exclu (§5)"),
        },
        "poses_hors_boite": hors_boite,
        "concordance_grille_directe": controle,
        "diagnostic_consensus": diagnostic,
        "fichiers": {
            "resultats": empreinte_arborescence(travail / "resultats", "*.json"),
        },
        "alertes": alertes,
        "n_alertes": len(alertes),
        "limites_declarees": [
            "Les deux fonctions sont corrélées entre elles, Vinardo étant dérivée "
            "de Vina : mêmes termes fonctionnels, rayons et poids réajustés. Le "
            "pouvoir de discrimination du consensus sera donc modeste. Un consensus "
            "plus riche existait ; il a été écarté pour une raison de méthode et "
            "non de performance (journal, 2026-09-30).",
            "Le mode score_only évalue la pose telle que l'amarrage l'a produite. "
            "Vinardo est donc jugée sur des géométries optimisées pour Vina, ce qui "
            "la pénalise. La mesure de ce qu'une minimisation locale lui "
            "apporterait a été posée et écartée : elle serait un réglage de plus "
            "sur esr1, pour un gain que rien ne motive.",
            "Les AUC de ce manifeste sont des AUC DE RÉGLAGE, sur sous-échantillon, "
            "opposables à aucune référence.",
        ],
        "provenance": Provenance(
            script=Path(__file__), graine=None,
            motif_graine=("score_only est déterministe : aucun tirage. Seul "
                          "l'échantillon du contrôle de concordance est tiré, à "
                          f"graine {parametres.concordance.graine}."),
            configurations=[CONFIG, GEL],
        ).en_dict(),
    }
    mf.ecrire(travail, contenu)

    n_consignees = consigner("5 — rescoring", cible, alertes)
    sortie = dossier_de_resultat(f"rescoring/{cible}",
                                 empreinte_config=empreinte_fichier(CONFIG))
    Provenance(script=Path(__file__), graine=None,
               motif_graine="score_only déterministe",
               configurations=[CONFIG, GEL]).ecrire(sortie)
    ecrire_json(sortie / "rapport.json", {
        **{k: v for k, v in contenu.items() if k != "effectifs"},
        "n_alertes_consignees_au_registre": n_consignees,
    })

    print("\n  AUC de réglage par fonction :")
    for nom, auc in diagnostic["auc_par_fonction"].items():
        print(f"     {nom:8s} {auc:.6f}")
    c = diagnostic["consensus_ponderation_egale"]
    print("  AUC du consensus à pondération égale :")
    for variante, auc in c["auc_par_variante"].items():
        meilleure = max(diagnostic["auc_par_fonction"].values())
        print(f"     {variante:36s} {auc:.6f}  ({auc - meilleure:+.6f} contre la "
              f"meilleure fonction seule)")
    print("  corrélation des rangs par molécule :")
    for paire, bloc in diagnostic["correlations"].items():
        print(f"     {paire} : Spearman {bloc['spearman_rangs_par_molecule']}, "
              f"Kendall {bloc['kendall_tau']}, même pose retenue "
              f"{bloc['fraction_meme_pose_retenue']:.1%}")
    print(f"\nrapport : {sortie.relative_to(RACINE)}/rapport.json")

    return Conclusion(
        verdict="RESCORE",
        message=(
            f"{len(resultats)} molécule(s) rescorée(s) par "
            f"{len(parametres.fonctions)} fonction(s), mode {parametres.mode}."
            + (f" {len(alertes)} alerte(s), aucune bloquante." if alertes else "")
        ),
        favorable=True,
        details={"auc_par_fonction": diagnostic["auc_par_fonction"],
                 "correlations": diagnostic["correlations"],
                 "alertes_detaillees": alertes},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
