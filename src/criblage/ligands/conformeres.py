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
    """Une entrée du jeu de référence, avant toute construction 3D.

    `identifiant` est celui que DUD-E distribue. Il désigne la **molécule
    parente** et peut être porté par plusieurs lignes : DUD-E distribue
    plusieurs états d'ionisation et plusieurs stéréoisomères sous un même
    identifiant. `nom_fichier` désambiguïse ces états pour le stockage, sans
    quoi ils s'écraseraient ; il ne désigne rien d'autre qu'un fichier.
    """

    identifiant: str
    smiles: str
    classe: str
    ligne: int
    nom_fichier: str = ""


@dataclass
class Preparee:
    molecule: Molecule
    mol: Any
    inchikey: str | None
    squelette: str | None
    n_atomes: int
    n_liaisons_rotables: int
    optimisee: bool
    statut_optimisation: str = "convergee"
    motif_non_optimisee: str | None = None

    def en_dict(self) -> dict[str, Any]:
        return {
            "identifiant": self.molecule.identifiant,
            "nom_fichier": self.molecule.nom_fichier,
            "classe": self.molecule.classe,
            "inchikey": self.inchikey,
            "squelette_inchikey": self.squelette,
            "n_atomes": self.n_atomes,
            "n_liaisons_rotables": self.n_liaisons_rotables,
            "optimisee": self.optimisee,
            "statut_optimisation": self.statut_optimisation,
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


def attribuer_noms(molecules: Sequence[Molecule]
                   ) -> tuple[list[Molecule], dict[str, Any]]:
    """Donne un nom de fichier unique à chaque état, sans rien écarter.

    DUD-E distribue plusieurs états d'ionisation et plusieurs stéréoisomères
    sous un même identifiant. **Ce ne sont pas des doublons à retirer** : le gel
    calcule les métriques sur les effectifs bruts, tels que distribués, et
    agrège les états d'une même parente par le maximum (§5). Les écarter ici
    changerait le dénominateur et romprait la comparabilité avec la référence.

    Mais l'identifiant nomme le fichier PDBQT, et deux états homonymes
    s'écraseraient l'un l'autre — une molécule sortirait du criblage sans
    compter comme échec. Le nom de fichier est donc suffixé lorsque, et
    seulement lorsque, l'identifiant est porté par plusieurs lignes.
    L'identifiant de la parente est conservé tel quel pour l'agrégation.
    """
    occurrences: dict[str, int] = {}
    for m in molecules:
        occurrences[m.identifiant] = occurrences.get(m.identifiant, 0) + 1

    rang: dict[str, int] = {}
    nommees: list[Molecule] = []
    exemples: list[dict[str, Any]] = []
    for m in molecules:
        total = occurrences[m.identifiant]
        if total == 1:
            nom = m.identifiant
        else:
            rang[m.identifiant] = rang.get(m.identifiant, 0) + 1
            nom = f"{m.identifiant}__etat{rang[m.identifiant]}"
            if len(exemples) < 5 and rang[m.identifiant] == total:
                exemples.append({"identifiant": m.identifiant, "n_etats": total,
                                 "classe": m.classe})
        nommees.append(Molecule(m.identifiant, m.smiles, m.classe, m.ligne, nom))

    noms = {m.nom_fichier for m in nommees}
    if len(noms) != len(nommees):
        raise ErreurConformite(
            "noms de fichier non uniques après désambiguïsation",
            remede="un identifiant contient déjà le suffixe « __etat » ; c'est un "
                   "cas que ce nommage ne couvre pas",
        )

    parents = set(occurrences)
    multiples = {i for i, n in occurrences.items() if n > 1}
    return nommees, {
        "n_etats": len(nommees),
        "n_parents": len(parents),
        "n_parents_a_plusieurs_etats": len(multiples),
        "n_etats_surnumeraires": len(nommees) - len(parents),
        "exemples": exemples,
        "traitement": (
            "Aucun état n'est écarté. Le nom de fichier est suffixé « __etatN » "
            "lorsque l'identifiant porte plusieurs lignes ; l'identifiant de la "
            "parente reste celui que DUD-E distribue."
        ),
        "renvoi": (
            "gel : unite_analyse = molecule_parente, "
            "agregation_etats_ionises_et_stereo = max, "
            "denominateur_metriques = effectifs_bruts"
        ),
    }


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

    optimisee, motif, statut = True, None, "convergee"
    try:
        code = AllChem.MMFFOptimizeMolecule(
            mol, mmffVariant=parametres.champ_de_force,
            maxIters=parametres.max_iterations_mmff,
        )
    except Exception as e:  # noqa: BLE001
        code, optimisee, motif = MMFF_SANS_PARAMETRES, False, f"{type(e).__name__}: {e}"
        statut = "erreur"

    if code == MMFF_SANS_PARAMETRES and motif is None:
        # Aucun paramètre : la géométrie est celle qu'ETKDG a produite, brute.
        optimisee, statut = False, "sans_parametres"
        motif = f"paramètres {parametres.champ_de_force} indisponibles pour cette molécule"
    elif code == MMFF_NON_CONVERGE:
        # Nuance qui compte : la molécule A ÉTÉ optimisée, sur le nombre
        # d'itérations demandé, sans atteindre le critère de convergence. Sa
        # géométrie n'est pas la géométrie ETKDG brute, et la confondre avec le
        # cas précédent serait inexact au manifeste.
        optimisee, statut = False, "non_convergee"
        motif = (f"optimisée sur {parametres.max_iterations_mmff} itérations sans "
                 "atteindre le critère de convergence")

    if not optimisee and parametres.si_optimisation_impossible == "echec":
        return EchecMolecule(molecule, "optimisation", motif or "optimisation refusée")

    # Le titre SDF nomme le fichier PDBQT produit par Meeko : il porte donc le
    # nom désambiguïsé. L'identifiant de la parente est conservé en propriété,
    # c'est lui qui sert à l'agrégation des états au §5.
    mol.SetProp("_Name", molecule.nom_fichier or molecule.identifiant)
    mol.SetProp("criblage_identifiant_parent", molecule.identifiant)
    mol.SetProp("criblage_classe", molecule.classe)
    mol.SetProp("criblage_smiles", molecule.smiles)
    if inchikey:
        mol.SetProp("criblage_inchikey", inchikey)

    return Preparee(
        molecule=molecule, mol=mol, inchikey=inchikey, squelette=squelette,
        n_atomes=mol.GetNumAtoms(),
        n_liaisons_rotables=rdMolDescriptors.CalcNumRotatableBonds(mol),
        optimisee=optimisee, statut_optimisation=statut,
        motif_non_optimisee=motif,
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
