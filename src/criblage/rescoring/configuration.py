# -*- coding: utf-8 -*-
"""Lecture et contrôle de `config/rescoring.json`.

Aucune cible n'est déclarée ici : elles sont lues du gel. Le fichier ne porte que
des paramètres globaux, ce qui rend le §10.1 structurellement impossible à
enfreindre — même choix qu'aux étapes 2, 3 et 4.

Trois refus propres à ce chargeur :

- **le mode est verrouillé à `score_only`.** Passer à `local_only` demande de
  rouvrir la décision du 2026-09-30 au journal, non de changer un mot ici ;
- **les fonctions sont restreintes à celles dont la capacité de mémorisation est
  nulle.** Le critère d'admissibilité du 2026-09-30 est un critère de méthode, et
  il est appliqué par le code et non par la seule déclaration ;
- **le contrôle de concordance est obligatoire quand il est déclaré actif**, et
  son seuil doit être borné : un seuil absent ou trop large rendrait le contrôle
  décoratif.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from criblage.erreurs import ErreurConfiguration
from criblage.rescoring.fonctions import FONCTIONS_UTILISABLES

RACINE = Path(__file__).resolve().parents[3]
CHEMIN = RACINE / "config" / "rescoring.json"
SCHEMA = "criblage/rescoring/1"

MODE_ADMIS = "score_only"

# Au-delà, le contrôle de concordance ne distinguerait plus une divergence réelle
# d'un arrondi : un seuil trop large est un contrôle décoratif.
SEUIL_MAXIMAL = 0.1


@dataclass(frozen=True)
class Concordance:
    actif: bool
    n_molecules: int
    graine: int
    seuil: float
    commande: str

    def en_dict(self) -> dict[str, Any]:
        return {
            "actif": self.actif, "n_molecules_verifiees": self.n_molecules,
            "graine": self.graine, "seuil_kcal_mol": self.seuil,
            "bloquant": True,
            "commentaire": (
                "L'API Python passe par des cartes de grille là où --score_only "
                "calcule directement. Contrôle BLOQUANT : au-delà du seuil, les "
                "deux voies ne calculent pas la même chose."
            ),
        }


@dataclass(frozen=True)
class HorsBoite:
    """Traitement des poses dont des atomes sortent de la boîte déclarée."""

    fraction_perdues_maximale: float
    fraction_ecartees_alerte: float

    def en_dict(self) -> dict[str, Any]:
        return {
            "traitement": "ecartees",
            "critere": "géométrique déclaré — marge signée positive",
            "fraction_molecules_sans_pose_scorable_maximale":
                self.fraction_perdues_maximale,
            "bloquant_si_depassee": True,
            "fraction_poses_ecartees_alerte": self.fraction_ecartees_alerte,
            "commentaire": (
                "Une pose hors boîte est ÉCARTÉE et comptée, non portée au rang le "
                "plus mauvais : ce n'est pas une observation manquante mais une "
                "pose que Vina a produite et ne sait pas relire. Le critère est "
                "géométrique et ne dépend pas de la tolérance interne de Vina, de "
                "sorte qu'un changement de celle-ci échoue bruyamment plutôt qu'il "
                "ne replie en silence."
            ),
            "commentaire_seuils": (
                "Le seuil bloquant porte sur la fraction de molécules sans AUCUNE "
                "pose scorable, non sur la fraction de poses écartées : une "
                "molécule qui perd trois poses sur neuf ne perd rien. Zéro, sans "
                "gradation, le §5 interdisant de perdre une observation."
            ),
        }


@dataclass(frozen=True)
class Parametres:
    fonctions: tuple[str, ...]
    mode: str
    cpu_par_fonction: int
    n_travailleurs: int
    concordance: Concordance
    hors_boite: HorsBoite

    def en_dict(self) -> dict[str, Any]:
        return {
            "fonctions": list(self.fonctions),
            "mode": self.mode,
            "cpu_par_fonction": self.cpu_par_fonction,
            "n_travailleurs": self.n_travailleurs,
            "concordance_grille_directe": self.concordance.en_dict(),
            "poses_hors_boite": self.hors_boite.en_dict(),
            "commentaire_mode": (
                "score_only : la pose est évaluée telle que l'amarrage l'a "
                "produite. Le désaccord entre fonctions est donc un désaccord de "
                "score sur une même pose, non un désaccord de géométrie."
            ),
            "commentaire_determinisme": (
                "score_only ne comporte aucun tirage : n_travailleurs n'a aucun "
                "effet sur les scores et ne règle que la durée."
            ),
            "commentaire_admissibilite": (
                "Fonctions retenues sur le critère de capacité de mémorisation, "
                "non d'exposition aux données : voir journal/decisions.md, "
                "2026-09-30. Le critère écarte toute fonction apprise."
            ),
        }


@dataclass(frozen=True)
class Configuration:
    parametres: Parametres
    decisions: dict[str, Any] = field(default_factory=dict)
    chemin: Path = field(default=CHEMIN)


def _entier(bloc: dict[str, Any], cle: str, ou: str, *, minimum: int = 1) -> int:
    valeur = bloc.get(cle)
    if isinstance(valeur, bool) or not isinstance(valeur, int):
        raise ErreurConfiguration(f"{ou} : « {cle} » absent ou non entier ({valeur!r})")
    if valeur < minimum:
        raise ErreurConfiguration(f"{ou} : « {cle} » = {valeur}, minimum {minimum}")
    return valeur


def charger(chemin: Path = CHEMIN) -> Configuration:
    if not chemin.is_file():
        raise ErreurConfiguration(
            f"configuration absente : {chemin}",
            remede="l'étape 5 ne devine aucune fonction de score",
        )
    try:
        brut = json.loads(chemin.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurConfiguration(f"{chemin.name} illisible : {e}") from e

    if brut.get("schema") != SCHEMA:
        raise ErreurConfiguration(
            f"{chemin.name} : schéma « {brut.get('schema')} », attendu « {SCHEMA} »")
    if "cibles" in brut:
        raise ErreurConfiguration(
            f"{chemin.name} : ce fichier ne déclare pas de cibles",
            remede="les cibles sont lues du gel")

    bloc = brut.get("parametres")
    decisions = brut.get("decisions_arretees")
    for nom, valeur in (("parametres", bloc), ("decisions_arretees", decisions)):
        if not isinstance(valeur, dict):
            raise ErreurConfiguration(f"{chemin.name} : section « {nom} » absente")

    ou = f"{chemin.name}/parametres"
    fonctions = bloc.get("fonctions")
    if (not isinstance(fonctions, list) or not fonctions
            or not all(isinstance(f, str) for f in fonctions)):
        raise ErreurConfiguration(f"{ou} : « fonctions » doit lister des chaînes")
    if len(set(fonctions)) != len(fonctions):
        raise ErreurConfiguration(f"{ou} : fonction déclarée deux fois")
    inadmissibles = [f for f in fonctions if f not in FONCTIONS_UTILISABLES]
    if inadmissibles:
        raise ErreurConfiguration(
            f"{ou} : fonction(s) inadmissible(s) : {', '.join(inadmissibles)}",
            remede=(
                f"fonctions admises : {', '.join(FONCTIONS_UTILISABLES)}. Le "
                "critère du 2026-09-30 retient les fonctions dont la capacité de "
                "mémorisation est nulle, et écarte toute fonction apprise — quelle "
                "que soit sa performance annoncée. L'élargir demande de rouvrir "
                "cette décision au journal."
            ),
        )

    mode = bloc.get("mode")
    if mode != MODE_ADMIS:
        raise ErreurConfiguration(
            f"{ou} : mode « {mode} », seul « {MODE_ADMIS} » est admis",
            remede=(
                "passer à local_only donnerait à chaque fonction sa pose optimale, "
                "au prix que ce qui est consensé ne soit plus la même géométrie "
                "selon la fonction. La décision du 2026-09-30 se rouvre au "
                "journal, non ici."
            ),
        )

    bloc_concordance = bloc.get("concordance_grille_directe")
    if not isinstance(bloc_concordance, dict):
        raise ErreurConfiguration(f"{ou} : section « concordance_grille_directe » absente")
    actif = bloc_concordance.get("actif")
    if not isinstance(actif, bool):
        raise ErreurConfiguration(f"{ou}/concordance : « actif » non booléen")

    seuil = bloc_concordance.get("seuil_ecart_kcal_mol")
    if actif:
        if (isinstance(seuil, bool) or not isinstance(seuil, (int, float))
                or not 0 < float(seuil) <= SEUIL_MAXIMAL):
            raise ErreurConfiguration(
                f"{ou}/concordance : « seuil_ecart_kcal_mol » = {seuil!r}",
                remede=(
                    f"le seuil doit être dans ]0 ; {SEUIL_MAXIMAL}]. Plus large, il "
                    "ne distinguerait plus une divergence réelle d'un arrondi : un "
                    "contrôle décoratif vaut moins qu'un contrôle absent, qui au "
                    "moins ne rassure pas."
                ),
            )

    bloc_hors = bloc.get("poses_hors_boite")
    if not isinstance(bloc_hors, dict):
        raise ErreurConfiguration(f"{ou} : section « poses_hors_boite » absente")
    if bloc_hors.get("traitement") != "ecartees":
        raise ErreurConfiguration(
            f"{ou}/poses_hors_boite : traitement "
            f"« {bloc_hors.get('traitement')} », seul « ecartees » est admis",
            remede=(
                "porter une pose hors boîte au rang le plus mauvais lui "
                "attribuerait un statut — évaluée, jugée mauvaise — qu'elle n'a "
                "pas. Rouvrir ce choix se fait au journal."
            ),
        )
    perdues = bloc_hors.get("fraction_molecules_sans_pose_scorable_maximale")
    if isinstance(perdues, bool) or not isinstance(perdues, (int, float)) \
            or not 0.0 <= float(perdues) <= 0.05:
        raise ErreurConfiguration(
            f"{ou}/poses_hors_boite : "
            f"« fraction_molecules_sans_pose_scorable_maximale » = {perdues!r}",
            remede=("la fraction doit être dans [0 ; 0,05]. Au-delà, on accepterait "
                    "de perdre des observations que le §5 interdit de perdre."),
        )
    alerte = bloc_hors.get("fraction_poses_ecartees_alerte")
    if isinstance(alerte, bool) or not isinstance(alerte, (int, float)) \
            or not 0 < float(alerte) <= 1.0:
        raise ErreurConfiguration(
            f"{ou}/poses_hors_boite : « fraction_poses_ecartees_alerte » = "
            f"{alerte!r}, attendu dans ]0 ; 1]")

    return Configuration(
        parametres=Parametres(
            fonctions=tuple(fonctions),
            mode=mode,
            cpu_par_fonction=_entier(bloc, "cpu_par_fonction", ou),
            n_travailleurs=_entier(bloc, "n_travailleurs", ou),
            concordance=Concordance(
                actif=actif,
                n_molecules=_entier(bloc_concordance, "n_molecules_verifiees",
                                    f"{ou}/concordance") if actif else 0,
                graine=_entier(bloc_concordance, "graine", f"{ou}/concordance",
                               minimum=0) if actif else 0,
                seuil=float(seuil) if actif else 0.0,
                commande=str(bloc_concordance.get("commande_directe") or "vina"),
            ),
            hors_boite=HorsBoite(
                fraction_perdues_maximale=float(perdues),
                fraction_ecartees_alerte=float(alerte),
            ),
        ),
        decisions=decisions,
        chemin=chemin,
    )
