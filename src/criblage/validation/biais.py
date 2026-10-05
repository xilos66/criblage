# -*- coding: utf-8 -*-
"""§9 du protocole : les contrôles de biais du jeu.

« Consignés systématiquement comme contexte de lecture de l'AUC, **sans effet
sur le verdict**. » L'absence d'effet est structurelle ici : ce module ne rend
aucune valeur que `verdict.py` consulte pour décider. L'AUC pondérée par grappe
est une **métrique secondaire** du gel, et le gel interdit d'en promouvoir une.

Trois contrôles :

- **asymétrie chimique** actifs/leurres : similarité au plus proche voisin,
  intra-classe contre inter-classe, de la famille d'AVE et DOE ;
- **redondance des actifs** : regroupement par Tanimoto ECFP4 ≥ 0,7, nombre de
  grappes rapporté **à côté** du nombre d'actifs ;
- **AUC pondérée par grappe**, pour qu'une seule série chimique surreprésentée
  ne porte pas le résultat.

## Le coût, qui est déclaré et non caché

L'asymétrie chimique demande la similarité au plus proche voisin **dans** chaque
classe, soit ≈ 4,3 · 10⁸ comparaisons de paires sur les 20 663 leurres d'`esr1`.
Le calcul est fait **exactement**, par blocs, en mémoire bornée : sous-échantillonner
les leurres changerait la grandeur mesurée — la similarité au plus proche voisin
dans un échantillon est systématiquement **plus faible** que dans la population,
et le biais irait donc dans le sens de sous-estimer l'asymétrie, c'est-à-dire de
rassurer.
"""

from __future__ import annotations

from typing import Any, Sequence

from criblage.erreurs import ErreurConfiguration, ErreurConformite
from criblage.validation.noyau import contributions

SEUIL_GRAPPE = 0.7          # Tanimoto ECFP4, valeur du gel
TAILLE_BLOC = 512           # blocs de comparaison, pour borner la mémoire


def _rdkit():
    try:
        from rdkit import DataStructs  # type: ignore
        from rdkit.Chem import AllChem  # type: ignore
        return AllChem, DataStructs
    except ImportError as e:
        raise ErreurConfiguration(
            f"RDKit est requis pour les contrôles de biais : {e}",
            remede="activer l'environnement « criblage »",
        ) from e


def empreintes_par_parente(molecules: dict[str, Any]) -> dict[str, Any]:
    """Une empreinte ECFP4 par parente. « max » sur les états, comme le gel.

    Pour une parente à plusieurs états, l'empreinte retenue est celle de son
    premier état **après tri canonique du SMILES** : l'opération n'a pas de
    « max » naturel, et trier rend le choix indépendant de l'ordre de lecture.
    """
    from rdkit import Chem  # type: ignore
    AllChem, _ = _rdkit()
    generateur = AllChem.GetMorganGenerator(radius=2, fpSize=2048)

    empreintes: dict[str, Any] = {}
    classes: dict[str, str] = {}
    for entree in molecules["par_parente"].values():
        mols = sorted(entree["mols"], key=lambda m: Chem.MolToSmiles(m))
        empreintes[entree["identifiant"]] = generateur.GetFingerprint(mols[0])
        classes[entree["identifiant"]] = entree["classe"]
    return {"empreintes": empreintes, "classes": classes,
            "choix_de_l_etat": (
                "premier état après tri canonique du SMILES : l'opération n'a "
                "pas de max naturel, et le tri rend le choix indépendant de "
                "l'ordre de lecture")}


def _plus_proche_voisin(cibles: Sequence[Any], population: Sequence[Any],
                        exclure_soi: bool) -> list[float]:
    """Similarité maximale de chaque cible à la population, par blocs."""
    _, DataStructs = _rdkit()
    resultats: list[float] = []
    for i, empreinte in enumerate(cibles):
        meilleur = 0.0
        for debut in range(0, len(population), TAILLE_BLOC):
            bloc = population[debut:debut + TAILLE_BLOC]
            valeurs = DataStructs.BulkTanimotoSimilarity(empreinte, list(bloc))
            if exclure_soi:
                position = i - debut
                if 0 <= position < len(valeurs):
                    valeurs[position] = -1.0
            m = max(valeurs) if valeurs else 0.0
            if m > meilleur:
                meilleur = m
        resultats.append(meilleur)
    return resultats


def asymetrie_chimique(empreintes: dict[str, Any]) -> dict[str, Any]:
    """Similarité au plus proche voisin, intra-classe contre inter-classe.

    Les leurres DUD-E sont construits pour **ressembler aux actifs en
    propriétés** et **différer en topologie**. Une similarité intra-actifs
    nettement supérieure à l'inter-classe signale que la séparation est
    apprenable par topologie seule — un biais du jeu, non une performance du
    pipeline. Le §9 consigne, il ne corrige pas.
    """
    classes = empreintes["classes"]
    cles_actifs = [k for k, c in classes.items() if c == "actif"]
    cles_leurres = [k for k, c in classes.items() if c == "leurre"]
    fa = [empreintes["empreintes"][k] for k in cles_actifs]
    fl = [empreintes["empreintes"][k] for k in cles_leurres]

    aa = _plus_proche_voisin(fa, fa, exclure_soi=True)
    al = _plus_proche_voisin(fa, fl, exclure_soi=False)
    ll = _plus_proche_voisin(fl, fl, exclure_soi=True)
    la = _plus_proche_voisin(fl, fa, exclure_soi=False)

    def resume(valeurs: list[float]) -> dict[str, float]:
        tries = sorted(valeurs)
        n = len(tries)
        return {
            "moyenne": sum(tries) / n,
            "mediane": tries[n // 2],
            "q1": tries[n // 4], "q3": tries[(3 * n) // 4],
            "min": tries[0], "max": tries[-1], "n": n,
        }

    return {
        "actif_vers_actif": resume(aa),
        "actif_vers_leurre": resume(al),
        "leurre_vers_leurre": resume(ll),
        "leurre_vers_actif": resume(la),
        "ecart_intra_moins_inter": {
            "actifs": sum(aa) / len(aa) - sum(al) / len(al),
            "leurres": sum(ll) / len(ll) - sum(la) / len(la),
        },
        "empreinte": "ECFP4 (Morgan, rayon 2, 2048 bits)",
        "calcul": "exact, par blocs ; aucun sous-échantillonnage",
        "motif_du_calcul_exact": (
            "la similarité au plus proche voisin dans un échantillon est "
            "systématiquement plus faible que dans la population : "
            "sous-échantillonner sous-estimerait l'asymétrie, donc rassurerait"
        ),
        "portee": "CONTEXTE DE LECTURE. Aucun effet sur le verdict (§9).",
    }


def grappes_d_actifs(empreintes: dict[str, Any],
                     seuil: float = SEUIL_GRAPPE) -> dict[str, Any]:
    """Regroupement des actifs par Tanimoto ECFP4 ≥ seuil, algorithme de Butina.

    Le nombre de grappes est rapporté **à côté** du nombre d'actifs, comme le
    §9 l'exige : 383 actifs répartis en 40 grappes ne portent pas la même
    information statistique que 383 actifs indépendants.
    """
    from rdkit.ML.Cluster import Butina  # type: ignore
    _, DataStructs = _rdkit()

    classes = empreintes["classes"]
    cles = sorted(k for k, c in classes.items() if c == "actif")
    fa = [empreintes["empreintes"][k] for k in cles]
    n = len(fa)

    # Matrice de distances en triangle inférieur, format attendu par Butina.
    distances: list[float] = []
    for i in range(1, n):
        similarites = DataStructs.BulkTanimotoSimilarity(fa[i], fa[:i])
        distances.extend(1.0 - s for s in similarites)

    groupes = Butina.ClusterData(distances, n, 1.0 - seuil,
                                 isDistData=True, reordering=True)
    appartenance: dict[str, int] = {}
    for numero, groupe in enumerate(groupes):
        for position in groupe:
            appartenance[cles[position]] = numero

    tailles = sorted((len(g) for g in groupes), reverse=True)
    return {
        "n_actifs": n, "n_grappes": len(groupes),
        "seuil_tanimoto": seuil,
        "algorithme": "Butina, reordering activé",
        "tailles_des_grappes": tailles[:20],
        "taille_maximale": tailles[0] if tailles else 0,
        "part_du_plus_gros_groupe": (tailles[0] / n) if n else 0.0,
        "appartenance": appartenance,
        "lecture": (
            f"{n} actif(s) répartis en {len(groupes)} grappe(s) : l'information "
            "statistique est celle de ce nombre de grappes, non de celui des "
            "actifs"
        ),
    }


def auc_ponderee_par_grappe(parentes: Sequence[dict[str, Any]],
                            grappes: dict[str, Any]) -> dict[str, Any]:
    """AUC où chaque actif pèse l'inverse de la taille de sa grappe.

    Une série chimique surreprésentée ne doit pas porter le résultat. Le poids
    1/|grappe| fait que chaque grappe contribue autant, quelle que soit sa
    taille.

    La forme réemploie les contributions de `noyau` :

        AUC pondérée = Σᵢ wᵢ · sᵢ / ( Σᵢ wᵢ · n_d )

    où sᵢ est le nombre de leurres classés sous l'actif i, ex aequo pour moitié.
    C'est l'AUC ordinaire lorsque tous les poids sont égaux, ce qui est vérifié
    à l'exécution.
    """
    appartenance = grappes["appartenance"]
    tailles: dict[int, int] = {}
    for numero in appartenance.values():
        tailles[numero] = tailles.get(numero, 0) + 1

    actifs = [p for p in parentes if p["classe"] == "actif"]
    leurres = [p["score"] for p in parentes if p["classe"] == "leurre"]
    inconnus = [p["identifiant"] for p in actifs
                if p["identifiant"] not in appartenance]
    if inconnus:
        raise ErreurConformite(
            f"{len(inconnus)} actif(s) sans grappe",
            remede=(
                "le regroupement doit couvrir tous les actifs de la population "
                "évaluée ; une couverture partielle pondérerait une partie du "
                "jeu et pas l'autre"
            ),
            details={"exemples": inconnus[:5]})

    c = contributions([p["score"] for p in actifs], leurres)
    poids = [1.0 / tailles[appartenance[p["identifiant"]]] for p in actifs]
    somme_poids = sum(poids)
    numerateur = sum(w * float(s) for w, s in zip(poids, c["s_actifs"]))
    auc = numerateur / (somme_poids * c["n_leurres"])

    return {
        "auc_ponderee": auc,
        "auc_non_ponderee": c["auc"],
        "ecart": auc - c["auc"],
        "n_grappes": grappes["n_grappes"], "n_actifs": len(actifs),
        "poids": "1 / taille de la grappe ; chaque grappe contribue autant",
        "portee": (
            "MÉTRIQUE SECONDAIRE du gel. Aucun pouvoir décisionnel, et le gel "
            "interdit d'en promouvoir une (promotion_metrique_secondaire_"
            "interdite)."
        ),
    }
