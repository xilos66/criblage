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

Deux natures d'épreuve, qu'il ne faut pas confondre : les **refus**, où un
défaut est fabriqué et le bon code retour attendu, et les **concordances**, où
une forme optimisée est confrontée à une forme naïve ou à une implémentation
extérieure.

Sortie : 0 si tous les contrôles se comportent comme prévu, 1 sinon. Un contrôle
qui ne refuse pas est un bug, pas un avertissement.
"""

from __future__ import annotations

import argparse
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


def eprouver_l_incertitude() -> list[bool]:
    """§6 : le jackknife exact et la convention d'accélération du BCa.

    Les deux contrôles ne portent pas sur la même chose, et confondre les deux
    serait croire la seconde vérifiée par la première :

    1. la forme exacte du jackknife contre le jackknife naïf — établit que les
       valeurs en laissant-un-de-côté sont justes ;
    2. les bornes BCa contre `scipy.stats.bootstrap(method="BCa")` — établit que
       la convention d'accélération retenue est la bonne.
    """
    import numpy as np
    from criblage.validation import incertitude as inc
    from criblage.validation.noyau import SCORE_ECHEC, auc_mann_whitney

    print("\n--- §6 : incertitude ---")
    resultats: list[bool] = []

    # 1. Jackknife exact contre naïf, sur des tirages variés.
    alea = np.random.default_rng(3)
    pire = 0.0
    n_essais = 150
    for _ in range(n_essais):
        na, nl = int(alea.integers(3, 30)), int(alea.integers(3, 70))
        if alea.random() < 0.5:
            # Beaucoup d'ex aequo : c'est là que les bords se trompent.
            a = alea.integers(0, 5, na).astype(float).tolist()
            l = alea.integers(0, 5, nl).astype(float).tolist()
        else:
            a = alea.normal(1, 1, na).tolist()
            l = alea.normal(0, 1, nl).tolist()
        # Des échecs d'amarrage, qui valent -inf et doivent rester au pire rang.
        if alea.random() < 0.3:
            a[0] = SCORE_ECHEC
        if alea.random() < 0.3:
            l[0] = SCORE_ECHEC
        try:
            releve = inc.verifier_jackknife_exact(a, l)
        except Echec as echec:
            print(f"  NON jackknife exact : refus au tirage — {echec}")
            resultats.append(False)
            break
        pire = max(pire, releve["ecart_max_actifs"], releve["ecart_max_leurres"])
    else:
        print(f"  OK  jackknife exact contre naïf, {n_essais} tirages variés")
        print(f"      écart maximal {pire:.3e} ; 30 % des tirages portent un "
              f"échec à -inf")
        resultats.append(pire == 0.0)

    # 2. Convention d'accélération du BCa, contre scipy.
    alea = np.random.default_rng(42)
    a = alea.normal(1.0, 1.0, 60)
    l = alea.normal(0.0, 1.0, 200)
    tirage = inc.bootstrap_stratifie(a.tolist(), l.tolist(), 4000, 0.95, 20261005)
    mien = inc.ic_bca(tirage, a.tolist(), l.tolist())

    def statistique(x, y, axis=-1):
        x = np.asarray(x)
        if x.ndim == 1:
            return auc_mann_whitney(x.tolist(), np.asarray(y).tolist())
        return np.array([auc_mann_whitney(x[k].tolist(), np.asarray(y)[k].tolist())
                         for k in range(x.shape[0])])

    try:
        from scipy.stats import bootstrap as boot_scipy
        reference = boot_scipy((a, l), statistique, n_resamples=4000, method="BCa",
                               confidence_level=0.95, random_state=20261005,
                               vectorized=False, paired=False)
        ecart_bas = abs(reference.confidence_interval.low - mien["ic_bas"])
        ecart_haut = abs(reference.confidence_interval.high - mien["ic_haut"])
        conforme = max(ecart_bas, ecart_haut) < 0.01
        print(f"  {'OK ' if conforme else 'NON'} convention d'accélération du BCa, "
              f"contre scipy.stats.bootstrap")
        print(f"      mien  [{mien['ic_bas']:.6f} ; {mien['ic_haut']:.6f}]")
        print(f"      scipy [{reference.confidence_interval.low:.6f} ; "
              f"{reference.confidence_interval.high:.6f}]")
        print(f"      écart basse {ecart_bas:.2e}, haute {ecart_haut:.2e} ; "
              f"l'écart résiduel vient de tirages bootstrap distincts")
        resultats.append(conforme)
    except ImportError:
        print("  NON scipy.stats.bootstrap indisponible : la convention "
              "d'accélération du BCa reste non vérifiée")
        resultats.append(False)

    # 3. La règle du §6 : la borne la plus basse sert au verdict.
    arbitrage = inc.arbitrer_bornes(tirage["percentile"], mien)
    attendu = min(tirage["percentile"]["ic_bas"], mien["ic_bas"])
    conforme = abs(arbitrage["borne_retenue"] - attendu) < 1e-12
    print(f"  {'OK ' if conforme else 'NON'} règle du §6 : la borne la plus basse "
          f"sert au verdict")
    print(f"      percentile {arbitrage['ic_bas_percentile']:.6f}, "
          f"BCa {arbitrage['ic_bas_bca']:.6f} -> retenue "
          f"{arbitrage['borne_retenue']:.6f} ({arbitrage['source']})")
    resultats.append(conforme)

    return resultats


def eprouver_les_metriques() -> list[bool]:
    """§3 : les métriques, confrontées à RDKit puis à elles-mêmes.

    Deux propriétés, et il faut les deux. Une seule aurait suffi à paraître
    juste :

    1. **concordance** avec `rdkit.ML.Scoring` sur des données SANS ex aequo —
       elle établit que les formules et les conventions de seuil sont les
       mêmes que celles sous lesquelles les valeurs publiées ont été calculées ;
    2. **indépendance à l'ordre** sur des données À ex aequo — RDKit ne l'a pas,
       tranchant par l'ordre de la liste, et c'est le seul point où nous nous
       écartons de lui délibérément.

    La première a payé : AUC et BEDROC concordaient à la précision machine, les
    EF non. Une convention de coupure non déclarée — prorata au lieu de `ceil` —
    produisait un écart silencieux avec les EF publiés.
    """
    import numpy as np
    from criblage.validation import metriques as met
    from criblage.validation.noyau import auc_mann_whitney

    print("\n--- §3 : métriques ---")
    resultats: list[bool] = []
    try:
        from rdkit.ML.Scoring.Scoring import (  # type: ignore
            CalcAUC, CalcBEDROC, CalcEnrichment)
    except ImportError:
        print("  NON rdkit.ML.Scoring indisponible : les formules des métriques "
              "restent non confrontées à une implémentation extérieure")
        return [False]

    alea = np.random.default_rng(99)
    a = alea.normal(1.2, 1.0, 80)
    l = alea.normal(0.0, 1.0, 1500)   # continus : aucun ex aequo
    listes = sorted([[s, 1] for s in a] + [[s, 0] for s in l], key=lambda x: -x[0])

    ecart = abs(auc_mann_whitney(a.tolist(), l.tolist()) - CalcAUC(listes, 1))
    resultats.append(ecart < 1e-12)
    print(f"  {'OK ' if ecart < 1e-12 else 'NON'} AUC contre rdkit.CalcAUC "
          f"— écart {ecart:.2e}")

    pire = 0.0
    for fraction in (0.005, 0.01, 0.05):
        mien = met.enrichissement(a.tolist(), l.tolist(), fraction)["ef"]
        pire = max(pire, abs(mien - CalcEnrichment(listes, 1, [fraction])[0]))
    resultats.append(pire < 1e-12)
    print(f"  {'OK ' if pire < 1e-12 else 'NON'} EF 0,5 / 1 / 5 % contre "
          f"rdkit.CalcEnrichment — écart maximal {pire:.2e}")
    print("      convention de coupure : ceil(fraction × n), comme RDKit")

    pire = 0.0
    for alpha in (20.0, 80.5):
        mien = met.bedroc(a.tolist(), l.tolist(), alpha)["bedroc"]
        pire = max(pire, abs(mien - CalcBEDROC(listes, 1, alpha)))
    resultats.append(pire < 1e-12)
    print(f"  {'OK ' if pire < 1e-12 else 'NON'} BEDROC α = 20 et 80,5 contre "
          f"rdkit.CalcBEDROC — écart maximal {pire:.2e}")

    # logAUC : pas d'implémentation de référence sous la main, mais ses deux
    # bornes sont analytiques, et le hasard doit valoir 0 par construction.
    parfait = met.logauc([10.0] * 40, np.linspace(0, 1, 2000).tolist())["logauc_pct"]
    inverse = met.logauc([-10.0] * 40, np.linspace(0, 1, 2000).tolist())["logauc_pct"]
    borne_haute, borne_basse = 100.0 - met.LOGAUC_HASARD_PCT, -met.LOGAUC_HASARD_PCT
    conforme = (abs(parfait - borne_haute) < 0.01
                and abs(inverse - borne_basse) < 0.01)
    resultats.append(conforme)
    print(f"  {'OK ' if conforme else 'NON'} logAUC aux deux bornes analytiques")
    print(f"      parfait {parfait:+.2f} % (attendu {borne_haute:+.2f}), "
          f"inverse {inverse:+.2f} % (attendu {borne_basse:+.2f})")

    # Indépendance à l'ordre, sur des données saturées d'ex aequo.
    a2 = np.random.default_rng(7).integers(0, 4, 60).astype(float).tolist()
    l2 = np.random.default_rng(8).integers(0, 4, 900).astype(float).tolist()
    empreintes = set()
    for essai in range(6):
        ap = list(np.random.default_rng(essai + 100).permutation(a2))
        lp = list(np.random.default_rng(essai).permutation(l2))
        empreintes.add((
            round(met.enrichissement(ap, lp, 0.01)["ef"], 12),
            round(met.bedroc(ap, lp, 20.0)["bedroc"], 12),
            round(met.logauc(ap, lp)["logauc_pct"], 12),
        ))
    conforme = len(empreintes) == 1
    resultats.append(conforme)
    print(f"  {'OK ' if conforme else 'NON'} EF, BEDROC et logAUC indépendants "
          f"de l'ordre sur données à ex aequo")
    print(f"      6 permutations -> {len(empreintes)} valeur(s) distincte(s)")

    return resultats


def eprouver_la_discipline() -> list[bool]:
    """§10.6 : le refus de passage non déclaré, et son impossibilité à s'auto-satisfaire.

    Épreuves légères — lectures de fichiers et manipulation d'un registre
    temporaire —, donc sans concurrence avec un amarrage en cours.

    Le cas décisif est le dernier : une déclaration **périmée par un changement
    de configuration** ne doit plus autoriser le passage. Sans cela, il
    suffirait de déclarer une fois pour autoriser toujours.
    """
    from criblage.validation import discipline as disc

    print("\n--- §10.6 : discipline et registre ---")
    resultats: list[bool] = []
    origine = disc.REGISTRE_JSON

    with tempfile.TemporaryDirectory(prefix="criblage-registre-") as temporaire:
        disc.REGISTRE_JSON = Path(temporaire) / "evaluations.json"
        empreintes = disc.empreintes_du_pipeline()

        # 1. Premier passage sur cible d'étalonnage : autorisé, non post-hoc.
        autorisation = disc.verifier("aces", "etalonnage", "verdict", empreintes)
        conforme = autorisation["autorise"] and not autorisation["post_hoc"]
        resultats.append(conforme)
        print(f"  {'OK ' if conforme else 'NON'} premier passage sur aces : "
              f"autorisé, non post-hoc (§10.3)")

        # On le consigne, comme le ferait 07_valider.py.
        disc.consigner_passage("aces", "etalonnage", "verdict", empreintes,
                               autorisation, "ECHEC", "resultats/essai", 1)

        # 2. Second passage, non déclaré : REFUS en code 7.
        resultats.append(eprouver(
            "second passage sur aces, non déclaré au registre",
            lambda: disc.verifier("aces", "etalonnage", "verdict", empreintes), 7))

        # 3. Second passage déclaré : autorisé, et POST HOC.
        disc.declarer_passage(
            "aces", "verdict",
            "épreuve du banc : vérifier que la déclaration autorise et marque "
            "post_hoc", empreintes)
        autorisation = disc.verifier("aces", "etalonnage", "verdict", empreintes)
        conforme = autorisation["autorise"] and autorisation["post_hoc"]
        resultats.append(conforme)
        print(f"  {'OK ' if conforme else 'NON'} second passage déclaré : "
              f"autorisé et POST HOC (§10.4)")

        # 4. La déclaration est CONSOMMÉE : elle ne sert pas deux fois.
        disc.consigner_passage("aces", "etalonnage", "verdict", empreintes,
                               autorisation, "ECHEC", "resultats/essai2", 1)
        resultats.append(eprouver(
            "la déclaration consommée ne sert pas une seconde fois",
            lambda: disc.verifier("aces", "etalonnage", "verdict", empreintes), 7))

        # 5. Cas décisif : déclaration PÉRIMÉE par un changement d'empreinte.
        disc.declarer_passage(
            "aces", "verdict",
            "épreuve du banc : déclaration qui sera périmée par un changement "
            "de configuration", empreintes)
        modifiees = {
            "globale": "0" * 64,
            "groupes": {g: dict(b) for g, b in empreintes["groupes"].items()},
            "perimetre": empreintes["perimetre"],
        }
        resultats.append(eprouver(
            "déclaration périmée par un changement de configuration",
            lambda: disc.verifier("aces", "etalonnage", "verdict", modifiees), 7))

        # 6. Cible de développement : jamais contrainte par le §10.6.
        resultats.append(attendre_succes(
            "cible de développement non contrainte par le §10.6 "
            "(le §10.1 lui réserve tout réglage)",
            lambda: disc.verifier("esr1", "developpement", "verdict", empreintes)))

    disc.REGISTRE_JSON = origine
    return resultats


def eprouver_le_verdict() -> list[bool]:
    """§7 : la règle de décision, et le refus d'écrire un verdict incomplet."""
    import json as _json
    from criblage.validation import verdict as vd

    print("\n--- §7 : règle de décision et schéma de sortie ---")
    resultats: list[bool] = []

    # La règle, aux quatre cas qui comptent.
    cas = [
        ("borne basse au-dessus de la référence", 0.84, 0.8100, 0.8067, True,
         False, vd.REUSSITE),
        ("AUC au-dessus mais borne basse en dessous — ÉCHEC (§7)", 0.82, 0.7900,
         0.8067, True, False, vd.ECHEC),
        ("référence non opposable", 0.99, 0.9800, 0.8067, False, False,
         vd.SANS_REFERENCE),
        ("franchie mais POST HOC — ÉCHEC (§10.5)", 0.84, 0.8100, 0.8067, True,
         True, vd.ECHEC),
    ]
    for nom, auc, borne, reference, opposable, post_hoc, attendu in cas:
        obtenu = vd.decider(auc, borne, reference, opposable, post_hoc)["verdict"]
        conforme = obtenu == attendu
        resultats.append(conforme)
        print(f"  {'OK ' if conforme else 'NON'} {nom} -> {obtenu}")

    # Le verdict global est une intersection-union.
    global_ok = (
        vd.verdict_global({"aces": {"verdict": vd.REUSSITE},
                           "casp3": {"verdict": vd.REUSSITE}})["verdict"]
        == vd.REUSSITE
        and vd.verdict_global({"aces": {"verdict": vd.REUSSITE},
                               "casp3": {"verdict": vd.ECHEC}})["verdict"]
        == vd.ECHEC)
    resultats.append(global_ok)
    print(f"  {'OK ' if global_ok else 'NON'} verdict global : RÉUSSITE si et "
          f"seulement si les deux cibles le sont")

    # Le schéma de sortie : un champ absent, puis un null non motivé.
    gel = _json.loads(
        (RACINE / "protocoles" / "07_validation.gel.json").read_text(
            encoding="utf-8"))
    complet = {c: 0 for c in gel["sorties"]["champs"]}

    resultats.append(attendre_succes(
        "schéma complet accepté",
        lambda: vd.valider_schema(dict(complet), gel)))

    ampute = dict(complet)
    ampute.pop("ecart_type_auc_reexecutions")
    resultats.append(eprouver(
        "champ obligatoire absent : refus sans rien écrire",
        lambda: vd.valider_schema(ampute, gel), 5))

    nul = dict(complet)
    nul["ecart_type_auc_reexecutions"] = None
    resultats.append(eprouver(
        "champ nul NON motivé : refus (indistinguable d'un calcul non abouti)",
        lambda: vd.valider_schema(nul, gel), 5))

    motive = dict(nul)
    motive["champs_nuls_motives"] = {
        "ecart_type_auc_reexecutions":
            "le diagnostic du §8 n'a pas été exécuté sur cette cible ; "
            "dispositif déclaré au journal le 2026-10-05"}
    resultats.append(attendre_succes(
        "champ nul MOTIVÉ : accepté",
        lambda: vd.valider_schema(motive, gel)))

    court = dict(nul)
    court["champs_nuls_motives"] = {"ecart_type_auc_reexecutions": "non mesuré"}
    resultats.append(eprouver(
        "motif trop court : refus (un motif de trois mots ne se conteste pas)",
        lambda: vd.valider_schema(court, gel), 5))

    return resultats


def analyser() -> argparse.Namespace:
    analyseur = argparse.ArgumentParser(
        description="Met les contrôles bloquants en échec délibérément.")
    analyseur.add_argument(
        "--leger", action="store_true",
        help="n'exécute que les épreuves à coût négligeable (§0, §10.6, §7) et "
             "omet celles qui calculent (§6 : 2 × 4 000 réplicats bootstrap et "
             "150 jackknifes naïfs ; §3 : RDKit sur 1 580 molécules). À "
             "employer quand un amarrage occupe les cœurs : des épreuves qui "
             "disputent le processeur à un calcul de production rallongent "
             "celui-ci sans rien vérifier de plus.")
    return analyseur.parse_args()


def principal() -> int:
    arguments = analyser()
    print("Épreuve des contrôles bloquants. Travaille sur des copies ; aucun "
          "fichier du dépôt n'est modifié.")
    if arguments.leger:
        print("Mode LÉGER : les épreuves du §6 et du §3 sont omises. Elles "
              "restent dues, et un passage complet est nécessaire avant de "
              "s'appuyer sur un résultat.")
    with tempfile.TemporaryDirectory(prefix="criblage-eprouve-") as temporaire:
        with Banc(Path(temporaire) / "protocoles") as banc:
            resultats = eprouver_le_paragraphe_0(banc)
    resultats += eprouver_la_discipline()
    resultats += eprouver_le_verdict()
    if not arguments.leger:
        resultats += eprouver_l_incertitude()
        resultats += eprouver_les_metriques()

    reussis = sum(resultats)
    print(f"\n{reussis}/{len(resultats)} contrôle(s) se sont comportés comme prévu")
    if reussis != len(resultats):
        print("\nÉCHEC : un contrôle qui ne refuse pas est un bug, non un "
              "avertissement. Il protège par convention et non par le code.",
              file=sys.stderr)
        return 1
    print("Tous les contrôles éprouvés se comportent comme prévu : les refus "
          "tombent avec le bon code, les concordances concordent.")
    if arguments.leger:
        print("RAPPEL : mode léger — le §6 et le §3 n'ont PAS été éprouvés.")
    return 0


if __name__ == "__main__":
    sys.exit(principal())
