# Registre des passages sur cibles d'étalonnage

Exigé par le §10 de `protocoles/07_validation.md` : une ligne y est portée par exécution sur `aces` ou `casp3`, au moment du passage.

**Portée élargie le 2026-09-29.** Le registre reçoit désormais une ligne pour **toute** exécution touchant `aces` ou `casp3`, y compris celles qui ne sont pas des passages d'évaluation au sens du §10 — les préparations de cible, notamment. L'interprétation du 2026-09-28 établit qu'une préparation n'est pas un passage, l'étape 1 ne produisant aucun verdict ; elle n'en devient pas pour autant sans trace. Le motif de chaque ligne dit ce qu'elle est, et la colonne `post_hoc` reste réservée à ce que le gel lui destine.

Ce que cet élargissement sert : le jour où un passage d'évaluation y sera consigné, on verra qu'il s'inscrit dans une suite dont rien n'a été omis. Un registre qui ne garderait que les passages producteurs de verdict ne dirait rien de ce qui les a précédés.

Les empreintes sont tronquées à 16 caractères hexadécimaux pour la lisibilité. Les valeurs complètes sont dans le bloc `provenance` du manifeste de chaque cible, à `data/cible/<cible>/MANIFESTE.json`.

| date | cible | SHA-256 config | SHA-256 code | SHA-256 gel | motif | post_hoc |
|---|---|---|---|---|---|---|
| 2026-09-29 | `aces` | `3aa8046786aae926` | `f35c3fe9db630039` | `3b8f94a989d9f1a5` | préparation, non passage d'évaluation — étape 1 à m = 6.5 Å réglée | false |
| 2026-09-29 | `casp3` | `3aa8046786aae926` | `f35c3fe9db630039` | `3b8f94a989d9f1a5` | préparation, non passage d'évaluation — étape 1 à m = 6.5 Å réglée | false |

| 2026-09-30 | `aces` | `d0207458d8021d63` | `30c487c58e61b565` | `3b8f94a989d9f1a5` | comptage de motifs, non passage d'évaluation — enrichissement en warhead 0.428 | false |
| 2026-09-30 | `casp3` | `d0207458d8021d63` | `30c487c58e61b565` | `3b8f94a989d9f1a5` | comptage de motifs, non passage d'évaluation — enrichissement en warhead 6.523 | false |
### Détail des lignes du 2026-09-29

Première inscription au registre. Les deux lignes consignent la préparation des cibles d'étalonnage à `m` = 6,5 Å, valeur réglée le même jour sur la seule cible de développement.

| cible | commit | RMSD d'auto-amarrage | ce que la ligne n'est pas |
|---|---|---|---|
| `aces` | `792f904e732c` | 0.459 Å | aucune AUC, aucun classement, aucun verdict |
| `casp3` | `792f904e732c` | 7.961 Å | aucune AUC, aucun classement, aucun verdict |

Ces deux préparations ne consomment pas le passage d'évaluation unique que le gel prévoit par cible (`n_passages_prevus: 1`) : elles ne produisent aucune métrique. Le RMSD d'auto-amarrage y figure parce qu'il est la seule mesure que ces passages produisent, et qu'il est un diagnostic de montage — non bloquant, jamais opposable.

`casp3` y présente un RMSD de 7,961 Å, au-delà du seuil d'alerte de 2 Å. La cause est établie depuis le 2026-09-27 et n'est pas un défaut du montage : le ligand co-cristallisé de 2CNK est lié de façon covalente à la cystéine catalytique, et Vina amarre en non covalent.


### Détail des lignes du 2026-09-30

Comptage de motifs électrophiles, par `scripts/compter_motifs.py`. **Aucune AUC, aucun classement, aucun amarrage** : le comptage est chimique et antérieur à tout amarrage.

Ces lignes figurent au registre au titre de sa portée élargie du 2026-09-29 : il garde trace de **toute** exécution touchant `aces` ou `casp3`, non des seuls passages producteurs de verdict. Elles ne consomment pas le passage d'évaluation unique que le gel prévoit par cible.

`esr1` n'y figure pas, étant la cible de développement et non une cible d'étalonnage — mais son comptage a bien été fait, et c'est lui qui donne le point de comparaison décisif.

## 2026-12-01 — étape 8, validation externe, tour R1 — passage déclaré

| | |
|---|---|
| étape | **08** — validation externe, hors étalonnage |
| tour | **R1** et R1 seul ; R2 fera l'objet d'une déclaration distincte |
| gel | `protocoles/08_validation_externe.gel.json` **version 0.15.0**, statut `gele` |
| empreinte du gel | `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` |
| empreinte du protocole | `739287bde15e61387cb308f1018b22a324d1c8591dd90bd46a41556fb5d898fe` |
| graine | **20261129**, seule valeur admise au gel |
| nature | verdict |
| déclaré par | `scripts/declarer_evaluation.py`, l'outil séparé — le script de validation ne s'autorise pas lui-même |

**Motif du passage.** Premier lancement du corps de l'évaluation de l'étape 8, qui **n'a jamais
tourné**. Le gel est gelé depuis le 2026-12-01 par décision de Djamal Lasri, ses six points sont
levés avec `post_hoc: false`, et sa complétude est établie contre son historique. Ce qui est
vérifiable sans calculer l'est : quatorze effectifs reproduits exactement, 26 colonnes de R1
résolues et orientées, 62 champs de sortie, cinq vérificateurs verts. **Tout ce qui dépend d'une
AUC reste non éprouvé**, et ce passage est précisément ce qui l'éprouvera.

**R1 est déclaré SOUS-PUISSANT** par le gel : 8 liants, AUC minimale détectable 0,677, espérance
de 1,30 franchissement fortuit. **Aucune de ses colonnes ne recevra de verdict** — régime
`SANS_VERDICT` — et le passage ne peut donc pas produire de SEPARATION_ETABLIE sur ce tour. Il est
lancé **pour complétude**, et pour éprouver le corps sur le tour le moins exposé.

**Ce qui pourra être contesté plus tard.** Que R1 ait été lancé avant R2 alors qu'il ne rend aucun
verdict : le motif est qu'un premier lancement doit échouer là où l'échec coûte le moins, et R1 ne
porte aucune conclusion. Si l'ordre inverse était jugé préférable, la contestation portera sur ce
choix-là, inscrit ici avant le lancement.

## 2026-12-01 — étape 08, tour R1 — passage déclaré (verdict)

| | |
|---|---|
| étape | **08** — validation externe, hors étalonnage |
| tour visé | **R1**, au singulier |
| gel | version **0.15.0**, statut `gele` |
| empreinte du gel | `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` |
| empreinte du protocole | `739287bde15e61387cb308f1018b22a324d1c8591dd90bd46a41556fb5d898fe` |
| graine | **20261129** |
| déclaré par | `scripts/declarer_evaluation_08.py`, outil séparé |

**Motif.** Premier lancement du protocole 08, sur R1, le tour sous-puissant, lance en PREMIER a dessein pour qu un echec eventuel soit traite avant que les chiffres de R2 soient vus.
