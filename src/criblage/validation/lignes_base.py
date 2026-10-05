# -*- coding: utf-8 -*-
"""§8 du protocole : les quatre lignes de base obligatoires.

| ligne | ce qu'elle teste |
|---|---|
| hasard, AUC = 0,5 analytique | repère |
| score Vina brut, sans rescoring ni consensus | les étapes 5 et 6 apportent-elles quelque chose |
| similarité 2D, Tanimoto ECFP4 max contre le ligand co-cristallisé | le pipeline 3D bat-il un calcul trivial |
| propriétés seules, régression logistique en validation croisée | le classement n'est-il qu'un tri physicochimique |

« La dernière est la plus importante et la plus souvent omise. » Depuis
l'adoption de `casp3`, elle alimente la **condition de lecture du §7** : elle
n'est plus une information de contexte, elle conditionne la manière dont une
RÉUSSITE doit être lue.

## Trois points de conception qui décident de la justesse de ces lignes

**1. Même population que la métrique primaire, échecs compris.** Les lignes de
base sont calculées sur les **21 046 parentes** d'`esr1`, y compris les 10 dont
l'étape 2 n'a engendré aucun conformère et celles dont l'amarrage échouerait.
Une molécule sans conformère a pourtant des propriétés 2D parfaitement
calculables. Les omettre comparerait **deux populations** — la bonne grandeur
sur la mauvaise population, la troisième et la plus grave des formes du §12 —
et la population omise serait sélectionnée par un échec antérieur, donc biaisée
dans le sens exact du phénomène mesuré.

**2. La ligne « propriétés seules » est une fonction APPRISE, et c'est voulu.**
Le critère d'admissibilité du rescoring écarte délibérément toute fonction
apprise (journal, 2026-10-02). Cette ligne de base en est une. **Les deux règles
ne se contredisent pas** : l'une gouverne ce qui **classe** et sera opposé à une
référence physique, l'autre ce qui **diagnostique** un biais du jeu. Un
diagnostic de biais par régression logistique est précisément l'outil adapté,
et l'écarter au nom du critère de rescoring rendrait le biais indétectable. La
distinction est écrite ici pour ne pas se lire comme une incohérence.

**3. La validation croisée est hors-pli et regroupée, non moyennée par pli.**
Les prédictions hors-pli des *k* plis sont réunies et **une seule AUC** en est
calculée. Moyenner les AUC par pli donnerait une autre grandeur, non comparable
à l'AUC du pipeline, qui est calculée sur l'ensemble. Et sans validation
croisée du tout, la ligne de base serait calculée en échantillon : elle serait
gonflée, donc déclencherait **plus** souvent la condition de lecture du §7 —
donc dans le sens conservateur pour le verdict. *Le sens favorable d'une erreur
n'excuse pas l'erreur.*
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Sequence

from criblage.erreurs import DonneeIntrouvable, ErreurConfiguration, ErreurConformite
from criblage.validation.noyau import SCORE_ECHEC, auc_mann_whitney

RACINE = Path(__file__).resolve().parent.parent.parent.parent
CIBLES = RACINE / "data" / "cible"
REFERENCES = RACINE / "data" / "reference"

LIGAND_CRISTALLISE = "ligand_cristallise.mol2"

# Les cinq propriétés que le gel nomme, dans cet ordre, et rien d'autre. Un
# descripteur ajouté ferait de cette ligne de base autre chose que ce que le
# protocole décrit, et la rendrait plus difficile à battre sans que personne
# l'ait décidé.
PROPRIETES = ("masse", "logp", "charge_nette", "donneurs", "accepteurs")


def _rdkit():
    try:
        from rdkit import Chem, RDLogger  # type: ignore
        from rdkit.Chem import AllChem, Crippen, Descriptors, Lipinski  # type: ignore
        RDLogger.DisableLog("rdApp.*")
        return Chem, AllChem, Crippen, Descriptors, Lipinski
    except ImportError as e:
        raise ErreurConfiguration(
            f"RDKit est requis pour les lignes de base : {e}",
            remede="activer l'environnement « criblage »",
        ) from e


# --------------------------------------------------------------------------
# 1. Hasard
# --------------------------------------------------------------------------

def hasard() -> dict[str, Any]:
    """AUC = 0,5, analytique. Aucun IC : ce n'est pas une estimation."""
    return {
        "id": "hasard", "auc": 0.5, "analytique": True,
        "ic95_bas": None, "ic95_haut": None,
        "commentaire": (
            "valeur analytique, non estimée : un IC n'aurait pas de sens. Les "
            "deux références étant largement au-dessus du hasard, cette ligne "
            "n'est qu'un repère (§7)."
        ),
    }


# --------------------------------------------------------------------------
# 2. Score Vina brut
# --------------------------------------------------------------------------

def vina_brut(parentes_vina: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """AUC du score d'amarrage brut, sans rescoring ni consensus.

    C'est la ligne qui répond à « les étapes 5 et 6 apportent-elles quelque
    chose ». Elle doit porter sur **les mêmes parentes** que la métrique
    primaire, agrégées de la même manière.
    """
    actifs = [p["score"] for p in parentes_vina if p["classe"] == "actif"]
    leurres = [p["score"] for p in parentes_vina if p["classe"] == "leurre"]
    return {
        "id": "vina_brut",
        "auc": auc_mann_whitney(actifs, leurres),
        "n_actifs": len(actifs), "n_leurres": len(leurres),
        "n_en_echec": sum(1 for s in actifs + leurres if s == SCORE_ECHEC),
        "scores_actifs": actifs, "scores_leurres": leurres,
        "commentaire": (
            "mêmes parentes et même agrégation que la métrique primaire ; "
            "l'écart mesure ce que les étapes 5 et 6 ajoutent au seul amarrage."
        ),
    }


# --------------------------------------------------------------------------
# Lecture des molécules de référence
# --------------------------------------------------------------------------

def lire_molecules(cible: str,
                   identifiants: set[str] | None = None) -> dict[str, Any]:
    """Lit les SMILES de référence et les groupe par parente.

    Source : `data/reference/<cible>/{actifs,leurres}.smi`, c'est-à-dire le jeu
    **tel que distribué** — donc y compris les molécules dont l'étape 2 n'a pas
    engendré de conformère. Voir le point 1 de l'en-tête : les lignes de base
    doivent porter sur la même population que la métrique primaire.

    **`identifiants` n'est pas une commodité, c'est le point 1 lui-même.** Le
    fichier de référence porte le jeu complet ; un passage sur sous-échantillon
    évalue 1 532 parentes. Sans restriction, les lignes de base porteraient sur
    21 046 parentes quand la métrique primaire en porte 1 532 — la bonne
    grandeur sur la mauvaise population, et la comparaison
    pipeline-contre-ligne-de-base du §7 n'aurait aucun sens.

    *Défaut trouvé le 2026-10-05 en préparant le premier passage de bout en
    bout, dans le module dont l'en-tête met en garde contre lui. Aucune épreuve
    de refus ne l'aurait révélé : les deux populations sont valides prises
    séparément.*

    Le paramètre est **obligatoire en pratique** : `07_valider.py` passe
    toujours les identifiants de la population évaluée. La valeur `None` n'existe
    que pour un usage hors pipeline, et elle est consignée au relevé.
    """
    Chem, _, _, _, _ = _rdkit()
    par_parente: dict[str, dict[str, Any]] = {}
    n_lignes = n_illisibles = 0

    for classe, nom in (("actif", "actifs.smi"), ("leurre", "leurres.smi")):
        chemin = REFERENCES / cible / nom
        if not chemin.is_file():
            raise DonneeIntrouvable(
                f"{cible} : {nom} absent ({chemin})",
                remede="lancer scripts/00_acquerir_references.py",
            )
        for ligne in chemin.read_text(encoding="utf-8").splitlines():
            champs = ligne.split()
            if len(champs) < 2:
                continue
            n_lignes += 1
            smiles, identifiant = champs[0], champs[1]
            mol = Chem.MolFromSmiles(smiles)
            if mol is None:
                n_illisibles += 1
                continue
            if identifiants is not None and identifiant not in identifiants:
                continue
            entree = par_parente.setdefault(
                identifiant, {"identifiant": identifiant, "classe": classe,
                              "mols": []})
            if entree["classe"] != classe:
                raise ErreurConformite(
                    f"identifiant « {identifiant} » porté par deux classes",
                    remede="un doublon actif/leurre est une erreur fatale (§5)")
            entree["mols"].append(mol)

    if n_illisibles:
        raise ErreurConformite(
            f"{cible} : {n_illisibles} SMILES illisible(s) sur {n_lignes}",
            remede=(
                "une molécule illisible sortirait de la population des lignes "
                "de base sans sortir de celle de la métrique primaire, ce qui "
                "les rendrait non comparables. Le §5 interdit l'exclusion "
                "silencieuse."
            ),
        )

    # BLOQUANT : la population des lignes de base doit être EXACTEMENT celle de
    # la métrique primaire. Une parente évaluée mais absente du fichier de
    # référence, ou l'inverse, rendrait la comparaison du §7 non interprétable.
    if identifiants is not None:
        manquantes = sorted(identifiants - set(par_parente))
        if manquantes:
            raise ErreurConformite(
                f"{cible} : {len(manquantes)} parente(s) évaluée(s) absente(s) "
                f"du fichier de référence",
                remede=(
                    "les lignes de base doivent porter sur la même population "
                    "que la métrique primaire. Une parente évaluée sans SMILES "
                    "de référence ne peut pas recevoir de descripteur, et "
                    "l'omettre comparerait deux populations."
                ),
                details={"exemples": manquantes[:5],
                         "n_evaluees": len(identifiants),
                         "n_trouvees": len(par_parente)},
            )

    return {"par_parente": par_parente, "n_lignes": n_lignes,
            "n_parentes": len(par_parente),
            "population": ("restreinte aux parentes évaluées"
                           if identifiants is not None
                           else "jeu de référence entier, NON restreinte"),
            "n_identifiants_demandes": (len(identifiants)
                                        if identifiants is not None else None)}


# --------------------------------------------------------------------------
# 3. Similarité 2D
# --------------------------------------------------------------------------

def similarite_2d(cible: str, molecules: dict[str, Any]) -> dict[str, Any]:
    """Tanimoto ECFP4 maximal contre le ligand co-cristallisé.

    « max » porte sur les **états** d'une même parente, par cohérence avec
    `agregation = max` du gel : une parente est aussi proche du ligand de
    référence que son état le plus proche.
    """
    Chem, AllChem, _, _, _ = _rdkit()
    from rdkit import DataStructs  # type: ignore

    chemin = CIBLES / cible / LIGAND_CRISTALLISE
    if not chemin.is_file():
        raise DonneeIntrouvable(
            f"{cible} : ligand co-cristallisé absent ({chemin})",
            remede="lancer scripts/01_preparer_cible.py",
        )
    reference = Chem.MolFromMol2File(str(chemin), sanitize=True)
    if reference is None:
        reference = Chem.MolFromMol2File(str(chemin), sanitize=False)
        if reference is not None:
            Chem.SanitizeMol(reference, catchErrors=True)
    if reference is None:
        raise ErreurConformite(
            f"{cible} : ligand co-cristallisé illisible ({chemin.name})",
            remede=(
                "cette ligne de base est obligatoire (§8) ; sans elle, "
                "« le pipeline 3D bat-il un calcul trivial » reste sans réponse"
            ),
        )

    generateur = AllChem.GetMorganGenerator(radius=2, fpSize=2048)
    empreinte_reference = generateur.GetFingerprint(reference)

    actifs: list[float] = []
    leurres: list[float] = []
    for entree in molecules["par_parente"].values():
        tanimotos = [
            DataStructs.TanimotoSimilarity(
                empreinte_reference, generateur.GetFingerprint(m))
            for m in entree["mols"]
        ]
        valeur = max(tanimotos) if tanimotos else 0.0
        (actifs if entree["classe"] == "actif" else leurres).append(valeur)

    return {
        "id": "similarite_2d",
        "auc": auc_mann_whitney(actifs, leurres),
        "n_actifs": len(actifs), "n_leurres": len(leurres),
        "scores_actifs": actifs, "scores_leurres": leurres,
        "empreinte": "ECFP4 (Morgan, rayon 2, 2048 bits)",
        "reference": f"data/cible/{cible}/{LIGAND_CRISTALLISE}",
        "agregation_des_etats": "max, par cohérence avec agregation = max du gel",
    }


# --------------------------------------------------------------------------
# 4. Propriétés seules
# --------------------------------------------------------------------------

def _descripteurs(mol: Any) -> list[float]:
    Chem, _, Crippen, Descriptors, Lipinski = _rdkit()
    return [
        Descriptors.MolWt(mol),
        Crippen.MolLogP(mol),
        float(Chem.rdmolops.GetFormalCharge(mol)),
        float(Lipinski.NumHDonors(mol)),
        float(Lipinski.NumHAcceptors(mol)),
    ]


def proprietes_seules(molecules: dict[str, Any], n_plis: int,
                      graine: int) -> dict[str, Any]:
    """Régression logistique sur cinq propriétés, en validation croisée.

    Les prédictions **hors-pli** des *k* plis sont regroupées, et **une seule
    AUC** en est calculée — voir le point 3 de l'en-tête. Les descripteurs d'une
    parente à plusieurs états sont **moyennés** sur ses états : c'est
    déterministe et indépendant de l'ordre de lecture, là où retenir « le
    premier état du fichier » ferait dépendre la ligne de base de cet ordre. Les
    états d'une même parente ne diffèrent que par l'ionisation ou la
    stéréochimie, et ils sont 22 sur les 21 046 parentes d'`esr1`.
    """
    try:
        import numpy as np  # type: ignore
        from sklearn.linear_model import LogisticRegression  # type: ignore
        from sklearn.model_selection import StratifiedKFold  # type: ignore
        from sklearn.pipeline import make_pipeline  # type: ignore
        from sklearn.preprocessing import StandardScaler  # type: ignore
    except ImportError as e:
        raise ErreurConfiguration(
            f"scikit-learn est requis pour la ligne « propriétés seules » : {e}",
            remede=(
                "cette ligne de base est OBLIGATOIRE (§8) et conditionne la "
                "lecture du §7 ; son absence n'est pas un repli acceptable"
            ),
        ) from e

    identifiants: list[str] = []
    traits: list[list[float]] = []
    etiquettes: list[int] = []
    for entree in molecules["par_parente"].values():
        par_etat = [_descripteurs(m) for m in entree["mols"]]
        moyenne = [sum(c) / len(par_etat) for c in zip(*par_etat)]
        identifiants.append(entree["identifiant"])
        traits.append(moyenne)
        etiquettes.append(1 if entree["classe"] == "actif" else 0)

    X = np.asarray(traits, dtype=float)
    y = np.asarray(etiquettes, dtype=int)
    if y.sum() < n_plis or (len(y) - y.sum()) < n_plis:
        raise ErreurConformite(
            f"validation croisée impossible : {int(y.sum())} actif(s) pour "
            f"{n_plis} plis",
            remede="la stratification exige au moins un actif par pli")

    hors_pli = np.full(len(y), np.nan, dtype=float)
    plis = StratifiedKFold(n_splits=n_plis, shuffle=True, random_state=graine)
    for apprentissage, essai in plis.split(X, y):
        modele = make_pipeline(
            StandardScaler(),
            LogisticRegression(max_iter=2000, solver="lbfgs"),
        )
        modele.fit(X[apprentissage], y[apprentissage])
        hors_pli[essai] = modele.predict_proba(X[essai])[:, 1]

    if np.isnan(hors_pli).any():
        raise ErreurConformite(
            f"{int(np.isnan(hors_pli).sum())} molécule(s) sans prédiction "
            "hors-pli",
            remede=(
                "chaque molécule doit être prédite exactement une fois hors de "
                "son pli d'apprentissage ; une absence rendrait l'AUC calculée "
                "sur une population amputée"
            ))

    actifs = hors_pli[y == 1].tolist()
    leurres = hors_pli[y == 0].tolist()
    return {
        "id": "proprietes_seules",
        "auc": auc_mann_whitney(actifs, leurres),
        "n_actifs": len(actifs), "n_leurres": len(leurres),
        "scores_actifs": actifs, "scores_leurres": leurres,
        "proprietes": list(PROPRIETES),
        "modele": "régression logistique, lbfgs, descripteurs centrés-réduits",
        "validation_croisee": {
            "n_plis": n_plis, "stratifiee": True, "melange": True,
            "graine": graine,
            "agregation": "prédictions hors-pli regroupées, UNE seule AUC",
            "motif_agregation": (
                "moyenner les AUC par pli donnerait une autre grandeur, non "
                "comparable à l'AUC du pipeline, calculée sur l'ensemble"),
        },
        "descripteurs_par_parente": (
            "moyenne sur les états : déterministe et indépendante de l'ordre de "
            "lecture, contrairement à « le premier état du fichier »"),
        "statut_de_fonction_apprise": (
            "APPRISE, délibérément. Le critère d'admissibilité du rescoring "
            "écarte toute fonction apprise ; il gouverne ce qui CLASSE et sera "
            "opposé à une référence physique, non ce qui DIAGNOSTIQUE un biais "
            "du jeu. Écarter la régression ici rendrait le biais indétectable."
        ),
    }
