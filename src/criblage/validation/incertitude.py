# -*- coding: utf-8 -*-
"""§6 du protocole : bootstrap stratifié, IC percentile, contrôle BCa.

Ce que le gel verrouille, et qui n'est pas négociable ici :

- **bootstrap stratifié**, rééchantillonnage avec remise séparément dans les
  actifs et dans les leurres, **effectifs d'origine conservés**. Sans la
  stratification, le ratio actifs/leurres varierait d'un réplicat à l'autre et
  l'IC mesurerait aussi cette variation, qui n'appartient pas au jeu ;
- **10 000 réplicats**, graine consignée ;
- **IC 95 % percentile**, et **IC BCa calculé en parallèle pour contrôle** ;
- **si les bornes basses diffèrent de plus de 0,01, l'écart est signalé et c'est
  la borne la plus basse qui sert au verdict.**

**Portée, à ne pas confondre.** Le bootstrap capture la variabilité
d'échantillonnage du jeu. Il ne capture **pas** la variabilité stochastique de
l'amarrage, mesurée séparément au §8. Les deux ne se confondent pas et ne
s'additionnent pas dans l'IC rapporté.

## Le jackknife, et pourquoi sa forme exacte est vérifiée

Le BCa demande une accélération par jackknife : en apparence autant de recalculs
d'AUC que d'observations, soit 21 046 sur le jeu complet d'`esr1`, chacun en
O(n log n). La forme exacte des contributions (`noyau.contributions`) rend chaque
valeur en O(1).

**Une optimisation non vérifiée fabriquerait un IC faux sans rien casser.** D'où
`verifier_jackknife_exact()`, qui confronte la forme exacte au jackknife naïf —
celui qui retire vraiment l'observation et recalcule l'AUC — sur un jeu assez
petit pour que les recalculs soient abordables. Le contrôle est bloquant.

**Ce que cette vérification couvre.** Elle établit que les valeurs en
laissant-un-de-côté sont justes — vérifié sur 150 tirages, écart maximal
**exactement nul**, scores d'échec à `-inf` compris.

**Elle ne couvrait pas la convention d'accélération**, le BCa à deux
échantillons en admettant plusieurs. Cette seconde limite a été levée
séparément, le 2026-10-05 : les bornes rendues ici concordent avec celles de
`scipy.stats.bootstrap(method="BCa")` à **1,3 · 10⁻⁴** sur la borne basse et
**2,4 · 10⁻⁴** sur la borne haute, l'écart résiduel s'expliquant par des tirages
bootstrap distincts. Les deux contrôles sont dans
`scripts/eprouver_controles.py` et rejoués à chaque passage.
"""

from __future__ import annotations

from typing import Any, Sequence

from criblage.erreurs import ErreurConfiguration, ErreurConformite
from criblage.validation.noyau import SCORE_ECHEC, auc_mann_whitney, contributions

ECART_BORNES_SIGNALE = 0.01  # seuil du gel, §6 du protocole


def _dependances():
    try:
        import numpy as np  # type: ignore
        from scipy.stats import norm, rankdata  # type: ignore
        return np, norm, rankdata
    except ImportError as e:
        raise ErreurConfiguration(
            f"numpy et scipy sont requis pour le bootstrap : {e}",
            remede="activer l'environnement « criblage »",
        ) from e


# --------------------------------------------------------------------------
# Jackknife : forme exacte, et sa vérification
# --------------------------------------------------------------------------

def jackknife_exact(scores_actifs: Sequence[float],
                    scores_leurres: Sequence[float]) -> dict[str, Any]:
    """AUC en laissant-un-de-côté, pour chaque observation, en O(1) par valeur.

        AUC₋ᵢ = (U − sᵢ) / ((n_a − 1) · n_d)     actif i retiré
        AUC₋ⱼ = (U − tⱼ) / (n_a · (n_d − 1))     leurre j retiré

    où sᵢ et tⱼ sont les contributions de `noyau.contributions`.
    """
    np, _, _ = _dependances()
    c = contributions(scores_actifs, scores_leurres)
    na, nl, u = c["n_actifs"], c["n_leurres"], c["u"]
    if na < 2 or nl < 2:
        raise ErreurConformite(
            f"jackknife impossible : {na} actif(s) et {nl} leurre(s) ; il en "
            "faut au moins deux de chaque pour retirer une observation"
        )
    return {
        "actifs": (u - c["s_actifs"]) / ((na - 1) * nl),
        "leurres": (u - c["t_leurres"]) / (na * (nl - 1)),
        "auc": c["auc"], "n_actifs": na, "n_leurres": nl,
    }


def jackknife_naif(scores_actifs: Sequence[float],
                   scores_leurres: Sequence[float]) -> dict[str, Any]:
    """Même chose, en retirant réellement l'observation et en recalculant.

    Coût O(n² log n). N'existe que pour vérifier `jackknife_exact`, et n'est
    appelé que sur des jeux assez petits pour le supporter.
    """
    np, _, _ = _dependances()
    a, l = list(scores_actifs), list(scores_leurres)
    sans_actif = np.array([auc_mann_whitney(a[:i] + a[i + 1:], l)
                           for i in range(len(a))])
    sans_leurre = np.array([auc_mann_whitney(a, l[:j] + l[j + 1:])
                            for j in range(len(l))])
    return {"actifs": sans_actif, "leurres": sans_leurre}


def verifier_jackknife_exact(scores_actifs: Sequence[float],
                             scores_leurres: Sequence[float],
                             tolerance: float = 1e-10) -> dict[str, Any]:
    """Confronte la forme exacte au jackknife naïf. BLOQUANT.

    Appelé sur le sous-échantillon, où les ~1 500 recalculs sont abordables.
    Sur le jeu complet, 21 046 recalculs en O(n log n) ne le sont pas, et c'est
    précisément pourquoi la forme exacte existe — donc pourquoi elle doit être
    vérifiée ailleurs.
    """
    np, _, _ = _dependances()
    exact = jackknife_exact(scores_actifs, scores_leurres)
    naif = jackknife_naif(scores_actifs, scores_leurres)

    ecart_a = float(np.abs(exact["actifs"] - naif["actifs"]).max())
    ecart_l = float(np.abs(exact["leurres"] - naif["leurres"]).max())
    pire = max(ecart_a, ecart_l)

    if pire > tolerance:
        raise ErreurConformite(
            f"la forme exacte du jackknife s'écarte du jackknife naïf de {pire:.3e}",
            remede=(
                "la décomposition AUC₋ᵢ = (U − sᵢ)/((n_a−1)·n_d) est une "
                "identité algébrique, non une approximation : un écart est une "
                "erreur de bord dans le comptage des ex aequo, ou une confusion "
                "entre les deux dénominateurs. Ce refus est bloquant parce "
                "qu'une optimisation fausse ici fabriquerait un IC faux sans "
                "rien casser d'autre."
            ),
            details={"ecart_max_actifs": ecart_a, "ecart_max_leurres": ecart_l,
                     "tolerance": tolerance},
        )
    return {
        "controle": "jackknife_exact_contre_naif",
        "ecart_max_actifs": ecart_a,
        "ecart_max_leurres": ecart_l,
        "tolerance": tolerance,
        "n_valeurs_comparees": len(scores_actifs) + len(scores_leurres),
        "concorde": True,
        "portee": (
            "Établit que les valeurs en laissant-un-de-côté sont justes. "
            "N'établit pas à lui seul que la convention d'accélération est la "
            "bonne : cela est vérifié séparément contre scipy.stats.bootstrap, "
            "voir scripts/eprouver_controles.py."
        ),
    }


# --------------------------------------------------------------------------
# Bootstrap stratifié
# --------------------------------------------------------------------------

def bootstrap_stratifie(scores_actifs: Sequence[float],
                        scores_leurres: Sequence[float],
                        n_replicats: int, niveau: float,
                        graine: int) -> dict[str, Any]:
    """Réplicats bootstrap de l'AUC, stratifiés à effectifs conservés."""
    np, _, rankdata = _dependances()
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

    observee = float(auc(actifs, leurres))
    reste = (1.0 - niveau) / 2
    bas, haut = np.quantile(replicats, [reste, 1 - reste])
    return {
        "auc_observee": observee,
        "replicats": replicats,
        "percentile": {
            "ic_bas": float(bas), "ic_haut": float(haut),
            "demi_largeur": float(haut - bas) / 2,
            "methode": "percentile",
        },
        "n_replicats": n_replicats, "niveau_ic": niveau, "graine": graine,
        "stratification": ["actifs", "leurres"],
        "effectifs": {"actifs": na, "leurres": nl, "conserves": True},
        "ecart_type_des_replicats": float(replicats.std(ddof=1)),
    }


def _acceleration(jack: dict[str, Any]) -> dict[str, Any]:
    """Accélération du BCa, par strate, convention déclarée.

    Pour un statistique à deux échantillons, le BCa admet plusieurs conventions.
    Celle retenue ici est la forme multi-échantillons d'Efron : les influences
    empiriques sont calculées **dans chaque strate**, centrées sur la moyenne
    des valeurs en laissant-un-de-côté de cette strate, puis sommées sur les
    deux strates :

        l_ki = (n_k − 1) · ( moyenne_k(AUC₋) − AUC₋ki )
        a    = Σ_k Σ_i l_ki³ / ( 6 · [ Σ_k Σ_i l_ki² ]^{3/2} )

    Le centrage par strate est ce qui distingue cette convention d'un jackknife
    appliqué à un échantillon unique : la stratification du bootstrap doit se
    retrouver dans l'accélération, sinon l'IC BCa corrigerait une asymétrie
    qu'il n'a pas mesurée.
    """
    np, _, _ = _dependances()
    influences = []
    for cle in ("actifs", "leurres"):
        valeurs = np.asarray(jack[cle], dtype=float)
        n = len(valeurs)
        influences.append((n - 1) * (valeurs.mean() - valeurs))
    toutes = np.concatenate(influences)

    somme_carres = float((toutes ** 2).sum())
    if somme_carres <= 0:
        return {"a": 0.0, "degenere": True,
                "motif": "toutes les influences sont nulles ; a est posé à 0"}
    a = float((toutes ** 3).sum() / (6.0 * somme_carres ** 1.5))
    return {
        "a": a, "degenere": False,
        "convention": (
            "forme multi-échantillons d'Efron : influences empiriques centrées "
            "PAR STRATE, puis sommées sur les deux strates"
        ),
        "motif_du_centrage_par_strate": (
            "la stratification du bootstrap doit se retrouver dans "
            "l'accélération, sinon l'IC BCa corrigerait une asymétrie qu'il n'a "
            "pas mesurée"
        ),
    }


def ic_bca(tirage_bootstrap: dict[str, Any],
           scores_actifs: Sequence[float],
           scores_leurres: Sequence[float]) -> dict[str, Any]:
    """IC BCa : correction de biais et accélération. Contrôle du §6."""
    np, norm, _ = _dependances()
    replicats = tirage_bootstrap["replicats"]
    observee = tirage_bootstrap["auc_observee"]
    niveau = tirage_bootstrap["niveau_ic"]

    # Correction de biais : part des réplicats sous l'estimation observée.
    part = float((replicats < observee).mean())
    if part <= 0.0 or part >= 1.0:
        return {
            "calculable": False,
            "motif": (
                f"correction de biais indéfinie : {part:.4f} des réplicats sont "
                "sous l'AUC observée, ce qui met z0 à l'infini"
            ),
            "part_des_replicats_sous_l_observee": part,
        }
    z0 = float(norm.ppf(part))

    jack = jackknife_exact(scores_actifs, scores_leurres)
    acc = _acceleration(jack)
    a = acc["a"]

    reste = (1.0 - niveau) / 2
    bornes = {}
    for nom, alpha in (("ic_bas", reste), ("ic_haut", 1 - reste)):
        z = float(norm.ppf(alpha))
        denominateur = 1 - a * (z0 + z)
        if denominateur == 0:
            return {"calculable": False,
                    "motif": "dénominateur nul dans l'ajustement BCa",
                    "z0": z0, "a": a}
        ajuste = float(norm.cdf(z0 + (z0 + z) / denominateur))
        ajuste = min(max(ajuste, 0.0), 1.0)
        bornes[nom] = float(np.quantile(replicats, ajuste))
        bornes[nom + "_percentile_ajuste"] = ajuste

    return {
        "calculable": True,
        "ic_bas": bornes["ic_bas"], "ic_haut": bornes["ic_haut"],
        "percentiles_ajustes": {
            "bas": bornes["ic_bas_percentile_ajuste"],
            "haut": bornes["ic_haut_percentile_ajuste"],
        },
        "z0": z0, "part_des_replicats_sous_l_observee": part,
        "acceleration": acc, "methode": "BCa",
    }


# --------------------------------------------------------------------------
# La règle du §6 sur l'écart entre les deux bornes basses
# --------------------------------------------------------------------------

def arbitrer_bornes(percentile: dict[str, Any],
                    bca: dict[str, Any]) -> dict[str, Any]:
    """Applique la règle du §6 : la borne la plus basse sert au verdict.

    > « IC BCa calculé en parallèle pour contrôle. Si les bornes basses diffèrent
    > de plus de 0,01, l'écart est signalé et c'est la borne la plus basse qui
    > sert au verdict. »

    Lecture retenue, et déclarée : **la borne la plus basse sert au verdict dans
    tous les cas**, pas seulement au-delà de 0,01. Le seuil de 0,01 déclenche le
    *signalement*, non le choix. Motif : la phrase du gel énonce deux
    conséquences d'une même condition, mais retenir la plus haute en deçà du
    seuil rendrait le verdict moins conservateur dans le cas où les deux
    méthodes s'accordent — ce qui serait l'inverse de l'intention. Prendre
    toujours la plus basse est la lecture qui ne peut pas avantager le verdict.
    """
    basse_percentile = percentile["ic_bas"]
    if not bca.get("calculable"):
        return {
            "borne_retenue": basse_percentile,
            "source": "percentile",
            "bca_calculable": False,
            "motif_bca": bca.get("motif"),
            "ecart_bornes_basses": None,
            "ecart_signale": True,
            "commentaire": (
                "le BCa n'a pas pu être calculé ; le gel exige qu'il le soit en "
                "contrôle, son absence est donc signalée au verdict"
            ),
        }
    basse_bca = bca["ic_bas"]
    ecart = abs(basse_percentile - basse_bca)
    retenue = min(basse_percentile, basse_bca)
    return {
        "borne_retenue": retenue,
        "source": "percentile" if retenue == basse_percentile else "BCa",
        "bca_calculable": True,
        "ic_bas_percentile": basse_percentile,
        "ic_bas_bca": basse_bca,
        "ecart_bornes_basses": ecart,
        "seuil_de_signalement": ECART_BORNES_SIGNALE,
        "ecart_signale": ecart > ECART_BORNES_SIGNALE,
        "regle": (
            "la borne la plus basse sert au verdict dans tous les cas ; le seuil "
            "de 0,01 déclenche le signalement, non le choix"
        ),
    }
