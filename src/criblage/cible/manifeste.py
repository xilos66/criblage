# -*- coding: utf-8 -*-
"""Assemblage du MANIFESTE.json d'une cible préparée.

L'écriture elle-même est dans `criblage.manifeste`, partagée avec les autres
étapes : le refus en code DISCIPLINE lorsque le manifeste ne peut pas être
écrit y est justifié. Ce module ne fait qu'assembler ce qui est propre à
l'étape 1 — décisions appliquées, corrections, boîte, site, contrôle
d'auto-amarrage, limites déclarées.
"""

from __future__ import annotations

import datetime as dt
from typing import Any

from criblage.manifeste import NOM, ecrire, empreintes  # noqa: F401 - réexportés

SCHEMA = "criblage/manifeste-cible/1"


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


