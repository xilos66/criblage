# -*- coding: utf-8 -*-
"""Lecture du PDB, normalisation de la colonne élément, contrôle de composition.

La normalisation est **purement additive** : elle ne renseigne que les
caractères 77-78 (colonne élément), lorsqu'ils sont vides. Aucun autre caractère
n'est modifié, aucune ligne n'est ajoutée ni supprimée, et la terminaison de
ligne du fichier source est conservée.

Cette propriété n'est pas affirmée, elle est **vérifiée après écriture, sur le
fichier relu depuis le disque** : `verifier_additivite` compare caractère par
caractère le source et le produit, hors colonne élément, et refuse en code
CONFORMITE au moindre écart. Une affirmation en commentaire ne serait pas un
contrôle.

Deuxième contrôle, indépendant du premier : `controler_composition` recompte les
atomes par élément et refuse si le total diverge du fichier source, ou de la
composition déclarée pour la cible. Une normalisation qui perd ou invente un
atome arrête le script.

La déduction de l'élément suit la règle du format PDB — symbole chimique
justifié à droite dans les colonnes 13-14 du nom d'atome — et **refuse** quand
elle ne peut pas conclure. Le piège classique est « CA » : justifié à droite
(` CA `) c'est le carbone alpha, justifié à gauche (`CA  `) c'est le calcium.
Sur un enregistrement ATOM, l'élément déduit est donc confronté à la liste des
éléments d'un biopolymère : un calcium déduit d'un enregistrement ATOM signale
un fichier dont les noms d'atomes ne respectent pas les colonnes, cas dans lequel
la déduction entière est douteuse et le script s'arrête.
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Sequence

from criblage.cible.boite import Atome
from criblage.erreurs import ErreurConformite

# Colonnes du format PDB, en indices Python (fin exclue).
NOM_ATOME = slice(12, 16)
NOM_RESIDU = slice(17, 20)
CHAINE = slice(21, 22)
NUMERO_RESIDU = slice(22, 26)
INSERTION = slice(26, 27)
COORDONNEES = (slice(30, 38), slice(38, 46), slice(46, 54))
ELEMENT = slice(76, 78)

LARGEUR_ELEMENT = 78
PREFIXES_ATOME = ("ATOM  ", "HETATM")

# Éléments admis sur un enregistrement ATOM (biopolymère).
ELEMENTS_BIOPOLYMERE = frozenset({"C", "N", "O", "S", "P", "H", "D", "SE"})

# Éléments admis sur un enregistrement HETATM : ions et cofacteurs courants.
ELEMENTS_HETATM = ELEMENTS_BIOPOLYMERE | frozenset({
    "LI", "B", "F", "NA", "MG", "AL", "SI", "CL", "K", "CA", "V", "CR", "MN",
    "FE", "CO", "NI", "CU", "ZN", "AS", "BR", "SR", "MO", "AG", "CD", "SN",
    "I", "BA", "W", "PT", "AU", "HG", "PB",
})


# --------------------------------------------------------------------------
# Déduction de l'élément
# --------------------------------------------------------------------------

def _normaliser_symbole(brut: str) -> str:
    """« CL » → « Cl », « c » → « C ». Forme canonique à une ou deux lettres."""
    return brut.strip().capitalize()


def deduire_element(ligne: str, numero: int, source: str) -> str:
    """Élément d'un enregistrement ATOM/HETATM dont la colonne 77-78 est vide.

    Rend le symbole canonique, ou lève ErreurConformite si la déduction ne
    conclut pas. Ne devine jamais par défaut de mieux.
    """
    nom = ligne[NOM_ATOME].ljust(4)
    est_hetatm = ligne.startswith("HETATM")
    admis = ELEMENTS_HETATM if est_hetatm else ELEMENTS_BIOPOLYMERE

    # Un chiffre en tête (« 1HB ») décale le symbole d'un caractère.
    candidat = _normaliser_symbole(nom[1] if nom[0].isdigit() else nom[0:2])

    if candidat.upper() in admis:
        return candidat

    # Seconde tentative, restreinte à la première lettre : couvre les noms
    # justifiés à gauche pour un élément à une lettre (« CA  » pour un carbone
    # serait en revanche indiscernable d'un calcium, et reste donc refusé).
    premiere = _normaliser_symbole(nom.strip()[:1])
    if premiere.upper() in admis and candidat.upper() not in ELEMENTS_HETATM:
        return premiere

    raise ErreurConformite(
        f"{source} ligne {numero} : élément indéterminable pour le nom d'atome "
        f"« {nom} » (enregistrement {'HETATM' if est_hetatm else 'ATOM'})",
        remede=(
            "la colonne 77-78 est vide et le nom d'atome ne respecte pas la "
            "justification à droite du symbole chimique en colonnes 13-14. La "
            "déduction ne peut pas conclure sans arbitrer entre deux éléments "
            "possibles ; cet arbitrage n'appartient pas au code."
        ),
        details={"ligne": ligne.rstrip(), "candidat_rejete": candidat},
    )


def element_de_ligne(ligne: str, numero: int, source: str) -> tuple[str, str]:
    """Rend (symbole, origine), origine ∈ {« colonne_77_78 », « deduit_du_nom »}."""
    declare = ligne[ELEMENT].strip() if len(ligne) > ELEMENT.start else ""
    if declare:
        symbole = _normaliser_symbole(declare)
        if not symbole.isalpha():
            raise ErreurConformite(
                f"{source} ligne {numero} : colonne élément non alphabétique "
                f"(« {declare} »)"
            )
        return symbole, "colonne_77_78"
    return deduire_element(ligne, numero, source), "deduit_du_nom"


# --------------------------------------------------------------------------
# Lecture
# --------------------------------------------------------------------------

def _lignes(chemin: Path) -> tuple[list[str], str]:
    """Lignes sans terminaison, et terminaison employée par le fichier source."""
    if not chemin.is_file():
        raise ErreurConformite(f"fichier absent : {chemin}")
    brut = chemin.read_bytes()
    fin = "\r\n" if b"\r\n" in brut else "\n"
    return brut.decode("utf-8", errors="replace").splitlines(), fin


def lignes_et_fin(chemin: str | Path) -> tuple[list[str], str]:
    """Lignes sans terminaison, et terminaison employée par le fichier source."""
    return _lignes(Path(chemin))


def lire_pdb(chemin: str | Path) -> list[Atome]:
    """Atomes d'un fichier PDB. Refuse plutôt que d'ignorer une ligne fautive."""
    chemin = Path(chemin)
    lignes, _ = _lignes(chemin)
    atomes: list[Atome] = []

    for numero, ligne in enumerate(lignes, 1):
        if not ligne.startswith(PREFIXES_ATOME):
            continue
        if len(ligne) < COORDONNEES[2].stop:
            raise ErreurConformite(
                f"{chemin.name} ligne {numero} : enregistrement tronqué "
                f"({len(ligne)} caractères, {COORDONNEES[2].stop} au minimum)"
            )
        try:
            x, y, z = (float(ligne[colonne]) for colonne in COORDONNEES)
        except ValueError as e:
            raise ErreurConformite(
                f"{chemin.name} ligne {numero} : coordonnée illisible ({e})"
            ) from e

        numero_residu = ligne[NUMERO_RESIDU].strip()
        symbole, _ = element_de_ligne(ligne, numero, chemin.name)
        atomes.append(Atome(
            element=symbole, x=x, y=y, z=z,
            nom=ligne[NOM_ATOME].strip(),
            residu=ligne[NOM_RESIDU].strip(),
            numero_residu=int(numero_residu) if numero_residu.lstrip("-").isdigit()
            else None,
            chaine=ligne[CHAINE].strip(),
            insertion=ligne[INSERTION].strip() if len(ligne) > INSERTION.start else "",
        ))

    if not atomes:
        raise ErreurConformite(
            f"{chemin.name} : aucun enregistrement ATOM ou HETATM",
            remede="fichier vide, tronqué, ou d'un autre format",
        )
    return atomes


# --------------------------------------------------------------------------
# Normalisation
# --------------------------------------------------------------------------

def normaliser(source: str | Path, destination: str | Path) -> dict[str, Any]:
    """Renseigne la colonne élément là où elle est vide. Rien d'autre.

    Vérifie l'additivité sur le fichier relu depuis le disque, puis rend le
    relevé de ce qui a été fait, destiné au manifeste.
    """
    source, destination = Path(source), Path(destination)
    lignes, fin_de_ligne = _lignes(source)

    produites: list[str] = []
    n_enregistrements = n_deja = n_completees = n_allongees = 0
    origines: Counter[str] = Counter()

    for numero, ligne in enumerate(lignes, 1):
        if not ligne.startswith(PREFIXES_ATOME):
            produites.append(ligne)
            continue
        n_enregistrements += 1
        symbole, origine = element_de_ligne(ligne, numero, source.name)
        origines[origine] += 1
        if origine == "colonne_77_78":
            n_deja += 1
            produites.append(ligne)
            continue

        if len(ligne) < LARGEUR_ELEMENT:
            n_allongees += 1
        etendue = ligne.ljust(LARGEUR_ELEMENT)
        # Symbole justifié à droite en 77-78, en capitales, comme le veut le format.
        produites.append(
            etendue[:ELEMENT.start] + symbole.upper().rjust(2) + etendue[ELEMENT.stop:]
        )
        n_completees += 1

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        fin_de_ligne.join(produites) + fin_de_ligne, encoding="utf-8"
    )

    # Contrôle sur le disque, non sur ce qui vient d'être calculé.
    verifier_additivite(source, destination)

    return {
        "operation": "renseignement de la colonne élément (caractères 77-78)",
        "additive": True,
        "n_lignes": len(lignes),
        "n_enregistrements_atome": n_enregistrements,
        "n_colonnes_element_deja_renseignees": n_deja,
        "n_colonnes_element_completees": n_completees,
        "n_lignes_allongees_jusqu_a_78_caracteres": n_allongees,
        "origine_element": dict(origines),
        "fin_de_ligne_conservee": "CRLF" if fin_de_ligne == "\r\n" else "LF",
        "commentaire": (
            "Aucun caractère existant altéré, aucune ligne ajoutée ni supprimée, "
            "terminaison de ligne du source conservée. Propriété vérifiée après "
            "écriture par relecture du fichier produit, non seulement affirmée."
        ),
    }


def verifier_additivite(source: str | Path, produit: str | Path) -> None:
    """Refuse si le produit diffère du source ailleurs que dans la colonne élément."""
    source, produit = Path(source), Path(produit)
    lignes_source, _ = _lignes(source)
    lignes_produit, _ = _lignes(produit)

    if len(lignes_source) != len(lignes_produit):
        raise ErreurConformite(
            f"normalisation non additive : {len(lignes_source)} ligne(s) au source, "
            f"{len(lignes_produit)} au produit",
            details={"source": source.name, "produit": produit.name},
        )

    ecarts: list[dict[str, Any]] = []
    for numero, (avant, apres) in enumerate(zip(lignes_source, lignes_produit), 1):
        avant_etendu = avant.ljust(max(len(avant), len(apres)))
        apres_etendu = apres.ljust(max(len(avant), len(apres)))
        gauche_identique = avant_etendu[:ELEMENT.start] == apres_etendu[:ELEMENT.start]
        droite_identique = avant_etendu[ELEMENT.stop:] == apres_etendu[ELEMENT.stop:]
        # Une colonne élément déjà renseignée au source ne peut pas avoir changé.
        element_source = avant[ELEMENT].strip() if len(avant) > ELEMENT.start else ""
        element_conserve = (
            not element_source or element_source == apres[ELEMENT].strip()
        )
        if not (gauche_identique and droite_identique and element_conserve):
            ecarts.append({
                "ligne": numero,
                "source": avant.rstrip(),
                "produit": apres.rstrip(),
            })
            if len(ecarts) >= 5:
                break

    if ecarts:
        raise ErreurConformite(
            f"normalisation non additive : {len(ecarts)} ligne(s) altérée(s) hors "
            "de la colonne élément",
            remede="la normalisation ne doit renseigner que les caractères 77-78 "
                   "vides ; tout autre écart est un bug du normaliseur",
            details={"exemples": ecarts},
        )


# --------------------------------------------------------------------------
# Composition
# --------------------------------------------------------------------------

def composition(atomes: Sequence[Atome]) -> dict[str, Any]:
    """Comptage par élément, atomes lourds et hydrogènes."""
    par_element = Counter(a.element for a in atomes)
    hydrogenes = sum(n for e, n in par_element.items() if e.upper() in ("H", "D"))
    return {
        "n_atomes": len(atomes),
        "n_atomes_lourds": len(atomes) - hydrogenes,
        "n_hydrogenes": hydrogenes,
        "par_element": dict(sorted(par_element.items())),
    }


def controler_composition(atomes_source: Sequence[Atome],
                          atomes_produit: Sequence[Atome],
                          attendue: dict[str, int] | None = None,
                          etiquette_source: str = "source",
                          etiquette_produit: str = "produit") -> dict[str, Any]:
    """Refuse toute divergence de composition. Rend le relevé pour le manifeste.

    Deux comparaisons, de portées différentes :

    - **source contre produit** : s'applique toujours, ne demande aucune valeur
      déclarée, et suffit à arrêter une transformation qui perd ou invente un
      atome ;
    - **produit contre composition déclarée** : ne s'applique qu'aux cibles dont
      la composition a été établie et inscrite en configuration.
    """
    avant, apres = composition(atomes_source), composition(atomes_produit)

    if avant["n_atomes"] != apres["n_atomes"]:
        raise ErreurConformite(
            f"compte d'atomes divergent : {avant['n_atomes']} ({etiquette_source}) "
            f"contre {apres['n_atomes']} ({etiquette_produit})",
            remede="une transformation qui perd ou invente un atome arrête le "
                   "script ; elle ne se corrige pas en aval",
            details={etiquette_source: avant, etiquette_produit: apres},
        )

    divergences = {
        element: {etiquette_source: avant["par_element"].get(element, 0),
                  etiquette_produit: apres["par_element"].get(element, 0)}
        for element in set(avant["par_element"]) | set(apres["par_element"])
        if avant["par_element"].get(element, 0) != apres["par_element"].get(element, 0)
    }
    if divergences:
        raise ErreurConformite(
            f"composition par élément divergente sur {len(divergences)} élément(s) : "
            f"{', '.join(sorted(divergences))}",
            remede="le compte total est conservé mais des éléments ont changé "
                   "d'identité : la déduction de l'élément est en cause",
            details={"divergences": divergences},
        )

    releve: dict[str, Any] = {
        etiquette_source: avant,
        etiquette_produit: apres,
        "identiques": True,
        "composition_attendue": attendue,
    }

    if attendue is not None:
        ecarts = {
            "atomes_lourds": apres["n_atomes_lourds"] - attendue["atomes_lourds"],
            "hydrogenes": apres["n_hydrogenes"] - attendue["hydrogenes"],
        }
        releve["ecarts_a_l_attendu"] = ecarts
        if any(ecarts.values()):
            raise ErreurConformite(
                "composition non conforme à celle déclarée pour la cible : "
                f"{apres['n_atomes_lourds']} atomes lourds et "
                f"{apres['n_hydrogenes']} hydrogènes, attendus "
                f"{attendue['atomes_lourds']} et {attendue['hydrogenes']}",
                remede=(
                    "soit le fichier source n'est plus celui sur lequel le comptage "
                    "a été établi, soit la transformation ne conserve plus les "
                    "atomes. Les deux invalident la préparation ; aucun ne se "
                    "tolère par un seuil."
                ),
                details={"ecarts": ecarts, "obtenue": apres, "attendue": attendue},
            )
        releve["conforme_a_l_attendu"] = True

    return releve
