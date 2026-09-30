# -*- coding: utf-8 -*-
"""Lecture et contrôle de `config/filtrage.json`.

Deux refus propres à ce chargeur, et le second est le plus important du module.

**Le régime est verrouillé à C.** Les régimes A et B sont refusés avec leur
motif : passer à l'un ou l'autre demande de modifier le gel — `effectifs_bruts`
pour B, et pour A la portée de `echec_amarrage` — non ce fichier.

**Appliquer le filtre à l'amarrage est refusé par défaut, et aucune clé ne lève
ce refus.** La différence avec une autorisation sur renvoi au journal est
délibérée : une décision au journal peut se prendre à la légère, tandis qu'un
refus par défaut oblige à écrire pourquoi on l'écarte — et ici à toucher au
code, au gel et au journal ensemble. La démonstration du 2026-09-30 établit
qu'appliquer ce filtre au jeu d'étalonnage produirait un gain d'AUC purement
arithmétique, indiscernable d'un gain réel dans le chiffre final.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from criblage.erreurs import ErreurConfiguration, ErreurDiscipline

RACINE = Path(__file__).resolve().parents[3]
CHEMIN = RACINE / "config" / "filtrage.json"
SCHEMA = "criblage/filtrage/1"

REGIME_ADMIS = "C"
MODES_ATOMES = ("tous", "lourds")

MOTIFS_REGIME = {
    "A": (
        "le régime A — filtre appliqué, rejets au rang le plus mauvais — fabrique "
        "de l'AUC sans rien discriminer : 20 % de leurres rejetés au hasard portent "
        "l'AUC d'esr1 de 0,798 à 0,838. Y passer demanderait de rouvrir la portée "
        "de echec_amarrage dans le gel, qui a été écrite pour un échec et non pour "
        "un rejet délibéré."
    ),
    "B": (
        "le régime B — rejets exclus du calcul — supprime l'artefact mais rompt "
        "denominateur_metriques = effectifs_bruts et la comparabilité avec DOCK 3.6, "
        "qui a criblé tout le jeu. Y passer demanderait de modifier le gel."
    ),
}


@dataclass(frozen=True)
class Parametres:
    regime: str
    boite_active: bool
    atomes_boite: str
    types_actif: bool
    types_admis: tuple[str, ...]
    taux_attendu_reference: float | None = 0.0

    def en_dict(self) -> dict[str, Any]:
        return {
            "regime": self.regime,
            "applique_a_l_amarrage": False,
            "criteres_actifs": {
                "tient_dans_la_boite": self.boite_active,
                "types_atomes_supportes": self.types_actif,
            },
            "atomes_pris_en_compte_pour_le_diametre": self.atomes_boite,
            "n_types_admis": len(self.types_admis),
            "taux_de_rejet_attendu_sur_jeu_de_reference": self.taux_attendu_reference,
            "commentaire_regime": (
                "Régime C : le filtre rend un verdict et mesure son pouvoir "
                "discriminant ; il n'est pas appliqué à l'évaluation et ne retire "
                "rien du jeu. Aucun effectif n'est modifié, aucun dénominateur "
                "n'est touché."
            ),
            "commentaire_criteres": (
                "Les deux critères sont sans paramètre réglable, et c'est ce qui les "
                "rend admissibles : un seuil choisi serait un réglage au sens du "
                "§10.1, et sur DUD-E un réglage de propriété ne peut qu'appauvrir."
            ),
        }


@dataclass(frozen=True)
class Configuration:
    parametres: Parametres
    decisions: dict[str, Any] = field(default_factory=dict)
    chemin: Path = field(default=CHEMIN)


def charger(chemin: Path = CHEMIN) -> Configuration:
    if not chemin.is_file():
        raise ErreurConfiguration(
            f"configuration absente : {chemin}",
            remede="l'étape 3 ne devine aucun critère",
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
            remede="les cibles sont lues du gel",
        )

    bloc = brut.get("parametres")
    decisions = brut.get("decisions_arretees")
    for nom, valeur in (("parametres", bloc), ("decisions_arretees", decisions)):
        if not isinstance(valeur, dict):
            raise ErreurConfiguration(f"{chemin.name} : section « {nom} » absente")

    regime = bloc.get("regime")
    if regime in MOTIFS_REGIME:
        raise ErreurConfiguration(
            f"{chemin.name} : régime « {regime} » refusé",
            remede=MOTIFS_REGIME[regime],
        )
    if regime != REGIME_ADMIS:
        raise ErreurConfiguration(
            f"{chemin.name} : régime « {regime} », seul « {REGIME_ADMIS} » est admis"
        )

    # Refus par défaut, que rien ne lève. Voir l'en-tête du module.
    if bloc.get("appliquer_a_l_amarrage"):
        raise ErreurDiscipline(
            f"{chemin.name} : appliquer le filtre à l'amarrage est refusé",
            remede=(
                "aucune clé de configuration ne lève ce refus, délibérément. "
                "Appliquer le filtre au jeu d'étalonnage produirait un gain d'AUC "
                "purement arithmétique — gain = f × (1 − A), soit 0,202 × f à "
                "A = 0,798 — indiscernable d'un gain réel dans le chiffre final. "
                "Le lever demande de modifier le code, le gel et le journal "
                "ensemble, ce qui est le but."
            ),
            details={"demonstration": "journal/decisions.md, 2026-09-30"},
        )

    criteres = bloc.get("criteres")
    if not isinstance(criteres, dict):
        raise ErreurConfiguration(f"{chemin.name} : section « criteres » absente")
    boite = criteres.get("tient_dans_la_boite") or {}
    types = criteres.get("types_atomes_supportes") or {}
    if not isinstance(boite, dict) or not isinstance(types, dict):
        raise ErreurConfiguration(f"{chemin.name} : critère non-objet")

    atomes = boite.get("atomes_pris_en_compte", "lourds")
    if atomes not in MODES_ATOMES:
        raise ErreurConfiguration(
            f"{chemin.name} : « atomes_pris_en_compte » = {atomes!r}, "
            f"valeurs admises : {', '.join(MODES_ATOMES)}"
        )
    admis = types.get("types")
    if types.get("actif") and (not isinstance(admis, list) or not admis
                               or not all(isinstance(t, str) for t in admis)):
        raise ErreurConfiguration(
            f"{chemin.name} : critère de types actif mais liste « types » absente "
            "ou malformée",
            remede="un critère de type sans liste déclarée rejetterait tout, ou rien",
        )

    if not (bool(boite.get("actif")) or bool(types.get("actif"))):
        raise ErreurConfiguration(
            f"{chemin.name} : aucun critère actif",
            remede="le filtre ne rendrait qu'un verdict vide ; ne pas lancer "
                   "l'étape 3 vaut mieux que la lancer sans critère",
        )

    attendu = bloc.get("taux_de_rejet_attendu") or {}
    if not isinstance(attendu, dict):
        raise ErreurConfiguration(
            f"{chemin.name} : « taux_de_rejet_attendu » non-objet")
    taux_reference = attendu.get("jeux_de_reference", 0.0)
    if taux_reference is not None and not (
        isinstance(taux_reference, (int, float)) and not isinstance(taux_reference, bool)
        and 0.0 <= float(taux_reference) <= 1.0
    ):
        raise ErreurConfiguration(
            f"{chemin.name} : « jeux_de_reference » doit être une fraction de "
            "[0, 1] ou null"
        )

    return Configuration(
        parametres=Parametres(
            regime=regime,
            boite_active=bool(boite.get("actif")),
            atomes_boite=atomes,
            types_actif=bool(types.get("actif")),
            types_admis=tuple(admis or ()),
            taux_attendu_reference=(None if taux_reference is None
                                    else float(taux_reference)),
        ),
        decisions=decisions,
        chemin=chemin,
    )
