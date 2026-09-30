# -*- coding: utf-8 -*-
"""Les deux critères de filtrage amont, tous deux sans paramètre réglable.

**L'absence de paramètre réglable est ce qui les rend admissibles.** Un seuil
choisi serait un réglage au sens du §10.1, donc justiciable de la cible de
développement seule ; et sur DUD-E, où les leurres sont appariés aux actifs sur
les propriétés physicochimiques, un réglage de propriété ne peut qu'appauvrir —
l'appariement penchant du mauvais côté, les actifs étant plus gros et plus
flexibles que les leurres.

**Ces critères ne retirent rien du jeu.** Sous le régime C retenu le 2026-09-30,
ils rendent un verdict par molécule et mesurent leur propre pouvoir
discriminant. Appliquer ce verdict à l'amarrage fabriquerait de l'AUC par
arithmétique pure : voir `artefact.py` et l'entrée de journal du 2026-09-30.
"""

from __future__ import annotations

import math
from typing import Any, Iterable, Sequence

from criblage.erreurs import ErreurConformite

# Pseudo-atomes de collage des macrocycles : sans existence chimique, produits
# délibérément par Meeko. Le critère de type les ignore.
TYPES_PSEUDO = frozenset({f"G{n}" for n in range(10)})


def diametre(positions: Sequence[Sequence[float]]) -> float:
    """Plus grande distance entre deux atomes. Coût quadratique, n ≈ 50."""
    if len(positions) < 2:
        return 0.0
    pire = 0.0
    for i, a in enumerate(positions):
        for b in positions[i + 1:]:
            pire = max(pire, math.dist(a, b))
    return pire


def diagonale(dimensions: Sequence[float]) -> float:
    """Diagonale d'espace de la boîte : la plus grande longueur qu'elle contient."""
    return math.sqrt(sum(d * d for d in dimensions))


def tient_dans_la_boite(positions: Sequence[Sequence[float]],
                        dimensions: Sequence[float]) -> dict[str, Any]:
    """Condition **nécessaire** de plaçabilité, sans seuil choisi.

    Un conformère dont le diamètre dépasse la diagonale de la boîte ne peut y
    être placé dans **aucune** orientation : le rejet est indiscutable. Une
    condition plus stricte — diamètre inférieur à la plus petite dimension, qui
    garantirait toutes les orientations — introduirait un choix, donc un réglage,
    et rejetterait des molécules qui tiennent en diagonale.
    """
    d = diametre(positions)
    limite = diagonale(dimensions)
    return {
        "critere": "tient_dans_la_boite",
        "retenue": d <= limite,
        "diametre_angstroms": round(d, 3),
        "diagonale_boite_angstroms": round(limite, 3),
        "marge_angstroms": round(limite - d, 3),
        "motif_rejet": (
            f"diamètre {d:.3f} Å supérieur à la diagonale de boîte "
            f"{limite:.3f} Å : aucune orientation ne permet le placement"
            if d > limite else None
        ),
    }


def types_supportes(types: Iterable[str],
                    admis: Sequence[str]) -> dict[str, Any]:
    """Refuse un type AutoDock que Vina ne paramètre pas.

    Le critère nomme plus tôt ce qui serait un échec d'amarrage, avec son motif,
    au lieu de laisser l'échec survenir sans explication. Les pseudo-atomes de
    collage des macrocycles sont ignorés : ils n'ont pas d'existence chimique.
    """
    admis_normalises = {t.upper() for t in admis}
    rencontres = sorted({t for t in types if t})
    inconnus = sorted(
        t for t in rencontres
        if t.upper() not in admis_normalises and t.upper() not in TYPES_PSEUDO
    )
    return {
        "critere": "types_atomes_supportes",
        "retenue": not inconnus,
        "types_rencontres": rencontres,
        "types_non_supportes": inconnus,
        "motif_rejet": (
            f"type(s) AutoDock non paramétré(s) par Vina : {', '.join(inconnus)}"
            if inconnus else None
        ),
    }


def evaluer(positions: Sequence[Sequence[float]], types: Iterable[str],
            dimensions: Sequence[float], parametres: Any) -> dict[str, Any]:
    """Applique les critères actifs et rend le verdict d'une molécule.

    Un critère désactivé en configuration est **consigné comme non appliqué**,
    non passé sous silence : un verdict « retenue » dont on ne saurait pas quels
    critères l'ont produit ne voudrait rien dire.
    """
    if not positions:
        raise ErreurConformite("verdict impossible : molécule sans atome lourd")

    resultats: list[dict[str, Any]] = []
    non_appliques: list[str] = []

    if parametres.boite_active:
        resultats.append(tient_dans_la_boite(positions, dimensions))
    else:
        non_appliques.append("tient_dans_la_boite")

    if parametres.types_actif:
        resultats.append(types_supportes(types, parametres.types_admis))
    else:
        non_appliques.append("types_atomes_supportes")

    if not resultats:
        raise ErreurConformite(
            "aucun critère actif : le filtre ne rendrait qu'un verdict vide",
            remede="activer au moins un critère, ou ne pas lancer l'étape 3",
        )

    rejetants = [r["critere"] for r in resultats if not r["retenue"]]
    return {
        "retenue": not rejetants,
        "criteres_rejetants": rejetants,
        "motifs": [r["motif_rejet"] for r in resultats if r["motif_rejet"]],
        "criteres": {r["critere"]: r for r in resultats},
        "criteres_non_appliques": non_appliques,
    }
