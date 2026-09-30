#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comptage des motifs électrophiles sur les jeux de référence.

**Ce n'est pas une étape du pipeline**, c'est un comptage chimique. Le nom est
sans numéro pour cette raison. Il est **antérieur à tout amarrage**, ne règle
rien et ne décide rien.

Il existe pour lever la réserve de méthode du 2026-09-27 : le comptage de ce
jour-là avait été fait par un script de bac à sable, sans empreinte ni
provenance, ce qui interdisait de porter ses chiffres au §12 du protocole.

**Les deux jeux de patrons sont comptés, et c'est le point.** Le premier
comptage donnait 75,9 % contre 47,1 %, le second 51,8 % contre 7,9 %, et l'écart
ne vient pas des données mais de la définition. Un chiffre qui double selon la
définition ne peut pas entrer au protocole sans qu'elle soit versionnée ; et ne
versionner que le jeu retenu masquerait la dépendance au lieu de la rendre
mesurable.

Ce que le comptage n'établit pas : une présence de sous-structure est un
**indice** de mécanisme covalent, non une démonstration.

Codes retour : voir `codes_retour` du gel. Un comptage partiel ne sort jamais en 0.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage import manifeste as mf  # noqa: E402
from criblage.erreurs import (  # noqa: E402
    Conclusion,
    DonneeIntrouvable,
    Echec,
    ErreurConfiguration,
    ErreurConformite,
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

REFERENCES = RACINE / "data" / "reference"
SORTIE = RACINE / "data" / "comptage_motifs"
CONFIG = RACINE / "config" / "comptage_motifs.json"
GEL = RACINE / "protocoles" / "07_validation.gel.json"
SCHEMA = "criblage/comptage-motifs/1"


def cibles_du_gel(gel: dict[str, Any]) -> dict[str, str]:
    """Cibles d'étalonnage, plus la cible de développement. Le gel fait foi."""
    connues = {cle: "etalonnage" for cle in gel.get("cibles", {})}
    developpement = gel.get("discipline_evaluation", {}).get("cible_developpement")
    if developpement:
        connues[developpement] = "developpement"
    return connues


def charger_configuration() -> dict[str, Any]:
    if not CONFIG.is_file():
        raise ErreurConfiguration(f"configuration absente : {CONFIG}")
    try:
        brut = json.loads(CONFIG.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurConfiguration(f"{CONFIG.name} illisible : {e}") from e
    if brut.get("schema") != SCHEMA:
        raise ErreurConfiguration(
            f"{CONFIG.name} : schéma « {brut.get('schema')} », attendu « {SCHEMA} »")
    bloc = brut.get("parametres")
    if not isinstance(bloc, dict):
        raise ErreurConfiguration(f"{CONFIG.name} : section « parametres » absente")
    if bloc.get("jeu_retenu") not in ("resserres", "larges"):
        raise ErreurConfiguration(
            f"{CONFIG.name} : « jeu_retenu » doit valoir « resserres » ou « larges »")
    return brut


def compiler(patrons: dict[str, str], ou: str) -> dict[str, Any]:
    """Compile les patrons et **refuse** un SMARTS invalide.

    Un patron invalide rendu par RDKit vaut `None` et ne s'apparie à rien : le
    comptage sortirait un zéro indiscernable d'une absence réelle du motif.
    """
    from rdkit import Chem  # type: ignore

    compiles: dict[str, Any] = {}
    invalides: list[str] = []
    for nom, smarts in patrons.items():
        if nom.startswith("_"):
            continue
        motif = Chem.MolFromSmarts(smarts)
        if motif is None:
            invalides.append(f"{nom} = {smarts}")
        else:
            compiles[nom] = motif
    if invalides:
        raise ErreurConfiguration(
            f"{ou} : {len(invalides)} patron(s) SMARTS invalide(s)",
            remede=(
                "un patron invalide ne s'apparie à rien : son comptage serait un "
                "zéro indiscernable d'une absence réelle du motif"
            ),
            details={"patrons": invalides},
        )
    if not compiles:
        raise ErreurConfiguration(f"{ou} : aucun patron déclaré")
    return compiles


def lire_smiles(chemin: Path) -> list[str]:
    if not chemin.is_file():
        raise DonneeIntrouvable(f"jeu absent : {chemin}")
    entrees = []
    for ligne in chemin.read_text(encoding="utf-8", errors="replace").splitlines():
        ligne = ligne.strip()
        if ligne and not ligne.startswith("#"):
            entrees.append(ligne.split()[0])
    if not entrees:
        raise ErreurConformite(f"{chemin.name} : aucune molécule lue")
    return entrees


def compter(smiles: list[str], patrons: dict[str, Any],
            acide: Any) -> dict[str, Any]:
    """Compte les molécules portant chaque motif. Refuse si trop d'illisibles."""
    from rdkit import Chem, RDLogger  # type: ignore

    RDLogger.DisableLog("rdApp.*")
    par_motif: Counter[str] = Counter()
    porteurs = n_acide = combine = lues = 0
    illisibles: list[str] = []

    for brut in smiles:
        molecule = Chem.MolFromSmiles(brut)
        if molecule is None:
            illisibles.append(brut[:60])
            continue
        lues += 1
        trouves = [nom for nom, motif in patrons.items()
                   if molecule.HasSubstructMatch(motif)]
        par_motif.update(trouves)
        a = molecule.HasSubstructMatch(acide)
        porteurs += bool(trouves)
        n_acide += bool(a)
        combine += bool(trouves and a)

    if not lues:
        raise ErreurConformite("aucune molécule lisible par RDKit")
    return {
        "n_lignes": len(smiles),
        "n_lues": lues,
        "n_illisibles": len(illisibles),
        "exemples_illisibles": illisibles[:5] or None,
        "n_porteurs_d_un_warhead": porteurs,
        "n_acide_carboxylique": n_acide,
        "n_warhead_et_acide": combine,
        "par_motif": dict(sorted(par_motif.items())),
    }


def fractions(bloc: dict[str, Any]) -> dict[str, float]:
    n = bloc["n_lues"]
    sortie = {
        "warhead": bloc["n_porteurs_d_un_warhead"] / n,
        "acide": bloc["n_acide_carboxylique"] / n,
        "warhead_et_acide": bloc["n_warhead_et_acide"] / n,
    }
    for motif, compte in bloc["par_motif"].items():
        sortie[f"motif:{motif}"] = compte / n
    return sortie


def enrichissements(actifs: dict[str, float],
                    leurres: dict[str, float]) -> dict[str, Any]:
    """Rapport des fréquences. `None` quand les leurres n'en portent aucun."""
    sortie: dict[str, Any] = {}
    for cle in sorted(set(actifs) | set(leurres)):
        fa, fl = actifs.get(cle, 0.0), leurres.get(cle, 0.0)
        sortie[cle] = {
            "actifs_pourcent": round(100 * fa, 3),
            "leurres_pourcent": round(100 * fl, 3),
            "enrichissement": (round(fa / fl, 3) if fl else
                               ("infini" if fa else None)),
        }
    return sortie


def compter_cible(cible: str, role: str, configuration: dict[str, Any]
                  ) -> dict[str, Any]:
    from rdkit import Chem  # type: ignore

    parametres = configuration["parametres"]
    acide = Chem.MolFromSmarts(parametres["patron_acide_carboxylique"])
    if acide is None:
        raise ErreurConfiguration("patron d'acide carboxylique invalide")

    manifeste_reference = REFERENCES / cible / "MANIFESTE.json"
    if not manifeste_reference.is_file():
        raise DonneeIntrouvable(
            f"{cible} : manifeste d'acquisition absent",
            remede="le comptage refuse un jeu que l'étape 0 n'a pas consigné ; "
                   "lancer scripts/00_acquerir_references.py",
        )

    jeux = {classe: lire_smiles(REFERENCES / cible / f"{classe}.smi")
            for classe in ("actifs", "leurres")}

    resultats: dict[str, Any] = {}
    for nom_jeu in ("resserres", "larges"):
        patrons = compiler(parametres[f"patrons_{nom_jeu}"],
                           f"{CONFIG.name}/patrons_{nom_jeu}")
        comptes = {classe: compter(smiles, patrons, acide)
                   for classe, smiles in jeux.items()}
        fr = {classe: fractions(bloc) for classe, bloc in comptes.items()}
        resultats[nom_jeu] = {
            "n_patrons": len(patrons),
            "patrons": {nom: parametres[f"patrons_{nom_jeu}"][nom] for nom in patrons},
            "comptes": comptes,
            "enrichissements": enrichissements(fr["actifs"], fr["leurres"]),
            "retenu": nom_jeu == parametres["jeu_retenu"],
        }

    retenu = resultats[parametres["jeu_retenu"]]
    return {
        "schema": "criblage/manifeste-comptage-motifs/1",
        "objet": "comptage chimique de motifs électrophiles — ni réglage, ni décision",
        "cible": cible,
        "role": role,
        "source": {
            "jeu_de_reference": str((REFERENCES / cible).relative_to(RACINE)),
            "sha256_manifeste_reference": empreinte_fichier(manifeste_reference),
            "sha256_actifs": empreinte_fichier(REFERENCES / cible / "actifs.smi"),
            "sha256_leurres": empreinte_fichier(REFERENCES / cible / "leurres.smi"),
        },
        "decisions_appliquees": configuration["decisions_arretees"],
        "jeu_retenu": parametres["jeu_retenu"],
        "par_jeu_de_patrons": resultats,
        "resume_du_jeu_retenu": {
            cle: retenu["enrichissements"][cle]
            for cle in ("warhead", "acide", "warhead_et_acide")
        },
        "dependance_a_la_definition": {
            "warhead_actifs_pourcent": {
                nom: r["enrichissements"]["warhead"]["actifs_pourcent"]
                for nom, r in resultats.items()
            },
            "warhead_leurres_pourcent": {
                nom: r["enrichissements"]["warhead"]["leurres_pourcent"]
                for nom, r in resultats.items()
            },
            "commentaire": (
                "L'écart entre les deux jeux de patrons ne vient pas des données "
                "mais de la définition. C'est la raison pour laquelle les deux sont "
                "versionnés : un chiffre qui change avec sa définition ne peut "
                "entrer au protocole qu'accompagné d'elle."
            ),
        },
        "limites_declarees": [
            "Une présence de sous-structure est un INDICE de mécanisme covalent, "
            "non une démonstration. Le comptage ne dit rien du mécanisme réel "
            "d'une molécule donnée.",
            "Le comptage porte sur les effectifs BRUTS des fichiers distribués, "
            "sans agrégation par parente : il ne partage donc pas le dénominateur "
            "des métriques du verdict, et ne s'y compare pas directement.",
            "Les deux jeux de patrons sont comptés ; seul celui déclaré "
            "« jeu_retenu » fournit le résultat. Changer ce champ change le "
            "résultat sans changer les données.",
        ],
        "provenance": Provenance(
            script=Path(__file__), graine=None,
            motif_graine="comptage déterministe : aucun tirage aléatoire",
            configurations=[CONFIG, GEL],
        ).en_dict(),
    }


def analyser_arguments(connues: list[str]) -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description="Compte les motifs électrophiles sur les jeux de référence. "
                    "Les patrons sont déclarés dans config/comptage_motifs.json."
    )
    analyseur.add_argument("--cibles", nargs="+", metavar="CIBLE", default=None,
                           help=f"sous-ensemble à traiter (connues : {', '.join(connues)})")
    return analyseur.parse_args()


def principal() -> Conclusion:
    gel = charger_gel()
    verifier_accord_avec_le_gel(gel)
    configuration = charger_configuration()
    connues = cibles_du_gel(gel)
    arguments = analyser_arguments(sorted(connues))

    demandees = arguments.cibles or sorted(connues)
    inconnues = [c for c in demandees if c not in connues]
    if inconnues:
        raise ErreurConfiguration(
            f"cible(s) inconnue(s) du gel : {', '.join(inconnues)}")

    rapport: dict[str, Any] = {
        "objet": "comptage de motifs électrophiles — ni réglage, ni décision",
        "jeu_retenu": configuration["parametres"]["jeu_retenu"],
        "cibles": {},
    }
    codes: list[int] = []

    for cible in demandees:
        print(f"\n--- {cible} ({connues[cible]}) ---")
        try:
            contenu = compter_cible(cible, connues[cible], configuration)
        except Echec as echec:
            print(str(echec), file=sys.stderr)
            codes.append(echec.code)
            rapport["cibles"][cible] = echec.en_dict()
            continue

        mf.ecrire(SORTIE / cible, contenu)
        rapport["cibles"][cible] = {"conclu": True, **contenu}
        for nom, bloc in contenu["par_jeu_de_patrons"].items():
            e = bloc["enrichissements"]
            marque = " (RETENU)" if bloc["retenu"] else ""
            print(f"  patrons {nom}{marque} :")
            for cle, libelle in (("warhead", "au moins un warhead"),
                                 ("acide", "acide carboxylique"),
                                 ("warhead_et_acide", "warhead + acide")):
                b = e[cle]
                print(f"     {libelle:22s} actifs {b['actifs_pourcent']:>6.2f} %  "
                      f"leurres {b['leurres_pourcent']:>6.2f} %  "
                      f"enrichissement {b['enrichissement']}")

    code = plus_grave(codes)
    rapport["code_retour"] = code
    sortie = dossier_de_resultat("comptage_motifs",
                                 empreinte_config=empreinte_fichier(CONFIG))
    Provenance(script=Path(__file__), graine=None,
               motif_graine="comptage déterministe : aucun tirage aléatoire",
               configurations=[CONFIG, GEL]).ecrire(sortie)
    ecrire_json(sortie / "rapport.json", rapport)
    print(f"\nrapport : {sortie.relative_to(RACINE)}/rapport.json")

    if code != 0:
        echouees = [c for c, b in rapport["cibles"].items() if not b.get("conclu")]
        raise ErreurConformite(
            f"comptage incomplet : {len(echouees)} cible(s) ({', '.join(echouees)})")

    return Conclusion(
        verdict="MOTIFS_COMPTES",
        message=(
            f"{len(demandees)} cible(s) comptée(s), jeu de patrons "
            f"« {configuration['parametres']['jeu_retenu']} » retenu. Comptage "
            "chimique antérieur à tout amarrage : il ne règle rien et ne décide rien."
        ),
        favorable=True,
        details={"cibles": demandees},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
