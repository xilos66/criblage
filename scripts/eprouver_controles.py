#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Met les contrôles bloquants en échec délibérément. Sans numéro : pas une étape.

**Motif.** *Un essai qui ne peut pas échouer ne valide rien* (§12 de
`REPRISE.md`), et cela vaut d'abord des contrôles eux-mêmes : un refus qu'on n'a
jamais vu refuser n'est pas vérifié. Le dépôt compte 267 refus bloquants, dont
la plupart n'ont jamais été déclenchés — ils protègent par convention.

Ce script fabrique les défauts et vérifie que le refus tombe, **avec le bon code
retour**. Il travaille sur des **copies** sous le bac de session ; aucun fichier
du dépôt n'est modifié.

Il a payé dès son premier passage : le chemin de refus du §0.4 levait un
`ValueError` au lieu de son `ErreurIntegrite`, ce qui aurait rendu un code 1
`ERREUR_INATTENDUE` au lieu d'un code 4 `INTEGRITE`. Le chemin de refus est
toujours le moins éprouvé, et c'est là que les défauts s'installent.

Sortie : 0 si tous les contrôles ont refusé comme prévu, 1 sinon. Un contrôle
qui n'a pas refusé est un bug, pas un avertissement.
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any, Callable

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.erreurs import Echec  # noqa: E402
from criblage.validation import gel as mod_gel  # noqa: E402

PROTOCOLES = RACINE / "protocoles"
FICHIERS = ("07_validation.md", "07_validation.gel.json", "07_validation.sha256")


class Banc:
    """Copie des fichiers de protocole, redirigée, et jetée après usage."""

    def __init__(self, dossier: Path) -> None:
        self.dossier = dossier
        self._origines = (mod_gel.DOCUMENT, mod_gel.GEL, mod_gel.EMPREINTE_DOCUMENT)

    def __enter__(self) -> "Banc":
        self.reinitialiser()
        return self

    def __exit__(self, *_: Any) -> None:
        mod_gel.DOCUMENT, mod_gel.GEL, mod_gel.EMPREINTE_DOCUMENT = self._origines

    def reinitialiser(self) -> None:
        if self.dossier.exists():
            shutil.rmtree(self.dossier)
        self.dossier.mkdir(parents=True)
        for nom in FICHIERS:
            shutil.copy2(PROTOCOLES / nom, self.dossier / nom)
        mod_gel.DOCUMENT = self.dossier / "07_validation.md"
        mod_gel.GEL = self.dossier / "07_validation.gel.json"
        mod_gel.EMPREINTE_DOCUMENT = self.dossier / "07_validation.sha256"

    # -- utilitaires de sabotage ------------------------------------------
    def reempreinter_document(self) -> None:
        mod_gel.EMPREINTE_DOCUMENT.write_text(
            f"{mod_gel.empreinte(mod_gel.DOCUMENT)}  protocoles/07_validation.md\n",
            encoding="utf-8")

    def ecrire_gel(self, gel: dict[str, Any]) -> None:
        mod_gel.GEL.write_text(json.dumps(gel, ensure_ascii=False, indent=2),
                               encoding="utf-8")

    def lire_gel(self) -> dict[str, Any]:
        return json.loads(mod_gel.GEL.read_text(encoding="utf-8"))

    def reinscrire_empreinte_du_gel(self) -> None:
        t = mod_gel.DOCUMENT.read_text(encoding="utf-8")
        import re
        t = re.sub(r"\| Gel — SHA-256 \| `[0-9a-f]+` \|",
                   f"| Gel — SHA-256 | `{mod_gel.empreinte(mod_gel.GEL)}` |", t)
        mod_gel.DOCUMENT.write_text(t, encoding="utf-8")
        self.reempreinter_document()


def eprouver(nom: str, acte: Callable[[], Any], code_attendu: int) -> bool:
    """Exécute `acte`, qui doit refuser avec `code_attendu`."""
    try:
        acte()
    except Echec as echec:
        conforme = echec.code == code_attendu
        marque = "OK " if conforme else "NON"
        print(f"  {marque} {nom}")
        print(f"      code {echec.code}, attendu {code_attendu} — "
              f"{str(echec).splitlines()[0][:95]}")
        return conforme
    print(f"  NON {nom}")
    print("      AUCUN REFUS : le contrôle est décoratif")
    return False


def attendre_succes(nom: str, acte: Callable[[], Any]) -> bool:
    """Exécute `acte`, qui doit PASSER. Un refus de trop est aussi un défaut."""
    try:
        acte()
    except Echec as echec:
        print(f"  NON {nom}")
        print(f"      refusé à tort, code {echec.code} — {str(echec).splitlines()[0][:80]}")
        return False
    print(f"  OK  {nom}")
    return True


def eprouver_le_paragraphe_0(banc: Banc) -> list[bool]:
    print("\n--- §0 du protocole : les contrôles d'empreinte et de statut ---")
    resultats: list[bool] = []

    def cas(saboter: Callable[[], None]) -> Callable[[], Any]:
        def acte() -> Any:
            banc.reinitialiser()
            saboter()
            return mod_gel.charger_gel_verifie()
        return acte

    def gel_modifie() -> None:
        g = banc.lire_gel()
        g["commentaire_statut"] = g["commentaire_statut"] + " "
        banc.ecrire_gel(g)

    resultats.append(eprouver(
        "§0.1 — gel modifié, empreinte inscrite au document périmée",
        cas(gel_modifie), 4))

    def document_modifie() -> None:
        p = mod_gel.DOCUMENT
        p.write_text(p.read_text(encoding="utf-8") + "\nune virgule de trop\n",
                     encoding="utf-8")

    resultats.append(eprouver(
        "§0.4 — document modifié sans mise à jour de 07_validation.sha256",
        cas(document_modifie), 4))

    def document_dit_provisoire() -> None:
        p = mod_gel.DOCUMENT
        p.write_text(p.read_text(encoding="utf-8").replace(
            "| Statut | **gelé** le 2026-09-25 |",
            "| Statut | **provisoire** — voir §13 |"), encoding="utf-8")
        banc.reempreinter_document()

    resultats.append(eprouver(
        "§0.5 — document « provisoire » alors que le gel est « gele » "
        "(le défaut réel du §13, 2026-09-25 au 2026-10-04)",
        cas(document_dit_provisoire), 5))

    def version_divergente() -> None:
        g = banc.lire_gel()
        g["version"] = str(g["version"]) + "9"
        banc.ecrire_gel(g)
        banc.reinscrire_empreinte_du_gel()

    resultats.append(eprouver(
        "§0.5 — version du gel divergente entre le document et le gel",
        cas(version_divergente), 5))

    # §0.2, qui prend le rôle de la cible et non le seul gel.
    banc.reinitialiser()
    gel_provisoire = banc.lire_gel()
    gel_provisoire["statut"] = "provisoire"

    resultats.append(eprouver(
        "§0.2 — cible d'étalonnage avec un gel provisoire",
        lambda: mod_gel.exiger_statut_gele(gel_provisoire, "aces", "etalonnage"), 6))

    resultats.append(attendre_succes(
        "§0.2 — cible de DÉVELOPPEMENT admise malgré le gel provisoire "
        "(l'interdire rendrait le gel inatteignable)",
        lambda: mod_gel.exiger_statut_gele(gel_provisoire, "esr1", "developpement")))

    return resultats


def principal() -> int:
    print("Épreuve des contrôles bloquants. Travaille sur des copies ; aucun "
          "fichier du dépôt n'est modifié.")
    with tempfile.TemporaryDirectory(prefix="criblage-eprouve-") as temporaire:
        with Banc(Path(temporaire) / "protocoles") as banc:
            resultats = eprouver_le_paragraphe_0(banc)

    reussis = sum(resultats)
    print(f"\n{reussis}/{len(resultats)} contrôle(s) ont refusé comme prévu")
    if reussis != len(resultats):
        print("\nÉCHEC : un contrôle qui ne refuse pas est un bug, non un "
              "avertissement. Il protège par convention et non par le code.",
              file=sys.stderr)
        return 1
    print("Tous les contrôles éprouvés refusent, avec le code retour attendu.")
    return 0


if __name__ == "__main__":
    sys.exit(principal())
