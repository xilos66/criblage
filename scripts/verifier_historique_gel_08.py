#!/usr/bin/env python3
"""Vérifie la COMPLÉTUDE du gel 08 contre son propre historique git.

Motif, et il est le seul qui compte : la régression de l'étape H a montré que **ni
le validateur structurel ni l'empreinte ne protègent le gel contre une clause
effacée par l'auteur lui-même**. L'empreinte certifiait fidèlement un gel mutilé,
puisqu'elle était mise à jour dans le même commit — c'est même sa fonction. Et le
validateur ne vérifiait pas la présence de ce qu'il validait.

Geler un gel dont on n'a pas vérifié la complétude serait la pire décision de
toute la série : elle rendrait permanente une absence que rien ne signale.

Ce script parcourt l'historique de `protocoles/08_validation_externe.gel.json`,
version par version, et pour chaque transition liste les clés de premier niveau
**apparues** et **disparues**.

**Toute disparition est un refus**, sauf si une entrée de `journal/decisions.md`
à la date de ce commit en déclare le retrait. Code retour non nul au moindre
refus non justifié.

Séparé du point d'entrée : il ne lit que git et le journal, ne touche à aucune
donnée, et ne calcule aucune métrique. Il tourne gel en `redaction`.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

DEPOT = Path(__file__).resolve().parent.parent
GEL_RELATIF = "protocoles/08_validation_externe.gel.json"
JOURNAL_RELATIF = "journal/decisions.md"


def git(*arguments: str) -> str:
    resultat = subprocess.run(
        ("git", "-C", str(DEPOT)) + arguments,
        capture_output=True, text=True, check=False)
    if resultat.returncode != 0:
        raise SystemExit("git a échoué : %s" % resultat.stderr.strip())
    return resultat.stdout


def commits_du_gel() -> list[dict[str, str]]:
    """Commits touchant le gel, du PLUS ANCIEN au plus récent."""
    brut = git("log", "--format=%H%x1f%h%x1f%ad%x1f%s", "--date=short",
               "--", GEL_RELATIF)
    lignes = [l for l in brut.splitlines() if l.strip()]
    commits = []
    for ligne in reversed(lignes):
        plein, court, date, sujet = ligne.split("\x1f", 3)
        commits.append({"plein": plein, "court": court, "date": date, "sujet": sujet})
    return commits


def gel_au_commit(commit: str) -> dict:
    contenu = git("show", f"{commit}:{GEL_RELATIF}")
    return json.loads(contenu)


def journal_au_commit(commit: str) -> str:
    """Le journal TEL QU'IL ÉTAIT à ce commit — c'est lui qui doit justifier."""
    try:
        return git("show", f"{commit}:{JOURNAL_RELATIF}")
    except SystemExit:
        return ""


def empreinte_consignee_au_gel(journal_courant: str) -> str | None:
    """L'empreinte du gel telle que l'entrée de journal du GEL la consigne.

    Elle est lue du JOURNAL et non du gel : un artefact ne peut pas certifier sa
    propre empreinte. L'entrée du passage à « gele » est la seule pièce qui fixe
    la valeur de référence.
    """
    for section in re.split(r"^## ", journal_courant, flags=re.M):
        if "PASSAGE DU GEL 08" not in section.upper():
            continue
        trouvee = re.search(r"gel 08, version [0-9.]+\s+([0-9a-f]{64})", section)
        if trouvee:
            return trouvee.group(1)
    return None


def garde_d_immuabilite(gel_courant: dict, journal_courant: str,
                        empreinte_reelle: str) -> dict[str, str] | None:
    """APRÈS LE GEL, LE FICHIER DE GEL NE CHANGE PLUS.

    Si `statut` vaut « gele », l'empreinte du gel doit être IDENTIQUE à celle
    consignée dans l'entrée de journal du gel. **Toute différence est un refus,
    quelle qu'en soit la raison, y compris une coquille corrigée dans un motif.**

    Motif : un artefact gelé qu'on peut corriger légèrement n'est pas gelé. Une
    coquille se signale par une ENTRÉE DE JOURNAL, pas par une édition du
    fichier — sans quoi « gelé » ne désigne plus un état mais une intention, et
    chaque édition suivante se justifie d'être plus petite que la précédente.

    Une correction de bogue ne touche jamais au gel : elle touche au SCRIPT. Tout
    ce qui exigerait de modifier le gel est un amendement, donc interdit par
    `frontiere_du_gel`.
    """
    if gel_courant.get("statut") != "gele":
        return None
    consignee = empreinte_consignee_au_gel(journal_courant)
    if consignee is None:
        return {"motif": "aucune empreinte consignée dans l'entrée de journal du gel",
                "consignee": "(absente)", "reelle": empreinte_reelle}
    if consignee != empreinte_reelle:
        return {"motif": "le gel a été modifié après avoir été gelé",
                "consignee": consignee, "reelle": empreinte_reelle}
    return None


def regression_reparee(cle: str, gel_courant: dict, journal_courant: str) -> str | None:
    """La disparition a-t-elle été RÉPARÉE depuis, et la réparation est-elle dite ?

    Une disparition non déclarée à l'époque reste un défaut historique, mais elle
    ne doit pas refuser éternellement : l'historique est immuable, et un refus
    perpétuel ferait de ce script une alarme qu'on finirait par contourner.

    Trois cas sont donc distingués, et non deux : DÉCLARÉE à l'époque, RÉPARÉE
    depuis, ou REFUSÉE. Une réparation exige DEUX choses — la clé est de retour
    dans le gel courant, ET une entrée de journal la NOMME comme régression. La
    seconde condition est ce qui empêche une réparation silencieuse de valoir
    justification.
    """
    if cle not in gel_courant:
        return None
    mots = ("regression", "régression", "accident", "englouti", "disparu",
            "restaur", "par erreur")
    for section in re.split(r"^## ", journal_courant, flags=re.M):
        if cle not in section:
            continue
        bas = section.lower()
        if any(mot in bas for mot in mots):
            return section.splitlines()[0].strip()[:96]
    return None


def retrait_declare(journal: str, date: str, cle: str) -> str | None:
    """Une entrée de journal à la date du commit déclare-t-elle ce retrait ?

    On exige que la clé soit NOMMÉE dans une entrée portant la date du commit,
    et qu'un mot de retrait y figure. Déclarer un retrait sans nommer la clé ne
    compte pas : c'est ce qui a permis à la régression de l'étape H de passer.
    """
    sections = re.split(r"^## ", journal, flags=re.M)
    mots_de_retrait = ("retir", "supprim", "remplac", "renomm", "remplacé",
                       "sort de la liste", "cesse", "englouti", "disparu")
    for section in sections:
        if not section.startswith(date):
            continue
        if cle not in section:
            continue
        bas = section.lower()
        for mot in mots_de_retrait:
            if mot in bas:
                titre = section.splitlines()[0].strip()
                return titre[:96]
    return None


def main() -> int:
    commits = commits_du_gel()
    if not commits:
        print("aucun commit ne touche le gel", file=sys.stderr)
        return 1

    gel_courant = gel_au_commit("HEAD")
    journal_courant = journal_au_commit("HEAD")
    chemin_gel = DEPOT / GEL_RELATIF
    empreinte_reelle = hashlib.sha256(chemin_gel.read_bytes()).hexdigest()
    rupture = garde_d_immuabilite(gel_courant, journal_courant, empreinte_reelle)
    refus: list[dict[str, str]] = []
    reparees: list[dict[str, str]] = []
    transitions: list[dict] = []
    precedent: dict | None = None
    cles_precedentes: set[str] = set()

    for commit in commits:
        gel = gel_au_commit(commit["plein"])
        cles = set(gel)
        version = gel.get("version", "?")
        apparues = sorted(cles - cles_precedentes) if precedent else sorted(cles)
        disparues = sorted(cles_precedentes - cles)

        justifications: dict[str, str | None] = {}
        if disparues:
            journal = journal_au_commit(commit["plein"])
            for cle in disparues:
                justification = retrait_declare(journal, commit["date"], cle)
                if justification is None:
                    reparation = regression_reparee(cle, gel_courant, journal_courant)
                    if reparation is not None:
                        justifications[cle] = ("REGRESSION REPAREE", reparation)
                        reparees.append({
                            "commit": commit["court"], "date": commit["date"],
                            "version": version, "cle": cle, "reparation": reparation,
                        })
                    else:
                        justifications[cle] = None
                        refus.append({
                            "commit": commit["court"], "date": commit["date"],
                            "version": version, "cle": cle, "sujet": commit["sujet"],
                        })
                else:
                    justifications[cle] = ("DECLAREE", justification)

        transitions.append({
            "commit": commit["court"], "date": commit["date"], "version": version,
            "n_cles": len(cles), "apparues": apparues, "disparues": disparues,
            "justifications": justifications,
            "premier": precedent is None,
        })
        precedent, cles_precedentes = gel, cles

    # --- garde d'immuabilité ----------------------------------------------
    print("=" * 100)
    print("GARDE D'IMMUABILITÉ — statut « %s »" % gel_courant.get("statut"))
    print("=" * 100)
    if gel_courant.get("statut") != "gele":
        print("  gel non gelé : la garde ne s'applique pas encore")
    elif rupture is None:
        print("  empreinte du gel IDENTIQUE à celle consignée au journal du gel :")
        print("      %s" % empreinte_reelle)
        print("  le fichier de gel n'a pas changé depuis le gel")
    else:
        print("  *** RUPTURE D'IMMUABILITÉ ***  %s" % rupture["motif"])
        print("      consignée au journal : %s" % rupture["consignee"])
        print("      réelle               : %s" % rupture["reelle"])
        print("  Un artefact gelé qu'on peut corriger légèrement n'est pas gelé.")
        print("  Une coquille se signale par une entrée de journal, pas par une")
        print("  édition du fichier.")
    print()

    # --- tableau complet --------------------------------------------------
    print("=" * 100)
    print("HISTORIQUE DU GEL 08 — %d versions, de la première à la courante"
          % len(transitions))
    print("=" * 100)
    for t in transitions:
        marque = "  (premier commit)" if t["premier"] else ""
        print()
        print("%s  %s  version %-8s  %d clés de premier niveau%s"
              % (t["commit"], t["date"], t["version"], t["n_cles"], marque))
        if t["premier"]:
            print("    %d clés fondatrices : %s"
                  % (len(t["apparues"]), ", ".join(t["apparues"])))
            continue
        if t["apparues"]:
            print("    APPARUES  (%d) : %s" % (len(t["apparues"]), ", ".join(t["apparues"])))
        if t["disparues"]:
            for cle in t["disparues"]:
                j = t["justifications"][cle]
                if j is None:
                    print("    DISPARUE       : %s   *** NON JUSTIFIÉE ***" % cle)
                elif j[0] == "DECLAREE":
                    print("    DISPARUE       : %s" % cle)
                    print("        déclarée au journal du jour : %s" % j[1])
                else:
                    print("    DISPARUE       : %s   *** RÉGRESSION ***" % cle)
                    print("        non déclarée à l'époque ; RÉPARÉE depuis")
                    print("        réparation : %s" % j[1])
        if not t["apparues"] and not t["disparues"]:
            print("    aucune clé de premier niveau ajoutée ni retirée")

    # --- verdict ----------------------------------------------------------
    print()
    print("=" * 100)
    total_disparues = sum(len(t["disparues"]) for t in transitions)
    print("Disparitions de clés de premier niveau : %d — %d déclarées, "
          "%d régressions réparées, %d non justifiées"
          % (total_disparues, total_disparues - len(reparees) - len(refus),
             len(reparees), len(refus)))
    for r in reparees:
        print()
        print("  RÉGRESSION RÉPARÉE  %s  %s  v%s  clé « %s »"
              % (r["commit"], r["date"], r["version"], r["cle"]))
        print("      la clé est de retour dans le gel courant, et le journal la "
              "nomme comme régression")
        print("      %s" % r["reparation"])
    if rupture is not None:
        print()
        print("REFUS : rupture d'immuabilité du gel — %s" % rupture["motif"])
        print("  Toute différence est un refus, QUELLE QU'EN SOIT LA RAISON,")
        print("  y compris une coquille corrigée dans un motif.")
        return 1
    if refus:
        print()
        for r in refus:
            print("  REFUS  %s  %s  v%s  clé « %s »"
                  % (r["commit"], r["date"], r["version"], r["cle"]))
            print("         commit : %s" % r["sujet"])
        print()
        print("Une disparition non justifiée au journal est un refus. Le gel ne "
              "doit pas être gelé avant qu'elle soit expliquée ou réparée.")
        return 1
    if reparees:
        print()
        print("Aucune disparition non justifiée ne subsiste. Les régressions "
              "ci-dessus sont réparées et nommées au journal.")
    else:
        print("Toute disparition est déclarée au journal à la date de son "
              "commit, et la clé y est nommée.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
