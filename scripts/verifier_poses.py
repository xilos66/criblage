#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérifie l'intégrité des fichiers de poses. Sans numéro : pas une étape.

**Pourquoi ce script existe.** Vina écrit sa sortie **directement** dans
`poses/<nom>.pdbqt`, sans fichier temporaire ni renommage atomique. Un processus
interrompu — arrêt demandé, coupure de courant, machine éteinte — laisse donc un
fichier **tronqué**. Et l'étape 4 étant reprenable, elle compte les fichiers
présents comme « déjà amarrés » : un fichier tronqué serait repris comme valide
et fournirait un score faux au reste du pipeline, sans que rien ne le signale.

C'est la forme exacte de l'échec silencieux que le §2 de `REPRISE.md` qualifie
de bug. Ce script le rend visible, et `--retirer` le rend réparable : un fichier
retiré sera simplement réamarré à la reprise.

Quatre contrôles par fichier, du moins au plus spécifique :

1. fichier non vide ;
2. autant de `MODEL` que de `ENDMDL` ;
3. la dernière ligne significative est `ENDMDL` — c'est elle qui manque quand
   l'écriture est coupée ;
4. au moins un `REMARK VINA RESULT` dont l'affinité se lit comme un nombre.

Sortie : 0 si tous les fichiers sont intègres **ou** si les fichiers douteux ont
été retirés sur demande ; non nul si des fichiers douteux subsistent — un état
douteux laissé en place n'est pas une conclusion.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))

from criblage.erreurs import Conclusion, ErreurConformite, executer  # noqa: E402


def examiner(chemin: Path) -> dict[str, Any]:
    """Rend les motifs de doute. Liste vide = fichier intègre."""
    motifs: list[str] = []
    try:
        texte = chemin.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return {"motifs": [f"illisible : {e}"], "n_modeles": 0,
                "affinite_du_premier_modele": None}

    if not texte.strip():
        return {"motifs": ["fichier vide"], "n_modeles": 0,
                "affinite_du_premier_modele": None}

    lignes = [l.rstrip() for l in texte.splitlines()]
    n_model = sum(1 for l in lignes if l.startswith("MODEL"))
    n_endmdl = sum(1 for l in lignes if l.startswith("ENDMDL"))
    if n_model != n_endmdl:
        motifs.append(f"{n_model} MODEL pour {n_endmdl} ENDMDL")

    significatives = [l for l in lignes if l.strip()]
    if not significatives or not significatives[-1].startswith("ENDMDL"):
        derniere = significatives[-1][:40] if significatives else "(aucune)"
        motifs.append(f"ne se termine pas par ENDMDL mais par « {derniere} »")

    affinites: list[float] = []
    for ligne in lignes:
        if ligne.startswith("REMARK VINA RESULT"):
            champs = ligne.split()
            try:
                affinites.append(float(champs[3]))
            except (IndexError, ValueError):
                motifs.append(f"affinité illisible : « {ligne[:50]} »")
    if not affinites:
        motifs.append("aucun REMARK VINA RESULT lisible")

    return {"motifs": motifs, "n_modeles": n_model,
            "affinite_du_premier_modele": affinites[0] if affinites else None}


def analyser() -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description=(
            "Vérifie l'intégrité des poses d'un dossier de travail. Porte sur "
            "CE QUI est vérifié, jamais sur la manière."))
    analyseur.add_argument("--poses", required=True, metavar="DOSSIER",
                           help="dossier contenant les *.pdbqt de poses")
    analyseur.add_argument("--retirer", action="store_true",
                           help="retire les fichiers douteux. Ils seront "
                                "réamarrés à la reprise, l'étape 4 étant "
                                "reprenable. Sans cette option, rien n'est "
                                "modifié et le script sort en code non nul si "
                                "des doutes subsistent.")
    analyseur.add_argument("--aussi", nargs="*", default=[], metavar="FICHIER",
                           help="fichiers à traiter comme douteux quoi qu'il "
                                "arrive — typiquement ceux qui étaient en cours "
                                "d'écriture à l'arrêt, dont la troncature peut "
                                "tomber sur une frontière de modèle et passer "
                                "les quatre contrôles")
    return analyseur.parse_args()


def principal() -> Conclusion:
    arguments = analyser()
    dossier = Path(arguments.poses)
    if not dossier.is_dir():
        raise ErreurConformite(f"dossier de poses introuvable : {dossier}")

    fichiers = sorted(dossier.glob("*.pdbqt"))
    forces = {Path(f).name for f in arguments.aussi}

    douteux: list[dict[str, Any]] = []
    intacts = 0
    for chemin in fichiers:
        releve = examiner(chemin)
        motifs = list(releve["motifs"])
        if chemin.name in forces:
            motifs.append("était en cours d'écriture à l'arrêt (déclaré)")
        if motifs:
            douteux.append({"fichier": chemin.name, "motifs": motifs,
                            "n_modeles": releve["n_modeles"],
                            "octets": chemin.stat().st_size})
        else:
            intacts += 1

    print(f"{len(fichiers)} fichier(s) de poses examiné(s)")
    print(f"  intègres : {intacts}")
    print(f"  douteux  : {len(douteux)}")
    for bloc in douteux[:40]:
        print(f"    {bloc['fichier']:28s} {bloc['octets']:>9d} o  "
              f"{bloc['n_modeles']} modèle(s) — {'; '.join(bloc['motifs'])}")
    if len(douteux) > 40:
        print(f"    … et {len(douteux) - 40} autre(s)")

    n_retires = 0
    if arguments.retirer:
        for bloc in douteux:
            (dossier / bloc["fichier"]).unlink()
            n_retires += 1
        print(f"\n{n_retires} fichier(s) retiré(s). Ils seront réamarrés à la "
              f"reprise ; l'étape 4 compte les fichiers présents et ne "
              f"réamarre que les absents.")

    restants = len(douteux) - n_retires
    if restants:
        raise ErreurConformite(
            f"{restants} fichier(s) de poses douteux laissés en place",
            remede=(
                "un fichier tronqué serait repris comme valide par l'étape 4, "
                "qui compte les fichiers présents, et fournirait un score faux "
                "sans que rien ne le signale. Relancer avec --retirer."),
            details={"exemples": [b["fichier"] for b in douteux[:5]]})

    return Conclusion(
        verdict="POSES_VERIFIEES",
        message=(f"{intacts} pose(s) intègre(s) sur {len(fichiers)} examinée(s)"
                 + (f", {n_retires} retirée(s)" if n_retires else "")),
        favorable=True,
        details={"n_examinees": len(fichiers), "n_integres": intacts,
                 "n_douteux": len(douteux), "n_retires": n_retires,
                 "douteux": douteux[:50]},
    )


if __name__ == "__main__":
    sys.exit(executer(principal))
