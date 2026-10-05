# -*- coding: utf-8 -*-
"""Primitives communes au réglage et au verdict : agrégation, AUC, signe.

**Pourquoi ce module existe.** `metriques_reglage` et l'étape 7 ont besoin des
mêmes primitives, et les deux réponses naïves étaient mauvaises :

- réimplémenter l'AUC dans l'étape 7 donnait **deux chances de se tromper de
  signe**, et le signe est l'erreur qui inverse l'AUC sans rien casser ;
- importer `metriques_reglage` depuis l'étape 7 faisait exactement ce que
  l'en-tête de ce module proscrit — une étape 7 écrite comme sous-produit d'un
  balayage.

D'où l'extraction : un module neutre, importé par les deux, qui n'appartient à
aucun des deux.

**La contrepartie, qui est dans le code et non en commentaire.** Un noyau
partagé propage aussi les bugs. `controler_non_regression()` recalcule l'AUC du
sous-échantillon d'`esr1` et refuse si elle ne retrouve pas la valeur consignée
au dépôt le 2026-09-30. C'est un contrôle réfutable par une mesure déjà
présente, vérifié **automatiquement** et non sur relecture.

**Trois dénominateurs, un seul décide.** Décision du 2026-10-05 (journal) qui
tranche la tension du §5 : `effectifs_bruts` se lit « non dédupliqués », non
« non agrégés ». L'unité qui décide est la **parente**, identifiant DUD-E ;
l'agrégation des états défait un artefact produit par notre étape 2, la
déduplication par InChIKey défairait le fichier de DUD-E et reste interdite.
Les trois comptes sont calculés et rapportés, un seul décide.
"""

from __future__ import annotations

from typing import Any, Iterable, Sequence

from criblage.erreurs import ErreurConfiguration, ErreurConformite

# Le score de classement est l'OPPOSÉ de l'affinité Vina : plus grand vaut
# mieux. Un échec reçoit -inf, donc le rang le plus mauvais, jamais l'exclusion.
SCORE_ECHEC = float("-inf")
CLASSES = ("actif", "leurre")

# Valeur de non-régression : AUC du sous-échantillon 3:1 d'`esr1`, graine
# d'amarrage 20260929, score brut de l'étape 4. Mesurée le 2026-09-30 et
# consignée en trois endroits du dépôt — rapport du diagnostic, journal des
# décisions, §8 de REPRISE.md. Si ce nombre change, c'est le noyau qui a changé.
AUC_NON_REGRESSION = 0.798352
TOLERANCE_NON_REGRESSION = 5e-7  # arrondi à 6 décimales des valeurs consignées


# --------------------------------------------------------------------------
# Agrégation des états par parente
# --------------------------------------------------------------------------

def agreger_par_parente(resultats: Iterable[dict[str, Any]],
                        echecs_amont: Iterable[dict[str, Any]] = ()
                        ) -> dict[str, Any]:
    """Réduit les états d'une même parente à son meilleur score de classement.

    « Meilleur » signifie plus grand score de classement, c'est-à-dire affinité
    la plus négative. C'est ce que prescrit `agregation = max` du gel, lu sur le
    score de classement et non sur l'affinité brute — les deux vont en sens
    contraire, et les confondre retiendrait la pire pose de chaque parente.

    Les échecs AMONT — molécules dont l'étape 2 n'a pas engendré de conformère —
    n'ont pas de résultat d'amarrage : elles n'en ont jamais eu l'occasion. Les
    omettre les EXCLURAIT, ce que le §5 interdit ; elles entrent donc au score
    le plus mauvais. Une parente dont un état a échoué en amont mais dont un
    autre a été amarré conserve son meilleur score : le maximum absorbe l'échec
    sans le masquer, et `n_etats_en_echec` le consigne.
    """
    par_identifiant: dict[str, dict[str, Any]] = {}
    n_etats = 0

    for echec in echecs_amont:
        n_etats += 1
        entree = par_identifiant.setdefault(echec["identifiant"], {
            "identifiant": echec["identifiant"], "classe": echec["classe"],
            "score": SCORE_ECHEC, "n_etats": 0, "n_etats_en_echec": 0,
            "echec_amont": True,
            "inchikey": echec.get("inchikey"),
        })
        entree["n_etats"] += 1
        entree["n_etats_en_echec"] += 1

    for resultat in resultats:
        n_etats += 1
        identifiant = resultat["identifiant"]
        classe = resultat["classe"]
        if classe not in CLASSES:
            raise ErreurConformite(f"classe inconnue : « {classe} »")
        score = (resultat.get("score_classement")
                 if resultat.get("conclu") else SCORE_ECHEC)
        if score is None:
            score = SCORE_ECHEC

        entree = par_identifiant.setdefault(identifiant, {
            "identifiant": identifiant, "classe": classe,
            "score": SCORE_ECHEC, "n_etats": 0, "n_etats_en_echec": 0,
            "inchikey": resultat.get("inchikey"),
        })
        if entree["classe"] != classe:
            raise ErreurConformite(
                f"identifiant « {identifiant} » porté par deux classes : "
                f"{entree['classe']} et {classe}",
                remede="une contamination actifs/leurres est une erreur fatale (§5)",
            )
        entree["n_etats"] += 1
        if score == SCORE_ECHEC:
            entree["n_etats_en_echec"] += 1
        # L'InChIKey d'une parente est celui de son premier état rencontré. Les
        # états d'un même identifiant sont des protomères ou des stéréoisomères :
        # leurs InChIKey peuvent différer par la couche de protonation. Seule la
        # déduplication en dépend, et elle est une métrique secondaire.
        if entree.get("inchikey") is None:
            entree["inchikey"] = resultat.get("inchikey")
        entree["score"] = max(entree["score"], score)

    parentes = sorted(par_identifiant.values(), key=lambda p: p["identifiant"])
    return {
        "parentes": parentes,
        "n_etats": n_etats,
        "n_parentes": len(parentes),
        "n_parentes_sans_aucun_etat_amarre": sum(
            1 for p in parentes if p["score"] == SCORE_ECHEC),
        "n_parentes_en_echec_amont": sum(
            1 for p in parentes if p.get("echec_amont")),
        "n_etats_surnumeraires": n_etats - len(parentes),
        "unite": "identifiant_dude",
        "regle": "meilleur score de classement des états, soit la meilleure affinité",
        "renvoi": "interprétation du 2026-09-28, journal/decisions.md",
    }


# --------------------------------------------------------------------------
# AUC et contributions par molécule
# --------------------------------------------------------------------------

def auc_mann_whitney(scores_actifs: Sequence[float],
                     scores_leurres: Sequence[float]) -> float:
    """AUC par la statistique U, ex aequo au rang moyen.

    Rend P(score d'un actif > score d'un leurre), les ex aequo comptant pour un
    demi. C'est l'estimateur que le gel désigne (`estimateur_auc =
    mann_whitney_u`) avec sa règle d'ex aequo (`ex_aequo = rang_moyen`) : les
    deux coïncident, un ex aequo valant 0,5 dans la somme des comparaisons.
    """
    if not scores_actifs or not scores_leurres:
        raise ErreurConformite("AUC indéfinie : une des deux classes est vide")

    ensemble = sorted(list(scores_actifs) + list(scores_leurres))
    rangs: dict[float, float] = {}
    i = 0
    while i < len(ensemble):
        j = i
        while j + 1 < len(ensemble) and ensemble[j + 1] == ensemble[i]:
            j += 1
        rangs[ensemble[i]] = (i + j) / 2 + 1
        i = j + 1

    somme = sum(rangs[s] for s in scores_actifs)
    na, nl = len(scores_actifs), len(scores_leurres)
    u = somme - na * (na + 1) / 2
    return u / (na * nl)


def contributions(scores_actifs: Sequence[float],
                 scores_leurres: Sequence[float]) -> dict[str, Any]:
    """Contribution de chaque molécule à la statistique U. Base du jackknife.

    **Pourquoi cette fonction existe.** Le gel exige un IC BCa en contrôle, et le
    BCa demande une accélération par jackknife, soit en apparence autant de
    recalculs d'AUC que de molécules — 21 046 sur le jeu complet d'`esr1`. La
    forme exacte évite ces recalculs :

        s_i = #{leurres de score < a_i} + ½ · #{leurres de score = a_i}
        t_j = #{actifs  de score > d_j} + ½ · #{actifs  de score = d_j}

    de sorte que `U = Σ s_i = Σ t_j`, et que l'AUC en laissant-un-de-côté vaut

        AUC₋ᵢ = (U − s_i) / ((n_a − 1) · n_d)     pour un actif i
        AUC₋ⱼ = (U − t_j) / (n_a · (n_d − 1))     pour un leurre j

    Chaque valeur en O(1) après un tri. **Une optimisation non vérifiée
    fabriquerait un IC faux sans rien casser**, d'où deux garde-fous : l'égalité
    `Σ s_i = Σ t_j` est vérifiée ici même, et `incertitude.py` confronte la forme
    exacte à un jackknife naïf sur le sous-échantillon, là où les 1 532 recalculs
    sont abordables.
    """
    np = _numpy()
    actifs = np.asarray(scores_actifs, dtype=float)
    leurres = np.asarray(scores_leurres, dtype=float)
    na, nl = len(actifs), len(leurres)
    if na == 0 or nl == 0:
        raise ErreurConformite("contributions indéfinies : une classe est vide")

    leurres_tries = np.sort(leurres)
    gauche = np.searchsorted(leurres_tries, actifs, side="left")
    droite = np.searchsorted(leurres_tries, actifs, side="right")
    s = gauche + 0.5 * (droite - gauche)

    actifs_tries = np.sort(actifs)
    gauche_a = np.searchsorted(actifs_tries, leurres, side="left")
    droite_a = np.searchsorted(actifs_tries, leurres, side="right")
    t = (na - droite_a) + 0.5 * (droite_a - gauche_a)

    u_actifs, u_leurres = float(s.sum()), float(t.sum())
    # Identité algébrique, non une propriété des données : les deux sommes
    # comptent les mêmes paires. Un écart signalerait une erreur de bord dans
    # les recherches dichotomiques, que rien d'autre ne révélerait.
    if abs(u_actifs - u_leurres) > 1e-6 * max(1.0, abs(u_actifs)):
        raise ErreurConformite(
            f"contributions incohérentes : Σs = {u_actifs}, Σt = {u_leurres}",
            remede=(
                "les deux sommes comptent les mêmes paires actif/leurre ; un "
                "écart est une erreur de bord dans le comptage des ex aequo, "
                "non une propriété des données"
            ),
        )
    return {"s_actifs": s, "t_leurres": t, "u": u_actifs,
            "n_actifs": na, "n_leurres": nl,
            "auc": u_actifs / (na * nl)}


def _numpy():
    try:
        import numpy as np  # type: ignore
        return np
    except ImportError as e:
        raise ErreurConfiguration(
            f"numpy est requis : {e}",
            remede="activer l'environnement « criblage »",
        ) from e


# --------------------------------------------------------------------------
# Contrôle de signe — bloquant
# --------------------------------------------------------------------------

def verifier_coherence_de_signe(scores_actifs: Sequence[float],
                                scores_leurres: Sequence[float],
                                auc: float) -> dict[str, Any]:
    """Refuse si le sens de l'AUC contredit les moyennes de score.

    BLOQUANT depuis le 2026-09-30. C'était une mesure consignée, et c'était une
    erreur de place : une AUC dont le sens contredit les moyennes de score est
    une **impossibilité logique**, non une propriété des données. Aucun cas
    légitime ne justifie de continuer, et le laisser passer inverserait toutes
    les AUC sans rien casser d'autre.

    Les échecs sont retirés des moyennes : -inf les rendrait indéfinies. Ils
    gardent en revanche leur rang le plus mauvais dans l'AUC.
    """
    finis_a = [s for s in scores_actifs if s != SCORE_ECHEC]
    finis_l = [s for s in scores_leurres if s != SCORE_ECHEC]
    moyenne_a = sum(finis_a) / len(finis_a) if finis_a else None
    moyenne_l = sum(finis_l) / len(finis_l) if finis_l else None

    if moyenne_a is None or moyenne_l is None:
        return {
            "verifiee": False,
            "motif_non_verifiee": (
                "une classe entière est en échec d'amarrage ; les moyennes de "
                "score sont indéfinies"
            ),
            "bloquant_depuis": "2026-09-30",
        }

    if (moyenne_a > moyenne_l) != (auc > 0.5):
        raise ErreurConformite(
            "le sens de l'AUC contredit les moyennes de score : moyenne actifs "
            f"{moyenne_a:.3f}, leurres {moyenne_l:.3f}, AUC {auc:.4f}",
            remede=(
                "la convention de signe est inversée quelque part. Le score de "
                "classement est l'opposé de l'affinité Vina, plus grand valant "
                "mieux ; l'agrégation « max » du gel porte sur ce score de "
                "classement et non sur l'affinité brute. Ce refus ne se "
                "contourne pas : une AUC de sens inverse serait indiscernable "
                "d'un résultat."
            ),
            details={"moyenne_actifs": round(moyenne_a, 4),
                     "moyenne_leurres": round(moyenne_l, 4),
                     "auc": round(auc, 6)},
        )
    return {
        "verifiee": True,
        "bloquant_depuis": "2026-09-30",
        "score_classement_moyen": {"actifs": round(moyenne_a, 4),
                                   "leurres": round(moyenne_l, 4)},
        "commentaire": (
            "Contrôle BLOQUANT : une AUC dont le sens contredit les moyennes de "
            "score est une impossibilité logique. Il était une mesure consignée "
            "jusqu'au 2026-09-30, ce qui était une erreur de place."
        ),
    }


# --------------------------------------------------------------------------
# Non-régression du noyau partagé
# --------------------------------------------------------------------------

def controler_non_regression(scores_actifs: Sequence[float],
                             scores_leurres: Sequence[float]) -> dict[str, Any]:
    """Recalcule l'AUC du sous-échantillon d'`esr1` et refuse si elle a changé.

    C'est la contrepartie du noyau partagé. Un module commun à `metriques_reglage`
    et à l'étape 7 propage ses bugs aux deux, et une divergence silencieuse entre
    une AUC de réglage et une AUC de verdict rendrait toute la chaîne de réglage
    non interprétable. Ce contrôle est ce qui rend le partage acceptable : il
    oppose le noyau à une mesure **déjà au dépôt**, automatiquement.

    Appelé par l'étape 7 lorsqu'elle tourne sur le sous-échantillon 3:1 d'`esr1`
    à la graine 20260929. Hors de ce cas, il n'y a rien à quoi comparer.
    """
    auc = auc_mann_whitney(scores_actifs, scores_leurres)
    ecart = abs(auc - AUC_NON_REGRESSION)
    if ecart > TOLERANCE_NON_REGRESSION:
        raise ErreurConformite(
            f"non-régression du noyau rompue : AUC recalculée {auc:.6f}, "
            f"consignée {AUC_NON_REGRESSION:.6f}, écart {ecart:.2e}",
            remede=(
                "le noyau partagé a changé de comportement. La valeur de "
                "référence est celle du diagnostic du 2026-09-30, consignée en "
                "trois endroits du dépôt (rapport, journal, §8 de REPRISE.md). "
                "Soit le noyau est en régression, soit la valeur de référence "
                "est fausse — et dans ce second cas elle se corrige par une "
                "entrée de journal datée, non par un ajustement de la tolérance."
            ),
            details={"auc_recalculee": round(auc, 6),
                     "auc_consignee": AUC_NON_REGRESSION,
                     "ecart": ecart,
                     "tolerance": TOLERANCE_NON_REGRESSION},
        )
    return {
        "controle": "non_regression_noyau",
        "auc_recalculee": round(auc, 6),
        "auc_consignee": AUC_NON_REGRESSION,
        "ecart": ecart,
        "source_de_la_valeur": (
            "diagnostic du §8, 2026-09-30, sous-échantillon 3:1 d'esr1, graine "
            "d'amarrage 20260929, score brut de l'étape 4"
        ),
        "concorde": True,
    }
