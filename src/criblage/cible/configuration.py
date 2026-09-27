# -*- coding: utf-8 -*-
"""Lecture et contrôle de `config/preparation_cible.json`.

Trois contrôles que ce module exerce et qui ne sont pas de simples validations
de type :

1. **Discipline (§10.1).** Aucune clé de `parametres` ne peut réapparaître dans
   un bloc de cible. Une valeur de `m` par cible serait mécaniquement un réglage
   sur cible d'évaluation. Le refus sort en code DISCIPLINE, pas CONFIGURATION :
   ce n'est pas une configuration malformée, c'est une règle du protocole
   enfreinte.
2. **Bornes du balayage.** `marge_boite_angstroms` doit tomber dans
   `marge_boite_balayage_prevu_angstroms`. Les bornes sont déclarées avant le
   balayage ; ce contrôle interdit qu'on retienne après coup une valeur hors de
   la plage annoncée.
3. **Accord avec le gel.** Les cibles déclarées doivent être celles du gel, leur
   source doit figurer dans `jeux.sources_autorisees`, et le code PDB déclaré
   doit être celui que le gel inscrit pour cette cible. Le gel fait foi.

Les jetons des commandes Meeko sont contrôlés ici plutôt qu'au moment de
l'appel : une commande déclarée avec un jeton inconnu doit échouer avant tout
téléchargement, pas après.
"""

from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from criblage.cible.boite import MODES_ATOMES
from criblage.erreurs import ErreurConfiguration, ErreurDiscipline

RACINE = Path(__file__).resolve().parents[3]
CHEMIN = RACINE / "config" / "preparation_cible.json"
SCHEMA = "criblage/preparation-cible/1"

JETONS_ADMIS = ("entree", "sortie")
_JETON = re.compile(r"\{([^{}]*)\}")


# --------------------------------------------------------------------------
# Lecture typée
# --------------------------------------------------------------------------

def _bloc(source: dict[str, Any], cle: str, ou: str) -> dict[str, Any]:
    valeur = source.get(cle)
    if not isinstance(valeur, dict):
        raise ErreurConfiguration(f"{ou} : section « {cle} » absente ou non-objet")
    return valeur


def _nombre(source: dict[str, Any], cle: str, ou: str, *,
            minimum: float | None = None, maximum: float | None = None) -> float:
    valeur = source.get(cle)
    if isinstance(valeur, bool) or not isinstance(valeur, (int, float)):
        raise ErreurConfiguration(f"{ou} : « {cle} » absent ou non numérique ({valeur!r})")
    valeur = float(valeur)
    if not math.isfinite(valeur):
        raise ErreurConfiguration(f"{ou} : « {cle} » non fini")
    if minimum is not None and valeur < minimum:
        raise ErreurConfiguration(f"{ou} : « {cle} » = {valeur}, minimum {minimum}")
    if maximum is not None and valeur > maximum:
        raise ErreurConfiguration(f"{ou} : « {cle} » = {valeur}, maximum {maximum}")
    return valeur


def _entier(source: dict[str, Any], cle: str, ou: str, *, minimum: int = 1) -> int:
    valeur = source.get(cle)
    if isinstance(valeur, bool) or not isinstance(valeur, int):
        raise ErreurConfiguration(f"{ou} : « {cle} » absent ou non entier ({valeur!r})")
    if valeur < minimum:
        raise ErreurConfiguration(f"{ou} : « {cle} » = {valeur}, minimum {minimum}")
    return valeur


def _texte(source: dict[str, Any], cle: str, ou: str, *,
           parmi: tuple[str, ...] | None = None) -> str:
    valeur = source.get(cle)
    if not isinstance(valeur, str) or not valeur.strip():
        raise ErreurConfiguration(f"{ou} : « {cle} » absent ou non textuel ({valeur!r})")
    if parmi is not None and valeur not in parmi:
        raise ErreurConfiguration(
            f"{ou} : « {cle} » = « {valeur} », valeurs admises : {', '.join(parmi)}"
        )
    return valeur


def _commande(source: dict[str, Any], cle: str, ou: str) -> list[str]:
    """Commande externe déclarée. Contrôle les jetons avant tout appel."""
    valeur = source.get(cle)
    if not isinstance(valeur, list) or not valeur or not all(
        isinstance(m, str) and m for m in valeur
    ):
        raise ErreurConfiguration(
            f"{ou} : « {cle} » doit être une liste non vide de chaînes",
            remede="la commande se déclare sous forme d'arguments, jamais d'une "
                   "ligne à découper : le découpage introduirait une interprétation",
        )
    inconnus = sorted({
        jeton for morceau in valeur for jeton in _JETON.findall(morceau)
        if jeton not in JETONS_ADMIS
    })
    if inconnus:
        raise ErreurConfiguration(
            f"{ou} : « {cle} » comporte des jetons inconnus : {', '.join(inconnus)}",
            remede=f"jetons admis : {', '.join('{' + j + '}' for j in JETONS_ADMIS)}",
        )
    for requis in JETONS_ADMIS:
        if not any("{" + requis + "}" in morceau for morceau in valeur):
            raise ErreurConfiguration(
                f"{ou} : « {cle} » ne comporte pas le jeton {{{requis}}}"
            )
    return list(valeur)


# --------------------------------------------------------------------------
# Structures
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class ControleAutoamarrage:
    actif: bool
    graine: int
    exhaustivite: int
    n_poses: int
    cpu: int
    delai_max_secondes: int
    seuil_alerte_rmsd: float
    commande_vina: str
    commande_obrms: str

    def en_dict(self) -> dict[str, Any]:
        return {
            "actif": self.actif,
            "graine": self.graine,
            "exhaustivite": self.exhaustivite,
            "n_poses": self.n_poses,
            "cpu": self.cpu,
            "seuil_alerte_rmsd_angstroms": self.seuil_alerte_rmsd,
            "commentaire_exhaustivite": (
                "Exhaustivité du contrôle, égale à celle prévue pour l'étape 4. "
                "Un RMSD obtenu à exhaustivité plus élevée n'attesterait pas ce que "
                "fait le montage dans ses conditions réelles d'exécution."
            ),
            "commentaire_reproductibilite": (
                "À graine égale, Vina ne rend un résultat identique qu'à nombre de "
                "fils identique. Graine et cpu sont donc consignés ensemble."
            ),
        }


STATUTS_MARGE = ("provisoire", "reglee")


@dataclass(frozen=True)
class Parametres:
    marge: float
    statut_marge: str
    reglage_journal: str | None
    interpretation_journal: str | None
    balayage_prevu: tuple[float, float]
    atomes_ligand: str
    atomes_site: str
    rayon_site: float
    dimension_max: float
    controle: ControleAutoamarrage
    commande_recepteur: list[str]
    commande_ligand: list[str]

    @property
    def marge_statut_provisoire(self) -> bool:
        return self.statut_marge == "provisoire"

    def en_dict(self) -> dict[str, Any]:
        return {
            "marge_boite_angstroms": self.marge,
            "marge_statut": (
                "provisoire_non_reglee" if self.marge_statut_provisoire
                else "reglee"
            ),
            "marge_reglage_journal": self.reglage_journal,
            "interpretation_passage_journal": self.interpretation_journal,
            "marge_balayage_prevu_angstroms": list(self.balayage_prevu),
            "atomes_ligand_pris_en_compte": self.atomes_ligand,
            "atomes_site_pris_en_compte": self.atomes_site,
            "rayon_residus_site_angstroms": self.rayon_site,
            "dimension_max_angstroms": self.dimension_max,
            "controle_autoamarrage": self.controle.en_dict(),
            "commande_recepteur": self.commande_recepteur,
            "commande_ligand": self.commande_ligand,
        }


@dataclass(frozen=True)
class CibleDeclaree:
    nom: str
    role: str
    source: str
    version: str
    pdb_reference: str
    url_recepteur: str | None
    url_ligand: str | None
    sha256_attendu_recepteur: str | None
    sha256_attendu_ligand: str | None
    composition_attendue: dict[str, int] | None
    corrections: list[dict[str, Any]]
    note: str

    def en_dict(self) -> dict[str, Any]:
        return {
            "cible": self.nom,
            "role": self.role,
            "source": self.source,
            "version": self.version,
            "pdb_reference": self.pdb_reference,
            "url_recepteur": self.url_recepteur,
            "url_ligand_cristallise": self.url_ligand,
            "composition_attendue": self.composition_attendue,
            "n_corrections_declarees": len(self.corrections),
            "note": self.note,
        }


@dataclass(frozen=True)
class Configuration:
    parametres: Parametres
    cibles: dict[str, CibleDeclaree]
    decisions: dict[str, Any]
    chemin: Path = field(default=CHEMIN)

    def cible(self, nom: str) -> CibleDeclaree:
        if nom not in self.cibles:
            raise ErreurConfiguration(
                f"cible « {nom} » non déclarée dans {self.chemin.name}",
                remede=f"cibles déclarées : {', '.join(sorted(self.cibles))}",
            )
        return self.cibles[nom]


# --------------------------------------------------------------------------
# Cibles connues du gel
# --------------------------------------------------------------------------

def cibles_du_gel(gel: dict[str, Any]) -> dict[str, str]:
    """Cibles d'étalonnage, plus la cible de développement. Le gel fait foi.

    Reprise à l'identique de `scripts/00_acquerir_references.py`, qui n'est pas
    importable depuis `src/`. La duplication est assumée et signalée ici : les
    deux versions doivent rester identiques.
    """
    connues = {cle: "etalonnage" for cle in gel.get("cibles", {})}
    developpement = gel.get("discipline_evaluation", {}).get("cible_developpement")
    if developpement:
        connues[developpement] = "developpement"
    return connues


# --------------------------------------------------------------------------
# Chargement
# --------------------------------------------------------------------------

def charger(gel: dict[str, Any], chemin: Path = CHEMIN) -> Configuration:
    if not chemin.is_file():
        raise ErreurConfiguration(
            f"configuration absente : {chemin}",
            remede="l'étape 1 ne devine ni URL ni paramètre ; la configuration "
                   "doit exister et être renseignée",
        )
    try:
        brut = json.loads(chemin.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurConfiguration(f"{chemin.name} illisible : {e}") from e

    if brut.get("schema") != SCHEMA:
        raise ErreurConfiguration(
            f"{chemin.name} : schéma « {brut.get('schema')} », attendu « {SCHEMA} »"
        )

    bloc_parametres = _bloc(brut, "parametres", chemin.name)
    bloc_cibles = _bloc(brut, "cibles", chemin.name)
    decisions = _bloc(brut, "decisions_arretees", chemin.name)

    _refuser_parametres_par_cible(bloc_parametres, bloc_cibles, chemin)

    parametres = _lire_parametres(bloc_parametres, chemin.name)
    cibles = _lire_cibles(bloc_cibles, gel, chemin.name)

    return Configuration(parametres=parametres, cibles=cibles,
                         decisions=decisions, chemin=chemin)


def _cles_reelles(bloc: dict[str, Any]) -> set[str]:
    """Clés signifiantes : celles préfixées d'un souligné sont des commentaires."""
    return {cle for cle in bloc if not cle.startswith("_")}


def _refuser_parametres_par_cible(bloc_parametres: dict[str, Any],
                                  bloc_cibles: dict[str, Any], chemin: Path) -> None:
    """§10.1 : un paramètre ne se règle pas cible par cible.

    Le contrôle porte aussi sur les sous-blocs : `exhaustivite` glissée dans un
    bloc de cible serait un réglage d'amarrage sur cible d'évaluation, au même
    titre que `marge_boite_angstroms`.
    """
    interdites: set[str] = set()
    for cle in _cles_reelles(bloc_parametres):
        interdites.add(cle)
        valeur = bloc_parametres[cle]
        if isinstance(valeur, dict):
            interdites |= _cles_reelles(valeur)

    fautes: dict[str, list[str]] = {}
    for cible, bloc in bloc_cibles.items():
        if not isinstance(bloc, dict):
            raise ErreurConfiguration(f"{chemin.name} : cible « {cible} » non-objet")
        presentes = sorted(_cles_reelles(bloc) & interdites)
        if presentes:
            fautes[cible] = presentes

    if fautes:
        raise ErreurDiscipline(
            "paramètre(s) déclaré(s) cible par cible : "
            + "; ".join(f"{cible} → {', '.join(cles)}" for cible, cles in fautes.items()),
            remede=(
                "le §10.1 réserve tout réglage à la seule cible de développement "
                "esr1. Une valeur par cible est un réglage sur cible d'évaluation, "
                "quelle que soit l'intention. Les paramètres se déclarent une fois, "
                "dans « parametres »."
            ),
            details={"cibles_fautives": fautes},
        )


def _lire_parametres(bloc: dict[str, Any], ou: str) -> Parametres:
    ou_p = f"{ou}/parametres"

    balayage = bloc.get("marge_boite_balayage_prevu_angstroms")
    if (not isinstance(balayage, list) or len(balayage) != 2
            or any(isinstance(v, bool) or not isinstance(v, (int, float))
                   for v in balayage)):
        raise ErreurConfiguration(
            f"{ou_p} : « marge_boite_balayage_prevu_angstroms » doit être "
            "[borne_basse, borne_haute]"
        )
    basse, haute = float(balayage[0]), float(balayage[1])
    if not (0 < basse < haute):
        raise ErreurConfiguration(
            f"{ou_p} : bornes de balayage incohérentes ({basse}, {haute})"
        )

    marge = _nombre(bloc, "marge_boite_angstroms", ou_p, minimum=basse, maximum=haute)
    if not (basse <= marge <= haute):  # défense : _nombre borne déjà, on le redit
        raise ErreurConfiguration(f"{ou_p} : m = {marge} hors de [{basse}, {haute}]")

    statut_marge = _texte(bloc, "marge_boite_statut", ou_p, parmi=STATUTS_MARGE)
    reglage_journal = bloc.get("marge_boite_reglage_journal")
    if reglage_journal is not None and not isinstance(reglage_journal, str):
        raise ErreurConfiguration(
            f"{ou_p} : « marge_boite_reglage_journal » non textuel"
        )
    if statut_marge == "reglee" and not (reglage_journal or "").strip():
        raise ErreurConfiguration(
            f"{ou_p} : m déclarée « reglee » sans renvoi au journal",
            remede=(
                "renseigner « marge_boite_reglage_journal » avec l'entrée de "
                "journal/decisions.md qui justifie la valeur retenue. Déclarer m "
                "réglée sans avoir écrit pourquoi ferait disparaître du manifeste "
                "la seule trace du balayage."
            ),
        )

    bloc_controle = _bloc(bloc, "controle_autoamarrage", ou_p)
    actif = bloc_controle.get("actif")
    if not isinstance(actif, bool):
        raise ErreurConfiguration(f"{ou_p}/controle_autoamarrage : « actif » non booléen")

    bloc_meeko = _bloc(bloc, "meeko", ou_p)

    interpretation = bloc.get("interpretation_passage_journal")
    if interpretation is not None and not isinstance(interpretation, str):
        raise ErreurConfiguration(
            f"{ou_p} : « interpretation_passage_journal » non textuel"
        )

    return Parametres(
        marge=marge,
        statut_marge=statut_marge,
        reglage_journal=reglage_journal,
        interpretation_journal=(interpretation or "").strip() or None,
        balayage_prevu=(basse, haute),
        atomes_ligand=_texte(bloc, "atomes_ligand_pris_en_compte", ou_p,
                             parmi=MODES_ATOMES),
        atomes_site=_texte(bloc, "atomes_site_pris_en_compte", ou_p, parmi=MODES_ATOMES),
        rayon_site=_nombre(bloc, "rayon_residus_site_angstroms", ou_p, minimum=0.1),
        dimension_max=_nombre(bloc, "dimension_max_angstroms", ou_p, minimum=1.0),
        controle=ControleAutoamarrage(
            actif=actif,
            graine=_entier(bloc_controle, "graine", f"{ou_p}/controle_autoamarrage",
                           minimum=0),
            exhaustivite=_entier(bloc_controle, "exhaustivite",
                                 f"{ou_p}/controle_autoamarrage"),
            n_poses=_entier(bloc_controle, "n_poses", f"{ou_p}/controle_autoamarrage"),
            cpu=_entier(bloc_controle, "cpu", f"{ou_p}/controle_autoamarrage"),
            delai_max_secondes=_entier(bloc_controle, "delai_max_secondes",
                                       f"{ou_p}/controle_autoamarrage"),
            seuil_alerte_rmsd=_nombre(bloc_controle, "seuil_alerte_rmsd_angstroms",
                                      f"{ou_p}/controle_autoamarrage", minimum=0.01),
            commande_vina=_texte(bloc_controle, "commande_vina",
                                 f"{ou_p}/controle_autoamarrage"),
            commande_obrms=_texte(bloc_controle, "commande_obrms",
                                  f"{ou_p}/controle_autoamarrage"),
        ),
        commande_recepteur=_commande(bloc_meeko, "commande_recepteur", f"{ou_p}/meeko"),
        commande_ligand=_commande(bloc_meeko, "commande_ligand", f"{ou_p}/meeko"),
    )


def _lire_cibles(bloc: dict[str, Any], gel: dict[str, Any],
                 ou: str) -> dict[str, CibleDeclaree]:
    connues = cibles_du_gel(gel)
    autorisees = tuple(gel.get("jeux", {}).get("sources_autorisees", []))
    cibles: dict[str, CibleDeclaree] = {}

    for nom, declaration in bloc.items():
        ou_c = f"{ou}/cibles/{nom}"
        if nom not in connues:
            raise ErreurConfiguration(
                f"cible « {nom} » déclarée mais inconnue du gel",
                remede="le gel fait foi ; y ajouter la cible avant de la déclarer ici",
            )
        role = _texte(declaration, "role", ou_c)
        if role != connues[nom]:
            raise ErreurConfiguration(
                f"{ou_c} : rôle « {role} » déclaré, « {connues[nom]} » selon le gel",
                remede="le rôle d'une cible se décide au gel, jamais dans une "
                       "configuration d'étape",
            )

        pdb = _texte(declaration, "pdb_reference", ou_c)
        pdb_gel = gel.get("cibles", {}).get(nom, {}).get("pdb")
        if pdb_gel and pdb.lower() != str(pdb_gel).lower():
            raise ErreurConfiguration(
                f"{ou_c} : code PDB « {pdb} » déclaré, « {pdb_gel} » au gel",
                remede="la structure de référence est verrouillée par le gel",
            )

        cibles[nom] = CibleDeclaree(
            nom=nom,
            role=role,
            source=_texte(declaration, "source", ou_c, parmi=autorisees or None),
            version=_texte(declaration, "version", ou_c),
            pdb_reference=pdb,
            url_recepteur=_url(declaration, "url_recepteur", ou_c),
            url_ligand=_url(declaration, "url_ligand_cristallise", ou_c),
            sha256_attendu_recepteur=_empreinte(declaration,
                                                "sha256_attendu_recepteur", ou_c),
            sha256_attendu_ligand=_empreinte(declaration, "sha256_attendu_ligand", ou_c),
            composition_attendue=_composition(declaration, ou_c),
            corrections=_corrections(declaration, ou_c),
            note=declaration.get("note", "") or "",
        )

    manquantes = sorted(set(connues) - set(cibles))
    if manquantes:
        raise ErreurConfiguration(
            f"{ou} : cible(s) du gel non déclarée(s) : {', '.join(manquantes)}",
            remede="déclarer toutes les cibles du gel, quitte à laisser leurs URL "
                   "à null — une cible absente passerait inaperçue",
        )
    return cibles


def _url(declaration: dict[str, Any], cle: str, ou: str) -> str | None:
    """Une URL peut rester nulle ; l'échec se produit alors à l'acquisition."""
    valeur = declaration.get(cle)
    if valeur is None:
        return None
    if not isinstance(valeur, str) or not valeur.startswith(("http://", "https://")):
        raise ErreurConfiguration(f"{ou} : « {cle} » n'est pas une URL ({valeur!r})")
    return valeur


def _empreinte(declaration: dict[str, Any], cle: str, ou: str) -> str | None:
    valeur = declaration.get(cle)
    if valeur is None:
        return None
    if not isinstance(valeur, str) or not re.fullmatch(r"[0-9a-f]{64}", valeur):
        raise ErreurConfiguration(
            f"{ou} : « {cle} » n'est pas une empreinte SHA-256 ({valeur!r})"
        )
    return valeur


def _corrections(declaration: dict[str, Any], ou: str) -> list[dict[str, Any]]:
    """Corrections déclarées pour cette cible.

    Déclarées par cible, et non en paramètre, parce qu'elles nomment des résidus
    d'une structure précise : elles ne règlent rien et ne se transposent pas.
    Le §10.1 n'est pas contourné pour autant — le module de correction refuse
    tout atome situé dans la boîte d'amarrage, donc aucune correction ne peut
    déplacer ce que Vina évalue.
    """
    valeur = declaration.get("corrections")
    if valeur is None:
        return []
    if not isinstance(valeur, list) or not all(isinstance(c, dict) for c in valeur):
        raise ErreurConfiguration(f"{ou} : « corrections » doit être une liste d'objets")
    for correction in valeur:
        if not isinstance(correction.get("type"), str):
            raise ErreurConfiguration(f"{ou} : correction sans « type »")
        if not (correction.get("journal") or "").strip():
            raise ErreurDiscipline(
                f"{ou} : correction « {correction['type']} » sans renvoi au journal",
                remede=(
                    "une modification du récepteur distribué ne se déclare pas sans "
                    "l'entrée de journal/decisions.md qui la justifie. Sans elle, "
                    "l'écart au fichier de DUD-E serait dans les données sans être "
                    "nulle part motivé."
                ),
            )
    return [dict(c) for c in valeur]


def _composition(declaration: dict[str, Any], ou: str) -> dict[str, int] | None:
    valeur = declaration.get("composition_attendue")
    if valeur is None:
        return None
    if not isinstance(valeur, dict):
        raise ErreurConfiguration(f"{ou} : « composition_attendue » non-objet")
    attendue: dict[str, int] = {}
    for cle in ("atomes_lourds", "hydrogenes"):
        attendue[cle] = _entier(valeur, cle, f"{ou}/composition_attendue", minimum=0)
    return attendue
