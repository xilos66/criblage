# -*- coding: utf-8 -*-
"""Assemblage du MANIFESTE.json d'un jeu de ligands préparé.

L'écriture est dans `criblage.manifeste`, partagée avec l'étape 1.

Le contrôle propre à cette étape est la **conservation des molécules**, pendant
de la conservation des atomes de l'étape 1 : `lues = préparées + échecs`, sans
quoi une molécule aurait disparu sans être comptée et le dénominateur des
métriques serait faux. Le contrôle est exercé par `controler_conservation`, qui
refuse en code CONFORMITE, et il se double d'une confrontation aux effectifs
que l'étape 0 a consignés pour la même cible.
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Sequence

from criblage.erreurs import ErreurConformite
from criblage.manifeste import NOM, ecrire, empreintes  # noqa: F401 - réexportés

SCHEMA = "criblage/manifeste-ligands/1"


def controler_conservation(n_lues: dict[str, int], preparees: Sequence[Any],
                           echecs: Sequence[Any],
                           effectifs_reference: dict[str, int] | None
                           ) -> dict[str, Any]:
    """Refuse toute molécule disparue sans être comptée.

    Deux confrontations, de portées différentes : `lues = préparées + échecs`,
    qui vaut toujours ; et les effectifs lus contre ceux que l'étape 0 a
    consignés, qui vaut lorsque le jeu complet est traité.
    """
    par_classe: dict[str, dict[str, int]] = {}
    for classe in sorted(n_lues):
        p = sum(1 for x in preparees if x.molecule.classe == classe)
        e = sum(1 for x in echecs if x.molecule.classe == classe)
        if p + e != n_lues[classe]:
            raise ErreurConformite(
                f"molécules non conservées pour la classe « {classe} » : "
                f"{n_lues[classe]} lue(s), {p} préparée(s) et {e} en échec",
                remede=(
                    "une molécule a disparu sans être comptée. Le §5 interdit "
                    "d'exclure un échec : il doit être consigné et porté aux "
                    "effectifs, faute de quoi le dénominateur des métriques est faux."
                ),
            )
        par_classe[classe] = {
            "lues": n_lues[classe], "preparees": p, "echecs": e,
            "taux_echec": round(e / n_lues[classe], 5) if n_lues[classe] else None,
        }

    releve: dict[str, Any] = {
        "par_classe": par_classe,
        "n_lues": sum(n_lues.values()),
        "n_preparees": len(preparees),
        "n_echecs": len(echecs),
        "conservees": True,
        "exclusion_echecs": "interdite (§5) ; les échecs comptent aux effectifs",
    }

    if effectifs_reference:
        ecarts = {
            classe: n_lues.get(classe, 0) - attendu
            for classe, attendu in effectifs_reference.items()
        }
        releve["effectifs_etape_0"] = effectifs_reference
        releve["ecarts_a_l_etape_0"] = ecarts
        if any(ecarts.values()):
            raise ErreurConformite(
                "effectifs divergents de ceux consignés à l'étape 0 : "
                + ", ".join(f"{c} {e:+d}" for c, e in ecarts.items() if e),
                remede=(
                    "le jeu lu n'est pas celui que l'acquisition a consigné. "
                    "Le §2 pose une tolérance nulle sur les effectifs."
                ),
                details={"lues": n_lues, "etape_0": effectifs_reference},
            )
        releve["concordent_avec_l_etape_0"] = True

    return releve


def ecart_taux_echec(conservation: dict[str, Any],
                     seuil_points: float) -> dict[str, Any]:
    """Écart de taux d'échec entre actifs et leurres, en points de pourcentage.

    Le gel pose ce seuil pour les échecs d'amarrage
    (`seuil_alerte_ecart_echec_actifs_leurres_points`). Le même raisonnement
    vaut ici : un échec d'engendrement qui frapperait une classe plus que
    l'autre biaiserait le classement sans qu'aucune métrique ne le montre.
    """
    par_classe = conservation["par_classe"]
    taux = {c: (b["taux_echec"] or 0.0) * 100 for c, b in par_classe.items()}
    ecart = abs(taux.get("actif", 0.0) - taux.get("leurre", 0.0))
    return {
        "taux_echec_pourcent": {c: round(v, 3) for c, v in taux.items()},
        "ecart_points": round(ecart, 3),
        "seuil_alerte_points": seuil_points,
        "alerte": ecart > seuil_points,
        "origine_seuil": "gel, traitement.seuil_alerte_ecart_echec_actifs_leurres_points",
    }


def construire(*, cible: str, role: str, jeu: str, fichiers: dict[str, Any],
               decisions: dict[str, Any], parametres: dict[str, Any],
               source: dict[str, Any], etats_et_parents: dict[str, Any],
               conservation: dict[str, Any],
               asymetrie: dict[str, Any], optimisation: dict[str, Any],
               conversion: dict[str, Any], sous_echantillon: dict[str, Any],
               echecs: Sequence[dict[str, Any]],
               provenance: dict[str, Any]) -> dict[str, Any]:
    alertes = rassembler_alertes(conservation, asymetrie, optimisation,
                                 sous_echantillon)
    return {
        "schema": SCHEMA,
        "etape": "2 — préparation des ligands",
        "cible": cible,
        "role": role,
        "jeu": jeu,
        "horodatage_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),

        "source": source,
        "fichiers": fichiers,

        "decisions_appliquees": decisions,
        "parametres": parametres,

        "etats_et_parents": {
            **etats_et_parents,
            "question_ouverte": (
                "Le gel pose unite_analyse = molecule_parente avec agregation "
                "= max, et denominateur_metriques = effectifs_bruts. Les deux "
                "ne s'appliquent pas littéralement ensemble : agréger les états "
                "par parente réduit le compte, calculer sur les effectifs bruts "
                "ne le réduit pas. La question relève de l'étape 7 et n'est pas "
                "tranchée ici. Les deux clés sont conservées par molécule — "
                "identifiant de parente et nom de fichier, plus le squelette "
                "InChIKey — de sorte qu'aucune lecture n'est fermée. Voir "
                "journal/decisions.md, 2026-09-28."
            ),
        },
        "conservation_des_molecules": conservation,
        "asymetrie_des_echecs": asymetrie,
        "optimisation": optimisation,
        "conversion_pdbqt": conversion,
        "sous_echantillon": sous_echantillon,

        "echecs": list(echecs),
        "n_echecs": len(echecs),

        "alertes": alertes,
        "n_alertes": len(alertes),
        "limites_declarees": limites_declarees(sous_echantillon),
        "provenance": provenance,
    }


def rassembler_alertes(conservation: dict[str, Any], asymetrie: dict[str, Any],
                       optimisation: dict[str, Any],
                       sous_echantillon: dict[str, Any]) -> list[dict[str, Any]]:
    """Alertes du passage. Aucune n'est bloquante ; toutes sont consignées."""
    alertes: list[dict[str, Any]] = []

    if conservation["n_echecs"]:
        alertes.append({
            "objet": "echecs_engendrement",
            "mesure": conservation["n_echecs"],
            "message": (
                f"{conservation['n_echecs']} molécule(s) sans conformère. Elles "
                "sont consignées et comptent aux effectifs ; elles ne sont pas "
                "exclues (§5)."
            ),
            "bloquant": False,
        })
    if asymetrie.get("alerte"):
        alertes.append({
            "objet": "asymetrie_des_echecs",
            "mesure": asymetrie["ecart_points"],
            "message": (
                f"Le taux d'échec diffère de {asymetrie['ecart_points']} points "
                f"entre actifs et leurres, au-delà du seuil de "
                f"{asymetrie['seuil_alerte_points']} points. Un échec qui frappe "
                "une classe plus que l'autre biaise le classement sans qu'aucune "
                "métrique ne le montre."
            ),
            "bloquant": False,
        })
    if optimisation.get("n_non_optimisees"):
        statuts = optimisation.get("par_statut", {})
        brutes = optimisation.get("n_geometrie_etkdg_brute", 0)
        alertes.append({
            "objet": "molecules_non_optimisees",
            "mesure": optimisation["n_non_optimisees"],
            "message": (
                f"{statuts.get('non_convergee', 0)} molécule(s) optimisée(s) sur "
                f"{optimisation.get('max_iterations')} itérations sans atteindre la "
                f"convergence, et {brutes} laissée(s) en géométrie ETKDG brute faute "
                "de paramètres de champ de force. Les deux cas ne se confondent "
                "pas : dans le premier la géométrie a été minimisée, dans le second "
                "non. Politique déclarée en configuration, non repli silencieux."
            ),
            "bloquant": False,
        })
    if sous_echantillon.get("tous_les_leurres_retenus"):
        alertes.append({
            "objet": "sous_echantillon_incomplet",
            "message": sous_echantillon.get("avertissement_complet", ""),
            "bloquant": False,
        })
    return alertes


def limites_declarees(sous_echantillon: dict[str, Any]) -> list[str]:
    """Ce que cette préparation n'établit pas. Déclaré, non résolu."""
    limites = [
        "Un conformère unique par molécule. Le §12.7 pose que le bootstrap ne "
        "couvre pas l'incertitude de préparation, et la génération de conformères "
        "en relève. La graine est figée pour que le résultat soit reproductible, "
        "non pour que l'effet du choix soit quantifié : mesurer la variabilité "
        "conformère-à-conformère exigerait un second jeu complet de conformères, "
        "c'est-à-dire ce que le conformère unique écarte.",
        "Le conformère unique pénalise les actifs plus que les leurres sur les "
        "cycles saturés non échantillonnés (journal, 2026-09-26 : 41,8 % des "
        "actifs d'esr1 contre 24,9 % des leurres). Le biais est CONSERVATEUR — il "
        "déprime l'AUC et ne peut pas fabriquer une fausse réussite — mais il est "
        "consigné pour qu'un échec puisse être lu en le sachant.",
        "Les clés d'identité sont calculées et consignées, aucune molécule n'est "
        "dédupliquée : le gel fixe le dénominateur des métriques aux effectifs "
        "bruts. La déduplication ne se fait donc pas ici, et son effet sur les "
        "métriques est rapporté séparément au verdict.",
        "DUD-E distribue plusieurs états d'ionisation et plusieurs "
        "stéréoisomères sous un même identifiant. Aucun n'est écarté, et "
        "aucune agrégation n'est faite ici : la manière de les réduire à une "
        "molécule parente reste une question ouverte du gel, à trancher avant "
        "tout calcul d'AUC (journal, 2026-09-28).",
        "L'état d'ionisation est celui que DUD-E distribue. Il n'a pas été "
        "vérifié pour le pH ; il est repris parce que c'est celui sur lequel la "
        "référence a été mesurée.",
    ]
    if sous_echantillon.get("applique"):
        limites.append(
            f"Jeu réduit à un sous-échantillon "
            f"{sous_echantillon['ratio_leurres_par_actif_vise']}:1 "
            f"({sous_echantillon['n_total']} molécules). Il sert au diagnostic du "
            "§8 et au réglage de m, JAMAIS à produire une AUC opposable : le "
            "verdict se calcule sur les effectifs bruts du jeu complet."
        )
    return limites
