# -*- coding: utf-8 -*-
"""Lecture et contrôle de `config/amarrage.json`.

Aucune cible n'est déclarée ici : elles sont lues du gel. Le fichier ne porte
que des paramètres globaux, ce qui rend le §10.1 structurellement impossible à
enfreindre — même choix qu'à l'étape 2, et même motif.

Deux contrôles propres à ce chargeur :

1. **L'exhaustivité est arrêtée à 8.** Toute autre valeur est refusée sans
   renvoi au journal. Ce n'est pas un chiffre comme un autre : il gouverne le
   coût du criblage entier et la convergence du chercheur stochastique, dont le
   §8 fait un diagnostic. Le changer se justifie au journal.
2. **L'exhaustivité est confrontée à celle du contrôle d'auto-amarrage de
   l'étape 1.** Un écart ne bloque pas mais est signalé : le contrôle de
   l'étape 1 n'atteste du montage que s'il tourne dans les conditions de
   l'étape 4, et cette cohérence a été décidée le 2026-09-27.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from criblage.erreurs import ErreurConfiguration

RACINE = Path(__file__).resolve().parents[3]
CHEMIN = RACINE / "config" / "amarrage.json"
CONFIG_CIBLE = RACINE / "config" / "preparation_cible.json"
SCHEMA = "criblage/amarrage/1"

EXHAUSTIVITE_ARRETEE = 8


@dataclass(frozen=True)
class Parametres:
    exhaustivite: int
    graine: int
    cpu_par_amarrage: int
    n_travailleurs: int
    n_poses: int
    delai_max_secondes: int
    commande_vina: str
    garder_poses: bool

    def en_dict(self) -> dict[str, Any]:
        return {
            "exhaustivite": self.exhaustivite,
            "graine": self.graine,
            "cpu_par_amarrage": self.cpu_par_amarrage,
            "n_travailleurs": self.n_travailleurs,
            "n_poses": self.n_poses,
            "commande_vina": self.commande_vina,
            "garder_poses": self.garder_poses,
            "commentaire_reproductibilite": (
                "La graine est passée telle quelle à chaque amarrage et chaque "
                "amarrage tourne sur un seul fil : le score d'une molécule ne "
                "dépend donc ni de l'ordre de traitement ni du nombre de "
                "travailleurs. n_travailleurs ne règle que la durée."
            ),
            "convention_de_signe": (
                "Vina rend une affinité en kcal/mol, plus négative valant mieux. "
                "Le score de classement est l'opposé de l'affinité, de sorte que "
                "plus grand vaille mieux. L'agrégation « max » du gel porte sur ce "
                "score de classement, donc sur la meilleure affinité."
            ),
        }


@dataclass(frozen=True)
class Balayage:
    cible: str
    jeu: str
    grille: tuple[float, ...]
    clause_raffinement: dict[str, Any]
    raffinement: dict[str, Any] | None = None

    @property
    def valeurs_admises(self) -> tuple[float, ...]:
        """Grille pré-déclarée, plus les valeurs dérivées d'un raffinement."""
        sup = tuple(self.raffinement["valeurs_angstroms"]) if self.raffinement else ()
        return tuple(sorted(set(self.grille) | set(sup)))

    @property
    def passe(self) -> int:
        return int(self.raffinement["passe"]) if self.raffinement else 1

    def en_dict(self) -> dict[str, Any]:
        return {
            "cible": self.cible,
            "jeu": self.jeu,
            "grille_angstroms": list(self.grille),
            "clause_raffinement": self.clause_raffinement,
            "raffinement_applique": self.raffinement,
            "passe": self.passe,
            "valeurs_admises": list(self.valeurs_admises),
        }


@dataclass(frozen=True)
class Reproductibilite:
    """Diagnostic du §8 : cinq réexécutions à graines déclarées d'avance."""

    cible: str
    jeu: str
    graines: tuple[int, ...]
    bootstrap: dict[str, Any]

    def en_dict(self) -> dict[str, Any]:
        return {
            "cible": self.cible, "jeu": self.jeu, "graines": list(self.graines),
            "n_reexecutions": len(self.graines),
            "bootstrap": {k: v for k, v in self.bootstrap.items()
                          if not k.startswith("_")},
            "commentaire_graines": (
                "Déclarées avant lancement, non tirées en cours de route : la graine "
                "de production puis quatre incréments de 1. Une graine choisie après "
                "avoir vu un résultat serait un tirage parmi des tirages."
            ),
        }


@dataclass(frozen=True)
class Configuration:
    parametres: Parametres
    balayage: Balayage
    reproductibilite: Reproductibilite | None = None
    decisions: dict[str, Any] = field(default_factory=dict)
    chemin: Path = field(default=CHEMIN)
    avertissements: tuple[str, ...] = ()

    @property
    def graines_admises(self) -> tuple[int, ...]:
        """Graines qu'un amarrage peut employer : la production, plus celles du §8.

        Une graine hors de cette liste est refusée. Le principe est celui de la
        grille de balayage : la ligne de commande CHOISIT parmi des valeurs
        déclarées, elle n'en invente aucune.
        """
        sup = self.reproductibilite.graines if self.reproductibilite else ()
        return tuple(sorted({self.parametres.graine, *sup}))


def _entier(bloc: dict[str, Any], cle: str, ou: str, *, minimum: int = 1) -> int:
    valeur = bloc.get(cle)
    if isinstance(valeur, bool) or not isinstance(valeur, int):
        raise ErreurConfiguration(f"{ou} : « {cle} » absent ou non entier ({valeur!r})")
    if valeur < minimum:
        raise ErreurConfiguration(f"{ou} : « {cle} » = {valeur}, minimum {minimum}")
    return valeur


def _exhaustivite_du_controle_etape_1() -> int | None:
    """Exhaustivité du contrôle d'auto-amarrage, pour confrontation. Jamais fatale."""
    try:
        brut = json.loads(CONFIG_CIBLE.read_text(encoding="utf-8"))
        valeur = brut["parametres"]["controle_autoamarrage"]["exhaustivite"]
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        return None
    return valeur if isinstance(valeur, int) and not isinstance(valeur, bool) else None


def _verifier_raffinement(bloc: Any, grille: tuple[float, ...],
                          clause: dict[str, Any], ou: str) -> dict[str, Any]:
    """Refuse un raffinement dont les valeurs ne sont pas celles que la clause dicte.

    C'est le contrôle qui empêche « raffinement » de devenir le nom d'un ajout
    arbitraire de points. Les milieux adjacents à l'optimum de la passe
    précédente sont entièrement déterminés par la grille et par cet optimum : le
    code les recalcule et compare.
    """
    if not isinstance(bloc, dict):
        raise ErreurConfiguration(f"{ou}/balayage : « raffinement_applique » non-objet")
    optimum = bloc.get("optimum_de_la_passe_1_angstroms")
    valeurs = bloc.get("valeurs_angstroms")
    passe = bloc.get("passe")
    if optimum not in grille:
        raise ErreurConfiguration(
            f"{ou}/balayage/raffinement_applique : optimum déclaré {optimum!r} "
            f"absent de la grille {list(grille)}"
        )
    if not isinstance(passe, int) or passe < 2:
        raise ErreurConfiguration(
            f"{ou}/balayage/raffinement_applique : « passe » doit être un entier ≥ 2"
        )
    maximum = clause.get("n_passes_max")
    if isinstance(maximum, int) and passe > maximum:
        raise ErreurConfiguration(
            f"{ou}/balayage/raffinement_applique : passe {passe} au-delà des "
            f"{maximum} passes prévues par la clause",
            remede="dépasser le nombre de passes déclaré est un élargissement du "
                   "plan, non un raffinement ; il se justifie au journal",
        )

    rang = grille.index(optimum)
    if rang == 0 or rang == len(grille) - 1:
        raise ErreurConfiguration(
            f"{ou}/balayage/raffinement_applique : l'optimum {optimum} est sur une "
            "borne, la clause n'y prévoit aucun raffinement",
            remede="la borne est retenue et l'optimum déclaré possiblement hors "
                   "plage ; il n'y a pas de milieu à balayer",
        )
    attendues = sorted({round((grille[rang - 1] + optimum) / 2, 3),
                        round((optimum + grille[rang + 1]) / 2, 3)})
    if sorted(float(v) for v in (valeurs or [])) != attendues:
        raise ErreurConfiguration(
            f"{ou}/balayage/raffinement_applique : valeurs {valeurs} déclarées, "
            f"{attendues} dictées par la clause",
            remede=(
                "les milieux adjacents à l'optimum sont entièrement déterminés par "
                "la grille et par cet optimum. Déclarer d'autres valeurs serait "
                "ajouter des points au plan sous le nom de raffinement."
            ),
        )
    return dict(bloc)


def _lire_reproductibilite(bloc: Any, gel: dict[str, Any],
                           ou: str) -> Reproductibilite | None:
    """Lit le bloc du §8 et le confronte au gel, qui fait foi sur le nombre."""
    if bloc is None:
        return None
    if not isinstance(bloc, dict):
        raise ErreurConfiguration(f"{ou} : « reproductibilite_amarrage » non-objet")

    graines = bloc.get("graines")
    if (not isinstance(graines, list) or not graines
            or any(isinstance(g, bool) or not isinstance(g, int) for g in graines)):
        raise ErreurConfiguration(
            f"{ou}/reproductibilite_amarrage : « graines » doit lister des entiers"
        )
    if len(set(graines)) != len(graines):
        raise ErreurConfiguration(
            f"{ou}/reproductibilite_amarrage : graines en double",
            remede="le gel exige des graines « distinctes, consignées » ; deux "
                   "réexécutions à graine égale mesureraient zéro",
        )

    attendu = gel.get("reproductibilite_amarrage", {}).get("n_reexecutions")
    if isinstance(attendu, int) and len(graines) != attendu:
        raise ErreurConfiguration(
            f"{ou}/reproductibilite_amarrage : {len(graines)} graine(s) déclarée(s), "
            f"{attendu} réexécution(s) exigée(s) par le gel",
            remede="le gel fait foi sur le nombre de réexécutions ; le modifier "
                   "suppose de modifier le gel, non cette configuration",
        )

    bootstrap = bloc.get("bootstrap")
    if not isinstance(bootstrap, dict):
        raise ErreurConfiguration(
            f"{ou}/reproductibilite_amarrage : section « bootstrap » absente",
            remede="le critère du §8 a deux termes ; sans le second il ne se calcule pas",
        )
    incertitude = gel.get("incertitude", {})
    for cle, cle_gel in (("n_replicats", "n_replicats"), ("niveau_ic", "niveau_ic"),
                         ("methode", "methode_ic_primaire")):
        attendu_gel = incertitude.get(cle_gel)
        if attendu_gel is not None and bootstrap.get(cle) != attendu_gel:
            raise ErreurConfiguration(
                f"{ou}/reproductibilite_amarrage/bootstrap : « {cle} » = "
                f"{bootstrap.get(cle)!r}, le gel déclare {attendu_gel!r}",
                remede="les paramètres d'incertitude sont verrouillés par le gel",
            )
    if not isinstance(bootstrap.get("graine"), int):
        raise ErreurConfiguration(
            f"{ou}/reproductibilite_amarrage/bootstrap : « graine » absente",
            remede="un bootstrap sans graine consignée n'est pas reproductible",
        )

    return Reproductibilite(
        cible=str(bloc.get("cible") or ""), jeu=str(bloc.get("jeu") or ""),
        graines=tuple(graines), bootstrap=dict(bootstrap),
    )


def charger(gel: dict[str, Any], chemin: Path = CHEMIN) -> Configuration:
    if not chemin.is_file():
        raise ErreurConfiguration(
            f"configuration absente : {chemin}",
            remede="l'amarrage ne devine aucun paramètre",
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
            remede="les cibles sont lues du gel ; les déclarer ici créerait une "
                   "seconde source de vérité",
        )

    bloc = brut.get("parametres")
    balayage = brut.get("balayage")
    decisions = brut.get("decisions_arretees")
    for nom, valeur in (("parametres", bloc), ("balayage", balayage),
                        ("decisions_arretees", decisions)):
        if not isinstance(valeur, dict):
            raise ErreurConfiguration(f"{chemin.name} : section « {nom} » absente")

    ou = f"{chemin.name}/parametres"
    exhaustivite = _entier(bloc, "exhaustivite", ou)
    if exhaustivite != EXHAUSTIVITE_ARRETEE:
        raise ErreurConfiguration(
            f"{ou} : exhaustivité = {exhaustivite}, valeur arrêtée {EXHAUSTIVITE_ARRETEE}",
            remede=(
                "l'exhaustivité gouverne le coût du criblage entier et la "
                "convergence du chercheur stochastique, dont le §8 fait un "
                "diagnostic. La changer se justifie au journal, et le §10.1 la "
                "range parmi les paramètres qui se règlent sur esr1 seule — non "
                "en modifiant un chiffre ici."
            ),
        )

    avertissements: list[str] = []
    controle = _exhaustivite_du_controle_etape_1()
    if controle is None:
        avertissements.append(
            "exhaustivité du contrôle d'auto-amarrage de l'étape 1 illisible : la "
            "cohérence décidée le 2026-09-27 n'a pas pu être vérifiée"
        )
    elif controle != exhaustivite:
        avertissements.append(
            f"exhaustivité de l'amarrage ({exhaustivite}) différente de celle du "
            f"contrôle d'auto-amarrage de l'étape 1 ({controle}) : ce contrôle "
            "n'atteste alors plus du montage dans les conditions de l'étape 4"
        )

    grille = balayage.get("grille_angstroms")
    if (not isinstance(grille, list) or len(grille) < 2
            or any(isinstance(v, bool) or not isinstance(v, (int, float))
                   for v in grille)):
        raise ErreurConfiguration(
            f"{chemin.name}/balayage : « grille_angstroms » doit lister au moins "
            "deux valeurs numériques"
        )
    valeurs = tuple(float(v) for v in grille)
    if list(valeurs) != sorted(set(valeurs)):
        raise ErreurConfiguration(
            f"{chemin.name}/balayage : grille non triée ou comportant un doublon",
            remede="la grille est un plan pré-déclaré ; son ordre et son unicité "
                   "doivent être lisibles sans interprétation",
        )

    clause = balayage.get("clause_raffinement")
    if not isinstance(clause, dict) or not clause.get("declaree_le"):
        raise ErreurConfiguration(
            f"{chemin.name}/balayage : « clause_raffinement » absente ou sans date "
            "de déclaration",
            remede=(
                "un raffinement non déclaré à l'avance serait improvisé au vu des "
                "résultats. La date de déclaration est ce qui distingue les deux."
            ),
        )
    for cas in ("si_optimum_interieur", "si_optimum_sur_borne_basse",
                "si_optimum_sur_borne_haute"):
        if not (clause.get(cas) or "").strip():
            raise ErreurConfiguration(
                f"{chemin.name}/balayage/clause_raffinement : cas « {cas} » non traité",
                remede="les trois cas doivent être prévus avant le balayage ; un "
                       "cas laissé ouvert se tranchera au vu des résultats",
            )

    raffinement = balayage.get("raffinement_applique")
    if raffinement is not None:
        raffinement = _verifier_raffinement(raffinement, valeurs, clause, chemin.name)

    reproductibilite = _lire_reproductibilite(brut.get("reproductibilite_amarrage"),
                                              gel, chemin.name)

    return Configuration(
        parametres=Parametres(
            exhaustivite=exhaustivite,
            graine=_entier(bloc, "graine", ou, minimum=0),
            cpu_par_amarrage=_entier(bloc, "cpu_par_amarrage", ou),
            n_travailleurs=_entier(bloc, "n_travailleurs", ou),
            n_poses=_entier(bloc, "n_poses", ou),
            delai_max_secondes=_entier(bloc, "delai_max_secondes", ou),
            commande_vina=str(bloc.get("commande_vina") or "vina"),
            garder_poses=bool(bloc.get("garder_poses", True)),
        ),
        balayage=Balayage(
            cible=str(balayage.get("cible") or ""),
            jeu=str(balayage.get("jeu") or ""),
            grille=valeurs,
            clause_raffinement=clause,
            raffinement=raffinement,
        ),
        reproductibilite=reproductibilite,
        decisions=decisions,
        chemin=chemin,
        avertissements=tuple(avertissements),
    )
