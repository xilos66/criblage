# -*- coding: utf-8 -*-
"""Génération du conformère unique par molécule : ETKDG puis optimisation MMFF.

La décision est arrêtée (journal, 2026-09-26) : **un conformère par molécule**,
graine figée et consignée. Ce module l'applique et ne la rediscute pas. Ce qu'il
ajoute, ce sont les garanties sans lesquelles le chiffre produit ne vaudrait
rien.

**La graine est la même pour toutes les molécules, et c'est délibéré.** Une
graine globale avancée d'appel en appel rendrait le résultat dépendant de
l'ordre de traitement, donc de toute parallélisation ultérieure : deux
exécutions du même jeu sur un nombre de cœurs différent ne donneraient pas les
mêmes conformères. Passer la même graine à chaque embarquement rend chaque
molécule indépendante de l'ordre et du parallélisme. Les molécules étant
distinctes, elles n'en deviennent pas corrélées.

**Un échec n'est jamais une exclusion.** Le §5 du protocole l'interdit
(`exclusion_echecs_interdite`). Une molécule dont le conformère ne peut pas être
engendré est consignée avec son motif et son identifiant, elle compte dans les
effectifs, et l'étape de validation lui attribuera le rang le plus mauvais. Le
script vérifie que `lues = préparées + échecs` et refuse sinon : une molécule
qui disparaîtrait sans être comptée fausserait le dénominateur des métriques.

**L'absence de paramètres MMFF n'est pas un repli silencieux.** La politique est
déclarée en configuration ; par défaut la géométrie ETKDG est conservée, la
molécule est marquée non optimisée, et le compte remonte au manifeste.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Sequence

from criblage.erreurs import ErreurConfiguration, ErreurConformite

CLASSES = ("actif", "leurre")

# Codes rendus par MMFFOptimizeMolecule.
MMFF_CONVERGE = 0
MMFF_NON_CONVERGE = 1
MMFF_SANS_PARAMETRES = -1


@dataclass(frozen=True)
class Molecule:
    """Une entrée du jeu de référence, avant toute construction 3D."""

    identifiant: str
    smiles: str
    classe: str
    ligne: int


@dataclass
class Preparee:
    molecule: Molecule
    mol: Any
    inchikey: str | None
    squelette: str | None
    n_atomes: int
    n_liaisons_rotables: int
    optimisee: bool
    motif_non_optimisee: str | None = None

    def en_dict(self) -> dict[str, Any]:
        return {
            "identifiant": self.molecule.identifiant,
            "classe": self.molecule.classe,
            "inchikey": self.inchikey,
            "squelette_inchikey": self.squelette,
            "n_atomes": self.n_atomes,
            "n_liaisons_rotables": self.n_liaisons_rotables,
            "optimisee": self.optimisee,
            "motif_non_optimisee": self.motif_non_optimisee,
        }


@dataclass
class EchecMolecule:
    molecule: Molecule
    etape: str
    motif: str

    def en_dict(self) -> dict[str, Any]:
        return {
            "identifiant": self.molecule.identifiant,
            "classe": self.molecule.classe,
            "ligne": self.molecule.ligne,
            "smiles": self.molecule.smiles,
            "etape": self.etape,
            "motif": self.motif,
        }


# --------------------------------------------------------------------------
# Lecture des jeux
# --------------------------------------------------------------------------

def lire_jeu(chemin: str | Path, classe: str) -> list[Molecule]:
    """Lit un fichier SMILES du jeu de référence, sans rien écarter."""
    if classe not in CLASSES:
        raise ErreurConfiguration(f"classe inconnue : « {classe} »")
    chemin = Path(chemin)
    if not chemin.is_file():
        raise ErreurConformite(f"jeu absent : {chemin}")

    molecules: list[Molecule] = []
    with chemin.open("r", encoding="utf-8", errors="replace") as f:
        for numero, ligne in enumerate(f, 1):
            ligne = ligne.strip()
            if not ligne or ligne.startswith("#"):
                continue
            champs = ligne.split()
            molecules.append(Molecule(
                identifiant=champs[1] if len(champs) > 1 else f"{chemin.stem}:{numero}",
                smiles=champs[0],
                classe=classe,
                ligne=numero,
            ))
    if not molecules:
        raise ErreurConformite(f"{chemin.name} : aucune molécule lue")
    return molecules


def verifier_identifiants(molecules: Sequence[Molecule]) -> None:
    """Refuse des identifiants non uniques : ils nomment les fichiers PDBQT."""
    vus: dict[str, Molecule] = {}
    collisions: list[dict[str, Any]] = []
    for m in molecules:
        if m.identifiant in vus:
            collisions.append({
                "identifiant": m.identifiant,
                "lignes": [vus[m.identifiant].ligne, m.ligne],
                "classes": [vus[m.identifiant].classe, m.classe],
            })
        else:
            vus[m.identifiant] = m
    if collisions:
        raise ErreurConformite(
            f"{len(collisions)} identifiant(s) en double dans le jeu",
            remede=(
                "l'identifiant nomme le fichier PDBQT de la molécule ; un doublon "
                "ferait écraser silencieusement un conformère par un autre, et le "
                "classement porterait sur une molécule pour une autre"
            ),
            details={"exemples": collisions[:5]},
        )


# --------------------------------------------------------------------------
# Construction du conformère
# --------------------------------------------------------------------------

def _rdkit():
    try:
        from rdkit import Chem, RDLogger  # type: ignore
        from rdkit.Chem import AllChem, Descriptors, rdDistGeom, rdMolDescriptors  # type: ignore
    except ImportError as e:
        raise ErreurConfiguration(
            f"RDKit indisponible : {e}",
            remede="RDKit est déclarée dans env/environment.yml ; activer "
                   "l'environnement « criblage »",
        ) from e
    RDLogger.DisableLog("rdApp.*")
    return Chem, AllChem, rdDistGeom, rdMolDescriptors


def _parametres_etkdg(rdDistGeom, parametres: Any, coordonnees_aleatoires: bool):
    fabrique = getattr(rdDistGeom, parametres.version_etkdg, None)
    if fabrique is None:
        raise ErreurConfiguration(
            f"version d'ETKDG inconnue : « {parametres.version_etkdg} »",
            remede="valeurs usuelles : ETKDGv3, ETKDGv2, ETKDG",
        )
    p = fabrique()
    # Même graine pour toutes les molécules : indépendance à l'ordre et au
    # parallélisme. Voir l'en-tête du module.
    p.randomSeed = parametres.graine_etkdg
    p.useRandomCoords = coordonnees_aleatoires
    p.maxIterations = parametres.max_iterations_etkdg
    return p


def preparer(molecule: Molecule, parametres: Any) -> Preparee | EchecMolecule:
    """Rend le conformère de la molécule, ou l'échec consigné qui en tient lieu."""
    Chem, AllChem, rdDistGeom, rdMolDescriptors = _rdkit()

    mol = Chem.MolFromSmiles(molecule.smiles)
    if mol is None:
        return EchecMolecule(molecule, "lecture_smiles", "SMILES illisible par RDKit")

    try:
        inchikey = Chem.MolToInchiKey(mol) or None
    except Exception:  # noqa: BLE001 - l'absence de clé n'interdit pas l'amarrage
        inchikey = None
    squelette = inchikey.split("-")[0] if inchikey else None

    # AddHs complète les hydrogènes implicites de la valence ; ce n'est pas une
    # re-protonation. L'état d'ionisation de DUD-E, porté par le SMILES, est
    # conservé tel quel — même décision qu'au récepteur.
    mol = Chem.AddHs(mol)

    embarque = -1
    for tentative in range(parametres.n_tentatives_embarquement):
        p = _parametres_etkdg(rdDistGeom, parametres, coordonnees_aleatoires=tentative > 0)
        try:
            embarque = rdDistGeom.EmbedMolecule(mol, p)
        except Exception as e:  # noqa: BLE001 - remonté comme échec consigné
            return EchecMolecule(molecule, "embarquement", f"{type(e).__name__}: {e}")
        if embarque == 0:
            break
    if embarque != 0:
        return EchecMolecule(
            molecule, "embarquement",
            f"ETKDG n'a produit aucune conformation en "
            f"{parametres.n_tentatives_embarquement} tentative(s)",
        )

    optimisee, motif = True, None
    try:
        code = AllChem.MMFFOptimizeMolecule(
            mol, mmffVariant=parametres.champ_de_force,
            maxIters=parametres.max_iterations_mmff,
        )
    except Exception as e:  # noqa: BLE001
        code, optimisee, motif = MMFF_SANS_PARAMETRES, False, f"{type(e).__name__}: {e}"

    if code == MMFF_SANS_PARAMETRES and motif is None:
        optimisee = False
        motif = f"paramètres {parametres.champ_de_force} indisponibles pour cette molécule"
    elif code == MMFF_NON_CONVERGE:
        optimisee = False
        motif = f"non convergé en {parametres.max_iterations_mmff} itérations"

    if not optimisee and parametres.si_optimisation_impossible == "echec":
        return EchecMolecule(molecule, "optimisation", motif or "optimisation refusée")

    mol.SetProp("_Name", molecule.identifiant)
    mol.SetProp("criblage_classe", molecule.classe)
    mol.SetProp("criblage_smiles", molecule.smiles)
    if inchikey:
        mol.SetProp("criblage_inchikey", inchikey)

    return Preparee(
        molecule=molecule, mol=mol, inchikey=inchikey, squelette=squelette,
        n_atomes=mol.GetNumAtoms(),
        n_liaisons_rotables=rdMolDescriptors.CalcNumRotatableBonds(mol),
        optimisee=optimisee, motif_non_optimisee=motif,
    )


def ecrire_sdf(preparees: Iterable[Preparee], destination: str | Path) -> int:
    """Écrit les conformères dans un SDF multi-molécules. Rend le compte écrit."""
    Chem, _, _, _ = _rdkit()
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with Chem.SDWriter(str(destination)) as sortie:
        for preparee in preparees:
            sortie.write(preparee.mol)
            n += 1
    if n == 0:
        raise ErreurConformite(f"{destination.name} : aucun conformère écrit")
    return n
