"""Éprouve les contrôles 3 et 4 du §0 de l'étape 8, sur des COPIES perturbées.

Les contrôles de rang 3 (empreinte du document contre son `.sha256`) et de rang 4
(empreintes des fichiers de données contre le manifeste) ne se déclenchent jamais
en usage normal : le rang 2 arrête l'exécution tant que le gel est en
`redaction`. Ce sont donc des chemins non parcourus, et *un contrôle jamais
déclenché ne protège rien de démontré*. Ce script les exerce.

AUCUN fichier du dépôt ni des clones `r1`/`r2` n'est touché. Tout se passe dans
des répertoires jetables créés hors du dépôt, par `tempfile`, et les constantes
de chemin du module de validation sont redirigées **en mémoire** vers ces copies,
le temps de chaque scénario. Les copies héritent du mode 444 des données
d'origine et sont rendues inscriptibles ; l'original n'est jamais ouvert en
écriture.

Attendu : un octet modifié donne INTEGRITE (4), un fichier absent donne
DONNEE_INTROUVABLE (3), des copies intactes passent.

Pendant de `scripts/eprouver_controles.py` pour l'étape 7. Code retour 0 si tous
les scénarios sont conformes, 1 sinon.
"""

import importlib.util
import json
import shutil
import sys
import tempfile
from pathlib import Path

DEPOT = Path(__file__).resolve().parent.parent

# Les répertoires jetables sont créés HORS du dépôt, dans le temporaire du
# système, par `tempfile.TemporaryDirectory` sans argument `dir` : les créer à
# côté de ce script les mettrait sous `scripts/`, donc dans le dépôt.

sys.path.insert(0, str(DEPOT / "src"))
from criblage.erreurs import NOMS, Echec  # noqa: E402


def charger_module():
    chemin = DEPOT / "scripts" / "08_valider_externe.py"
    spec = importlib.util.spec_from_file_location("valider_externe_08", chemin)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def preparer_copies(racine: Path) -> dict[str, Path]:
    """Copie protocole, .sha256, les 14 fichiers de données et le manifeste."""
    (racine / "protocoles").mkdir(parents=True)
    doc = racine / "protocoles" / "08_validation_externe.md"
    sha = racine / "protocoles" / "08_validation_externe.sha256"
    shutil.copy2(DEPOT / "protocoles" / "08_validation_externe.md", doc)
    shutil.copy2(DEPOT / "protocoles" / "08_validation_externe.sha256", sha)

    donnees = racine / "donnees"
    donnees.mkdir()
    src_manifeste = DEPOT / "data" / "reference" / "adaptyv_egfr" / "MANIFESTE.json"
    manifeste = json.loads(src_manifeste.read_text(encoding="utf-8"))
    shutil.copy2(src_manifeste, donnees / "MANIFESTE.json")
    for entree in manifeste["fichiers"]:
        source = DEPOT / "data" / "reference" / "adaptyv_egfr" / entree["chemin"]
        cible = donnees / entree["chemin"]
        cible.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, cible)
    return {"doc": doc, "sha": sha, "donnees": donnees,
            "manifeste": donnees / "MANIFESTE.json",
            "n_fichiers": len(manifeste["fichiers"]),
            "premier_fichier": donnees / manifeste["fichiers"][0]["chemin"]}


def rediriger(module, copies: dict[str, Path], racine: Path) -> None:
    module.RACINE = racine
    module.DOCUMENT = copies["doc"]
    module.SHA_DOCUMENT = copies["sha"]
    module.DONNEES = copies["donnees"]
    module.MANIFESTE = copies["manifeste"]


def basculer_un_octet(chemin: Path, position: int = 0) -> tuple[int, int]:
    """Modifie UN octet d'une COPIE. Rend (avant, apres).

    Les fichiers de donnees du depot sont en mode 444 et les copies heritent de
    ce mode : la copie est rendue inscriptible ici. L'original reste intact, en
    lecture seule, et n'est jamais ouvert en ecriture.
    """
    chemin.chmod(0o644)
    octets = bytearray(chemin.read_bytes())
    avant = octets[position]
    octets[position] = (avant + 1) % 256
    chemin.write_bytes(bytes(octets))
    return avant, octets[position]


def executer(etiquette: str, action, attendu: str) -> dict:
    try:
        resultat = action()
    except Echec as echec:
        obtenu = echec.nom
        detail = echec.message
        code = echec.code
    except Exception as erreur:  # noqa: BLE001
        obtenu, detail, code = "EXCEPTION_NON_PREVUE", f"{type(erreur).__name__}: {erreur}", None
    else:
        obtenu, detail, code = "PASSE", str(resultat)[:70], 0
    conforme = obtenu == attendu
    print("  %-46s attendu %-20s obtenu %-20s code %-5s %s"
          % (etiquette, attendu, obtenu, code, "OK" if conforme else "ECHEC"))
    if not conforme:
        print("      detail : %s" % detail)
    return {"etiquette": etiquette, "attendu": attendu, "obtenu": obtenu,
            "code": code, "conforme": conforme}


def main() -> int:
    module = charger_module()
    resultats = []

    print("CONTROLE 3 — empreinte du document contre le .sha256")
    print("-" * 100)

    with tempfile.TemporaryDirectory(prefix="c3_intact_") as t:
        racine = Path(t)
        copies = preparer_copies(racine)
        rediriger(module, copies, racine)
        resultats.append(executer(
            "copies intactes", module.controle_3_empreinte_du_document, "PASSE"))

    with tempfile.TemporaryDirectory(prefix="c3_octet_") as t:
        racine = Path(t)
        copies = preparer_copies(racine)
        rediriger(module, copies, racine)
        avant, apres = basculer_un_octet(copies["doc"], 0)
        resultats.append(executer(
            "un octet du document modifie (0x%02x -> 0x%02x)" % (avant, apres),
            module.controle_3_empreinte_du_document, "INTEGRITE"))

    with tempfile.TemporaryDirectory(prefix="c3_absent_doc_") as t:
        racine = Path(t)
        copies = preparer_copies(racine)
        rediriger(module, copies, racine)
        copies["doc"].unlink()
        resultats.append(executer(
            "document absent", module.controle_3_empreinte_du_document,
            "DONNEE_INTROUVABLE"))

    with tempfile.TemporaryDirectory(prefix="c3_absent_sha_") as t:
        racine = Path(t)
        copies = preparer_copies(racine)
        rediriger(module, copies, racine)
        copies["sha"].unlink()
        resultats.append(executer(
            "fichier .sha256 absent", module.controle_3_empreinte_du_document,
            "DONNEE_INTROUVABLE"))

    print()
    print("CONTROLE 4 — empreintes des fichiers de donnees contre le manifeste")
    print("-" * 100)

    with tempfile.TemporaryDirectory(prefix="c4_intact_") as t:
        racine = Path(t)
        copies = preparer_copies(racine)
        rediriger(module, copies, racine)
        manifeste = json.loads(copies["manifeste"].read_text(encoding="utf-8"))
        resultats.append(executer(
            "copies intactes (%d fichiers)" % copies["n_fichiers"],
            lambda: module.controle_4_empreintes_des_donnees(manifeste), "PASSE"))

    with tempfile.TemporaryDirectory(prefix="c4_octet_") as t:
        racine = Path(t)
        copies = preparer_copies(racine)
        rediriger(module, copies, racine)
        manifeste = json.loads(copies["manifeste"].read_text(encoding="utf-8"))
        cible = copies["premier_fichier"]
        avant, apres = basculer_un_octet(cible, 0)
        resultats.append(executer(
            "un octet de %s modifie" % cible.name,
            lambda: module.controle_4_empreintes_des_donnees(manifeste), "INTEGRITE"))

    with tempfile.TemporaryDirectory(prefix="c4_absent_") as t:
        racine = Path(t)
        copies = preparer_copies(racine)
        rediriger(module, copies, racine)
        manifeste = json.loads(copies["manifeste"].read_text(encoding="utf-8"))
        cible = copies["premier_fichier"]
        cible.unlink()
        resultats.append(executer(
            "fichier %s absent" % cible.name,
            lambda: module.controle_4_empreintes_des_donnees(manifeste),
            "DONNEE_INTROUVABLE"))

    with tempfile.TemporaryDirectory(prefix="c4_vide_") as t:
        racine = Path(t)
        copies = preparer_copies(racine)
        rediriger(module, copies, racine)
        resultats.append(executer(
            "manifeste sans aucun fichier declare",
            lambda: module.controle_4_empreintes_des_donnees({"fichiers": []}),
            "CONFIGURATION"))

    print()
    print("Codes retour de reference :", {v: k for k, v in NOMS.items()})
    conformes = sum(1 for r in resultats if r["conforme"])
    print("Scenarios conformes : %d / %d" % (conformes, len(resultats)))
    return 0 if conformes == len(resultats) else 1


if __name__ == "__main__":
    sys.exit(main())
