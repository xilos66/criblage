#!/usr/bin/env python3
"""Étape 8 — validation externe sur le jeu de designs protéiques Adaptyv EGFR.

Ce script implémente `protocoles/08_validation_externe.gel.json` v0.6.0 et RIEN
D'AUTRE. Il lit ses valeurs opérationnelles dans le gel et ne les recalcule pas.

Il réutilise la couche de l'étape 7 — `auc_mann_whitney`, `logauc`,
`enrichissement`, `bedroc`, `verifier_coherence_de_signe`, `incertitude` — sans
la modifier, et n'appelle NI `agreger_par_parente` NI `normaliser_etats` : le gel
l'interdit, un design protéique n'ayant ni état de protonation ni stéréoisomère à
énumérer.

Bibliothèque standard et modules du projet uniquement. Aucune installation. Le
`.xlsx` de R1 est lu par `zipfile` + `xml.etree`, faute de lecteur dans
l'environnement du projet.

ÉTAT : ce script n'a JAMAIS été exécuté au-delà du contrôle de statut. Le gel est
en `redaction`, donc il sort en `GEL_PROVISOIRE` avant tout calcul. Les points
marqués `TODO(AMBIGUITE-nn)` sont des clauses du gel sous-spécifiées, remontées
au rapport de l'étape C1 et NON tranchées ici : le script lève
`ErreurConfiguration` plutôt que de choisir à la place du gel. Combler l'une
d'elles par un choix implicite ferait du code la source d'une décision qui
appartient au protocole.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Sequence

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.erreurs import (  # noqa: E402
    Conclusion,
    DonneeIntrouvable,
    ErreurConfiguration,
    ErreurConformite,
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
    """Les quatre contrôles, dans l'ordre, avant tout calcul.

    TODO(AMBIGUITE-09) : le §0 du protocole et la liste des contrôles effectifs
    ne concordent pas. Le §0 énumère : (1) empreinte du gel, (2) refus si
    `statut != "gele"`, (3) jamais de résultat partiel silencieux, (4) empreinte
    du document. L'ordre implémenté ici est : (1) empreinte du gel, (2) refus de
    statut, (3) empreinte du document, (4) EMPREINTES DES FICHIERS DE DONNÉES
    comparées au manifeste — ce quatrième contrôle N'EST PAS LISTÉ au §0, et le
    « jamais de résultat partiel » du §0 n'est pas un contrôle ordonné mais une
    propriété générale du point d'entrée, assurée par `executer`. Le contrôle
    d'intégrité des données est exigé par `jeux.substitution_silencieuse_interdite`
    et par `echec_si_source_introuvable`, mais le §0 ne le compte pas parmi ses
    quatre. Le gel doit trancher : amender le §0 pour y inscrire le contrôle des
    données, ou dire qu'il relève d'une autre clause que le point d'entrée.
    """
    if not GEL.is_file():
        raise DonneeIntrouvable(f"gel 08 absent : {GEL}")
    try:
        gel = json.loads(GEL.read_text(encoding="utf-8"))
    except json.JSONDecodeError as erreur:
        raise ErreurConfiguration(f"gel 08 illisible : {erreur}") from erreur

    c1 = controle_1_empreinte_du_gel()
    controle_2_statut_gele(gel)          # sort en GEL_PROVISOIRE si non gelé
    c3 = controle_3_empreinte_du_document()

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
    c4 = controle_4_empreintes_des_donnees(manifeste)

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
    """`sha256_sequence_aa_majuscules` du gel, bloc `traitement`."""
    seq = "".join(sequence.split()).upper()
    return hashlib.sha256(seq.encode("ascii")).hexdigest()


# --------------------------------------------------------------------------
# Redondance — Jaccard sur les 3-mers, seuil figé au gel
# --------------------------------------------------------------------------

def trimeres(sequence: str) -> frozenset[str]:
    seq = "".join(sequence.split()).upper()
    return frozenset(seq[i:i + 3] for i in range(len(seq) - 2))


def jaccard(a: frozenset[str], b: frozenset[str]) -> float:
    union = len(a | b)
    return len(a & b) / union if union else 0.0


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

    auc = auc_mann_whitney(scores_liants, scores_non_liants)

    # TODO(AMBIGUITE-01) : le gel (§8.2) exige `verifier_coherence_de_signe`
    # « AVANT tout calcul de métrique », mais la fonction de l'étape 7 PREND
    # l'AUC en argument — elle ne peut donc pas précéder son calcul. L'ordre
    # retenu ici est : AUC, puis contrôle, puis métriques secondaires. Cela
    # satisfait la lettre pour les SECONDAIRES et non pour la primaire. Le gel
    # doit dire laquelle des deux lectures il entend.
    signe = verifier_coherence_de_signe(scores_liants, scores_non_liants, auc)

    incert = gel["incertitude"]
    percentile = bootstrap_stratifie(
        scores_liants, scores_non_liants,
        n_replicats=incert["n_replicats"],
        niveau=incert["niveau_ic"],
        graine=graine,
    )
    bca = ic_bca(percentile, scores_liants, scores_non_liants)
    bornes = arbitrer_bornes(percentile, bca)

    secondaires: dict[str, Any] = {}
    for identifiant in gel["metriques_secondaires"]:
        if identifiant.startswith("ef_"):
            fraction = float(identifiant[3:].rstrip("pct")) / 100.0
            secondaires[identifiant] = enrichissement(
                scores_liants, scores_non_liants, fraction
            )
        elif identifiant.startswith("bedroc_alpha"):
            secondaires[identifiant] = bedroc(
                scores_liants, scores_non_liants, float(identifiant[len("bedroc_alpha"):])
            )
        elif identifiant.startswith("logauc"):
            # TODO(AMBIGUITE-02) : le gel nomme la métrique `logauc_0.1pct`, ce
            # qui se lit « logAUC à 0,1 % ». La fonction de l'étape 7 n'a PAS de
            # paramètre de borne : elle applique la définition de DUD-E, borne
            # 0,001 sur trois décades, et rend un POURCENTAGE ajusté dont le
            # hasard vaut 0 — non une AUC dont le hasard vaut 0,5. Le nom du gel
            # et la grandeur rendue ne concordent donc pas, et le gel ne dit pas
            # laquelle des deux il entend.
            secondaires[identifiant] = logauc(scores_liants, scores_non_liants)
        else:
            raise ErreurConfiguration(
                f"métrique secondaire inconnue au gel : {identifiant!r}",
                remede="la liste des secondaires est figée ; aucune n'est devinée ici",
            )

    return {
        "colonne": nom,
        "auc": auc,
        "n_liants": len(scores_liants),
        "n_non_liants": len(scores_non_liants),
        "coherence_de_signe": signe,
        "ic95_percentile": percentile,
        "ic95_bca": bca,
        "bornes_retenues": bornes,
        "metriques_secondaires": secondaires,
    }


# --------------------------------------------------------------------------
# Point d'entrée
# --------------------------------------------------------------------------

def principal() -> Conclusion:
    # Les quatre contrôles du §0, dans l'ordre, AVANT tout calcul. Le second
    # arrête l'exécution tant que le gel est en « redaction ».
    etat = controles_du_paragraphe_0()
    gel = etat["gel"]

    # --- À partir d'ici, le gel est gelé et les données sont vérifiées. -----
    # Le script refuse de poursuivre : six clauses du gel sont sous-spécifiées
    # et aucune n'est tranchée par le code. Voir le rapport de l'étape C1.
    #
    # TODO(AMBIGUITE-03) : clé de jointure. Le gel fixe la clé d'identité à
    #   `sha256_sequence_aa_majuscules`, mais toutes les jointures entre
    #   fichiers reposent sur la colonne `name` (et sur `design_name` privé de
    #   son suffixe pour DE-STRESS). Le gel ne dit pas laquelle est faisant foi
    #   pour apparier un design à ses métriques, ni ce qu'il faut faire si les
    #   deux désaccordent — deux noms portant la même séquence seraient un seul
    #   design pour la clé d'identité et deux pour `name`.
    #
    # TODO(AMBIGUITE-04) : graine. `sorties.champs` exige une `graine` au
    #   verdict, et la règle de travail du projet n'admet `--graine` que parmi
    #   des valeurs DÉCLARÉES. Le gel 08 ne déclare ni valeur ni liste de
    #   valeurs admises pour le bootstrap.
    #
    # TODO(AMBIGUITE-05) : contrôle de distribution exclus/inclus. Le gel le
    #   rend obligatoire et descriptif mais ne nomme AUCUNE statistique :
    #   « comparer la distribution » n'est pas implémentable tel quel. Quantiles,
    #   moyenne et écart type, ou une statistique de décalage ? Le choix change
    #   ce que le verdict affiche.
    #
    # TODO(AMBIGUITE-06) : intervalle des témoins. Le gel veut que les cinq
    #   témoins reçoivent « AUC et intervalle au même titre », et que la
    #   comparaison porte sur `max(AUC, 1 - AUC)`. Il ne dit pas laquelle des
    #   deux grandeurs reçoit l'intervalle : l'IC d'une AUC et l'IC d'un maximum
    #   de deux orientations ne sont pas le même objet.
    #
    # TODO(AMBIGUITE-07) : voisinage de la redondance. Le gel compte les designs
    #   ayant « au moins un voisin » au-dessus de 0,50, en proportion de la
    #   population d'évaluation. Il ne dit pas si le voisin doit lui-même
    #   appartenir à cette population ou si un design exclu compte comme voisin.
    #
    # TODO(AMBIGUITE-08) : registre de discipline. L'étape 7 impose au §10.6 une
    #   déclaration préalable au registre `journal/evaluations.md` pour tout
    #   passage touchant une cible d'étalonnage. Le gel 08 est hors étalonnage et
    #   ne mentionne ni le registre ni `declarer_evaluation.py`. Le gel ne dit
    #   donc pas si un passage de l'étape 8 doit y être inscrit.
    raise ErreurConfiguration(
        "étape 8 : neuf clauses du gel sont sous-spécifiées et ne sont pas tranchées par le code",
        remede=(
            "amender le gel sur les points TODO(AMBIGUITE-01) à TODO(AMBIGUITE-09) "
            "de scripts/08_valider_externe.py, puis réexaminer ce refus"
        ),
        details={
            "version_du_gel": gel.get("version"),
            "ambiguites": [
                "01 ordre de verifier_coherence_de_signe",
                "02 nom et grandeur de logauc_0.1pct",
                "03 clé de jointure : identité de séquence ou `name`",
                "04 graine du bootstrap non déclarée",
                "05 statistique du contrôle exclus/inclus",
                "06 intervalle des témoins : AUC ou statistique sans orientation",
                "07 voisinage de la redondance",
                "08 inscription au registre de discipline",
                "09 le §0 ne liste pas le contrôle d'intégrité des données",
            ],
            "provenance": {
                "sha256_code": empreinte_arborescence(RACINE / "src" / "criblage"),
                "sha256_script": empreinte(Path(__file__).resolve()),
                "git": etat_git(),
                "versions": versions_logiciels(),
            },
        },
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
