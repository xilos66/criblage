#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Étape 1 — Préparation de la cible : récepteur, boîte d'amarrage, site.

Produit par cible, dans `data/cible/<cible>/` :

- `recepteur_source.pdb` et `ligand_cristallise.mol2`, tels que téléchargés ;
- `recepteur_normalise.pdb`, la seule entrée réellement donnée à Meeko ;
- `recepteur.pdbqt`, converti par Meeko ;
- `MANIFESTE.json`, qui porte empreintes, provenance, décisions appliquées,
  centre et dimensions de boîte effectifs, et résidus du site. `site.json` y est
  fondu : le site de liaison n'a pas de fichier propre.

Aucune URL n'est codée en dur, et **aucun paramètre ne s'ajuste en ligne de
commande** : tout est déclaré dans `config/preparation_cible.json`, dont
l'empreinte est consignée. Une option qui modifierait un paramètre ferait que
l'empreinte de configuration ne décrirait plus le passage — les deux seules
options portent sur ce qui est traité, jamais sur la manière.

Deux contrôles sont dans le code, non en commentaire :

1. **Conservation des atomes.** Le compte par élément est recalculé après
   normalisation, puis après conversion PDBQT, et confronté au fichier source
   ainsi qu'à la composition déclarée pour la cible (1 710 atomes lourds et 350
   hydrogènes pour `esr1`). Tout écart arrête le script en code CONFORMITE.
2. **Auto-amarrage.** Le ligand cristallin est ré-amarré dans la boîte produite
   et le RMSD consigné au manifeste. Le seuil de 2 Å est un critère d'ALERTE :
   il est écrit, affiché et porté au verdict, il ne change pas le code retour.
   Un diagnostic qui arrêterait `aces` ou `casp3` déciderait de leur sort au vu
   d'une mesure faite sur elles, ce qui est un réglage sur cible d'évaluation
   (§10.1). Il signale, il ne décide pas. En revanche l'impossibilité de rendre
   le diagnostic — Vina absente, aucune pose — sort en code non nul : c'est une
   absence de diagnostic, pas un diagnostic défavorable.

Codes retour : voir `codes_retour` du gel et `src/criblage/erreurs.py`.
Une préparation partielle ne sort jamais en 0.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.cible import (  # noqa: E402
    autoamarrage,
    corrections,
    manifeste as mf,
    pdbqt,
    structure,
)
from criblage.cible.boite import (  # noqa: E402
    construire_boite,
    lire_ligand_mol2,
    residus_proches,
)
from criblage.cible.configuration import CHEMIN as CONFIG, charger  # noqa: E402
from criblage.erreurs import (  # noqa: E402
    Conclusion,
    DonneeIntrouvable,
    Echec,
    ErreurConfiguration,
    ErreurConformite,
    ErreurDiscipline,
    ErreurIntegrite,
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
    empreinte_fichier,
)

CIBLES = RACINE / "data" / "cible"
GEL = RACINE / "protocoles" / "07_validation.gel.json"

DELAI_RESEAU = 120
AGENT = "criblage/01_preparer_cible (preparation de structures publiques)"

RECEPTEUR_SOURCE = "recepteur_source.pdb"
RECEPTEUR_CORRIGE = "recepteur_corrige.pdb"
RECEPTEUR_NORMALISE = "recepteur_normalise.pdb"
RECEPTEUR_PDBQT = "recepteur.pdbqt"
LIGAND_SOURCE = "ligand_cristallise.mol2"
LIGAND_PDBQT = "ligand_cristallise.pdbqt"


# --------------------------------------------------------------------------
# Récupération
# --------------------------------------------------------------------------

def telecharger(url: str, destination: Path) -> str:
    """Télécharge vers `destination`. Retourne l'empreinte de la charge brute.

    Reprise de `scripts/00_acquerir_references.py`. La duplication est assumée :
    les deux scripts sont autonomes, et un module commun ferait dépendre
    l'acquisition de références de la préparation de cibles.
    """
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
    return hashlib.sha256(charge).hexdigest()


def obtenir(cible: Any, dossier: Path, hors_ligne: bool) -> str | None:
    """Amène `recepteur_source.pdb` et `ligand_cristallise.mol2` dans le dossier."""
    attendus = (
        (RECEPTEUR_SOURCE, cible.url_recepteur, cible.sha256_attendu_recepteur,
         "récepteur"),
        (LIGAND_SOURCE, cible.url_ligand, cible.sha256_attendu_ligand,
         "ligand co-cristallisé"),
    )

    if hors_ligne:
        absents = [nom for nom, _, _, _ in attendus if not (dossier / nom).is_file()]
        if absents:
            raise DonneeIntrouvable(
                f"{cible.nom} : mode hors ligne, fichiers absents : "
                f"{', '.join(absents)}"
            )
        return None

    for nom, url, attendue, etiquette in attendus:
        if not url:
            raise DonneeIntrouvable(
                f"{cible.nom} : URL du {etiquette} non déclarée",
                remede=f"renseigner l'URL dans {CONFIG.relative_to(RACINE)} ; "
                       "le script ne fabrique aucune URL (§4)",
            )
        empreinte = telecharger(url, dossier / nom)
        if attendue and attendue != empreinte:
            raise ErreurIntegrite(
                f"{cible.nom} : empreinte du {etiquette} non conforme",
                details={"attendue": attendue, "obtenue": empreinte, "url": url},
            )
    return dt.date.today().isoformat()


# --------------------------------------------------------------------------
# Discipline (§10)
# --------------------------------------------------------------------------

def evaluer_discipline(cible: Any, parametres: Any) -> dict[str, Any]:
    """Consigne la question de portée du §10, sans la trancher dans le code.

    Le gel pose que les paramètres des étapes 1 à 6 sont « figés et empreints
    avant tout passage » sur cible d'étalonnage. Deux lectures :

    - « passage » = passage d'évaluation produisant un verdict, auquel cas
      préparer la cible n'en est pas un, l'étape 1 n'écrivant aucune AUC ;
    - « passage » = toute exécution sur la cible, auquel cas préparer `aces` ou
      `casp3` avant le réglage de m est déjà interdit.

    Le script retient la première pour ne pas bloquer, et **écrit qu'il l'a
    retenue sans qu'elle soit consignée au journal**. Trancher appartient à
    l'utilisateur, pas au code ; absorber la question en silence serait pire que
    l'une ou l'autre lecture.
    """
    provisoire = parametres.marge_statut_provisoire
    etalonnage = cible.role == "etalonnage"
    consignee = parametres.interpretation_journal
    a_trancher = provisoire and etalonnage and not consignee
    return {
        "role_cible": cible.role,
        "marge_statut": "provisoire_non_reglee" if provisoire else "reglee",
        "preparation_anterieure_au_reglage_de_m": provisoire,
        "a_trancher": a_trancher,
        "interpretation_retenue": (
            "« Passage » désigne une exécution produisant un verdict ; l'étape 1 "
            "n'en produit aucun. Une préparation de cible d'étalonnage antérieure "
            "au réglage de m est donc admise."
        ) if (provisoire and etalonnage) else "",
        "interpretation_consignee_au_journal": consignee,
        "question": (
            "Préparation d'une cible d'étalonnage alors que m n'est pas réglée. "
            "Le gel exige des paramètres « figés et empreints avant tout passage » "
            "sur cible d'étalonnage ; il ne dit pas si une préparation est un "
            "passage. Interprétation retenue ici : non, l'étape 1 ne produit aucun "
            "verdict. Cette interprétation N'EST PAS consignée au journal à ce "
            "jour." if a_trancher else ""
        ),
        "consequence": (
            "La boîte produite est à refaire une fois m réglé sur esr1."
            if provisoire else "—"
        ),
    }


# --------------------------------------------------------------------------
# Préparation d'une cible
# --------------------------------------------------------------------------

def preparer(cible: Any, configuration: Any, hors_ligne: bool,
             dossier_resultat: Path) -> dict[str, Any]:
    parametres = configuration.parametres
    dossier = CIBLES / cible.nom
    dossier.mkdir(parents=True, exist_ok=True)
    travail = dossier_resultat / cible.nom

    date = obtenir(cible, dossier, hors_ligne)

    # 1. Boîte d'abord : elle est le garde-fou des corrections, qui ne peuvent
    #    toucher aucun atome situé à l'intérieur.
    atomes_ligand = lire_ligand_mol2(dossier / LIGAND_SOURCE)
    boite = construire_boite(
        atomes_ligand, parametres.marge, parametres.atomes_ligand,
        parametres.dimension_max,
    )

    # 2. Corrections déclarées, bornées et vérifiées par le code.
    if cible.corrections:
        releve_corrections = corrections.appliquer(
            dossier / RECEPTEUR_SOURCE, dossier / RECEPTEUR_CORRIGE,
            cible.corrections, boite,
        )
        entree_normalisation = dossier / RECEPTEUR_CORRIGE
    else:
        releve_corrections = corrections.non_appliquees()
        entree_normalisation = dossier / RECEPTEUR_SOURCE

    # 3. Normalisation, purement additive, vérifiée après écriture sur le disque.
    releve_normalisation = structure.normaliser(
        entree_normalisation, dossier / RECEPTEUR_NORMALISE
    )
    atomes_source = structure.lire_pdb(dossier / RECEPTEUR_SOURCE)
    atomes_corriges = structure.lire_pdb(entree_normalisation)
    atomes_normalises = structure.lire_pdb(dossier / RECEPTEUR_NORMALISE)
    composition_normalisation = structure.controler_composition(
        atomes_corriges, atomes_normalises, cible.composition_attendue,
        etiquette_source="recepteur_corrige" if cible.corrections
        else "recepteur_source",
        etiquette_produit="recepteur_normalise",
    )
    releve_corrections["bilan_atomique"] = _bilan_corrections(
        atomes_source, atomes_corriges, releve_corrections
    )

    # 4. Conversion PDBQT, puis même contrôle de conservation sur le produit.
    conversion = pdbqt.convertir(
        parametres.commande_recepteur, dossier / RECEPTEUR_NORMALISE,
        dossier / RECEPTEUR_PDBQT, f"{cible.nom} : récepteur",
    )
    conversion["version_meeko"] = pdbqt.version_meeko()
    atomes_pdbqt, pseudo = pdbqt.lire_atomes_pdbqt(dossier / RECEPTEUR_PDBQT)
    composition_pdbqt = structure.controler_composition(
        atomes_normalises, atomes_pdbqt, cible.composition_attendue,
        etiquette_source="recepteur_normalise", etiquette_produit="recepteur_pdbqt",
    )
    composition_pdbqt["pseudo_atomes"] = sorted(set(pseudo)) or None
    composition_pdbqt["portee"] = (
        "Établit que Meeko n'a ni perdu ni inventé d'atome, donc qu'elle n'a pas "
        "re-protoné. N'établit pas que le typage AutoDock soit correct."
    )

    # 5. Site, relevé sur le récepteur effectivement préparé.
    site = residus_proches(
        atomes_normalises, atomes_ligand, parametres.rayon_site, parametres.atomes_site
    )

    # 6. Contrôle d'auto-amarrage : il signale, il ne décide pas.
    if parametres.controle.actif:
        pdbqt.convertir(
            parametres.commande_ligand, dossier / LIGAND_SOURCE,
            travail / LIGAND_PDBQT, f"{cible.nom} : ligand co-cristallisé",
        )
        controle = autoamarrage.controler(
            dossier / RECEPTEUR_PDBQT, travail / LIGAND_PDBQT, boite,
            parametres.controle, travail,
        )
    else:
        controle = autoamarrage.non_effectue(
            "désactivé par configuration (parametres.controle_autoamarrage.actif)"
        )

    # 7. Manifeste. Non écrit, il fait échouer le passage.
    discipline = evaluer_discipline(cible, parametres)
    graine = parametres.controle.graine if parametres.controle.actif else None
    provenance = Provenance(
        script=Path(__file__),
        graine=graine,
        motif_graine=None if graine is not None else (
            "préparation déterministe ; le seul tirage aléatoire de l'étape est "
            "le contrôle d'auto-amarrage, désactivé pour ce passage"
        ),
        configurations=[CONFIG, GEL],
    ).en_dict()

    contenu = mf.construire(
        cible=cible,
        mode="hors_ligne" if hors_ligne else "telechargement",
        date_telechargement=date,
        fichiers=mf.empreintes(dossier, [
            RECEPTEUR_SOURCE,
            *([RECEPTEUR_CORRIGE] if cible.corrections else []),
            LIGAND_SOURCE, RECEPTEUR_NORMALISE, RECEPTEUR_PDBQT,
        ]),
        corrections=releve_corrections,
        decisions=configuration.decisions,
        parametres=parametres.en_dict(),
        normalisation=releve_normalisation,
        composition_normalisation=composition_normalisation,
        conversion=conversion,
        composition_pdbqt=composition_pdbqt,
        boite=boite.en_dict(),
        residus=site,
        controle_autoamarrage=controle,
        discipline=discipline,
        provenance=provenance,
    )
    mf.ecrire(dossier, contenu)
    return contenu


# --------------------------------------------------------------------------
# Affichage
# --------------------------------------------------------------------------

def _bilan_corrections(atomes_source: list[Any], atomes_corriges: list[Any],
                       releve: dict[str, Any]) -> dict[str, Any]:
    """Écart atomique entre le fichier distribué et le fichier corrigé.

    Contrôle indépendant de celui du module de correction : il compte, là où
    l'autre compare des ensembles d'enregistrements. Un écart entre les deux
    signalerait un bug de l'un des deux.
    """
    avant = structure.composition(atomes_source)
    apres = structure.composition(atomes_corriges)
    ecart_h = apres["n_hydrogenes"] - avant["n_hydrogenes"]
    ecart_lourds = apres["n_atomes_lourds"] - avant["n_atomes_lourds"]

    if ecart_lourds != 0:
        raise ErreurConformite(
            f"correction : {abs(ecart_lourds)} atome(s) lourd(s) d'écart entre le "
            "fichier distribué et le fichier corrigé",
            remede="l'exception ne porte que sur des hydrogènes de thiol",
        )
    if ecart_h != -releve["n_atomes_retires"]:
        raise ErreurConformite(
            f"correction : {-ecart_h} hydrogène(s) disparu(s) pour "
            f"{releve['n_atomes_retires']} retrait(s) validé(s)",
            remede="les deux comptes doivent coïncider ; l'écart est un bug",
        )
    return {
        "distribue": avant,
        "corrige": apres,
        "ecart_hydrogenes": ecart_h,
        "ecart_atomes_lourds": ecart_lourds,
    }


def afficher(contenu: dict[str, Any]) -> None:
    composition = contenu["composition"]["recepteur_normalise"]
    boite = contenu["site"]["boite"]
    controle = contenu["controle_autoamarrage"]

    print(f"  récepteur : {composition['n_atomes']} atomes "
          f"({composition['n_atomes_lourds']} lourds, "
          f"{composition['n_hydrogenes']} H) — conservés après normalisation "
          "et conversion")
    if contenu["corrections"]["appliquees"]:
        bilan = contenu["corrections"]["bilan_atomique"]
        print(f"  CORRIGÉ : {contenu['corrections']['n_atomes_retires']} atome(s) "
              f"retiré(s), {contenu['corrections']['n_atomes_deplaces']} déplacé(s) "
              f"— {bilan['ecart_hydrogenes']:+d} H, "
              f"{bilan['ecart_atomes_lourds']:+d} lourd(s)")
        for c in contenu["corrections"]["corrections"]:
            print(f"     {c['type']} — hors boîte d'au moins "
                  f"{c['distance_minimale_a_la_boite_angstroms']} Å")
    print(f"  colonne élément : {contenu['normalisation']['n_colonnes_element_completees']} "
          f"complétée(s), "
          f"{contenu['normalisation']['n_colonnes_element_deja_renseignees']} "
          "déjà renseignée(s)")
    centre = boite["centre"]
    dimensions = boite["dimensions"]
    print(f"  boîte : centre ({centre['x']}, {centre['y']}, {centre['z']}) "
          f"— {dimensions['x']} × {dimensions['y']} × {dimensions['z']} Å "
          f"(m = {boite['marge_m_angstroms']})")
    print(f"  marge effective minimale : {boite['marge_effective_minimale']} Å")
    print(f"  site : {contenu['site']['residus']['n_residus']} résidus à moins de "
          f"{contenu['site']['residus']['rayon_angstroms']} Å")

    if controle.get("effectue"):
        print(f"  auto-amarrage : RMSD {controle['rmsd_pose_classee_1_angstroms']} Å "
              f"(pose 1, exhaustivité {controle['exhaustivite']}, "
              f"{controle['methode_rmsd']})")
    else:
        print("  auto-amarrage : non effectué")

    for alerte in contenu["alertes"]:
        print(f"  ALERTE [{alerte['objet']}] {alerte['message']}")


# --------------------------------------------------------------------------
# Point d'entrée
# --------------------------------------------------------------------------

def analyser_arguments(connues: list[str]) -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description=(
            "Prépare les cibles (étape 1). Aucun paramètre ne s'ajuste ici : "
            "tout est déclaré dans config/preparation_cible.json, dont "
            "l'empreinte est consignée au manifeste."
        )
    )
    analyseur.add_argument("--cibles", nargs="+", metavar="CIBLE", default=None,
                           help=f"sous-ensemble à traiter (connues : {', '.join(connues)})")
    analyseur.add_argument("--hors-ligne", action="store_true",
                           help="ne télécharge rien ; prépare à partir des fichiers présents")
    return analyseur.parse_args()


def principal() -> Conclusion:
    gel = charger_gel()
    verifier_accord_avec_le_gel(gel)
    configuration = charger(gel)
    connues = sorted(configuration.cibles)
    arguments = analyser_arguments(connues)

    demandees = arguments.cibles or connues
    inconnues = [c for c in demandees if c not in configuration.cibles]
    if inconnues:
        raise ErreurConfiguration(
            f"cible(s) non déclarée(s) : {', '.join(inconnues)}",
            remede=f"cibles déclarées : {', '.join(connues)}",
        )

    sortie = dossier_de_resultat(
        "preparation_cible", empreinte_config=empreinte_fichier(CONFIG)
    )
    rapport: dict[str, Any] = {
        "mode": "hors_ligne" if arguments.hors_ligne else "telechargement",
        "marge_boite_angstroms": configuration.parametres.marge,
        "marge_statut": configuration.parametres.en_dict()["marge_statut"],
        "cibles": {},
    }
    codes: list[int] = []
    alertes: list[str] = []
    alertes_detaillees: list[dict[str, Any]] = []
    n_consignees = 0

    for nom in demandees:
        cible = configuration.cible(nom)
        print(f"\n--- {nom} ({cible.role}) ---")
        try:
            contenu = preparer(cible, configuration, arguments.hors_ligne, sortie)
        except Echec as echec:
            print(str(echec), file=sys.stderr)
            codes.append(echec.code)
            rapport["cibles"][nom] = echec.en_dict()
            continue

        afficher(contenu)
        alertes.extend(f"{nom} : {a['message']}" for a in contenu["alertes"])
        alertes_detaillees.extend(contenu["alertes"])
        n_consignees += consigner("1 — préparation cible", nom, contenu["alertes"])
        rapport["cibles"][nom] = {
            "conclu": True,
            "manifeste": str((CIBLES / nom / mf.NOM).relative_to(RACINE)),
            "boite": contenu["site"]["boite"],
            "n_residus_site": contenu["site"]["residus"]["n_residus"],
            "rmsd_autoamarrage": contenu["controle_autoamarrage"].get(
                "rmsd_pose_classee_1_angstroms"
            ),
            "alertes": contenu["alertes"],
        }

    code = plus_grave(codes)
    rapport["alertes"] = alertes
    rapport["n_alertes_consignees_au_registre"] = n_consignees
    rapport["registre_des_alertes"] = "journal/alertes.md"
    rapport["code_retour"] = code

    Provenance(
        script=Path(__file__),
        graine=(configuration.parametres.controle.graine
                if configuration.parametres.controle.actif else None),
        motif_graine=(None if configuration.parametres.controle.actif else
                      "contrôle d'auto-amarrage désactivé : aucun tirage aléatoire"),
        configurations=[CONFIG, GEL],
    ).ecrire(sortie)
    ecrire_json(sortie / "rapport.json", rapport)
    print(f"\nrapport : {sortie.relative_to(RACINE)}/rapport.json")

    if code != 0:
        _echec_agrege(code, rapport)

    return Conclusion(
        verdict="PREPAREE",
        message=(
            f"{len(demandees)} cible(s) préparée(s)."
            + (f" {len(alertes)} alerte(s), aucune bloquante." if alertes else "")
            + (" m est provisoire : les boîtes sont à refaire une fois le balayage "
               "fait sur esr1."
               if configuration.parametres.marge_statut_provisoire else
               f" m = {configuration.parametres.marge} Å, réglée "
               f"({configuration.parametres.reglage_journal}).")
        ),
        favorable=True,
        details={"cibles": demandees, "alertes": alertes,
                 "alertes_detaillees": alertes_detaillees},
    )


def _echec_agrege(code: int, rapport: dict[str, Any]) -> None:
    """Relève l'échec le plus grave rencontré, avec son code du gel."""
    from criblage import erreurs

    classes = {
        erreurs.DONNEE_INTROUVABLE: DonneeIntrouvable,
        erreurs.CONFORMITE: ErreurConformite,
        erreurs.INTEGRITE: ErreurIntegrite,
        erreurs.CONFIGURATION: ErreurConfiguration,
        erreurs.DISCIPLINE: ErreurDiscipline,
    }
    echouees = [c for c, bloc in rapport["cibles"].items() if not bloc.get("conclu")]
    raise classes.get(code, Echec)(
        f"préparation incomplète : {len(echouees)} cible(s) non préparée(s) "
        f"({', '.join(echouees)})",
        remede="voir le rapport ; une cible sans MANIFESTE.json n'est pas préparée "
               "et ne doit pas être consommée par l'étape suivante",
        details={"cibles_en_echec": echouees},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
