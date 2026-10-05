# -*- coding: utf-8 -*-
"""§10 du protocole : la discipline d'évaluation, et le registre qui la tient.

Le §10 est, dit le protocole, « la partie du protocole la plus facile à
contourner sans s'en apercevoir, donc la plus explicitement contrainte ». Ce
module porte les deux clauses que du code peut tenir :

- **§10.6** : refuser si la configuration a changé depuis le passage précédent
  **sans entrée de registre correspondante** ;
- **§10.4 et §10.5** : marquer `post_hoc` tout passage qui n'est pas le premier,
  et interdire qu'un résultat post-hoc vaille verdict de réussite.

Les clauses §10.1 à §10.3 ne sont pas tenables par du code : elles portent sur
l'intention de qui règle un paramètre, non sur un état vérifiable. Elles restent
des règles écrites, et ce module ne prétend pas les appliquer.

## Pourquoi un registre JSON à côté du registre Markdown

`journal/evaluations.md` est le registre humain, et il le reste. Mais faire
reposer un **refus** sur l'analyse d'un fichier Markdown serait fragile au point
d'être décoratif, et *un contrôle décoratif vaut moins qu'un contrôle absent* :
il donne l'impression d'une protection là où il n'y en a pas.

`journal/evaluations.json` fait donc foi **pour le code**, et lui seul. Les deux
sont confrontés à chaque passage, et une divergence produit une **alerte**, non
un refus — refuser sur une divergence de prose reviendrait à reconduire le
défaut qu'on vient d'éviter.

## Le refus, et pourquoi il ne peut pas s'auto-satisfaire

L'entrée de registre qui autorise un nouveau passage **n'est pas écrite par le
script qui en bénéficie**. Si elle l'était, la contrainte serait nulle : il
suffirait de relancer pour que l'autorisation apparaisse. Elle doit préexister,
portant les empreintes exactes du passage à venir et son motif.

Le premier passage sur une cible échappe à cette exigence — le §10.3 le prévoit —
et c'est le seul qui y échappe.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from criblage.erreurs import ErreurConformite, ErreurDiscipline
from criblage.provenance import chemin_lisible

RACINE = Path(__file__).resolve().parent.parent.parent.parent
REGISTRE_JSON = RACINE / "journal" / "evaluations.json"
REGISTRE_MARKDOWN = RACINE / "journal" / "evaluations.md"
SCHEMA = "criblage/registre-evaluations/2"

# Ce qui constitue « les paramètres des étapes 1 à 6 figés et empreintés »
# (§10.2). Le périmètre est déclaré ici et non deviné : un périmètre implicite
# se réduirait silencieusement au fil des refactorisations.
PERIMETRE_EMPREINTE = {
    "configurations": ("config/*.json",),
    "code_etapes": ("scripts/0[1-6]_*.py",),
    "code_modules": ("src/criblage/**/*.py",),
    "gel": ("protocoles/07_validation.gel.json",),
    "protocole": ("protocoles/07_validation.md",),
}

NATURES = ("verdict", "diagnostic")


def _sha256(chemin: Path) -> str:
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def empreintes_du_pipeline() -> dict[str, Any]:
    """Empreintes de tout ce dont un résultat dépend, par groupe déclaré.

    Rend une empreinte par fichier **et** une empreinte agrégée par groupe. La
    seconde sert aux comparaisons ; la première sert à dire *lequel* a changé,
    sans quoi un refus serait exact et inutilisable.
    """
    groupes: dict[str, Any] = {}
    for groupe, motifs in PERIMETRE_EMPREINTE.items():
        fichiers: dict[str, str] = {}
        for motif in motifs:
            for chemin in sorted(RACINE.glob(motif)):
                if chemin.is_file() and "__pycache__" not in chemin.parts:
                    fichiers[chemin_lisible(chemin)] = _sha256(chemin)
        condense = hashlib.sha256(
            "\n".join(f"{n}:{e}" for n, e in sorted(fichiers.items()))
            .encode("utf-8")).hexdigest()
        groupes[groupe] = {"par_fichier": fichiers, "agregee": condense,
                           "n_fichiers": len(fichiers)}

    globale = hashlib.sha256(
        "\n".join(f"{g}:{b['agregee']}" for g, b in sorted(groupes.items()))
        .encode("utf-8")).hexdigest()
    return {"groupes": groupes, "globale": globale,
            "perimetre": {k: list(v) for k, v in PERIMETRE_EMPREINTE.items()}}


# --------------------------------------------------------------------------
# Le registre
# --------------------------------------------------------------------------

def charger_registre() -> dict[str, Any]:
    """Charge le registre JSON. Son absence n'est pas une erreur : aucun passage."""
    if not REGISTRE_JSON.is_file():
        return {"schema": SCHEMA, "entrees": [], "declarations": []}
    try:
        registre = json.loads(REGISTRE_JSON.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurConformite(
            f"registre d'évaluations illisible : {e}",
            remede=(
                "journal/evaluations.json fait foi pour le code. Illisible, il "
                "ne peut ni autoriser ni refuser, et le §10.6 n'est plus tenu."
            ),
        ) from e
    if registre.get("schema") != SCHEMA:
        raise ErreurConformite(
            f"registre au schéma « {registre.get('schema')} », attendu « {SCHEMA} »",
            remede=(
                "le schéma des relevés est versionné et vérifié : vérifier la "
                "présence d'une clé ne suffit pas, la forme change dès qu'une "
                "décision change"
            ),
        )
    registre.setdefault("entrees", [])
    registre.setdefault("declarations", [])
    return registre


def _ecrire_registre(registre: dict[str, Any]) -> None:
    REGISTRE_JSON.parent.mkdir(parents=True, exist_ok=True)
    REGISTRE_JSON.write_text(
        json.dumps(registre, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def declarer_passage(cible: str, nature: str, motif: str,
                     empreintes: dict[str, Any] | None = None) -> dict[str, Any]:
    """Inscrit la DÉCLARATION d'un passage à venir. À faire AVANT de le lancer.

    C'est la pièce qui rend le §10.6 contraignant. Elle n'est jamais appelée par
    `07_valider.py` lui-même : un script qui écrirait sa propre autorisation ne
    serait pas contraint. Elle s'appelle depuis `scripts/declarer_evaluation.py`,
    délibérément, avec un motif écrit à la main.
    """
    if nature not in NATURES:
        raise ErreurConformite(
            f"nature « {nature} » inconnue ; attendu l'une de {NATURES}")
    if not motif or len(motif.strip()) < 20:
        raise ErreurConformite(
            "motif de passage trop court",
            remede=(
                "le §10.4 exige un motif. Un motif de trois mots ne permet pas "
                "de contester la décision plus tard, ce qui est sa seule raison "
                "d'être."
            ),
        )
    empreintes = empreintes or empreintes_du_pipeline()
    registre = charger_registre()
    declaration = {
        "horodatage_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "cible": cible, "nature": nature, "motif": motif.strip(),
        "empreinte_globale": empreintes["globale"],
        "empreintes_par_groupe": {g: b["agregee"]
                                  for g, b in empreintes["groupes"].items()},
        "consommee": False,
    }
    registre["declarations"].append(declaration)
    _ecrire_registre(registre)
    return declaration


def verifier(cible: str, role: str, nature: str,
             empreintes: dict[str, Any]) -> dict[str, Any]:
    """§10.6 : autorise ou refuse, et dit si le passage est post-hoc.

    Trois cas, et un seul refuse :

    1. **cible de développement** — aucune contrainte du §10.6, qui ne porte que
       sur les cibles d'étalonnage. `esr1` est précisément la cible sur laquelle
       on règle ;
    2. **premier passage sur la cible** — autorisé, non post-hoc (§10.3) ;
    3. **passage ultérieur** — autorisé seulement si une **déclaration non
       consommée** porte les empreintes exactes de ce passage. Sinon, refus en
       code 7 `DISCIPLINE`. Et dans tous les cas, `post_hoc = true` (§10.4),
       ce qui lui interdit de valoir réussite (§10.5).
    """
    registre = charger_registre()
    anterieurs = [e for e in registre["entrees"]
                  if e.get("cible") == cible and e.get("nature") == "verdict"]

    if role != "etalonnage":
        return {"autorise": True, "post_hoc": False,
                "motif_autorisation": (
                    "cible de développement : le §10.6 ne porte que sur les "
                    "cibles d'étalonnage, et le §10.1 réserve tout réglage à "
                    "celle-ci"),
                "n_passages_anterieurs": len(anterieurs),
                "empreinte_globale": empreintes["globale"]}

    if not anterieurs and nature == "verdict":
        return {"autorise": True, "post_hoc": False,
                "motif_autorisation": (
                    "premier passage sur cette cible d'étalonnage, prévu par le "
                    "§10.3"),
                "n_passages_anterieurs": 0,
                "empreinte_globale": empreintes["globale"]}

    declarations = [d for d in registre["declarations"]
                    if d.get("cible") == cible
                    and d.get("nature") == nature
                    and not d.get("consommee")
                    and d.get("empreinte_globale") == empreintes["globale"]]

    if not declarations:
        dernier = anterieurs[-1] if anterieurs else None
        changes = _groupes_changes(dernier, empreintes) if dernier else None
        raise ErreurDiscipline(
            f"{cible} : passage non déclaré au registre",
            remede=(
                "le §10.6 exige une entrée de registre correspondante avant tout "
                "nouveau passage sur une cible d'étalonnage. Déclarer le passage "
                "avec son motif : python scripts/declarer_evaluation.py --cible "
                f"{cible} --nature {nature} --motif « ... ». La déclaration doit "
                "précéder le passage : un script qui écrirait sa propre "
                "autorisation ne serait pas contraint."
            ),
            details={
                "cible": cible, "nature": nature,
                "n_passages_anterieurs": len(anterieurs),
                "empreinte_globale_actuelle": empreintes["globale"],
                "empreinte_globale_du_dernier_passage": (
                    dernier.get("empreinte_globale") if dernier else None),
                "groupes_modifies_depuis": changes,
                "n_declarations_non_consommees_toutes_cibles": sum(
                    1 for d in registre["declarations"] if not d.get("consommee")),
            },
        )

    return {"autorise": True, "post_hoc": True,
            "motif_autorisation": "déclaration de registre trouvée",
            "declaration": declarations[0],
            "n_passages_anterieurs": len(anterieurs),
            "empreinte_globale": empreintes["globale"],
            "consequence_du_post_hoc": (
                "§10.5 : un résultat post-hoc ne peut pas valoir verdict de "
                "réussite. Il est conservé et publié, étiqueté.")}


def _groupes_changes(entree: dict[str, Any],
                     empreintes: dict[str, Any]) -> list[str]:
    """Quels groupes ont changé depuis une entrée. Un refus doit être actionnable."""
    anciennes = entree.get("empreintes_par_groupe") or {}
    return sorted(g for g, bloc in empreintes["groupes"].items()
                  if anciennes.get(g) != bloc["agregee"])


def consigner_passage(cible: str, role: str, nature: str,
                      empreintes: dict[str, Any], autorisation: dict[str, Any],
                      verdict: str | None, chemin_resultat: str,
                      graine: int | None = None) -> dict[str, Any]:
    """Inscrit le passage effectué, et consomme la déclaration qui l'autorisait.

    La consommation est ce qui empêche une déclaration de servir deux fois.
    """
    registre = charger_registre()
    entree = {
        "horodatage_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "cible": cible, "role": role, "nature": nature,
        "verdict": verdict, "post_hoc": autorisation["post_hoc"],
        "empreinte_globale": empreintes["globale"],
        "empreintes_par_groupe": {g: b["agregee"]
                                  for g, b in empreintes["groupes"].items()},
        "resultat": chemin_resultat, "graine": graine,
        "motif_autorisation": autorisation["motif_autorisation"],
    }
    registre["entrees"].append(entree)

    declaration = autorisation.get("declaration")
    if declaration is not None:
        for d in registre["declarations"]:
            if (d.get("horodatage_utc") == declaration.get("horodatage_utc")
                    and not d.get("consommee")):
                d["consommee"] = True
                d["consommee_par"] = entree["horodatage_utc"]
                break
    _ecrire_registre(registre)
    return entree


def controler_concordance_des_registres() -> dict[str, Any]:
    """Confronte le registre JSON au registre Markdown. ALERTE, jamais refus.

    Le JSON fait foi pour le code. Le Markdown est le registre humain, et c'est
    lui qu'un lecteur consultera. Qu'ils divergent n'invalide aucun calcul, mais
    laisse le lecteur devant un registre incomplet — donc cela se signale.

    **Pourquoi une alerte et non un refus** : refuser sur une divergence entre
    une structure et de la prose reviendrait à faire dépendre un refus de
    l'analyse d'un Markdown, c'est-à-dire exactement le défaut que le registre
    JSON a été créé pour éviter.
    """
    registre = charger_registre()
    if not REGISTRE_MARKDOWN.is_file():
        return {"concorde": False, "alerte": True,
                "message": "journal/evaluations.md absent ; le registre humain "
                           "n'existe pas",
                "n_entrees_json": len(registre["entrees"])}
    texte = REGISTRE_MARKDOWN.read_text(encoding="utf-8")
    absentes = [e["horodatage_utc"] for e in registre["entrees"]
                if e["horodatage_utc"][:10] not in texte]
    return {
        "concorde": not absentes,
        "alerte": bool(absentes),
        "n_entrees_json": len(registre["entrees"]),
        "entrees_sans_trace_markdown": absentes,
        "message": (
            f"{len(absentes)} passage(s) du registre JSON sans trace datée dans "
            f"journal/evaluations.md" if absentes else
            "les deux registres concordent sur les dates de passage"),
        "portee": (
            "ALERTE et jamais refus : faire dépendre un refus de l'analyse d'un "
            "Markdown serait le défaut que le registre JSON évite."),
    }
