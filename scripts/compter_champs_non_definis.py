#!/usr/bin/env python
"""Compte, pour chacun des 62 noms de `sorties.champs` du gel 08, ses
occurrences comme MOT ENTIER :

  - dans le gel 08, PARTOUT SAUF dans la liste `sorties.champs` elle-meme
    (cles de dictionnaires et valeurs de chaines comprises) ;
  - dans `protocoles/08_validation_externe.md`.

Les noms a ZERO dans les deux sont ceux que le gel nomme sans les definir
nulle part. Zero est une BORNE BASSE de l'absence de definition : un nom
cite ailleurs n'est pas defini pour autant.

Lecture seule. Aucune ecriture dans le depot.
"""
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
GEL = RACINE / "protocoles" / "08_validation_externe.gel.json"
PROSE = RACINE / "protocoles" / "08_validation_externe.md"


def parcourir(noeud, chemin=()):
    """Rend (chemin, texte) pour chaque cle et chaque valeur de chaine."""
    if isinstance(noeud, dict):
        for cle, valeur in noeud.items():
            yield chemin + (cle,), cle          # la CLE est du texte aussi
            yield from parcourir(valeur, chemin + (cle,))
    elif isinstance(noeud, list):
        for i, valeur in enumerate(noeud):
            yield from parcourir(valeur, chemin + (f"[{i}]",))
    elif isinstance(noeud, str):
        yield chemin, noeud


def main() -> int:
    gel = json.loads(GEL.read_text(encoding="utf-8"))
    champs = gel["sorties"]["champs"]
    if len(champs) != 62:
        print(f"REFUS : 'sorties.champs' compte {len(champs)} noms, 62 attendus.",
              file=sys.stderr)
        return 2

    # Tout le texte du gel, SAUF les 62 entrees de sorties.champs.
    textes = [
        texte for chemin, texte in parcourir(gel)
        if not (len(chemin) >= 2 and chemin[0] == "sorties" and chemin[1] == "champs")
    ]
    corpus_gel = "\n".join(textes)
    corpus_prose = PROSE.read_text(encoding="utf-8")

    lignes = []
    for nom in champs:
        motif = re.compile(r"\b" + re.escape(nom) + r"\b")
        n_gel = len(motif.findall(corpus_gel))
        n_prose = len(motif.findall(corpus_prose))
        lignes.append((nom, n_gel, n_prose))

    muets = [(n, g, p) for n, g, p in lignes if g == 0 and p == 0]

    print(f"62 champs examines. Corpus gel hors liste : {len(corpus_gel)} caracteres ; "
          f"prose : {len(corpus_prose)} caracteres.\n")
    print(f"=== {len(muets)} champs a ZERO occurrence dans les DEUX ===")
    for nom, _, _ in muets:
        print(f"  {nom}")

    print(f"\n=== les {len(lignes) - len(muets)} autres, pour memoire (gel / prose) ===")
    for nom, g, p in lignes:
        if (g, p) != (0, 0):
            print(f"  {g:4d} {p:4d}  {nom}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
