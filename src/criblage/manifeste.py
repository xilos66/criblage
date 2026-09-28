# -*- coding: utf-8 -*-
"""Écriture d'un manifeste, commune à toutes les étapes.

Le manifeste est ce qui rend une étape opposable : sans lui, `data/` contient
des fichiers dont on ne sait ni d'où ils viennent, ni ce qui leur a été fait,
ni avec quels paramètres. **Un manifeste qui ne peut pas être écrit est donc un
échec, jamais un avertissement.**

Le code retour retenu dans ce cas est DISCIPLINE, et le choix demande d'être
justifié. Les huit codes sont verrouillés par le gel, au statut « gelé » : en
ajouter un neuvième pour ce cas serait modifier le gel après coup, ce qui est
précisément ce que le gel interdit. Parmi les huit, DISCIPLINE est le seul dont
le sens couvre « passage non consigné » — ce qu'est exactement une étape dont
le manifeste manque. Sa gravité élevée est ici souhaitable : les fichiers
produits restent sur le disque sans manifeste, et toute étape ultérieure doit
refuser de consommer un dossier qui n'en porte pas.

L'écriture est faite sur un fichier temporaire puis renommée, et relue depuis
le disque avant d'être déclarée faite : un manifeste tronqué à côté des
fichiers qu'il décrit serait pire que pas de manifeste du tout.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Sequence

from criblage.erreurs import ErreurDiscipline
from criblage.provenance import empreinte_fichier

NOM = "MANIFESTE.json"


def empreintes(dossier: Path, noms: Sequence[str]) -> dict[str, Any]:
    """Empreinte et taille de chaque fichier produit, dans l'ordre donné."""
    releve: dict[str, Any] = {}
    for nom in noms:
        chemin = dossier / nom
        releve[nom] = {
            "sha256": empreinte_fichier(chemin),
            "n_octets": chemin.stat().st_size,
        }
    return releve


def ecrire(dossier: str | Path, manifeste: dict[str, Any]) -> Path:
    """Écrit le manifeste, puis le relit pour vérifier qu'il est exploitable.

    Toute impossibilité — dossier non inscriptible, disque plein, contenu non
    sérialisable, relecture divergente — sort en code DISCIPLINE. L'étape a pu
    réussir ; non consignée, elle ne vaut rien.
    """
    dossier = Path(dossier)
    destination = dossier / NOM
    partiel = dossier / (NOM + ".partiel")

    try:
        texte = json.dumps(manifeste, indent=2, ensure_ascii=False) + "\n"
    except (TypeError, ValueError) as e:
        raise ErreurDiscipline(
            f"manifeste non sérialisable : {e}",
            remede="un objet non convertible en JSON a été placé dans le "
                   "manifeste ; c'est un bug de l'assemblage",
        ) from e

    try:
        dossier.mkdir(parents=True, exist_ok=True)
        partiel.write_text(texte, encoding="utf-8")
        os.replace(partiel, destination)
    except OSError as e:
        _nettoyer(partiel)
        raise ErreurDiscipline(
            f"manifeste non écrit : {e}",
            remede=(
                f"les fichiers produits sont sur le disque dans {dossier} sans "
                "manifeste qui les décrive. Ils ne sont pas exploitables en "
                "l'état : les supprimer, ou relancer une fois la cause levée. "
                "Toute étape ultérieure doit refuser un dossier sans manifeste."
            ),
            details={"dossier": str(dossier), "erreur": str(e)},
        ) from e

    try:
        relu = json.loads(destination.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise ErreurDiscipline(
            f"manifeste écrit mais illisible à la relecture : {e}",
            remede="écriture tronquée ; le dossier est à considérer comme non "
                   "produit",
            details={"fichier": str(destination)},
        ) from e

    if relu != manifeste:
        raise ErreurDiscipline(
            "manifeste relu différent du manifeste assemblé",
            remede="la relecture ne restitue pas ce qui a été écrit ; ne rien "
                   "consigner de ce passage",
            details={"fichier": str(destination)},
        )
    return destination


def _nettoyer(chemin: Path) -> None:
    """Retire un fichier temporaire sans masquer l'erreur qui a mené ici."""
    try:
        chemin.unlink(missing_ok=True)
    except OSError:
        pass
