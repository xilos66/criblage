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
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/pae_interaction@result | bornes basses en désaccord de 0.010804, au-delà du seuil de 0.01 : percentile 0.168067, BCa 0.178872. Borne retenue 0.168067, par percentile — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/plddt@result | bornes basses en désaccord de 0.020408, au-delà du seuil de 0.01 : percentile 0.415366, BCa 0.394958. Borne retenue 0.394958, par BCa — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/bsa_mean@classeur | bornes basses en désaccord de 0.011594, au-delà du seuil de 0.01 : percentile 0.460870, BCa 0.449275. Borne retenue 0.449275, par BCa — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/vdw_best@classeur | bornes basses en désaccord de 0.024638, au-delà du seuil de 0.01 : percentile 0.463768, BCa 0.439130. Borne retenue 0.439130, par BCa — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/vdw_mean@classeur | bornes basses en désaccord de 0.013043, au-delà du seuil de 0.01 : percentile 0.518841, BCa 0.505797. Borne retenue 0.505797, par BCa — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/total_best@classeur | bornes basses en désaccord de 0.011594, au-delà du seuil de 0.01 : percentile 0.244928, BCa 0.233333. Borne retenue 0.233333, par BCa — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/composite_score_best@classeur | bornes basses en désaccord de 0.013043, au-delà du seuil de 0.01 : percentile 0.323188, BCa 0.310145. Borne retenue 0.310145, par BCa — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/composite_score_mean@classeur | bornes basses en désaccord de 0.011594, au-delà du seuil de 0.01 : percentile 0.401449, BCa 0.389855. Borne retenue 0.389855, par BCa — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/bsa_best_par_residu@classeur | bornes basses en désaccord de 0.014493, au-delà du seuil de 0.01 : percentile 0.095652, BCa 0.110145. Borne retenue 0.095652, par percentile — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/bsa_mean_par_residu@classeur | bornes basses en désaccord de 0.015978, au-delà du seuil de 0.01 : percentile 0.089819, BCa 0.105797. Borne retenue 0.089819, par percentile — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/elec_best_par_residu@classeur | bornes basses en désaccord de 0.011630, au-delà du seuil de 0.01 : percentile 0.086920, BCa 0.098551. Borne retenue 0.086920, par percentile — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/elec_mean_par_residu@classeur | bornes basses en désaccord de 0.011594, au-delà du seuil de 0.01 : percentile 0.095652, BCa 0.107246. Borne retenue 0.095652, par percentile — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/vdw_best_par_residu@classeur | bornes basses en désaccord de 0.011594, au-delà du seuil de 0.01 : percentile 0.118841, BCa 0.130435. Borne retenue 0.118841, par percentile — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/vdw_mean_par_residu@classeur | bornes basses en désaccord de 0.011594, au-delà du seuil de 0.01 : percentile 0.133333, BCa 0.144928. Borne retenue 0.133333, par percentile — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/total_best_par_residu@classeur | bornes basses en désaccord de 0.011594, au-delà du seuil de 0.01 : percentile 0.079710, BCa 0.091304. Borne retenue 0.079710, par percentile — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/total_mean_par_residu@classeur | bornes basses en désaccord de 0.015942, au-delà du seuil de 0.01 : percentile 0.102899, BCa 0.118841. Borne retenue 0.102899, par percentile — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/composite_score_best_par_residu@classeur | bornes basses en désaccord de 0.015942, au-delà du seuil de 0.01 : percentile 0.063768, BCa 0.079710. Borne retenue 0.063768, par percentile — la plus basse, comme l'exige regle_desaccord. |
| 2026-12-01 | 08 — validation externe | `R1` | `desaccord_bornes_basses` | R1/composite_score_mean_par_residu@classeur | bornes basses en désaccord de 0.011594, au-delà du seuil de 0.01 : percentile 0.082609, BCa 0.094203. Borne retenue 0.082609, par percentile — la plus basse, comme l'exige regle_desaccord. |
