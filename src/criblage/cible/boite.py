# -*- coding: utf-8 -*-
"""Boîte d'amarrage : centre, dimensions, résidus du site.

Ce module ne connaît ni les URL, ni Meeko, ni Vina. Il reçoit des atomes, il
rend une géométrie. Il est écrit ainsi pour que la boîte soit contrôlable sans
rien télécharger ni exécuter d'externe.

Les deux décisions arrêtées qu'il applique, sans les rediscuter :

- **centre = centroïde géométrique du ligand co-cristallisé** ;
- **dimensions = étendue du ligand + 2m**, m étant la marge.

Ces deux décisions ne coïncident pas. Le centroïde n'est le milieu de l'étendue
que si le ligand est symétrique ; sinon la marge réelle vaut m + d d'un côté et
m − d de l'autre, d étant le décalage entre centroïde et milieu de l'étendue sur
cet axe. La somme reste 2m. Le module ne corrige pas ce décalage — ce serait
changer la décision — mais il le rend visible de deux façons : les six marges
effectives sont consignées au manifeste, et une boîte qui ne contiendrait pas
entièrement le ligand cristallin (cas d ≥ m) est refusée en code CONFORMITE.

Les valeurs sont arrondies au millième d'ångström **à la construction**, non à
l'écriture : la valeur du manifeste est alors exactement celle qui est passée à
Vina, et non une transcription arrondie de ce qui a servi.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Sequence

from criblage.erreurs import ErreurConfiguration, ErreurConformite

# Modes de sélection d'atomes admis par ce module.
MODES_ATOMES = ("tous", "lourds")

# Précision de sortie. Trois décimales : la précision du format PDB.
DECIMALES = 3

# Éléments fictifs du format mol2, qui ne portent pas de position atomique.
PSEUDO_ATOMES_MOL2 = ("LP", "DU")


# --------------------------------------------------------------------------
# Atomes
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class Atome:
    """Un atome situé. Sert au ligand comme au récepteur.

    Les champs de résidu restent vides pour un ligand mol2 ; seule la recherche
    des résidus du site les utilise.
    """

    element: str
    x: float
    y: float
    z: float
    nom: str = ""
    residu: str = ""
    numero_residu: int | None = None
    chaine: str = ""
    insertion: str = ""

    @property
    def est_hydrogene(self) -> bool:
        return self.element.upper() in ("H", "D")

    @property
    def position(self) -> tuple[float, float, float]:
        return (self.x, self.y, self.z)


def filtrer(atomes: Iterable[Atome], mode: str) -> list[Atome]:
    """Applique un mode de sélection. Un mode inconnu est une erreur, pas un défaut."""
    if mode not in MODES_ATOMES:
        raise ErreurConfiguration(
            f"mode de sélection d'atomes inconnu : « {mode} »",
            remede=f"valeurs admises : {', '.join(MODES_ATOMES)}",
        )
    atomes = list(atomes)
    return atomes if mode == "tous" else [a for a in atomes if not a.est_hydrogene]


# --------------------------------------------------------------------------
# Lecture du ligand co-cristallisé (mol2)
# --------------------------------------------------------------------------

def _element_depuis_type_mol2(type_sybyl: str) -> str:
    """« N.ar » → « N », « CL » → « Cl ». Le type SYBYL porte l'élément avant le point."""
    return type_sybyl.split(".", 1)[0].capitalize()


def lire_ligand_mol2(chemin: str | Path) -> list[Atome]:
    """Lit la section ATOM d'un mol2 mono-moléculaire.

    Refuse plutôt que de deviner : un fichier à plusieurs molécules, un
    pseudo-atome sans élément, une coordonnée illisible ou non finie arrêtent la
    lecture. Un centroïde calculé sur deux copies du ligand, ou sur une paire
    libre, serait faux sans être détectable en aval.
    """
    chemin = Path(chemin)
    if not chemin.is_file():
        raise ErreurConformite(f"ligand co-cristallisé absent : {chemin}")

    atomes: list[Atome] = []
    pseudo: list[str] = []
    section = ""
    n_molecules = 0

    with chemin.open("r", encoding="utf-8", errors="replace") as f:
        for numero, ligne in enumerate(f, 1):
            depouillee = ligne.strip()
            if depouillee.startswith("@<TRIPOS>"):
                section = depouillee[len("@<TRIPOS>"):].strip().upper()
                if section == "MOLECULE":
                    n_molecules += 1
                continue
            if section != "ATOM" or not depouillee:
                continue

            champs = depouillee.split()
            if len(champs) < 6:
                raise ErreurConformite(
                    f"{chemin.name} ligne {numero} : enregistrement ATOM incomplet "
                    f"({len(champs)} champs, 6 au minimum)"
                )
            try:
                x, y, z = (float(champs[i]) for i in (2, 3, 4))
            except ValueError as e:
                raise ErreurConformite(
                    f"{chemin.name} ligne {numero} : coordonnée illisible ({e})"
                ) from e
            if not all(math.isfinite(v) for v in (x, y, z)):
                raise ErreurConformite(
                    f"{chemin.name} ligne {numero} : coordonnée non finie"
                )

            element = _element_depuis_type_mol2(champs[5])
            if element.upper() in PSEUDO_ATOMES_MOL2:
                pseudo.append(f"ligne {numero} ({champs[5]})")
                continue

            atomes.append(Atome(
                element=element, x=x, y=y, z=z, nom=champs[1],
                residu=champs[7] if len(champs) > 7 else "",
            ))

    if n_molecules > 1:
        raise ErreurConformite(
            f"{chemin.name} : {n_molecules} molécules dans le fichier",
            remede=(
                "le centre de boîte est le centroïde DU ligand co-cristallisé ; "
                "sur plusieurs molécules il ne désigne rien. Départager les "
                "molécules est une décision, elle ne se prend pas dans le code."
            ),
            details={"n_molecules": n_molecules},
        )
    if pseudo:
        raise ErreurConformite(
            f"{chemin.name} : {len(pseudo)} pseudo-atome(s) sans élément "
            f"({', '.join(PSEUDO_ATOMES_MOL2)})",
            remede="les ignorer changerait le centroïde sans que rien ne le signale",
            details={"occurrences": pseudo[:5]},
        )
    if not atomes:
        raise ErreurConformite(
            f"{chemin.name} : aucun atome lu",
            remede="section @<TRIPOS>ATOM absente ou vide",
        )
    return atomes


# --------------------------------------------------------------------------
# Géométrie élémentaire
# --------------------------------------------------------------------------

def centroide(atomes: Sequence[Atome]) -> tuple[float, float, float]:
    """Centroïde géométrique, non pondéré par la masse."""
    if not atomes:
        raise ErreurConformite("centroïde d'un ensemble vide")
    n = len(atomes)
    return tuple(sum(getattr(a, axe) for a in atomes) / n for axe in "xyz")  # type: ignore[return-value]


def bornes(atomes: Sequence[Atome]) -> tuple[tuple[float, ...], tuple[float, ...]]:
    """Coins minimal et maximal de la boîte englobante."""
    if not atomes:
        raise ErreurConformite("étendue d'un ensemble vide")
    minima = tuple(min(getattr(a, axe) for a in atomes) for axe in "xyz")
    maxima = tuple(max(getattr(a, axe) for a in atomes) for axe in "xyz")
    return minima, maxima


# --------------------------------------------------------------------------
# La boîte
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class Boite:
    """Boîte d'amarrage effective. Ses valeurs sont celles passées à Vina."""

    centre: tuple[float, float, float]
    dimensions: tuple[float, float, float]
    marge: float
    atomes_pris_en_compte: str
    n_atomes_ligand: int
    minima_ligand: tuple[float, float, float]
    maxima_ligand: tuple[float, float, float]

    @property
    def coin_bas(self) -> tuple[float, float, float]:
        return tuple(c - d / 2 for c, d in zip(self.centre, self.dimensions))  # type: ignore[return-value]

    @property
    def coin_haut(self) -> tuple[float, float, float]:
        return tuple(c + d / 2 for c, d in zip(self.centre, self.dimensions))  # type: ignore[return-value]

    @property
    def volume(self) -> float:
        return self.dimensions[0] * self.dimensions[1] * self.dimensions[2]

    def marges_effectives(self) -> dict[str, float]:
        """Marge réelle sur chacune des six faces.

        Leur somme vaut 2m sur chaque axe. Elles ne valent m de part et d'autre
        que si le centroïde tombe au milieu de l'étendue : c'est ce que ce
        relevé permet de vérifier plutôt que de supposer.
        """
        marges: dict[str, float] = {}
        for i, axe in enumerate("xyz"):
            marges[f"{axe}_bas"] = round(self.minima_ligand[i] - self.coin_bas[i], DECIMALES)
            marges[f"{axe}_haut"] = round(self.coin_haut[i] - self.maxima_ligand[i], DECIMALES)
        return marges

    def contient(self, atome: Atome) -> bool:
        return all(
            bas <= valeur <= haut
            for bas, valeur, haut in zip(self.coin_bas, atome.position, self.coin_haut)
        )

    def en_dict(self) -> dict[str, Any]:
        marges = self.marges_effectives()
        return {
            "centre": {axe: self.centre[i] for i, axe in enumerate("xyz")},
            "dimensions": {axe: self.dimensions[i] for i, axe in enumerate("xyz")},
            "origine_centre": "centroide_geometrique_du_ligand_cocristallise",
            "origine_dimensions": "etendue_du_ligand_plus_2m",
            "marge_m_angstroms": self.marge,
            "atomes_ligand_pris_en_compte": self.atomes_pris_en_compte,
            "n_atomes_ligand": self.n_atomes_ligand,
            "etendue_ligand": {
                axe: round(self.maxima_ligand[i] - self.minima_ligand[i], DECIMALES)
                for i, axe in enumerate("xyz")
            },
            "marges_effectives_par_face": marges,
            "marge_effective_minimale": min(marges.values()),
            "centroide_confondu_avec_milieu_etendue": all(
                abs(marges[f"{axe}_bas"] - marges[f"{axe}_haut"]) <= 10 ** -DECIMALES
                for axe in "xyz"
            ),
            "volume_angstroms_cubes": round(self.volume, DECIMALES),
            "vina": {
                "center_x": self.centre[0], "center_y": self.centre[1],
                "center_z": self.centre[2],
                "size_x": self.dimensions[0], "size_y": self.dimensions[1],
                "size_z": self.dimensions[2],
            },
            "portee_des_marges": (
                "Ces marges décrivent l'espace de RECHERCHE, non l'enveloppe des "
                "poses. Vina autorise des atomes au-delà des limites déclarées — "
                "jusqu'à 1,112 Å mesurés le 2026-09-30 sur esr1. La marge "
                "effective se lit en le sachant."
            ),
            "commentaire_marges": (
                "Le centre est le centroïde, les dimensions sont l'étendue + 2m : "
                "les deux décisions ne coïncident que pour un ligand symétrique. "
                "La marge réelle diffère donc d'une face à l'autre, leur somme "
                "valant 2m sur chaque axe."
            ),
        }


def construire_boite(atomes_ligand: Sequence[Atome], marge: float,
                     atomes_pris_en_compte: str = "tous",
                     dimension_max: float | None = None) -> Boite:
    """Construit la boîte, puis vérifie qu'elle contient le ligand cristallin."""
    if not isinstance(marge, (int, float)) or isinstance(marge, bool):
        raise ErreurConfiguration(f"marge de boîte non numérique : {marge!r}")
    if not math.isfinite(marge) or marge <= 0:
        raise ErreurConfiguration(
            f"marge de boîte invalide : m = {marge}",
            remede="m est une marge en ångströms, strictement positive",
        )

    retenus = filtrer(atomes_ligand, atomes_pris_en_compte)
    if not retenus:
        raise ErreurConformite(
            f"aucun atome de ligand retenu en mode « {atomes_pris_en_compte} »"
        )

    minima, maxima = bornes(retenus)
    centre = tuple(round(v, DECIMALES) for v in centroide(retenus))
    dimensions = tuple(
        round((haut - bas) + 2 * marge, DECIMALES) for bas, haut in zip(minima, maxima)
    )

    if dimension_max is not None:
        trop_grandes = {
            axe: dimensions[i] for i, axe in enumerate("xyz")
            if dimensions[i] > dimension_max
        }
        if trop_grandes:
            raise ErreurConformite(
                f"boîte de {dimensions} Å, au-delà du garde-fou de {dimension_max} Å",
                remede=(
                    "ce garde-fou ne borne pas la taille d'une poche mais signale "
                    "une lecture fautive du ligand : plusieurs molécules dans le "
                    "mol2, ou des coordonnées aberrantes. Vérifier le fichier source."
                ),
                details={"axes": trop_grandes, "n_atomes_ligand": len(retenus)},
            )

    boite = Boite(
        centre=centre, dimensions=dimensions, marge=float(marge),
        atomes_pris_en_compte=atomes_pris_en_compte, n_atomes_ligand=len(retenus),
        minima_ligand=minima, maxima_ligand=maxima,  # type: ignore[arg-type]
    )
    verifier_ligand_contenu(boite, retenus)
    return boite


def verifier_ligand_contenu(boite: Boite, atomes_ligand: Sequence[Atome]) -> None:
    """Refuse une boîte qui ne contient pas entièrement le ligand cristallin.

    C'est le cas limite de la décision « centre = centroïde » : si le décalage
    entre centroïde et milieu de l'étendue atteint m sur un axe, la face
    correspondante passe sous le ligand. La pose cristalline serait alors hors
    boîte, et le contrôle d'auto-amarrage mesurerait un RMSD dépourvu de sens.
    """
    dehors = [a for a in atomes_ligand if not boite.contient(a)]
    if not dehors:
        return
    marges = boite.marges_effectives()
    negatives = {face: valeur for face, valeur in marges.items() if valeur < 0}
    raise ErreurConformite(
        f"{len(dehors)} atome(s) de la POSE CRISTALLINE hors de la boîte produite",
        remede=(
            "le décalage entre le centroïde et le milieu de l'étendue atteint m : "
            "augmenter m, ou rouvrir la décision « centre = centroïde ». Aucun des "
            "deux ne se décide dans le code."
        ),
        details={
            "marges_negatives": negatives,
            "marge_m_angstroms": boite.marge,
            "exemples_atomes": [
                {"nom": a.nom, "element": a.element,
                 "position": [round(v, DECIMALES) for v in a.position]}
                for a in dehors[:5]
            ],
        },
    )


# --------------------------------------------------------------------------
# Résidus du site
# --------------------------------------------------------------------------

def residus_proches(atomes_recepteur: Sequence[Atome], atomes_ligand: Sequence[Atome],
                    rayon: float, atomes_pris_en_compte: str = "lourds") -> dict[str, Any]:
    """Résidus du récepteur à moins de `rayon` du ligand co-cristallisé.

    Relevé descriptif, consigné au manifeste : il n'entre dans aucun calcul de
    boîte ni de score. Le filtre par boîte englobante élargie n'est qu'une
    accélération — il écarte des atomes dont la distance minimale dépasse déjà
    `rayon` sur un axe, ce qui ne change aucun résultat.
    """
    if not math.isfinite(rayon) or rayon <= 0:
        raise ErreurConfiguration(f"rayon de listage invalide : {rayon}")

    ligand = filtrer(atomes_ligand, atomes_pris_en_compte)
    recepteur = filtrer(atomes_recepteur, atomes_pris_en_compte)
    if not ligand:
        raise ErreurConformite(
            f"aucun atome de ligand retenu en mode « {atomes_pris_en_compte} »"
        )
    if not recepteur:
        raise ErreurConformite(
            f"aucun atome de récepteur retenu en mode « {atomes_pris_en_compte} »"
        )

    minima, maxima = bornes(ligand)
    rayon_carre = rayon * rayon
    positions_ligand = [a.position for a in ligand]
    par_residu: dict[tuple[Any, ...], dict[str, Any]] = {}

    for atome in recepteur:
        if any(not (minima[i] - rayon <= atome.position[i] <= maxima[i] + rayon)
               for i in range(3)):
            continue
        ax, ay, az = atome.position
        distance_carre = min(
            (ax - lx) ** 2 + (ay - ly) ** 2 + (az - lz) ** 2
            for lx, ly, lz in positions_ligand
        )
        if distance_carre > rayon_carre:
            continue
        cle = (atome.chaine, atome.numero_residu, atome.insertion, atome.residu)
        entree = par_residu.setdefault(cle, {
            "chaine": atome.chaine,
            "numero": atome.numero_residu,
            "insertion": atome.insertion,
            "residu": atome.residu,
            "n_atomes_en_contact": 0,
            "distance_min_angstroms": float("inf"),
        })
        entree["n_atomes_en_contact"] += 1
        entree["distance_min_angstroms"] = min(
            entree["distance_min_angstroms"], math.sqrt(distance_carre)
        )

    residus = sorted(
        par_residu.values(),
        key=lambda r: (r["chaine"], r["numero"] if r["numero"] is not None else -1,
                       r["insertion"]),
    )
    for residu in residus:
        residu["distance_min_angstroms"] = round(
            residu["distance_min_angstroms"], DECIMALES
        )

    return {
        "rayon_angstroms": rayon,
        "atomes_pris_en_compte": atomes_pris_en_compte,
        "n_residus": len(residus),
        "residus": residus,
        "etiquettes": [
            f"{r['residu']}{r['numero'] if r['numero'] is not None else '?'}"
            f"{r['insertion']}".strip() + (f":{r['chaine']}" if r["chaine"] else "")
            for r in residus
        ],
        "commentaire": (
            "Relevé descriptif. Le rayon et le mode de sélection n'entrent dans "
            "aucun calcul de boîte ni de score ; ils ne conditionnent que cette "
            "liste. Le mode « lourds » évite que la liste dépende de la protonation."
        ),
    }
