# -*- coding: utf-8 -*-
"""Pipeline de criblage virtuel de petites molécules.

Étapes, dans l'ordre du protocole (`CLAUDE.md`) :

1. `cible`     — préparation de la cible
2. `ligands`   — préparation des ligands
3. `filtrage`  — filtrage amont
4. `amarrage`  — amarrage (AutoDock Vina)
5. `rescoring` — rescoring
6. `consensus` — classement consensus
7. `validation`— validation sur jeux de référence

Deux modules transverses, écrits en premier parce que toutes les étapes en
dépendent : `provenance` (reproductibilité) et `erreurs` (codes retour).

L'étape 7 est gelée avant les six autres : voir `protocoles/07_validation.md`.
"""

__version__ = "0.1.0"
