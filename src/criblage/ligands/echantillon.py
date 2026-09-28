# -*- coding: utf-8 -*-
"""Tirage du sous-échantillon 3:1, à graine consignée.

Le §8 du protocole, dans l'interprétation retenue au journal le 2026-09-26, fait
porter le diagnostic de convergence sur un **sous-échantillon 3:1 d'`esr1`**.
C'est aussi ce sous-échantillon qui sert au balayage de `m` : l'étape 1 laisse
la marge provisoire, et la régler demande d'amarrer, donc de disposer d'un jeu
de taille tenable.

Deux propriétés que ce module garantit, et qui ne vont pas de soi :

**Le tirage ne dépend pas de l'ordre du fichier.** Les identifiants sont triés
avant tirage. Sans cela, réécrire le jeu dans un autre ordre — une
re-acquisition, un tri, une déduplication — changerait le sous-échantillon à
graine égale, et le résultat cesserait d'être reproductible sans que rien ne le
signale.

**Tous les actifs sont retenus.** Le ratio se règle sur les leurres seuls. Sur
`esr1`, 383 actifs et 1 149 leurres, soit 1 532 molécules. Échantillonner aussi
les actifs réduirait la précision de l'AUC là où elle est déjà la plus faible,
le nombre d'actifs étant le facteur limitant de sa variance.

Le tirage est consigné par l'empreinte de la liste triée des identifiants
retenus : deux exécutions qui ne produiraient pas la même empreinte n'ont pas
tiré le même sous-échantillon, et cela se voit au manifeste sans avoir à
comparer les fichiers.
"""

from __future__ import annotations

import hashlib
import random
from typing import Any, Sequence

from criblage.erreurs import ErreurConfiguration, ErreurConformite


def empreinte_liste(identifiants: Sequence[str]) -> str:
    """SHA-256 de la liste triée, un identifiant par ligne."""
    agregat = hashlib.sha256()
    for identifiant in sorted(identifiants):
        agregat.update(f"{identifiant}\n".encode("utf-8"))
    return agregat.hexdigest()


def tirer(actifs: Sequence[str], leurres: Sequence[str], ratio: int,
          graine: int) -> dict[str, Any]:
    """Retient tous les actifs et `ratio` × n_actifs leurres, sans remise."""
    if not isinstance(ratio, int) or isinstance(ratio, bool) or ratio < 1:
        raise ErreurConfiguration(f"ratio invalide : {ratio!r}")
    if not actifs:
        raise ErreurConformite("sous-échantillon : aucun actif")

    vises = ratio * len(actifs)
    disponibles = sorted(set(leurres))
    if len(disponibles) != len(leurres):
        raise ErreurConformite(
            f"sous-échantillon : {len(leurres) - len(disponibles)} identifiant(s) "
            "de leurre en double",
            remede="un doublon fausserait la probabilité de tirage et le compte",
        )

    complet = vises > len(disponibles)
    retenus_leurres = (
        disponibles if complet
        else sorted(random.Random(graine).sample(disponibles, vises))
    )
    retenus_actifs = sorted(set(actifs))

    return {
        "applique": True,
        "ratio_leurres_par_actif_vise": ratio,
        "ratio_leurres_par_actif_obtenu": round(
            len(retenus_leurres) / len(retenus_actifs), 3),
        "graine": graine,
        "n_actifs": len(retenus_actifs),
        "n_leurres": len(retenus_leurres),
        "n_total": len(retenus_actifs) + len(retenus_leurres),
        "n_leurres_disponibles": len(disponibles),
        "tous_les_leurres_retenus": complet,
        "actifs": retenus_actifs,
        "leurres": retenus_leurres,
        "sha256_identifiants_retenus": empreinte_liste(
            retenus_actifs + retenus_leurres),
        "methode": (
            "tous les actifs ; leurres tirés sans remise par random.Random(graine)"
            ".sample sur la liste TRIÉE des identifiants, ce qui rend le tirage "
            "indépendant de l'ordre du fichier source"
        ),
        "avertissement_complet": (
            "Les leurres disponibles sont moins nombreux que le ratio ne le "
            "demande : tous sont retenus et le ratio obtenu est inférieur au ratio "
            "visé." if complet else None
        ),
    }


def non_applique(motif: str) -> dict[str, Any]:
    """Relevé d'un jeu préparé en entier, sans sous-échantillonnage."""
    return {
        "applique": False,
        "motif": motif,
        "commentaire": (
            "Jeu complet : les effectifs sont ceux de la source, et les métriques "
            "se calculent sur eux (gel, denominateur_metriques = effectifs_bruts)."
        ),
    }
