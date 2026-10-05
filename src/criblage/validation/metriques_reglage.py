# -*- coding: utf-8 -*-
"""AUC pour le RÉGLAGE de paramètres. **Ce module n'est pas l'étape 7.**

Le nom est explicite parce que la confusion serait coûteuse. L'étape 7 doit
porter le bootstrap stratifié à 10 000 réplicats, l'intervalle de confiance, les
quatre lignes de base obligatoires, les métriques secondaires, les contrôles de
biais et la règle de décision. **Rien de tout cela n'est ici**, et il ne faut pas
que ce module y serve : une étape 7 écrite comme sous-produit d'un balayage ne
serait relue par personne pour ce qu'elle fait au verdict.

Ce module calcule une AUC ponctuelle, sur un sous-échantillon, pour **ordonner
des valeurs de paramètre entre elles**. Aucune valeur qu'il rend n'est opposable
à une référence.

Ce qu'il applique du protocole, et qu'il faut appliquer juste même ici :

- **Agrégation par molécule parente**, au meilleur score de ses états, suivant
  l'interprétation datée du 2026-09-28. L'unité est l'identifiant DUD-E, non le
  squelette InChIKey.
- **Échecs au rang le plus mauvais, jamais exclus** (§5).
- **Ex aequo au rang moyen** (gel, `ex_aequo = rang_moyen`), ce que
  l'estimateur de Mann-Whitney donne naturellement.
- **Convention de signe** : le score de classement est l'opposé de l'affinité
  Vina, de sorte que plus grand vaille mieux. C'est le point où une erreur
  inverserait l'AUC sans rien casser, et il est donc vérifié à l'exécution.
"""

from __future__ import annotations

from typing import Any, Iterable, Sequence

from criblage.erreurs import ErreurConfiguration, ErreurConformite

# Les primitives sont dans `noyau`, importé par ce module ET par l'étape 7.
# L'extraction est datée du 2026-10-05 : les réimplémenter donnait deux chances
# de se tromper de signe, et importer ce module depuis l'étape 7 aurait fait
# d'elle le sous-produit d'un balayage, contre quoi l'en-tête ci-dessus met en
# garde. Le partage est rendu acceptable par `noyau.controler_non_regression`,
# qui oppose le noyau à une mesure déjà au dépôt.
from criblage.validation.noyau import (  # noqa: F401
    CLASSES,
    SCORE_ECHEC,
    agreger_par_parente,
    auc_mann_whitney,
    verifier_coherence_de_signe,
)


def auc_du_balayage(resultats: Iterable[dict[str, Any]],
                    echecs_amont: Iterable[dict[str, Any]] = (),
                    n_parentes_attendu: int | None = None) -> dict[str, Any]:
    """AUC ponctuelle d'un passage d'amarrage, pour ordonner des paramètres.

    Vérifie la convention de signe à l'exécution : si les actifs avaient en
    moyenne une affinité *moins* négative que les leurres tout en obtenant une
    AUC supérieure à 0,5, le signe serait inversé quelque part. Le contrôle ne
    bloque pas — une AUC sous 0,5 est un résultat possible — mais il signale
    l'incohérence, qui serait autrement indécelable.
    """
    echecs_amont = list(echecs_amont)
    agrege = agreger_par_parente(resultats, echecs_amont)

    # Contrôle de conservation des observations. C'est lui qui manquait : trois
    # molécules sans conformère avaient disparu du calcul sans que rien ne le
    # signale, alors que le §5 leur destine le rang le plus mauvais.
    if n_parentes_attendu is not None and agrege["n_parentes"] != n_parentes_attendu:
        raise ErreurConformite(
            f"observations non conservées : {agrege['n_parentes']} parente(s) au "
            f"calcul, {n_parentes_attendu} attendue(s)",
            remede=(
                "une observation a disparu entre le jeu préparé et la métrique. "
                "Le §5 interdit d'exclure un échec : il compte aux effectifs et "
                "reçoit le rang le plus mauvais. Vérifier que les échecs de "
                "l'étape 2 sont bien transmis."
            ),
            details={"obtenu": agrege["n_parentes"],
                     "attendu": n_parentes_attendu,
                     "n_echecs_amont_transmis": len(echecs_amont)},
        )
    parentes = agrege["parentes"]
    actifs = [p["score"] for p in parentes if p["classe"] == "actif"]
    leurres = [p["score"] for p in parentes if p["classe"] == "leurre"]

    if not actifs or not leurres:
        raise ErreurConformite(
            f"AUC indéfinie : {len(actifs)} actif(s) et {len(leurres)} leurre(s)"
        )

    auc = auc_mann_whitney(actifs, leurres)

    # Contrôle de signe BLOQUANT, dans `noyau` depuis le 2026-10-05 : il est
    # commun au réglage et au verdict, et deux copies auraient pu diverger.
    signe = verifier_coherence_de_signe(actifs, leurres, auc)
    moyennes = signe.get("score_classement_moyen") or {}
    moyenne_a = moyennes.get("actifs")
    moyenne_l = moyennes.get("leurres")

    return {
        "auc": round(auc, 6),
        "n_actifs": len(actifs),
        "n_leurres": len(leurres),
        "n_etats": agrege["n_etats"],
        "n_parentes": agrege["n_parentes"],
        "n_actifs_sans_amarrage": sum(1 for s in actifs if s == SCORE_ECHEC),
        "n_leurres_sans_amarrage": sum(1 for s in leurres if s == SCORE_ECHEC),
        "n_echecs_amont_transmis": len(echecs_amont),
        "conservation_verifiee": n_parentes_attendu is not None,
        "score_classement_moyen": {
            "actifs": round(moyenne_a, 4) if moyenne_a is not None else None,
            "leurres": round(moyenne_l, 4) if moyenne_l is not None else None,
        },
        "coherence_de_signe": signe,
        "agregation": {k: v for k, v in agrege.items() if k != "parentes"},
        "portee": (
            "AUC PONCTUELLE DE RÉGLAGE, sur sous-échantillon. Elle sert à ordonner "
            "des valeurs de paramètre entre elles et n'est opposable à aucune "
            "référence : ni bootstrap, ni intervalle de confiance, ni ligne de "
            "base, ni contrôle de biais. Voir l'étape 7 pour le verdict."
        ),
    }


# --------------------------------------------------------------------------
# Demi-largeur d'IC, second terme du critère du §8
# --------------------------------------------------------------------------

def ic_bootstrap_pour_diagnostic(scores_actifs: Sequence[float],
                                 scores_leurres: Sequence[float],
                                 n_replicats: int, niveau: float,
                                 graine: int) -> dict[str, Any]:
    """Demi-largeur de l'IC percentile par bootstrap stratifié.

    **Ce n'est pas l'IC du verdict, et la ressemblance est trompeuse.** Les
    paramètres sont bien ceux que le gel verrouille — 10 000 réplicats, IC 95 %,
    percentile, stratification par classe, effectifs conservés — parce que le
    critère du §8 exige de comparer σ(AUC) à *cette* demi-largeur et à aucune
    autre. Mais l'étape 7 exige en outre le contrôle BCa, les quatre lignes de
    base, les métriques secondaires, les contrôles de biais et la règle de
    décision, dont rien n'est ici. Réemployer cette fonction pour un verdict
    serait exactement la confusion contre laquelle l'en-tête de ce module met en
    garde.

    La stratification conserve les effectifs de chaque classe : on rééchantillonne
    `n_actifs` actifs et `n_leurres` leurres, séparément et avec remise. Sans
    cela le ratio varierait d'un réplicat à l'autre et l'IC mesurerait aussi
    cette variation, qui n'appartient pas au jeu.
    """
    try:
        import numpy as np  # type: ignore
        from scipy.stats import rankdata  # type: ignore
    except ImportError as e:
        raise ErreurConfiguration(
            f"numpy et scipy sont requis pour le bootstrap : {e}",
            remede="activer l'environnement « criblage »",
        ) from e

    actifs = np.asarray(scores_actifs, dtype=float)
    leurres = np.asarray(scores_leurres, dtype=float)
    na, nl = len(actifs), len(leurres)
    if na == 0 or nl == 0:
        raise ErreurConformite("bootstrap impossible : une des deux classes est vide")

    def auc(a, l):
        rangs = rankdata(np.concatenate([a, l]))
        return (rangs[:len(a)].sum() - len(a) * (len(a) + 1) / 2) / (len(a) * len(l))

    tirage = np.random.default_rng(graine)
    replicats = np.empty(n_replicats, dtype=float)
    for k in range(n_replicats):
        replicats[k] = auc(actifs[tirage.integers(0, na, na)],
                           leurres[tirage.integers(0, nl, nl)])

    reste = (1.0 - niveau) / 2
    bas, haut = np.quantile(replicats, [reste, 1 - reste])
    return {
        "auc_observee": round(float(auc(actifs, leurres)), 6),
        "ic_bas": round(float(bas), 6),
        "ic_haut": round(float(haut), 6),
        "demi_largeur": round(float(haut - bas) / 2, 6),
        "largeur": round(float(haut - bas), 6),
        "n_replicats": n_replicats,
        "niveau_ic": niveau,
        "methode": "percentile",
        "stratification": ["actifs", "leurres"],
        "effectifs": {"actifs": na, "leurres": nl, "conserves": True},
        "graine": graine,
        "ecart_type_des_replicats": round(float(replicats.std(ddof=1)), 6),
        "portee": (
            "Demi-largeur servant de second terme au critère du §8. CE N'EST PAS "
            "l'IC du verdict : ni contrôle BCa, ni ligne de base, ni métrique "
            "secondaire, ni règle de décision. Elle porte de plus sur le "
            "sous-échantillon, non sur le jeu complet."
        ),
    }
