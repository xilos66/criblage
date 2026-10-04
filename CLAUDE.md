# Projet criblage

## Objet
Pipeline réutilisable de criblage virtuel de petites molécules, automatisé et étalonné. L'objectif est l'outil lui-même, pas un candidat.

## Cibles d'étalonnage
- `aces` — acétylcholinestérase, PDB 1e66 — référence à battre : AUC 0,8067
- `casp3` — caspase-3, PDB 2cnk — référence à battre : AUC 0,7194

Actifs et leurres : DUD-E. Les deux références sont les AUC que DUD-E publie pour ces cibles, mesurées par les auteurs en DOCK 3.6 sur les jeux qu'ils distribuent — donc sur un jeu identifiable, ce qui est la condition d'opposabilité du §2 du protocole de validation.

Cible de développement, distincte et réservée au réglage des paramètres : `esr1`.

## Références historiques, non opposables
Un pipeline antérieur, distinct de ce projet, avait obtenu AUC 0,695 sur AChE et 0,490 sur la cruzaïne. Ces chiffres sont abandonnés comme critère : le jeu sur lequel ils ont été mesurés n'est pas identifiable, et la cruzaïne est absente des sources autorisées. Ils sont mentionnés au verdict à titre de repère, jamais opposés au résultat.

## Critère de réussite
Défini avant les calculs : le pipeline doit dépasser ces deux AUC, et l'écart doit être établi avec un intervalle de confiance, pas sur un tirage unique. La barre est franchie lorsque la borne inférieure de l'IC 95 % dépasse la référence, sur les deux cibles à la fois.

Consigné avant les calculs également : **l'échec est l'issue la plus probable.** Franchir ces barres demande une AUC ponctuelle de l'ordre de 0,83 et 0,76, quand un pipeline fondé sur Vina se situe habituellement autour de 0,55-0,60 sur DUD-E. Le critère est délibérément exigeant ; un verdict négatif documenté est un résultat livrable du projet.

## Étapes
1. Préparation de la cible
2. Préparation des ligands
3. Filtrage amont
4. Amarrage (AutoDock Vina)
5. Rescoring
6. Classement consensus
7. Validation sur jeux de référence

## Reprise de travail

`REPRISE.md` porte l'état du projet, les décisions arrêtées, les contrôles et la discipline de travail attendue. **À lire entièrement avant d'agir.** Il est tenu à jour dans le dépôt, et non dans une sortie de terminal : une synthèse qui vit hors du dépôt a la même fragilité que les chiffres d'un bac à sable.

## Règles de travail
- Tout résultat chiffré doit être reproductible : graine consignée, empreinte SHA-256 du script et de la configuration, fichier de provenance.
- Un échec silencieux est un bug : tout script qui ne peut pas conclure sort en code retour non nul, jamais 0.
- Les verdicts négatifs sont des résultats et se consignent comme tels.
- Aucune donnée ni aucun fichier d'un autre projet n'entre ici.
- Travail en français.
