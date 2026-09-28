# -*- coding: utf-8 -*-
"""Lecture et contrôle de `config/preparation_ligands.json`.

Aucune cible n'est déclarée dans ce fichier : elles sont lues du gel, qui fait
foi. Une cible déclarée en double dans deux configurations finirait par
diverger, et rien ne dirait laquelle est la bonne.

Il en découle que le fichier ne porte que des paramètres globaux. Le §10.1
n'est donc pas seulement respecté, il est **structurellement impossible à
enfreindre ici** : il n'existe aucun endroit où écrire une valeur par cible. Le
contrôle explicite de l'étape 1 n'a pas d'équivalent à écrire, et c'est un
meilleur état de fait qu'un contrôle.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from criblage.erreurs import ErreurConfiguration

RACINE = Path(__file__).resolve().parents[3]
CHEMIN = RACINE / "config" / "preparation_ligands.json"
SCHEMA = "criblage/preparation-ligands/1"

JETONS_ADMIS = ("entree", "sortie")
POLITIQUES_OPTIMISATION = ("consigner_sans_optimiser", "echec")
_JETON = re.compile(r"\{([^{}]*)\}")


@dataclass(frozen=True)
class SousEchantillon:
    ratio: int
    graine: int

    def en_dict(self) -> dict[str, Any]:
        return {"ratio_leurres_par_actif": self.ratio, "graine": self.graine}


@dataclass(frozen=True)
class Parametres:
    n_conformeres: int
    version_etkdg: str
    graine_etkdg: int
    max_iterations_etkdg: int
    n_tentatives_embarquement: int
    champ_de_force: str
    max_iterations_mmff: int
    si_optimisation_impossible: str
    sous_echantillon: SousEchantillon
    commande_ligands: list[str]

    def en_dict(self) -> dict[str, Any]:
        return {
            "n_conformeres": self.n_conformeres,
            "version_etkdg": self.version_etkdg,
            "graine_etkdg": self.graine_etkdg,
            "max_iterations_etkdg": self.max_iterations_etkdg,
            "n_tentatives_embarquement": self.n_tentatives_embarquement,
            "champ_de_force": self.champ_de_force,
            "max_iterations_mmff": self.max_iterations_mmff,
            "si_optimisation_impossible": self.si_optimisation_impossible,
            "sous_echantillon": self.sous_echantillon.en_dict(),
            "commande_ligands": self.commande_ligands,
            "commentaire_graine": (
                "La graine ETKDG est passée à chaque molécule, non avancée d'appel "
                "en appel : le conformère d'une molécule ne dépend donc ni de "
                "l'ordre de traitement ni du parallélisme."
            ),
            "commentaire_conformere_unique": (
                "Un conformère par molécule. La graine est figée pour que le "
                "résultat soit reproductible, non pour que l'effet du choix soit "
                "quantifié : voir journal/decisions.md, 2026-09-26."
            ),
        }


@dataclass(frozen=True)
class Configuration:
    parametres: Parametres
    decisions: dict[str, Any]
    chemin: Path = CHEMIN


def _entier(bloc: dict[str, Any], cle: str, ou: str, *, minimum: int = 1) -> int:
    valeur = bloc.get(cle)
    if isinstance(valeur, bool) or not isinstance(valeur, int):
        raise ErreurConfiguration(f"{ou} : « {cle} » absent ou non entier ({valeur!r})")
    if valeur < minimum:
        raise ErreurConfiguration(f"{ou} : « {cle} » = {valeur}, minimum {minimum}")
    return valeur


def _texte(bloc: dict[str, Any], cle: str, ou: str, *,
           parmi: tuple[str, ...] | None = None) -> str:
    valeur = bloc.get(cle)
    if not isinstance(valeur, str) or not valeur.strip():
        raise ErreurConfiguration(f"{ou} : « {cle} » absent ou non textuel ({valeur!r})")
    if parmi is not None and valeur not in parmi:
        raise ErreurConfiguration(
            f"{ou} : « {cle} » = « {valeur} », valeurs admises : {', '.join(parmi)}"
        )
    return valeur


def _commande(bloc: dict[str, Any], cle: str, ou: str) -> list[str]:
    valeur = bloc.get(cle)
    if not isinstance(valeur, list) or not valeur or not all(
        isinstance(m, str) and m for m in valeur
    ):
        raise ErreurConfiguration(
            f"{ou} : « {cle} » doit être une liste non vide de chaînes"
        )
    inconnus = sorted({
        j for m in valeur for j in _JETON.findall(m) if j not in JETONS_ADMIS
    })
    if inconnus:
        raise ErreurConfiguration(
            f"{ou} : jetons inconnus dans « {cle} » : {', '.join(inconnus)}",
            remede=f"jetons admis : {', '.join('{' + j + '}' for j in JETONS_ADMIS)}",
        )
    for requis in JETONS_ADMIS:
        if not any("{" + requis + "}" in m for m in valeur):
            raise ErreurConfiguration(f"{ou} : « {cle} » sans jeton {{{requis}}}")
    return list(valeur)


def charger(chemin: Path = CHEMIN) -> Configuration:
    if not chemin.is_file():
        raise ErreurConfiguration(
            f"configuration absente : {chemin}",
            remede="l'étape 2 ne devine aucun paramètre",
        )
    try:
        brut = json.loads(chemin.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurConfiguration(f"{chemin.name} illisible : {e}") from e

    if brut.get("schema") != SCHEMA:
        raise ErreurConfiguration(
            f"{chemin.name} : schéma « {brut.get('schema')} », attendu « {SCHEMA} »"
        )
    if "cibles" in brut:
        raise ErreurConfiguration(
            f"{chemin.name} : ce fichier ne déclare pas de cibles",
            remede="les cibles sont lues du gel, qui fait foi ; les déclarer ici "
                   "créerait une seconde source de vérité",
        )

    bloc = brut.get("parametres")
    if not isinstance(bloc, dict):
        raise ErreurConfiguration(f"{chemin.name} : section « parametres » absente")
    decisions = brut.get("decisions_arretees")
    if not isinstance(decisions, dict):
        raise ErreurConfiguration(
            f"{chemin.name} : section « decisions_arretees » absente"
        )

    ou = f"{chemin.name}/parametres"
    n_conformeres = _entier(bloc, "n_conformeres", ou)
    if n_conformeres != 1:
        raise ErreurConfiguration(
            f"{ou} : n_conformeres = {n_conformeres}",
            remede=(
                "la décision arrêtée du 2026-09-26 est d'un conformère par "
                "molécule. En engendrer plusieurs demande de rouvrir cette "
                "décision au journal, et de reprendre le budget d'amarrage qui la "
                "motivait — non de changer un chiffre ici."
            ),
        )

    bloc_echantillon = bloc.get("sous_echantillon")
    if not isinstance(bloc_echantillon, dict):
        raise ErreurConfiguration(f"{ou} : section « sous_echantillon » absente")
    bloc_meeko = bloc.get("meeko")
    if not isinstance(bloc_meeko, dict):
        raise ErreurConfiguration(f"{ou} : section « meeko » absente")

    parametres = Parametres(
        n_conformeres=n_conformeres,
        version_etkdg=_texte(bloc, "version_etkdg", ou),
        graine_etkdg=_entier(bloc, "graine_etkdg", ou, minimum=0),
        max_iterations_etkdg=_entier(bloc, "max_iterations_etkdg", ou),
        n_tentatives_embarquement=_entier(bloc, "n_tentatives_embarquement", ou),
        champ_de_force=_texte(bloc, "champ_de_force", ou),
        max_iterations_mmff=_entier(bloc, "max_iterations_mmff", ou),
        si_optimisation_impossible=_texte(
            bloc, "si_optimisation_impossible", ou, parmi=POLITIQUES_OPTIMISATION),
        sous_echantillon=SousEchantillon(
            ratio=_entier(bloc_echantillon, "ratio_leurres_par_actif",
                          f"{ou}/sous_echantillon"),
            graine=_entier(bloc_echantillon, "graine", f"{ou}/sous_echantillon",
                           minimum=0),
        ),
        commande_ligands=_commande(bloc_meeko, "commande_ligands", f"{ou}/meeko"),
    )
    return Configuration(parametres=parametres, decisions=decisions, chemin=chemin)
