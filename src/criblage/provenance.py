# -*- coding: utf-8 -*-
"""Provenance : ce qu'il faut consigner pour qu'un chiffre soit reproductible.

`CLAUDE.md` : « tout résultat chiffré doit être reproductible : graine consignée,
empreinte SHA-256 du script et de la configuration, fichier de provenance ».

Ce module produit `provenance.json` à déposer à côté de chaque résultat, avec
quatre blocs :

1. **graine** — obligatoire et explicite. Une exécution sans tirage aléatoire
   déclare `graine=None` *et* un motif ; l'omission lève une erreur. On ne peut
   pas oublier la graine par inadvertance, seulement décider qu'il n'y en a pas.
2. **empreintes** — SHA-256 du script appelant, de chaque fichier de
   configuration, et empreinte agrégée de tout le code du paquet.
3. **versions** — Python, plateforme, bibliothèques et exécutables externes
   (Vina, Open Babel) effectivement présents à l'exécution.
4. **horodatage** — UTC, ISO 8601.

S'y ajoute l'état git, car une empreinte de code sans commit de rattachement ne
permet pas de retrouver la version exacte : un arbre modifié est signalé comme tel.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import platform
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

from criblage.erreurs import ErreurConfiguration

RACINE = Path(__file__).resolve().parents[2]
PAQUET = Path(__file__).resolve().parent

# Bibliothèques dont la version est consignée si elles sont importables.
BIBLIOTHEQUES = ("rdkit", "numpy", "scipy", "pandas", "sklearn", "openbabel")

# Exécutables externes interrogés avec --version.
EXECUTABLES = (("vina", "--version"), ("obabel", "-V"))

DELAI_VERSION = 10


# --------------------------------------------------------------------------
# Empreintes
# --------------------------------------------------------------------------

def chemin_lisible(chemin: str | Path) -> str:
    """Chemin relatif au dépôt s'il y est, absolu sinon. Ne lève jamais.

    `Path.relative_to` lève `ValueError` dès que le chemin sort du dépôt ou
    qu'il est relatif quand l'autre est absolu. Ces appels se trouvent presque
    tous dans des **comptes rendus** et des **chemins de refus** — le code le
    moins éprouvé —, où une exception remplace un message utile par un
    `ERREUR_INATTENDUE`.

    Ajouté le 2026-10-05 après que le défaut s'est produit **deux fois** : une
    première dans le refus du §0.4 de `validation/gel.py`, corrigée sur place ;
    une seconde dans `07_valider.py`, qui a interrompu son premier passage de
    bout en bout. Corriger l'occurrence et non la classe laisse le défaut
    réapparaître ailleurs : c'est la leçon, et c'est pourquoi le helper est ici
    et non recopié.
    """
    chemin = Path(chemin)
    try:
        return str(chemin.resolve().relative_to(RACINE))
    except (ValueError, OSError):
        return str(chemin)


def empreinte_fichier(chemin: str | Path) -> str:
    """SHA-256 d'un fichier, lu par blocs."""
    chemin = Path(chemin)
    if not chemin.is_file():
        raise ErreurConfiguration(f"empreinte impossible, fichier absent : {chemin}")
    h = hashlib.sha256()
    with chemin.open("rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def empreinte_arborescence(racine: str | Path, motif: str = "*.py") -> dict[str, Any]:
    """Empreinte agrégée d'un ensemble de fichiers.

    L'agrégat est le SHA-256 de la liste triée « chemin relatif + empreinte »,
    ce qui rend l'empreinte sensible au renommage et à l'ajout de fichiers,
    pas seulement à leur contenu.
    """
    racine = Path(racine)
    fichiers = sorted(p for p in racine.rglob(motif)
                      if p.is_file() and "__pycache__" not in p.parts)
    par_fichier = {
        str(p.relative_to(racine)): empreinte_fichier(p) for p in fichiers
    }
    agregat = hashlib.sha256()
    for chemin, empreinte in sorted(par_fichier.items()):
        agregat.update(f"{chemin}:{empreinte}\n".encode("utf-8"))
    return {
        "racine": str(racine.relative_to(RACINE)) if racine.is_relative_to(RACINE) else str(racine),
        "motif": motif,
        "n_fichiers": len(par_fichier),
        "agregat_sha256": agregat.hexdigest(),
        "par_fichier": par_fichier,
    }


# --------------------------------------------------------------------------
# Versions
# --------------------------------------------------------------------------

def _version_bibliotheque(nom: str) -> str | None:
    try:
        module = __import__(nom)
    except Exception:  # noqa: BLE001 - une bibliothèque absente n'est pas une erreur
        return None
    for attribut in ("__version__", "version", "VERSION"):
        valeur = getattr(module, attribut, None)
        if isinstance(valeur, str):
            return valeur
    return "présent, version non exposée"


def _version_executable(commande: str, option: str) -> str | None:
    try:
        sortie = subprocess.run(
            [commande, option], capture_output=True, text=True,
            timeout=DELAI_VERSION, check=False,
        )
    except (FileNotFoundError, OSError, subprocess.TimeoutExpired):
        return None
    texte = (sortie.stdout or sortie.stderr or "").strip()
    return texte.splitlines()[0] if texte else "présent, version non exposée"


def versions_logiciels() -> dict[str, Any]:
    return {
        "python": sys.version.split()[0],
        "implementation": platform.python_implementation(),
        "plateforme": platform.platform(),
        "bibliotheques": {n: _version_bibliotheque(n) for n in BIBLIOTHEQUES},
        "executables": {c: _version_executable(c, o) for c, o in EXECUTABLES},
    }


# --------------------------------------------------------------------------
# État git
# --------------------------------------------------------------------------

def _git(*arguments: str) -> str | None:
    try:
        sortie = subprocess.run(
            ["git", *arguments], cwd=RACINE, capture_output=True,
            text=True, timeout=DELAI_VERSION, check=False,
        )
    except (FileNotFoundError, OSError, subprocess.TimeoutExpired):
        return None
    return sortie.stdout.strip() if sortie.returncode == 0 else None


def etat_git() -> dict[str, Any]:
    commit = _git("rev-parse", "HEAD")
    modifications = _git("status", "--porcelain")
    return {
        "commit": commit,
        "branche": _git("rev-parse", "--abbrev-ref", "HEAD"),
        "arbre_propre": (modifications == "") if modifications is not None else None,
        "n_fichiers_modifies": len(modifications.splitlines()) if modifications else 0,
        "avertissement": (
            None if commit else
            "aucun commit : l'empreinte de code n'est rattachable à aucune version "
            "du dépôt. Résultat non reproductible en l'état."
        ),
    }


# --------------------------------------------------------------------------
# Construction
# --------------------------------------------------------------------------

@dataclass
class Provenance:
    """Provenance d'une exécution. `ecrire()` la dépose à côté du résultat."""

    script: Path
    graine: int | None
    motif_graine: str | None = None
    configurations: list[Path] = field(default_factory=list)
    complements: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.graine is None and not self.motif_graine:
            raise ErreurConfiguration(
                "graine non consignée",
                remede=(
                    "passer une graine entière, ou graine=None avec motif_graine "
                    "expliquant pourquoi l'exécution est déterministe. "
                    "L'omission silencieuse est refusée (CLAUDE.md : graine consignée)."
                ),
            )
        if self.graine is not None and self.motif_graine:
            raise ErreurConfiguration(
                "graine et motif_graine simultanément renseignés",
                remede="motif_graine ne se renseigne que lorsque graine vaut None",
            )

    def en_dict(self) -> dict[str, Any]:
        script = Path(self.script).resolve()
        return {
            "schema": "criblage/provenance/1",
            "horodatage_utc": dt.datetime.now(dt.timezone.utc).isoformat(
                timespec="seconds"
            ),
            "graine": {
                "valeur": self.graine,
                "motif_absence": self.motif_graine,
            },
            "empreintes": {
                "script": {
                    "chemin": str(script.relative_to(RACINE))
                    if script.is_relative_to(RACINE) else str(script),
                    "sha256": empreinte_fichier(script),
                },
                "configurations": [
                    {
                        "chemin": str(Path(c).resolve().relative_to(RACINE))
                        if Path(c).resolve().is_relative_to(RACINE) else str(c),
                        "sha256": empreinte_fichier(c),
                    }
                    for c in self.configurations
                ],
                "code": empreinte_arborescence(PAQUET),
            },
            "versions": versions_logiciels(),
            "git": etat_git(),
            **({"complements": self.complements} if self.complements else {}),
        }

    def ecrire(self, dossier: str | Path) -> Path:
        dossier = Path(dossier)
        dossier.mkdir(parents=True, exist_ok=True)
        destination = dossier / "provenance.json"
        destination.write_text(
            json.dumps(self.en_dict(), indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        return destination


def dossier_de_resultat(etape: str, cible: str | None = None,
                        empreinte_config: str | None = None) -> Path:
    """`resultats/<etape>[/<cible>]/<horodatage>[-<8 car. d'empreinte>]`.

    L'horodatage et l'empreinte interdisent qu'un passage en écrase un autre :
    le registre des évaluations (§10) reste vérifiable.
    """
    horodatage = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    suffixe = f"-{empreinte_config[:8]}" if empreinte_config else ""
    base = RACINE / "resultats" / etape
    if cible:
        base = base / cible
    return base / f"{horodatage}{suffixe}"


def ecrire_json(destination: str | Path, contenu: Any) -> Path:
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        json.dumps(contenu, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return destination
