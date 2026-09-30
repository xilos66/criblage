# -*- coding: utf-8 -*-
"""Codes retour et hiérarchie d'échecs du pipeline.

La distinction structurante n'est pas « succès » contre « échec », mais
**« a conclu » contre « n'a pas pu conclure »**.

- Un script qui rend une conclusion sort en 0, y compris quand cette conclusion
  est négative : un verdict ECHEC, une référence déclassée, un jeu jugé biaisé
  sont des résultats. `CLAUDE.md` : « les verdicts négatifs sont des résultats
  et se consignent comme tels ».
- Un script qui ne peut pas conclure sort en code non nul, jamais 0.
  `CLAUDE.md` : « un échec silencieux est un bug ».

La table des codes fait foi dans `protocoles/07_validation.gel.json`, pas ici.
`verifier_accord_avec_le_gel()` compare les constantes de ce module à celles du
gel et échoue en cas de divergence : un code retour ne peut pas être redéfini
dans le code sans passer par le gel.
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

RACINE = Path(__file__).resolve().parents[2]
GEL = RACINE / "protocoles" / "07_validation.gel.json"

# Codes retour. Doivent correspondre à `codes_retour.codes` du gel.
CONCLU = 0
ERREUR_INATTENDUE = 1
CONFIGURATION = 2
DONNEE_INTROUVABLE = 3
INTEGRITE = 4
CONFORMITE = 5
GEL_PROVISOIRE = 6
DISCIPLINE = 7

NOMS: dict[int, str] = {
    CONCLU: "CONCLU",
    ERREUR_INATTENDUE: "ERREUR_INATTENDUE",
    CONFIGURATION: "CONFIGURATION",
    DONNEE_INTROUVABLE: "DONNEE_INTROUVABLE",
    INTEGRITE: "INTEGRITE",
    CONFORMITE: "CONFORMITE",
    GEL_PROVISOIRE: "GEL_PROVISOIRE",
    DISCIPLINE: "DISCIPLINE",
}

# Du moins au plus grave. Recopié du gel, vérifié au démarrage.
ORDRE_GRAVITE: tuple[int, ...] = (
    CONCLU, DONNEE_INTROUVABLE, CONFORMITE, INTEGRITE,
    CONFIGURATION, DISCIPLINE, GEL_PROVISOIRE, ERREUR_INATTENDUE,
)


# --------------------------------------------------------------------------
# Conclusions : ce qu'un script rend quand il a abouti
# --------------------------------------------------------------------------

@dataclass
class Conclusion:
    """Résultat d'un script qui a abouti. Sort toujours en 0.

    `favorable` dit si la conclusion va dans le sens espéré ; elle n'a aucun
    effet sur le code retour. C'est précisément le point : un verdict négatif
    est une conclusion, pas une panne.
    """

    verdict: str
    message: str
    favorable: bool | None = None
    details: dict[str, Any] = field(default_factory=dict)

    @property
    def code(self) -> int:
        return CONCLU

    def en_dict(self) -> dict[str, Any]:
        return {
            "conclu": True,
            "verdict": self.verdict,
            "favorable": self.favorable,
            "message": self.message,
            "code_retour": CONCLU,
            **({"details": self.details} if self.details else {}),
        }


# --------------------------------------------------------------------------
# Échecs : ce qu'un script lève quand il ne peut pas conclure
# --------------------------------------------------------------------------

class Echec(Exception):
    """Impossibilité de conclure. Porte son code retour."""

    code: int = ERREUR_INATTENDUE

    def __init__(self, message: str, *, remede: str | None = None,
                 details: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.remede = remede
        self.details = details or {}

    @property
    def nom(self) -> str:
        return NOMS.get(self.code, "INCONNU")

    def en_dict(self) -> dict[str, Any]:
        return {
            "conclu": False,
            "code_retour": self.code,
            "nom": self.nom,
            "message": self.message,
            **({"remede": self.remede} if self.remede else {}),
            **({"details": self.details} if self.details else {}),
        }

    def __str__(self) -> str:
        texte = f"[{self.nom}] {self.message}"
        if self.remede:
            texte += f"\n  → {self.remede}"
        return texte


class ErreurConfiguration(Echec):
    """Configuration ou gel absent, illisible, ou incohérent avec le protocole."""
    code = CONFIGURATION


class DonneeIntrouvable(Echec):
    """Jeu, structure ou fichier non localisable dans les sources déclarées."""
    code = DONNEE_INTROUVABLE


class ErreurIntegrite(Echec):
    """Donnée obtenue mais empreinte SHA-256 attendue non respectée."""
    code = INTEGRITE


class ErreurConformite(Echec):
    """Donnée acquise mais non conforme au protocole."""
    code = CONFORMITE


class GelProvisoire(Echec):
    """Opération interdite tant que le gel n'est pas au statut « gele »."""
    code = GEL_PROVISOIRE


class ErreurDiscipline(Echec):
    """Règle du §10 enfreinte : passage non consigné, config modifiée sans justification."""
    code = DISCIPLINE


# --------------------------------------------------------------------------
# Accord avec le gel
# --------------------------------------------------------------------------

def charger_gel() -> dict[str, Any]:
    if not GEL.is_file():
        raise ErreurConfiguration(
            f"gel absent : {GEL}",
            remede="le pipeline ne s'exécute pas sans protocoles/07_validation.gel.json",
        )
    try:
        return json.loads(GEL.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ErreurConfiguration(f"gel illisible : {e}") from e


def verifier_accord_avec_le_gel(gel: dict[str, Any] | None = None) -> None:
    """Refuse de continuer si le code et le gel divergent sur les codes retour."""
    gel = gel if gel is not None else charger_gel()
    bloc = gel.get("codes_retour", {})
    declares = bloc.get("codes")
    if not isinstance(declares, dict):
        raise ErreurConfiguration(
            "le gel ne déclare pas de table « codes_retour.codes »",
            remede="mettre le gel à jour ; la table des codes retour fait foi dans le gel",
        )

    attendus = {str(code): nom for code, nom in NOMS.items()}
    obtenus = {cle: valeur.get("nom") for cle, valeur in declares.items()}
    if attendus != obtenus:
        manquants = sorted(set(attendus) - set(obtenus))
        surnumeraires = sorted(set(obtenus) - set(attendus))
        divergents = sorted(
            c for c in set(attendus) & set(obtenus) if attendus[c] != obtenus[c]
        )
        raise ErreurConfiguration(
            "les codes retour du code et ceux du gel divergent : "
            f"absents du gel={manquants or '—'}, "
            f"absents du code={surnumeraires or '—'}, "
            f"noms divergents={divergents or '—'}",
            remede="un code retour se modifie dans le gel, jamais seulement dans le code",
        )

    ordre_gel = bloc.get("ordre_gravite")
    if ordre_gel is not None and tuple(int(c) for c in ordre_gel) != ORDRE_GRAVITE:
        raise ErreurConfiguration(
            f"ordre de gravité divergent : gel={ordre_gel}, code={list(ORDRE_GRAVITE)}",
            remede="aligner ORDRE_GRAVITE sur codes_retour.ordre_gravite du gel",
        )

    verifier_references(gel)


def verifier_references(gel: dict[str, Any] | None = None) -> None:
    """Refuse toute référence d'AUC hors de [0, 1].

    DUD-E publie des pourcentages (80,67) là où le gel raisonne en fractions
    (0,8067). Sans ce contrôle, une transcription oubliée produirait un seuil
    impossible à franchir et un ECHEC qui ressemblerait à un résultat.
    """
    gel = gel if gel is not None else charger_gel()
    bornes = gel.get("references_externes", {}).get("intervalle_admis", [0.0, 1.0])
    bas, haut = float(bornes[0]), float(bornes[1])

    for cible, bloc in gel.get("cibles", {}).items():
        valeur = bloc.get("reference_auc")
        if valeur is None:
            continue
        if not isinstance(valeur, (int, float)) or isinstance(valeur, bool):
            raise ErreurConfiguration(
                f"cible « {cible} » : reference_auc n'est pas un nombre "
                f"({valeur!r})"
            )
        if not (bas <= float(valeur) <= haut):
            raise ErreurConfiguration(
                f"cible « {cible} » : reference_auc = {valeur} hors de [{bas}, {haut}]",
                remede=(
                    "les références sont des fractions, pas des pourcentages : "
                    f"80,67 s'écrit 0.8067 (ici, {float(valeur) / 100:.4f} ?)"
                ),
                details={"cible": cible, "reference_auc": valeur},
            )


def exiger_gel_gele(gel: dict[str, Any], operation: str) -> None:
    """Interdit une opération réservée au gel définitif (§13 du protocole)."""
    statut = gel.get("statut")
    if statut != "gele":
        en_attente = gel.get("en_attente", [])
        raise GelProvisoire(
            f"{operation} : interdit tant que le gel est au statut « {statut} »",
            remede="lever les points en attente du §13, puis passer statut à « gele »",
            details={"en_attente": en_attente},
        )


# --------------------------------------------------------------------------
# Agrégation et point d'entrée
# --------------------------------------------------------------------------

def plus_grave(codes: list[int] | tuple[int, ...]) -> int:
    """Code le plus grave d'une série. Une exécution partielle ne sort jamais en 0."""
    if not codes:
        return CONCLU
    inconnus = [c for c in codes if c not in ORDRE_GRAVITE]
    if inconnus:
        return ERREUR_INATTENDUE
    return max(codes, key=ORDRE_GRAVITE.index)


def executer(principal: Callable[[], Conclusion]) -> int:
    """Enveloppe de point d'entrée. Aucune sortie en 0 sans conclusion explicite.

    Usage :
        if __name__ == "__main__":
            sys.exit(executer(principal))
    """
    try:
        resultat = principal()
    except Echec as echec:
        print(str(echec), file=sys.stderr)
        return echec.code
    except KeyboardInterrupt:
        print("[INTERROMPU] exécution interrompue avant conclusion", file=sys.stderr)
        return ERREUR_INATTENDUE
    except Exception as erreur:  # noqa: BLE001 - jamais d'échec silencieux
        print(
            f"[ERREUR_INATTENDUE] {erreur.__class__.__name__}: {erreur}\n"
            "  → l'état des résultats est indéterminé ; ne rien consigner de ce passage.",
            file=sys.stderr,
        )
        return ERREUR_INATTENDUE

    if not isinstance(resultat, Conclusion):
        print(
            "[ERREUR_INATTENDUE] le point d'entrée n'a pas rendu de Conclusion "
            f"(type obtenu : {type(resultat).__name__}). Sortie en 0 refusée.",
            file=sys.stderr,
        )
        return ERREUR_INATTENDUE

    # Bandeau de rappel AVANT le verdict : une alerte placée après la dernière
    # ligne se lit moins qu'une alerte placée avant elle. Le registre
    # journal/alertes.md est ce qui oblige ; ceci ne fait que rappeler.
    alertes = resultat.details.get("alertes_detaillees") if resultat.details else None
    if alertes:
        from criblage.alertes import bandeau

        for ligne in bandeau(alertes):
            print(ligne)

    print(f"\n[{resultat.verdict}] {resultat.message}")
    return resultat.code
