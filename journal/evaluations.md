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
