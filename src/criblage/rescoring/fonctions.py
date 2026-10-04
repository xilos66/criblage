# -*- coding: utf-8 -*-
"""Rescoring par l'API Python de Vina, et découpage des poses.

**Ce module ne construit jamais de boîte.** Elle est reçue d'un manifeste, comme
à l'étape 4, pour que le rescoring porte sur la boîte effectivement consignée.

**Il ne minimise rien.** Le mode est `score_only` : la pose est évaluée telle que
l'amarrage l'a produite. Le motif est l'interprétabilité — la géométrie étant
commune aux deux fonctions, leur désaccord est un désaccord de score sur une même
pose et non un désaccord de géométrie.

**Une réserve que le module traite plutôt qu'elle ne la suppose.** L'API Python
passe par des cartes de grille là où `vina --score_only` calcule directement. Les
deux voies devraient coïncider ; `criblage.rescoring.concordance` le vérifie et
refuse au-delà d'un seuil déclaré.

Le récepteur et les cartes sont chargés **une fois par cible et par fonction**.
C'est là tout le gain : en ligne de commande, le coût est presque entièrement du
démarrage de processus — 970 ms par pose contre 290 ms par l'API.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable, Sequence

from criblage.erreurs import ErreurConfiguration, ErreurConformite

# Colonnes de coordonnées du format PDBQT, pour mesurer le débordement.
COORDONNEES = (slice(30, 38), slice(38, 46), slice(46, 54))

# Fonctions de score que le binaire expose. Toute autre valeur est refusée.
FONCTIONS_ADMISES = ("vina", "vinardo", "ad4")

# `ad4` exige des cartes précalculées par autogrid, qui ne sont pas produites
# ici : elle est admise par le binaire mais refusée par ce module, faute de
# quoi l'échec surviendrait au milieu d'un passage au lieu de son début.
FONCTIONS_UTILISABLES = ("vina", "vinardo")


def decouper_poses(chemin: str | Path) -> list[list[str]]:
    """Sépare un PDBQT multi-modèles en blocs de lignes, un par pose.

    Nécessaire parce que `vina` refuse un PDBQT multi-modèles : « Unexpected
    multi-MODEL tag found in flex residue or ligand PDBQT file ». Le découpage
    conserve les lignes du modèle telles quelles — `ROOT`, `BRANCH`, `TORSDOF`
    comprises — et ne retire que les balises `MODEL` et `ENDMDL`, sans quoi Vina
    ne saurait plus lire l'arbre de torsions.
    """
    chemin = Path(chemin)
    if not chemin.is_file():
        raise ErreurConformite(f"poses absentes : {chemin}")

    modeles: list[list[str]] = []
    courant: list[str] | None = None
    for ligne in chemin.read_text(encoding="utf-8", errors="replace").splitlines():
        if ligne.startswith("MODEL"):
            courant = []
        elif ligne.startswith("ENDMDL"):
            if courant:
                modeles.append(courant)
            courant = None
        elif courant is not None:
            courant.append(ligne)
    if courant:
        modeles.append(courant)

    if not modeles:
        raise ErreurConformite(
            f"{chemin.name} : aucun modèle lu",
            remede="un PDBQT de poses produit par Vina comporte des balises MODEL",
        )
    return modeles


class Rescoreur:
    """Récepteur et cartes chargés une fois, molécules scorées ensuite.

    À usage séquentiel dans un processus : l'objet porte l'état des cartes, qui
    ne se partage pas entre processus. La parallélisation se fait donc par
    molécule, chaque travailleur construisant son propre rescoreur.
    """

    def __init__(self, fonction: str, recepteur: str | Path,
                 centre: Sequence[float], dimensions: Sequence[float],
                 cpu: int = 1) -> None:
        if fonction not in FONCTIONS_ADMISES:
            raise ErreurConfiguration(
                f"fonction de score inconnue : « {fonction} »",
                remede=f"le binaire expose {', '.join(FONCTIONS_ADMISES)}",
            )
        if fonction not in FONCTIONS_UTILISABLES:
            raise ErreurConfiguration(
                f"fonction « {fonction} » non utilisable ici",
                remede=(
                    "ad4 exige des cartes précalculées par autogrid, que ce module "
                    "ne produit pas. Le refus est au démarrage plutôt qu'au milieu "
                    "d'un passage."
                ),
            )
        recepteur = Path(recepteur)
        if not recepteur.is_file():
            raise ErreurConformite(f"récepteur PDBQT absent : {recepteur}")

        try:
            from vina import Vina  # type: ignore
        except ImportError as e:
            raise ErreurConfiguration(
                f"API Python de Vina indisponible : {e}",
                remede="vina est déclarée dans env/environment.yml ; activer "
                       "l'environnement « criblage »",
            ) from e

        self.fonction = fonction
        self.recepteur = recepteur
        self.centre = list(centre)
        self.dimensions = list(dimensions)
        self.bas = [c - d / 2 for c, d in zip(centre, dimensions)]
        self.haut = [c + d / 2 for c, d in zip(centre, dimensions)]
        self._moteur = Vina(sf_name=fonction, cpu=cpu, verbosity=0)
        self._moteur.set_receptor(str(recepteur))
        self._moteur.compute_vina_maps(center=list(centre),
                                       box_size=list(dimensions))

    def marge_signee(self, modele: Sequence[str]) -> float:
        """Marge à la boîte, **signée** : positive dehors, négative dedans.

        Le signe importe. Un débordement borné à zéro ne permet pas d'ordonner les
        poses qui sont à l'intérieur, alors que ce sont précisément les poses les
        plus proches d'une face — marge négative de faible valeur absolue — qu'il
        faut confronter à la voie directe : c'est là qu'un écart grille/direct est
        le plus susceptible d'apparaître.
        """
        pire = float("-inf")
        for ligne in modele:
            if not ligne.startswith(("ATOM", "HETATM")):
                continue
            for k, colonne in enumerate(COORDONNEES):
                valeur = float(ligne[colonne])
                pire = max(pire, self.bas[k] - valeur, valeur - self.haut[k])
        return pire if pire > float("-inf") else 0.0

    def scorer_fichier(self, chemin: str | Path) -> float:
        """Score d'un PDBQT mono-modèle, en kcal/mol.

        **Aucun repli.** Les poses hors boîte sont écartées en amont par un critère
        géométrique déclaré, de sorte que la grille n'en rencontre jamais qu'elle
        refuse. Ce choix est délibéré : dépendre d'un critère géométrique plutôt
        que d'une tolérance interne à Vina, non documentée, fait qu'un changement
        futur de cette tolérance **échoue bruyamment** au lieu de replier en
        silence.

        Mesuré le 2026-09-30 sur esr1 : la grille accepte les 200 poses
        intérieures de plus faible marge, jusqu'à 0,0020 Å d'une face. Établi pour
        ce jeu, cette boîte et Vina 1.2.7 ; non établi en général, et c'est
        précisément pourquoi le critère ne s'appuie pas dessus.
        """
        self._moteur.set_ligand_from_file(str(chemin))
        valeurs = self._moteur.score()
        if valeurs is None or len(valeurs) == 0:
            raise ErreurConformite(f"score vide pour {Path(chemin).name}")
        return float(valeurs[0])

    def scorer_poses(self, modeles: Iterable[list[str]],
                     dossier_travail: Path, prefixe: str) -> dict[str, Any]:
        """Score chaque pose. Les fichiers mono-modèles sont écrits puis relus.

        L'API n'accepte qu'un chemin de fichier : le détour par le disque est
        imposé par elle, non choisi. Les fichiers sont écrits dans le dossier de
        travail du passage, non dans un répertoire temporaire du système, pour
        qu'une interruption laisse une trace inspectable.
        """
        dossier_travail.mkdir(parents=True, exist_ok=True)
        scores: list[float] = []
        rangs_scores: list[int] = []
        marges: list[float] = []
        ecartees: list[dict[str, Any]] = []
        for rang, modele in enumerate(modeles, 1):
            marge = round(self.marge_signee(modele), 4)
            marges.append(marge)
            if marge > 0:
                # Pose hors boîte : ÉCARTÉE, et comptée. Ce n'est pas une
                # observation manquante mais une pose que Vina a produite et ne
                # sait pas relire ; lui donner le pire rang lui attribuerait un
                # statut — évaluée, jugée mauvaise — qu'elle n'a pas.
                ecartees.append({"pose": rang, "depassement_angstroms": marge})
                continue
            fichier = dossier_travail / f"{prefixe}_pose{rang}.pdbqt"
            fichier.write_text("\n".join(modele) + "\n", encoding="utf-8")
            scores.append(self.scorer_fichier(fichier))
            rangs_scores.append(rang)
        return {"scores": scores, "rangs_scores": rangs_scores,
                "marges_signees": marges, "poses_ecartees": ecartees,
                "n_poses_lues": len(marges)}


def resume(scores: Sequence[float], rangs_scores: Sequence[int] = (),
           marges: Sequence[float] = (),
           ecartees: Sequence[dict[str, Any]] = (),
           n_poses_lues: int = 0) -> dict[str, Any]:
    """Relevé d'une série de scores de poses, pour une fonction et une molécule.

    L'étendue et le nombre de valeurs distinctes sont consignés parce qu'ils ont
    déjà servi : c'est en ne les regardant pas que la dispersion de Vinardo avait
    été déclarée nulle le 2026-09-30, sur la foi du seul minimum.
    """
    if not scores:
        raise ErreurConformite(
            "aucune pose scorable : toutes les poses sont hors boîte",
            remede=(
                "une molécule sans aucune pose scorable est une observation "
                "perdue, et le §5 l'interdit. Ce cas ne se tolère pas par un "
                "seuil : il demande de décider si ces molécules relèvent du rang "
                "le plus mauvais, décision qui doit être prise explicitement."
            ),
        )
    ordonnes = sorted(scores)
    meilleur = min(scores)
    return {
        "n_poses_scorees": len(scores),
        "n_poses_lues": n_poses_lues or len(scores),
        "n_poses_ecartees": len(ecartees),
        "poses_ecartees": list(ecartees) or None,
        "rang_des_poses_scorees": list(rangs_scores) or None,
        "scores": [round(s, 4) for s in scores],
        "meilleur": round(meilleur, 4),
        "rang_du_meilleur": (rangs_scores[scores.index(meilleur)]
                             if rangs_scores else scores.index(meilleur) + 1),
        "pire": round(max(scores), 4),
        "mediane": round(ordonnes[len(ordonnes) // 2], 4),
        "etendue": round(max(scores) - meilleur, 4),
        "n_valeurs_distinctes": len({round(s, 4) for s in scores}),
        "score_classement": round(-meilleur, 4),
        "marges_signees": list(marges) or None,
        "marge_signee_maximale": (round(max(marges), 4) if marges else None),
        "debordement_boite": (round(max(0.0, max(marges)), 4) if marges else None),
        "commentaire_marge": (
            "Marge signée à la boîte : positive si des atomes en sortent, négative "
            "sinon. Une marge positive fait écarter la pose. La boîte du manifeste "
            "décrit l'espace de RECHERCHE, non l'enveloppe des poses — mesuré le "
            "2026-09-30 : 2,157 % des poses d'esr1 en sortent, jusqu'à 1,112 Å."
        ),
        "commentaire_signe": (
            "L'affinité est en kcal/mol, plus négative valant mieux. Le score de "
            "classement est son opposé, de sorte que plus grand vaille mieux — "
            "même convention qu'à l'étape 4."
        ),
    }
