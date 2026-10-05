# Registre des alertes non bloquantes

Une ligne par alerte et par passage. **Aucune de ces alertes n'arrête un script** :
elles sont consignées parce qu'un contrôle dont l'échec n'alimente qu'un chiffre
ne se voit que si quelqu'un lit le chiffre.

Ce registre existe pour que l'accumulation soit visible dans `git log`, et pour
qu'une alerte ne puisse pas se perdre dans un manifeste que personne n'ouvre. Il
double le bandeau affiché en tête de chaque compte rendu : le bandeau rappelle,
le registre oblige.

Une alerte qui se répète à l'identique d'un passage à l'autre n'est pas pour
autant sans objet — c'est souvent l'inverse : elle décrit une limite stable, et
sa disparition serait l'événement.

**Le registre commence le 2026-09-30 et ne couvre pas les passages antérieurs.**
Les alertes des passages précédents sont dans leurs manifestes respectifs, sous
`data/*/MANIFESTE.json`, au champ `alertes` — c'est précisément parce qu'elles y
étaient seules que ce registre a été créé.

| date | étape | cible | objet | mesure | message |
|---|---|---|---|---|---|
| 2026-09-30 | 1 — préparation cible | `casp3` | `rmsd_autoamarrage` | 7.961 | RMSD de la pose classée 1 = 7.961 Å, au-delà du seuil de 2.0 Å. Le montage ne retrouve pas la pose cristalline dans ses conditions d'exécution. |
| 2026-09-30 | 1 — préparation cible | `casp3` | `marge_asymetrique` | 5.816 | Le centroïde ne coïncide pas avec le milieu de l'étendue : la marge effective descend à 5.816 Å sur une face, pour m = 6.5 Å. Conséquence attendue de la décision « centre = centroïde », consignée et non corrigée. |
| 2026-10-04 | 2 — préparation ligands | `esr1` | `echecs_engendrement` | 10 | 10 molécule(s) sans conformère. Elles sont consignées et comptent aux effectifs ; elles ne sont pas exclues (§5). |
| 2026-10-04 | 2 — préparation ligands | `esr1` | `molecules_non_optimisees` | 716 | 716 molécule(s) optimisée(s) sur 500 itérations sans atteindre la convergence, et 0 laissée(s) en géométrie ETKDG brute faute de paramètres de champ de force. Les deux cas ne se confondent pas : dans le premier la géométrie a été minimisée, dans le second non. Politique déclarée en configuration, non repli silencieux. |
