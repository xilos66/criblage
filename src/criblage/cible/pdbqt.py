# -*- coding: utf-8 -*-
"""Conversion en PDBQT par Meeko, et relecture des fichiers produits.

Les lignes de commande ne sont pas fabriquées ici : elles sont **déclarées en
configuration** et reçues en argument. Même motif qu'à l'étape 0 pour les URL —
une invocation devinée par le code, ou un repli automatique d'une variante
d'appel sur une autre quand la première échoue, serait la substitution
silencieuse que le §4 interdit. Une commande fausse échoue en clair, avec sa
sortie d'erreur au rapport.

La relecture du PDBQT sert au contrôle de composition : le PDBQT ne porte pas
l'élément mais le **type AutoDock** en colonnes 78-79, dont l'élément se déduit
par une table explicite. Un type absent de la table arrête la lecture — on ne
devine pas l'élément d'un type inconnu, et un atome mal compté ferait passer
pour conservé un récepteur qui ne l'est pas.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import Any, Sequence

from criblage.cible.boite import Atome
from criblage.erreurs import ErreurConfiguration, ErreurConformite

# Colonnes du PDBQT, en indices Python : le type AutoDock remplace l'élément.
TYPE_AUTODOCK = slice(77, 79)
NOM_ATOME = slice(12, 16)
COORDONNEES = (slice(30, 38), slice(38, 46), slice(46, 54))
PREFIXES_ATOME = ("ATOM  ", "HETATM")

DELAI_MEEKO = 900

# Type AutoDock → élément. Table explicite : un type absent arrête la lecture.
TYPES_VERS_ELEMENT: dict[str, str] = {
    "C": "C", "A": "C",            # A : carbone aromatique
    "N": "N", "NA": "N", "NS": "N",  # NA/NS : azote accepteur
    "O": "O", "OA": "O", "OS": "O",
    "S": "S", "SA": "S",
    "H": "H", "HD": "H", "HS": "H",
    "P": "P", "F": "F", "CL": "Cl", "BR": "Br", "I": "I",
    "MG": "Mg", "CA": "Ca", "MN": "Mn", "FE": "Fe", "ZN": "Zn", "CU": "Cu",
    "NI": "Ni", "CO": "Co", "CD": "Cd", "HG": "Hg", "K": "K", "NA_ION": "Na",
    "SE": "Se", "SI": "Si", "B": "B",
}

# Atomes de collage des macrocycles : pseudo-atomes sans existence chimique.
# Les « CG » sont de vrais carbones ; les « G » ne le sont pas.
TYPES_PSEUDO = frozenset({f"G{n}" for n in range(10)})


# --------------------------------------------------------------------------
# Appel de Meeko
# --------------------------------------------------------------------------

def _resoudre(commande: Sequence[str]) -> str:
    executable = commande[0]
    chemin = shutil.which(executable)
    if chemin is None:
        raise ErreurConfiguration(
            f"exécutable introuvable : {executable}",
            remede=(
                "Meeko est déclarée dans env/environment.yml ; activer "
                "l'environnement « criblage », ou corriger la commande déclarée "
                "dans config/preparation_cible.json"
            ),
        )
    return chemin


def _substituer(commande: Sequence[str], entree: Path, sortie: Path) -> list[str]:
    return [
        morceau.replace("{entree}", str(entree)).replace("{sortie}", str(sortie))
        for morceau in commande
    ]


def convertir(commande: Sequence[str], entree: str | Path, sortie: str | Path,
              etiquette: str, sortie_est_un_dossier: bool = False
              ) -> dict[str, Any]:
    """Exécute une commande Meeko déclarée. Rend le relevé destiné au manifeste.

    `sortie_est_un_dossier` distingue les deux régimes de Meeko : un PDBQT
    unique pour un récepteur, un dossier d'un PDBQT par molécule pour un lot
    de ligands (`--multimol_outdir`). Le contrôle d'après-appel diffère selon
    le cas, et le confondre ferait échouer un appel qui a réussi.
    """
    entree, sortie = Path(entree), Path(sortie)
    if not entree.is_file():
        raise ErreurConformite(f"{etiquette} : entrée absente ({entree})")
    _resoudre(commande)
    if sortie_est_un_dossier:
        sortie.mkdir(parents=True, exist_ok=True)
    else:
        sortie.parent.mkdir(parents=True, exist_ok=True)
    ligne = _substituer(commande, entree, sortie)

    try:
        execution = subprocess.run(
            ligne, capture_output=True, text=True, timeout=DELAI_MEEKO, check=False
        )
    except subprocess.TimeoutExpired as e:
        raise ErreurConformite(
            f"{etiquette} : Meeko dépasse {DELAI_MEEKO} s", details={"commande": ligne}
        ) from e
    except OSError as e:
        raise ErreurConfiguration(
            f"{etiquette} : Meeko inexécutable ({e})", details={"commande": ligne}
        ) from e

    if execution.returncode != 0:
        raise ErreurConformite(
            f"{etiquette} : Meeko sort en code {execution.returncode}",
            remede=(
                "les drapeaux sont déclarés dans config/preparation_cible.json "
                "(section parametres.meeko) et n'ont pas encore été confrontés à "
                "la version installée ; les corriger là, non dans le code"
            ),
            details={
                "commande": ligne,
                "stderr": (execution.stderr or "").strip()[-2000:],
                "stdout": (execution.stdout or "").strip()[-500:],
            },
        )

    if sortie_est_un_dossier:
        produits = sorted(sortie.glob("*.pdbqt")) if sortie.is_dir() else []
        if not produits:
            raise ErreurConformite(
                f"{etiquette} : Meeko sort en 0 mais {sortie.name} ne contient "
                "aucun PDBQT",
                remede=(
                    "vérifier que la commande déclarée emploie bien "
                    "--multimol_outdir et que le jeton {sortie} désigne un dossier"
                ),
                details={"commande": ligne, "attendu": str(sortie)},
            )
        vides = [p.name for p in produits if p.stat().st_size == 0]
        if vides:
            raise ErreurConformite(
                f"{etiquette} : {len(vides)} PDBQT vide(s) écrit(s) par Meeko",
                details={"exemples": vides[:5]},
            )
    elif not sortie.is_file() or sortie.stat().st_size == 0:
        raise ErreurConformite(
            f"{etiquette} : Meeko sort en 0 mais {sortie.name} est absent ou vide",
            remede=(
                "certaines versions dérivent le nom de sortie d'un préfixe au lieu "
                "de l'employer tel quel ; vérifier la commande déclarée"
            ),
            details={"commande": ligne, "attendu": str(sortie)},
        )

    return {
        "etiquette": etiquette,
        "commande": ligne,
        "code_retour": execution.returncode,
        "entree": entree.name,
        "sortie": sortie.name,
        "sortie_est_un_dossier": sortie_est_un_dossier,
        "avertissements": (execution.stderr or "").strip()[-2000:] or None,
    }


def version_meeko() -> str | None:
    """Version de Meeko, pour le manifeste. Son absence n'est pas une erreur ici."""
    try:
        import meeko  # type: ignore

        return getattr(meeko, "__version__", "présent, version non exposée")
    except Exception:  # noqa: BLE001 - la provenance consigne aussi cette absence
        return None


# --------------------------------------------------------------------------
# Relecture
# --------------------------------------------------------------------------

def lire_atomes_pdbqt(chemin: str | Path) -> tuple[list[Atome], list[str]]:
    """Rend (atomes réels, types pseudo-atomiques rencontrés).

    Les atomes de collage des macrocycles sont écartés du comptage et rendus à
    part : les compter comme des atomes fausserait la conservation, les taire
    ferait disparaître une information du manifeste.
    """
    chemin = Path(chemin)
    if not chemin.is_file():
        raise ErreurConformite(f"PDBQT absent : {chemin}")

    atomes: list[Atome] = []
    pseudo: list[str] = []
    inconnus: dict[str, int] = {}

    for numero, ligne in enumerate(
        chemin.read_text(encoding="utf-8", errors="replace").splitlines(), 1
    ):
        if not ligne.startswith(PREFIXES_ATOME):
            continue
        if len(ligne) < COORDONNEES[2].stop:
            raise ErreurConformite(
                f"{chemin.name} ligne {numero} : enregistrement tronqué"
            )
        type_brut = ligne[TYPE_AUTODOCK].strip() if len(ligne) > TYPE_AUTODOCK.start \
            else ""
        if not type_brut:
            raise ErreurConformite(
                f"{chemin.name} ligne {numero} : type AutoDock absent "
                "(colonnes 78-79)"
            )
        if type_brut.upper() in TYPES_PSEUDO:
            pseudo.append(type_brut)
            continue
        element = TYPES_VERS_ELEMENT.get(type_brut.upper())
        if element is None:
            inconnus[type_brut] = inconnus.get(type_brut, 0) + 1
            continue
        try:
            x, y, z = (float(ligne[colonne]) for colonne in COORDONNEES)
        except ValueError as e:
            raise ErreurConformite(
                f"{chemin.name} ligne {numero} : coordonnée illisible ({e})"
            ) from e
        atomes.append(Atome(element=element, x=x, y=y, z=z,
                            nom=ligne[NOM_ATOME].strip()))

    if inconnus:
        raise ErreurConformite(
            f"{chemin.name} : type(s) AutoDock absent(s) de la table : "
            + ", ".join(f"{t} ×{n}" for t, n in sorted(inconnus.items())),
            remede=(
                "compléter TYPES_VERS_ELEMENT dans src/criblage/cible/pdbqt.py. "
                "Deviner l'élément d'un type inconnu ferait passer pour conservé "
                "un récepteur qui ne l'est pas."
            ),
            details={"types_inconnus": inconnus},
        )
    if not atomes:
        raise ErreurConformite(f"{chemin.name} : aucun atome lu")
    return atomes, pseudo


def poses_pdbqt(chemin: str | Path) -> list[dict[str, Any]]:
    """Poses d'un PDBQT multi-modèles produit par Vina, dans l'ordre du fichier.

    Chaque pose porte ses atomes et le score lu sur `REMARK VINA RESULT`.
    L'ordre des atomes est celui du fichier, donc celui du ligand d'entrée :
    c'est cette correspondance qui rend un RMSD apparié par indice légitime.
    """
    chemin = Path(chemin)
    if not chemin.is_file():
        raise ErreurConformite(f"poses absentes : {chemin}")

    poses: list[dict[str, Any]] = []
    courante: dict[str, Any] | None = None

    def ouvrir() -> dict[str, Any]:
        return {"atomes": [], "score": None, "pseudo": []}

    for numero, ligne in enumerate(
        chemin.read_text(encoding="utf-8", errors="replace").splitlines(), 1
    ):
        if ligne.startswith("MODEL"):
            courante = ouvrir()
            continue
        if ligne.startswith("ENDMDL"):
            if courante is not None:
                poses.append(courante)
                courante = None
            continue
        if courante is None:
            courante = ouvrir()
        if ligne.startswith("REMARK VINA RESULT:"):
            champs = ligne.split(":", 1)[1].split()
            if champs:
                try:
                    courante["score"] = float(champs[0])
                except ValueError as e:
                    raise ErreurConformite(
                        f"{chemin.name} ligne {numero} : score Vina illisible ({e})"
                    ) from e
            continue
        if not ligne.startswith(PREFIXES_ATOME):
            continue
        type_brut = ligne[TYPE_AUTODOCK].strip() if len(ligne) > TYPE_AUTODOCK.start \
            else ""
        if type_brut.upper() in TYPES_PSEUDO:
            courante["pseudo"].append(type_brut)
            continue
        element = TYPES_VERS_ELEMENT.get(type_brut.upper())
        if element is None:
            raise ErreurConformite(
                f"{chemin.name} ligne {numero} : type AutoDock « {type_brut} » "
                "absent de la table"
            )
        x, y, z = (float(ligne[colonne]) for colonne in COORDONNEES)
        courante["atomes"].append(
            Atome(element=element, x=x, y=y, z=z, nom=ligne[NOM_ATOME].strip())
        )

    if courante is not None and courante["atomes"]:
        poses.append(courante)
    if not poses:
        raise ErreurConformite(
            f"{chemin.name} : aucune pose lue",
            remede="Vina n'a produit aucun modèle exploitable",
        )
    return poses
