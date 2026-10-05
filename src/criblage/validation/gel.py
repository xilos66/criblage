# -*- coding: utf-8 -*-
"""Les contrôles du §0 du protocole. **C'est la dette que le §0.4 attendait.**

Le §0 prescrit quatre contrôles à `scripts/07_valider.py`, et aucun n'avait de
code : `07_valider.py` n'existait pas. *Une empreinte que personne ne recalcule
ne protège que par convention.*

1. **Empreinte du gel** recalculée et comparée à celle inscrite au document ;
2. **refus sur cible d'étalonnage** tant que `statut != "gele"` ;
3. **aucun résultat partiel silencieux** — porté par `verdict.py`, qui valide le
   schéma de sortie contre le gel et refuse d'écrire un verdict incomplet ;
4. **empreinte du document** recalculée et comparée à `07_validation.sha256`.

**Un cinquième contrôle est ajouté ici, et il n'est pas au protocole.** Le
2026-10-04, le §13 du document a été trouvé affirmant un statut `provisoire` que
le gel avait quitté le 2026-09-25 — neuf jours durant, dans le document qui fait
foi. Les quatre contrôles ci-dessus ne l'auraient pas vu : ils vérifient que les
fichiers n'ont pas changé, non qu'ils **disent la même chose**. Les empreintes
protègent contre une modification non déclarée, pas contre une incohérence
introduite dans un commit régulier.

`controler_coherence_document_gel()` compare donc l'en-tête du document au gel —
statut, version du gel, empreinte inscrite — et refuse en cas d'écart. Il ne lit
que le tableau d'en-tête : une incohérence dans la prose n'est pas détectable par
du code, et prétendre le contraire donnerait un contrôle décoratif.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

from criblage.erreurs import (
    ErreurConformite,
    ErreurConfiguration,
    ErreurIntegrite,
    GelProvisoire,
)

RACINE = Path(__file__).resolve().parent.parent.parent.parent
PROTOCOLES = RACINE / "protocoles"
DOCUMENT = PROTOCOLES / "07_validation.md"
GEL = PROTOCOLES / "07_validation.gel.json"
EMPREINTE_DOCUMENT = PROTOCOLES / "07_validation.sha256"

STATUT_REQUIS = "gele"
ROLES_SOUMIS_AU_GEL = ("etalonnage",)


def _nom_lisible(chemin: Path) -> str:
    """Chemin relatif au dépôt s'il y est, absolu sinon.

    `relative_to` lève `ValueError` hors du dépôt, et ce code s'exécute dans le
    chemin de REFUS — celui qui est toujours le moins éprouvé. Une exception
    levée là aurait transformé un refus en code 4 INTEGRITE en un code 1
    ERREUR_INATTENDUE : le script serait sorti non nul, donc sans échec
    silencieux, mais avec le mauvais motif. Trouvé le 2026-10-05 en mettant les
    contrôles du §0 en échec délibérément, dès le deuxième essai.
    """
    try:
        return str(chemin.relative_to(RACINE))
    except ValueError:
        return str(chemin)


def empreinte(chemin: Path) -> str:
    """SHA-256 d'un fichier, en hexadécimal."""
    if not chemin.is_file():
        raise ErreurConfiguration(
            f"fichier absent : {chemin}",
            remede="le §0 exige que le protocole et son gel soient présents",
        )
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def _entete(texte: str) -> dict[str, str]:
    """Lit le tableau d'en-tête du document. Seul le tableau, pas la prose.

    Format attendu, tel que le document le porte :
        | Version | 0.13.1 |
        | Statut | **gelé** le 2026-09-25 |
        | Gel — version | 0.9.0 |
        | Gel — SHA-256 | `3b8f...` |

    La lecture s'arrête au premier séparateur « --- » : au-delà, « provisoire »
    apparaît légitimement dans la prose du §13, qui raconte la correction.
    """
    tete = texte.split("\n---", 1)[0]
    champs: dict[str, str] = {}
    for ligne in tete.split("\n"):
        trouve = re.match(r"^\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*$", ligne)
        if trouve:
            champs[trouve.group(1).strip()] = trouve.group(2).strip()
    return champs


def charger_gel_verifie() -> dict[str, Any]:
    """Charge le gel après avoir passé les contrôles 1, 4 et 5 du §0.

    Rend le gel et le relevé des contrôles. Ne vérifie PAS le statut : celui-ci
    dépend du rôle de la cible traitée, et c'est `exiger_statut_gele()` qui
    s'en charge, cible par cible.
    """
    try:
        gel = json.loads(GEL.read_text(encoding="utf-8"))
    except FileNotFoundError as e:
        raise ErreurConfiguration(f"gel absent : {GEL}") from e
    except json.JSONDecodeError as e:
        raise ErreurConfiguration(f"gel illisible : {e}") from e

    texte = DOCUMENT.read_text(encoding="utf-8")
    entete = _entete(texte)

    # --- §0.1 : empreinte du gel, inscrite au document -------------------
    inscrite = (entete.get("Gel — SHA-256") or "").strip("`")
    calculee = empreinte(GEL)
    if not inscrite:
        raise ErreurConformite(
            "le document ne porte pas d'empreinte du gel dans son en-tête",
            remede="le §0.1 exige que l'empreinte du gel soit inscrite au document",
        )
    if inscrite != calculee:
        raise ErreurIntegrite(
            "empreinte du gel non conforme à celle inscrite au protocole",
            remede=(
                "le gel a été modifié sans que le document suive, ou "
                "l'inverse. Le §0 exige la mise à jour dans le MÊME commit, et "
                "une entrée de journal datée. Ce refus ne se contourne pas : "
                "un gel dont l'empreinte a bougé n'est plus celui qui a été gelé."
            ),
            details={"inscrite_au_document": inscrite, "calculee": calculee},
        )

    # --- §0.4 : empreinte du document ------------------------------------
    attendue = EMPREINTE_DOCUMENT.read_text(encoding="utf-8").split()[0]
    reelle = empreinte(DOCUMENT)
    if attendue != reelle:
        raise ErreurIntegrite(
            "empreinte du protocole non conforme à 07_validation.sha256",
            remede=(
                "le document a été modifié sans mise à jour de son empreinte. "
                "Le §0 l'exige dans le même commit, avec incrément de version "
                "et entrée de journal datée."
            ),
            details={"attendue": attendue, "calculee": reelle,
                     "fichier_d_empreinte": _nom_lisible(EMPREINTE_DOCUMENT)},
        )

    coherence = controler_coherence_document_gel(gel, entete)

    return {
        "gel": gel,
        "controles_du_paragraphe_0": {
            "1_empreinte_du_gel": {"inscrite": inscrite, "calculee": calculee,
                                   "concorde": True},
            "4_empreinte_du_document": {"attendue": attendue, "calculee": reelle,
                                        "concorde": True},
            "5_coherence_document_gel": coherence,
            "2_statut": "vérifié par cible, voir exiger_statut_gele()",
            "3_pas_de_resultat_partiel": (
                "porté par verdict.py : le schéma de sortie est validé contre "
                "sorties.champs du gel, et un champ non calculable refuse en "
                "CONFORMITE sans écrire de verdict"
            ),
        },
        "version_protocole": entete.get("Version"),
        "statut_gel": gel.get("statut"),
    }


def controler_coherence_document_gel(gel: dict[str, Any],
                                     entete: dict[str, str]) -> dict[str, Any]:
    """Refuse si l'en-tête du document et le gel se contredisent.

    **Contrôle ajouté le 2026-10-05, absent du protocole.** Motif : le §13 a
    affirmé neuf jours un statut que le gel avait quitté. Aucun des quatre
    contrôles du §0 ne pouvait le voir, parce qu'ils vérifient l'immuabilité des
    fichiers et non leur accord.

    Ce qui est comparé est volontairement restreint à ce qu'un code peut
    comparer sans deviner : la version du gel et son statut, tels que le tableau
    d'en-tête les porte. La prose n'est pas analysée — un contrôle qui
    prétendrait le faire serait décoratif, et *un contrôle décoratif vaut moins
    qu'un contrôle absent*.
    """
    ecarts: list[dict[str, Any]] = []

    version_gel_document = entete.get("Gel — version")
    version_gel_reelle = str(gel.get("version", ""))
    if version_gel_document and version_gel_document != version_gel_reelle:
        ecarts.append({"champ": "version du gel",
                       "document": version_gel_document,
                       "gel": version_gel_reelle})

    # Le statut du document est en prose dans sa cellule — « **gelé** le
    # 2026-09-25 ». On n'en extrait qu'un fait binaire : la cellule dit-elle
    # « gelé » ou « provisoire » ? Les deux à la fois, ou aucun des deux, est
    # aussi un écart.
    cellule = (entete.get("Statut") or "").lower()
    dit_gele = "gel" in cellule and "provisoire" not in cellule
    dit_provisoire = "provisoire" in cellule
    statut_reel = gel.get("statut")

    if dit_gele and dit_provisoire:
        ecarts.append({"champ": "statut", "document": entete.get("Statut"),
                       "gel": statut_reel,
                       "motif": "la cellule dit les deux à la fois"})
    elif statut_reel == STATUT_REQUIS and not dit_gele:
        ecarts.append({"champ": "statut", "document": entete.get("Statut"),
                       "gel": statut_reel,
                       "motif": "le gel est gelé, le document ne le dit pas"})
    elif statut_reel != STATUT_REQUIS and dit_gele:
        ecarts.append({"champ": "statut", "document": entete.get("Statut"),
                       "gel": statut_reel,
                       "motif": "le document dit gelé, le gel ne l'est pas"})

    if ecarts:
        raise ErreurConformite(
            f"le protocole et son gel se contredisent sur {len(ecarts)} point(s)",
            remede=(
                "le document est celui qui fait foi et son empreinte est "
                "vérifiée ; un lecteur qui s'y fierait serait trompé. Corriger "
                "le document, incrémenter sa version, consigner au journal et "
                "mettre à jour 07_validation.sha256 dans le même commit. "
                "Précédent : le §13, du 2026-09-25 au 2026-10-04."
            ),
            details={"ecarts": ecarts},
        )
    return {
        "compare": ["version du gel", "statut"],
        "non_compare": (
            "la prose du document. Un code ne peut pas la vérifier, et "
            "prétendre le contraire donnerait un contrôle décoratif."
        ),
        "concorde": True,
        "ajoute_le": "2026-10-05",
        "motif": (
            "le §13 a affirmé du 2026-09-25 au 2026-10-04 un statut provisoire "
            "que le gel avait quitté. Les quatre contrôles du §0 vérifient que "
            "les fichiers n'ont pas changé, non qu'ils disent la même chose."
        ),
    }


def exiger_statut_gele(gel: dict[str, Any], cible: str, role: str) -> dict[str, Any]:
    """§0.2 : refuse sur cible d'étalonnage tant que le gel n'est pas `gele`.

    Code retour 6, `GEL_PROVISOIRE`. Le refus ne porte que sur les cibles
    d'étalonnage : la cible de développement est précisément celle sur laquelle
    on travaille avant le gel, et l'y interdire rendrait le gel impossible à
    atteindre.
    """
    statut = gel.get("statut")
    if role in ROLES_SOUMIS_AU_GEL and statut != STATUT_REQUIS:
        raise GelProvisoire(
            f"{cible} : cible d'étalonnage et gel au statut « {statut} »",
            remede=(
                "le passage à « gele » est une décision distincte, à consigner "
                "au journal des décisions avec sa date. Tant qu'elle n'est pas "
                "prise, aucun passage sur cible d'étalonnage n'est autorisé."
            ),
            details={"cible": cible, "role": role, "statut": statut,
                     "statut_requis": STATUT_REQUIS},
        )
    return {"cible": cible, "role": role, "statut": statut,
            "soumise_au_gel": role in ROLES_SOUMIS_AU_GEL,
            "autorisee": True}
