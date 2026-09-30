# -*- coding: utf-8 -*-
"""Registre des alertes non bloquantes, et bandeau de rappel.

**Le problème que ce module résout.** Un contrôle dont l'échec bloque se voit :
le script s'arrête, en code non nul, avec son motif. Un contrôle dont l'échec
n'alimente qu'un chiffre ne se voit que si quelqu'un lit le chiffre. Le
2026-09-30 en a donné le cas : un critère de filtrage fautif a rejeté 56
molécules, le passage a conclu en code 0, et l'erreur n'a été trouvée qu'en
regardant un taux que rien n'obligeait à regarder.

**Deux dispositifs, et ils ne font pas la même chose.**

Le **bandeau** rappelle : il affiche les alertes en tête du compte rendu, avant
le verdict, de sorte qu'on ne puisse pas les manquer en lisant la dernière
ligne. Mais un bandeau se lit une fois, puis plus.

Le **registre** oblige : `journal/alertes.md` reçoit une ligne par alerte et par
passage, versionnée. L'accumulation devient visible dans `git log`, une alerte ne
peut plus se perdre dans un manifeste que personne n'ouvre, et la comparaison
d'un passage au précédent devient possible sans relire les manifestes.

Ce module n'écrit jamais dans le registre une alerte qu'il ne reçoit pas : c'est
à chaque étape de lui passer les siennes, et l'oubli se voit au registre, qui
serait vide là où un manifeste porte des alertes.
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Any, Sequence

RACINE = Path(__file__).resolve().parents[2]
REGISTRE = RACINE / "journal" / "alertes.md"

EN_TETE = """# Registre des alertes non bloquantes

Une ligne par alerte et par passage. **Aucune de ces alertes n'arrête un script** :
elles sont consignées parce qu'un contrôle dont l'échec n'alimente qu'un chiffre
ne se voit que si quelqu'un lit le chiffre.

Ce registre existe pour que l'accumulation soit visible dans `git log`, et pour
qu'une alerte ne puisse pas se perdre dans un manifeste que personne n'ouvre. Il
double le bandeau affiché en tête de chaque compte rendu : le bandeau rappelle,
le registre oblige.

Une alerte qui se répète à l'identique d'un passage à l'autre n'est pas pour
autant sans objet — c'est souvent l'inverse : elle décrit une limite stable, et
sa disparition serait l'événement.

| date | étape | cible | objet | mesure | message |
|---|---|---|---|---|---|
"""


def _echapper(texte: str) -> str:
    """Rend un texte sûr dans une cellule de tableau Markdown."""
    return str(texte).replace("|", "\\|").replace("\n", " ").strip()


def bandeau(alertes: Sequence[dict[str, Any]]) -> list[str]:
    """Lignes du bandeau de rappel, à afficher AVANT le verdict."""
    if not alertes:
        return []
    lignes = [
        "",
        "=" * 72,
        f"  {len(alertes)} ALERTE(S) NON BLOQUANTE(S) — aucune n'a arrêté ce passage",
        "=" * 72,
    ]
    for alerte in alertes:
        mesure = alerte.get("mesure")
        tete = f"  [{alerte.get('objet', 'sans objet')}]"
        if mesure is not None:
            tete += f" {mesure}"
        lignes.append(tete)
        message = str(alerte.get("message", "")).strip()
        if message:
            for morceau in _replier(message, 68):
                lignes.append(f"      {morceau}")
    lignes.extend([
        "  Consignées au registre journal/alertes.md.",
        "=" * 72,
    ])
    return lignes


def _replier(texte: str, largeur: int) -> list[str]:
    mots, lignes, courante = texte.split(), [], ""
    for mot in mots:
        if courante and len(courante) + 1 + len(mot) > largeur:
            lignes.append(courante)
            courante = mot
        else:
            courante = f"{courante} {mot}".strip()
    if courante:
        lignes.append(courante)
    return lignes


def consigner(etape: str, cible: str, alertes: Sequence[dict[str, Any]],
              registre: Path = REGISTRE) -> int:
    """Ajoute une ligne par alerte au registre. Rend le nombre de lignes ajoutées.

    N'échoue pas si le registre est inscriptible : une alerte est par définition
    non bloquante, et faire échouer un passage sur l'écriture de son registre
    d'alertes inverserait la hiérarchie. En revanche l'impossibilité d'écrire est
    signalée à l'appelant, qui la porte à son rapport.
    """
    if not alertes:
        return 0
    registre.parent.mkdir(parents=True, exist_ok=True)
    if not registre.is_file():
        registre.write_text(EN_TETE, encoding="utf-8")

    date = dt.date.today().isoformat()
    lignes = []
    for alerte in alertes:
        mesure = alerte.get("mesure")
        lignes.append(
            f"| {date} | {_echapper(etape)} | `{_echapper(cible)}` | "
            f"`{_echapper(alerte.get('objet', 'sans objet'))}` | "
            f"{'—' if mesure is None else _echapper(mesure)} | "
            f"{_echapper(alerte.get('message', ''))} |"
        )
    with registre.open("a", encoding="utf-8") as f:
        f.write("\n".join(lignes) + "\n")
    return len(lignes)
