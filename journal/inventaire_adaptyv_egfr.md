# Inventaire du jeu externe Adaptyv Bio EGFR — tours 1 et 2

| | |
|---|---|
| Date | 2026-11-29 |
| Objet | inventaire descriptif, en lecture seule, du jeu acquis sous `data/reference/adaptyv_egfr/` |
| Protocole concerné | `protocoles/08_validation_externe.md` v0.1.0, statut **rédaction**, cinq points en attente |
| Nature | **aucun calcul de performance.** Aucune AUC, aucune métrique de séparation, aucun verdict. Aucun point de `en_attente` n'est tranché ici |

## Sources épinglées

| tour | dépôt | commit épinglé | vérifié ici |
|---|---|---|---|
| R1 | `https://github.com/adaptyvbio/egfr_competition_1.git` | `71e0d5a0bb2760dba7d98d1dbd830288ba952b9d` | oui, `HEAD` du clone, arbre de travail propre |
| R2 | `https://github.com/adaptyvbio/egfr_competition_2.git` | `7076113f1a68873ff9ebdbef5a7369b90f4d920f` | oui, `HEAD` du clone, arbre de travail propre |

Les deux clones sont **superficiels** (`.git/shallow` présent) : l'historique complet n'est pas disponible localement, seul le commit épinglé l'est. Le §9.2 n'exige que l'empreinte de commit ; la remarque est consignée pour que le manifeste ne prétende pas disposer de l'historique.

### Empreintes SHA-256 des fichiers inventoriés

```
3bd6d5d87cb3545e7602a878320f54c9c23f2c8ddc9294a41369975aa8224bd5  r1/results/replicate_summary.csv
9c7ab73bc354ef78946c5bcb316c0b5cae604b653c8dd77de8a490de0f79d815  r1/results/result_summary.csv
37e0b0bc1f0cd2a09d372857c00a9066efab3a57a56e896705894ffd39a37409  r1/results/sequence_similarity.csv
a10b0318269a645bb51c22b95e6f6f6cf02ca2ce1d820e1ddbf862aff2c1ae4f  r1/results/docking_predictions/predicted_binding_metrics.xlsx
a970aec4cc6be6d86b2177e6f5a5bcdc6fe6ac93810ff181be368561785fe4ec  r2/results/destress_binder_only.csv
76ce47cbf4d575ffbabb6d01d3de0738ae81028da1cbdc8159c22917cd57d10d  r2/results/destress_binder_with_egfr.csv
a9209c25f8b891c2ead4cd4fe2573da8e6a5397c8c6b45b3a7e179a8211bf6a8  r2/results/replicate_summary.csv
b98dd231fa663e10e2768ad0cb7c8b33ba993bc809bd6168390ac87120ce3b7b  r2/results/result_summary.csv
e6c4f7e9a92ba2be0ffd0e06e13db719003c246fe87a41f4bb3b47eee4f5933f  r2/results/sequence_similarity.csv
04da7bc96b29cb860837a8c25056d4160f0961b8fa33a5e43b19708f592b53d2  r2/results/foldseek_results.tsv
d4d83a082a3b84833fccaa85031559992eb16c2ddc1c7544eaf0adbac78bdb46  r1/README.md
c2e0ef0398a1d43216793cc358e698e57059375dafa5070fa8714ec787fc2aba  r1/LICENSE.md
a7704dedd658522e20d5f1ef79b4ff2a5eae627c8b5257e446d853875a8255a7  r2/README.md
c8bb0e9577688add2fad114e84f8ef134212e83813d075394172ad1f58bd4210  r2/LICENSE.md
```

### Conditions de l'inventaire

Rien n'a été modifié sous `data/`. Aucun paquet n'a été installé. Tout Python a tourné en mode isolé
(`python -I`), depuis la racine du dépôt et jamais depuis `data/`. `agreger_par_parente` et
`normaliser_etats` n'ont pas été appelées. `scripts/08_valider_externe.py` n'a pas été créé.
Le `.xlsx` a été lu par `zipfile` + `xml.etree` de la bibliothèque standard, sans lecteur tiers.

---

## 1. Fichiers tabulaires — structure

### 1.1 `r1/results/result_summary.csv` — 202 lignes de données, 11 colonnes

Colonnes dans l'ordre : `name`, `username`, `sequence_name`, `kd`, `sequence`, `dna`, `plddt`,
`pae_interaction`, `similarity_check`, `model_names`, `methods`.

| colonne | type apparent | manquants | distinctes | étendue / exemples |
|---|---|---|---|---|
| `name` | texte | 0 | 202 | `Cetuximab_scFv`, `ahmedsameh-Q3`, `ahmedsameh-yy2` |
| `username` | texte | 1 | 49 | `ahmedsameh`, `martin.pacesa`, `x.rustamov` |
| `sequence_name` | mixte (2 valeurs numériques sur 201) | 1 | 193 | `Q3`, `yy2`, `EGFR_l138_s90285_mpnn2` |
| `kd` | numérique | **194** | 7 | 6,638·10⁻⁹ … 2,293·10⁻⁵ |
| `sequence` | texte | 0 | 202 | séquences AA en majuscules |
| `dna` | texte | 0 | 202 | séquences nucléotidiques |
| `plddt` | numérique | 1 | 201 | 26,72 … 94,21 |
| `pae_interaction` | numérique | 1 | 201 | 7,562 … 28,590 |
| `similarity_check` | numérique | **128** | 63 | 0,19474 … 1,0 |
| `model_names` | texte (JSON en chaîne) | 1 | 9 | `["Rosetta"]`, `["AF2 Backprop"]`, `["ProteinMPNN"]` |
| `methods` | texte (JSON en chaîne) | 1 | 9 | `["Physics Based"]`, `["Hallucination"]`, `["Diversified Binder"]` |

La ligne unique manquante sur `username`, `sequence_name`, `plddt`, `pae_interaction`, `model_names`
et `methods` est la même : **`Cetuximab_scFv`**, le témoin positif. Il n'a ni auteur ni métrique
*in silico*, et il porte un KD mesuré.

`sequence_name` est **mixte** : deux de ses valeurs se convertissent en nombre (noms de design
purement numériques). Elle ne doit pas être traitée comme numérique.

### 1.2 `r1/results/replicate_summary.csv` — 461 lignes, 9 colonnes

Colonnes : `name`, `replicate`, `kd`, `kon`, `koff`, `binding`, `confidence`, `expression`,
`nc_adjusted_expression`.

| colonne | type | manquants | distinctes | valeurs / étendue |
|---|---|---|---|---|
| `name` | texte | 0 | 202 | mêmes 202 noms que `result_summary` |
| `replicate` | numérique | 0 | 4 | 1 … 4 |
| `kd` | numérique | **443** | 15 | 3,332·10⁻⁹ … 3,180·10⁻⁵ |
| `kon` | numérique | **452** | 9 | 1,706·10⁴ … 1,515·10⁶ |
| `koff` | numérique | **452** | 9 | 2,806·10⁻³ … 9,780·10⁻³ |
| `binding` | texte | 0 | **4** | `False` 281, `unknown` 162, `True` 14, **`weak` 4** |
| `confidence` | texte | 0 | 2 | `low` 442, `high` 19 |
| `expression` | texte | 0 | 3 | `high` 229, `low` 175, `medium` 57 — **jamais `none`** |
| `nc_adjusted_expression` | texte | **162** | 3 présentes | `high` 223, `medium` 47, `low` 29, et **`none` 162** |

Attention au dénombrement de `nc_adjusted_expression` : la valeur `none` est la chaîne littérale
`"none"`, **non** une cellule vide. Les 162 « manquants » comptés par un lecteur naïf sont en fait
les 162 cellules portant `none`, et il n'y a **aucune** cellule vide dans cette colonne.

Répartition des réplicats par design : 1 design à 1 réplicat, 147 à 2, 50 à 3, 4 à 4.

### 1.3 `r1/results/sequence_similarity.csv` — 74 lignes, 9 colonnes

Colonnes : `id`, `db_id`, `identity`, `alignment_length`, `num_mismatches`, `query_coverage`,
`target_coverage`, `db`, `similarity_check`.

| colonne | type | manquants | distinctes | étendue / exemples |
|---|---|---|---|---|
| `id` | texte | 0 | 74 | `mw88-CRYSTAL_STRUCTURE:A`, `ahmedsameh-y4`, `ahmedsameh-Q3` |
| `db_id` | texte | 0 | 53 | `G1TNM3`, `USPTO:WPV81154`, `USPTO:WIU66828` |
| `identity` | numérique | 0 | 59 | 0,335 … 1,0 |
| `alignment_length` | numérique | 0 | 31 | 23 … 160 |
| `num_mismatches` | numérique | 0 | 35 | 0 … 78 |
| `query_coverage` | numérique | 0 | 32 | 0,258 … 1,0 |
| `target_coverage` | numérique | 0 | 46 | 0,012 … 1,0 |
| `db` | texte | 0 | 4 | `uspto` 57, `swissprot` 10, `thpdb` 5, `paper` 2 |
| `similarity_check` | numérique | 0 | 63 | 0,19474 … 1,0 |

Une ligne par `id`, et les 74 `id` sont tous des `name` de `result_summary`. Le fichier ne couvre
que **74 des 202 designs** : les 128 autres n'ont aucun appariement, ce qui est exactement le
nombre de `similarity_check` manquants dans `result_summary`.

### 1.4 `r2/results/result_summary.csv` — 402 lignes, 14 colonnes

Colonnes : `username`, `name`, `kd`, `binding_strength`, `binding`, `expression`, `sequence`,
`dna`, `pae_interaction`, `esm_pll`, `iptm`, `plddt`, `similarity_check`, `design_models`.

| colonne | type | manquants | distinctes | valeurs / étendue |
|---|---|---|---|---|
| `username` | texte | 2 | 110 | `Cradle`, `Tihumab`, `Aurelia Bustos` |
| `name` | texte | 0 | 402 | `chrisxushaoyong.hu_nano2_4_85252b`, `Cetuximab_scFv` |
| `kd` | numérique | **347** | 47 | 1,207·10⁻⁹ … **1,0·10⁻⁵** |
| `binding_strength` | texte | **325** (cellules vides) | 4 présentes | `medium` 27, `weak` 24, `unknown` 22, `strong` 4 |
| `binding` | texte | 0 | 3 | `false` 325, `true` 55, `unknown` 22 |
| `expression` | texte | **22** (cellules portant `none`) | 4 | `high` 281, `medium` 97, **`none` 22**, `low` 2 |
| `sequence` | texte | 0 | 402 | séquences AA |
| `dna` | texte | 0 | 402 | séquences nucléotidiques |
| `pae_interaction` | numérique | 2 | 400 | 6,804 … 27,977 |
| `esm_pll` | numérique | 2 | 400 | −603,25 … −7,633 |
| `iptm` | numérique | 2 | 78 | 0,16 … 0,96 |
| `plddt` | numérique | 2 | 400 | 19,42 … 95,00 |
| `similarity_check` | numérique | **150** | 202 | 0,09696 … 0,958 |
| `design_models` | texte (JSON en chaîne) | 15 | 19 | `["Custom PLM"]`, `["ProteinMPNN/LigandMPNN"]`, `["BindCraft"]` |

Même remarque de lecture que pour R1 : dans `expression`, les 22 « manquants » sont la chaîne
`none`, non des cellules vides ; alors que dans `binding_strength` les 325 manquants sont, eux, de
vraies cellules vides. Les deux formes coexistent dans le même fichier.

Les 2 lignes sans aucune métrique *in silico* (`pae_interaction`, `esm_pll`, `iptm`, `plddt`) sont
les deux témoins **`Cetuximab_scFv`** et **`Human_EGF`**, tous deux classés `binding = true`.

### 1.5 `r2/results/replicate_summary.csv` — 953 lignes, 8 colonnes

Colonnes : `name`, `replicate`, `kd`, `kon`, `koff`, `binding_strength`, `binding`, `expression`.

| colonne | type | manquants | distinctes | valeurs / étendue |
|---|---|---|---|---|
| `name` | texte | 0 | 402 | mêmes 402 noms que `result_summary` |
| `replicate` | numérique | 0 | 3 | 1 … 3 |
| `kd` | numérique | **823** | 111 | 8,366·10⁻¹⁰ … 1,0·10⁻⁵ |
| `kon` | numérique | **843** | 110 | 3,914·10³ … 1,934·10⁶ |
| `koff` | numérique | **843** | 110 | 3,876·10⁻⁴ … 0,2 |
| `binding_strength` | texte | **773** | 4 | `medium` 63, `weak` 55, `unknown` 50, `strong` 12 |
| `binding` | texte | 0 | 3 | `false` 773, `true` 130, `unknown` 50 |
| `expression` | texte | 50 (chaîne `none`) | 4 | `high` 786, `medium` 110, `none` 50, `low` 7 |

Répartition des réplicats : 253 designs à 2 réplicats, 149 à 3.

### 1.6 `r2/results/sequence_similarity.csv` — 252 lignes, 11 colonnes

Colonnes : `id`, `db_id`, `identity`, `alignment_length`, `query_length`, `num_mismatches`,
`query_coverage`, `target_coverage`, `db`, `similarity_check`, `distance`.

| colonne | type | manquants | distinctes | étendue / exemples |
|---|---|---|---|---|
| `id` | texte | 0 | 252 | `xiuming_li2015.Eureka_seq_1`, `minji.lee.111` |
| `db_id` | texte | 0 | 182 | `USPTO:QYR87978`, `USPTO:WIO01870` |
| `identity` | numérique | 0 | 158 | 0,231 … 1,0 |
| `alignment_length` | numérique | 0 | 76 | 17 … 250 |
| `query_length` | numérique | 0 | 70 | 27 … 250 |
| `num_mismatches` | numérique | 0 | 57 | 0 … 158 |
| `query_coverage` | numérique | 0 | 84 | 0,101 … 1,0 |
| `target_coverage` | numérique | 0 | 121 | 0,018 … 1,0 |
| `db` | texte | 0 | 6 | `uspto` 155, **`first_round` 53**, `pdb` 17, `swissprot` 15, `plabdab` 7, `baker` 5 |
| `similarity_check` | numérique | 0 | 202 | 0,09696 … 0,958 |
| `distance` | numérique | 0 | 206 | 10,016 … 223,051 |

Une ligne par `id`, les 252 `id` sont tous des `name` de `result_summary` ; 150 designs ne sont pas
couverts, ce qui concorde avec les 150 `similarity_check` manquants.

### 1.7 `r2/results/destress_binder_only.csv` — 400 lignes, 70 colonnes

Quatre colonnes de texte : `design_name`, `file_name`, `full_sequence`, `dssp_assignment`
(0 manquant chacune, 400/400/400/363 valeurs distinctes). Les 66 autres sont numériques :

- `composition_*` (20 acides aminés + `composition_UNK`) ;
- `ss_prop_*` (8 : hélice α, pont β, brin β, hélice 3₁₀, hélice π, coude lié H, coude, boucle) ;
- `isoelectric_point`, `charge`, `mass`, `num_residues`, `packing_density` ;
- `aggrescan3d_{avg,min,max}_value` ;
- `hydrophobic_fitness_per_aa` ;
- `budeff_{total,steric,desolvation,charge}_per_aa` ;
- `evoef2_{total,ref_total,intraR_total,interS_total,interD_total}_per_aa` ;
- `rosetta_*_per_aa` (20 termes, dont `rosetta_total_per_aa`).

Manquants : 0 pour la plupart ; **1 ligne** manquante sur `aggrescan3d_*` (3 colonnes),
`evoef2_total_per_aa` et les 20 colonnes `rosetta_*`. Trois colonnes sont **constantes à 0** :
`composition_UNK`, `evoef2_interD_total_per_aa`, `rosetta_yhh_planarity_per_aa` — sans pouvoir
discriminant par construction. `num_residues` va de 13 à 250.

### 1.8 `r2/results/destress_binder_with_egfr.csv` — 400 lignes, 70 colonnes

**Mêmes 70 noms de colonnes, dans le même ordre.** Aucune valeur manquante (la ligne défaillante du
fichier précédent est renseignée ici). `num_residues` va de 634 à 871 : le complexe inclut EGFR, et
les grandeurs ne sont donc **pas comparables terme à terme** avec celles du binder seul.
`evoef2_interD_total_per_aa` n'est plus constante (−0,1615 … 3,537), le terme inter-chaînes n'ayant
de contenu qu'en présence du partenaire. `composition_UNK` et `rosetta_yhh_planarity_per_aa`
restent constantes à 0.

### 1.9 `r2/results/foldseek_results.tsv` — 393 lignes, 37 colonnes, 0 manquant

`common_id`, puis deux blocs symétriques de 18 colonnes, l'un suffixé `_swissprot`, l'autre `_pdb` :
`query_*`, `target_*`, `fident_*`, `alnlen_*`, `mismatch_*`, `gapopen_*`, `qstart_*`, `qend_*`,
`tstart_*`, `tend_*`, `evalue_*`, `bits_*`, `alntmscore_*`, `qtmscore_*`, `ttmscore_*`, `lddt_*`,
`lddtfull_*`, `prob_*`.

Colonnes de texte : `common_id` (393 distinctes), `query_swissprot` / `query_pdb` (393, le nom du
design suffixé de la chaîne, p. ex. `minji.lee.111_A`), `target_swissprot` (98 distinctes, p. ex.
`AF-P13387-F1-model_v4`), `target_pdb` (121 distinctes, p. ex. `3u7u-assembly5.cif.gz_E`),
`lddtfull_swissprot` / `lddtfull_pdb` (**listes de nombres séparés par des virgules dans une seule
cellule** : un LDDT par résidu aligné, de longueur variable — ce ne sont pas des scalaires et ne
peuvent pas être évalués comme classeurs en l'état).

Point à signaler : `evalue_swissprot` ∈ [0,1943 ; 0,9468] et `evalue_pdb` ∈ [0,2321 ; 0,9731].
Aucune valeur n'est petite, alors qu'une E-value de recherche structurale descend normalement de
plusieurs ordres de grandeur. Le README décrit bien cette colonne comme une E-value Foldseek. Soit
le fichier ne retient qu'un meilleur appariement par design quelle que soit sa significativité, soit
la colonne ne porte pas ce que son nom annonce. **Non tranché ici**, et à ne pas utiliser comme
classeur avant d'avoir levé l'ambiguïté.

### 1.10 `r1/results/docking_predictions/predicted_binding_metrics.xlsx`

Lu par `zipfile` + `xml.etree` sans aucun lecteur tiers. Ni `openpyxl` ni `xlrd` ne sont présents
dans l'environnement `criblage` ; ils n'ont pas été installés.

Trois feuilles : `Experiments` (sheetId 5), `Candidates` (2), `Targets` (4).

**Résolution des types de cellules.** `xl/styles.xml` n'utilise que `numFmtId` 0 (général) et 2
(`0.00`) : **aucun format de date**, donc aucune date sérielle à interpréter, et aucune ambiguïté de
ce côté. En revanche le classeur contient des **formules** (`xl/calcChain.xml` présent). Pour toute
cellule de formule, la valeur rapportée ci-dessous est la **valeur en cache** enregistrée par le
tableur ; elle n'a pas été recalculée et est signalée comme telle à chaque colonne concernée.

#### Feuille `Experiments` — 212 lignes de données, 37 colonnes

Colonnes dans l'ordre : `experiment_id`, `candidate_id`, `target_id`, `experiment_type`,
`submitted`, `complete`, `best_model_path`, puis sept blocs de cinq colonnes
`{bsa, desolv, elec, composite_score, total, vdw}_{best, max, mean, min, std}`.

| colonne | nature des cellules | manquants | distinctes | exemples / valeurs |
|---|---|---|---|---|
| `experiment_id` | 200 chaînes littérales, **12 formules** (`CONCAT(B,"__",C)`), valeurs en cache | 0 | 212 | `Amivantamab_1__egfr`, `Becotatug__egfr` |
| `candidate_id` | texte | 0 | 212 | `Amivantamab_1`, `Becotatug` |
| `target_id` | texte | 0 | **1** | `egfr` |
| `experiment_type` | texte | 0 | 2 | `candidate` 200, `reference` 12 |
| `submitted` | booléen | 0 | 1 | constante |
| `complete` | 12 booléens, **200 formules** `IF(ISBLANK(G..),FALSE,TRUE)`, valeurs en cache | 0 | 2 | `1` / `0` |
| `best_model_path` | **formules** `CONCAT(...)`, valeurs en cache | **8** | 204 | `results/docking_predictions/predicted_complexes/...pdb` |
| les 35 colonnes de métriques | numériques, style `numFmtId` 2 | **8 chacune** | 201 à 204 | — |

Les 8 lignes sans métrique sont nommément : `alan.blakely-design:5 …`, `alan.blakely-design:6 …`,
`brett-egfr_vhh_0004h`, et cinq designs `tim-silica_corpora_…`. Le README le dit en note : quelques
candidats n'ont pas produit de sortie dans ce flux.

Les 12 `reference` sont des anticorps cliniques nommés : `Amivantamab_1`, `Bafisontamab_1`,
`Becotatug`, `Cetuximab`, `Demupitamab`, `Futuximab`, `Izalontamab_1`, `Modotuximab`,
`Necitumumab`, `Panitumumab`, `Pimurutamab`, `Tomuzotuximab`. **Aucun n'est un design soumis** et
aucun n'apparaît dans `result_summary` : ils n'ont pas de mesure expérimentale dans ce jeu.

`composite_score_max` n'a que 201 valeurs distinctes pour 204 renseignées : trois ex aequo exacts.
Le §7 du protocole prévoit le rang moyen, et le cas se présente effectivement.

#### Feuille `Candidates` — 200 lignes, 8 colonnes

`candidate_id` (texte, 200 distinctes), `candidate_seq_len` (numérique, 66 distinctes),
`candidate_sequence` (texte, 200), `candidate_fasta_line` (**formule** `CONCAT(">",A,"~",C)`,
valeur en cache), `candidate_folded` (booléen constant), `candidate_pdb_path` (texte, 200),
`candidate_active_residues` (texte, 200 ; **préfixé d'un apostrophe inverse** `` ` `` suivi d'une
liste d'entiers séparés par des virgules — échappement destiné au tableur, à retirer avant tout
usage), `candidate_active_residue_selection` (texte, **constante** :
`full protein, random surface, 0.15`). 0 manquant partout.

Les séquences de cette feuille sont **entières et concordantes** : `candidate_seq_len` va de 15 à
200, égale la longueur réelle de `candidate_sequence` pour les 200 lignes sans aucun désaccord, et
les 200 séquences sont **identiques caractère pour caractère** à la colonne `sequence` de
`r1/results/result_summary.csv`. La clé d'identité `sha256_sequence_aa_majuscules` du §7 donnerait
donc la même empreinte depuis l'un ou l'autre fichier.

#### Feuille `Targets` — 1 ligne, 4 colonnes

`target_id` = `egfr`, `target_pdb_path` = `data/structures/targets/EGFR_oneBchain.pdb`,
`target_active_residues` = liste d'entiers préfixée `` ` ``, `target_active_residue_selection` =
`all domains, random surface, 0.15`.

---

## 2. Jointures entre fichiers

| jointure | résultat |
|---|---|
| R1 `result_summary.name` ↔ `replicate_summary.name` | 202 ↔ 202, **recouvrement exact**, aucun orphelin |
| R2 `result_summary.name` ↔ `replicate_summary.name` | 402 ↔ 402, **recouvrement exact** |
| R1 `sequence_similarity.id` → `result_summary.name` | 74/74 appariés, une ligne par design |
| R2 `sequence_similarity.id` → `result_summary.name` | 252/252 appariés, une ligne par design |
| xlsx `Candidates.candidate_id` → R1 `name` | **200/200 appariés.** 2 designs R1 sans candidat : `Cetuximab_scFv` et `deepsatlow-design:0 n:0|…` |
| xlsx `Experiments.candidate_id` (type `candidate`) → `Candidates` | 200/200 |
| R2 `destress_binder_with_egfr.design_name` → R2 `name` | **400/400 appariés** sans transformation |
| R2 `destress_binder_only.design_name` → R2 `name` | **0 appariement brut.** Les identifiants portent le suffixe `_chainA` (392) ou `___A_chainA` (8). Après retrait du seul suffixe `_chainA`, l'ensemble est **identique** à celui de `destress_binder_with_egfr` : 400/400 |
| R2 `foldseek_results.common_id` → R2 `name` | 393/393 appariés |

Designs R2 non couverts :

- par DE-STRESS (2) : `Cetuximab_scFv`, `Human_EGF` — les deux témoins ;
- par Foldseek (9) : les deux témoins (`binding = true`), plus 5 designs `jakublala.*` et 2 designs
  dont le nom se termine par `.pdb_A` ou est tronqué — ces 7 sont tous `binding = false`. Sept
  designs présents dans DE-STRESS sont donc absents de Foldseek.

**Conséquence** : toute colonne DE-STRESS ou Foldseek évaluée comme classeur l'est sur une
population **plus petite** que les 402 designs, et le sous-ensemble manquant n'est pas aléatoire
(témoins, noms atypiques). C'est une sélection, et le §8.1 du protocole en traite l'analogue pour
l'expression. Le point n'est pas tranché ici.

---

## 3. Question 1 — comment la liaison est-elle codée ?

### Il existe bien une colonne de KD ajusté

`kd`, présente dans les quatre fichiers de résultats (niveau design et niveau réplicat), des deux
tours. **Unité : le molaire (M).** L'unité n'est écrite nulle part — ni dans l'en-tête, ni dans le
README. Elle se déduit de l'ordre de grandeur (10⁻⁹ à 10⁻⁵) et du fait que le README décrit un
ajustement BLI 1:1 donnant une constante d'affinité KD. **C'est une déduction, pas une lecture**, et
elle doit figurer au manifeste comme telle.

Le README précise la provenance : signaux corrigés de la ligne de base, ajustement global 1:1 sur
toutes les concentrations testées, par réplicat analysé indépendamment ; et, lorsque le signal
maximal tombait sous le seuil quantifiable ou que la cinétique était trop rapide pour la résolution
de l'appareil, **analyse à l'équilibre** pour estimer KD. Les deux modes d'estimation sont donc
mélangés dans la même colonne, sans indicateur les distinguant.

### Les valeurs censurées : un plancher à 1,0·10⁻⁵ M

Dans R2, `kd` atteint exactement **1,0·10⁻⁵ M** pour **9 designs**, valeur maximale de la colonne,
répétée à l'identique. Les 9 portent tous `binding = true` et `binding_strength = weak`. Dans R1, la
valeur exacte 1,0·10⁻⁵ apparaît pour 2 designs, et ce sont **précisément les 2 designs dont les
réplicats portent `binding = weak`**.

La répétition exacte d'une valeur ronde à la borne supérieure du domaine est la signature d'une
**censure** : « KD non mesurable au-delà de 10⁻⁵ M », rapporté à la borne. Ce n'est pas une mesure
de 10 µM.

**Conséquence directe sur le point 1 du §9.4**, et c'est le piège : le critère envisagé par le
protocole est `KD ≤ 1·10⁻⁵ M`. Appliqué tel quel, ce seuil **inclut** les valeurs censurées, et
compte comme liants 9 designs R2 et 2 designs R1 dont tout ce que l'on sait est que leur KD n'a pas
pu être ajusté sous la borne. Le seuil retenu coïncide exactement avec la borne de censure.

### Les deux codages ne concordent pas

R1, `adrian.tripp-egfr_cetuxi_0133_0002_A` : `kd` au niveau design = **2,293·10⁻⁵ M**, donc
**au-dessus** de 10⁻⁵, alors que ses trois réplicats portent `binding = True` (KD de 1,26·10⁻⁵ à
3,18·10⁻⁵). Un seuil `KD ≤ 10⁻⁵` le classe non-liant ; l'étiquette expérimentale le classe liant.
Sur 202 designs, **un seul** design sépare les deux codages de R1 — mais il en sépare 1 sur les 8
qui ont un KD, et la classe positive n'en compte que 6 à 8.

Dans R2, les deux codages concordent exactement : `kd` renseigné ⟺ `binding = true` (55 designs),
et aucun KD ne dépasse 10⁻⁵.

### R1 n'a pas d'étiquette de liaison au niveau du design

**`r1/results/result_summary.csv` ne contient ni `binding`, ni `binding_strength`.** La seule
étiquette de liaison de R1 vit au niveau du **réplicat**, et il faut l'agréger pour obtenir une
étiquette par design. Cette agrégation est une décision non prise, et elle a des conséquences :
20 designs R1 portent des réplicats discordants (`False` sur l'un, `unknown` sur l'autre).

### Options, sans en retenir aucune

1. **Étiquette expérimentale** : `binding` (R2 au niveau design, R1 agrégé depuis les réplicats).
   Fidèle au jugement du laboratoire ; en R1 elle exige une règle d'agrégation, et sa valeur `weak`
   (4 réplicats, 2 designs) doit être rangée d'un côté ou de l'autre.
2. **Seuil sur `kd`**, comme le prévoit le point 1 du §9.4. Alors le traitement des 11 valeurs
   censurées à 1,0·10⁻⁵ doit être déclaré **avant** de fixer le seuil : les inclure, les exclure du
   dénominateur, ou abaisser le seuil sous la borne de censure (p. ex. `KD < 1·10⁻⁵` strict), ce qui
   ferait passer la classe positive R1 de 7 à 5 designs et R2 de 55 à 46.
3. **Les deux, rapportés côte à côte**, l'un décidant et l'autre en écart déclaré — la forme qu'a
   prise la décision du dénominateur à l'étape 7.

L'option 2 avec seuil inclusif a un défaut repérable dès maintenant : le seuil est exactement la
borne de censure, donc le classement de 11 designs dépend d'une convention d'instrument et non d'une
mesure.

---

## 4. Question 2 — comment l'expression est-elle codée ? Le point décisif

**Réponse : oui, un design non exprimé se distingue d'un design exprimé sans liaison détectable.
Dans les deux tours. Mais pas par la même colonne, et pas au même niveau.**

Le mécanisme est documenté au README, identique aux deux tours : « les séquences produisant moins de
0,02 µg/mL de protéine ont été exclues de la caractérisation expérimentale ultérieure ». Un design
non exprimé n'a donc **jamais atteint** l'essai de liaison.

### Tour 2 — distinction nette, au niveau du design

`expression` prend la valeur littérale **`none`** pour 22 designs, et la coïncidence avec `binding`
est **exacte** :

| `binding` | `expression` | `binding_strength` | `kd` | designs |
|---|---|---|---|---|
| `false` | `high` | `none` | vide | 237 |
| `false` | `medium` | `none` | vide | 88 |
| `true` | `high` / `medium` / `low` | `strong`/`medium`/`weak` | renseigné | 44 / 9 / 2 |
| `unknown` | **`none`** | `unknown` | vide | **22** |

Les 22 designs non exprimés sont **exactement** ceux portant `binding = unknown`, et **exactement**
ceux portant `binding_strength = unknown`. Les 325 designs `binding = false` sont **tous** exprimés
(`high` ou `medium`). Trois colonnes indépendantes marquent donc la même partition, et la confusion
redoutée n'a pas lieu : `kd` vide signifie `false` **ou** `unknown`, mais `binding` et `expression`
lèvent l'ambiguïté sans recours.

### Tour 1 — distinction disponible, mais par `nc_adjusted_expression` seule

C'est le point à ne pas manquer. Dans R1 :

- **`expression` ne vaut jamais `none`.** Elle prend `low`, `medium` ou `high` pour les 461
  réplicats, y compris pour les non exprimés : 146 des 162 réplicats non exprimés portent
  `expression = low`, mais 10 portent `medium` et **6 portent `high`**. Cette colonne **ne permet
  pas** de repérer les non exprimés.
- **`nc_adjusted_expression` vaut `none` pour 162 réplicats, et la coïncidence avec
  `binding = unknown` est exacte** :

| `binding` | `nc_adjusted_expression` | réplicats |
|---|---|---|
| `False` | `high` / `medium` / `low` | 211 / 43 / 27 |
| `True` | `high` / `medium` / `low` | 8 / 4 / 2 |
| `weak` | `high` | 4 |
| **`unknown`** | **`none`** | **162** |

Le README explique pourquoi : `expression` est le chargement brut sur le capteur, qu'une liaison non
spécifique élevée peut gonfler artificiellement ; `nc_adjusted_expression` est le même chargement
après soustraction du contrôle négatif et recoupement par un dosage protéique indépendant. **C'est
la colonne corrigée qui porte l'information d'échec d'expression**, et la colonne brute ne la porte
pas.

Agrégé au design, R1 donne une partition tripartite sans recouvrement :

| classe | designs |
|---|---|
| exprimés, liants (`True` sur au moins un réplicat) | 6 |
| exprimés, liants faibles (`weak` seulement) | 2 |
| exprimés, non liants (`False` partout) | 119 |
| **réplicats discordants** (`False` et `unknown`) | **20** |
| non exprimés (`unknown` / `none` sur tous les réplicats) | 55 |

Le croisement est parfait : les 20 designs à `binding` discordant sont exactement les 20 à
`nc_adjusted_expression` discordant. Ce sont des designs qui se sont exprimés dans un lot et pas
dans l'autre — un cas que la règle du §8.1 ne prévoit pas, puisqu'elle suppose un design soit
exprimé soit non exprimé.

### Ce que cela implique pour le §8.1

La règle `echec_expression: "rang_le_plus_mauvais"` avec `exclusion_echecs_interdite: true` est
**applicable** : les non exprimés sont identifiables dans les deux tours. Mais :

- elle s'applique à **55 designs sur 202** en R1 (27,2 %) et **22 sur 402** en R2 (5,5 %) — soit
  27 % du dénominateur R1 placés au rang le plus mauvais ;
- en R1 elle dépend de `nc_adjusted_expression`, **absente de R2**, et de l'agrégation réplicat →
  design, qui n'est pas définie ;
- les **20 designs R1 discordants** ne relèvent d'aucune des deux catégories. Les traiter comme
  exprimés non-liants (ils ont un `False` attesté), comme non exprimés, ou les mettre au rang le plus
  mauvais, sont trois options qui changent 20 lignes sur 202 ;
- le seuil d'alerte de 5,0 points d'écart entre classes porte sur un taux d'échec qui, en R1, est de
  0 % chez les liants (les 8 sont tous exprimés) contre 55/194 ≈ 28,4 % chez les non-liants. **L'écart
  dépasse très largement 5 points, par construction** : un design non exprimé ne peut pas être
  déclaré liant. L'alerte du §8.1 se déclenchera donc nécessairement, et sa lecture demande d'être
  arrêtée avant les calculs — sinon elle sera lue comme un résultat alors qu'elle est une tautologie
  du dispositif.

---

## 5. Question 3 — colonnes de métriques *in silico* candidates, tour par tour

Direction attendue indiquée au sens du §8.2 : `plus_grand_est_mieux` ou `plus_petit_est_mieux`.
Les directions ci-dessous sont **proposées d'après le README et la définition de chaque grandeur**,
non vérifiées par le code — `verifier_coherence_de_signe` n'a pas été appelée, aucun calcul n'ayant
été fait.

### Tour 1

| colonne | fichier | producteur | direction attendue | couverture |
|---|---|---|---|---|
| **`pae_interaction`** | `result_summary.csv` | ColabFold / AlphaFold2, 2 modèles, 5 recyclages, sans *initial guess* ni gabarits ; PAE moyennée sur les paires de résidus cible–binder, selon `dl_binder_design` | **`plus_petit_est_mieux`** (erreur prédite) | 201/202 |
| `plddt` | `result_summary.csv` | AlphaFold2, moyenné sur les résidus de la **chaîne binder seule** | `plus_grand_est_mieux` | 201/202 |
| `similarity_check` | `result_summary.csv` | MMseqs2 (`easy-search`), `identity × query_coverage` | **sans direction attendue** : c'est une mesure de proximité à des séquences connues, utilisée comme règle d'éligibilité, pas comme prédicteur de liaison. Direction non postulable *a priori* | 74/202 |
| 35 colonnes `{bsa, desolv, elec, composite_score, total, vdw}_{best, max, mean, min, std}` | xlsx, feuille `Experiments` | **HADDOCK 3**, sur complexes candidat–EGFR prédits par ColabFold (`colabfold:1.5.5-cuda12.2.2`), meilleure structure choisie sur la plus basse énergie de van der Waals du meilleur agrégat | énergies HADDOCK : `plus_petit_est_mieux` pour `vdw`, `elec`, `total`, `desolv`, `composite_score` ; `bsa` (surface enfouie) : `plus_grand_est_mieux`. **Les variantes `_std` ne sont pas des classeurs** mais des dispersions intra-agrégat, et les variantes `_max` d'une énergie à minimiser sont le pire élément de l'agrégat | 204/212 lignes, soit ≈ 196 designs après retrait des 12 références |

**`PAE_interaction` est présente**, sous le nom exact `pae_interaction`, dans les deux tours, au
niveau du design. Le README de R1 la désigne comme la métrique d'évaluation première de la
compétition.

### Tour 2

| colonne | fichier | producteur | direction attendue | couverture |
|---|---|---|---|---|
| **`pae_interaction`** | `result_summary.csv` | ColabFold, **5 modèles, 3 recyclages, 3 graines, avec gabarits, sans *initial guess*** | `plus_petit_est_mieux` | 400/402 |
| `plddt` | `result_summary.csv` | AlphaFold2, chaîne binder | `plus_grand_est_mieux` | 400/402 |
| `iptm` | `result_summary.csv` | AlphaFold2, prédit directement par le modèle | `plus_grand_est_mieux` | 400/402 |
| `esm_pll` | `result_summary.csv` | ESM2 `esm2_t33_650M_UR50D`, pseudo-log-vraisemblance, **non normalisée par la longueur** | `plus_grand_est_mieux` (moins négatif). **Réserve** : non normalisée, elle est fortement liée à la longueur de la séquence — c'est un candidat pour le tri trivial dont le §10.2 dit qu'aucun contrôle ne le détecte ici | 400/402 |
| `similarity_check` | `result_summary.csv` | MMseqs2 | sans direction attendue, même motif qu'en R1 | 252/402 |
| 66 colonnes numériques | `destress_binder_only.csv` | **DE-STRESS** (Wells Wood Research Group), sur les structures AlphaFold2 des 400 designs sélectionnés, **binder seul** | hétérogènes : `packing_density` `plus_grand_est_mieux` ; énergies `rosetta_*`, `evoef2_*`, `budeff_*` `plus_petit_est_mieux` ; `aggrescan3d_*` (propension à l'agrégation) `plus_petit_est_mieux` ; `composition_*` et `ss_prop_*` **sans direction attendue** — ce sont des descripteurs de composition, pas des scores | 400, moins 1 ligne sur 24 colonnes |
| 66 colonnes numériques | `destress_binder_with_egfr.csv` | DE-STRESS, **complexe binder + EGFR** | idem | 400 |
| 30 colonnes numériques | `foldseek_results.tsv` | **Foldseek** (Steinegger Lab), TM-score contre SwissProt et PDB | `alntmscore_*`, `qtmscore_*`, `ttmscore_*`, `lddt_*`, `prob_*`, `fident_*`, `bits_*` : `plus_grand_est_mieux` ; `evalue_*` : `plus_petit_est_mieux` ; `mismatch_*`, `gapopen_*` : `plus_petit_est_mieux` ; `alnlen_*`, `qstart/qend/tstart/tend_*` : **sans direction attendue**, ce sont des coordonnées d'alignement | 393 |
| `lddtfull_swissprot`, `lddtfull_pdb` | `foldseek_results.tsv` | Foldseek | **non évaluables** : listes de longueur variable dans une cellule, pas des scalaires | — |

### Asymétries R1 / R2 — une colonne absente d'un côté interdit la même liste des deux côtés

| colonne / famille | R1 | R2 |
|---|---|---|
| `pae_interaction` | présente | présente, **paramètres ColabFold différents** (2 modèles / 5 recyclages / sans gabarits contre 5 modèles / 3 recyclages / 3 graines / avec gabarits) |
| `plddt` | présente | présente |
| `similarity_check` | présente | présente, bases de données différentes |
| `iptm` | **absente** | présente |
| `esm_pll` | **absente** | présente |
| `binding` (niveau design) | **absente** | présente |
| `binding_strength` | **absente des deux fichiers** | présente aux deux niveaux |
| `expression` (niveau design) | **absente** (réplicat seulement) | présente |
| `nc_adjusted_expression` | présente (réplicat) | **absente** |
| `confidence` | présente (réplicat) | **absente** |
| `sequence_name`, `model_names`, `methods` | présentes | **absentes** (remplacées par `design_models`) |
| `query_length`, `distance` (similarité) | **absentes** | présentes |
| DE-STRESS (2 × 70 colonnes) | **absent** | présent |
| Foldseek (37 colonnes) | **absent** | présent |
| HADDOCK 3 (xlsx, 35 colonnes) | présent | **absent** |
| `kon`, `koff` | présentes (réplicat) | présentes (réplicat) |

**Le socle commun évaluable sur les deux tours se réduit à trois colonnes** : `pae_interaction`,
`plddt`, `similarity_check` — et `similarity_check` n'a pas de direction attendue, et manque sur 63 %
des designs R1 et 37 % des designs R2. Soit **deux classeurs communs véritables**,
`pae_interaction` et `plddt`, dont le premier n'a pas été produit avec les mêmes paramètres d'un tour
à l'autre. Tout le reste est propre à un seul tour.

---

## 6. Question 4 — `sequence_similarity.csv` et `foldseek_results.tsv`

### `sequence_similarity.csv` — similarité de **séquence**, contre des bases de séquences connues

Mesure : `similarity_check = identity × query_coverage`, où `identity` est la plus forte proportion
d'acides aminés identiques entre une sous-séquence de la requête et une sous-séquence de l'entrée de
base, et `query_coverage` la fraction de la requête alignée. **Échelle [0, 1]**, produit de deux
fractions. Observé : 0,19474 … 1,0 en R1 ; 0,09696 … 0,958 en R2.

Producteur, établi par les scripts versionnés dans R1 (`scripts/mmseqs_script.sh`,
`scripts/sequence_similarity.py`) : **MMseqs2 `easy-search`**, format de sortie
`query,target,fident,alnlen,mismatch,qcov,tcov`, une recherche par base, puis concaténation et
`drop_duplicates("id")` après tri décroissant sur `similarity_check`. **Une seule ligne est donc
conservée par design : le meilleur appariement toutes bases confondues.** C'est vérifié sur les
données : une ligne par `id` dans les deux tours.

Contre quoi la similarité est calculée :

| tour | bases | appariements retenus |
|---|---|---|
| R1 | SwissProt, THPdb, USPTO, et les binders de Cao *et al.* 2022 (base locale `databases/paper`, présente dans le dépôt) | `uspto` 57, `swissprot` 10, `thpdb` 5, `paper` 2 |
| R2 | SwissProt, THPdb, USPTO, PDB, PLAbDab, **les séquences du tour 1**, et Cao *et al.* (`baker`) | `uspto` 155, **`first_round` 53**, `pdb` 17, `swissprot` 15, `plabdab` 7, `baker` 5 |

Usage d'origine : règle d'éligibilité de la compétition — seules les protéines à au moins 10 acides
aminés de distance d'une séquence publiée comptaient au classement. Un `similarity_check` absent
signifie **aucun appariement trouvé dans aucune base**, et non une valeur manquante : c'est le
README qui le dit (« `null` indique qu'aucun appariement n'a été trouvé »). Les 128 absences de R1 et
150 de R2 sont donc des **informations**, pas des trous, et traiter ces designs comme manquants au
sens du §8.1 serait une erreur de lecture.

`r2` ajoute `distance` (10,016 … 223,051), non documentée au README, et `query_length`.
**`distance` n'est pas sur l'échelle [0, 1]** et sa définition n'est pas établie ; elle n'est pas
interprétée ici.

**Cette colonne est le matériau le plus direct du point 4 du §9.4** (analogue de similarité de
séquence des quatre métriques chimiques retirées). Mais elle ne mesure pas ce que ce point demande :
elle mesure la proximité de chaque design à des **bases externes**, non la proximité des designs
**entre eux**. Pour mesurer la redondance interne du jeu — des familles de designs proches, que la
compétition produit nécessairement — il faut une matrice design × design qui n'existe dans aucun des
deux dépôts. La seule exception partielle est la base `first_round` de R2 : 53 designs de R2 ont pour
plus proche voisin une séquence du tour 1, ce qui mesure une redondance **entre tours**, non
intra-tour.

### `foldseek_results.tsv` — similarité de **forme**, contre SwissProt et PDB structuraux

Mesures, telles que le README les définit :

- `alntmscore`, `qtmscore`, `ttmscore` : **TM-score** de l'alignement, de la requête, de la cible.
  **Échelle [0, 1]**, 1 = structures identiques. Observé 0,19 … 0,99.
- `lddt` : Local Distance Difference Test sur la région alignée, **échelle [0, 1]**. Observé
  0,30 … 0,98.
- `prob` : probabilité que l'alignement soit correct, **échelle [0, 1]**. Observé 0,02 … 0,999.
- `evalue` : E-value. **Voir la réserve du §1.9** — les valeurs observées ne descendent pas sous
  0,19, ce qui ne correspond pas à l'usage attendu de cette grandeur.
- `fident` : identité de séquence sur l'alignement structural, [0, 1].
- `bits`, `alnlen`, `mismatch`, `gapopen`, `qstart/qend/tstart/tend` : score de bits et coordonnées.

Contre quoi : **deux bases structurales**, chacune dans son bloc de colonnes suffixées. SwissProt
(modèles AlphaFold, cibles de la forme `AF-P13387-F1-model_v4`, 98 cibles distinctes pour 393
designs) et PDB (assemblages, `3u7u-assembly5.cif.gz_E`, 121 cibles distinctes). Les structures
interrogées sont les prédictions AlphaFold2 des designs, chaîne par chaîne (`query_*` porte le nom
du design suffixé de la chaîne). Une ligne par design : **le meilleur appariement dans chaque base**,
et non l'ensemble des appariements.

Les deux fichiers mesurent donc une **proximité à des protéines connues**, l'un en séquence, l'autre
en forme. Ni l'un ni l'autre ne mesure la liaison, et ni l'un ni l'autre ne mesure la redondance
interne du jeu.

---

## 7. Question 5 — effectifs, tour par tour

### Tour 1 — 202 designs présents

Dont **1 témoin** (`Cetuximab_scFv`, sans auteur ni métrique *in silico*) : 201 designs soumis.

| codage de liaison | classe positive | classe négative | non classables |
|---|---|---|---|
| **A.** `result.kd` renseigné, seuil `KD ≤ 1·10⁻⁵` **inclusif** | **7** | 1 (`kd` = 2,29·10⁻⁵) | 194 sans `kd` |
| **A bis.** même colonne, seuil **strict** `KD < 1·10⁻⁵` | **5** | 1, **+ 2 censurés à 1,0·10⁻⁵** | 194 |
| **B.** `replicate.binding` agrégé, un `True` suffit | **6** (+ 2 `weak`) | 119 `False` partout | 55 non exprimés, **20 discordants** |
| **C.** `nc_adjusted_expression` agrégé | 127 exprimés | — | 55 non exprimés, 20 discordants |

Les codages A et B **ne désignent pas la même classe positive** : 7 ou 8 designs selon A, 6 ou 8
selon B. Le croisement B × C est sans recouvrement : tous les liants sont exprimés, tous les non
exprimés sont `unknown`.

Designs avec mesure expérimentale exploitable, au sens « expression attestée sur au moins un
réplicat » : **147** (6 liants + 2 liants faibles + 119 non liants + 20 discordants), soit 72,8 %.
Au sens strict « expression attestée sur tous les réplicats » : **127**.

Disponibilité des classeurs par classe (codage A) :

| colonne | liants (7) | non-liant `kd` > seuil (1) | sans `kd` (194) |
|---|---|---|---|
| `pae_interaction` | 6 présents, 1 absent | 1 présent | 194 présents |
| `plddt` | 6 présents, 1 absent | 1 présent | 194 présents |
| `similarity_check` | 4 présents, 3 absents | 0 présent | 70 présents, 124 absents |

L'unique absence de `pae_interaction` et `plddt` tombe **dans la classe positive** : c'est
`Cetuximab_scFv`. Retirer le témoin retire un liant sur sept.

### Tour 2 — 402 designs présents

Dont **2 témoins** (`Cetuximab_scFv`, `Human_EGF`, tous deux `binding = true`, tous deux sans
métrique *in silico*, tous deux absents de DE-STRESS et de Foldseek) : 400 designs soumis — le
nombre que le README annonce.

| codage de liaison | classe positive | classe négative | non classables |
|---|---|---|---|
| **D.** `result.binding` | **55** `true` | **325** `false` | 22 `unknown` (= non exprimés) |
| **E.** `result.kd`, seuil `KD ≤ 1·10⁻⁵` inclusif | **55** | 0 au-dessus du seuil | 347 sans `kd` |
| **E bis.** seuil strict `KD < 1·10⁻⁵` | **46** | **9 censurés à 1,0·10⁻⁵** | 347 |
| **F.** `binding_strength` ≠ `none` et ≠ `unknown` | **55** (4 `strong`, 27 `medium`, 24 `weak`) | 325 `none` | 22 `unknown` |

Les codages D, E et F concordent **exactement** sur les mêmes 55 designs. Seul le choix d'un seuil
strict les sépare, et il ne sépare que les 9 censurés.

Designs avec mesure expérimentale (exprimés, donc passés à l'essai de liaison) : **380 sur 402**
(94,5 %). Rapport liants / non-liants : **55 / 325**, soit une prévalence de 14,5 % sur les 380
testés — cohérente avec le repère historique de ≈ 13 % que le §3 du protocole classe
`repere_historique`.

Disponibilité des classeurs par classe (codage D) :

| colonne | `true` (55) | `false` (325) | `unknown` (22) |
|---|---|---|---|
| `pae_interaction`, `plddt`, `iptm`, `esm_pll` | 53 présents, **2 absents** | 325 présents | 22 présents |
| `similarity_check` | 46 présents, 9 absents | 184 présents, 141 absents | 22 présents |
| DE-STRESS (2 fichiers) | 53 présents, **2 absents** | 325 | 22 |
| Foldseek | **53 présents, 2 absents** | **318 présents, 7 absents** | 22 présents |

Les 2 absences systématiques sont les deux témoins, **tous deux dans la classe positive**. Les
retirer fait passer la classe positive de 55 à 53, soit −3,6 % de l'effectif positif.

Les 7 designs absents de Foldseek mais présents dans DE-STRESS sont **tous `binding = false`** :
cinq `jakublala.*` et deux designs dont le nom se termine par `.pdb_A` ou est tronqué. La perte de
couverture Foldseek touche donc 2,2 % de la classe négative et 3,6 % de la classe positive — proche,
mais pas symétrique.

### Récapitulatif des effectifs utiles au calcul de l'AUC minimale détectable

| | R1 | R2 |
|---|---|---|
| designs présents | 202 | 402 |
| dont témoins hors compétition | 1 | 2 |
| designs exprimés (mesure de liaison tentée) | 147 au sens large, 127 au sens strict | 380 |
| non exprimés (rang le plus mauvais, §8.1) | 55 (+ 20 discordants) | 22 |
| classe positive selon le codage retenu | **5 à 8** | **46 à 55** |
| classe négative selon le codage retenu | 119 à 194 | 325 à 334 |
| prévalence sur les designs testés | 4,1 % à 5,4 % | 12,1 % à 14,5 % |

**R1 compte entre 5 et 8 liants.** C'est l'effectif qui gouvernera la largeur de l'IC, et le §9.3 du
protocole l'a anticipé : « sur un tour où les liants se comptent en unités, les rééchantillonnages
de cette strate sont très peu diversifiés ». Le chiffre est ici de l'ordre de la demi-douzaine. Le
bootstrap stratifié conservant les effectifs, la strate positive de R1 ne pourra produire qu'un
nombre très restreint de compositions distinctes.

---

## 8. Question 6 — README et LICENSE

### Provenance et définitions, selon les README

Les deux README documentent : la provenance des designs (soumissions à la compétition EGFR
d'Adaptyv Bio, R1 sur `design.adaptyvbio.com`, R2 sur `foundry.adaptyvbio.com/competition`, en
partenariat avec Polaris et Dimension), la définition de `PAE_interaction`, `pLDDT`,
`similarity_check`, et le protocole expérimental complet : conception et optimisation de l'ADN,
synthèse protéique en système acellulaire, essai de liaison par **interférométrie en biocouche
(BLI)**, cinétique multi-cycle, duplicats, ajustement global 1:1 par réplicat analysé
indépendamment, et analyse à l'équilibre en repli lorsque le signal est trop faible ou la cinétique
trop rapide.

Différences de conditions entre les tours, écrites aux README : concentrations d'antigène **316,2 nM
à 10 nM** en R1 contre **1000 nM à 10 nM** en R2 ; tampon **PBS-T + 0,02 % BSA** en R1 contre
**HBS-T + 0,5 % BSA** en R2. L'ajustement global est explicitement dit « global » en R1 et
simplement « 1:1 » en R2. **Ce sont trois raisons supplémentaires, documentées, de ne pas réunir les
deux tours** — le §9.1 l'interdit déjà sur la foi du règlement et du taux de touche ; les conditions
de mesure le confirment.

R1 documente en plus la distinction `expression` / `nc_adjusted_expression` (§4 ci-dessus) et le flux
HADDOCK 3 du `.xlsx`, en notant que « quelques candidats n'ont pas produit de sortie » — les 8 lignes
vides retrouvées. R2 documente `ipTM`, `ESM2 PLL` (modèle `esm2_t33_650M_UR50D`, non normalisée),
Foldseek, DE-STRESS, et un **coefficient de neutralisation** dont les données ne sont pas dans
`results/` mais dans une archive S3 externe — donc **hors des fichiers acquis ici**, et hors portée
du §9.2 qui n'autorise que les deux dépôts épinglés.

**Ce que les README ne définissent pas** : les colonnes `kd`, `kon`, `koff`, `binding`,
`binding_strength`, `confidence`, `expression` (ses niveaux `low`/`medium`/`high`), ni **aucune
unité**. Le terme `weak` de la colonne `binding` de R1 n'est documenté nulle part ; `distance` dans
`r2/sequence_similarity.csv` non plus. Les critères qui font passer `binding` de `false` à `true`, et
qui attribuent `strong`/`medium`/`weak`, ne sont **pas écrits** : ils doivent être déduits des
données ou laissés en l'état. Le seuil de 0,02 µg/mL est en revanche écrit, et c'est lui qui fonde la
distinction exprimé / non exprimé.

### Licences

Les deux `LICENSE.md` sont **identiques** au mot près (deux différences : une faute de frappe
`obligatoins` en R2, et un retour à la ligne final). Les deux portent le même double régime, énoncé
en première ligne :

> « The contents of this repository are licensed under the **ODbL** (data) and **apache 2** (code)
> respectively. »

Le fichier contient ensuite le texte intégral de l'**ODC Open Database License (ODbL) v1.0**, puis
celui de la **licence Apache 2.0**. Une adresse de contact est donnée pour « une licence d'usage
commercial sans les obligations » de l'ODbL ; elle est **expurgée** dans les deux `LICENSE.md`
(`igor@COMPANYNAME.com`), alors que le README de R2 donne l'adresse réelle du domaine Adaptyv.

**Ce que l'ODbL permet, pour l'usage prévu ici.** Partager, modifier et utiliser la base. Les
obligations portent sur deux objets distincts, et la distinction est celle qui décide :

- une **Produced Work** — « a work (such as an image, audiovisual material, text, or sounds)
  resulting from using the whole or a substantial part of the Contents (via a search or other query)
  from this Database » — doit porter une **mention de provenance** : « You must include a notice
  associated with the Produced Work reasonably calculated to make any Person that uses, views,
  accesses, interacts with, or is otherwise exposed to the Produced Work aware that Content was
  obtained from the Database […] and that it is available under the terms of this License ». Elle
  n'est **pas** soumise au partage à l'identique ;
- une **Derivative Database** — la base elle-même modifiée, ou un extrait substantiel redistribué —
  déclenche en revanche la clause de **partage à l'identique** : si elle est rendue publique, elle
  doit l'être sous l'ODbL (ou une licence compatible), et le code source de tout usage sous forme
  technologiquement restreinte doit être rendu disponible.

**Application au protocole 08.** Un verdict d'AUC, un intervalle de confiance, un tableau
d'effectifs, un rapport comme celui-ci : ce sont des **Produced Works**. Leur publication est
permise, à la condition expresse de porter la mention de provenance et de licence. Si en revanche
une version retraitée des fichiers — jeu étiqueté, colonnes recodées, tour réuni — est **publiée**,
elle constitue une Derivative Database et doit l'être sous ODbL.

**Rien dans l'ODbL ne restreint l'usage interne**, publication ou non : la licence ne s'active qu'au
moment où un travail dérivé est diffusé publiquement. L'exploitation dans le dépôt, les calculs, le
verdict consigné au journal ne demandent aucune autorisation supplémentaire. Le `MANIFESTE.json`
prévu au §9.2 est le bon emplacement pour la mention de provenance ODbL, et le verdict du §6 devra
la porter s'il est publié.

**Réserve, et elle est réelle** : l'ODbL est une licence de base de données, dont l'applicabilité et
la portée exacte de la notion de « substantial part » relèvent du droit, non de cet inventaire. Je
rapporte ce que le texte de la licence dit ; je ne tranche pas sa qualification juridique.

---

## 9. Récapitulatif des asymétries R1 / R2

Rangées par conséquence sur ce qui peut être évalué.

1. **Socle commun de classeurs réduit à deux colonnes** : `pae_interaction` et `plddt`. `iptm`,
   `esm_pll`, DE-STRESS et Foldseek n'existent qu'en R2 ; HADDOCK 3 n'existe qu'en R1. La liste du
   point 3 du §9.4 ne peut donc **pas** être la même pour les deux tours, et le protocole le prévoit
   déjà puisqu'il juge chaque colonne séparément et chaque tour séparément.
2. **`pae_interaction` n'est pas la même grandeur d'un tour à l'autre** : 2 modèles / 5 recyclages /
   sans gabarits en R1, contre 5 modèles / 3 recyclages / 3 graines / avec gabarits en R2. Le nom est
   identique, le producteur est le même programme, les paramètres diffèrent. Comparer les deux AUC
   entre tours serait comparer deux colonnes homonymes.
3. **L'étiquette de liaison vit à un niveau différent** : design en R2, réplicat seulement en R1.
   R1 exige une règle d'agrégation réplicat → design que R2 n'exige pas.
4. **L'échec d'expression est porté par une colonne différente** : `nc_adjusted_expression = none`
   en R1 (absente de R2), `expression = none` en R2 (jamais `none` en R1).
5. **La colonne `binding` de R1 a quatre valeurs** (`True`, `False`, `unknown`, `weak`) contre trois
   en R2 (`true`, `false`, `unknown`), et la casse diffère. `weak` est un troisième état de liaison
   non documenté, qui en R2 est séparé dans `binding_strength`.
6. **20 designs R1 ont des réplicats discordants** sur l'expression et la liaison. R2 n'a aucun cas
   de ce type : ses 22 non exprimés le sont sur tous leurs réplicats.
7. **Les bases de similarité de séquence diffèrent**, et R2 interroge en plus les séquences du
   tour 1 : 53 designs R2 ont pour plus proche voisin un design R1. La similarité n'est pas mesurée
   contre le même univers.
8. **Les témoins sont dans les tableaux** : 1 en R1, 2 en R2, tous classés liants, tous dépourvus de
   métriques *in silico*. Ils sont une fraction non négligeable de la classe positive de R1.
9. **Les conditions expérimentales diffèrent** : gamme de concentrations et tampon.
10. **Le nombre de réplicats diffère** : jusqu'à 4 en R1, jusqu'à 3 en R2.

---

## 10. Ce que cet inventaire établit, et ce qu'il ne tranche pas

### Établi

- Les cinq points du §9.4 reposent sur des colonnes qui **existent** : il n'a pas fallu inventer de
  nom. Le point 2 en particulier a une réponse, et elle est **positive dans les deux tours**.
- Le point décisif de l'exercice — un non exprimé et un exprimé sans liaison détectable se
  présentent-ils comme la même absence de valeur ? — **se résout**. Dans `kd` seule, oui : les deux
  cas donnent une cellule vide. Mais une colonne d'étiquette tierce les sépare sans ambiguïté dans
  chaque tour : `expression` + `binding` en R2, `nc_adjusted_expression` + `binding` en R1 au niveau
  du réplicat. La coïncidence est exacte, non approchée, dans les deux tours.
- Le point 4 du §9.4 (analogue de similarité de séquence) **n'a pas de matériau direct** dans les
  fichiers acquis : aucune matrice de similarité design × design n'y figure. Le calculer exigerait
  de produire cette matrice depuis les colonnes `sequence`, qui sont complètes dans les deux tours
  (202 et 402 séquences, 0 manquant).
- La licence **permet** de publier un verdict dérivé, sous réserve de mention de provenance.

### Non tranché — options rapportées, décision au journal

| # | Décision | Options relevées |
|---|---|---|
| 1 | Définition du liant | étiquette `binding` ; seuil sur `kd` ; les deux côte à côte |
| 1 bis | **Les 11 valeurs censurées à exactement 1,0·10⁻⁵ M** | inclure (seuil inclusif, coïncidant avec la borne de censure) ; exclure du dénominateur ; seuil strict sous la borne |
| 1 ter | La valeur `weak` de `binding` en R1 (2 designs) | liant ; non liant ; écarté |
| 1 quater | Le design R1 à `kd` = 2,29·10⁻⁵ mais `binding = True` | les deux codages le classent différemment |
| 2 | Agrégation réplicat → design en R1 | un `True` suffit ; majorité ; unanimité |
| 2 bis | **Les 20 designs R1 à réplicats discordants** | exprimés non liants ; non exprimés ; rang le plus mauvais |
| 3 | Liste des colonnes évaluées, par tour | socle commun à 2 colonnes, ou liste propre à chaque tour |
| 3 bis | Les témoins (1 en R1, 2 en R2) | conservés ; retirés — ils sont liants et sans métrique |
| 3 ter | Designs non couverts par DE-STRESS / Foldseek | la population d'évaluation diffère par colonne |
| 3 quater | `evalue_*` de Foldseek, étendue incohérente avec sa définition | ne pas évaluer avant élucidation |
| 3 quinquies | `similarity_check` absente = « aucun appariement » | ce n'est pas une donnée manquante au sens du §8.1 |
| 4 | Analogue de similarité de séquence | à produire depuis les colonnes `sequence` ; rien d'utilisable en l'état dans les fichiers |
| 5 | Champs du manifeste | les empreintes et effectifs de ce rapport en fournissent la matière ; l'unité molaire de `kd` doit y figurer comme **déduite**, non lue |

Aucun de ces points n'est levé ici. Le passage du statut `redaction` à `gele` est une décision
distincte, et le §9.4 exige qu'elle soit datée au journal des décisions, après levée des cinq points
et **avant** tout calcul.
