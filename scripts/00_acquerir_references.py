#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Acquisition et contrôle des jeux de référence (actifs et leurres).

Instruit les points 2, 3 et 4 du §13 de `protocoles/07_validation.md` : localiser
les jeux d'AChE, de la cruzaïne et d'ESR1 antagoniste, en calculer les empreintes,
écrire un manifeste par cible.

Ce script ne décide rien. Il n'établit en particulier PAS qu'une référence
externe est opposable : cela suppose de confronter le jeu obtenu à celui du
pipeline antérieur, ce que seul l'utilisateur peut faire (§2 du protocole). Le
script fournit les éléments de la confrontation — source, version, effectifs,
ratio, empreintes — et laisse `opposable` à `false` dans le gel.

Aucune URL n'est codée en dur. Les sources sont déclarées dans
`config/sources_reference.json`, que `--gabarit` initialise. Fabriquer une URL
plausible serait la substitution silencieuse que le §4 interdit.

Codes retour : voir `codes_retour` du gel et `src/criblage/erreurs.py`.
Une acquisition partielle ne sort jamais en 0.
"""

from __future__ import annotations

import argparse
import datetime as dt
import gzip
import shutil
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.erreurs import (  # noqa: E402
    Conclusion,
    DonneeIntrouvable,
    Echec,
    ErreurConfiguration,
    ErreurConformite,
    ErreurIntegrite,
    charger_gel,
    executer,
    plus_grave,
    verifier_accord_avec_le_gel,
)
from criblage.provenance import (  # noqa: E402
    Provenance,
    dossier_de_resultat,
    ecrire_json,
    empreinte_fichier,
)

SOURCES = RACINE / "config" / "sources_reference.json"
REFERENCES = RACINE / "data" / "reference"

DELAI_RESEAU = 60
AGENT = "criblage/00_acquerir_references (acquisition de jeux de reference publics)"


# --------------------------------------------------------------------------
# Cibles connues du gel
# --------------------------------------------------------------------------

def cibles_du_gel(gel: dict[str, Any]) -> dict[str, str]:
    """Cibles d'étalonnage, plus la cible de développement. Le gel fait foi."""
    connues = {cle: "etalonnage" for cle in gel.get("cibles", {})}
    developpement = gel.get("discipline_evaluation", {}).get("cible_developpement")
    if developpement:
        connues[developpement] = "developpement"
    return connues


# --------------------------------------------------------------------------
# Déclaration des sources
# --------------------------------------------------------------------------

def gabarit(gel: dict[str, Any]) -> dict[str, Any]:
    autorisees = gel.get("jeux", {}).get("sources_autorisees", [])
    modele: dict[str, Any] = {
        "_aide": (
            "Renseigner source, version et URL pour chaque cible. source doit valoir "
            f"l'une de {autorisees}. sha256_attendu_* est facultatif : renseigne, il "
            "fait echouer le telechargement en cas d'ecart (code INTEGRITE). Laisser "
            "null si inconnu."
        ),
        "schema": "criblage/sources-reference/1",
        "cibles": {},
    }
    for cible, role in cibles_du_gel(gel).items():
        modele["cibles"][cible] = {
            "role": role,
            "source": None,
            "version": None,
            "url_actifs": None,
            "url_leurres": None,
            "sha256_attendu_actifs": None,
            "sha256_attendu_leurres": None,
            "pdb_reference": None,
            # Criteres d'opposabilite du §2. Renseigner d'apres la source elle-meme.
            "programme_reference": None,
            "metrique_reference": None,
            "n_actifs_annonces": None,
            "n_leurres_annonces": None,
            "note": "",
        }
    return modele


def ecrire_gabarit(gel: dict[str, Any]) -> Conclusion:
    if SOURCES.exists():
        raise ErreurConfiguration(
            f"{SOURCES.relative_to(RACINE)} existe déjà",
            remede="le gabarit n'écrase pas un fichier de sources existant",
        )
    ecrire_json(SOURCES, gabarit(gel))
    return Conclusion(
        verdict="GABARIT_ECRIT",
        message=(
            f"{SOURCES.relative_to(RACINE)} initialisé. Renseignez source, version "
            "et URL de chaque cible, puis relancez sans --gabarit."
        ),
        favorable=True,
    )


def charger_sources(gel: dict[str, Any]) -> dict[str, Any]:
    if not SOURCES.is_file():
        raise ErreurConfiguration(
            f"sources non déclarées : {SOURCES.relative_to(RACINE)} est absent",
            remede=(
                "ce script ne devine aucune URL (§4 : substitution silencieuse "
                "interdite). Lancez `python3 scripts/00_acquerir_references.py "
                "--gabarit`, remplissez le fichier, relancez."
            ),
        )
    import json

    try:
        declaration = json.loads(SOURCES.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurConfiguration(
            f"{SOURCES.relative_to(RACINE)} illisible : {e}"
        ) from e

    if not isinstance(declaration.get("cibles"), dict):
        raise ErreurConfiguration("fichier de sources sans dictionnaire « cibles »")

    autorisees = set(gel.get("jeux", {}).get("sources_autorisees", []))
    connues = cibles_du_gel(gel)
    for cible, bloc in declaration["cibles"].items():
        if cible not in connues:
            raise ErreurConfiguration(
                f"cible « {cible} » déclarée dans les sources mais inconnue du gel",
                remede="le gel fait foi ; y ajouter la cible avant de la déclarer ici",
            )
        source = bloc.get("source")
        if source is not None and source not in autorisees:
            raise ErreurConfiguration(
                f"cible « {cible} » : source « {source} » hors des sources "
                f"autorisées {sorted(autorisees)} (§4 du protocole)"
            )
    return declaration


# --------------------------------------------------------------------------
# Récupération
# --------------------------------------------------------------------------

def telecharger(url: str, destination: Path) -> str:
    """Télécharge vers `destination`. Retourne l'empreinte de la charge brute."""
    requete = urllib.request.Request(url, headers={"User-Agent": AGENT})
    try:
        with urllib.request.urlopen(requete, timeout=DELAI_RESEAU) as reponse:
            charge = reponse.read()
    except urllib.error.HTTPError as e:
        raise DonneeIntrouvable(f"HTTP {e.code} sur {url}") from e
    except (urllib.error.URLError, OSError, TimeoutError) as e:
        raise DonneeIntrouvable(f"accès impossible à {url} : {e}") from e

    if not charge:
        raise DonneeIntrouvable(f"charge utile vide à {url}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(charge)
    import hashlib

    return hashlib.sha256(charge).hexdigest()


def mettre_en_forme(brut: Path, texte: Path) -> None:
    """Amène le fichier téléchargé à sa forme finale `actifs.smi` / `leurres.smi`."""
    if brut.suffix == ".gz":
        with gzip.open(brut, "rb") as source, texte.open("wb") as sortie:
            shutil.copyfileobj(source, sortie)
    elif brut.resolve() != texte.resolve():
        shutil.copyfile(brut, texte)


def lire_smiles(chemin: Path) -> list[tuple[str, str]]:
    """Lit un fichier SMILES : un composé par ligne, SMILES puis identifiant."""
    entrees: list[tuple[str, str]] = []
    with chemin.open("r", encoding="utf-8", errors="replace") as f:
        for numero, ligne in enumerate(f, 1):
            ligne = ligne.strip()
            if not ligne or ligne.startswith("#"):
                continue
            champs = ligne.split()
            entrees.append(
                (champs[0], champs[1] if len(champs) > 1 else f"{chemin.stem}:{numero}")
            )
    return entrees


# --------------------------------------------------------------------------
# Contrôles de conformité
# --------------------------------------------------------------------------

def cles_identite(entrees: list[tuple[str, str]]) -> tuple[list[str], str]:
    """Clés de détection des doublons, et méthode réellement employée.

    Le §5 impose l'InChIKey. RDKit peut être absent à ce stade du projet ; on
    retombe alors sur le SMILES brut, contrôle plus faible. Le manifeste
    consigne la méthode employée : le contrôle dégradé n'est jamais présenté
    comme le contrôle exigé.
    """
    try:
        from rdkit import Chem, RDLogger  # type: ignore

        RDLogger.DisableLog("rdApp.*")
    except ImportError:
        return [smiles for smiles, _ in entrees], "smiles_brut"

    cles = []
    for smiles, _ in entrees:
        molecule = Chem.MolFromSmiles(smiles)
        cles.append(Chem.MolToInchiKey(molecule) if molecule is not None else smiles)
    return cles, "inchikey"


def controler(cible: str, actifs: Path, leurres: Path) -> dict[str, Any]:
    entrees_actifs = lire_smiles(actifs)
    entrees_leurres = lire_smiles(leurres)

    if not entrees_actifs:
        raise ErreurConformite(f"{cible} : aucun actif lu dans {actifs.name}")
    if not entrees_leurres:
        raise ErreurConformite(f"{cible} : aucun leurre lu dans {leurres.name}")

    cles_actifs, methode = cles_identite(entrees_actifs)
    cles_leurres, _ = cles_identite(entrees_leurres)

    communes = set(cles_actifs) & set(cles_leurres)
    if communes:
        raise ErreurConformite(
            f"{cible} : {len(communes)} composé(s) présent(s) à la fois dans les "
            "actifs et dans les leurres — contamination du jeu, erreur fatale (§5)",
            details={"exemples": sorted(communes)[:5]},
        )

    n_actifs, n_leurres = len(entrees_actifs), len(entrees_leurres)
    distincts_a, distincts_l = len(set(cles_actifs)), len(set(cles_leurres))
    return {
        "n_actifs": n_actifs,
        "n_leurres": n_leurres,
        "ratio_leurres_par_actif": round(n_leurres / n_actifs, 2),
        "n_actifs_distincts": distincts_a,
        "n_leurres_distincts": distincts_l,
        "n_doublons_internes": {
            "actifs": n_actifs - distincts_a,
            "leurres": n_leurres - distincts_l,
            "commentaire": (
                "Doublons à l'intérieur d'un même fichier, détectés par clé d'identité. "
                "Les métriques se calculent sur les effectifs BRUTS (§5) : n_actifs et "
                "n_leurres, non les effectifs distincts. L'écart que la déduplication "
                "produirait sur l'AUC, l'EF et le logAUC est rapporté au verdict comme "
                "métrique secondaire, et signalé en toutes lettres au-delà de 0,001."
            ),
        },
        "denominateur_metriques": "effectifs_bruts",
        "methode_controle_doublons": methode,
        "controle_doublons_conforme_au_protocole": methode == "inchikey",
    }


# --------------------------------------------------------------------------
# Acquisition d'une cible
# --------------------------------------------------------------------------

def acquerir(cible: str, declaration: dict[str, Any], role: str,
             hors_ligne: bool) -> dict[str, Any]:
    dossier = REFERENCES / cible
    dossier.mkdir(parents=True, exist_ok=True)
    actifs, leurres = dossier / "actifs.smi", dossier / "leurres.smi"
    telechargees: dict[str, str | None] = {"actifs": None, "leurres": None}

    if hors_ligne:
        absents = [p.name for p in (actifs, leurres) if not p.is_file()]
        if absents:
            raise DonneeIntrouvable(
                f"{cible} : mode hors ligne, fichiers absents : {', '.join(absents)}"
            )
    else:
        for role_fichier, destination in (("actifs", actifs), ("leurres", leurres)):
            url = declaration.get(f"url_{role_fichier}")
            if not url:
                raise DonneeIntrouvable(
                    f"{cible} : url_{role_fichier} non déclarée — le jeu n'est pas "
                    "localisable dans les sources déclarées (§2)",
                    remede=f"renseigner url_{role_fichier} dans "
                           f"{SOURCES.relative_to(RACINE)}",
                )
            brut = dossier / f"{role_fichier}.telecharge{'.gz' if url.endswith('.gz') else ''}"
            empreinte = telecharger(url, brut)
            telechargees[role_fichier] = empreinte

            attendue = declaration.get(f"sha256_attendu_{role_fichier}")
            if attendue and attendue != empreinte:
                raise ErreurIntegrite(
                    f"{cible} : empreinte de {role_fichier} non conforme",
                    details={"attendue": attendue, "obtenue": empreinte},
                )
            mettre_en_forme(brut, destination)

    manifeste = {
        "schema": "criblage/manifeste-reference/1",
        "cible": cible,
        "role": role,
        "source": declaration.get("source"),
        "version": declaration.get("version"),
        "url_actifs": declaration.get("url_actifs"),
        "url_leurres": declaration.get("url_leurres"),
        "pdb_reference": declaration.get("pdb_reference"),
        "date_telechargement": None if hors_ligne else dt.date.today().isoformat(),
        "sha256_actifs": empreinte_fichier(actifs),
        "sha256_leurres": empreinte_fichier(leurres),
        "sha256_telecharge_actifs": telechargees["actifs"],
        "sha256_telecharge_leurres": telechargees["leurres"],
        "note": declaration.get("note", ""),
        **controler(cible, actifs, leurres),
    }
    manifeste["criteres_opposabilite"] = criteres_opposabilite(declaration, manifeste)
    ecrire_json(dossier / "MANIFESTE.json", manifeste)
    return manifeste


def criteres_opposabilite(declaration: dict[str, Any],
                          manifeste: dict[str, Any]) -> dict[str, Any]:
    """Les quatre critères du §2, consignés au manifeste.

    Le script instruit les critères ; il ne décide pas de l'opposabilité. Le
    basculement de `statut` reste une décision consignée au journal.
    """
    annonces_a = declaration.get("n_actifs_annonces")
    annonces_l = declaration.get("n_leurres_annonces")
    ecart_a = (manifeste["n_actifs"] - annonces_a) if annonces_a is not None else None
    ecart_l = (manifeste["n_leurres"] - annonces_l) if annonces_l is not None else None
    concordent = ecart_a == 0 and ecart_l == 0

    return {
        "1_source_distribue_son_jeu": bool(declaration.get("source")),
        "2_programme_nomme": declaration.get("programme_reference"),
        "3_metrique_definie": declaration.get("metrique_reference"),
        "4_effectifs_concordants": concordent if ecart_a is not None else None,
        "effectifs": {
            "actifs_comptes": manifeste["n_actifs"],
            "actifs_annonces": annonces_a,
            "ecart_actifs": ecart_a,
            "leurres_comptes": manifeste["n_leurres"],
            "leurres_annonces": annonces_l,
            "ecart_leurres": ecart_l,
        },
        "verdict_provisoire": (
            "criteres_1_a_4_instruits_et_concordants" if concordent
            else "a_verifier"
        ),
        "commentaire": (
            "Tout écart d'effectif est déclaré, chiffré, et ramène la référence au "
            "statut « a_verifier » (§2). Le script instruit les critères ; il ne "
            "bascule aucun statut. Ces critères établissent une concordance avec la "
            "publication, non une identité du fichier (§12.2)."
        ),
    }


# --------------------------------------------------------------------------
# Point d'entrée
# --------------------------------------------------------------------------

def analyser_arguments(connues: list[str]) -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description="Acquiert et contrôle les jeux de référence (points 2 à 4 du §13)."
    )
    analyseur.add_argument("--gabarit", action="store_true",
                           help="écrit config/sources_reference.json puis s'arrête")
    analyseur.add_argument("--cibles", nargs="+", metavar="CIBLE", default=None,
                           help=f"sous-ensemble à traiter (connues : {', '.join(connues)})")
    analyseur.add_argument("--hors-ligne", action="store_true",
                           help="ne télécharge rien ; contrôle les fichiers présents")
    return analyseur.parse_args()


def principal() -> Conclusion:
    gel = charger_gel()
    verifier_accord_avec_le_gel(gel)
    connues = cibles_du_gel(gel)
    arguments = analyser_arguments(sorted(connues))

    if arguments.gabarit:
        return ecrire_gabarit(gel)

    declaration = charger_sources(gel)
    demandees = arguments.cibles or sorted(connues)
    inconnues = [c for c in demandees if c not in connues]
    if inconnues:
        raise ErreurConfiguration(
            f"cible(s) inconnue(s) du gel : {', '.join(inconnues)}"
        )

    rapport: dict[str, Any] = {
        "mode": "hors_ligne" if arguments.hors_ligne else "telechargement",
        "cibles": {},
    }
    codes: list[int] = []
    reserves: list[str] = []

    for cible in demandees:
        role = connues[cible]
        print(f"\n--- {cible} ({role}) ---")
        try:
            manifeste = acquerir(
                cible, declaration["cibles"].get(cible, {}), role, arguments.hors_ligne
            )
        except Echec as echec:
            print(str(echec), file=sys.stderr)
            codes.append(echec.code)
            rapport["cibles"][cible] = echec.en_dict()
            continue

        print(f"  actifs  : {manifeste['n_actifs']:>7} "
              f"({manifeste['n_actifs_distincts']} distincts)")
        print(f"  leurres : {manifeste['n_leurres']:>7} "
              f"({manifeste['n_leurres_distincts']} distincts)")
        print(f"  ratio   : {manifeste['ratio_leurres_par_actif']} leurres/actif")
        print(f"  doublons contrôlés par : {manifeste['methode_controle_doublons']}")
        if not manifeste["controle_doublons_conforme_au_protocole"]:
            reserve = (f"{cible} : RDKit absent, doublons contrôlés au SMILES brut ; "
                       "le §5 exige l'InChIKey")
            reserves.append(reserve)
            print(f"  RÉSERVE : {reserve}")
        criteres = manifeste["criteres_opposabilite"]
        instruits = sum(1 for c in ("1_source_distribue_son_jeu", "2_programme_nomme",
                                    "3_metrique_definie", "4_effectifs_concordants")
                        if criteres[c])
        print(f"  critères d'opposabilité (§2) : {instruits}/4 — "
              f"{criteres['verdict_provisoire']}")
        ecarts = criteres["effectifs"]
        if ecarts["ecart_actifs"] is None:
            print("    critère 4 non instruit : effectifs annoncés non déclarés")
        elif not criteres["4_effectifs_concordants"]:
            print(f"    ÉCART : {ecarts['ecart_actifs']:+d} actif(s), "
                  f"{ecarts['ecart_leurres']:+d} leurre(s) — tolérance nulle (§2)")
        rapport["cibles"][cible] = {"conclu": True, "manifeste": manifeste}

    code = plus_grave(codes)
    rapport["reserves"] = reserves
    rapport["code_retour"] = code

    sortie = dossier_de_resultat("acquisition", empreinte_config=empreinte_fichier(SOURCES))
    Provenance(
        script=Path(__file__),
        graine=None,
        motif_graine="acquisition déterministe : aucun tirage aléatoire",
        configurations=[SOURCES, RACINE / "protocoles" / "07_validation.gel.json"],
    ).ecrire(sortie)
    ecrire_json(sortie / "rapport.json", rapport)
    print(f"\nrapport : {sortie.relative_to(RACINE)}/rapport.json")

    if code != 0:
        _echec_agrege(code, rapport)

    return Conclusion(
        verdict="ACQUIS",
        message=(
            f"{len(demandees)} cible(s) acquise(s) et contrôlée(s)."
            + (f" {len(reserves)} réserve(s)." if reserves else "")
            + " Le gel reste « provisoire » : l'opposabilité des références relève "
              "d'une décision à consigner dans journal/decisions.md."
        ),
        favorable=True,
        details={"cibles": demandees, "reserves": reserves},
    )


def _echec_agrege(code: int, rapport: dict[str, Any]) -> None:
    """Relève l'échec le plus grave rencontré, avec son code du gel."""
    from criblage import erreurs

    classes = {
        erreurs.DONNEE_INTROUVABLE: DonneeIntrouvable,
        erreurs.CONFORMITE: ErreurConformite,
        erreurs.INTEGRITE: ErreurIntegrite,
        erreurs.CONFIGURATION: ErreurConfiguration,
    }
    echoues = [c for c, bloc in rapport["cibles"].items() if not bloc.get("conclu")]
    raise classes.get(code, Echec)(
        f"acquisition incomplète : {len(echoues)} cible(s) non acquise(s) "
        f"({', '.join(echoues)})",
        remede="voir le rapport et corriger config/sources_reference.json",
        details={"cibles_en_echec": echoues},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
