# -*- coding: utf-8 -*-
"""§7 du protocole : la règle de décision, et le refus d'écrire un verdict partiel.

**C'est la pièce qui porte le critère de réussite du projet.** Deux choses y sont
tenues, et une seule fonction décide.

## La règle, telle que le gel la fixe

> **SANS_REFERENCE_OPPOSABLE** si `opposable == false` (§2).
> Sinon **RÉUSSITE** si la borne inférieure de l'IC 95 % de l'AUC > référence.
> Sinon **ÉCHEC**, *y compris lorsque l'AUC ponctuelle dépasse la référence sans
> que la borne basse la dépasse.*

> **Verdict global : RÉUSSITE si et seulement si les deux cibles sont en
> RÉUSSITE.** Test intersection-union ; aucune correction de multiplicité n'est
> appliquée, et aucune ne sera ajoutée a posteriori.

Deux clauses s'y ajoutent, et aucune des deux n'entre dans RÉUSSITE/ÉCHEC :

- **condition de lecture sur les propriétés** (§7) : si l'écart entre l'AUC du
  pipeline et celle de la ligne « propriétés seules » est inférieur à 0,05, le
  verdict écrit **en toutes lettres** que l'avantage du pipeline sur un simple
  tri physicochimique est faible, et qu'une RÉUSSITE ne peut pas être attribuée
  à l'amarrage ;
- **§10.5** : un résultat `post_hoc` **ne peut pas valoir verdict de réussite.**

## Le refus d'écrire un verdict incomplet

Le §0.3 exige qu'aucun résultat partiel ne soit écrit silencieusement. Ce module
l'applique au **schéma de sortie** : les 23 champs que le gel énumère sont
vérifiés présents avant toute écriture, et un champ absent refuse en code 5
`CONFORMITE` **sans rien écrire**.

Un champ peut valoir `null`, mais **seulement s'il figure dans
`champs_nuls_motives`** avec sa raison. C'est la différence entre « cette
grandeur n'existe pas pour cette cible, voici pourquoi » et « le calcul n'a pas
abouti et personne ne l'a remarqué ». Un `null` non motivé est un échec
silencieux, et le §2 de `REPRISE.md` en fait un bug.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from criblage.erreurs import ErreurConformite

REUSSITE = "REUSSITE"
ECHEC = "ECHEC"
SANS_REFERENCE = "SANS_REFERENCE_OPPOSABLE"

ECART_PROPRIETES_SIGNALE = 0.05     # §7, condition de lecture
ECART_DENOMINATEUR_SIGNALE = 0.001  # §5, obligation 3


def decider(auc: float, borne_basse: float, reference: float | None,
            opposable: bool, post_hoc: bool) -> dict[str, Any]:
    """La règle de décision du §7. **Une seule fonction décide.**

    L'ordre des clauses est celui du gel et il importe : l'opposabilité est
    examinée **avant** la comparaison, parce qu'une référence non opposable ne
    peut ni être franchie ni manquée.
    """
    if not opposable or reference is None:
        return {
            "verdict": SANS_REFERENCE,
            "motif": (
                "la référence n'est pas opposable au sens du §2 ; elle ne peut "
                "donc ni être franchie ni manquée"),
            "auc": auc, "borne_basse_ic95": borne_basse,
            "reference": reference, "reference_opposable": opposable,
            "post_hoc": post_hoc,
        }

    franchie = borne_basse > reference
    verdict = REUSSITE if franchie else ECHEC
    motif = (
        f"borne basse de l'IC 95 % ({borne_basse:.6f}) "
        f"{'>' if franchie else '≤'} référence ({reference:.6f})")

    # §10.5, et il s'applique APRÈS la règle, non à sa place : le résultat est
    # conservé et publié, étiqueté, non transformé en échec de mesure.
    reussite_interdite_par_post_hoc = False
    if franchie and post_hoc:
        verdict = ECHEC
        reussite_interdite_par_post_hoc = True
        motif += (" — mais le passage est post-hoc, et le §10.5 interdit qu'un "
                  "résultat post-hoc vaille verdict de réussite")

    return {
        "verdict": verdict, "motif": motif,
        "auc": auc, "borne_basse_ic95": borne_basse,
        "reference": reference, "reference_opposable": opposable,
        "post_hoc": post_hoc,
        "reussite_interdite_par_post_hoc": reussite_interdite_par_post_hoc,
        "auc_ponctuelle_depasse_sans_la_borne": (
            opposable and auc > reference and not franchie),
    }


def condition_lecture_proprietes(auc_pipeline: float,
                                 auc_proprietes: float) -> dict[str, Any]:
    """§7 : l'avantage du pipeline sur un tri physicochimique.

    « La condition **n'entre pas** dans RÉUSSITE/ÉCHEC, mais elle se lit au même
    rang que le verdict. »

    Motif, particulièrement aigu sur `casp3` : la poche S1 reconnaît un
    aspartate, ses actifs sont donc acides. Un enrichissement obtenu par tri
    physicochimique franchirait la barre sans rien démontrer — une réussite par
    biais de propriétés, c'est-à-dire un faux succès pré-enregistré.
    """
    ecart = auc_pipeline - auc_proprietes
    faible = ecart < ECART_PROPRIETES_SIGNALE
    return {
        "ecart": ecart,
        "seuil": ECART_PROPRIETES_SIGNALE,
        "avantage_faible": faible,
        "entre_dans_le_verdict": False,
        "phrase": (
            f"L'avantage du pipeline sur un simple tri physicochimique est "
            f"FAIBLE : écart de {ecart:.4f} entre l'AUC du pipeline "
            f"({auc_pipeline:.6f}) et celle de la ligne « propriétés seules » "
            f"({auc_proprietes:.6f}), sous le seuil de "
            f"{ECART_PROPRIETES_SIGNALE}. Une RÉUSSITE éventuelle NE PEUT PAS "
            f"être attribuée à l'amarrage."
            if faible else
            f"Écart de {ecart:.4f} entre l'AUC du pipeline et celle de la ligne "
            f"« propriétés seules » ; au-dessus du seuil de "
            f"{ECART_PROPRIETES_SIGNALE}."
        ),
    }


def ecarts_de_denominateur(auc_parente: float, auc_etat: float | None,
                           auc_dedupliquee: float | None) -> dict[str, Any]:
    """Les deux écarts de dénominateur, et leur signalement au-delà d'un millième.

    L'écart de **déduplication** est exigé par le §5. L'écart
    d'**agrégation** est ajouté par la décision du 2026-10-05, qui retient la
    parente comme dénominateur : il est le symétrique du premier, et il rend ce
    choix visible et réfutable au lieu de le cacher dans un compte.
    """
    ecarts: dict[str, Any] = {}
    for nom, valeur in (("ecart_agregation_auc", auc_etat),
                        ("ecart_deduplication_auc", auc_dedupliquee)):
        if valeur is None:
            ecarts[nom] = None
            continue
        ecart = valeur - auc_parente
        ecarts[nom] = {
            "valeur": ecart,
            "auc_du_denominateur_alternatif": valeur,
            "depasse_un_millieme": abs(ecart) > ECART_DENOMINATEUR_SIGNALE,
        }
    signales = [n for n, b in ecarts.items()
                if isinstance(b, dict) and b["depasse_un_millieme"]]
    return {
        "denominateur_retenu": "parente",
        "ecarts": ecarts,
        "seuil": ECART_DENOMINATEUR_SIGNALE,
        "a_signaler_en_toutes_lettres": signales,
        "phrase": (
            "Écart de dénominateur supérieur à un millième sur : "
            + ", ".join(signales)
            + ". Le dénominateur retenu est la parente (décision du 2026-10-05) ; "
              "les AUC des deux autres dénominateurs sont rapportées ci-dessus "
              "pour qu'un lecteur qui juge cette lecture fausse y trouve son "
              "chiffre."
            if signales else
            "Les écarts de dénominateur restent sous un millième."
        ),
    }


def verdict_global(par_cible: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """§7 : RÉUSSITE si et seulement si **toutes** les cibles d'étalonnage le sont.

    Test intersection-union. L'exigence de conjonction contrôle déjà le risque
    de première espèce ; aucune correction de multiplicité n'est appliquée, et
    le gel interdit d'en ajouter une a posteriori.
    """
    verdicts = {c: b["verdict"] for c, b in par_cible.items()}
    toutes_reussies = bool(verdicts) and all(v == REUSSITE for v in verdicts.values())
    sans_reference = [c for c, v in verdicts.items() if v == SANS_REFERENCE]
    return {
        "verdict": REUSSITE if toutes_reussies else ECHEC,
        "par_cible": verdicts,
        "test": "intersection-union",
        "correction_de_multiplicite": (
            "aucune, et aucune ne sera ajoutée a posteriori (§7)"),
        "cibles_sans_reference_opposable": sans_reference,
        "motif": (
            "les deux cibles d'étalonnage sont en RÉUSSITE" if toutes_reussies
            else "au moins une cible n'est pas en RÉUSSITE : "
                 + ", ".join(f"{c} = {v}" for c, v in sorted(verdicts.items())
                             if v != REUSSITE)
        ),
    }


# --------------------------------------------------------------------------
# Validation du schéma de sortie, et écriture
# --------------------------------------------------------------------------

def valider_schema(contenu: dict[str, Any], gel: dict[str, Any]) -> dict[str, Any]:
    """Vérifie les 23 champs que le gel énumère. Refuse SANS rien écrire.

    Un champ peut valoir `null` **seulement** s'il figure dans
    `champs_nuls_motives` avec sa raison. Sinon le `null` est un échec
    silencieux : la différence entre « cette grandeur n'existe pas pour cette
    cible, voici pourquoi » et « le calcul n'a pas abouti et personne ne l'a
    remarqué ».
    """
    attendus = list(gel.get("sorties", {}).get("champs", []))
    if not attendus:
        raise ErreurConformite(
            "le gel n'énumère aucun champ de sortie",
            remede="sorties.champs du gel fixe le schéma de verdict.json")

    motives = contenu.get("champs_nuls_motives") or {}
    absents = [c for c in attendus if c not in contenu]
    nuls_non_motives = [c for c in attendus
                        if c in contenu and contenu[c] is None
                        and c not in motives]
    motifs_vides = [c for c, m in motives.items()
                    if not isinstance(m, str) or len(m.strip()) < 15]

    if absents or nuls_non_motives or motifs_vides:
        raise ErreurConformite(
            f"schéma de verdict incomplet : {len(absents)} champ(s) absent(s), "
            f"{len(nuls_non_motives)} champ(s) nul(s) non motivé(s), "
            f"{len(motifs_vides)} motif(s) insuffisant(s)",
            remede=(
                "le §0.3 interdit d'écrire un résultat partiel silencieusement, "
                "et le gel énumère les champs obligatoires. Un champ qui ne peut "
                "pas être calculé se déclare dans champs_nuls_motives avec sa "
                "raison ; sans cela, rien n'est écrit. Un null non motivé ne se "
                "distingue pas d'un calcul qui n'a pas abouti."
            ),
            details={"champs_absents": absents,
                     "champs_nuls_non_motives": nuls_non_motives,
                     "motifs_insuffisants": motifs_vides,
                     "n_champs_attendus": len(attendus)},
        )
    return {
        "n_champs_attendus": len(attendus),
        "n_champs_nuls_motives": len(motives),
        "champs_nuls_motives": sorted(motives),
        "schema_conforme": True,
    }


def ecrire(dossier: Path, contenu: dict[str, Any],
           gel: dict[str, Any]) -> dict[str, Any]:
    """Valide puis écrit `verdict.json`. L'ordre n'est pas négociable.

    La validation précède l'écriture, et l'écriture passe par un fichier
    temporaire renommé : un `verdict.json` tronqué par une interruption serait
    un résultat partiel, ce que le §0.3 interdit.
    """
    releve = valider_schema(contenu, gel)
    contenu = dict(contenu)
    contenu["validation_du_schema"] = releve

    dossier.mkdir(parents=True, exist_ok=True)
    cible = dossier / "verdict.json"
    temporaire = dossier / "verdict.json.partiel"
    temporaire.write_text(
        json.dumps(contenu, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporaire.replace(cible)
    return {"chemin": str(cible), "validation": releve}
