# -*- coding: utf-8 -*-
"""§3 du protocole : la métrique primaire et les dix secondaires.

**La hiérarchie est structurelle, non documentaire.** Le gel pose
`promotion_metrique_secondaire_interdite: true`, et ce module le rend vrai dans
sa forme : `primaire()` ne rend qu'une AUC, `secondaires()` ne rend jamais
d'AUC décisionnelle, et c'est `verdict.py` qui n'accepte que la première. Une
métrique secondaire n'a pas de chemin de code vers le verdict.

## Les trois dénominateurs

Décision du 2026-10-05 (journal), qui tranche la tension que le §5 et le
manifeste de l'étape 2 renvoyaient tous deux à l'étape 7 :

| dénominateur | rôle |
|---|---|
| **parente** — identifiant DUD-E, états agrégés au `max` | **décide** |
| état — aucune agrégation | secondaire, `ecart_agregation_*` |
| parente dédupliquée par InChIKey | secondaire, `ecart_deduplication_*` |

`effectifs_bruts` se lit **« non dédupliqués », non « non agrégés »** : agréger
les états défait un artefact produit par **notre** étape 2, dédupliquer par
InChIKey défairait le fichier de DUD-E. Les trois sont calculés et rapportés
pour que le choix soit **visible et réfutable** au lieu d'être caché dans un
compte.

## Le seuil des EF : deux questions distinctes, deux réponses

Elles se confondent facilement, et les confondre fabriquait un écart silencieux
avec les valeurs publiées.

**1. Où couper, quand la fraction ne tombe pas sur un entier ?** `ceil`. À 0,5 %
de 1 580 molécules, le seuil vaut 7,9 et **8 molécules sont retenues**. Motif :
c'est la convention de RDKit, donc celle sous laquelle les EF publiés ont été
calculés, et la comparabilité est l'objet même de ce protocole. Retenir « 7,9
molécules » n'aurait d'ailleurs aucun sens en l'absence d'ex aequo — une
molécule est dans les 0,5 % ou elle n'y est pas.

*Cet écart a été trouvé en confrontant les EF à `rdkit.ML.Scoring`, le
2026-10-05 : AUC et BEDROC concordaient à la précision machine, les EF non.
Une convention non déclarée est un écart en attente.*

**2. Comment traiter les ex aequo au rang de coupure ?** Au prorata. Le rang de
coupure tombe en général au milieu d'un groupe de scores égaux ; trancher par
l'ordre d'arrivée rendrait l'EF dépendant de l'ordre de lecture des fichiers.
Le groupe à cheval contribue donc au prorata de sa part retenue — c'est
l'espérance sous départage aléatoire, elle est déterministe et indépendante de
l'ordre. RDKit, lui, tranche par l'ordre de la liste, et c'est sur ce point que
nous nous écartons délibérément.
"""

from __future__ import annotations

import math
from typing import Any, Sequence

from criblage.erreurs import ErreurConformite
from criblage.validation.noyau import (
    SCORE_ECHEC,
    auc_mann_whitney,
    verifier_coherence_de_signe,
)

# Définition de DUD-E : logAUC ajusté sur trois décades, borne basse 0,001,
# duquel est soustrait le logAUC de la courbe aléatoire, de sorte que le hasard
# vaille 0 %. Retenu pour que nos valeurs soient lisibles à côté de celles que
# DUD-E publie — 24,73 pour aces, 16,05 pour casp3.
LOGAUC_BORNE = 0.001
LOGAUC_DECADES = 3.0
LOGAUC_HASARD_PCT = 14.462


# --------------------------------------------------------------------------
# Les trois classements
# --------------------------------------------------------------------------

def classements(parentes: Sequence[dict[str, Any]],
                etats: Sequence[dict[str, Any]] | None = None
                ) -> dict[str, dict[str, Any]]:
    """Construit les trois populations sur lesquelles les métriques se calculent.

    `parentes` est la sortie de `noyau.agreger_par_parente`. `etats` est la
    liste **non agrégée**, nécessaire au seul écart d'agrégation.

    **Les deux doivent porter la même forme** : les clés `classe`, `score` et
    `identifiant`, le score valant `noyau.SCORE_ECHEC` pour un échec. Les
    relevés bruts de l'étape 5 portent `score_classement` et `conclu` : c'est à
    l'appelant de les normaliser, et `normaliser_etats()` le fait. Les passer
    tels quels levait un `KeyError: 'score'` — défaut trouvé le 2026-10-05 au
    premier passage de bout en bout, qu'aucune épreuve de refus ne révélait.
    """
    jeux: dict[str, dict[str, Any]] = {}

    jeux["parente"] = _separer(parentes, "identifiant")
    jeux["parente"]["role"] = "DÉCIDE — unité d'analyse du gel, états agrégés au max"

    if etats is not None:
        jeux["etat"] = _separer(etats, "nom_fichier")
        jeux["etat"]["role"] = (
            "secondaire — aucune agrégation ; sert à l'écart d'agrégation")

    # Déduplication par InChIKey, au max du score, cohérente avec agregation = max.
    par_cle: dict[str, dict[str, Any]] = {}
    sans_cle = 0
    for p in parentes:
        cle = p.get("inchikey")
        if not cle:
            sans_cle += 1
            cle = f"__sans_inchikey__{p['identifiant']}"
        existant = par_cle.get(cle)
        if existant is None:
            par_cle[cle] = dict(p)
        else:
            if existant["classe"] != p["classe"]:
                raise ErreurConformite(
                    f"InChIKey « {cle} » porté par un actif et un leurre",
                    remede=(
                        "un doublon actif/leurre est une erreur fatale (§5). "
                        "L'étape 0 vérifie déjà la contamination à l'InChIKey "
                        "et au squelette ; une détection ici signale une "
                        "régression en amont."
                    ),
                )
            existant["score"] = max(existant["score"], p["score"])
    jeux["parente_dedupliquee"] = _separer(list(par_cle.values()), "identifiant")
    jeux["parente_dedupliquee"]["role"] = (
        "secondaire — sert à l'écart de déduplication ; INTERDITE au verdict par "
        "denominateur_metriques = effectifs_bruts")
    jeux["parente_dedupliquee"]["n_sans_inchikey"] = sans_cle

    return jeux


def normaliser_etats(etats: Sequence[dict[str, Any]],
                    echecs_amont: Sequence[dict[str, Any]] = ()
                    ) -> list[dict[str, Any]]:
    """Met les relevés bruts de l'étape 5 à la forme que `classements` attend.

    Les échecs amont — molécules sans conformère — n'ont aucun état dans les
    relevés de l'étape 5 : elles n'ont jamais été amarrées. Elles entrent ici
    pour **un** état chacune, au pire score. Les omettre les exclurait du
    dénominateur « état », ce que le §5 interdit, et l'écart d'agrégation
    comparerait alors deux populations au lieu de deux agrégations.
    """
    normalises = [
        {"identifiant": e["identifiant"], "classe": e["classe"],
         "nom_fichier": e.get("nom_fichier"),
         "score": (e["score_classement"]
                   if e.get("conclu") and e.get("score_classement") is not None
                   else SCORE_ECHEC)}
        for e in etats
    ]
    normalises.extend(
        {"identifiant": e["identifiant"], "classe": e["classe"],
         "nom_fichier": None, "score": SCORE_ECHEC}
        for e in echecs_amont
    )
    return normalises


def _separer(observations: Sequence[dict[str, Any]], cle_nom: str) -> dict[str, Any]:
    actifs = [o["score"] for o in observations if o["classe"] == "actif"]
    leurres = [o["score"] for o in observations if o["classe"] == "leurre"]
    if not actifs or not leurres:
        raise ErreurConformite(
            f"population inutilisable : {len(actifs)} actif(s), "
            f"{len(leurres)} leurre(s)"
        )
    return {
        "scores_actifs": actifs, "scores_leurres": leurres,
        "n_actifs": len(actifs), "n_leurres": len(leurres),
        "n": len(actifs) + len(leurres),
        "n_actifs_en_echec": sum(1 for s in actifs if s == SCORE_ECHEC),
        "n_leurres_en_echec": sum(1 for s in leurres if s == SCORE_ECHEC),
        "cle": cle_nom,
    }


# --------------------------------------------------------------------------
# Métrique primaire
# --------------------------------------------------------------------------

def primaire(jeu: dict[str, Any]) -> dict[str, Any]:
    """AUC ROC sur la population qui décide. **La seule qui décide.**

    Le contrôle de signe est bloquant et il est appelé ici : c'est le point où
    une inversion passerait inaperçue en renvoyant un nombre plausible.
    """
    auc = auc_mann_whitney(jeu["scores_actifs"], jeu["scores_leurres"])
    signe = verifier_coherence_de_signe(jeu["scores_actifs"], jeu["scores_leurres"],
                                        auc)
    return {
        "metrique": "auc_roc",
        "valeur": auc,
        "n_actifs": jeu["n_actifs"], "n_leurres": jeu["n_leurres"],
        "denominateur": "parente",
        "coherence_de_signe": signe,
        "portee": (
            "MÉTRIQUE PRIMAIRE. Une seule métrique décide du verdict "
            "(§3 du protocole), et le gel interdit d'en promouvoir une autre."
        ),
    }


# --------------------------------------------------------------------------
# Courbe ROC, ex aequo compris
# --------------------------------------------------------------------------

def _courbe_roc(scores_actifs: Sequence[float],
                scores_leurres: Sequence[float]) -> list[tuple[float, float]]:
    """Points (FPR, TPR) aux frontières des groupes d'ex aequo.

    Les groupes d'ex aequo donnent un segment oblique, ce qui est la lecture
    correcte : à l'intérieur d'un groupe, aucun ordre n'est justifié.
    """
    marques = [(s, 1) for s in scores_actifs] + [(s, 0) for s in scores_leurres]
    marques.sort(key=lambda x: -x[0])
    na, nl = len(scores_actifs), len(scores_leurres)

    points = [(0.0, 0.0)]
    vrais = faux = 0
    i = 0
    while i < len(marques):
        j = i
        while j + 1 < len(marques) and marques[j + 1][0] == marques[i][0]:
            j += 1
        for k in range(i, j + 1):
            if marques[k][1]:
                vrais += 1
            else:
                faux += 1
        points.append((faux / nl, vrais / na))
        i = j + 1
    return points


def logauc(scores_actifs: Sequence[float],
           scores_leurres: Sequence[float]) -> dict[str, Any]:
    """logAUC ajusté de DUD-E : trois décades, borne 0,001, hasard à 0 %.

    Intégration de TPR par rapport à log10(FPR), sur les segments de la courbe
    ROC tronqués à [0,001 ; 1]. Sur un segment où FPR va de f1 à f2 et TPR de t1
    à t2 linéairement :

        ∫ TPR d(log10 FPR) = [ A · ln(f2/f1) + (t2 − t1) ] / ln 10
        avec A = t1 − (t2 − t1) · f1 / (f2 − f1)

    Rendu en **pourcentage**, comme DUD-E le publie, et **ajusté** : le logAUC
    de la courbe aléatoire (14,462 %) est soustrait, de sorte que le hasard
    vaille 0.
    """
    points = _courbe_roc(scores_actifs, scores_leurres)
    total = 0.0
    for (f1, t1), (f2, t2) in zip(points, points[1:]):
        # Tronquer le segment à la fenêtre [borne ; 1].
        g1, g2 = max(f1, LOGAUC_BORNE), min(f2, 1.0)
        if g2 <= g1:
            continue
        if f2 == f1:
            continue  # segment vertical : aucune largeur en FPR
        pente = (t2 - t1) / (f2 - f1)
        u1 = t1 + pente * (g1 - f1)
        u2 = t1 + pente * (g2 - f1)
        a = u1 - pente * g1
        total += (a * math.log(g2 / g1) + pente * (g2 - g1)) / math.log(10.0)

    brut_pct = 100.0 * total / LOGAUC_DECADES
    return {
        "logauc_pct": brut_pct - LOGAUC_HASARD_PCT,
        "logauc_brut_pct": brut_pct,
        "borne": LOGAUC_BORNE, "decades": LOGAUC_DECADES,
        "logauc_du_hasard_pct": LOGAUC_HASARD_PCT,
        "convention": (
            "définition de DUD-E, hasard à 0 %. Retenue pour la lisibilité à "
            "côté des valeurs publiées — 24,73 pour aces, 16,05 pour casp3. "
            "AUCUN pouvoir décisionnel (§3)."
        ),
    }


def enrichissement(scores_actifs: Sequence[float],
                   scores_leurres: Sequence[float],
                   fraction: float) -> dict[str, Any]:
    """EF à une fraction du classement, groupe d'ex aequo au prorata.

    Un seuil tombe en général au milieu d'un groupe d'ex aequo. Trancher par
    l'ordre d'arrivée rendrait l'EF dépendant de l'ordre de lecture des
    fichiers ; le groupe à cheval contribue donc au prorata de sa part retenue.
    C'est l'espérance sous départage aléatoire, et elle est déterministe.
    """
    na, nl = len(scores_actifs), len(scores_leurres)
    n = na + nl
    # Seuil ENTIER par plafond : convention de RDKit, donc celle sous laquelle
    # les EF publiés ont été calculés. Voir l'en-tête du module, point 1.
    seuil = math.ceil(fraction * n)
    if seuil < 1:
        return {"ef": None, "fraction": fraction, "n_retenus": 0,
                "motif": (
                    f"la fraction {fraction} retient moins d'une molécule sur "
                    f"{n} ; l'EF n'est pas défini")}

    marques = [(s, 1) for s in scores_actifs] + [(s, 0) for s in scores_leurres]
    marques.sort(key=lambda x: -x[0])

    actifs_retenus = 0.0
    retenus = 0.0
    i = 0
    while i < len(marques) and retenus < seuil:
        j = i
        while j + 1 < len(marques) and marques[j + 1][0] == marques[i][0]:
            j += 1
        taille = j - i + 1
        actifs_du_groupe = sum(1 for k in range(i, j + 1) if marques[k][1])
        place = seuil - retenus
        if taille <= place:
            actifs_retenus += actifs_du_groupe
            retenus += taille
        else:
            part = place / taille
            actifs_retenus += actifs_du_groupe * part
            retenus += place
            break
        i = j + 1

    taux_retenu = actifs_retenus / retenus if retenus else 0.0
    taux_global = na / n
    return {
        "ef": taux_retenu / taux_global if taux_global else None,
        "fraction": fraction,
        "n_retenus": retenus,
        "n_actifs_retenus": actifs_retenus,
        "seuil_entier_par_plafond": seuil,
        "conventions": {
            "coupure": "ceil(fraction × n), comme RDKit — comparabilité",
            "ex_aequo": "au prorata du groupe à cheval, contrairement à RDKit "
                        "qui tranche par l'ordre de la liste",
        },
    }


def bedroc(scores_actifs: Sequence[float],
           scores_leurres: Sequence[float], alpha: float) -> dict[str, Any]:
    """BEDROC de Truchon et Bayly. Ex aequo au rang moyen du groupe.

    Les ex aequo reçoivent le rang moyen de leur groupe, comme le gel le
    prescrit pour l'AUC (`ex_aequo = rang_moyen`) : employer l'ordre d'arrivée
    rendrait le BEDROC dépendant de l'ordre de lecture des fichiers.
    """
    na, nl = len(scores_actifs), len(scores_leurres)
    n = na + nl
    ratio = na / n

    marques = [(s, 1) for s in scores_actifs] + [(s, 0) for s in scores_leurres]
    marques.sort(key=lambda x: -x[0])

    rangs_actifs: list[float] = []
    i = 0
    while i < len(marques):
        j = i
        while j + 1 < len(marques) and marques[j + 1][0] == marques[i][0]:
            j += 1
        rang_moyen = (i + j) / 2 + 1
        rangs_actifs.extend(rang_moyen for k in range(i, j + 1) if marques[k][1])
        i = j + 1

    somme = sum(math.exp(-alpha * r / n) for r in rangs_actifs)
    rie_denominateur = ratio * (1 - math.exp(-alpha)) / (math.exp(alpha / n) - 1)
    if rie_denominateur == 0:
        return {"bedroc": None, "alpha": alpha,
                "motif": "dénominateur du RIE nul"}
    rie = (somme / na) / (rie_denominateur / na) if na else None

    facteur = (ratio * math.sinh(alpha / 2)
               / (math.cosh(alpha / 2) - math.cosh(alpha / 2 - alpha * ratio)))
    decalage = 1.0 / (1.0 - math.exp(alpha * (1 - ratio)))
    return {
        "bedroc": rie * facteur + decalage,
        "rie": rie, "alpha": alpha, "ratio_actifs": ratio,
        "ex_aequo": "rang_moyen",
    }
