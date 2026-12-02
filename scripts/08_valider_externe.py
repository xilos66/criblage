#!/usr/bin/env python3
"""Étape 8 — validation externe sur le jeu de designs protéiques Adaptyv EGFR.

Ce script implémente `protocoles/08_validation_externe.gel.json` v0.7.0 et RIEN
D'AUTRE. Il lit ses valeurs opérationnelles dans le gel et ne les recalcule pas.

Il réutilise la couche de l'étape 7 — `auc_mann_whitney`, `logauc`,
`enrichissement`, `bedroc`, `verifier_coherence_de_signe`, `incertitude` — sans
la modifier, et n'appelle NI `agreger_par_parente` NI `normaliser_etats` : le gel
l'interdit, un design protéique n'ayant ni état de protonation ni stéréoisomère à
énumérer.

Bibliothèque standard et modules du projet uniquement. Aucune installation. Le
`.xlsx` de R1 est lu par `zipfile` + `xml.etree` — contrainte inscrite AU GEL
(`heritage.lecture_du_classeur_xlsx`), non à ce docstring.

ÉTAT — LE CORPS DE L'ÉVALUATION N'EST PAS ÉCRIT. Les briques existent, l'assemblage
non : onze fonctions de ce fichier ne sont appelées par rien, et `principal()` lève
après les contrôles sans jamais charger une donnée, construire une population,
parcourir une colonne ni écrire de `verdict.json`. Les dix points qui restent à
écrire sont listés au §0 du protocole, sous « le point d'entrée ne calcule pas
encore ».

Ce script n'a par ailleurs JAMAIS été exécuté au-delà du contrôle de statut : le gel
est en `redaction`, donc il sort en `GEL_PROVISOIRE` avant tout calcul.

Correction du 2026-11-30 : jusqu'au commit bf5dc68, ce docstring et le commentaire
de `principal()` affirmaient que le corps « est écrit sous cette réserve ». C'était
faux, et l'affirmation n'avait pas été vérifiée avant d'être inscrite au dépôt. Voir
l'entrée de journal du 2026-11-30.

Les neuf clauses sous-spécifiées remontées à l'étape C1 ont été AMENDÉES AU GEL en
version 0.7.0, et ce script est en conformité : il ne porte plus aucune clause en
attente d'arbitrage. Tout ce qu'il applique est LU DU GEL — la graine et sa
dérivation par colonne, l'ordre du contrôle de signe, les deux clés et la règle de
dé-suffixage, la statistique du contrôle de distribution, le périmètre du
voisinage de redondance, le traitement des témoins, les quatre contrôles ordonnés
du point d'entrée. Aucune de ces valeurs n'est recalculée ici.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Sequence

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.alertes import bandeau, consigner  # noqa: E402
from criblage.erreurs import (  # noqa: E402
    Conclusion,
    DonneeIntrouvable,
    ErreurConfiguration,
    ErreurConformite,
    ErreurDiscipline,
    ErreurIntegrite,
    GelProvisoire,
    executer,
)
from criblage.provenance import (  # noqa: E402
    empreinte_arborescence,
    etat_git,
    versions_logiciels,
)
from criblage.validation.incertitude import (  # noqa: E402
    arbitrer_bornes,
    bootstrap_stratifie,
    ic_bca,
)
from criblage.validation.metriques import bedroc, enrichissement, logauc  # noqa: E402
from criblage.validation.noyau import (  # noqa: E402
    auc_mann_whitney,
    verifier_coherence_de_signe,
)

GEL = RACINE / "protocoles" / "08_validation_externe.gel.json"
DOCUMENT = RACINE / "protocoles" / "08_validation_externe.md"
SHA_DOCUMENT = RACINE / "protocoles" / "08_validation_externe.sha256"
DONNEES = RACINE / "data" / "reference" / "adaptyv_egfr"
MANIFESTE = DONNEES / "MANIFESTE.json"

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
NS_REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

VIDES = {"", "NA", "NAN", "NULL", "NONE", "#N/A"}


# --------------------------------------------------------------------------
# Empreintes
# --------------------------------------------------------------------------

def empreinte(chemin: Path) -> str:
    if not chemin.is_file():
        raise DonneeIntrouvable(
            f"fichier absent : {chemin.relative_to(RACINE) if chemin.is_relative_to(RACINE) else chemin}",
            remede="le gel exige `echec_si_source_introuvable` ; aucune substitution n'est permise",
        )
    h = hashlib.sha256()
    with chemin.open("rb") as flux:
        for bloc in iter(lambda: flux.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def _entete_document(texte: str) -> dict[str, str]:
    """Champs du tableau d'en-tête du protocole, par `| clé | valeur |`."""
    champs: dict[str, str] = {}
    for ligne in texte.splitlines():
        if not ligne.startswith("|"):
            continue
        cases = [c.strip() for c in ligne.strip().strip("|").split("|")]
        if len(cases) == 2 and cases[0] and cases[1]:
            champs[cases[0]] = cases[1]
    return champs


# --------------------------------------------------------------------------
# §0 — les quatre contrôles, dans l'ordre, avant tout calcul
# --------------------------------------------------------------------------

def controle_1_empreinte_du_gel() -> dict[str, Any]:
    """Empreinte du gel comparée à celle inscrite à l'en-tête du document."""
    if not DOCUMENT.is_file():
        raise DonneeIntrouvable(f"protocole absent : {DOCUMENT}")
    champs = _entete_document(DOCUMENT.read_text(encoding="utf-8"))
    inscrite = champs.get("Gel — SHA-256", "").strip("`")
    if not re.fullmatch(r"[0-9a-f]{64}", inscrite or ""):
        raise ErreurConfiguration(
            "aucune empreinte de gel lisible à l'en-tête du protocole 08",
            remede="rétablir la ligne « | Gel — SHA-256 | `<64 hex>` | »",
        )
    reelle = empreinte(GEL)
    if reelle != inscrite:
        raise ErreurIntegrite(
            "empreinte du gel 08 différente de celle inscrite au protocole",
            remede="le gel a changé sans mise à jour de l'en-tête : réexaminer, ne pas ajuster en silence",
            details={"inscrite": inscrite, "reelle": reelle},
        )
    version_entete = champs.get("Gel — version", "").strip()
    return {"empreinte_gel": reelle, "version_a_l_entete": version_entete}


def controle_2_statut_gele(gel: dict[str, Any]) -> None:
    """Refus d'exécution tant que `statut != "gele"` — sortie en GEL_PROVISOIRE."""
    statut = gel.get("statut")
    if statut != "gele":
        raise GelProvisoire(
            f"validation externe interdite : le gel 08 est au statut « {statut} »",
            remede=(
                "le passage de « redaction » à « gele » est une décision distincte, "
                "à dater dans journal/decisions.md, et il intervient AVANT tout calcul"
            ),
            details={
                "version_du_gel": gel.get("version"),
                "en_attente": gel.get("en_attente", []),
                "points_leves": [p.get("id") for p in gel.get("points_leves", [])],
            },
        )


def controle_3_empreinte_du_document() -> dict[str, Any]:
    """Empreinte du document comparée à `08_validation_externe.sha256`."""
    if not SHA_DOCUMENT.is_file():
        raise DonneeIntrouvable(f"fichier d'empreinte absent : {SHA_DOCUMENT}")
    attendue = None
    for ligne in SHA_DOCUMENT.read_text(encoding="utf-8").splitlines():
        morceaux = ligne.split()
        if len(morceaux) >= 2 and morceaux[1].lstrip("*").endswith(DOCUMENT.name):
            attendue = morceaux[0]
            break
    if attendue is None:
        raise ErreurConfiguration(
            f"{SHA_DOCUMENT.name} ne porte aucune empreinte pour {DOCUMENT.name}"
        )
    reelle = empreinte(DOCUMENT)
    if reelle != attendue:
        raise ErreurIntegrite(
            "empreinte du protocole 08 différente de celle consignée",
            remede="toute modification du document met à jour son .sha256 dans le MÊME commit (§0)",
            details={"attendue": attendue, "reelle": reelle},
        )
    return {"empreinte_document": reelle}


def controle_4_empreintes_des_donnees(manifeste: dict[str, Any]) -> dict[str, Any]:
    """Empreintes des fichiers de données comparées au manifeste.

    `substitution_silencieuse_interdite` : un fichier absent sort en
    DONNEE_INTROUVABLE, un fichier présent mais d'empreinte différente sort en
    INTEGRITE. Aucun fichier approchant ne remplace une source déclarée.
    """
    verifies: list[dict[str, str]] = []
    for entree in manifeste.get("fichiers", []):
        chemin = DONNEES / entree["chemin"]
        reelle = empreinte(chemin)
        if reelle != entree["sha256"]:
            raise ErreurIntegrite(
                f"empreinte différente de celle du manifeste : {entree['chemin']}",
                remede="les données de data/ sont en lecture seule ; ne pas réécrire le manifeste pour l'accorder",
                details={"attendue": entree["sha256"], "reelle": reelle},
            )
        verifies.append({"chemin": entree["chemin"], "sha256": reelle})
    if not verifies:
        raise ErreurConfiguration("le manifeste ne déclare aucun fichier à vérifier")
    return {"n_fichiers_verifies": len(verifies), "fichiers": verifies}


def controles_du_paragraphe_0() -> dict[str, Any]:
    """Les quatre contrôles ordonnés du §0, avant tout calcul.

    L'ordre est NORMATIF et il est lu du gel, bloc `controles_du_point_d_entree`
    (amendé en 0.7.0) : (1) empreinte du gel, (2) statut, (3) empreinte du
    document, (4) empreintes des fichiers de données contre le manifeste.

    Le statut est au rang 2 et non au rang 1 pour qu'un gel altéré soit détecté
    même s'il se déclare `redaction` ; les empreintes de données viennent après
    le statut pour qu'un passage interdit n'ait pas à lire les données pour être
    refusé.

    « Jamais de résultat partiel silencieux » n'est PAS un de ces contrôles :
    c'est une propriété générale du point d'entrée, assurée par `executer`, qui
    refuse toute sortie en 0 sans `Conclusion` explicite.
    """
    if not GEL.is_file():
        raise DonneeIntrouvable(f"gel 08 absent : {GEL}")
    try:
        gel = json.loads(GEL.read_text(encoding="utf-8"))
    except json.JSONDecodeError as erreur:
        raise ErreurConfiguration(f"gel 08 illisible : {erreur}") from erreur

    # L'ordre implémenté est confronté à celui que le gel déclare : une
    # divergence signalerait que le code n'applique plus le protocole.
    rangs = [c["rang"] for c in gel["controles_du_point_d_entree"]["quatre_controles_ordonnes"]]
    if rangs != [1, 2, 3, 4]:
        raise ErreurConformite(
            "l'ordre des contrôles du point d'entrée déclaré au gel n'est pas 1-2-3-4",
            details={"au_gel": rangs},
        )

    c1 = controle_1_empreinte_du_gel()   # rang 1
    controle_2_statut_gele(gel)          # rang 2 : GEL_PROVISOIRE si non gelé
    c3 = controle_3_empreinte_du_document()  # rang 3

    if c1["version_a_l_entete"] != gel.get("version"):
        raise ErreurConformite(
            "version du gel incohérente entre le gel et l'en-tête du document",
            details={"au_gel": gel.get("version"), "a_l_entete": c1["version_a_l_entete"]},
        )
    if gel.get("en_attente"):
        raise ErreurConformite(
            "des points de `en_attente` subsistent alors que le gel est déclaré gelé",
            details={"en_attente": gel["en_attente"]},
        )

    if not MANIFESTE.is_file():
        raise DonneeIntrouvable(f"manifeste absent : {MANIFESTE}")
    manifeste = json.loads(MANIFESTE.read_text(encoding="utf-8"))
    c4 = controle_4_empreintes_des_donnees(manifeste)   # rang 4

    return {"gel": gel, "manifeste": manifeste, "integrite": {**c1, **c3, **c4}}


# --------------------------------------------------------------------------
# Lecture des données — lecture seule, jamais d'écriture sous data/
# --------------------------------------------------------------------------

def lire_tableau(chemin: Path, separateur: str = ",") -> list[dict[str, str]]:
    if not chemin.is_file():
        raise DonneeIntrouvable(f"fichier de données absent : {chemin}")
    with chemin.open(newline="", encoding="utf-8") as flux:
        return list(csv.DictReader(flux, delimiter=separateur))


def lire_feuille_xlsx(chemin: Path, nom_feuille: str) -> list[dict[str, str]]:
    """Lit une feuille de classeur par `zipfile` + `xml.etree`, sans lecteur tiers.

    Ni `openpyxl` ni `xlrd` ne sont présents dans l'environnement du projet, et
    le gel interdit toute installation. Les cellules de FORMULE sont rendues par
    leur VALEUR EN CACHE, celle que le tableur a enregistrée ; elle n'est pas
    recalculée. Le classeur n'utilise que `numFmtId` 0 et 2 — aucun format de
    date, donc aucune date sérielle à interpréter (inventaire §1.10).
    """
    if not chemin.is_file():
        raise DonneeIntrouvable(f"classeur absent : {chemin}")
    with zipfile.ZipFile(chemin) as archive:
        chaines = [
            "".join(t.text or "" for t in si.iter(NS + "t"))
            for si in ET.fromstring(archive.read("xl/sharedStrings.xml")).iter(NS + "si")
        ]
        classeur = ET.fromstring(archive.read("xl/workbook.xml"))
        relations = {
            r.get("Id"): r.get("Target")
            for r in ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        }
        cible = None
        for feuille in classeur.iter(NS + "sheet"):
            if feuille.get("name") == nom_feuille:
                cible = relations[feuille.get(NS_REL + "id")]
                break
        if cible is None:
            raise DonneeIntrouvable(
                f"feuille « {nom_feuille} » absente de {chemin.name}",
                details={"feuilles": [f.get("name") for f in classeur.iter(NS + "sheet")]},
            )
        interne = cible if cible.startswith("xl/") else "xl/" + cible.lstrip("/")
        racine = ET.fromstring(archive.read(interne))

    lignes: list[dict[str, str]] = []
    for ligne in racine.iter(NS + "row"):
        cases: dict[str, str] = {}
        for case in ligne.iter(NS + "c"):
            colonne = re.match(r"[A-Z]+", case.get("r") or "")
            if colonne is None:
                continue
            valeur = case.find(NS + "v")
            texte = valeur.text if valeur is not None else ""
            if case.get("t") == "s" and texte is not None:
                texte = chaines[int(texte)]
            elif case.get("t") == "inlineStr":
                bloc = case.find(NS + "is")
                texte = "".join(t.text or "" for t in bloc.iter(NS + "t")) if bloc is not None else ""
            cases[colonne.group(0)] = texte or ""
        lignes.append(cases)
    if not lignes:
        return []
    entetes = lignes[0]
    ordre = sorted(entetes, key=lambda c: (len(c), c))
    return [
        {entetes[c]: ligne.get(c, "") for c in ordre}
        for ligne in lignes[1:]
    ]


def valeur_numerique(brut: str) -> float | None:
    texte = (brut or "").strip()
    if texte.upper() in VIDES:
        return None
    try:
        return float(texte)
    except ValueError:
        return None


# --------------------------------------------------------------------------
# Lignes de base triviales — bibliothèque standard, comptage de caractères
# --------------------------------------------------------------------------

HYDROPHOBES = set("AVILMFWY")
CHARGES = set("DEKR")
AROMATIQUES = set("FWY")


def lignes_base_triviales(sequence: str) -> dict[str, float]:
    """Les cinq témoins du gel, calculés depuis la séquence en majuscules."""
    seq = "".join(sequence.split()).upper()
    n = len(seq)
    if n == 0:
        raise ErreurConformite("séquence vide : aucune ligne de base calculable")
    return {
        "longueur_sequence": float(n),
        "fraction_hydrophobe": sum(1 for c in seq if c in HYDROPHOBES) / n,
        "fraction_chargee": sum(1 for c in seq if c in CHARGES) / n,
        "charge_nette_ph7": float(
            sum(1 for c in seq if c in "KR") - sum(1 for c in seq if c in "DE")
        ),
        "fraction_aromatique": sum(1 for c in seq if c in AROMATIQUES) / n,
    }


def cle_identite(sequence: str) -> str:
    """`sha256_sequence_aa_majuscules` — DÉTECTE les doublons, ne joint rien.

    Gel, `traitement.deux_cles_distinctes.cle_d_identite` : deux noms portant la
    même séquence ne sont JAMAIS fusionnés. Le cas est compté et versé à la
    redondance.
    """
    seq = "".join(sequence.split()).upper()
    return hashlib.sha256(seq.encode("ascii")).hexdigest()


def cle_jointure(identifiant: str, fichier: str, gel: dict[str, Any]) -> str:
    """Clé de JOINTURE — apparie un design à ses métriques.

    Le suffixe et le fichier concerné sont LUS DU GEL
    (`cle_de_jointure.suffixe_a_retirer` et `.suffixe_a_retirer_fichier`), non
    codés en littéral. Aucune correspondance approchée, aucune normalisation de
    casse, aucun rapprochement par préfixe.
    """
    cle = gel["traitement"]["deux_cles_distinctes"]["cle_de_jointure"]
    suffixe = cle["suffixe_a_retirer"]
    cible = cle["suffixe_a_retirer_fichier"]
    if fichier == cible and identifiant.endswith(suffixe):
        return identifiant[: -len(suffixe)]
    return identifiant


def comptes_de_collisions(designs: Sequence[dict[str, str]]) -> dict[str, Any]:
    """Collisions de nom et collisions de séquence — rapportées même à zéro.

    Gel, `traitement.deux_cles_distinctes.deux_comptes_rapportes` : un compte
    absent se lirait comme un compte non fait.
    """
    par_nom: dict[str, int] = {}
    par_sequence: dict[str, list[str]] = {}
    for design in designs:
        par_nom[design["name"]] = par_nom.get(design["name"], 0) + 1
        par_sequence.setdefault(cle_identite(design["sequence"]), []).append(design["name"])
    noms_en_double = {n: c for n, c in par_nom.items() if c > 1}
    groupes = {k: v for k, v in par_sequence.items() if len(v) > 1}
    if noms_en_double:
        raise ErreurConformite(
            "la clé de jointure `name` n'est pas une clé : des noms sont en double",
            details={"noms_en_double": noms_en_double},
        )
    return {
        "collisions_de_nom": 0,
        "collisions_de_sequence_groupes": len(groupes),
        "collisions_de_sequence_designs": sum(len(v) for v in groupes.values()),
        "groupes_nommes": {k[:16]: v for k, v in groupes.items()},
    }


# --------------------------------------------------------------------------
# Redondance — Jaccard sur les 3-mers, seuil figé au gel
# --------------------------------------------------------------------------

def trimeres(sequence: str) -> frozenset[str]:
    seq = "".join(sequence.split()).upper()
    return frozenset(seq[i:i + 3] for i in range(len(seq) - 2))


def jaccard(a: frozenset[str], b: frozenset[str]) -> float:
    union = len(a | b)
    return len(a & b) / union if union else 0.0


def redondance(sequences: dict[str, str], seuil: float) -> dict[str, Any]:
    """Designs ayant au moins un voisin au seuil, et quantiles du plus proche.

    Le PÉRIMÈTRE est le choix de l'appelant : le gel
    (`redondance_du_jeu.mesure_ajoutee.perimetre_du_voisinage`) déclare DEUX
    mesures, principale sur la population d'évaluation et secondaire sur tous
    les designs distribués, et exige que les deux soient rapportées.
    """
    noms = sorted(sequences)
    empreintes = {n: trimeres(sequences[n]) for n in noms}
    meilleur = {n: 0.0 for n in noms}
    for i, a in enumerate(noms):
        for b in noms[i + 1:]:
            s = jaccard(empreintes[a], empreintes[b])
            if s > meilleur[a]:
                meilleur[a] = s
            if s > meilleur[b]:
                meilleur[b] = s
    valeurs = sorted(meilleur.values())
    avec_voisin = [n for n in noms if meilleur[n] >= seuil]
    return {
        "n_designs": len(noms),
        "seuil": seuil,
        "n_avec_voisin_au_seuil": len(avec_voisin),
        "proportion": len(avec_voisin) / len(noms) if noms else None,
        "quantiles_similarite_max": {
            "min": valeurs[0] if valeurs else None,
            "q1": _quantile(valeurs, 0.25),
            "mediane": _quantile(valeurs, 0.50),
            "q3": _quantile(valeurs, 0.75),
            "max": valeurs[-1] if valeurs else None,
        },
        "designs_avec_voisin": avec_voisin,
    }


# --------------------------------------------------------------------------
# Graine — valeur et dérivation lues du gel
# --------------------------------------------------------------------------

def graine_du_gel(gel: dict[str, Any], demandee: int | None) -> int:
    """Valeur de graine admise. Le gel en déclare une seule."""
    bloc = gel["graine"]
    admises = bloc["valeurs_admises"]
    valeur = bloc["valeur"] if demandee is None else demandee
    if valeur not in admises:
        raise ErreurConfiguration(
            f"graine {valeur} hors des valeurs déclarées au gel",
            remede=(
                "toute autre valeur exige une entrée de journal préalable, "
                "datée dans journal/decisions.md avant le passage qui l'emploie"
            ),
            details={"valeurs_admises": admises},
        )
    return int(valeur)


def graine_de_colonne(graine: int, tour: str, nom_de_colonne: str,
                      gel: dict[str, Any]) -> int:
    """Dérivation déterministe, PARAMÈTRES LUS DU GEL.

    `graine.derivation_par_colonne` porte le séparateur, le nombre d'octets
    retenus, le boutisme et le modulo en champs machine. Jamais un flux unique
    parcouru dans l'ordre des colonnes : sans cette dérivation, ajouter une
    colonne changerait les intervalles des suivantes.
    """
    d = gel["graine"]["derivation_par_colonne"]
    chaine = d["separateur"].join((str(graine), tour, nom_de_colonne)).encode("utf-8")
    empreinte_bin = hashlib.sha256(chaine).digest()[: d["octets_retenus"]]
    return int.from_bytes(empreinte_bin, d["boutisme"]) % d["modulo"]


# --------------------------------------------------------------------------
# Contrôle de distribution exclus/inclus — statistiques robustes, sans test
# --------------------------------------------------------------------------

def _quantile(tries: Sequence[float], p: float) -> float | None:
    """Quantile par interpolation linéaire sur une série DÉJÀ triée."""
    if not tries:
        return None
    if len(tries) == 1:
        return float(tries[0])
    position = p * (len(tries) - 1)
    bas = int(position)
    haut = min(bas + 1, len(tries) - 1)
    return float(tries[bas] + (tries[haut] - tries[bas]) * (position - bas))


def resume_robuste(valeurs: Sequence[float]) -> dict[str, Any]:
    """n, médiane, Q1, Q3, min, max. Gel, `statistique_declaree.statistiques`."""
    tries = sorted(valeurs)
    if not tries:
        return {"n": 0, "mediane": None, "q1": None, "q3": None, "min": None, "max": None}
    return {
        "n": len(tries),
        "mediane": _quantile(tries, 0.50),
        "q1": _quantile(tries, 0.25),
        "q3": _quantile(tries, 0.75),
        "min": float(tries[0]),
        "max": float(tries[-1]),
    }


def controle_distribution(exclus: Sequence[float],
                          inclus: Sequence[float]) -> dict[str, Any]:
    """Comparaison descriptive exclus/inclus. AUCUN test, AUCUNE valeur-p.

    Gel, `statut_liaison_non_etabli.controle_obligatoire_distribution_exclus_inclus
    .statistique_declaree`. Statistiques robustes et non moyenne/écart type :
    effectifs faibles et distributions possiblement dissymétriques.
    """
    r_exclus = resume_robuste(exclus)
    r_inclus = resume_robuste(inclus)
    decalage: float | None = None
    motif: str | None = None
    if r_exclus["n"] == 0 or r_inclus["n"] == 0:
        motif = "une des deux populations est vide"
    else:
        iqr = r_inclus["q3"] - r_inclus["q1"]
        if iqr == 0:
            motif = "iqr_inclus nul : colonne quasi constante sur les inclus"
        else:
            decalage = (r_exclus["mediane"] - r_inclus["mediane"]) / iqr
    return {
        "exclus": r_exclus,
        "inclus": r_inclus,
        "decalage_normalise": decalage,
        **({"motif_decalage_absent": motif} if motif else {}),
        "aucun_test": True,
    }


# --------------------------------------------------------------------------
# Orientation des colonnes
# --------------------------------------------------------------------------

def orienter(valeurs: Sequence[float], direction: str) -> list[float]:
    """Convertit une colonne en score où « plus grand est mieux ».

    Convention de l'étape 7 (REPRISE.md §7) : le score de classement est
    l'OPPOSÉ d'une grandeur à minimiser. `auc_mann_whitney` suppose que le
    meilleur score est le plus grand.
    """
    if direction == "plus_grand_est_mieux":
        return list(valeurs)
    if direction == "plus_petit_est_mieux":
        return [-v for v in valeurs]
    raise ErreurConfiguration(
        f"direction non déclarée ou inconnue : {direction!r}",
        remede="le gel exige `plus_grand_est_mieux` ou `plus_petit_est_mieux` pour chaque colonne",
    )


# --------------------------------------------------------------------------
# Évaluation d'une colonne
# --------------------------------------------------------------------------

def evaluer_colonne(nom: str,
                    scores_liants: Sequence[float],
                    scores_non_liants: Sequence[float],
                    gel: dict[str, Any],
                    graine: int) -> dict[str, Any]:
    """AUC, contrôle de signe, incertitude et métriques secondaires d'une colonne.

    Ne rend AUCUN verdict : le verdict est formé par l'appelant, et seulement
    pour R2 (`puissance.regime_de_r1_sans_verdict`).
    """
    if not scores_liants or not scores_non_liants:
        raise ErreurConformite(
            f"colonne {nom} : une des deux classes est vide, aucune AUC n'a de sens",
            details={"n_liants": len(scores_liants), "n_non_liants": len(scores_non_liants)},
        )

    # Ordre imposé par le gel, `sens_des_scores.ordre_de_la_verification` :
    # (1) orientation, faite par l'appelant ; (2) AUC ; (3) contrôle de signe ;
    # (4) si et seulement si il passe : intervalles, secondaires, verdict.
    auc = auc_mann_whitney(scores_liants, scores_non_liants)

    # Gel, `sens_des_scores.ordre_de_la_verification.echec_bloque_la_colonne` :
    # « Un echec de verification BLOQUE LA COLONNE : aucun intervalle n'est
    # calcule, aucune metrique secondaire n'est produite, aucun verdict n'est
    # rendu, et la colonne est NOMMEE AU VERDICT comme bloquee avec le detail
    # rendu par la fonction. L'execution sort en CODE RETOUR NON NUL. »
    #
    # LA COLONNE, non le lancement. Les trois sous-clauses ne tiennent ensemble
    # que d'une seule façon : on ne peut pas NOMMER une colonne dans un document
    # qui ne sera jamais écrit. Donc verdict écrit avec les autres colonnes, et
    # code retour non nul rendu APRÈS l'écriture.
    #
    # `verifier_coherence_de_signe` est HÉRITÉE de la couche du gel 07 et sert
    # l'étalonnage : elle n'est pas touchée. Son refus est CAPTURÉ ici, et c'est
    # la seule chose que le gel 08 gouverne.
    try:
        signe = verifier_coherence_de_signe(scores_liants, scores_non_liants, auc)
    except ErreurConformite as refus:
        return {
            "colonne": nom,
            "auc": auc,
            "n_liants": len(scores_liants),
            "n_non_liants": len(scores_non_liants),
            "bloquee": True,
            "motif_blocage": "incoherence_de_signe",
            "detail_rendu_par_la_fonction": {
                "message": refus.message,
                "remede": refus.remede,
                **(refus.details or {}),
            },
            "ic95_bas": None,
            "ic95_haut": None,
            "ic95_percentile": None,
            "ic95_bca": None,
            "bornes_retenues": None,
            "tirage_bootstrap": None,
            "metriques_secondaires": None,
            "motif_champs_nuls": (
                "colonne bloquée pour incohérence de signe : le gel interdit de "
                "calculer un intervalle, une métrique secondaire ou un verdict "
                "sur une grandeur dont le sens est contredit par les données"
            ),
        }

    incert = gel["incertitude"]

    # ATTENTION AUX NIVEAUX D'ARGUMENT. Les deux fonctions voisines de
    # `incertitude.py` n'attendent PAS le même niveau de dictionnaire, et c'est
    # ce qui a fait échouer le premier lancement de R1 (KeyError 'ic_bas') :
    #
    #   bootstrap_stratifie rend  {auc_observee, replicats, niveau_ic, …,
    #                              percentile: {ic_bas, ic_haut, demi_largeur}}
    #
    #   ic_bca(tirage_ENTIER, …)  lit replicats, auc_observee, niveau_ic
    #                             -> le dictionnaire ENTIER
    #   arbitrer_bornes(INTERIEUR, …) lit ic_bas
    #                             -> le sous-dictionnaire `percentile`
    #
    # Les deux niveaux sont donc nommés ici, et jamais passés sous le nom
    # ambigu « percentile » : une variable qui s'appelle comme la sous-clé
    # qu'elle ne contient pas est exactement ce qui rend l'erreur silencieuse.
    tirage_entier = bootstrap_stratifie(
        scores_liants, scores_non_liants,
        n_replicats=incert["n_replicats"],
        niveau=incert["niveau_ic"],
        graine=graine,
    )
    bornes_percentile = tirage_entier["percentile"]
    bca = ic_bca(tirage_entier, scores_liants, scores_non_liants)
    bornes = arbitrer_bornes(bornes_percentile, bca)

    # --- bogue 2 : d'où vient la borne haute -----------------------------
    # Le gel porte `methode_ic_primaire: "percentile"` : l'intervalle EST celui
    # de la méthode primaire. Et `regle_desaccord:
    # "retenir_la_borne_basse_la_plus_basse_et_signaler"` ne fait porter
    # l'arbitrage que sur la BORNE BASSE. La borne haute reste donc celle de la
    # méthode primaire — `arbitrer_bornes` n'en expose aucune, et c'est normal.
    if incert["methode_ic_primaire"] != "percentile":
        raise ErreurConformite(
            "la méthode d'IC primaire du gel n'est pas « percentile »",
            remede="la borne haute est celle de la méthode primaire ; en changer serait un amendement",
            details={"au_gel": incert["methode_ic_primaire"]},
        )
    ic95_bas = bornes["borne_retenue"]
    ic95_haut = bornes_percentile["ic_haut"]

    secondaires: dict[str, Any] = {}
    for entree in gel["metriques_secondaires"]:
        identifiant, famille, valeur = entree["id"], entree["famille"], entree["valeur"]
        if famille == "enrichissement":
            secondaires[identifiant] = enrichissement(
                scores_liants, scores_non_liants, valeur
            )
        elif famille == "bedroc":
            secondaires[identifiant] = bedroc(scores_liants, scores_non_liants, valeur)
        elif famille == "logauc":
            # Le nom porte la BORNE, 0,001 = 0,1 %, et la fonction l'applique :
            # LOGAUC_BORNE = 0.001 (gel, `metriques_secondaires_notes`). La
            # grandeur rendue est un POURCENTAGE ajusté dont le hasard vaut 0,
            # non une AUC : la règle de décision du §6 ne s'y applique jamais.
            resultat = logauc(scores_liants, scores_non_liants)
            if resultat.get("borne") != valeur:
                raise ErreurConformite(
                    "la borne de logauc employée par le code n'est pas celle du gel",
                    details={"attendue": valeur, "employee": resultat.get("borne")},
                )
            secondaires[identifiant] = {
                **resultat,
                "hasard_vaut_zero": True,
                "regle_du_paragraphe_6_inapplicable": True,
            }
        else:
            raise ErreurConfiguration(
                f"famille de métrique secondaire inconnue : {famille!r}",
                remede="la liste des secondaires est figée ; aucune n'est devinée ici",
            )

    return {
        "colonne": nom,
        "auc": auc,
        "n_liants": len(scores_liants),
        "n_non_liants": len(scores_non_liants),
        "coherence_de_signe": signe,
        "ic95_bas": ic95_bas,
        "ic95_haut": ic95_haut,
        "ic95_percentile": bornes_percentile,
        "ic95_bca": bca,
        "bornes_retenues": bornes,
        "tirage_bootstrap": {k: v for k, v in tirage_entier.items()
                             if k not in ("replicats",)},
        "metriques_secondaires": secondaires,
    }


def evaluer_temoin(nom: str,
                   scores_liants: Sequence[float],
                   scores_non_liants: Sequence[float],
                   gel: dict[str, Any],
                   graine: int) -> dict[str, Any]:
    """Un témoin trivial : deux objets, deux traitements.

    Gel, `lignes_base_triviales.deux_objets_deux_traitements` : l'AUC reçoit
    l'intervalle bootstrap comme toute colonne ; la statistique sans orientation
    `max(AUC, 1 - AUC)` est rendue en VALEUR PONCTUELLE SEULE, sans intervalle,
    le bootstrap de l'AUC n'étant pas la loi de cette sélection.
    """
    resultat = evaluer_colonne(nom, scores_liants, scores_non_liants, gel, graine)
    auc = resultat["auc"]
    resultat["statistique_sans_orientation_sans_intervalle"] = True
    resultat["verdict_colonne"] = "SANS_VERDICT"

    # Gel, `lignes_base_triviales.traitement` : un témoin est traité « exactement
    # comme une colonne evaluee ». C'est CETTE clause qui porte le contrôle de
    # signe jusqu'au témoin, et non `sens_des_scores` seul — dont
    # `motif_statistique_sans_orientation` dit qu'il « s'applique aux colonnes
    # evaluees ». Le témoin n'échappe donc pas au blocage.
    #
    # Gel, `sens_des_scores.ordre_de_la_verification` : la vérification « precede
    # tout INTERVALLE de confiance, tout VERDICT et tout REPORT au verdict », et
    # `echec_bloque_la_colonne` : « aucune metrique secondaire n'est produite ».
    # La statistique sans orientation est DÉRIVÉE de l'AUC et RAPPORTÉE au
    # verdict : sur un témoin bloqué elle ne peut pas être produite. Rendue à
    # null AVEC SON MOTIF (`sorties.champ_sans_objet_rendu_a_null` : « UN CHAMP
    # SANS OBJET EST RENDU A null AVEC SON MOTIF, JAMAIS OMIS »).
    if resultat.get("bloquee"):
        resultat["statistique_sans_orientation"] = None
        resultat["motif_statistique_sans_orientation_nulle"] = (
            "témoin bloqué pour incohérence de signe : la statistique sans "
            "orientation se dérive de l'AUC et se rapporte au verdict, ce que "
            "`ordre_de_la_verification` interdit après un échec du contrôle"
        )
        return resultat

    # Gel, `deux_objets_deux_traitements` : la statistique sans orientation est
    # une valeur PONCTUELLE SEULE — le bootstrap de l'AUC n'est pas sa loi.
    resultat["statistique_sans_orientation"] = max(auc, 1.0 - auc)
    return resultat


# --------------------------------------------------------------------------
# Point d'entrée
# --------------------------------------------------------------------------

# --------------------------------------------------------------------------
# Point 1 — chargement des fichiers, par tour
# --------------------------------------------------------------------------

FICHIERS_PAR_TOUR: dict[str, dict[str, str]] = {
    "R1": {
        "result": "r1/results/result_summary.csv",
        "replicate": "r1/results/replicate_summary.csv",
        "similarite": "r1/results/sequence_similarity.csv",
        "classeur": "r1/results/docking_predictions/predicted_binding_metrics.xlsx",
    },
    "R2": {
        "result": "r2/results/result_summary.csv",
        "replicate": "r2/results/replicate_summary.csv",
        "similarite": "r2/results/sequence_similarity.csv",
        "destress_binder_only": "r2/results/destress_binder_only.csv",
        "destress_binder_with_egfr": "r2/results/destress_binder_with_egfr.csv",
        "foldseek": "r2/results/foldseek_results.tsv",
    },
}

ROLES_DE_FICHIER = (
    "result", "replicate", "similarite", "classeur",
    "destress_binder_only", "destress_binder_with_egfr", "foldseek",
)


def colonnes_de_jointure(gel: dict[str, Any]) -> dict[str, str]:
    """Table rôle → colonne de jointure, LUE DU GEL et non redéclarée ici.

    Gel, `traitement.deux_cles_distinctes.cle_de_jointure.colonne_par_fichier`,
    réécrit en version 0.10.0 en liste d'objets à trois champs distincts —
    `chemin`, `colonne`, `annotation`.

    AUCUNE interprétation de prose : la table est indexée par `chemin` et
    `colonne` est lue telle quelle. Le champ `annotation` n'est jamais lu par le
    code. Le découpage sur la virgule de la version 0.9.0 est supprimé.

    Les sept rôles doivent être couverts : un rôle absent de la table du gel
    fait sortir en CONFIGURATION.
    """
    try:
        brut = gel["traitement"]["deux_cles_distinctes"]["cle_de_jointure"]["colonne_par_fichier"]
    except KeyError as erreur:
        raise ErreurConfiguration(
            "le gel ne porte pas `colonne_par_fichier` : la table de jointure est illisible",
            remede="le code lit ses valeurs opérationnelles du gel et ne les redéclare pas",
        ) from erreur
    if not isinstance(brut, list):
        raise ErreurConfiguration(
            "`colonne_par_fichier` n'est pas une liste d'objets à trois champs",
            remede="forme attendue depuis la version 0.10.0 : {chemin, colonne, annotation}",
            details={"type_obtenu": type(brut).__name__},
        )

    par_chemin: dict[str, str] = {}
    for entree in brut:
        if not {"chemin", "colonne"} <= set(entree):
            raise ErreurConfiguration(
                "une entrée de `colonne_par_fichier` n'a pas ses champs `chemin` et `colonne`",
                details={"entree": entree},
            )
        par_chemin[entree["chemin"]] = entree["colonne"]

    table: dict[str, str] = {}
    manquants: list[str] = []
    for role in ROLES_DE_FICHIER:
        chemin = None
        for fichiers in FICHIERS_PAR_TOUR.values():
            if role in fichiers:
                chemin = fichiers[role]
                break
        if chemin is None or chemin not in par_chemin:
            manquants.append(role)
            continue
        table[role] = par_chemin[chemin]

    if manquants:
        raise ErreurConfiguration(
            f"{len(manquants)} rôle(s) de fichier absent(s) de la table de jointure du gel",
            remede=(
                "la table du gel doit couvrir les sept rôles ; une table partielle "
                "ferait joindre un fichier sur une colonne devinée"
            ),
            details={"manquants": manquants, "chemins_au_gel": sorted(par_chemin)},
        )
    return table


def charger_tour(tour: str) -> dict[str, list[dict[str, str]]]:
    """Point 1 — charge les fichiers du tour. Lecture seule, aucune écriture."""
    if tour not in FICHIERS_PAR_TOUR:
        raise ErreurConfiguration(f"tour inconnu : {tour!r}")
    charges: dict[str, list[dict[str, str]]] = {}
    for role, chemin_relatif in FICHIERS_PAR_TOUR[tour].items():
        chemin = DONNEES / chemin_relatif
        if role == "classeur":
            lignes = lire_feuille_xlsx(chemin, "Experiments")
            # Les 12 lignes de type « reference » sont écartées : elles n'ont
            # aucune mesure expérimentale dans ce jeu (gel, `lecture_du_classeur_xlsx`).
            lignes = [l for l in lignes if l.get("experiment_type") != "reference"]
        else:
            separateur = "\t" if chemin_relatif.endswith(".tsv") else ","
            lignes = lire_tableau(chemin, separateur)
        charges[role] = lignes
    return charges


# --------------------------------------------------------------------------
# Point 2 — jointure par `name`, et détection des orphelins
# --------------------------------------------------------------------------

def joindre_tour(tour: str,
                 charges: dict[str, list[dict[str, str]]],
                 gel: dict[str, Any]) -> dict[str, Any]:
    """Point 2 — apparie chaque fichier au `result_summary` du tour.

    Gel, `traitement.deux_cles_distinctes.cle_de_jointure` : un identifiant
    présent dans un fichier de métrique et ABSENT du result_summary fait sortir
    en CONFORMITE. L'inverse est normal et relève de la population réelle.

    La table des colonnes de jointure est LUE DU GEL par
    `colonnes_de_jointure`, non redéclarée ici.
    """
    table = colonnes_de_jointure(gel)
    noms = {ligne["name"] for ligne in charges["result"]}
    couverture: dict[str, dict[str, Any]] = {}
    for role, lignes in charges.items():
        if role == "result":
            continue
        colonne = table[role]
        identifiants = set()
        for ligne in lignes:
            brut = ligne.get(colonne, "")
            identifiants.add(cle_jointure(brut, FICHIERS_PAR_TOUR[tour][role], gel))
        orphelins = sorted(identifiants - noms)
        if orphelins:
            raise ErreurConformite(
                f"{tour}/{role} : {len(orphelins)} identifiant(s) absent(s) du result_summary",
                remede=(
                    "aucune correspondance approchée n'est permise ; le fichier ne "
                    "décrit pas le même jeu que le result_summary du tour"
                ),
                details={"exemples": orphelins[:5], "n_orphelins": len(orphelins)},
            )
        couverture[role] = {
            "n_identifiants": len(identifiants),
            "n_apparies": len(identifiants & noms),
            "n_designs_non_couverts": len(noms - identifiants),
            "designs_non_couverts": sorted(noms - identifiants),
        }
    return {"n_designs": len(noms), "noms": sorted(noms), "couverture": couverture}


# --------------------------------------------------------------------------
# Point 4 — classes et populations
# --------------------------------------------------------------------------

NON_EXPRIME = "none"

# Présence de liaison attestée par le drapeau. Gel,
# `statut_liaison_non_etabli.cas_b_replicats_discordants` : la concordance porte
# sur la PRÉSENCE — `True` et `weak` sont concordants entre eux.
PRESENCE_DU_DRAPEAU: dict[str, bool] = {
    "True": True, "true": True, "weak": True,
    "False": False, "false": False,
}


def classer_designs_r1(result: list[dict[str, str]],
                       replicate: list[dict[str, str]]) -> dict[str, Any]:
    """Point 4 pour R1 — règle de concordance depuis les réplicats.

    R1 n'a aucune étiquette de liaison au niveau du design : ni `binding` ni
    `binding_strength` ne figurent dans son `result_summary`. Gel,
    `statut_liaison_non_etabli.regle_de_concordance_r1`.

    Les quatre cas que le gel ne tranchait pas sont amendés depuis la version
    0.9.0 (gel, `amendements_du_point_4`). Le réplicat unique reste marqué, non
    pour signaler une ambiguïté mais pour honorer la contrepartie obligatoire de
    l'amendement B : son compte est rapporté au verdict, par tour et par classe.
    """
    par_nom: dict[str, list[dict[str, str]]] = {}
    for ligne in replicate:
        par_nom.setdefault(ligne["name"], []).append(ligne)

    classes: dict[str, str] = {}
    marqueurs: dict[str, list[str]] = {}
    for ligne in result:
        nom = ligne["name"]
        replicats = par_nom.get(nom, [])
        marques: list[str] = []
        if not replicats:
            classes[nom] = "SANS_REPLICAT"
            marqueurs[nom] = ["aucun replicat"]
            continue

        mesures = [r for r in replicats
                   if r["nc_adjusted_expression"].strip() != NON_EXPRIME]
        non_exprimes = [r for r in replicats
                        if r["nc_adjusted_expression"].strip() == NON_EXPRIME]

        # Amendement A : `nc_adjusted_expression` GOUVERNE l'expression, et
        # `binding = unknown` en est le corollaire attendu. Une divergence fait
        # sortir en CONFORMITE : l'inventaire a établi leur coïncidence exacte
        # sur les 461 réplicats, donc si elle cessait, la donnée ne serait plus
        # celle qui a été documentée.
        for r in replicats:
            non_exp = r["nc_adjusted_expression"].strip() == NON_EXPRIME
            inconnu = r["binding"].strip() == "unknown"
            if non_exp != inconnu:
                raise ErreurConformite(
                    f"R1/{nom} réplicat {r['replicate']} : divergence entre "
                    "`nc_adjusted_expression` et `binding`",
                    remede=(
                        "la coïncidence exacte des deux colonnes a été établie à "
                        "l'inventaire sur 461 réplicats ; si elle cesse, la donnée "
                        "n'est plus celle dont les effectifs sont consignés"
                    ),
                    details={
                        "nc_adjusted_expression": r["nc_adjusted_expression"],
                        "binding": r["binding"],
                    },
                )

        if not mesures:
            classes[nom] = "CAS_A_NON_EXPRIME"
        elif non_exprimes:
            classes[nom] = "CAS_B_DISCORDANT"
        else:
            presences = set()
            for r in mesures:
                drapeau = r["binding"].strip()
                if drapeau not in PRESENCE_DU_DRAPEAU:
                    raise ErreurConformite(
                        f"R1/{nom} : valeur de `binding` hors des quatre déclarées",
                        details={"valeur": drapeau},
                    )
                presences.add(PRESENCE_DU_DRAPEAU[drapeau])
            if len(presences) > 1:
                classes[nom] = "CAS_B_DISCORDANT"
            else:
                classes[nom] = "POSITIF" if presences.pop() else "NEGATIF"
                if len(mesures) == 1:
                    # Amendement B : CONCORDANT PAR DÉFAUT. Le design reste dans
                    # la population et prend la classe de son unique réplicat
                    # mesuré ; un ensemble d'un élément n'a pas de discordance.
                    # Contrepartie obligatoire : il est COMPTÉ et rapporté au
                    # verdict, par tour et par classe.
                    marques.append("un seul replicat mesure")
        if marques:
            marqueurs[nom] = marques
    return {"classes": classes, "marqueurs": marqueurs}


def classer_designs_r2(result: list[dict[str, str]]) -> dict[str, Any]:
    """Point 4 pour R2 — drapeau `binding` au niveau du design.

    Gel, `definition_liant.regle_principale`. Le cas b y est vide, l'étiquette
    vivant au design et les non exprimés l'étant sur tous leurs réplicats.
    """
    classes: dict[str, str] = {}
    marqueurs: dict[str, list[str]] = {}
    for ligne in result:
        nom = ligne["name"]
        drapeau = ligne["binding"].strip()
        expression = ligne["expression"].strip()
        marques: list[str] = []
        if drapeau == "unknown":
            classes[nom] = "CAS_A_NON_EXPRIME"
            if expression != NON_EXPRIME:
                marques.append("binding unknown sans expression none")
        elif drapeau in PRESENCE_DU_DRAPEAU:
            classes[nom] = "POSITIF" if PRESENCE_DU_DRAPEAU[drapeau] else "NEGATIF"
            if expression == NON_EXPRIME:
                marques.append("expression none avec drapeau mesure")
        else:
            raise ErreurConformite(
                f"R2/{nom} : valeur de `binding` hors des trois déclarées",
                details={"valeur": drapeau},
            )
        if marques:
            marqueurs[nom] = marques
    return {"classes": classes, "marqueurs": marqueurs}


def populations(tour: str,
                result: list[dict[str, str]],
                classement: dict[str, Any],
                gel: dict[str, Any]) -> dict[str, Any]:
    """Point 4 — populations sous la règle principale et sous la sensibilité kd.

    Amendement C : la sensibilité est lue au NIVEAU DESIGN de `kd`, et à ce
    niveau seul — positif si `kd` est renseigné et STRICTEMENT inférieur à
    1,0e-5. Les valeurs censurées à 1,0e-5 et celles au-dessus du seuil tombent
    en négatif, comme toute la population établie qui n'est pas positive.

    Amendement D : un design EXCLU n'est jamais positif, quel que soit son kd —
    la sensibilité repartitionne à l'intérieur de la population d'évaluation et
    n'y fait entrer personne. C'est assuré ici par construction : `etablis` est
    le seul ensemble dans lequel les positifs sont cherchés.

    Amendement B, contrepartie obligatoire : les designs reposant sur un seul
    réplicat mesuré sont comptés PAR CLASSE et rapportés.
    """
    classes = classement["classes"]
    seuil = gel["definition_liant"]["sensibilite_declaree"]["seuil_valeur"]
    if gel["definition_liant"]["sensibilite_declaree"]["seuil_comparaison"] != "strictement_inferieur":
        raise ErreurConfiguration(
            "comparaison du seuil de sensibilité non reconnue",
            details={"au_gel": gel["definition_liant"]["sensibilite_declaree"]["seuil_comparaison"]},
        )
    kd_par_nom = {l["name"]: valeur_numerique(l.get("kd", "")) for l in result}

    etablis = [n for n, c in classes.items() if c in ("POSITIF", "NEGATIF")]
    principale_positifs = [n for n in etablis if classes[n] == "POSITIF"]
    principale_negatifs = [n for n in etablis if classes[n] == "NEGATIF"]

    censures = [n for n in etablis
                if kd_par_nom.get(n) is not None and kd_par_nom[n] == seuil]
    sensibilite_positifs = [n for n in etablis
                            if kd_par_nom.get(n) is not None
                            and kd_par_nom[n] < seuil]
    sensibilite_negatifs = [n for n in etablis if n not in set(sensibilite_positifs)]

    return {
        "tour": tour,
        "n_designs_distribues": len(classes),
        "n_evalues": len(etablis),
        "regle_principale": {
            "n_positifs": len(principale_positifs),
            "n_negatifs": len(principale_negatifs),
        },
        "sensibilite_kd_strict": {
            "n_positifs": len(sensibilite_positifs),
            "n_negatifs": len(sensibilite_negatifs),
            "n_censures_au_seuil": len(censures),
        },
        "exclus": {
            "cas_a": sum(1 for c in classes.values() if c == "CAS_A_NON_EXPRIME"),
            "cas_b": sum(1 for c in classes.values() if c == "CAS_B_DISCORDANT"),
            "sans_replicat": sum(1 for c in classes.values() if c == "SANS_REPLICAT"),
        },
        "n_designs_sur_un_seul_replicat_mesure_par_classe": {
            classe: sum(
                1 for nom, marques in classement["marqueurs"].items()
                if "un seul replicat mesure" in marques and classes[nom] == classe
            )
            for classe in ("POSITIF", "NEGATIF")
        },
        "marqueurs": classement["marqueurs"],
    }


# Les quatre clauses sous-spécifiées révélées par l'écriture des points 1 à 4
# (commit e084172) ont été AMENDÉES AU GEL en version 0.9.0, bloc
# `amendements_du_point_4`. Ce script les applique et n'en tranche aucune.
#
#   A — `nc_adjusted_expression` gouverne ; divergence avec `binding` → CONFORMITE
#   B — un seul réplicat mesuré : concordant par défaut, et compté au verdict
#   C — seuil de la sensibilité kd au niveau DESIGN
#   D — un design exclu n'est jamais positif sous la sensibilité
#
# Le gel inscrit aussi qu'une clause qui ne mord pas sur ce jeu n'est pas pour
# autant résolue : A, C et D sont sans effet sur les effectifs d'Adaptyv EGFR, et
# un autre jeu les ferait mordre.


# --------------------------------------------------------------------------
# Point 5 — témoins triviaux, assemblés en colonnes évaluables
# --------------------------------------------------------------------------

def colonnes_temoins(gel: dict[str, Any],
                     result: list[dict[str, str]]) -> dict[str, dict[str, float]]:
    """Point 5 — les cinq témoins, par design, assemblés en colonnes.

    Les identifiants et l'ordre sont LUS DU GEL (`lignes_base`, entrées de
    nature `ligne_de_base_triviale`) ; `hasard` en est exclu, étant la référence
    de décision analytique et non une colonne calculée.

    Bibliothèque standard seule : cinq comptages de caractères.
    """
    attendus = [l["id"] for l in gel["lignes_base"]
                if l.get("nature") == "ligne_de_base_triviale"]
    if not attendus:
        raise ErreurConfiguration(
            "le gel ne déclare aucune ligne de base triviale",
            remede="les cinq témoins sont obligatoires depuis la version 0.4.0",
        )
    colonnes: dict[str, dict[str, float]] = {nom: {} for nom in attendus}
    for ligne in result:
        valeurs = lignes_base_triviales(ligne["sequence"])
        inconnus = set(attendus) - set(valeurs)
        if inconnus:
            raise ErreurConfiguration(
                "un témoin déclaré au gel n'est pas calculé par `lignes_base_triviales`",
                details={"manquants": sorted(inconnus)},
            )
        for nom in attendus:
            colonnes[nom][ligne["name"]] = valeurs[nom]
    return colonnes


# --------------------------------------------------------------------------
# Point 6 — liste des colonnes évaluées, LUE DU GEL
# --------------------------------------------------------------------------

DIRECTIONS_ADMISES = ("plus_grand_est_mieux", "plus_petit_est_mieux")


def _entree_colonne(nom: str, role: str, direction: Any,
                    derivee: bool, brute: str | None = None) -> dict[str, Any]:
    if direction not in DIRECTIONS_ADMISES:
        raise ErreurConfiguration(
            f"colonne {nom!r} : direction non déclarée ou non lisible par colonne",
            remede=(
                "le gel exige `plus_grand_est_mieux` ou `plus_petit_est_mieux` POUR "
                "CHAQUE colonne ; une direction énoncée en prose pour une famille "
                "entière n'est pas une direction déclarée par colonne"
            ),
            details={"valeur_au_gel": repr(direction)[:160], "role": role},
        )
    return {"nom": nom, "role": role, "direction": direction,
            "derivee": derivee, "colonne_brute": brute}


def role_du_fichier(declare: Any, tour: str, nom: str) -> str:
    """Rôle de fichier d'une colonne, par correspondance EXACTE de chemin.

    Aucune interprétation de prose : le champ `fichier` du gel doit valoir
    exactement l'un des chemins de `FICHIERS_PAR_TOUR`. Une valeur comme
    « idem », qui renvoie à la ligne précédente, ou un chemin suivi d'une
    annotation, ne se résout pas et fait sortir en CONFIGURATION — deviner le
    fichier d'une colonne reviendrait à l'évaluer sur un autre fichier que celui
    déclaré.
    """
    for role, chemin in FICHIERS_PAR_TOUR[tour].items():
        if declare == chemin:
            return role
    raise ErreurConfiguration(
        f"colonne {nom!r} : le champ `fichier` du gel ne se résout pas en un fichier",
        remede=(
            "le champ doit valoir exactement un chemin de fichier ; « idem » et les "
            "chemins suivis d'une annotation ne sont pas des références lisibles"
        ),
        details={"valeur_au_gel": repr(declare)[:160], "tour": tour,
                 "chemins_admis": sorted(FICHIERS_PAR_TOUR[tour].values())},
    )


def colonnes_du_gel(gel: dict[str, Any], tour: str) -> list[dict[str, Any]]:
    """Point 6 — la liste des colonnes évaluées d'un tour, LUE DU GEL.

    Jamais redéclarée ici : chaque nom, chaque fichier et chaque direction vient
    de `colonnes_evaluees`. Une colonne sans direction lisible PAR COLONNE fait
    sortir en CONFIGURATION — le gel ne permet pas de deviner une orientation, et
    une direction énoncée en prose pour une famille entière n'est pas lisible.
    """
    ce = gel["colonnes_evaluees"]
    nl = ce["normalisation_par_la_longueur"]
    colonnes: list[dict[str, Any]] = []

    if tour == "R1":
        for entree in ce["liste_r1"]["colonnes"]:
            role = role_du_fichier(entree.get("fichier"), tour, entree["nom"])
            colonnes.append(_entree_colonne(
                entree["nom"], role, entree.get("direction"), False))
        for entree in nl["colonnes_derivees_r1"]["colonnes"]:
            role = role_du_fichier(entree.get("fichier"), tour, entree["nom"])
            colonnes.append(_entree_colonne(
                entree["nom"], role, entree.get("direction"), True,
                entree["nom"][: -len("_par_residu")]))
    elif tour == "R2":
        for entree in ce["liste_r2"]["colonnes_alphafold_et_esm"]:
            colonnes.append(_entree_colonne(
                entree["nom"], "result", entree.get("direction"), False))
        directions_destress = ce["liste_r2"]["destress_directions"]
        exclues = ce["liste_r2"]["destress_colonnes_exclues_par_fichier"]
        for role in ("destress_binder_only", "destress_binder_with_egfr"):
            chemin = FICHIERS_PAR_TOUR[tour][role]
            for nom in ce["liste_r2"]["colonnes_destress"]:
                if nom in exclues.get(chemin, []):
                    continue  # constante dans ce fichier : n'y est pas évaluée
                colonnes.append(_entree_colonne(
                    nom, role, directions_destress.get(nom), False))
        for entree in ce["liste_r2"]["colonnes_foldseek"]:
            role = role_du_fichier(entree.get("fichier"), tour, entree["nom"])
            colonnes.append(_entree_colonne(
                entree["nom"], role, entree.get("direction"), False))
        for entree in nl["colonnes_derivees_r2"]:
            role = role_du_fichier(entree.get("fichier"), tour, entree["nom"])
            colonnes.append(_entree_colonne(
                entree["nom"], role, entree.get("direction"), True,
                entree.get("colonne_brute_associee")))
    else:
        raise ErreurConfiguration(f"tour inconnu : {tour!r}")

    attendu = ce[f"liste_{tour.lower()}"]["nombre_de_colonnes"]
    if len(colonnes) != attendu:
        raise ErreurConformite(
            f"{tour} : {len(colonnes)} colonnes assemblées pour {attendu} déclarées au gel",
            details={"obtenu": len(colonnes), "declare_au_gel": attendu},
        )
    return colonnes


def resoudre_colonnes(tour: str,
                      colonnes: list[dict[str, Any]],
                      charges: dict[str, list[dict[str, str]]]) -> dict[str, Any]:
    """Vérifie que chaque colonne du gel existe réellement dans son fichier.

    Un nom qui ne se résout pas — fichier non chargé, ou colonne absente de
    l'en-tête du fichier — fait sortir en CONFORMITE : une colonne déclarée mais
    inexistante serait évaluée sur des valeurs vides.
    """
    entetes = {role: set(lignes[0]) if lignes else set()
               for role, lignes in charges.items()}
    non_resolues: list[dict[str, str]] = []
    for colonne in colonnes:
        role = colonne["role"]
        cible = colonne["colonne_brute"] if colonne["derivee"] else colonne["nom"]
        if role not in entetes:
            non_resolues.append({"nom": colonne["nom"], "motif": f"fichier {role} non chargé"})
        elif cible not in entetes[role]:
            non_resolues.append({"nom": colonne["nom"],
                                 "motif": f"colonne {cible!r} absente de {role}"})
    if non_resolues:
        raise ErreurConformite(
            f"{tour} : {len(non_resolues)} colonne(s) déclarée(s) au gel ne se résolvent pas",
            remede="une colonne déclarée mais inexistante serait évaluée sur des valeurs vides",
            details={"non_resolues": non_resolues[:10], "n": len(non_resolues)},
        )
    return {"n_colonnes": len(colonnes), "n_resolues": len(colonnes)}


def valeurs_de_colonne(colonne: dict[str, Any],
                       charges: dict[str, list[dict[str, str]]],
                       tour: str,
                       longueurs: dict[str, float],
                       gel: dict[str, Any]) -> dict[str, float]:
    """Valeurs d'une colonne par design, orientées selon sa direction déclarée.

    Pour une colonne dérivée, la valeur est la brute divisée par la longueur de
    séquence (gel, `normalisation_par_la_longueur.denominateur`).
    """
    role = colonne["role"]
    cible = colonne["colonne_brute"] if colonne["derivee"] else colonne["nom"]
    identifiant = colonnes_de_jointure_cache[tour][role]
    brutes: dict[str, float] = {}
    for ligne in charges[role]:
        nom = cle_jointure(ligne[identifiant], FICHIERS_PAR_TOUR[tour][role], gel)
        valeur = valeur_numerique(ligne.get(cible, ""))
        if valeur is None:
            continue
        if colonne["derivee"]:
            longueur = longueurs.get(nom)
            if not longueur:
                continue
            valeur = valeur / longueur
        brutes[nom] = valeur
    orientees = orienter(list(brutes.values()), colonne["direction"])
    return dict(zip(brutes.keys(), orientees))


# Cache de la table de jointure, rempli une fois par tour par `evaluer_tour`.
colonnes_de_jointure_cache: dict[str, dict[str, str]] = {}


def population_reelle(valeurs: dict[str, float],
                      classes: dict[str, str]) -> dict[str, Any]:
    """Population réelle d'une colonne : intersection de l'évaluation et du renseigné."""
    liants = [n for n, c in classes.items() if c == "POSITIF" and n in valeurs]
    non_liants = [n for n, c in classes.items() if c == "NEGATIF" and n in valeurs]
    hors = sorted({n for n, c in classes.items()
                   if c in ("POSITIF", "NEGATIF")} - set(valeurs))
    return {
        "n_positifs": len(liants), "n_negatifs": len(non_liants),
        "liants": liants, "non_liants": non_liants,
        "n_hors_population_reelle": len(hors),
        "designs_hors_population_reelle": hors,
    }


# --------------------------------------------------------------------------
# Point 7 — contrôle de distribution, par colonne et par cas
# --------------------------------------------------------------------------

def distribution_par_cas(valeurs: dict[str, float],
                         classes: dict[str, str],
                         reelle: dict[str, Any]) -> dict[str, Any]:
    """Point 7 — exclus du cas a et du cas b, séparément, contre les inclus.

    Gel, `statut_liaison_non_etabli.controle_obligatoire_distribution_exclus_inclus
    .statistique_declaree` : les deux cas sont comparés SÉPARÉMENT, leurs causes
    pouvant biaiser en sens opposés. En R2 le cas b est vide et sa ligne est
    rendue avec n = 0 plutôt que omise.
    """
    inclus = [valeurs[n] for n in reelle["liants"] + reelle["non_liants"]]
    resultat: dict[str, Any] = {}
    for etiquette, cas in (("cas_a", "CAS_A_NON_EXPRIME"), ("cas_b", "CAS_B_DISCORDANT")):
        exclus = [valeurs[n] for n, c in classes.items()
                  if c == cas and n in valeurs]
        resultat[etiquette] = controle_distribution(exclus, inclus)
    return resultat


# --------------------------------------------------------------------------
# Point 8 — redondance, deux mesures par tour
# --------------------------------------------------------------------------

def redondance_du_tour(gel: dict[str, Any],
                       result: list[dict[str, str]],
                       classes: dict[str, str]) -> dict[str, Any]:
    """Point 8 — mesure principale et mesure secondaire, les deux rapportées.

    Gel, `redondance_du_jeu.mesure_ajoutee.perimetre_du_voisinage` : la
    principale restreint les paires à la population d'évaluation, dont
    l'indépendance affecte l'intervalle ; la secondaire les forme sur TOUS les
    designs distribués et décrit le jeu. Jamais l'une à la place de l'autre.
    """
    seuil = gel["redondance_du_jeu"]["mesure_ajoutee"]["seuil"]
    sequences = {l["name"]: l["sequence"] for l in result}
    evaluee = {n: s for n, s in sequences.items()
               if classes.get(n) in ("POSITIF", "NEGATIF")}
    principale = redondance(evaluee, seuil)
    secondaire = redondance(sequences, seuil)
    for mesure, population in ((principale, evaluee), (secondaire, sequences)):
        mesure["par_classe"] = {
            classe: sum(1 for n in mesure["designs_avec_voisin"]
                        if classes.get(n) == classe)
            for classe in ("POSITIF", "NEGATIF", "CAS_A_NON_EXPRIME", "CAS_B_DISCORDANT")
        }
        del mesure["designs_avec_voisin"]
    return {
        "mesure_principale_population_d_evaluation": principale,
        "mesure_secondaire_tous_designs_distribues": secondaire,
    }


# --------------------------------------------------------------------------
# Points 1 à 8 enchaînés, par tour — N'ÉVALUE AUCUNE AUC
# --------------------------------------------------------------------------

def preparer_tour(gel: dict[str, Any], tour: str) -> dict[str, Any]:
    """Enchaîne les points 1 à 8 d'un tour, sans calculer aucune métrique.

    Le point 9 — verdict — et le point 10 — assemblage et écriture — NE SONT PAS
    ÉCRITS. Cette fonction s'arrête donc avant tout appel à `evaluer_colonne` et
    `evaluer_temoin`, qui sont les deux seules fonctions du module non atteintes
    depuis `principal()` : elles calculent une AUC, et les appeler maintenant
    serait voir les chiffres avant le gel. Leur non-atteignabilité n'est pas un
    oubli, elle est la trace exacte de ce qui reste à écrire.
    """
    charges = charger_tour(tour)
    colonnes_de_jointure_cache[tour] = colonnes_de_jointure(gel)
    jointure = joindre_tour(tour, charges, gel)
    # Point 3 — collisions de nom et de séquence, rapportées même à zéro.
    collisions = comptes_de_collisions(charges["result"])

    if tour == "R1":
        classement = classer_designs_r1(charges["result"], charges["replicate"])
    else:
        classement = classer_designs_r2(charges["result"])
    pop = populations(tour, charges["result"], classement, gel)
    classes = classement["classes"]

    temoins = colonnes_temoins(gel, charges["result"])
    colonnes = colonnes_du_gel(gel, tour)
    resolution = resoudre_colonnes(tour, colonnes, charges)

    longueurs = {l["name"]: float(len("".join(l["sequence"].split())))
                 for l in charges["result"]}
    graine = graine_du_gel(gel, None)
    par_colonne: dict[str, Any] = {}
    for colonne in colonnes:
        valeurs = valeurs_de_colonne(colonne, charges, tour, longueurs, gel)
        reelle = population_reelle(valeurs, classes)
        identifiant = f"{colonne['nom']}@{colonne['role']}"
        colonne = {**colonne, "identifiant": identifiant}
        par_colonne[identifiant] = {
            "colonne": colonne,
            "scores_liants": [valeurs[n] for n in reelle["liants"]],
            "scores_non_liants": [valeurs[n] for n in reelle["non_liants"]],
            "graine_colonne": graine_de_colonne(graine, tour, colonne["nom"], gel),
            "population_reelle": reelle,
            "distribution": distribution_par_cas(valeurs, classes, reelle),
        }
    par_temoin: dict[str, Any] = {}
    for nom, valeurs in temoins.items():
        reelle = population_reelle(valeurs, classes)
        par_temoin[nom] = {
            "colonne": {"identifiant": nom, "nom": nom,
                        "direction": "sans_orientation", "derivee": False,
                        "colonne_brute": None},
            "scores_liants": [valeurs[n] for n in reelle["liants"]],
            "scores_non_liants": [valeurs[n] for n in reelle["non_liants"]],
            "population_reelle": reelle,
            "graine_colonne": graine_de_colonne(graine, tour, nom, gel),
            "distribution": distribution_par_cas(valeurs, classes, reelle),
        }
    return {
        "tour": tour,
        "jointure": jointure,
        "collisions": collisions,
        "classes": classes,
        "populations": pop,
        "resolution_des_colonnes": resolution,
        "colonnes": par_colonne,
        "temoins": par_temoin,
        "redondance": redondance_du_tour(gel, charges["result"], classes),
        "regime": None,
    }


# --------------------------------------------------------------------------
# Points 9 et 10 — verdict, assemblage et écriture
# --------------------------------------------------------------------------
#
# Les noms de champs ci-dessous ne sont pas une liste parallèle à celle du gel :
# ce sont LES NOMS EMPLOYÉS POUR CONSTRUIRE les enregistrements, par `_nommer`.
# Leur union doit couvrir exactement `sorties.champs`, et `verifier_champs` le
# contrôle. Une divergence fait sortir en CONFORMITE.

CHAMPS_PAR_COLONNE = (
    "colonne_metrique", "sens_declare", "auc", "ic95_bas", "ic95_haut",
    "verdict_colonne", "n_liants", "n_non_liants", "metriques_secondaires",
    "population_reelle_de_la_colonne", "n_positifs_population_reelle",
    "n_negatifs_population_reelle", "designs_hors_population_reelle_nommes",
    "controle_distribution_exclus_inclus", "n_exclus_non_exprimes_par_colonne",
    "meilleure_ligne_base_triviale", "ecart_colonne_moins_meilleure_ligne_base",
    "depasse_la_meilleure_ligne_base_triviale",
    "lecture_de_la_comparaison_aux_temoins", "colonne_derivee_par_residu",
    "colonne_brute_associee", "auc_sensibilite_seuil_kd_strict",
    "auc_sensibilite_majorite_cas_b", "auc_sous_le_seuil_detectable",
)

CHAMPS_PAR_TOUR = (
    "tour", "n_doublons_internes", "n_exclus_non_exprimes_par_tour",
    "taux_non_expression_global", "taux_non_expression_par_classe",
    "ecart_taux_non_expression_points", "alerte_ecart_non_expression",
    "alerte_ecart_non_expression_tautologique", "ligne_base_hasard",
    "reperes_historiques", "hors_etalonnage", "definition_liant_appliquee",
    "definition_liant_regle_principale_ou_sensibilite",
    "n_exclus_cas_a_non_exprimes", "n_exclus_cas_b_replicats_discordants",
    "n_designs_sur_un_seul_replicat_mesure_par_tour_et_par_classe",
    "n_valeurs_kd_censurees", "designs_en_desaccord_entre_codages_nommes",
    "lignes_base_triviales", "barre_temoins_sous_bruit_pur",
    "auc_minimale_detectable", "statut_de_puissance_du_tour",
    "franchissements_attendus_sous_h0", "franchissements_observes",
    "regime_du_tour", "r1_n_colonnes_auc_ponctuelle_au_dessus_du_seuil_detectable",
    "r1_mention_compte_non_informatif", "redondance_n_designs_avec_voisin_au_seuil",
    "redondance_proportion", "redondance_par_classe",
    "redondance_quantiles_similarite_max", "graine", "sha256_code", "sha256_gel", "sha256_protocole", "commits_sources",
    "versions_logiciels", "post_hoc",
)


def _nommer(noms: Sequence[str], valeurs: Sequence[Any]) -> dict[str, Any]:
    """Associe des noms déclarés à des valeurs, en refusant tout décalage.

    `zip` tronquerait en silence un enregistrement incomplet : un champ du
    verdict manquerait sans qu'aucune erreur ne paraisse.
    """
    if len(noms) != len(valeurs):
        raise ErreurConformite(
            "décalage entre les noms de champs déclarés et les valeurs produites",
            details={"n_noms": len(noms), "n_valeurs": len(valeurs)},
        )
    return dict(zip(noms, valeurs))


def verifier_champs(gel: dict[str, Any]) -> dict[str, Any]:
    """L'union des champs produits couvre EXACTEMENT `sorties.champs`."""
    produits = set(CHAMPS_PAR_COLONNE) | set(CHAMPS_PAR_TOUR)
    attendus = set(gel["sorties"]["champs"])
    manquants, surnumeraires = sorted(attendus - produits), sorted(produits - attendus)
    if manquants or surnumeraires:
        raise ErreurConformite(
            "les champs produits ne couvrent pas exactement `sorties.champs`",
            remede="un champ du gel non produit, ou produit sans être déclaré, est un verdict incomplet",
            details={"manquants": manquants, "surnumeraires": surnumeraires},
        )
    return {"n_produits": len(produits), "n_attendus": len(attendus),
            "n_par_colonne": len(CHAMPS_PAR_COLONNE),
            "n_par_tour": len(CHAMPS_PAR_TOUR)}


def sans_objet(gel: dict[str, Any], champ: str, tour: str) -> dict[str, Any] | None:
    """Rend la valeur d'un champ SANS OBJET : null avec son motif, jamais omis.

    Gel, `sorties.champ_sans_objet_rendu_a_null`. La règle vaut pour TOUT champ
    futur sans objet, et les cas nommés y sont déclarés. Un champ sans objet non
    déclaré au gel rend `None` nu : c'est la seule forme qui n'invente pas de
    motif, et elle est visible au verdict.
    """
    for cas in gel["sorties"]["champ_sans_objet_rendu_a_null"]["cas_nommes"]:
        if cas["champ"] == champ and cas["sans_objet_sur"] == tour:
            return {
                "valeur": None,
                "motif": cas["motif"],
                "information_de_substitution": cas["information_de_substitution"],
            }
    return None


def seuil_de_puissance(gel: dict[str, Any], tour: str, lecture_id: str) -> dict[str, Any]:
    """AUC minimale détectable du tour, LUE DU GEL par `lecture_id`."""
    for entree in gel["puissance"]["seuils"]:
        if entree["tour"] == tour and entree["lecture_id"] == lecture_id:
            return entree
    raise ErreurConfiguration(
        f"aucun seuil de puissance au gel pour {tour}/{lecture_id}",
        details={"lectures_au_gel": [s["lecture_id"] for s in gel["puissance"]["seuils"]]},
    )


def barre_sous_bruit_pur(gel: dict[str, Any], tour: str) -> dict[str, Any] | None:
    """Barre des témoins sous absence d'information, LUE DU GEL."""
    bloc = gel["lignes_base_triviales"]["asymetrie_de_lecture"]
    for entree in bloc["esperance_du_maximum_des_cinq_temoins"]["valeurs"]:
        if entree["tour"] == tour:
            return entree
    return None


def verdict_de_colonne(gel: dict[str, Any], tour: str,
                       colonne: dict[str, Any],
                       mesure: dict[str, Any],
                       prepare: dict[str, Any],
                       meilleur_temoin: dict[str, Any],
                       seuil_detectable: float) -> dict[str, Any]:
    """Point 9 — verdict d'une colonne.

    La règle de décision ne s'applique qu'à R2 : sur R1 toute colonne reçoit
    `SANS_VERDICT` (gel, `puissance.regime_de_r1_sans_verdict`).

    La comparaison aux témoins porte sur la statistique SANS ORIENTATION, en
    valeur ponctuelle, et sa lecture est ASYMÉTRIQUE (gel,
    `lignes_base_triviales.asymetrie_de_lecture`).
    """
    rd = gel["regle_decision"]
    auc = mesure["auc"]

    if mesure.get("bloquee"):
        # Colonne NOMMÉE au verdict comme bloquée, sans verdict ni intervalle.
        # « aucun verdict n'est rendu » : BLOQUEE n'est ni SEPARATION_ETABLIE ni
        # NON_ETABLIE, c'est l'absence de verdict, déclarée.
        return _nommer(CHAMPS_PAR_COLONNE, (
            colonne["identifiant"], colonne["direction"],
            auc, None, None, "BLOQUEE_INCOHERENCE_DE_SIGNE",
            mesure["n_liants"], mesure["n_non_liants"],
            None,
            mesure.get("population_reelle"),
            (mesure.get("population_reelle") or {}).get("n_positifs"),
            (mesure.get("population_reelle") or {}).get("n_negatifs"),
            (mesure.get("population_reelle") or {}).get("designs_hors_population_reelle"),
            mesure.get("distribution"),
            ((mesure.get("distribution") or {}).get("cas_a", {}).get("exclus", {})
             or {}).get("n"),
            None, None, None,
            {"lecture": "AUCUNE : la colonne est bloquée, elle n'est pas comparée "
                        "aux témoins", "detail": mesure["detail_rendu_par_la_fonction"]},
            colonne["derivee"], colonne["colonne_brute"],
            # `auc_sensibilite_seuil_kd_strict` reste à `None` nu : défaut
            # consigné, dont la réparation est l'amendement refusé à J10.
            #
            # `auc_sensibilite_majorite_cas_b` passe en revanche par
            # `sans_objet`, COMME DANS LA BRANCHE NORMALE. La version antérieure
            # écrivait `None` nu ici, ce qui contredisait
            # `sorties.champ_sans_objet_rendu_a_null.regle` — « UN CHAMP SANS
            # OBJET EST RENDU A null AVEC SON MOTIF, JAMAIS OMIS » — pour les
            # seules colonnes bloquées, alors que les 44 autres portaient bien
            # leur motif dans le même lancement. Le motif n'est pas inventé : le
            # cas nommé « cas b VIDE en R2 » existe déjà au gel, et il est vrai
            # indépendamment du blocage de la colonne.
            None,
            sans_objet(gel, "auc_sensibilite_majorite_cas_b", tour),
            None,
        ))
    # Bornes posées par `evaluer_colonne` : la basse est arbitrée entre
    # percentile et BCa, la haute est celle de la méthode primaire.
    bas = mesure["ic95_bas"]
    haut = mesure["ic95_haut"]

    if regime_du_tour(gel, tour) == "SANS_VERDICT":
        verdict = "SANS_VERDICT"
    elif bas > rd["seuil_borne_inferieure"]:
        verdict = rd["verdict_si_franchi"]
    else:
        verdict = rd["verdict_sinon"]

    barre = meilleur_temoin["statistique_sans_orientation"]
    depasse = auc > barre
    lecture = (
        "RESULTAT_FORT : dépasse une barre conservatrice, gonflée deux fois"
        if depasse else
        "RESULTAT_AFFAIBLI : n'a pas dépassé une barre conservatrice ; "
        "cela NE DÉMONTRE PAS l'absence d'apport"
    )
    reelle = mesure["population_reelle"]
    return _nommer(CHAMPS_PAR_COLONNE, (
        colonne["identifiant"],
        colonne["direction"],
        auc, bas, haut, verdict,
        mesure["n_liants"], mesure["n_non_liants"],
        mesure["metriques_secondaires"],
        reelle,
        reelle["n_positifs"], reelle["n_negatifs"],
        reelle["designs_hors_population_reelle"],
        mesure["distribution"],
        mesure["distribution"]["cas_a"]["exclus"]["n"],
        {"temoin": meilleur_temoin["nom"], "statistique_sans_orientation": barre},
        auc - barre, depasse, lecture,
        colonne["derivee"], colonne["colonne_brute"],
        mesure.get("auc_sensibilite_seuil_kd_strict"),
        mesure.get("auc_sensibilite_majorite_cas_b",
                   sans_objet(gel, "auc_sensibilite_majorite_cas_b", tour)),
        auc < seuil_detectable,
    ))


def verdict_du_tour(gel: dict[str, Any], tour: str, prepare: dict[str, Any],
                    colonnes: list[dict[str, Any]],
                    temoins: dict[str, Any],
                    meilleur_temoin: dict[str, Any],
                    seuil: dict[str, Any],
                    integrite: dict[str, Any],
                    graine: int) -> dict[str, Any]:
    """Point 9 — champs de tour, dont les franchissements et la puissance."""
    pop = prepare["populations"]
    red = prepare["redondance"]["mesure_principale_population_d_evaluation"]
    mult = gel["colonnes_evaluees"]["multiplicite_declaree"]
    attendus = mult["franchissements_attendus_sous_h0_par_tour"][tour]
    regime = regime_du_tour(gel, tour)

    # Gel, `sorties.champ_sans_objet_rendu_a_null` : un champ sans objet est
    # rendu à null AVEC SON MOTIF, jamais omis — une ligne absente se lirait
    # comme un contrôle non fait.
    verdicts = [c["verdict_colonne"] for c in colonnes]
    if regime == "SANS_VERDICT":
        franchis = sans_objet(gel, "franchissements_observes", tour)
        au_dessus = sum(1 for c in colonnes if not c["auc_sous_le_seuil_detectable"])
    else:
        franchis = verdicts.count(gel["regle_decision"]["verdict_si_franchi"])
        au_dessus = sans_objet(gel, "r1_n_colonnes_auc_ponctuelle_au_dessus_du_seuil_detectable", tour)

    nx = pop["exclus"]
    taux_global = nx["cas_a"] / pop["n_designs_distribues"]
    # Gel, `denominateurs_du_taux_de_non_expression` : un design non exprimé N'A
    # PAS DE CLASSE, donc les deux dénominateurs sont déclarés en entier, et le
    # chiffre est une CONVENTION DE REPORT — non une estimation de ce que les
    # non exprimés auraient été.
    n_pos = pop["regle_principale"]["n_positifs"]
    n_neg = pop["regle_principale"]["n_negatifs"]
    taux_classe = {
        "liants": {
            "taux": 0.0,
            "numerateur": 0, "denominateur": n_pos,
            "motif": "nul par construction : un design non exprimé n'a jamais "
                     "atteint l'essai de liaison, il ne peut donc pas être liant",
        },
        "non_liants": {
            "taux": nx["cas_a"] / max(1, nx["cas_a"] + n_neg),
            "numerateur": nx["cas_a"], "denominateur": nx["cas_a"] + n_neg,
            "motif": "les non exprimés sont comptés contre les négatifs établis",
        },
        "nature": "CONVENTION DE REPORT, non une estimation",
        "lecture_a_interdire": "ce chiffre NE DIT PAS que les non-liants "
            "s'expriment moins bien : le statut de liaison des non exprimés est "
            "précisément INCONNU, et les ranger au dénominateur des non-liants "
            "est une convention, pas une mesure",
    }
    ecart = abs(taux_classe["non_liants"]["taux"] - taux_classe["liants"]["taux"]) * 100.0
    sa = gel["statut_liaison_non_etabli"]

    return _nommer(CHAMPS_PAR_TOUR, (
        tour,
        prepare["collisions"]["collisions_de_sequence_designs"],
        nx["cas_a"], taux_global, taux_classe, ecart,
        ecart > sa["seuil_alerte_ecart_echec_liants_non_liants_points"],
        sa["nature_tautologique_de_l_alerte"],
        gel["lignes_base"][0]["description"],
        gel["references_externes"]["reperes_historiques"],
        gel["hors_etalonnage"]["valeur"],
        gel["definition_liant"]["regle_principale"]["id"],
        "regle_principale",
        nx["cas_a"], nx["cas_b"],
        pop["n_designs_sur_un_seul_replicat_mesure_par_classe"],
        pop["sensibilite_kd_strict"]["n_censures_au_seuil"],
        gel["definition_liant"]["desaccord_entre_les_deux_codages"][tour.lower()],
        temoins, meilleur_temoin.get("barre_sous_bruit_pur"),
        seuil["auc_minimale_detectable"],
        gel["puissance"][f"consequence_{tour.lower()}"]["statut"],
        attendus, franchis, regime, au_dessus,
        (gel["puissance"]["regime_de_r1_sans_verdict"]["ce_que_r1_rapporte_en_plus"]
         if regime == "SANS_VERDICT" else None),
        red["n_avec_voisin_au_seuil"], red["proportion"], red["par_classe"],
        red["quantiles_similarite_max"],
        graine,
        integrite["sha256_code"],
        integrite["sha256_gel"], integrite["sha256_protocole"],
        integrite["commits_sources"], integrite["versions_logiciels"],
        False,
    ))


def chemin_du_verdict(gel: dict[str, Any], tour: str, sha_gel: str) -> Path:
    """Le chemin du verdict, LU DU GEL — `sorties.fichier` le nomme.

    Gabarit du gel :
        resultats/validation_externe/adaptyv_egfr/<tour>/<horodatage>-<sha-config>/verdict.json

    `<sha-config>` vaut l'EMPREINTE DU GEL, et cela SUIT du gel lui-même :
    `sorties.sha256_config_retire.motif` énonce que « L'etape 8 n'a AUCUNE
    configuration distincte du gel : LE GEL EST LA CONFIGURATION » et que le
    champ retiré « dupliquait donc toujours 'sha256_gel', valeur pour valeur ».
    La configuration étant le gel, l'empreinte de la configuration est celle du
    gel. Ce n'est pas un choix d'implémentation : c'est l'identité que le gel
    pose. La `condition_de_retour` du même bloc la confirme en négatif — une
    configuration distincte exigerait un amendement, donc il n'en existe pas.

    Le gabarit n'est pas recopié ici : il est lu, et les trois marques
    substituées. Un chemin redéclaré en littéral dériverait du gel comme la
    table de jointure en avait dérivé.
    """
    gabarit = gel["sorties"]["fichier"]
    for marque in ("<tour>", "<horodatage>", "<sha-config>"):
        if marque not in gabarit:
            raise ErreurConformite(
                f"le gabarit de chemin du gel ne porte pas la marque {marque}",
                details={"gabarit": gabarit})
    horodatage = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    relatif = (gabarit.replace("<tour>", tour)
                      .replace("<horodatage>", horodatage)
                      .replace("<sha-config>", sha_gel[:8]))
    return RACINE / relatif


def assembler_et_ecrire(gel: dict[str, Any],
                        verdicts: dict[str, Any],
                        destination: Path) -> Path:
    """Point 10 — écrit le `verdict.json`. Jamais de résultat partiel."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporaire = destination.with_suffix(".json.partiel")
    temporaire.write_text(
        json.dumps(verdicts, ensure_ascii=False, indent=2, sort_keys=False),
        encoding="utf-8")
    temporaire.replace(destination)   # remplacement atomique
    return destination


def regime_du_tour(gel: dict[str, Any], tour: str) -> str:
    """R1 ne reçoit aucun verdict ; R2 conserve les siens.

    Gel, `puissance.regime_de_r1_sans_verdict` et `regle_decision.perimetre`.
    """
    return "SANS_VERDICT" if tour == "R1" else "VERDICT_PAR_COLONNE"


def exiger_declaration_prealable(gel: dict[str, Any], tour: str, graine: int) -> None:
    """Le passage doit être déclaré AVANT son lancement, au registre.

    Gel, `heritage.registre_de_discipline_adopte` : obligation du §10.6 de
    l'étape 7, adoptée explicitement malgré le statut hors étalonnage. Ce script
    LIT le registre et n'y écrit JAMAIS — il ne doit pas écrire sa propre
    autorisation.
    """
    registre = RACINE / "journal" / "evaluations.json"
    if not registre.is_file():
        raise ErreurDiscipline(
            "registre des évaluations absent : aucun passage ne peut être autorisé",
            remede="déclarer le passage avec scripts/declarer_evaluation.py avant de lancer celui-ci",
        )
    inscrits = json.loads(registre.read_text(encoding="utf-8"))
    # Le registre est PARTAGÉ avec l'étape 7 : son conteneur de déclarations est
    # `declarations`. La version antérieure lisait une clé `evaluations` qui
    # n'existe pas, donc une liste vide, donc AUCUNE déclaration ne pouvait
    # jamais être trouvée. L'absence du conteneur attendu sort en CONFORMITE —
    # elle signale un registre d'une autre forme, non une absence de déclaration.
    if not isinstance(inscrits, dict) or "declarations" not in inscrits:
        raise ErreurConformite(
            "le registre ne porte pas de conteneur `declarations`",
            remede=(
                "conclure à l'absence de déclaration sur un registre d'une autre "
                "forme serait confondre « non déclaré » et « illisible »"
            ),
            details={"cles_trouvees": sorted(inscrits) if isinstance(inscrits, dict)
                     else type(inscrits).__name__},
        )
    attendu = {
        "etape": "08",
        "version_gel": gel["version"],
        "tour": tour,
        "graine": graine,
    }
    for entree in inscrits["declarations"]:
        if all(entree.get(k) == v for k, v in attendu.items()):
            return
    raise ErreurDiscipline(
        f"passage non déclaré au registre : étape 08, tour {tour}, gel {gel['version']}",
        remede=(
            "déclarer le passage AVANT de le lancer, avec la version du gel, les "
            "empreintes, la graine et le tour ; ce script ne s'autorise pas lui-même"
        ),
        details={"attendu": attendu},
    )


def signalement_du_desaccord(tour: str, identifiant: str,
                             bornes: dict[str, Any] | None) -> dict[str, Any] | None:
    """Gel, `incertitude.regle_desaccord` : « ...**et_signaler** ».

    LE GEL EXIGE UN SIGNALEMENT, ET N'EN NOMME PAS LA DESTINATION. Là où il veut
    le verdict, il le dit : `regle_decision.commentaire_unilateral` — « signale
    en toutes lettres AU VERDICT » ; `desaccord_entre_les_deux_codages` — « est
    NOMME au verdict ». `regle_desaccord` ne le dit pas, et `sorties.champs`
    n'ouvre AUCUN champ pour lui : y en ajouter un serait un amendement, refusé
    à l'étape J10. Le signalement va donc là où le dépôt met déjà les contrôles
    non bloquants — `criblage.alertes`, bandeau de rappel et registre
    `journal/alertes.md` — dont l'en-tête décrit exactement ce cas : « un
    contrôle dont l'échec n'alimente qu'un chiffre ne se voit que si quelqu'un
    lit le chiffre ».

    Pourquoi c'était un BOGUE et non un amendement. `arbitrer_bornes` PRODUIT
    déjà `ecart_signale` — couche héritée, non touchée — et **personne ne le
    consommait** : `grep ecart_signale` ne le trouvait qu'aux deux lignes qui
    l'écrivent. Il n'atteignait le verdict que pour les cinq témoins, en
    passager du dictionnaire entier écrit sous le champ 36
    `lignes_base_triviales`, par accident du chemin d'écriture. Pour les 26
    colonnes — celles qui porteront les verdicts de R2 — il n'était émis
    NULLE PART. Le gel, lu sans le code, exigeait déjà ce signalement : le
    rendre effectif conforme le script, donc c'est un bogue.

    Les témoins ne sont PAS redoublés ici : leur signalement existe déjà au
    verdict. Le strict nécessaire est de signaler ce qui ne l'était pas.
    """
    if not bornes or not bornes.get("ecart_signale"):
        return None
    ecart = bornes.get("ecart_bornes_basses")
    if ecart is None:
        # `arbitrer_bornes` force `ecart_signale` à vrai quand le BCa n'a pas pu
        # être calculé : le gel l'exige en contrôle, son absence se signale.
        return {
            "objet": "desaccord_bornes_basses",
            "mesure": f"{tour}/{identifiant}",
            "message": (
                "BCa non calculable, donc aucun contrôle de la borne basse : "
                "borne retenue %.6f par percentile. Motif : %s"
                % (bornes.get("borne_retenue"), bornes.get("motif_bca"))
            ),
        }
    return {
        "objet": "desaccord_bornes_basses",
        "mesure": f"{tour}/{identifiant}",
        "message": (
            "bornes basses en désaccord de %.6f, au-delà du seuil de %s : "
            "percentile %.6f, BCa %.6f. Borne retenue %.6f, par %s — la plus "
            "basse, comme l'exige regle_desaccord."
            % (ecart, bornes.get("seuil_de_signalement"),
               bornes.get("ic_bas_percentile"), bornes.get("ic_bas_bca"),
               bornes.get("borne_retenue"), bornes.get("source"))
        ),
    }


def signaler_classement_inverse(gel: dict[str, Any], tour: str,
                                colonnes: list[dict[str, Any]]) -> dict[str, Any]:
    """Gel, `regle_decision.commentaire_unilateral` : le cas unilatéral inverse
    est « signale EN TOUTES LETTRES AU VERDICT ».

    POURQUOI CE BLOC EST HORS DE `sorties.champs`, ET POURQUOI C'EST UN BOGUE.
    `sorties.champs` énumère les champs des ENREGISTREMENTS — 24 par colonne,
    38 par tour — et non les clés du DOCUMENT. Le verdict portait déjà, avant le
    gel, sept clés qui n'y figurent pas : `etape`, `version_du_gel`,
    `statut_du_gel`, `git`, `tours`, et par tour `resume`, `colonnes`,
    `redondance`, `collisions`, `jointure`, `resolution_des_colonnes`. Le gel
    énumère des champs EXIGÉS, non une liste fermée.

    Le dépôt a déjà emprunté cette voie : le comptage et le nommage des colonnes
    bloquées, que le gel exige aussi « NOMMEE AU VERDICT » et qu'aucun des 62
    champs ne pouvait accueillir, ont été ajoutés dans `resolution_des_colonnes`
    au commit `edf773c` (étape J7), qualifiés de bogue, `verifier_champs` restant
    à 62 = 62. Le présent bloc est le même geste pour la même raison : refuser
    cette voie ici tout en l'ayant retenue là serait une asymétrie que le texte
    du gel ne porte pas.

    POURQUOI EN TOUTES LETTRES, ET NON UN BOOLÉEN. Le cas est DÉDUCTIBLE des
    champs présents — `ic95_haut < 0,5` se lit sur deux champs — mais le gel
    distingue explicitement « signalé en toutes lettres » de « déductible » :
    `alerte_ecart_non_expression_tautologique` existe précisément parce qu'un
    chiffre qu'il faut interpréter n'est pas un signalement, et
    `champ_sans_objet_rendu_a_null.motif` dit que « rien ne distingue au verdict
    un champ qu'on a omis d'un champ qu'on a oublié de calculer ». Chaque colonne
    concernée reçoit donc une PHRASE qui la nomme, donne sa borne haute, et
    énonce les deux lectures que le gel attache au cas.

    Le bloc est présent même quand aucune colonne n'est concernée, et il le dit :
    une clé absente se lirait comme un contrôle non fait.
    """
    rd = gel["regle_decision"]
    seuil = rd["seuil_borne_inferieure"]
    bloc: dict[str, Any] = {
        "clause_du_gel": rd["commentaire_unilateral"],
        "unilateral": rd["unilateral"],
        "regle_appliquee": (
            "Une colonne tombe dans le cas unilatéral inverse lorsque la borne "
            "HAUTE de son intervalle de confiance à 95 %% est strictement "
            "inférieure à %s, c'est-à-dire lorsque l'intervalle entier est sous "
            "le seuil. Le critère porte sur l'intervalle et non sur l'AUC "
            "ponctuelle, par cohérence avec `auc_ponctuelle_insuffisante`." % seuil
        ),
    }

    # `regle_decision.perimetre` : R2 uniquement. Sur R1 aucune colonne ne reçoit
    # de verdict, donc aucune ne peut « ressortir en NON_ETABLIE » : la clause
    # n'y a pas d'objet, et c'est écrit plutôt que laissé à l'absence.
    if regime_du_tour(gel, tour) != "VERDICT_PAR_COLONNE":
        bloc["sans_objet_sur_ce_tour"] = (
            "La clause ne s'applique pas au tour %s : `regle_decision.perimetre` "
            "la restreint à R2, et aucune colonne de ce tour ne reçoit de verdict "
            "(`puissance.regime_de_r1_sans_verdict`). Les bornes sont néanmoins "
            "rapportées par colonne, et un lecteur peut les examiner." % tour
        )
        bloc["n_colonnes_signalees"] = None
        bloc["colonnes_signalees"] = None
        return bloc

    signalees: list[dict[str, Any]] = []
    for c in colonnes:
        haut = c["ic95_haut"]
        if haut is None or haut >= seuil:
            continue
        signalees.append({
            "colonne_metrique": c["colonne_metrique"],
            "sens_declare": c["sens_declare"],
            "auc": c["auc"],
            "ic95_bas": c["ic95_bas"],
            "ic95_haut": haut,
            "verdict_colonne": c["verdict_colonne"],
            "signalement": (
                "L'intervalle de confiance à 95 %% de la colonne « %s » est "
                "ENTIÈREMENT SOUS %s : sa borne haute vaut %.4f, pour une AUC de "
                "%.4f, sous la direction déclarée « %s ». Cette colonne classe "
                "donc significativement À L'ENVERS. Le gel y voit soit une "
                "INVERSION DE SIGNE NON DÉTECTÉE (voir `sens_des_scores`), soit "
                "un EFFET RÉEL OPPOSÉ À L'ATTENDU. Le test étant unilatéral, "
                "elle ressort en %s et NON en résultat remarquable."
                % (c["colonne_metrique"], seuil, haut, c["auc"],
                   c["sens_declare"], c["verdict_colonne"])
            ),
        })

    signalees.sort(key=lambda s: s["auc"])
    bloc["n_colonnes_signalees"] = len(signalees)
    bloc["colonnes_signalees"] = signalees
    if not signalees:
        bloc["mention_si_aucune"] = (
            "Aucune colonne du tour %s ne tombe dans le cas unilatéral inverse : "
            "aucune n'a de borne haute d'intervalle strictement inférieure à %s. "
            "Le contrôle a été fait, et son résultat est négatif." % (tour, seuil)
        )
    return bloc


def principal() -> Conclusion:
    # Le gel porte `tours.analyse_separee_obligatoire` et parle du « tour visé »
    # AU SINGULIER dans la règle de déclaration : UN PASSAGE VISE UN TOUR. La
    # version antérieure bouclait sur tous les tours et exigeait une déclaration
    # pour chacun, ce qui rendait impossible un lancement sur un seul.
    #
    # `--tour` sélectionne CE QUI est traité, jamais LA MANIÈRE : la règle de
    # travail du projet l'admet à ce titre.
    analyseur = argparse.ArgumentParser(
        description="Étape 8 — validation externe, sur UN tour.")
    analyseur.add_argument("--tour", required=True,
                           help="le tour visé, au singulier")
    arguments = analyseur.parse_args()

    # Les quatre contrôles ordonnés du §0, AVANT tout calcul.
    etat = controles_du_paragraphe_0()
    gel = etat["gel"]

    tours_admis = gel["tours"]["identifiants"]
    if arguments.tour not in tours_admis:
        raise ErreurConfiguration(
            f"tour « {arguments.tour} » hors des tours déclarés au gel",
            remede="l'option sélectionne parmi des valeurs déclarées et refuse les autres",
            details={"tours_admis": tours_admis})
    tour_vise = arguments.tour

    # --- À partir d'ici, le gel est gelé et les données sont vérifiées. -----
    # Ce point n'est PAS atteint tant que le gel est en « redaction » : le
    # contrôle de rang 2 a déjà levé GEL_PROVISOIRE. Le corps est écrit, et il
    # n'a jamais été exécuté.
    graine = graine_du_gel(gel, None)
    champs = verifier_champs(gel)

    exiger_declaration_prealable(gel, tour_vise, graine)

    integrite = {
        # Pas de `sha256_config` : l'étape 8 n'a aucune configuration distincte
        # du gel — le gel EST la configuration — et le champ dupliquerait
        # toujours `sha256_gel`. Retiré en version 0.13.0 ; il ne reviendra que
        # par amendement, s'il désigne un jour un fichier réel.
        "sha256_code": empreinte_arborescence(RACINE / "src" / "criblage"),
        "sha256_gel": etat["integrite"]["empreinte_gel"],
        "sha256_protocole": etat["integrite"]["empreinte_document"],
        "commits_sources": [
            {"id": s["id"], "commit": s["commit"]}
            for s in gel["jeux"]["sources_autorisees"]
        ],
        "versions_logiciels": versions_logiciels(),
    }

    total_bloquees = 0
    total_temoins_bloques = 0
    temoins_bloques_nommes: list[str] = []
    # Gel, `incertitude.regle_desaccord` : « ...et_signaler ». Voir
    # `signalement_du_desaccord` pour pourquoi ces alertes ne vont pas au
    # verdict — `sorties.champs` n'y ouvre aucun champ, et en ajouter un serait
    # l'amendement refusé à l'étape J10.
    alertes_desaccord: list[dict[str, Any]] = []
    verdict: dict[str, Any] = {
        "etape": "08",
        "version_du_gel": gel["version"],
        "statut_du_gel": gel["statut"],
        "git": etat_git(),
        "tours": {},
    }

    for tour in (tour_vise,):
        # Points 1 à 8.
        prepare = preparer_tour(gel, tour)
        prepare["regime"] = regime_du_tour(gel, tour)
        classes = prepare["classes"]
        seuil = seuil_de_puissance(gel, tour, "regle_principale")

        # Témoins : l'AUC reçoit l'intervalle, la statistique sans orientation
        # est une valeur ponctuelle SEULE (gel, `deux_objets_deux_traitements`).
        temoins: dict[str, Any] = {}
        for nom, infos in prepare["temoins"].items():
            mesure = evaluer_temoin(nom, infos["scores_liants"],
                                    infos["scores_non_liants"], gel,
                                    infos["graine_colonne"])
            mesure["nom"] = nom
            mesure["barre_sous_bruit_pur"] = barre_sous_bruit_pur(gel, tour)
            temoins[nom] = mesure

        # Gel, `lignes_base_triviales.traitement` + `echec_bloque_la_colonne` :
        # un témoin bloqué ne porte PAS de statistique sans orientation, donc il
        # n'entre pas dans le maximum. La barre ne peut pas se former sur une AUC
        # dont le contrôle de signe a refusé — et le témoin PEUT être cette
        # barre, puisque `regle_de_lecture` compare chaque colonne à « la
        # MEILLEURE des cinq lignes de base triviales ».
        #
        # Le témoin bloqué est NOMMÉ AU VERDICT dans `lignes_base_triviales`,
        # avec `bloquee` et son `detail_rendu_par_la_fonction` : aucun champ
        # n'est ajouté pour le dire.
        temoins_bloques_du_tour = sorted(
            nom for nom, m in temoins.items() if m.get("bloquee"))
        utilisables = [m for m in temoins.values() if not m.get("bloquee")]
        if not utilisables:
            raise ErreurConformite(
                "%s : les cinq témoins sont bloqués pour incohérence de signe, "
                "aucune barre de comparaison ne peut se former" % tour,
                remede=("`regle_de_lecture` compare chaque colonne à la meilleure "
                        "des cinq lignes de base triviales ; sans témoin "
                        "utilisable le tour n'a pas de barre et le lancement "
                        "s'arrête sans écrire de verdict"),
                details={"tour": tour, "temoins_bloques": temoins_bloques_du_tour},
            )
        meilleur_temoin = max(utilisables,
                              key=lambda m: m["statistique_sans_orientation"])
        total_temoins_bloques += len(temoins_bloques_du_tour)
        temoins_bloques_nommes.extend(
            "%s:%s" % (tour, n) for n in temoins_bloques_du_tour)

        # Point 9 — verdict par colonne, puis champs de tour.
        colonnes: list[dict[str, Any]] = []
        for identifiant, infos in prepare["colonnes"].items():
            mesure = evaluer_colonne(identifiant, infos["scores_liants"],
                                     infos["scores_non_liants"], gel,
                                     infos["graine_colonne"])
            mesure["population_reelle"] = infos["population_reelle"]
            mesure["distribution"] = infos["distribution"]
            signalement = signalement_du_desaccord(
                tour, identifiant, mesure.get("bornes_retenues"))
            if signalement is not None:
                alertes_desaccord.append(signalement)
            colonnes.append(verdict_de_colonne(
                gel, tour, infos["colonne"], mesure, prepare,
                meilleur_temoin, seuil["auc_minimale_detectable"]))

        bloquees = [c["colonne_metrique"] for c in colonnes
                    if c["verdict_colonne"] == "BLOQUEE_INCOHERENCE_DE_SIGNE"]
        resolution = {
            **prepare["resolution_des_colonnes"],
            "n_colonnes_bloquees_incoherence_de_signe": len(bloquees),
            "colonnes_bloquees_nommees": bloquees,
        }
        total_bloquees += len(bloquees)

        verdict["tours"][tour] = {
            "resume": verdict_du_tour(gel, tour, prepare, colonnes, temoins,
                                      meilleur_temoin, seuil, integrite, graine),
            "colonnes": colonnes,
            "redondance": prepare["redondance"],
            "collisions": prepare["collisions"],
            "jointure": prepare["jointure"],
            "resolution_des_colonnes": resolution,
            # Gel, `regle_decision.commentaire_unilateral`. Hors de
            # `sorties.champs`, comme `resolution_des_colonnes` : voir
            # `signaler_classement_inverse` pour le précédent et son motif.
            "classement_inverse_signale": signaler_classement_inverse(
                gel, tour, colonnes),
        }

    # Point 10 — assemblage et écriture.
    destination = chemin_du_verdict(gel, tour_vise, integrite["sha256_gel"])
    ecrit = assembler_et_ecrire(gel, verdict, destination)

    # Le signalement du gel est émis APRÈS l'écriture du verdict : une alerte
    # consignée pour un passage qui n'a rien écrit décrirait un passage qui n'a
    # pas eu lieu. Et il est émis AVANT la branche du code non nul, sinon il
    # serait perdu exactement quand une colonne est bloquée — `executer`
    # n'affiche son bandeau que sur le chemin `Conclusion`. Le bandeau est donc
    # affiché ici, pour les deux chemins, et `alertes_detaillees` n'est pas
    # passé aux `details` : il y déclencherait un second bandeau.
    n_consignees = consigner("08 — validation externe", tour_vise,
                             alertes_desaccord)
    for ligne in bandeau(alertes_desaccord):
        print(ligne)
    trace_desaccord = {
        "n_alertes_desaccord_bornes_basses": len(alertes_desaccord),
        "n_consignees_au_registre": n_consignees,
        "registre_des_alertes": "journal/alertes.md",
    }

    # Gel, `echec_bloque_la_colonne` : « L'execution sort en CODE RETOUR NON
    # NUL. » Le code non nul vient APRÈS l'écriture, jamais à sa place : la même
    # clause exige que la colonne soit NOMMÉE AU VERDICT, et on ne nomme pas une
    # colonne dans un document qui n'existe pas.
    #
    # Articulation avec `jamais_de_resultat_partiel_silencieux` — « Si le script
    # ne peut pas conclure, il sort en code non nul et n'ecrit pas de
    # verdict.json tronque ». Ce « ne peut pas conclure » NE COUVRE PAS un
    # lancement qui conclut sur les autres colonnes et déclare celle-ci bloquée :
    # le verdict écrit n'est pas TRONQUÉ, il est COMPLET et porte le blocage en
    # toutes lettres. Un verdict tronqué serait un verdict où la colonne bloquée
    # manquerait en silence — c'est exactement ce que cette correction évite.
    #
    # Un TÉMOIN bloqué entre ici au même titre, et le motif est plus fort encore :
    # `jamais_de_resultat_partiel_silencieux` — « S'il ne peut pas conclure, le
    # script sort en code retour NON NUL », propriété qui « vaut a tout instant
    # de l'execution ». Un témoin bloqué retire une des cinq lignes du maximum
    # que `regle_de_lecture` prescrit, et `asymetrie_de_lecture` chiffre le
    # gonflement déclaré de la barre comme « le choix du MEILLEUR DES CINQ
    # temoins, qui est un maximum sur cinq variables ». La barre formée sur
    # quatre n'est donc plus celle que le gel décrit, et les quatre champs qui en
    # dépendent — `meilleure_ligne_base_triviale`,
    # `ecart_colonne_moins_meilleure_ligne_base`,
    # `depasse_la_meilleure_ligne_base_triviale`,
    # `lecture_de_la_comparaison_aux_temoins` — ne concluent plus sur AUCUNE
    # colonne. Sortir en 0 ferait lire ce passage comme une conclusion.
    if total_bloquees or total_temoins_bloques:
        raise ErreurConformite(
            "%d colonne(s) et %d témoin(s) bloqué(s) pour incohérence de signe"
            % (total_bloquees, total_temoins_bloques),
            remede=(
                "le verdict EST écrit et nomme les colonnes et les témoins "
                "bloqués ; le code retour non nul est exigé par le gel, il ne "
                "signale pas un résultat manquant"
            ),
            details={"verdict": str(ecrit), "n_colonnes_bloquees": total_bloquees,
                     "n_temoins_bloques": total_temoins_bloques,
                     "temoins_bloques_nommes": temoins_bloques_nommes,
                     "champs": champs, "graine": graine, **trace_desaccord},
        )

    tours = ", ".join(
        "%s %s" % (t, v["resume"]["regime_du_tour"])
        for t, v in verdict["tours"].items())
    return Conclusion(
        verdict="CONCLU",
        message=("étape 8 : verdict écrit pour %s — %d champs par colonne, "
                 "%d par tour, %s" % (tours, champs["n_par_colonne"],
                                      champs["n_par_tour"], ecrit)),
        favorable=None,
        details={"verdict": str(ecrit), "champs": champs,
                 "graine": graine, "integrite": integrite, **trace_desaccord},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
