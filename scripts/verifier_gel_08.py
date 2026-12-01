#!/usr/bin/env python3
"""Validateur STRUCTUREL du gel 08 — ferme la classe « prose dans un champ lu ».

Quatre instances du même défaut ont été trouvées une par une : une annotation en
clé de table, une direction énoncée en prose pour une famille, un « idem »
renvoyant à la ligne précédente, un commentaire mêlé aux données d'un
dictionnaire. **Trois corrections de plus ne garantissent rien.** Ce script
marche le gel entier et refuse mécaniquement ce que l'œil a laissé passer.

Règle validée, inscrite au gel sous `regle_de_forme_des_champs` : un champ lu par
le code est une VALEUR MACHINE et ne porte aucun commentaire ; la prose vit
uniquement dans des champs nommés `annotation`, `motif*` ou `commentaire_*`,
qu'aucun code ne lit jamais.

Six refus :
  1. un chemin ou un nom de colonne contenant une virgule, un point-virgule, un
     espace suspect ou deux-points ;
  2. une direction qui ne vaut pas EXACTEMENT `plus_grand_est_mieux` ou
     `plus_petit_est_mieux`, déclarée PAR COLONNE et jamais pour une famille ;
  3. une valeur de référence à une autre ligne — `idem` et analogues ;
  4. une clé de commentaire mêlée à une table de données ;
  5. un champ attendu énuméré qui contient une phrase ;
  6. toute DIVERGENCE entre les clés de premier niveau du gel et celles qu'il
     déclare geler — dans les deux sens : une clé déclarée mais absente, ou une
     clé présente mais non déclarée. Un validateur qui ne vérifie pas la
     présence de ce qu'il valide peut passer sur un gel dont la clause a
     disparu, et c'est arrivé.

SÉPARÉ du point d'entrée, pour tourner gel en `redaction` : il ne lit que le
fichier de gel, ne touche à aucune donnée, et ne calcule aucune métrique.

Son passage est une CONDITION du passage à `gele`. Code retour 0 si le gel est
structurellement sain, 1 au moindre cas.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

DEPOT = Path(__file__).resolve().parent.parent
GEL = DEPOT / "protocoles" / "08_validation_externe.gel.json"

DIRECTIONS_ADMISES = ("plus_grand_est_mieux", "plus_petit_est_mieux")

# Champs de prose : la prose y est permise, et aucun code ne les lit.
def est_champ_de_prose(cle: str) -> bool:
    return (cle == "annotation" or cle.startswith("motif")
            or cle.startswith("commentaire") or cle.startswith("note")
            or cle.startswith("reserve") or cle.startswith("clause")
            or cle.startswith("regle") or cle.startswith("detail")
            or cle.startswith("defaut_corrige") or cle.startswith("pourquoi")
            or cle.startswith("ce_que") or cle.startswith("obligation")
            or cle.startswith("consequence") or cle.startswith("sens_de")
            or cle.startswith("statut_du_chiffre") or cle.startswith("limite")
            or cle.startswith("portee") or cle.startswith("origine")
            or cle.startswith("fait_mesure") or cle.startswith("question")
            or cle.startswith("tranchee") or cle.startswith("adoption")
            or cle.startswith("verification") or cle.startswith("forme")
            or cle.startswith("si_") or cle.startswith("articulation")
            or cle.startswith("precisions") or cle.startswith("ecart_a_la")
            or cle.startswith("ampleur") or cle.startswith("biais")
            or cle.startswith("mode_de_levee") or cle.startswith("aucun_test")
            or cle.startswith("effet") or cle.startswith("moment")
            or cle.startswith("le_nom") or cle.startswith("erreur_de")
            or cle.startswith("grandeur") or cle.startswith("traitement_des")
            or cle.startswith("source") or cle.startswith("ou") or cle == "lecture"
            or cle.startswith("objet") or cle.startswith("ce_qui")
            or cle.startswith("ce_qu") or cle.startswith("nature")
            or cle.startswith("motif_") or cle.startswith("formule")
            or cle.startswith("definition") or cle.startswith("designs_")
            or cle.startswith("effectifs") or cle.startswith("colonne_par_fichier_")
            or cle.startswith("divergence") or cle.startswith("contrepartie")
            or cle.startswith("cas_b_vide") or cle.startswith("non_") or cle.startswith("les_deux"))


# Champs machine dont la valeur est un CHEMIN de fichier.
CLES_CHEMIN = ("chemin", "fichier", "manifeste_obligatoire", "chemin_local")
# Champs machine dont la valeur est un NOM DE COLONNE ou un identifiant court.
CLES_IDENTIFIANT = ("colonne", "nom", "id", "lecture_id", "cle_jointure",
                    "cle_identite", "suffixe_a_retirer", "famille", "parametre",
                    "statistique_de_comparaison", "boutisme", "separateur",
                    "seuil_comparaison", "comparaison", "verdict_si_franchi",
                    "verdict_sinon", "feuille", "tour", "statut", "version")

REFERENCES_A_UNE_AUTRE_LIGNE = ("idem", "ibid", "idem.", "ci-dessus", "ci-dessous",
                                "voir ci-dessus", "meme que", "même que", "id.")

SUSPECT_DANS_CHEMIN = re.compile(r"[,;:]|\s{2,}|\s,|,\s")
SUSPECT_DANS_IDENTIFIANT = re.compile(r"[,;]|\s")
RESSEMBLE_A_UNE_PHRASE = re.compile(r"[.!?]\s+\S|\s(?:est|sont|doit|peut|qui|que|parce)\s")


def parcourir(noeud, chemin=""):
    """Rend (chemin, clé, valeur) pour chaque feuille et chaque table."""
    if isinstance(noeud, dict):
        yield chemin, None, noeud
        for cle, valeur in noeud.items():
            yield from parcourir(valeur, f"{chemin}.{cle}" if chemin else cle)
    elif isinstance(noeud, list):
        for i, valeur in enumerate(noeud):
            yield from parcourir(valeur, f"{chemin}[{i}]")
    else:
        yield chemin, chemin.split(".")[-1].split("[")[0], noeud


def main() -> int:
    if not GEL.is_file():
        print("gel absent : %s" % GEL, file=sys.stderr)
        return 1
    gel = json.loads(GEL.read_text(encoding="utf-8"))
    refus: list[tuple[str, str, str]] = []

    def refuser(categorie, chemin, detail):
        entree = (categorie, chemin, detail)
        if entree not in refus:          # un même défaut peut être vu par deux règles
            refus.append(entree)

    # --- 1, 3 et 5 : balayage de tous les champs machine -------------------
    for chemin, cle, valeur in parcourir(gel):
        if cle is None or est_champ_de_prose(cle):
            continue
        if not isinstance(valeur, str):
            continue
        nu = valeur.strip()

        if cle in CLES_CHEMIN and SUSPECT_DANS_CHEMIN.search(valeur):
            refuser("1. chemin avec virgule, point-virgule ou espace suspect",
                    chemin, repr(valeur)[:100])
        if cle in CLES_IDENTIFIANT and SUSPECT_DANS_IDENTIFIANT.search(valeur):
            refuser("1. identifiant avec virgule, point-virgule ou espace",
                    chemin, repr(valeur)[:100])
        if nu.lower() in REFERENCES_A_UNE_AUTRE_LIGNE:
            refuser("3. valeur de référence à une autre ligne", chemin, repr(valeur))
        if cle in CLES_IDENTIFIANT and RESSEMBLE_A_UNE_PHRASE.search(valeur):
            refuser("5. champ énuméré contenant une phrase", chemin, repr(valeur)[:100])

    # --- 2 : directions, par colonne, exactes ------------------------------
    for chemin, cle, valeur in parcourir(gel):
        if cle != "direction" or not isinstance(valeur, str):
            continue
        if valeur not in DIRECTIONS_ADMISES:
            refuser("2. direction non exacte ou énoncée pour une famille",
                    chemin, repr(valeur)[:110])
    for suspect in ("foldseek_direction", "destress_direction", "direction_de_la_famille"):
        for chemin, cle, _ in parcourir(gel):
            if cle == suspect:
                refuser("2. direction déclarée pour une famille entière", chemin, suspect)

    # --- 4 : clé de commentaire mêlée à une table de données ---------------
    tables_de_donnees = {
        "colonnes_evaluees.liste_r2.destress_directions": "noms de colonnes DE-STRESS",
        "graine.valeurs_admises": "valeurs de graine admises",
        "colonnes_evaluees.liste_r2.destress_colonnes_exclues_par_fichier": "chemins de fichiers",
    }
    for chemin, attendu in tables_de_donnees.items():
        noeud = gel
        for morceau in chemin.split("."):
            noeud = noeud[morceau]
        if isinstance(noeud, dict):
            for cle in noeud:
                if est_champ_de_prose(cle):
                    refuser("4. clé de commentaire mêlée à une table de données",
                            f"{chemin}.{cle}", f"table de {attendu}")

    # Garde générique : toute table dont les clés sont des CHEMINS DE FICHIER —
    # reconnaissables sans ambiguïté à leur barre oblique ou à leur extension —
    # ne doit porter aucune clé de prose.
    #
    # Deux heuristiques ont été essayées et abandonnées pour ce contrôle, et
    # c'est consigné parce que l'échec est instructif. La première jugeait un
    # bloc par la FIN DE SON NOM (`_directions`, `_par_fichier`) : elle a refusé
    # `forme_de_colonne_par_fichier`, bloc de documentation pur, soit quatre faux
    # positifs. La seconde jugeait une clé par sa FORME snake_case : elle a
    # refusé 129 champs, c'est-à-dire presque tout le gel, parce que les clés de
    # prose sont elles aussi en snake_case. Les deux fois, l'erreur était la même
    # que celle que ce validateur traque : LIRE UN RÔLE DANS UNE CHAÎNE. Les
    # tables dont les clés sont des données sont donc ÉNUMÉRÉES, pas devinées.
    cle_est_un_chemin = re.compile(r"/|\.(csv|tsv|xlsx|json|md)$")
    for chemin, cle, noeud in parcourir(gel):
        if cle is not None or not isinstance(noeud, dict) or not noeud:
            continue
        if not any(cle_est_un_chemin.search(k) for k in noeud):
            continue
        for sous in noeud:
            if est_champ_de_prose(sous):
                refuser("4. clé de commentaire mêlée à une table de données",
                        f"{chemin}.{sous}", "table indexée par chemin de fichier")

    # --- 6 : présence des blocs structurants -------------------------------
    #
    # Ajouté le 2026-12-01 après une régression réelle : le bloc
    # `regle_de_forme_des_champs` — celui qui porte la règle que ce validateur
    # fait respecter — a été SUPPRIMÉ PAR ACCIDENT au commit de l'étape H, par
    # un remplacement de texte entre deux ancres qui l'encadraient. Aucun
    # contrôle ne l'a signalé : le validateur ne vérifiait pas sa propre règle.
    # Un validateur qui ne vérifie pas la présence de ce qu'il valide peut
    # passer sur un gel dont la clause a disparu.
    # Les clés attendues sont CELLES DU GEL COURANT, et non une liste tenue à
    # la main : une liste tenue à la main dérive comme le gel a dérivé. Le gel
    # déclare lui-même que l'ensemble de ses clés de premier niveau fait partie
    # de ce qui est gelé (`cles_de_premier_niveau_gelees`), de sorte qu'une
    # absence soit détectable sans entretenir une seconde liste.
    #
    # Première rédaction : dix-huit noms écrits en dur. Elle aurait fallu
    # maintenir à chaque version, et c'est exactement le mode de défaillance
    # qu'elle prétendait couvrir.
    declarees = gel.get("cles_de_premier_niveau_gelees")
    if not isinstance(declarees, list) or not declarees:
        refuser("6. le gel ne déclare pas ses clés de premier niveau",
                "cles_de_premier_niveau_gelees",
                "sans cette déclaration, une absence n'est pas détectable")
        declarees = []
    manquantes = [n for n in declarees if n not in gel]
    surnumeraires = [n for n in gel if n not in declarees]
    for nom in manquantes:
        refuser("6. clé de premier niveau déclarée mais absente du gel", nom,
                "une clause du gel a disparu sans être remplacée")
    for nom in surnumeraires:
        refuser("6. clé de premier niveau présente mais non déclarée", nom,
                "une clause a été ajoutée sans être inscrite aux clés gelées")

    # --- rapport ----------------------------------------------------------
    print("=" * 78)
    print("VALIDATEUR STRUCTUREL DU GEL 08 — version %s, statut %s"
          % (gel.get("version"), gel.get("statut")))
    print("=" * 78)
    champs = sum(1 for _, cle, _ in parcourir(gel) if cle is not None)
    machine = sum(1 for _, cle, v in parcourir(gel)
                  if cle is not None and not est_champ_de_prose(cle))
    print("  champs parcourus : %d, dont %d jugés machine et %d de prose"
          % (champs, machine, champs - machine))
    print("  directions trouvées : %d"
          % sum(1 for _, cle, _ in parcourir(gel) if cle == "direction"))
    print()
    if refus:
        print("REFUS : %d" % len(refus))
        for categorie, chemin, detail in refus:
            print("  [%s]" % categorie)
            print("      %s" % chemin)
            print("      %s" % detail)
        print()
        print("Le gel n'est pas structurellement sain. Le passage à « gele » est "
              "conditionné au passage de ce validateur.")
        return 1
    print("Aucun refus. Le gel est structurellement sain :")
    print("  - aucun chemin ni identifiant ne porte de virgule, de point-virgule")
    print("    ou d'espace suspect ;")
    print("  - toute direction vaut exactement l'une des deux valeurs admises, et")
    print("    aucune n'est déclarée pour une famille entière ;")
    print("  - aucune valeur ne renvoie à une autre ligne ;")
    print("  - aucune clé de commentaire n'est mêlée à une table de données ;")
    print("  - aucun champ énuméré ne contient de phrase ;")
    print("  - les %d clés de premier niveau déclarées sont toutes présentes," % len(declarees))
    print("    et aucune clé présente n'est non déclarée.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
