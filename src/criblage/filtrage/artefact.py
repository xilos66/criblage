# -*- coding: utf-8 -*-
"""L'AUC qu'un régime A produirait. **Ce n'est aucune mesure de performance.**

Le nom des choses est ici la principale précaution. `auc_artefactuelle_si_regime_a`
est lourd à dessein : un chiffre flatteur mal étiqueté finit par être cité, et
celui-ci est flatteur par construction — un filtre ne peut que l'augmenter, quelle
que soit sa justesse.

Démonstration et mesures : `journal/decisions.md`, 2026-09-30. En résumé, donner
à un leurre le pire score revient à décréter que tous les actifs le battent : sa
contribution à l'AUC passe de `A` à 1. D'où, pour un filtre rejetant une fraction
`f` des leurres et `g` des actifs, les rejets des deux classes se trouvant ex
aequo au pire score :

    AUC = (1 − g)·[(1 − f)·A + f] + 0,5·g·f

et, dans le cas `g` = 0 d'un filtre qui n'écarte aucun actif :

    gain artefactuel = f × (1 − A)

Ces formules sont exactes pour un filtre **aveugle à la classe et au score**.
Un filtre qui rejetterait préférentiellement les mauvais scores ferait en plus un
travail réel, et l'écart entre son gain observé et le gain artefactuel ci-dessus
en serait la mesure. Ce module ne calcule que le terme artefactuel, qui est celui
qu'on risque de prendre pour un résultat.
"""

from __future__ import annotations

from typing import Any

from criblage.erreurs import ErreurConformite

AVERTISSEMENT = (
    "CE CHIFFRE N'EST AUCUNE MESURE DE PERFORMANCE. C'est l'AUC qu'un régime A — "
    "filtre appliqué, rejets au rang le plus mauvais — produirait par arithmétique "
    "pure, à discrimination nulle. Un filtre aveugle à la classe l'augmente quel "
    "que soit son taux de rejet ; la métrique récompense alors l'agressivité du "
    "filtre et non sa justesse. Le régime retenu est C : le filtre n'est pas "
    "appliqué à l'évaluation. Voir journal/decisions.md, 2026-09-30."
)


def auc_artefactuelle_si_regime_a(auc_base: float | None, f_leurres: float,
                                  g_actifs: float = 0.0,
                                  origine_auc: dict[str, Any] | None = None
                                  ) -> dict[str, Any]:
    """Terme artefactuel, et la borne qui le donne d'avance pour tout taux.

    `auc_base` peut valoir `None` : la borne est alors rendue sous forme
    symbolique, ce qui vaut mieux qu'un chiffre inventé. Le manifeste porte alors
    le coefficient, non la valeur.
    """
    for nom, valeur in (("f_leurres", f_leurres), ("g_actifs", g_actifs)):
        if not 0.0 <= valeur <= 1.0:
            raise ErreurConformite(f"{nom} = {valeur} hors de [0, 1]")

    releve: dict[str, Any] = {
        "avertissement": AVERTISSEMENT,
        "regime_applique": "C",
        "regime_simule_par_ce_chiffre": "A",
        "fraction_leurres_rejetes": round(f_leurres, 6),
        "fraction_actifs_rejetes": round(g_actifs, 6),
        "formule_generale": "AUC = (1 - g)[(1 - f)A + f] + 0,5 g f",
        "formule_du_gain_si_aucun_actif_rejete": "gain = f x (1 - A)",
        "origine_de_l_auc_de_base": origine_auc,
    }

    if auc_base is None:
        releve.update({
            "auc_de_base": None,
            "auc_artefactuelle": None,
            "gain_artefactuel": None,
            "motif_absence": (
                "aucune AUC mesurée n'est disponible pour cette cible et ce jeu ; "
                "la borne reste symbolique plutôt que d'être instanciée sur une "
                "valeur inventée"
            ),
            "coefficient_du_gain": round(f_leurres, 6),
        })
        return releve

    if not 0.0 <= auc_base <= 1.0:
        raise ErreurConformite(f"auc_de_base = {auc_base} hors de [0, 1]")

    artefactuelle = ((1 - g_actifs) * ((1 - f_leurres) * auc_base + f_leurres)
                     + 0.5 * g_actifs * f_leurres)
    releve.update({
        "auc_de_base": round(auc_base, 6),
        "auc_artefactuelle": round(artefactuelle, 6),
        "gain_artefactuel": round(artefactuelle - auc_base, 6),
        "gain_si_aucun_actif_rejete": round(f_leurres * (1 - auc_base), 6),
        "bareme_du_gain": {
            f"{int(taux * 100)}%": round(taux * (1 - auc_base), 6)
            for taux in (0.05, 0.10, 0.20, 0.30, 0.50)
        },
        "commentaire_bareme": (
            "Gain artefactuel pour divers taux de rejet de leurres, à cette AUC de "
            "base. Consigné pour que personne n'ait à le redécouvrir, et pour qu'un "
            "gain observé puisse être comparé à ce qu'un filtre aveugle aurait "
            "obtenu au même taux."
        ),
    })
    return releve
