# -*- coding: utf-8 -*-
"""Contrôle de concordance entre la voie grille et la voie directe.

**Pourquoi ce contrôle existe.** L'API Python de Vina passe par des cartes de
grille, là où `vina --score_only` calcule directement. Les deux voies devraient
rendre le même nombre ; rien ne l'établit. Un essai du 2026-09-30 a donné un
écart nul au millième sur une pose — un essai, sur une pose.

**Pourquoi il est bloquant.** Au-delà du seuil déclaré, les deux voies ne
calculent pas la même chose. Il n'y a alors rien à sauver en continuant : tous
les scores du passage seraient d'une voie dont on ne sait plus ce qu'elle
mesure. C'est le raisonnement appliqué à `incoherence_de_signe` le 2026-09-30 —
une impossibilité de principe, non une propriété des données.

**Ce qu'il consigne même quand il passe.** L'écart maximal et l'écart médian sont
portés au manifeste, de sorte qu'un seuil frôlé se voie **avant** de bloquer. Un
contrôle qui ne dit rien tant qu'il passe ne prévient de rien.
"""

from __future__ import annotations

import random
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any, Sequence

from criblage.erreurs import ErreurConfiguration, ErreurConformite

_AFFINITE = re.compile(r"Estimated Free Energy of Binding\s*:\s*([-+]?\d*\.?\d+)")


def score_direct(commande: str, recepteur: Path, pose: Path, fonction: str,
                 centre: Sequence[float], dimensions: Sequence[float]) -> float:
    """Score par `vina --score_only`, voie directe sans cartes."""
    executable = shutil.which(commande)
    if executable is None:
        raise ErreurConfiguration(
            f"exécutable introuvable : {commande}",
            remede="le contrôle de concordance a besoin du binaire Vina en plus "
                   "de son API Python",
        )
    ligne = [
        executable, "--receptor", str(recepteur), "--ligand", str(pose),
        "--scoring", fonction, "--score_only",
        "--center_x", f"{centre[0]}", "--center_y", f"{centre[1]}",
        "--center_z", f"{centre[2]}",
        "--size_x", f"{dimensions[0]}", "--size_y", f"{dimensions[1]}",
        "--size_z", f"{dimensions[2]}",
    ]
    try:
        execution = subprocess.run(ligne, capture_output=True, text=True,
                                   timeout=300, check=False)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise ErreurConformite(
            f"voie directe inexécutable : {e.__class__.__name__}",
            details={"commande": ligne},
        ) from e
    if execution.returncode != 0:
        raise ErreurConformite(
            f"voie directe en code {execution.returncode}",
            details={"commande": ligne,
                     "stderr": (execution.stderr or "").strip()[-400:]},
        )
    trouve = _AFFINITE.search(execution.stdout or "")
    if trouve is None:
        raise ErreurConformite(
            "affinité illisible dans la sortie de la voie directe",
            details={"stdout": (execution.stdout or "").strip()[-400:]},
        )
    return float(trouve.group(1))


def verifier(paires: Sequence[dict[str, Any]], seuil: float) -> dict[str, Any]:
    """Confronte les deux voies et refuse au-delà du seuil déclaré.

    `paires` porte, par pose vérifiée : `molecule`, `fonction`, `pose`,
    `grille`, `direct`.
    """
    if not paires:
        raise ErreurConformite(
            "contrôle de concordance sans aucune paire",
            remede="un contrôle qui ne compare rien ne vérifie rien ; mieux vaut "
                   "le déclarer inactif que le laisser passer à vide",
        )

    ecarts = [abs(p["grille"] - p["direct"]) for p in paires]
    ordonnes = sorted(ecarts)
    maximal = max(ecarts)
    depassements = [p for p, e in zip(paires, ecarts) if e > seuil]

    if depassements:
        raise ErreurConformite(
            f"{len(depassements)} pose(s) sur {len(paires)} au-delà du seuil de "
            f"concordance {seuil} kcal/mol, écart maximal {maximal:.4f}",
            remede=(
                "les deux voies ne calculent pas la même chose. Tous les scores du "
                "passage seraient d'une voie dont on ne sait plus ce qu'elle "
                "mesure : il n'y a rien à sauver en continuant. Vérifier le pas de "
                "grille, la boîte employée et la version du binaire."
            ),
            details={
                "seuil": seuil,
                "ecart_maximal": round(maximal, 6),
                "exemples": [
                    {k: (round(v, 4) if isinstance(v, float) else v)
                     for k, v in p.items()}
                    for p in depassements[:5]
                ],
            },
        )

    return {
        "effectue": True,
        "bloquant": True,
        "n_poses_verifiees": len(paires),
        "n_molecules_verifiees": len({p["molecule"] for p in paires}),
        "fonctions_verifiees": sorted({p["fonction"] for p in paires}),
        "seuil_kcal_mol": seuil,
        "ecart_maximal": round(maximal, 6),
        "ecart_median": round(ordonnes[len(ordonnes) // 2], 6),
        "marge_au_seuil": round(seuil - maximal, 6),
        "conforme": True,
        "portee": (
            "L'API Python passe par des cartes de grille, la voie directe calcule "
            "sans elles. L'écart maximal et médian sont consignés même quand le "
            "contrôle passe, de sorte qu'un seuil frôlé se voie avant de bloquer."
        ),
    }


def tirer_echantillon(noms: Sequence[str], n: int, graine: int) -> list[str]:
    """Échantillon de molécules à vérifier, tiré sur la liste TRIÉE.

    Trié pour que le tirage ne dépende pas de l'ordre de parcours du système de
    fichiers — même raison qu'au sous-échantillon 3:1 de l'étape 2.
    """
    if n < 1:
        raise ErreurConfiguration(f"n_molecules_verifiees = {n}, minimum 1")
    disponibles = sorted(set(noms))
    if n >= len(disponibles):
        return disponibles
    return sorted(random.Random(graine).sample(disponibles, n))
