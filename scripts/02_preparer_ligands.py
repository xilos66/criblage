#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Étape 2 — Préparation des ligands : conformère unique, puis PDBQT.

Produit par cible et par jeu, dans `data/ligands/<cible>/<jeu>/` :

- `conformeres.sdf`, un conformère par molécule ;
- `pdbqt/<nom_fichier>.pdbqt`, un fichier par état, écrit par Meeko. Le nom
  est l'identifiant DUD-E, suffixé « __etatN » lorsque celui-ci porte
  plusieurs états d'ionisation ou plusieurs stéréoisomères ;
- `MANIFESTE.json`, qui porte empreintes, provenance, décisions appliquées,
  conservation des molécules, échecs consignés et tirage du sous-échantillon.

`<jeu>` vaut `complet` ou `sous_echantillon_3_1`. Le second sert au diagnostic
du §8 et au réglage de `m` ; il ne sert **jamais** à produire une AUC
opposable, que le gel calcule sur les effectifs bruts du jeu complet.

Comme à l'étape 1, aucun paramètre ne s'ajuste en ligne de commande : les deux
options portent sur ce qui est traité, jamais sur la manière. Une option qui
modifierait un paramètre ferait que l'empreinte de configuration consignée au
manifeste ne décrirait plus le passage.

Deux contrôles sont dans le code, non en commentaire :

1. **Conservation des molécules.** `lues = préparées + échecs`, par classe, et
   les effectifs lus sont confrontés à ceux que l'étape 0 a consignés pour la
   même cible. Un écart arrête le script en code CONFORMITE. Une molécule qui
   disparaîtrait sans être comptée fausserait le dénominateur des métriques.
2. **Asymétrie des échecs.** L'écart de taux d'échec entre actifs et leurres
   est mesuré et comparé au seuil que le gel pose pour les échecs d'amarrage.
   C'est un critère d'ALERTE : il est consigné et porté au verdict, il ne
   change pas le code retour.

Un échec d'engendrement n'est jamais une exclusion (§5) : la molécule est
consignée avec son motif et compte aux effectifs.

Codes retour : voir `codes_retour` du gel et `src/criblage/erreurs.py`.
Une préparation partielle ne sort jamais en 0.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.cible import pdbqt  # noqa: E402
from criblage.ligands import conformeres, echantillon  # noqa: E402
from criblage.ligands import manifeste as mf  # noqa: E402
from criblage.ligands.configuration import CHEMIN as CONFIG, charger  # noqa: E402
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
from criblage.alertes import consigner  # noqa: E402
from criblage.provenance import (  # noqa: E402
    Provenance,
    dossier_de_resultat,
    ecrire_json,
    empreinte_arborescence,
    empreinte_fichier,
)

REFERENCES = RACINE / "data" / "reference"
LIGANDS = RACINE / "data" / "ligands"
GEL = RACINE / "protocoles" / "07_validation.gel.json"

SDF = "conformeres.sdf"
INDEX = "molecules.json"
DOSSIER_PDBQT = "pdbqt"
JEUX = ("complet", "sous-echantillon")


def cibles_du_gel(gel: dict[str, Any]) -> dict[str, str]:
    """Cibles d'étalonnage, plus la cible de développement. Le gel fait foi.

    Reprise à l'identique de `scripts/00_acquerir_references.py`, qui n'est pas
    importable depuis `src/`. La duplication est assumée et signalée.
    """
    connues = {cle: "etalonnage" for cle in gel.get("cibles", {})}
    developpement = gel.get("discipline_evaluation", {}).get("cible_developpement")
    if developpement:
        connues[developpement] = "developpement"
    return connues


def manifeste_reference(cible: str) -> dict[str, Any]:
    """Manifeste de l'étape 0. Sans lui, le jeu n'est pas traçable."""
    chemin = REFERENCES / cible / "MANIFESTE.json"
    if not chemin.is_file():
        raise DonneeIntrouvable(
            f"{cible} : manifeste d'acquisition absent ({chemin.relative_to(RACINE)})",
            remede=(
                "l'étape 2 refuse de consommer un jeu que l'étape 0 n'a pas "
                "consigné : sans manifeste, ni la source ni les effectifs ne sont "
                "établis. Lancer scripts/00_acquerir_references.py."
            ),
        )
    try:
        return json.loads(chemin.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurConformite(f"{cible} : manifeste d'acquisition illisible : {e}") from e


# --------------------------------------------------------------------------
# Préparation d'une cible
# --------------------------------------------------------------------------

def preparer(cible: str, role: str, configuration: Any, jeu: str,
             gel: dict[str, Any]) -> dict[str, Any]:
    parametres = configuration.parametres
    reference = manifeste_reference(cible)

    molecules = (
        conformeres.lire_jeu(REFERENCES / cible / "actifs.smi", "actif")
        + conformeres.lire_jeu(REFERENCES / cible / "leurres.smi", "leurre")
    )
    molecules, etats = conformeres.attribuer_noms(molecules)

    effectifs_source = {
        "actif": sum(1 for m in molecules if m.classe == "actif"),
        "leurre": sum(1 for m in molecules if m.classe == "leurre"),
    }

    # Sous-échantillonnage avant tout calcul : engendrer des conformères qu'on
    # écarterait ensuite serait dépenser le budget pour rien.
    if jeu == "sous-echantillon":
        tirage = echantillon.tirer(
            [m.identifiant for m in molecules if m.classe == "actif"],
            [m.identifiant for m in molecules if m.classe == "leurre"],
            parametres.sous_echantillon.ratio, parametres.sous_echantillon.graine,
        )
        retenus = set(tirage["actifs"]) | set(tirage["leurres"])
        molecules = [m for m in molecules if m.identifiant in retenus]
        # Le nommage est refait sur le jeu réduit : un parent dont un seul
        # état survivrait au tirage n'existe pas — ils entrent tous ou
        # aucun — mais les comptes d'états doivent porter sur ce qui est
        # effectivement préparé, non sur le jeu entier.
        molecules, etats = conformeres.attribuer_noms(molecules)
        nom_jeu = f"sous_echantillon_{parametres.sous_echantillon.ratio}_1"
        effectifs_reference = None
    else:
        tirage = echantillon.non_applique("jeu complet demandé")
        nom_jeu = "complet"
        effectifs_reference = {
            "actif": reference["n_actifs"], "leurre": reference["n_leurres"],
        }

    dossier = LIGANDS / cible / nom_jeu
    dossier.mkdir(parents=True, exist_ok=True)

    n_lues = {
        "actif": sum(1 for m in molecules if m.classe == "actif"),
        "leurre": sum(1 for m in molecules if m.classe == "leurre"),
    }
    print(f"  {sum(n_lues.values())} molécule(s) à préparer "
          f"({n_lues['actif']} actifs, {n_lues['leurre']} leurres)")

    preparees: list[Any] = []
    echecs: list[Any] = []
    for numero, molecule in enumerate(molecules, 1):
        resultat = conformeres.preparer(molecule, parametres)
        if isinstance(resultat, conformeres.EchecMolecule):
            echecs.append(resultat)
        else:
            preparees.append(resultat)
        if numero % 500 == 0 or numero == len(molecules):
            print(f"    {numero}/{len(molecules)} — {len(echecs)} échec(s)")

    if not preparees:
        raise ErreurConformite(
            f"{cible} : aucun conformère engendré sur {len(molecules)} molécule(s)",
            remede="ce n'est pas un taux d'échec, c'est une incapacité à conclure",
        )

    conservation = mf.controler_conservation(n_lues, preparees, echecs,
                                             effectifs_reference)
    asymetrie = mf.ecart_taux_echec(
        conservation,
        gel.get("traitement", {}).get(
            "seuil_alerte_ecart_echec_actifs_leurres_points", 5.0),
    )

    n_ecrits = conformeres.ecrire_sdf(preparees, dossier / SDF)
    if n_ecrits != len(preparees):
        raise ErreurConformite(
            f"{cible} : {len(preparees)} conformère(s) préparé(s), {n_ecrits} écrit(s)"
        )

    # Index des molécules préparées. L'amarrage a besoin de la correspondance
    # « nom de fichier → identifiant de parente, classe » ; la lire du SDF
    # obligerait l'étape 4 à dépendre de RDKit, et la reconstruire à partir des
    # noms de fichier supposerait de savoir défaire le suffixe « __etatN ».
    ecrire_json(dossier / INDEX, {
        "schema": "criblage/index-ligands/1",
        "cible": cible,
        "jeu": nom_jeu,
        "n_molecules": len(preparees),
        "unite_d_agregation": "identifiant",
        "commentaire": (
            "« identifiant » est celui de la molécule parente, tel que DUD-E le "
            "distribue, et c'est lui qui sert à l'agrégation (interprétation du "
            "2026-09-28). « nom_fichier » ne nomme qu'un fichier."
        ),
        "molecules": [p.en_dict() for p in preparees],
    })

    n_retires = _vider_pdbqt(dossier / DOSSIER_PDBQT)
    conversion = pdbqt.convertir(
        parametres.commande_ligands, dossier / SDF, dossier / DOSSIER_PDBQT,
        f"{cible} : ligands", sortie_est_un_dossier=True,
    )
    conversion["n_pdbqt_anterieurs_retires"] = n_retires
    conversion["version_meeko"] = pdbqt.version_meeko()
    conversion.update(_controler_pdbqt(dossier / DOSSIER_PDBQT, preparees, cible))

    from collections import Counter
    statuts = Counter(p.statut_optimisation for p in preparees)
    optimisation = {
        "champ_de_force": parametres.champ_de_force,
        "politique": parametres.si_optimisation_impossible,
        "max_iterations": parametres.max_iterations_mmff,
        "n_optimisees": sum(1 for p in preparees if p.optimisee),
        "n_non_optimisees": sum(1 for p in preparees if not p.optimisee),
        "par_statut": dict(sorted(statuts.items())),
        "n_geometrie_etkdg_brute": statuts.get("sans_parametres", 0)
        + statuts.get("erreur", 0),
        "motifs": sorted({p.motif_non_optimisee for p in preparees
                          if p.motif_non_optimisee}),
        "commentaire_statuts": (
            "« non_convergee » ne signifie pas « non optimisée » : la molécule a "
            "subi le nombre d'itérations demandé sans atteindre le critère de "
            "convergence, et sa géométrie n'est pas celle d'ETKDG brut. Seuls "
            "« sans_parametres » et « erreur » laissent la géométrie ETKDG "
            "inchangée, et c'est n_geometrie_etkdg_brute qui les compte."
        ),
    }

    contenu = mf.construire(
        cible=cible, role=role, jeu=nom_jeu,
        fichiers={
            **mf.empreintes(dossier, [SDF, INDEX]),
            DOSSIER_PDBQT: empreinte_arborescence(dossier / DOSSIER_PDBQT, "*.pdbqt"),
        },
        decisions=configuration.decisions,
        parametres=parametres.en_dict(),
        source={
            "cible": cible,
            "jeu_de_reference": str((REFERENCES / cible).relative_to(RACINE)),
            "sha256_manifeste_reference": empreinte_fichier(
                REFERENCES / cible / "MANIFESTE.json"),
            "sha256_actifs": reference.get("sha256_actifs"),
            "sha256_leurres": reference.get("sha256_leurres"),
            "source": reference.get("source"),
            "effectifs_source": effectifs_source,
        },
        etats_et_parents=etats,
        conservation=conservation, asymetrie=asymetrie, optimisation=optimisation,
        conversion=conversion, sous_echantillon=tirage,
        echecs=[e.en_dict() for e in echecs],
        provenance=Provenance(
            script=Path(__file__), graine=parametres.graine_etkdg,
            configurations=[CONFIG, GEL],
            complements={
                "graine_sous_echantillon": parametres.sous_echantillon.graine,
                "commentaire_graines": (
                    "Deux tirages distincts, deux graines distinctes : "
                    "l'embarquement ETKDG et le tirage du sous-échantillon."
                ),
            },
        ).en_dict(),
    )
    mf.ecrire(dossier, contenu)
    return contenu


def _vider_pdbqt(dossier: Path) -> int:
    """Retire les PDBQT d'un passage antérieur. Rend le compte retiré.

    Un fichier laissé par une exécution précédente entrerait dans le criblage
    sans compter parmi les conformères de ce passage : ni le manifeste ni le
    contrôle de correspondance ne le rattacheraient à une molécule lue. Le
    nettoyage est borné aux « *.pdbqt » du dossier et ne descend dans aucun
    sous-dossier.
    """
    if not dossier.is_dir():
        return 0
    anciens = sorted(dossier.glob("*.pdbqt"))
    for fichier in anciens:
        fichier.unlink()
    return len(anciens)


def _controler_pdbqt(dossier: Path, preparees: list[Any],
                     cible: str) -> dict[str, Any]:
    """Un PDBQT par conformère écrit, ni plus ni moins.

    Meeko nomme ses fichiers d'après le titre de l'enregistrement SDF. Une
    molécule sans fichier serait une disparition silencieuse : elle sortirait du
    criblage sans compter comme échec, ce que le §5 interdit.
    """
    produits = {p.stem for p in dossier.glob("*.pdbqt")} if dossier.is_dir() else set()
    attendus = {p.molecule.nom_fichier for p in preparees}
    manquants = sorted(attendus - produits)
    surnumeraires = sorted(produits - attendus)

    if manquants or surnumeraires:
        raise ErreurConformite(
            f"{cible} : {len(manquants)} PDBQT manquant(s) et "
            f"{len(surnumeraires)} surnuméraire(s) pour {len(attendus)} conformère(s)",
            remede=(
                "Meeko nomme ses sorties d'après le titre SDF ; un écart signifie "
                "qu'une molécule est sortie du criblage sans compter comme échec, "
                "ce que le §5 interdit"
            ),
            details={"manquants": manquants[:5], "surnumeraires": surnumeraires[:5]},
        )
    return {
        "n_pdbqt": len(produits),
        "n_conformeres": len(attendus),
        "correspondance_exacte": True,
    }


# --------------------------------------------------------------------------
# Point d'entrée
# --------------------------------------------------------------------------

def afficher(contenu: dict[str, Any]) -> None:
    conservation = contenu["conservation_des_molecules"]
    print(f"  préparées : {conservation['n_preparees']} / {conservation['n_lues']} "
          f"— {conservation['n_echecs']} échec(s) consigné(s), aucune exclusion")
    for classe, bloc in conservation["par_classe"].items():
        print(f"     {classe:7s} {bloc['preparees']:>6d} préparée(s), "
              f"{bloc['echecs']:>4d} échec(s)")
    etats = contenu["etats_et_parents"]
    if etats["n_etats_surnumeraires"]:
        print(f"  états/parentes : {etats['n_etats']} états pour "
              f"{etats['n_parents']} parentes — "
              f"{etats['n_parents_a_plusieurs_etats']} parente(s) à plusieurs "
              f"états, {etats['n_etats_surnumeraires']} état(s) surnuméraire(s)")
    optimisation = contenu["optimisation"]
    print(f"  optimisation {optimisation['champ_de_force']} : "
          + ", ".join(f"{n} {s}" for s, n in optimisation["par_statut"].items())
          + f" ; {optimisation['n_geometrie_etkdg_brute']} en géométrie ETKDG brute")
    print(f"  PDBQT : {contenu['conversion_pdbqt']['n_pdbqt']} fichier(s)")
    tirage = contenu["sous_echantillon"]
    if tirage.get("applique"):
        print(f"  sous-échantillon {tirage['ratio_leurres_par_actif_vise']}:1 — "
              f"{tirage['n_actifs']} actifs, {tirage['n_leurres']} parentes leurres "
              f"(graine {tirage['graine']}, "
              f"empreinte {tirage['sha256_identifiants_retenus'][:12]})")
    for alerte in contenu["alertes"]:
        print(f"  ALERTE [{alerte['objet']}] {alerte['message']}")


def analyser_arguments(connues: list[str]) -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description=(
            "Prépare les ligands (étape 2). Aucun paramètre ne s'ajuste ici : "
            "tout est déclaré dans config/preparation_ligands.json, dont "
            "l'empreinte est consignée au manifeste."
        )
    )
    analyseur.add_argument("--cibles", nargs="+", metavar="CIBLE", default=None,
                           help=f"sous-ensemble à traiter (connues : {', '.join(connues)})")
    analyseur.add_argument("--jeu", choices=JEUX, default="sous-echantillon",
                           help="« sous-echantillon » (défaut, sert au réglage de m "
                                "et au §8) ou « complet » (sert au verdict)")
    return analyseur.parse_args()


def principal() -> Conclusion:
    gel = charger_gel()
    verifier_accord_avec_le_gel(gel)
    configuration = charger()
    connues = cibles_du_gel(gel)
    arguments = analyser_arguments(sorted(connues))

    demandees = arguments.cibles or sorted(connues)
    inconnues = [c for c in demandees if c not in connues]
    if inconnues:
        raise ErreurConfiguration(
            f"cible(s) inconnue(s) du gel : {', '.join(inconnues)}",
            remede=f"cibles du gel : {', '.join(sorted(connues))}",
        )

    sortie = dossier_de_resultat(
        "preparation_ligands", empreinte_config=empreinte_fichier(CONFIG)
    )
    rapport: dict[str, Any] = {"jeu": arguments.jeu, "cibles": {}}
    codes: list[int] = []
    alertes: list[str] = []
    alertes_detaillees: list[dict[str, Any]] = []
    n_consignees = 0

    for cible in demandees:
        print(f"\n--- {cible} ({connues[cible]}, jeu {arguments.jeu}) ---")
        try:
            contenu = preparer(cible, connues[cible], configuration,
                               arguments.jeu, gel)
        except Echec as echec:
            print(str(echec), file=sys.stderr)
            codes.append(echec.code)
            rapport["cibles"][cible] = echec.en_dict()
            continue

        afficher(contenu)
        alertes.extend(f"{cible} : {a['message']}" for a in contenu["alertes"])
        alertes_detaillees.extend(contenu["alertes"])
        n_consignees += consigner("2 — préparation ligands", cible, contenu["alertes"])
        rapport["cibles"][cible] = {
            "conclu": True,
            "jeu": contenu["jeu"],
            "manifeste": str(
                (LIGANDS / cible / contenu["jeu"] / mf.NOM).relative_to(RACINE)),
            "conservation": contenu["conservation_des_molecules"],
            "asymetrie_des_echecs": contenu["asymetrie_des_echecs"],
            "sha256_sous_echantillon": contenu["sous_echantillon"].get(
                "sha256_identifiants_retenus"),
            "alertes": contenu["alertes"],
        }

    code = plus_grave(codes)
    rapport["alertes"] = alertes
    rapport["n_alertes_consignees_au_registre"] = n_consignees
    rapport["registre_des_alertes"] = "journal/alertes.md"
    rapport["code_retour"] = code

    Provenance(
        script=Path(__file__), graine=configuration.parametres.graine_etkdg,
        configurations=[CONFIG, GEL],
    ).ecrire(sortie)
    ecrire_json(sortie / "rapport.json", rapport)
    print(f"\nrapport : {sortie.relative_to(RACINE)}/rapport.json")

    if code != 0:
        _echec_agrege(code, rapport)

    return Conclusion(
        verdict="LIGANDS_PREPARES",
        message=(
            f"{len(demandees)} cible(s) préparée(s), jeu « {arguments.jeu} »."
            + (f" {len(alertes)} alerte(s), aucune bloquante." if alertes else "")
            + (" Le sous-échantillon sert au réglage de m et au §8, jamais à une "
               "AUC opposable." if arguments.jeu == "sous-echantillon" else "")
        ),
        favorable=True,
        details={"cibles": demandees, "jeu": arguments.jeu, "alertes": alertes,
                 "alertes_detaillees": alertes_detaillees},
    )


def _echec_agrege(code: int, rapport: dict[str, Any]) -> None:
    """Relève l'échec le plus grave rencontré, avec son code du gel."""
    from criblage import erreurs

    classes = {
        erreurs.DONNEE_INTROUVABLE: DonneeIntrouvable,
        erreurs.CONFORMITE: ErreurConformite,
        erreurs.CONFIGURATION: ErreurConfiguration,
    }
    echouees = [c for c, bloc in rapport["cibles"].items() if not bloc.get("conclu")]
    raise classes.get(code, Echec)(
        f"préparation incomplète : {len(echouees)} cible(s) non préparée(s) "
        f"({', '.join(echouees)})",
        remede="voir le rapport ; un jeu sans MANIFESTE.json n'est pas préparé et "
               "ne doit pas être consommé par l'étape suivante",
        details={"cibles_en_echec": echouees},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
