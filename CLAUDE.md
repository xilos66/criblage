# Projet criblage

## Objet
Pipeline réutilisable de criblage virtuel de petites molécules, automatisé et étalonné. L'objectif est l'outil lui-même, pas un candidat.

## Cibles d'étalonnage
- AChE (acétylcholinestérase) — référence à battre : AUC 0,695
- Cruzaïne — référence à battre : AUC 0,490 (niveau du hasard)
Actifs et leurres : DUD-E, LIT-PCBA. Ces chiffres viennent d'un pipeline antérieur, distinct de ce projet.

## Critère de réussite
Défini avant les calculs : le pipeline doit dépasser ces deux AUC, et l'écart doit être établi avec un intervalle de confiance, pas sur un tirage unique.

## Étapes
1. Préparation de la cible
2. Préparation des ligands
3. Filtrage amont
4. Amarrage (AutoDock Vina)
5. Rescoring
6. Classement consensus
7. Validation sur jeux de référence

## Règles de travail
- Tout résultat chiffré doit être reproductible : graine consignée, empreinte SHA-256 du script et de la configuration, fichier de provenance.
- Un échec silencieux est un bug : tout script qui ne peut pas conclure sort en code retour non nul, jamais 0.
- Les verdicts négatifs sont des résultats et se consignent comme tels.
- Aucune donnée ni aucun fichier d'un autre projet n'entre ici.
- Travail en français.
