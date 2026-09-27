# -*- coding: utf-8 -*-
"""Assemblage et écriture du MANIFESTE.json d'une cible préparée.

Le manifeste est ce qui rend la préparation opposable : sans lui, `data/cible/`
contient des fichiers dont on ne sait ni d'où ils viennent, ni ce qui leur a été
fait, ni avec quels paramètres. **Un manifeste qui ne peut pas être écrit est
donc un échec, jamais un avertissement.**

Le code retour retenu dans ce cas est DISCIPLINE, et le choix demande d'être
justifié. Les huit codes sont verrouillés par le gel, au statut « gelé » : en
ajouter un neuvième pour ce cas serait modifier le gel après coup, ce qui est
précisément ce que le gel interdit. Parmi les huit, DISCIPLINE est le seul dont
le sens couvre « passage non consigné » — ce qu'est exactement une préparation
dont le manifeste manque. Sa gravité élevée est ici souhaitable : les fichiers
produits restent sur le disque sans manifeste, et toute étape ultérieure doit
refuser de consommer un dossier de cible qui n'en porte pas.

L'écriture est faite sur un fichier temporaire puis renommée, et relue depuis le
disque avant d'être déclarée faite : un manifeste tronqué à côté des fichiers
qu'il décrit serait pire que pas de manifeste du tout.
"""

from __future__ import annotations

import datetime as dt
import json
import os
from pathlib import Path
from typing import Any, Sequence

from criblage.erreurs import ErreurDiscipline
from criblage.provenance import empreinte_fichier

SCHEMA = "criblage/manifeste-cible/1"
NOM = "MANIFESTE.json"


# --------------------------------------------------------------------------
# Empreintes des fichiers produits
# --------------------------------------------------------------------------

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


# --------------------------------------------------------------------------
# Assemblage
# --------------------------------------------------------------------------

def construire(*, cible: Any, mode: str, date_telechargement: str | None,
               fichiers: dict[str, Any], corrections: dict[str, Any],
               decisions: dict[str, Any],
               parametres: dict[str, Any], normalisation: dict[str, Any],
               composition_normalisation: dict[str, Any],
               conversion: dict[str, Any],
               composition_pdbqt: dict[str, Any],
               boite: dict[str, Any], residus: dict[str, Any],
               controle_autoamarrage: dict[str, Any],
               discipline: dict[str, Any],
               provenance: dict[str, Any]) -> dict[str, Any]:
    """Assemble le manifeste. `site.json` y est fondu, il n'a pas de fichier propre."""
    alertes = rassembler_alertes(controle_autoamarrage, boite, discipline,
                                 corrections)
    return {
        "schema": SCHEMA,
        "etape": "1 — préparation de la cible",
        "cible": cible.nom,
        "role": cible.role,
        "horodatage_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),

        "source": {
            **cible.en_dict(),
            "mode": mode,
            "date_telechargement": date_telechargement,
        },
        "fichiers": fichiers,
        "corrections": {
            **corrections,
            "empreinte_avant_correction": (
                fichiers.get("recepteur_source.pdb", {}).get("sha256")
            ),
            "empreinte_apres_correction": (
                fichiers.get("recepteur_corrige.pdb", {}).get("sha256")
            ),
            "commentaire_empreintes": (
                "Empreintes du fichier distribué et du fichier corrigé, consignées "
                "pour qu'un tiers puisse mesurer l'écart sans refaire le "
                "raisonnement. Identiques à null lorsque aucune correction n'est "
                "appliquée : le récepteur préparé est alors celui de DUD-E."
            ),
        },

        "decisions_appliquees": decisions,
        "parametres": parametres,

        "normalisation": normalisation,
        "composition": composition_normalisation,
        "conversion_pdbqt": conversion,
        "composition_apres_conversion": composition_pdbqt,

        # site.json fondu dans le manifeste : le site de liaison n'a pas de
        # fichier propre, il n'existe que comme description de cette préparation.
        "site": {
            "boite": boite,
            "residus": residus,
            "commentaire": (
                "Ce bloc tient lieu de site.json : le site de liaison n'a pas de "
                "fichier propre. Il ne décrit rien d'autre que cette préparation, "
                "avec ces paramètres, et perd son sens séparé d'elle."
            ),
        },

        "controle_autoamarrage": controle_autoamarrage,
        "discipline": discipline,
        "alertes": alertes,
        "n_alertes": len(alertes),

        "limites_declarees": limites_declarees(parametres, discipline, corrections,
                                               cible.nom),
        "provenance": provenance,
    }


def rassembler_alertes(controle: dict[str, Any], boite: dict[str, Any],
                       discipline: dict[str, Any],
                       corrections: dict[str, Any]) -> list[dict[str, Any]]:
    """Alertes du passage. Aucune n'est bloquante ; toutes sont consignées."""
    alertes: list[dict[str, Any]] = []

    if corrections.get("appliquees"):
        bilan = corrections.get("bilan_atomique", {})
        alertes.append({
            "objet": "recepteur_corrige",
            "message": (
                f"Le récepteur a été corrigé : {corrections['n_atomes_retires']} "
                f"atome(s) retiré(s), {corrections['n_atomes_deplaces']} déplacé(s) "
                f"({bilan.get('ecart_hydrogenes', '?')} H, "
                f"{bilan.get('ecart_atomes_lourds', '?')} atome lourd). Il n'est "
                "plus exactement celui que DUD-E distribue."
            ),
            "bloquant": False,
        })

    if controle.get("alerte"):
        alertes.append({
            "objet": "rmsd_autoamarrage",
            "mesure": controle.get("rmsd_pose_classee_1_angstroms"),
            "seuil": controle.get("seuil_alerte_angstroms"),
            "message": (
                f"RMSD de la pose classée 1 = "
                f"{controle.get('rmsd_pose_classee_1_angstroms')} Å, au-delà du "
                f"seuil de {controle.get('seuil_alerte_angstroms')} Å. Le montage "
                "ne retrouve pas la pose cristalline dans ses conditions "
                "d'exécution."
            ),
            "bloquant": False,
        })
    if controle.get("effectue") is False:
        alertes.append({
            "objet": "controle_autoamarrage_absent",
            "message": controle.get("motif", "contrôle non effectué"),
            "bloquant": False,
        })
    if controle.get("effectue") and not controle.get("symetrie_corrigee"):
        alertes.append({
            "objet": "rmsd_sans_correction_de_symetrie",
            "message": (
                "RMSD apparié par indice, qui surestime l'écart pour les groupes "
                "symétriques. Le repli peut déclencher l'alerte à tort, jamais la "
                f"masquer. Motif : {controle.get('motif_repli_rmsd') or 'non précisé'}."
            ),
            "bloquant": False,
        })
    if boite.get("centroide_confondu_avec_milieu_etendue") is False:
        alertes.append({
            "objet": "marge_asymetrique",
            "mesure": boite.get("marge_effective_minimale"),
            "message": (
                "Le centroïde ne coïncide pas avec le milieu de l'étendue : la "
                f"marge effective descend à {boite.get('marge_effective_minimale')} Å "
                f"sur une face, pour m = {boite.get('marge_m_angstroms')} Å. "
                "Conséquence attendue de la décision « centre = centroïde », "
                "consignée et non corrigée."
            ),
            "bloquant": False,
        })
    if discipline.get("a_trancher"):
        alertes.append({
            "objet": "discipline_a_trancher",
            "message": discipline.get("question", ""),
            "bloquant": False,
        })
    return alertes


def limites_declarees(parametres: dict[str, Any], discipline: dict[str, Any],
                      corrections: dict[str, Any], cible: str) -> list[str]:
    """Ce que cette préparation n'établit pas. Déclaré, non résolu."""
    limites = [
        "Structure DUD-E telle que distribuée : les trous ne sont pas comblés. "
        "Le modèle est incomplet là où la densité l'était.",
        "Protonation de DUD-E conservée. Elle n'a pas été vérifiée pour le pH ni "
        "pour l'état des histidines ; elle est reprise parce que c'est celle sur "
        "laquelle la référence a été mesurée.",
        "La conservation du compte d'atomes établit que rien n'a été perdu ni "
        "inventé. Elle n'établit pas que le typage AutoDock soit correct : ce sont "
        "deux propriétés distinctes, et seule la première est contrôlée ici.",
        "Le contrôle d'auto-amarrage atteste que le montage retrouve la pose d'UN "
        "ligand, celui du cristal. Il ne dit rien du comportement du montage sur "
        "les molécules de la chimiothèque.",
    ]
    if corrections.get("appliquees"):
        bilan = corrections.get("bilan_atomique", {})
        limites.append(
            f"LE RÉCEPTEUR DE « {cible} » N'EST PLUS EXACTEMENT CELUI QUE DUD-E "
            "DISTRIBUE, alors que la référence opposable de cette cible y a été "
            f"mesurée. Écart : {corrections['n_atomes_retires']} atome(s) retiré(s) "
            f"et {corrections['n_atomes_deplaces']} déplacé(s), soit "
            f"{bilan.get('ecart_hydrogenes', '?')} hydrogène(s) et "
            f"{bilan.get('ecart_atomes_lourds', '?')} atome lourd. Le §12.7 — "
            "l'incertitude de préparation, que le bootstrap ne couvre pas — s'en "
            "trouve AGGRAVÉ POUR CETTE CIBLE SEULE, et de façon non quantifiée : "
            "rien n'établit que la valeur de référence aurait été la même sur le "
            "fichier corrigé. Aucun atome corrigé n'est dans la boîte d'amarrage, "
            "ce qui borne l'effet sans l'annuler : les empreintes d'avant et "
            "d'après sont consignées pour qu'un tiers mesure l'écart lui-même."
        )
    if parametres.get("marge_statut") == "provisoire_non_reglee":
        limites.append(
            f"m = {parametres.get('marge_boite_angstroms')} Å est une valeur "
            "provisoire, appuyée par aucune mesure. Le balayage prévu "
            f"({parametres.get('marge_balayage_prevu_angstroms')} Å) n'a pas eu "
            "lieu. Toute boîte produite ici est à refaire une fois m réglé."
        )
    if discipline.get("a_trancher"):
        limites.append(
            "La portée de « tout passage » du gel sur cible d'étalonnage n'est pas "
            "tranchée au journal. Voir le bloc « discipline »."
        )
    return limites


# --------------------------------------------------------------------------
# Écriture
# --------------------------------------------------------------------------

def ecrire(dossier: str | Path, manifeste: dict[str, Any]) -> Path:
    """Écrit le manifeste, puis le relit pour vérifier qu'il est exploitable.

    Toute impossibilité — dossier non inscriptible, disque plein, contenu non
    sérialisable, relecture divergente — sort en code DISCIPLINE. La préparation
    a pu réussir ; non consignée, elle ne vaut rien.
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
                f"les fichiers préparés sont sur le disque dans {dossier} sans "
                "manifeste qui les décrive. Ils ne sont pas exploitables en "
                "l'état : les supprimer, ou relancer une fois la cause levée. "
                "Toute étape ultérieure doit refuser un dossier de cible sans "
                "manifeste."
            ),
            details={"dossier": str(dossier), "erreur": str(e)},
        ) from e

    try:
        relu = json.loads(destination.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise ErreurDiscipline(
            f"manifeste écrit mais illisible à la relecture : {e}",
            remede="écriture tronquée ; le dossier de cible est à considérer "
                   "comme non préparé",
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
