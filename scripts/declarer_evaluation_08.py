#!/usr/bin/env python3
"""Déclare un passage de l'étape 8, AVANT de le lancer. Outil SÉPARÉ.

Il est séparé de `08_valider_externe.py` délibérément : **un script qui écrirait
sa propre autorisation ne serait pas contraint.** C'est la même séparation que
celle de `declarer_evaluation.py` face à `07_valider.py`, et le gel 08 l'adopte
explicitement — `heritage.registre_de_discipline_adopte.separation_des_roles_conservee`.

**Pourquoi un outil propre à l'étape 8** plutôt que celui de l'étape 7. L'outil
de l'étape 7 n'écrit ni `etape`, ni `version_gel`, ni `tour`, ni `graine` — les
quatre champs que le gel 08 exige — et il épingle le gel et la graine de l'étape
7. Il ne peut donc pas autoriser un passage de l'étape 8. Ce n'est pas un défaut
de cet outil : il fait ce que l'étape 7 lui demande.

**Registre PARTAGÉ**, et c'est le gel qui le décide : `registre_de_discipline_adopte.regle`
nomme `journal/evaluations.md` et `journal/evaluations.json`. Un registre séparé
serait un amendement, interdit depuis le gel. Voir l'entrée de journal du
2026-12-01 sur l'ambiguïté 5.

**Contrainte critique** : `charger_registre()` de l'étape 7 VALIDE le schéma du
fichier et lève `ErreurConformite` s'il diffère. Cet outil **préserve** le schéma
`criblage/registre-evaluations/2` et n'écrit que dans `declarations`, en ajoutant
des champs que l'étape 7 ignore. Il ne touche jamais aux entrées existantes.

Code retour 0 si la déclaration est inscrite, non nul sinon.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.erreurs import (  # noqa: E402
    Conclusion,
    DonneeIntrouvable,
    ErreurConformite,
    ErreurConfiguration,
    executer,
)

GEL = RACINE / "protocoles" / "08_validation_externe.gel.json"
PROTOCOLE = RACINE / "protocoles" / "08_validation_externe.md"
REGISTRE_JSON = RACINE / "journal" / "evaluations.json"
REGISTRE_MARKDOWN = RACINE / "journal" / "evaluations.md"

SCHEMA_ATTENDU = "criblage/registre-evaluations/2"
ETAPE = "08"
LONGUEUR_MOTIF_MINIMALE = 20


def empreinte(chemin: Path) -> str:
    if not chemin.is_file():
        raise DonneeIntrouvable(f"fichier absent : {chemin}")
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def charger_gel() -> dict:
    if not GEL.is_file():
        raise DonneeIntrouvable(f"gel 08 absent : {GEL}")
    return json.loads(GEL.read_text(encoding="utf-8"))


def charger_registre() -> dict:
    """Charge le registre PARTAGÉ en préservant son schéma.

    Un schéma différent de celui que l'étape 7 attend fait sortir en CONFORMITE :
    écrire dedans casserait `charger_registre()` de l'étape 7.
    """
    if not REGISTRE_JSON.is_file():
        return {"schema": SCHEMA_ATTENDU, "entrees": [], "declarations": []}
    registre = json.loads(REGISTRE_JSON.read_text(encoding="utf-8"))
    if registre.get("schema") != SCHEMA_ATTENDU:
        raise ErreurConformite(
            f"registre au schéma « {registre.get('schema')} », "
            f"attendu « {SCHEMA_ATTENDU} »",
            remede=(
                "le registre est PARTAGÉ avec l'étape 7, dont charger_registre() "
                "valide ce schéma : y écrire sous un autre schéma casserait "
                "l'étape 7"
            ),
        )
    registre.setdefault("entrees", [])
    registre.setdefault("declarations", [])
    return registre


def principal() -> Conclusion:
    analyseur = argparse.ArgumentParser(
        description=("Déclare un passage de l'étape 8 à venir. Porte sur CE QUI "
                     "sera fait et POURQUOI, jamais sur la manière."))
    analyseur.add_argument("--tour", required=True,
                           help="le tour visé, AU SINGULIER : un passage vise un tour")
    analyseur.add_argument("--nature", required=True, choices=("verdict", "diagnostic"))
    analyseur.add_argument(
        "--motif", required=True,
        help=("motif écrit, d'au moins vingt caractères : il doit permettre de "
              "contester la décision plus tard, ce qui est sa seule raison d'être"))
    arguments = analyseur.parse_args()

    gel = charger_gel()

    tours_admis = gel["tours"]["identifiants"]
    if arguments.tour not in tours_admis:
        raise ErreurConfiguration(
            f"tour « {arguments.tour} » hors des tours déclarés au gel",
            details={"tours_admis": tours_admis})
    if len(arguments.motif.strip()) < LONGUEUR_MOTIF_MINIMALE:
        raise ErreurConformite(
            "motif de passage trop court",
            remede=("un motif de trois mots ne permet pas de contester la "
                    "décision plus tard, ce qui est sa seule raison d'être"))

    graine = gel["graine"]["valeur"]
    sha_gel = empreinte(GEL)
    sha_protocole = empreinte(PROTOCOLE)

    # La garde d'immuabilité vaut aussi ici : déclarer un passage sur un gel
    # modifié après avoir été gelé n'aurait aucun sens.
    if gel.get("statut") != "gele":
        raise ErreurConformite(
            f"le gel 08 est au statut « {gel.get('statut')} » : aucun passage à déclarer",
            remede="le passage à « gele » est une décision distincte, datée au journal")

    registre = charger_registre()
    declaration = {
        "horodatage_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        # Les quatre champs que le gel exige et que `08_valider_externe.py`
        # recherche. `etape` est aussi ce qui rend la recherche possible dans un
        # registre partagé : les entrées de l'étape 7 n'en portent pas.
        "etape": ETAPE,
        "version_gel": gel["version"],
        "tour": arguments.tour,
        "graine": graine,
        "sha256_gel": sha_gel,
        "sha256_protocole": sha_protocole,
        "nature": arguments.nature,
        "motif": arguments.motif.strip(),
        "consommee": False,
    }
    registre["declarations"].append(declaration)
    REGISTRE_JSON.write_text(
        json.dumps(registre, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    ligne = (
        f"\n## {declaration['horodatage_utc'][:10]} — étape {ETAPE}, "
        f"tour {arguments.tour} — passage déclaré ({arguments.nature})\n\n"
        f"| | |\n|---|---|\n"
        f"| étape | **{ETAPE}** — validation externe, hors étalonnage |\n"
        f"| tour visé | **{arguments.tour}**, au singulier |\n"
        f"| gel | version **{gel['version']}**, statut `{gel['statut']}` |\n"
        f"| empreinte du gel | `{sha_gel}` |\n"
        f"| empreinte du protocole | `{sha_protocole}` |\n"
        f"| graine | **{graine}** |\n"
        f"| déclaré par | `scripts/declarer_evaluation_08.py`, outil séparé |\n\n"
        f"**Motif.** {arguments.motif.strip()}\n")
    with REGISTRE_MARKDOWN.open("a", encoding="utf-8") as flux:
        flux.write(ligne)

    return Conclusion(
        verdict="PASSAGE_DECLARE",
        message=(f"passage « {arguments.nature} » déclaré sur le tour "
                 f"{arguments.tour}, gel {gel['version']}, graine {graine}"),
        favorable=None,
        details={"declaration": declaration,
                 "registres": [str(REGISTRE_JSON.relative_to(RACINE)),
                               str(REGISTRE_MARKDOWN.relative_to(RACINE))]},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
