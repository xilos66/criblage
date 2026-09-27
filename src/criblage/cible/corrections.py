# -*- coding: utf-8 -*-
"""Corrections déclarées et bornées du récepteur distribué.

Ce module existe pour un cas nommé : le récepteur `aces` de DUD-E porte deux
impossibilités chimiques qui empêchent sa préparation. Il n'existe pas pour
rendre les récepteurs modifiables en général, et son écriture vise
explicitement à ce qu'il ne puisse pas servir à cela.

Trois verrous, tous exercés par le code et non par la seule déclaration :

1. **Deux types de correction, pas un de plus.** Un type inconnu sort en code
   CONFIGURATION. Aucune correction générique n'est prévue.
2. **Le retrait d'hydrogène est conditionné, pas déclaré.** Déclarer un résidu
   ne suffit pas : le code vérifie que le résidu est une cystéine, que son
   soufre est à distance de pont disulfure du soufre d'une autre cystéine, et
   que l'atome retiré est bien l'hydrogène porté par ce soufre. À défaut, il
   refuse. Après application, il revérifie que l'ensemble des atomes disparus
   est exactement l'ensemble validé : **toute autre suppression d'hydrogène, et
   toute suppression d'atome lourd, arrêtent le script.**
3. **Rien de ce qui est corrigé ne peut toucher ce que Vina évalue.** Tout atome
   retiré ou déplacé doit se trouver hors de la boîte d'amarrage. Ce verrou est
   le plus important des trois : il rend structurellement impossible qu'une
   correction modifie un score, donc qu'elle serve à régler quoi que ce soit sur
   une cible d'évaluation. Une correction qui toucherait la boîte n'est pas
   refusée parce qu'elle serait fausse, mais parce qu'elle deviendrait
   indiscernable d'un réglage.

Ce que le module ne prétend pas faire : rendre le récepteur corrigé équivalent
à celui de DUD-E. Il ne l'est plus, et c'est consigné au manifeste avec les
empreintes d'avant et d'après.
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any, Iterable, Sequence

from criblage.cible.boite import Boite
from criblage.cible.structure import (
    COORDONNEES,
    NOM_ATOME,
    NOM_RESIDU,
    NUMERO_RESIDU,
    PREFIXES_ATOME,
    lignes_et_fin,
)
from criblage.erreurs import ErreurConfiguration, ErreurConformite

TYPES_ADMIS = ("retrait_hydrogene_thiol_ponte", "rotamere")

# Un pont disulfure mesure 2,0 à 2,1 Å. Le seuil laisse place aux structures
# de résolution moyenne sans admettre un contact non lié (> 3 Å).
SEUIL_PONT_DISULFURE = 2.50

# Liaison soufre–hydrogène : 1,34 Å. Au-delà du seuil, l'hydrogène n'est pas
# porté par ce soufre et le retrait est refusé.
LIAISON_SOUFRE_HYDROGENE = 1.60

# Perception de liaison intra-résidu, pour déterminer les atomes entraînés.
LIAISON_LOURD_LOURD = 1.95
LIAISON_AVEC_HYDROGENE = 1.35

# Contact minimal exigé après repositionnement d'une chaîne latérale.
CONTACT_MINIMAL = 3.00

DECIMALES = 3

# Dièdres par type de résidu. Seuls les résidus listés sont repositionnables ;
# les atomes entraînés ne sont pas codés en dur, ils se déduisent de la
# connectivité, ce qui rend le module indifférent au nommage des hydrogènes.
DIEDRES = {
    "ARG": (("N", "CA", "CB", "CG"), ("CA", "CB", "CG", "CD"),
            ("CB", "CG", "CD", "NE"), ("CG", "CD", "NE", "CZ")),
}


# --------------------------------------------------------------------------
# Lecture des enregistrements
# --------------------------------------------------------------------------

def _est_atome(ligne: str) -> bool:
    return ligne.startswith(PREFIXES_ATOME)


def _nom(ligne: str) -> str:
    return ligne[NOM_ATOME].strip()


def _residu(ligne: str) -> str:
    return ligne[NOM_RESIDU].strip()


def _numero(ligne: str) -> int | None:
    brut = ligne[NUMERO_RESIDU].strip()
    return int(brut) if brut.lstrip("-").isdigit() else None


def _position(ligne: str) -> tuple[float, float, float]:
    return tuple(float(ligne[c]) for c in COORDONNEES)  # type: ignore[return-value]


def _poser(ligne: str, position: Sequence[float]) -> str:
    """Réécrit les seules colonnes de coordonnées. Le reste est inchangé."""
    return ligne[:COORDONNEES[0].start] + "".join(
        f"{c:8.3f}" for c in position
    ) + ligne[COORDONNEES[2].stop:]


def _est_hydrogene(ligne: str) -> bool:
    nom = _nom(ligne)
    return nom.startswith("H") or (len(nom) > 1 and nom[0].isdigit() and nom[1] == "H")


def _cle(ligne: str) -> tuple[Any, ...]:
    """Identité d'un enregistrement, stable par déplacement de coordonnées."""
    return (_numero(ligne), _residu(ligne), _nom(ligne), ligne[6:11].strip())


# --------------------------------------------------------------------------
# Garde-fou de boîte
# --------------------------------------------------------------------------

def _hors_boite(position: Sequence[float], boite: Boite) -> float:
    """Distance à la boîte : 0 si le point est dedans, positive sinon."""
    return max(
        0.0,
        max(max(b - p, p - h) for b, p, h in zip(boite.coin_bas, position,
                                                 boite.coin_haut)),
    )


def _exiger_hors_boite(touches: list[dict[str, Any]], boite: Boite,
                       operation: str) -> float:
    dedans = [t for t in touches if t["distance_a_la_boite_angstroms"] <= 0.0]
    if dedans:
        raise ErreurConformite(
            f"{operation} : {len(dedans)} atome(s) touché(s) à l'intérieur de la "
            "boîte d'amarrage",
            remede=(
                "une correction ne peut pas toucher ce que Vina évalue. Elle "
                "deviendrait indiscernable d'un réglage sur la cible, ce que le "
                "§10.1 interdit. Ce refus ne dit pas que la correction est fausse, "
                "il dit qu'elle n'est pas admissible ici."
            ),
            details={"atomes": dedans[:5]},
        )
    return min(t["distance_a_la_boite_angstroms"] for t in touches)


# --------------------------------------------------------------------------
# Correction 1 — retrait des hydrogènes de thiol pontés
# --------------------------------------------------------------------------

def _soufres_pontes(lignes: list[str]) -> dict[int, tuple[int, float]]:
    """Cystéines dont le SG est à distance de pont d'un autre SG."""
    soufres = [(i, l) for i, l in enumerate(lignes)
               if _est_atome(l) and _nom(l) == "SG" and _residu(l) == "CYS"]
    pontes: dict[int, tuple[int, float]] = {}
    for a, (_, la) in enumerate(soufres):
        for _, lb in soufres[a + 1:]:
            distance = math.dist(_position(la), _position(lb))
            if distance <= SEUIL_PONT_DISULFURE:
                na, nb = _numero(la), _numero(lb)
                if na is not None and nb is not None:
                    pontes[na] = (nb, distance)
                    pontes[nb] = (na, distance)
    return pontes


def _retrait_thiols(lignes: list[str], declaration: dict[str, Any],
                    boite: Boite) -> tuple[set[int], dict[str, Any]]:
    """Valide puis désigne les hydrogènes de thiol à retirer.

    La condition est vérifiée ici, elle n'est pas déduite de la déclaration :
    déclarer un résidu ne suffit pas à autoriser un retrait.
    """
    demandes = declaration.get("residus")
    if not isinstance(demandes, list) or not demandes or not all(
        isinstance(n, int) and not isinstance(n, bool) for n in demandes
    ):
        raise ErreurConfiguration(
            "retrait_hydrogene_thiol_ponte : « residus » doit être une liste "
            "non vide de numéros de résidus"
        )

    pontes = _soufres_pontes(lignes)
    a_retirer: set[int] = set()
    touches: list[dict[str, Any]] = []
    detail: list[dict[str, Any]] = []

    for numero in demandes:
        lignes_residu = [(i, l) for i, l in enumerate(lignes)
                         if _est_atome(l) and _numero(l) == numero]
        if not lignes_residu:
            raise ErreurConformite(
                f"retrait de thiol : résidu {numero} absent du récepteur"
            )
        noms_residu = {_residu(l) for _, l in lignes_residu}
        if noms_residu != {"CYS"}:
            raise ErreurConformite(
                f"retrait de thiol : résidu {numero} n'est pas une cystéine "
                f"({', '.join(sorted(noms_residu))})",
                remede="l'exception ne vaut que pour une cystéine pontée",
            )
        if numero not in pontes:
            raise ErreurConformite(
                f"retrait de thiol : CYS{numero} n'est engagée dans aucun pont "
                f"disulfure (seuil {SEUIL_PONT_DISULFURE} Å)",
                remede=(
                    "l'exception ne vaut que pour un hydrogène de thiol porté par "
                    "une cystéine dont le soufre est à distance de pont d'un autre. "
                    "Une cystéine libre garde son hydrogène."
                ),
            )
        partenaire, distance_pont = pontes[numero]

        soufre = [l for _, l in lignes_residu if _nom(l) == "SG"]
        if len(soufre) != 1:
            raise ErreurConformite(
                f"retrait de thiol : CYS{numero} porte {len(soufre)} atome(s) SG"
            )
        position_soufre = _position(soufre[0])

        candidats = [
            (i, l) for i, l in lignes_residu
            if _est_hydrogene(l)
            and math.dist(_position(l), position_soufre) <= LIAISON_SOUFRE_HYDROGENE
        ]
        if len(candidats) != 1:
            raise ErreurConformite(
                f"retrait de thiol : CYS{numero} porte {len(candidats)} hydrogène(s) "
                f"à moins de {LIAISON_SOUFRE_HYDROGENE} Å de son soufre, un attendu",
                remede="sans hydrogène de thiol, il n'y a rien à retirer ; avec "
                       "plusieurs, la situation n'est pas celle que l'exception vise",
            )
        indice, ligne = candidats[0]
        position = _position(ligne)
        a_retirer.add(indice)
        touche = {
            "residu": f"CYS{numero}",
            "atome": _nom(ligne),
            "distance_a_la_boite_angstroms": round(_hors_boite(position, boite),
                                                   DECIMALES),
        }
        touches.append(touche)
        detail.append({
            **touche,
            "partenaire_du_pont": f"CYS{partenaire}",
            "distance_du_pont_angstroms": round(distance_pont, DECIMALES),
            "distance_soufre_hydrogene_angstroms": round(
                math.dist(position, position_soufre), DECIMALES),
        })

    marge = _exiger_hors_boite(touches, boite, "retrait d'hydrogène de thiol")
    return a_retirer, {
        "type": "retrait_hydrogene_thiol_ponte",
        "condition_verifiee_par_le_code": (
            "résidu CYS, soufre à moins de "
            f"{SEUIL_PONT_DISULFURE} Å du soufre d'une autre cystéine, hydrogène à "
            f"moins de {LIAISON_SOUFRE_HYDROGENE} Å de ce soufre"
        ),
        "n_hydrogenes_retires": len(a_retirer),
        "hydrogenes_retires": detail,
        "distance_minimale_a_la_boite_angstroms": round(marge, DECIMALES),
        "motif": declaration.get("motif", ""),
        "journal": declaration.get("journal"),
    }


# --------------------------------------------------------------------------
# Correction 2 — repositionnement de chaîne latérale
# --------------------------------------------------------------------------

def _liaisons_internes(positions: dict[str, tuple[float, float, float]],
                       hydrogenes: set[str]) -> dict[str, set[str]]:
    """Graphe de liaison intra-résidu, perçu par distance."""
    voisins: dict[str, set[str]] = {n: set() for n in positions}
    noms = list(positions)
    for i, a in enumerate(noms):
        for b in noms[i + 1:]:
            seuil = (LIAISON_AVEC_HYDROGENE
                     if (a in hydrogenes or b in hydrogenes)
                     else LIAISON_LOURD_LOURD)
            if math.dist(positions[a], positions[b]) <= seuil:
                voisins[a].add(b)
                voisins[b].add(a)
    return voisins


def _entraines(voisins: dict[str, set[str]], amont: str, pivot: str) -> list[str]:
    """Atomes entraînés par une rotation autour de l'axe `amont`–`pivot`."""
    vus = {amont, pivot}
    pile = [v for v in voisins[pivot] if v != amont]
    entraines: list[str] = []
    while pile:
        courant = pile.pop()
        if courant in vus:
            continue
        vus.add(courant)
        entraines.append(courant)
        pile.extend(v for v in voisins[courant] if v not in vus)
    return sorted(entraines)


def _diedre(p0, p1, p2, p3) -> float:
    b0 = [a - b for a, b in zip(p0, p1)]
    b1 = [a - b for a, b in zip(p2, p1)]
    b2 = [a - b for a, b in zip(p3, p2)]
    norme = math.sqrt(sum(c * c for c in b1))
    b1 = [c / norme for c in b1]
    v = [a - sum(x * y for x, y in zip(b0, b1)) * b for a, b in zip(b0, b1)]
    w = [a - sum(x * y for x, y in zip(b2, b1)) * b for a, b in zip(b2, b1)]
    croix = (b1[1] * v[2] - b1[2] * v[1], b1[2] * v[0] - b1[0] * v[2],
             b1[0] * v[1] - b1[1] * v[0])
    return math.degrees(math.atan2(sum(x * y for x, y in zip(croix, w)),
                                   sum(x * y for x, y in zip(v, w))))


def _rotation(position, origine, axe, angle_degres):
    t = math.radians(angle_degres)
    c, s = math.cos(t), math.sin(t)
    v = [p - o for p, o in zip(position, origine)]
    croix = (axe[1] * v[2] - axe[2] * v[1], axe[2] * v[0] - axe[0] * v[2],
             axe[0] * v[1] - axe[1] * v[0])
    scalaire = sum(a * b for a, b in zip(axe, v))
    return tuple(o + vi * c + ci * s + ai * scalaire * (1 - c)
                 for o, vi, ci, ai in zip(origine, v, croix, axe))


def _rotamere(lignes: list[str], declaration: dict[str, Any],
              boite: Boite) -> tuple[dict[int, tuple[float, float, float]],
                                     dict[str, Any]]:
    numero = declaration.get("residu")
    if not isinstance(numero, int) or isinstance(numero, bool):
        raise ErreurConfiguration("rotamere : « residu » doit être un entier")
    angles = declaration.get("angles_chi_degres")
    if not isinstance(angles, list) or not all(
        isinstance(a, (int, float)) and not isinstance(a, bool) for a in angles
    ):
        raise ErreurConfiguration("rotamere : « angles_chi_degres » invalide")

    indices = [i for i, l in enumerate(lignes)
               if _est_atome(l) and _numero(l) == numero]
    if not indices:
        raise ErreurConformite(f"rotamère : résidu {numero} absent du récepteur")
    nom_residu = _residu(lignes[indices[0]])
    attendu = declaration.get("nom_residu")
    if attendu and attendu != nom_residu:
        raise ErreurConformite(
            f"rotamère : résidu {numero} est un {nom_residu}, « {attendu} » déclaré"
        )
    if nom_residu not in DIEDRES:
        raise ErreurConfiguration(
            f"rotamère : type de résidu « {nom_residu} » non pris en charge",
            remede=f"types pris en charge : {', '.join(sorted(DIEDRES))}",
        )
    chaines = DIEDRES[nom_residu]
    if len(angles) != len(chaines):
        raise ErreurConfiguration(
            f"rotamère : {len(angles)} angle(s) déclaré(s), {len(chaines)} attendu(s) "
            f"pour un {nom_residu}"
        )

    par_nom = {_nom(lignes[i]): i for i in indices}
    positions = {n: _position(lignes[i]) for n, i in par_nom.items()}
    origine = dict(positions)
    hydrogenes = {n for n, i in par_nom.items() if _est_hydrogene(lignes[i])}
    voisins = _liaisons_internes(positions, hydrogenes)

    chi_initiaux: list[float] = []
    for (a, b, c, d), cible in zip(chaines, angles):
        manquants = [n for n in (a, b, c, d) if n not in positions]
        if manquants:
            raise ErreurConformite(
                f"rotamère : {nom_residu}{numero} n'a pas les atomes "
                f"{', '.join(manquants)}"
            )
        courant = _diedre(*(positions[n] for n in (a, b, c, d)))
        chi_initiaux.append(round(courant, 1))
        mobiles = _entraines(voisins, b, c)
        pivot, amont = positions[c], positions[b]
        axe = [p - q for p, q in zip(pivot, amont)]
        norme = math.sqrt(sum(x * x for x in axe))
        axe = [x / norme for x in axe]
        delta = float(cible) - courant
        for m in mobiles:
            positions[m] = _rotation(positions[m], pivot, axe, delta)

    deplaces = {n: math.dist(origine[n], positions[n]) for n in positions
                if math.dist(origine[n], positions[n]) > 10 ** -DECIMALES}
    if not deplaces:
        raise ErreurConformite(
            f"rotamère : {nom_residu}{numero} déjà dans la conformation déclarée",
            remede="une correction sans effet n'a pas à être déclarée",
        )

    _verifier_rigidite(origine, positions, voisins)

    touches = [{
        "residu": f"{nom_residu}{numero}",
        "atome": n,
        "deplacement_angstroms": round(d, DECIMALES),
        "distance_a_la_boite_angstroms": round(_hors_boite(positions[n], boite),
                                               DECIMALES),
    } for n, d in sorted(deplaces.items(), key=lambda kv: -kv[1])]
    marge = _exiger_hors_boite(touches, boite, "repositionnement de chaîne latérale")

    # Le contrôle ne porte que sur les atomes déplacés. Inclure le squelette
    # ferait mesurer la liaison peptidique avec les résidus voisins, à 1,33 Å,
    # et refuserait toute conformation.
    contact, voisin = _contact_minimal(
        lignes, indices, {n: positions[n] for n in deplaces}, hydrogenes
    )
    if contact < CONTACT_MINIMAL:
        raise ErreurConformite(
            f"rotamère : la conformation déclarée laisse un contact de "
            f"{contact:.3f} Å, en deçà de {CONTACT_MINIMAL} Å",
            remede="la conformation déclarée n'élimine pas l'interpénétration ; "
                   "elle est à revoir avant d'être déclarée",
            details={"contact": voisin},
        )

    nouvelles = {par_nom[n]: positions[n] for n in deplaces}
    return nouvelles, {
        "type": "rotamere",
        "residu": f"{nom_residu}{numero}",
        "angles_chi_initiaux_degres": chi_initiaux,
        "angles_chi_retenus_degres": [float(a) for a in angles],
        "n_atomes_deplaces": len(deplaces),
        "deplacement_maximal_angstroms": round(max(deplaces.values()), DECIMALES),
        "atomes_deplaces": touches,
        "contact_minimal_apres_angstroms": round(contact, DECIMALES),
        "contact_le_plus_court": voisin,
        "distance_minimale_a_la_boite_angstroms": round(marge, DECIMALES),
        "motif": declaration.get("motif", ""),
        "journal": declaration.get("journal"),
    }


def _verifier_rigidite(avant: dict[str, tuple[float, float, float]],
                       apres: dict[str, tuple[float, float, float]],
                       voisins: dict[str, set[str]]) -> None:
    """Une rotation de dièdre conserve les liaisons et les angles, rien de plus.

    Le contrôle porte donc sur les paires à une ou deux liaisons — longueurs de
    liaison et angles de valence — et sur elles seules. Les distances 1-4 et
    au-delà changent : c'est précisément ce qu'une rotation de dièdre fait, et
    les inclure ferait échouer toute rotation valide.

    Ainsi borné, le contrôle attrape encore ce qu'il doit attraper : une erreur
    d'axe ou d'atomes entraînés déforme le résidu, donc altère une liaison ou
    un angle.
    """
    proches: set[tuple[str, str]] = set()
    for a, lies in voisins.items():
        for b in lies:
            proches.add((min(a, b), max(a, b)))
            for c in voisins[b]:
                if c != a:
                    proches.add((min(a, c), max(a, c)))

    pire, ou = 0.0, ("", "")
    for a, b in proches:
        ecart = abs(math.dist(avant[a], avant[b]) - math.dist(apres[a], apres[b]))
        if ecart > pire:
            pire, ou = ecart, (a, b)
    if pire > 0.01:
        raise ErreurConformite(
            f"rotamère : la géométrie interne a changé de {pire:.3f} Å "
            f"sur la paire {ou[0]}–{ou[1]}",
            remede="une rotation de dièdre conserve liaisons et angles ; un écart "
                   "signale un bug de détermination de l'axe ou des atomes entraînés",
            details={"n_paires_controlees": len(proches)},
        )


def _contact_minimal(lignes: list[str], indices_residu: Sequence[int],
                     positions: dict[str, tuple[float, float, float]],
                     hydrogenes: set[str]) -> tuple[float, dict[str, Any]]:
    """Contact le plus court entre atomes lourds du résidu et le reste."""
    exclus = set(indices_residu)
    autres = [(i, l) for i, l in enumerate(lignes)
              if _est_atome(l) and i not in exclus and not _est_hydrogene(l)]
    meilleur, ou = float("inf"), {}
    for nom, position in positions.items():
        if nom in hydrogenes:
            continue
        for _, ligne in autres:
            distance = math.dist(position, _position(ligne))
            if distance < meilleur:
                meilleur = distance
                ou = {"atome": nom,
                      "voisin": f"{_residu(ligne)}{_numero(ligne)} {_nom(ligne)}",
                      "distance_angstroms": round(distance, DECIMALES)}
    return meilleur, ou


# --------------------------------------------------------------------------
# Application
# --------------------------------------------------------------------------

def appliquer(source: str | Path, destination: str | Path,
              declarations: Sequence[dict[str, Any]],
              boite: Boite) -> dict[str, Any]:
    """Applique les corrections déclarées. Rend le relevé destiné au manifeste."""
    source, destination = Path(source), Path(destination)
    lignes, fin_de_ligne = lignes_et_fin(source)

    a_retirer: set[int] = set()
    nouvelles_positions: dict[int, tuple[float, float, float]] = {}
    releves: list[dict[str, Any]] = []

    for declaration in declarations:
        type_correction = declaration.get("type")
        if type_correction not in TYPES_ADMIS:
            raise ErreurConfiguration(
                f"correction de type inconnu : « {type_correction} »",
                remede=f"types admis : {', '.join(TYPES_ADMIS)}. Le module ne "
                       "prévoit aucune correction générique.",
            )
        if type_correction == "retrait_hydrogene_thiol_ponte":
            indices, releve = _retrait_thiols(lignes, declaration, boite)
            a_retirer |= indices
        else:
            positions, releve = _rotamere(lignes, declaration, boite)
            nouvelles_positions.update(positions)
        releves.append(releve)

    if a_retirer & set(nouvelles_positions):
        raise ErreurConformite(
            "corrections incohérentes : un atome est à la fois retiré et déplacé"
        )

    produites = [
        _poser(ligne, nouvelles_positions[i]) if i in nouvelles_positions else ligne
        for i, ligne in enumerate(lignes)
        if i not in a_retirer
    ]
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(fin_de_ligne.join(produites) + fin_de_ligne,
                           encoding="utf-8")

    verifier_retraits(source, destination, a_retirer, lignes)

    return {
        "appliquees": True,
        "n_corrections": len(releves),
        "corrections": releves,
        "n_atomes_retires": len(a_retirer),
        "n_atomes_deplaces": len(nouvelles_positions),
        "avertissement": (
            "Le récepteur n'est plus exactement celui que DUD-E distribue. Les "
            "empreintes d'avant et d'après sont consignées pour qu'un tiers puisse "
            "mesurer l'écart."
        ),
    }


def verifier_retraits(source: Path, produit: Path, autorises: set[int],
                      lignes_source: list[str]) -> None:
    """Refuse toute disparition d'atome autre que celles validées.

    Le contrôle porte sur le fichier relu depuis le disque, et compare les
    ensembles d'enregistrements, non leur nombre : une suppression compensée par
    un ajout passerait un simple comptage.
    """
    lignes_produit, _ = lignes_et_fin(produit)
    avant = {_cle(l) for l in lignes_source if _est_atome(l)}
    apres = {_cle(l) for l in lignes_produit if _est_atome(l)}
    attendus = {_cle(lignes_source[i]) for i in autorises}

    disparus = avant - apres
    apparus = apres - avant

    if apparus:
        raise ErreurConformite(
            f"correction non conforme : {len(apparus)} atome(s) apparu(s)",
            remede="une correction ne crée aucun atome",
            details={"exemples": [str(c) for c in sorted(map(str, apparus))[:5]]},
        )
    non_autorises = disparus - attendus
    if non_autorises:
        raise ErreurConformite(
            f"correction non conforme : {len(non_autorises)} atome(s) retiré(s) "
            "hors de l'exception validée",
            remede=(
                "seul l'hydrogène de thiol d'une cystéine pontée peut être retiré. "
                "Toute autre suppression, et toute suppression d'atome lourd, "
                "arrêtent le script."
            ),
            details={"atomes": [str(c) for c in sorted(map(str, non_autorises))[:5]]},
        )
    if disparus != attendus:
        raise ErreurConformite(
            f"correction non conforme : {len(attendus - disparus)} retrait(s) "
            "validé(s) mais non appliqué(s)",
        )
    lourds = [c for c in disparus
              if not _est_hydrogene(f"ATOM      1 {c[2]:<4s}")]
    if lourds:
        raise ErreurConformite(
            f"correction non conforme : {len(lourds)} atome(s) lourd(s) retiré(s)",
            remede="l'exception ne porte que sur des hydrogènes",
            details={"atomes": [str(c) for c in lourds[:5]]},
        )


def non_appliquees() -> dict[str, Any]:
    """Relevé d'une cible sans correction déclarée."""
    return {
        "appliquees": False,
        "n_corrections": 0,
        "corrections": [],
        "n_atomes_retires": 0,
        "n_atomes_deplaces": 0,
        "commentaire": "Récepteur DUD-E tel que distribué, aucune correction.",
    }
