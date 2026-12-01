# Étape 8 — Validation externe sur un jeu de designs protéiques

| | |
|---|---|
| Version | 0.15.0 |
| Statut | **GELÉ** depuis le 2026-12-01, décision de Djamal Lasri — le gel est **opposable**. Les décisions et les valeurs opérationnelles ne se modifient plus ; voir §11 pour la distinction entre un bogue et un amendement. La convention est celle de l'étape 7 : **c'est le statut qui porte le gel, pas un numéro en 1.0.0** |
| Date de rédaction | 2026-11-29 |
| Dernière modification | 2026-12-01 — **passage à `gele`**, décision datée au journal, le vérificateur d'historique ajouté aux conditions |
| Gel associé | `protocoles/08_validation_externe.gel.json` |
| Gel — version | 0.15.0 |
| Gel — SHA-256 | `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` |
| Gel — empreintes remplacées | 0.14.0 `f0a28c455a9fccfb9ff5d245ec74bf7798afc290f308b957793e395c0f35e570` · 0.13.0 `1ca0784cb56ecfb9640a35ed1238246cf4a7717885fabfd593de57bf837726af` · 0.12.0 `34ad0a79497951992ac1be95bf556a75d512809af17170e7c9c46d3a92381e6c` · 0.11.0 `bf7ca7f096984dda7bb869c622cc8b857a68ab36753ca47768bfacb7457ed673` · 0.10.0 `da95aa1099f6723ad9e10ce405d0a575480f3acfb1060c2e7f9b46a4797ad5e8` · 0.9.0 `09458c7abe0763ef3dd58473b70b41731521fe739e9673c5cd1e0528c80fe360` · 0.8.0 `9cf656b0834ffa79c761d746a2c5b85b5c3155c6d4d12ac2537adf8594ce9e1f` · 0.7.0 `0093a29029dd84bcb4537fa262bbb36ad57e0f1185e8bdc1653fda527f0621de` · 0.6.0 `d69e4458aac599cf89648903607baa880ba719d0acc278c55e445d0e04f299e9` · 0.5.0 `3124c391ff357d0689bb948bb7828e053d5c821329efed3e17f7d3329bb3c04a` · 0.4.0 `305ac66443a86240772cf5e099ad335d7b1caf86d8f0f9196f978858c1f1128f` · 0.3.0 `88ea94f883c93c0e0f719407f8d9e8b3f51b6c5eac46282e58cb7749e5cc5079` · 0.2.0 `2acbcf4af7f21bb97a7f06c80dd144fa2ae225612413d8dec9af52398d3d61dd` · 0.1.0 `f0f137f4b83f60815e23dfce0012534808581db727f8ab40504a18379d0924a3` |
| Inventaire source des levées | `journal/inventaire_adaptyv_egfr.md`, du 2026-11-29 |
| Manifeste | `data/reference/adaptyv_egfr/MANIFESTE.json`, écrit le 2026-11-29 |
| Hérite de | `protocoles/07_validation.gel.json` v0.9.0, SHA-256 `3b8f94a989d9f1a55cbf101baefa2ae8dd02814aee3b9c09a7655b8e72ad8ca2` |

---

## 0. Portée et règle de gel

Ce document fixe un protocole d'évaluation **distinct** de celui de l'étape 7, sur un jeu externe de designs protéiques issu de la compétition EGFR d'Adaptyv Bio (deux tours). Il est écrit **avant tout inventaire du jeu et avant tout calcul**, pour la même raison que l'étape 7 l'a été avant les étapes 1 à 6 : un protocole ajusté au vu des chiffres qu'il doit juger ne juge plus rien.

**Ce qu'il réutilise.** La couche de métriques et d'incertitude de l'étape 7 — `src/criblage/validation/` — est appelée telle quelle. Trois blocs du gel 07 sont importés **verbatim** : la métrique primaire, l'interdiction de promouvoir une métrique secondaire, et l'intégralité du bloc d'incertitude. L'empreinte du gel 07 est inscrite ci-dessus et consignée dans le gel 08 : elle épingle l'héritage, de sorte qu'une évolution du gel 07 soit détectable et impose un réexamen, plutôt qu'un ajustement silencieux.

**Ce qu'il ne touche pas.** Ni `07_validation.md`, ni `07_validation.gel.json`, ni `protocoles/07_validation.sha256`, ni aucun module de `src/criblage/`. L'étape 7 est gelée depuis le 2026-09-25 ; le présent protocole s'y appuie sans y toucher.

**Point d'entrée.** Les valeurs opérationnelles sont dans `08_validation_externe.gel.json`. Le code les lit et ne les recalcule pas. `scripts/08_valider_externe.py` existe **depuis la version 0.6.0** et a été **mis en conformité avec les neuf amendements en version 0.7.0** : il ne porte plus aucune clause `TODO(AMBIGUITE-nn)`. Il **n'a jamais été exécuté au-delà du contrôle de statut** — le gel étant en `redaction`, il sort en `GEL_PROVISOIRE`, ce qui est le seul comportement vérifié.

#### Le point d'entrée CALCULE — constat du 2026-12-01

> **Le corps de l'évaluation est écrit.** Les dix points de l'assemblage sont écrits, et le graphe d'appels **ne laisse plus aucune fonction morte** : les **51** fonctions de `scripts/08_valider_externe.py` sont atteignables depuis `principal()`, `evaluer_colonne` et `evaluer_temoin` comprises, et `principal()` **rend une `Conclusion`**.

Établi sans calculer : graphe d'appels — **51 définies, 51 atteignables** — et comparaison **statique** des champs produits à `sorties.champs` : **24** champs par colonne, **39** par tour, union de **63**, exactement égale aux **63** du gel, **sans manquant ni surnuméraire**.

> **Le corps est écrit et n'a JAMAIS été exécuté.** Le gel est en `redaction`, donc le contrôle de rang 2 lève `GEL_PROVISOIRE` avant tout calcul. **Aucune AUC n'a été calculée sur ce jeu, et aucun `verdict.json` n'existe.**

**Ce qui reste au passage à `gele`** — et ce n'est plus l'écriture du corps :

1. **la décision datée elle-même**, consignée dans `journal/decisions.md`, qui n'est jamais une conséquence automatique de ce qui précède ;
2. **le passage de `scripts/verifier_gel_08.py`**, code retour 0, condition inscrite en version 0.11.0.

**Ce que ce constat ne dit pas.** Il ne dit pas que le corps est **juste**, seulement qu'il est écrit et complet au sens du graphe d'appels et des champs de sortie. Il n'a jamais tourné : son exactitude n'est établie que pour ce qui est vérifiable sans calculer — les quatorze effectifs, les 26 et 50 colonnes résolues et orientées, les 63 champs. **Tout ce qui dépend d'une AUC reste non éprouvé.**

**Ce qui a été remplacé, et pourquoi dans le même commit.** La version 0.8.0 portait une section « le point d'entrée ne calcule pas encore » et une liste de dix points restant à écrire. Elle disait vrai du 2026-11-30 au 2026-12-01. **La laisser en place aurait fait réacquérir au dépôt une affirmation fausse** — exactement le défaut corrigé le 2026-11-30, en sens inverse. Le bloc du gel est donc **renommé** `point_d_entree_calcule`, pour que l'ancien énoncé ne puisse pas être lu comme encore valide, et la section est remplacée ici dans le même commit. **L'entrée de journal du 2026-11-30 n'est pas réécrite.**

#### Les quatre contrôles, ordonnés — amendés en version 0.7.0

> **L'ordre est normatif, non indicatif.**

1. recalcule le SHA-256 du **fichier de gel** et le compare à celui inscrit à l'en-tête ci-dessus ; en cas d'écart, sortie en `INTEGRITE` ;
2. **refuse de s'exécuter tant que `statut != "gele"`**, et sort en code `GEL_PROVISOIRE` ;
3. recalcule le SHA-256 du **présent document** et le compare à `protocoles/08_validation_externe.sha256` ; en cas d'écart, sortie en `INTEGRITE` ;
4. recalcule le SHA-256 de **chaque fichier de données déclaré au manifeste** et le compare à la valeur qui y figure ; un fichier absent sort en `DONNEE_INTROUVABLE`, un fichier d'empreinte différente en `INTEGRITE`.

**Pourquoi cet ordre.** Le contrôle de statut est au rang 2 et non au rang 1 : l'empreinte du gel est vérifiée **avant**, de sorte qu'un gel altéré soit détecté même s'il se déclare `redaction`. Et les empreintes de données viennent **après** le statut, pour qu'un passage interdit n'ait pas à lire les données pour être refusé.

**Ce qui a été corrigé.** La version 0.6.0 énumérait quatre points dont le troisième — « n'écrit jamais de résultat partiel silencieux » — **n'est pas un contrôle ordonné**, et dont la liste **omettait le contrôle d'intégrité des données**, alors que `echec_si_source_introuvable` et `substitution_silencieuse_interdite` l'exigent. La liste et les contrôles effectifs ne concordaient pas.

#### Jamais de résultat partiel silencieux — propriété générale, non contrôle ordonné

S'il ne peut pas conclure, le script sort en code retour **non nul** et n'écrit **aucun** `verdict.json`, même tronqué. Cette propriété **ne s'exerce pas à un rang de la liste** : elle vaut à tout instant de l'exécution, et elle est assurée par l'enveloppe `executer` de `src/criblage/erreurs.py`, qui refuse toute sortie en 0 sans `Conclusion` explicite. La compter parmi les contrôles ordonnés laissait croire qu'elle était vérifiée une fois, à un moment donné ; elle est **structurelle**, et c'est plus fort.

Les codes retour sont ceux du gel 07, repris sans modification, y compris la convention `0 = CONCLU` et l'ordre de gravité. Aucun code nouveau n'est créé.

#### Déclaration préalable au registre — obligation adoptée en version 0.7.0

L'obligation du §10.6 de l'étape 7 est **adoptée**, et l'adoption est **explicite malgré le statut hors étalonnage**. Chaque passage de l'étape 8 est déclaré **préalablement** à `journal/evaluations.md`, avec la version du gel, les empreintes du gel et du protocole, la graine et le tour visé.

**Motif.** Déclarer un passage avant de le lancer **ne dépend pas de l'étalonnage**. Ce que la déclaration préalable empêche, c'est de lancer plusieurs passages et de ne consigner que celui qui arrange — et ce risque existe à l'identique sur un jeu hors étalonnage. La clause protège contre une **pratique**, non contre une catégorie de cible.

La séparation des rôles de l'étape 7 est conservée : **le script de validation ne doit pas écrire sa propre autorisation.** `08_valider_externe.py` **lit** le registre et refuse en `DISCIPLINE` si le passage n'y est pas déclaré ; il n'y écrit jamais. L'adoption ne fait pas entrer ce jeu dans le bloc `cibles` du gel 07 et ne touche pas à la clause hors étalonnage : ce qui est adopté est une **discipline de consignation**, rien de plus.

#### Lecture du classeur `.xlsx` — contrainte inscrite au gel en version 0.7.0

`predicted_binding_metrics.xlsx` se lit par **`zipfile` et `xml.etree` de la bibliothèque standard**. **Aucun lecteur xlsx n'est disponible** dans l'environnement du projet — ni `openpyxl`, ni `xlrd`, vérifié à l'inventaire — et l'installation d'un paquet est **interdite**.

La contrainte est inscrite **au gel et non dans un commentaire de code** : laissée dans un docstring, elle n'empêcherait pas une réimplémentation d'installer un lecteur, c'est-à-dire de **violer le gel en croyant seulement choisir une bibliothèque**.

Les cellules de formule sont rendues par leur **valeur en cache**, non recalculée — et c'est déclaré parce que c'est une limite : si la valeur en cache était périmée, le script la lirait sans le savoir. Les quatre colonnes concernées (`experiment_id`, `complete`, `best_model_path`, `candidate_fasta_line`) **ne sont aucune d'elles une colonne évaluée**, de sorte qu'aucune valeur en cache n'entre dans une AUC. Le classeur n'emploie que `numFmtId` 0 et 2 : **aucun format de date**, donc aucune date sérielle à interpréter.

Toute modification du présent document ou du gel 08 est datée dans `journal/decisions.md`, avec incrément de version, et s'accompagne de la mise à jour de `protocoles/08_validation_externe.sha256`. Les versions antérieures ne sont pas réécrites.

---

## 1. Question posée

Une métrique *in silico*, calculée sur un design protéique avant toute manipulation, sépare-t-elle les designs **liants** des **non-liants** mieux que le hasard, sur les designs effectivement testés en laboratoire par Adaptyv Bio ?

La question est modeste et elle est posée comme telle. Il n'y a pas de référence publiée à battre : la seule référence de décision est l'AUC = 0,5 du hasard. Franchir cette barre n'établit qu'une séparation non nulle — pas une utilité pratique.

**Ce que l'exercice vaut.** Il éprouve la couche de métriques et d'incertitude de l'étape 7 sur un jeu d'une tout autre nature — des séquences, pas des molécules ; une mesure expérimentale de liaison, pas une étiquette de jeu de référence. C'est une extension de la portée de l'outil, qui est l'objet du projet.

---

## 2. Hors étalonnage — clause explicite

Ce jeu **n'entre jamais** dans le bloc `cibles` du gel 07, et n'y sera pas ajouté.

> Son verdict **ne participe pas** à la règle de décision globale de l'étape 7 : il n'est pas un terme de son test intersection-union. Il ne peut **ni valoir** une RÉUSSITE sur `aces` ou `casp3`, **ni en empêcher** une.

Une SEPARATION_ETABLIE ici ne compense aucun ÉCHEC là-bas ; une NON_ETABLIE ici ne retire rien à une RÉUSSITE là-bas.

**Motif.** Le critère de réussite du projet a été arrêté avant les calculs, sur deux cibles nommées et deux références publiées. Y adjoindre après coup un troisième jeu, choisi plus tard et dépourvu de référence opposable, déplacerait la barre après avoir commencé à voir des chiffres. C'est exactement ce que la discipline du projet interdit. Le présent protocole est donc une **évaluation parallèle, déclarée comme telle**.

---

## 3. Statut des références externes — aucune opposable

**Aucune référence externe n'est opposable sur ce jeu.**

Les critères d'opposabilité du §2 de l'étape 7 sont au nombre de quatre. Les **critères 2 et 3 sont hors d'atteinte** : à la connaissance établie à la date de rédaction, il n'existe **aucune AUC publiée produite par un programme nommé** sur ce jeu, et donc aucune métrique définie sans ambiguïté à laquelle comparer. Il n'y a rien à quoi opposer un intervalle de confiance.

**Taux de touche annoncés par Adaptyv** — environ **3 %** au tour 1, environ **13 %** au tour 2 — statut **`repere_historique`** : cités au verdict à titre de contexte, **jamais utilisés comme seuil**.

Motif du déclassement, au-delà de l'application de la règle générale de l'étape 7 : un taux de touche est une **prévalence**, pas une mesure de pouvoir de classement. Il dépend du règlement du tour, de la sélection des designs soumis et du seuil de liaison retenu, et ne se compare pas à une AUC. L'écart entre les deux tours est lui-même une raison de ne pas en faire un seuil : il mesure un changement de règlement autant qu'un changement de qualité.

Les deux valeurs sont consignées **avec leur source exacte** au manifeste avant tout calcul. Une valeur de repère non sourcée est retirée du verdict plutôt que citée de mémoire.

---

## 4. Métriques

- **Primaire : AUC ROC.** Importée verbatim du gel 07. Une seule métrique décide.
- **Secondaires, sans pouvoir décisionnel :** EF 0,5 % / 1 % / 5 %, BEDROC (α = 20 et α = 80,5), `logauc_0.1pct`. `promotion_metrique_secondaire_interdite: true`.

#### `logauc_0.1pct` — borne établie, et une erreur de lecture consignée

**La borne réelle est 0,001, soit 0,1 %**, établie par lecture directe du code : `LOGAUC_BORNE = 0.001` dans `src/criblage/validation/metriques.py`, avec `LOGAUC_DECADES = 3.0` et `LOGAUC_HASARD_PCT = 14.462`.

> **Le nom était déjà juste, et mon signalement de l'étape C1 était une erreur.** `logauc_0.1pct` désigne la **borne inférieure d'intégration**, 0,001 = 0,1 %, et non un logAUC « à 0,1 % ». Il porte donc **déjà** la borne que la fonction emploie. Le glossaire du gel 07 documentait la convention exacte dans ces termes : « logAUC ajusté sur trois décades, borne 0,001 ». **Aucun renommage n'a lieu**, et le retrait de la métrique — que l'amendement prévoyait si la borne n'était pas établissable — n'a pas lieu non plus : elle l'est, par lecture d'une constante nommée. L'erreur est consignée plutôt que corrigée en silence.

**La grandeur rendue n'est pas une AUC.** C'est un **pourcentage ajusté** : la fonction retranche le logAUC de la courbe aléatoire (14,462 %), de sorte que **le hasard y vaut 0 et non 0,5**.

> **Conséquence : la règle de décision du §6 ne s'applique JAMAIS à cette métrique.** Son hasard n'est pas à 0,5 et sa valeur n'est pas une AUC ; lui appliquer le seuil de 0,5 serait une **faute d'unité**. Elle est rapportée de façon **descriptive**, sans pouvoir décisionnel.

#### L'EF à 0,5 % est dégénéré sur R1, et c'est inscrit d'avance

Sur R1, la population d'évaluation compte 127 designs. L'EF à 0,5 % y retient `ceil(0,005 × 127) = 1` design : la métrique est **définie mais porte sur une seule observation**, et sa valeur ne distingue rien. Le fait est inscrit ici plutôt que découvert au verdict. La métrique est conservée, étant sans pouvoir décisionnel, et sa dégénérescence est rapportée à côté d'elle.

### Quatre métriques secondaires de l'étape 7 sont retirées

`ecart_deduplication_auc`, `ecart_deduplication_ef`, `ecart_deduplication_logauc`, `auc_ponderee_par_grappe`.

**Elles sont chimiques par construction.** Les trois écarts de déduplication mesurent l'effet de doublons définis par InChIKey — notion qui n'existe pas pour une séquence d'acides aminés. L'AUC pondérée par grappe repose sur un regroupement Tanimoto ECFP4 ≥ 0,7, c'est-à-dire sur une empreinte de structure moléculaire inapplicable à un design protéique. Les transposer par analogie verbale sans définir leur équivalent serait une **invention de métrique**.

Elles sont **retirées, et non laissées à zéro** : une valeur nulle se lirait comme un effet mesuré et absent, alors qu'aucune mesure n'a eu lieu.

### Les trois lignes de base chimiques de l'étape 7 ne sont pas transposables

Pas d'amarrage Vina de petite molécule ; pas de ligand co-cristallisé contre lequel calculer un Tanimoto ECFP4 ; pas de propriétés physicochimiques de petite molécule à régresser. `vina_brut`, `similarite_2d` et `proprietes_seules` sont donc sans objet, et **ne sont pas remplacées par des analogues improvisés**. Elles sont en revanche **remplacées par cinq témoins triviaux propres à la séquence**, obligatoires depuis la version 0.4.0 : voir §5.

---

## 4 bis. Colonnes évaluées — point 3 levé en version 0.4.0

> Source : `journal/inventaire_adaptyv_egfr.md`, §5 pour les noms, producteurs et directions ; §2 pour les populations réelles ; §1.7 à §1.9 pour les colonnes constantes et non scalaires. **Aucun nom n'est inventé** : chacun est repris tel qu'il apparaît dans les fichiers.

**Deux listes, une par tour, arrêtées en version 0.4.0, complétées une seule fois en version 0.5.0 par les colonnes dérivées du §4bis.6, et jamais allongées ensuite.**

> Le complément de la 0.5.0 n'est pas un allongement opportuniste : il est fait **avant tout calcul**, il n'ajoute **aucune colonne distribuée**, et chaque colonne ajoutée est la version normalisée par la longueur d'une colonne **déjà présente**. Aucune grandeur nouvelle n'entre dans l'exercice ; les colonnes ajoutées posent une question différente sur les mêmes grandeurs. Le gel ne prévoit aucun autre complément.

### 4bis.1 Aucun socle commun — `pae_interaction` compte pour deux colonnes

`pae_interaction` porte le même nom aux deux tours et est traitée comme **deux colonnes distinctes**, `pae_interaction@R1` et `pae_interaction@R2`.

**Motif.** L'inventaire établit que **ce n'est pas la même grandeur**. Elle est produite par ColabFold dans les deux cas, mais avec **2 modèles, 5 recyclages, sans gabarits** et sans *initial guess* en R1, contre **5 modèles, 3 recyclages, 3 graines, avec gabarits** en R2 (inv. §5). Le nom est identique, le programme est le même, **les paramètres diffèrent** : comparer les deux AUC entre tours serait comparer deux colonnes homonymes. Le même raisonnement vaut pour `plddt` et pour `similarity_check`, dont les bases interrogées diffèrent aussi.

**Conséquence** : aucun verdict ne porte sur « une colonne, les deux tours réunis ». La séparation des tours du §9.1 s'en trouve renforcée, non seulement conservée.

### 4bis.2 Chaque colonne déclare sa population réelle

La population réelle d'une colonne est l'intersection de la population d'évaluation du tour et des designs pour lesquels la colonne est renseignée. Elle est rapportée au verdict **par colonne, jamais globalement**, avec ses effectifs par classe.

**Motif.** Les couvertures ne sont ni complètes ni symétriques entre classes. DE-STRESS manque **2** designs sur 402 en R2, Foldseek en manque **9**, et la perte n'est pas symétrique : Foldseek couvre 53 des 55 positifs et 318 des 325 négatifs, soit **3,6 % des positifs perdus contre 2,2 % des négatifs** (inv. §7). Rapporter une couverture globale masquerait cette asymétrie, et c'est exactement la **troisième forme du compteur fautif** du §12 de `REPRISE.md` : compter la bonne chose sur la mauvaise population.

Les designs manquants sont **nommés** au verdict (inv. §2). Les témoins `Cetuximab_scFv` (R1 et R2) et `Human_EGF` (R2) sont des contrôles hors compétition, de classe positive, et dépourvus de toute métrique *in silico* : ils sont donc **automatiquement** hors de la population réelle de toute colonne, sans qu'aucune règle d'exclusion ne soit nécessaire. Le verdict l'écrit, plutôt que de laisser croire que la classe positive de R2 compte 55 designs évalués quand elle en compte **53**.

### 4bis.3 Liste R1 — 26 colonnes : 14 distribuées, 12 dérivées

| colonne | fichier | producteur | direction |
|---|---|---|---|
| `pae_interaction` | `r1/results/result_summary.csv` | ColabFold/AF2, 2 modèles, 5 recyclages, sans gabarits | plus petit est mieux |
| `plddt` | idem | AF2, chaîne binder seule | plus grand est mieux |
| `bsa_best`, `bsa_mean` | xlsx, feuille `Experiments` | HADDOCK 3 | **plus grand** est mieux |
| `desolv_best`, `desolv_mean` | idem | HADDOCK 3 | plus petit est mieux |
| `elec_best`, `elec_mean` | idem | HADDOCK 3 | plus petit est mieux |
| `vdw_best`, `vdw_mean` | idem | HADDOCK 3 | plus petit est mieux |
| `total_best`, `total_mean` | idem | HADDOCK 3 | plus petit est mieux |
| `composite_score_best`, `composite_score_mean` | idem | HADDOCK 3 | plus petit est mieux |

Couverture HADDOCK : 204 lignes renseignées sur 212, dont **12 références hors compétition écartées** — la colonne porte donc au plus **192 designs** — et 8 candidats sans sortie dans ce flux, nommés à l'inv. §1.10.

**Exclusions déclarées.** Les 7 colonnes `*_std` sont des **dispersions** intra-agrégat : elles ne classent rien. Les 14 colonnes `*_min` et `*_max` sont les **extrêmes** de l'agrégat, dont la direction dépend du sens de la famille et qui n'ajoutent rien à `_best` (structure représentative) ni à `_mean` (agrégat) ; elles sont écartées pour ne pas gonfler le nombre de colonnes jugées sans information indépendante.

**Les 12 colonnes HADDOCK reçoivent chacune leur version par résidu** (§4bis.6) : `bsa_best_par_residu`, `bsa_mean_par_residu`, `desolv_*_par_residu`, `elec_*_par_residu`, `vdw_*_par_residu`, `total_*_par_residu`, `composite_score_*_par_residu`. **Soit 26 colonnes évaluées en R1 : 2 + 12 + 12.**

### 4bis.4 Liste R2 — 50 colonnes : 47 distribuées, 3 dérivées

**AlphaFold2 et ESM (4)** — `r2/results/result_summary.csv`, couverture 400/402, les 2 absences étant les témoins :

| colonne | producteur | direction |
|---|---|---|
| `pae_interaction` | ColabFold/AF2, 5 modèles, 3 recyclages, 3 graines, avec gabarits | plus petit est mieux |
| `plddt` | AF2, chaîne binder | plus grand est mieux |
| `iptm` | AF2, prédit directement — 78 valeurs distinctes sur 400, **ex aequo nombreux** | plus grand est mieux |
| `esm_pll` | ESM2 `esm2_t33_650M_UR50D`, **non normalisée par la longueur** | plus grand est mieux |

> **`esm_pll` n'est pas normalisée par la longueur**, donc mécaniquement liée à la taille du design. La version 0.4.0 se contentait de le déclarer et de laisser le témoin `longueur_sequence` l'exposer. **Cela ne suffit pas** : on saurait qu'il y a un confondant sans savoir ce qui reste quand on le retire. Depuis la 0.5.0 elle est accompagnée de `esm_pll_par_residu` (§4bis.6).

**DE-STRESS (29)** — 15 colonnes évaluées dans **chacun** des deux fichiers, qui portent les mêmes 70 noms dans le même ordre, et sont identifiées au verdict par leur fichier (`packing_density@binder_only`, `packing_density@with_egfr`) :

`packing_density` (plus grand est mieux) ; `aggrescan3d_avg_value`, `aggrescan3d_min_value`, `aggrescan3d_max_value`, `hydrophobic_fitness_per_aa`, `budeff_total_per_aa`, `budeff_steric_per_aa`, `budeff_desolvation_per_aa`, `budeff_charge_per_aa`, `evoef2_total_per_aa`, `evoef2_ref_total_per_aa`, `evoef2_intraR_total_per_aa`, `evoef2_interS_total_per_aa`, `evoef2_interD_total_per_aa`, `rosetta_total_per_aa` (**plus petit est mieux**, propensions à l'agrégation et énergies).

Les grandeurs **ne sont pas comparables terme à terme** entre les deux fichiers : `num_residues` va de 13 à 250 dans l'un et de 634 à 871 dans l'autre, le complexe incluant EGFR (inv. §1.7 et §1.8). **`evoef2_interD_total_per_aa` est constante à 0 dans `binder_only`** et n'y est donc pas évaluée — une colonne constante ne classe rien ; elle l'est dans `with_egfr`, où elle varie. **Soit 14 colonnes pour `binder_only` et 15 pour `with_egfr`.**

Jointure : les identifiants de `with_egfr` s'apparient directement ; ceux de `binder_only` portent le suffixe `_chainA` et s'apparient **après son retrait**, les deux ensembles étant alors identiques (inv. §2). Le retrait est une opération déclarée, non une correspondance approchée.

**Foldseek (14)** — `fident`, `bits`, `alntmscore`, `qtmscore`, `ttmscore`, `lddt`, `prob`, chacun dans ses deux variantes `_swissprot` et `_pdb`, **plus grand est mieux**. Couverture **393/402** : 53 positifs et 318 négatifs, **perte asymétrique**.

**Colonnes dérivées (3)**, ajoutées en version 0.5.0 — voir §4bis.6 pour le motif et le dénominateur :

| colonne dérivée | formule | brute associée | direction | population réelle |
|---|---|---|---|---|
| `esm_pll_par_residu` | `esm_pll / len(sequence)` | `esm_pll` | plus grand est mieux | 400/402 — 53 positifs, 325 négatifs |
| `bits_swissprot_par_residu` | `bits_swissprot / len(sequence)` | `bits_swissprot` | plus grand est mieux | 393/402 — 53 positifs, 318 négatifs |
| `bits_pdb_par_residu` | `bits_pdb / len(sequence)` | `bits_pdb` | plus grand est mieux | 393/402 — 53 positifs, 318 négatifs |

Elles sont **dérivées et non distribuées** : leur nom n'existe dans aucun fichier, et leur formule est inscrite au gel. La population réelle de chacune est **celle de sa brute** — le dénominateur n'ajoute aucune perte, `sequence` étant complète. **Soit 50 colonnes évaluées en R2 : 4 + 14 + 15 + 14 + 3.**

**Exclusions déclarées, communes ou propres :**

- `evalue_swissprot` et `evalue_pdb` — **écartées.** Leurs étendues, [0,1943 ; 0,9468] et [0,2321 ; 0,9731], ne contiennent **aucune valeur petite**, alors qu'une E-value de recherche structurale descend normalement de plusieurs ordres de grandeur ; le README les décrit pourtant bien comme des E-values (inv. §1.9). L'ambiguïté n'est pas levée, et une colonne dont on ne sait pas ce qu'elle mesure ne peut pas recevoir de direction déclarée. **Écartée plutôt que devinée.**
- `lddtfull_*` — écartées : listes de longueur variable dans une cellule, pas des scalaires.
- Coordonnées d'alignement (`alnlen_*`, `mismatch_*`, `gapopen_*`, `qstart/qend/tstart/tend_*`) — écartées, sans direction attendue.
- `composition_UNK` et `rosetta_yhh_planarity_per_aa` — constantes à 0 dans les **deux** fichiers DE-STRESS, évaluées nulle part.
- Les **19 sous-termes `rosetta_*_per_aa`** autres que le total — écartés : ce sont les composantes de la somme déjà évaluée, non des classeurs indépendants. Les évaluer tous aurait ajouté **38 colonnes** dont l'information est contenue dans une seule.
- Les 21 `composition_*`, les 8 `ss_prop_*`, et `mass`, `num_residues`, `charge`, `isoelectric_point` — **écartées des colonnes évaluées.** Ce sont exactement des **propriétés grossières de la séquence**, c'est-à-dire le rôle que tiennent désormais les cinq témoins triviaux du §5. Les ranger du côté du pipeline aurait fait passer un confondant pour un résultat.
- `similarity_check` — **écartée aux deux tours**, et rapportée comme **covariable descriptive**, sans AUC ni verdict. Double motif : aucune direction ne se défend *a priori* — c'est une mesure de proximité à des séquences connues, utilisée par la compétition comme règle d'éligibilité et non comme prédicteur de liaison, et le §8.2 exige une direction déclarée ; et son absence **n'est pas une donnée manquante mais une information**, le README disant qu'une valeur nulle signifie qu'aucun appariement n'a été trouvé dans aucune base (inv. §6), de sorte que sa population réelle n'est pas comparable.

### 4bis.6 Normalisation par la longueur — quatorze colonnes, pas une

> **Ajouté en version 0.5.0.** Une colonne qui est une **somme non normalisée sur les résidus** croît mécaniquement avec la taille du design : elle est confondue avec le témoin `longueur_sequence`. Pour chacune, une colonne **dérivée** normalisée est évaluée **à côté** de la brute, et les deux sont rapportées **ensemble**.

**Ce que chaque paire répond.** La brute : *ce classeur classe-t-il ?* La dérivée : *classe-t-il encore une fois la longueur retirée ?* Une brute qui sépare et une dérivée qui ne sépare plus désigne un classeur **dont le pouvoir vient de la taille du design**.

**Dénominateur : `len(sequence)`**, sur la colonne `sequence` du `result_summary` du tour.

Trois raisons, et la première est décisive. C'est le **dénominateur exact du témoin** `longueur_sequence` : la dérivée est ainsi déconfondue *contre le témoin lui-même*, non contre une grandeur approchante. Ensuite `sequence` est **complète aux deux tours** — 202 et 402 valeurs, zéro manquant (inv. §1.1 et §1.4) — alors que `num_residues` vit dans DE-STRESS, n'existe **qu'en R2**, et n'y couvre que 400 designs sur 402 : le prendre aurait fait dépendre une colonne de R2 de la couverture de DE-STRESS, **et n'aurait fourni aucun dénominateur à R1**. Enfin la PLL d'ESM2 est une somme sur les **positions de la séquence**, non sur les résidus résolus d'une structure.

> **Écart à l'instruction, déclaré et vérifié sans conséquence.** La consigne demandait `esm_pll / num_residues`. Le dénominateur retenu est `len(sequence)`. **C'est vérifié : `num_residues` de `destress_binder_only.csv` égale `len(sequence)` pour les 400 designs où les deux existent, sans un seul désaccord, et ni l'une ni l'autre n'a de valeur manquante.** Le choix ne change donc aucune valeur et ajoute deux designs de couverture. À ne pas confondre avec `num_residues` de `destress_binder_with_egfr.csv`, qui compte les résidus du **complexe** — 634 à 871 — et dont l'emploi comme dénominateur aurait été une faute.

#### Quatorze colonnes sont des sommes non normalisées, et douze sont en R1

| famille | colonnes | pourquoi extensive |
|---|---|---|
| HADDOCK `vdw`, `elec`, `desolv`, `total`, `composite_score` | 10 (`_best` et `_mean`) | énergies d'interaction, sommes sur les paires d'atomes de l'interface |
| HADDOCK `bsa` | 2 | surface enfouie, croît avec la taille |
| Foldseek `bits_swissprot`, `bits_pdb` | 2 | score de bits, croît avec la longueur d'alignement |
| ESM `esm_pll` | 1 | PLL non normalisée, somme sur les positions |

**C'était la plus grosse omission de la version 0.4.0** : le confondant y était déclaré pour `esm_pll` seule, alors qu'il touchait surtout **R1**, où **douze des quatorze colonnes évaluées** sont des sommes non normalisées.

**Deux réserves, inscrites plutôt que les familles écartées.**

- **`bsa` est sur-corrigée.** Une surface croît avec la taille plus lentement qu'un compte de résidus — approximativement comme la puissance ⅔ du volume pour un corps compact — de sorte que la division par la longueur **sur-corrige** : la dérivée décroîtra avec la taille là où la brute croissait. La paire **borne** l'effet de taille au lieu de l'éliminer. L'exclure aurait laissé un confondant non mesuré.
- **`bits` serait mieux normalisée par `alnlen_*`**, la longueur de l'alignement, que par celle de la séquence. Le gel retient quand même `len(sequence)`, pour que le dénominateur soit **unique** et soit celui du témoin contre lequel on déconfond. La correction est partielle, et c'est écrit.

**Vérifiées et non concernées** : `pae_interaction` et `plddt` sont des **moyennes** ; `iptm`, `fident_*`, `alntmscore_*`, `qtmscore_*`, `ttmscore_*`, `lddt_*`, `prob_*` sont bornées dans [0, 1] ; les familles `budeff_*_per_aa`, `evoef2_*_per_aa`, `rosetta_total_per_aa`, `hydrophobic_fitness_per_aa` **portent la normalisation dans leur nom**, DE-STRESS les divisant déjà par le nombre d'acides aminés ; `packing_density` est une densité ; `aggrescan3d_avg_value` est une moyenne, et `aggrescan3d_min_value` / `aggrescan3d_max_value` sont des **extrêmes**, qui ne sont pas des sommes.

**Le coût est assumé.** R1 passe de 14 à 26 colonnes, R2 de 47 à 50. Le prix est une **multiplicité accrue**, payée en l'écrivant : on ne gagne pas un contrôle de confondant sans payer en multiplicité, et le §4bis.7 met l'espérance à jour en conséquence.

### 4bis.7 Multiplicité : l'espérance de franchissements fortuits est inscrite

**26 colonnes jugées en R1, 50 en R2**, plus 5 témoins triviaux par tour qui ne reçoivent pas de verdict. La correction reste **aucune** (§6).

> Si **aucune** colonne ne séparait, le nombre attendu de colonnes franchissant la barre par hasard serait de **26 × 0,05 = 1,30 en R1** et de **50 × 0,05 = 2,50 en R2**.

Ces deux nombres sont inscrits **ici, avant tout calcul**, et le verdict les rappelle à côté du nombre de franchissements observés. En version 0.4.0 ils valaient 0,70 et 2,35, pour 14 et 47 colonnes : **la hausse est le prix de la déconfusion par la longueur**, inscrite dans le même mouvement que les colonnes qui la causent.

**Une dépendance déclarée.** Ces nombres comptent les colonnes comme si leurs franchissements étaient des événements distincts. **Les espérances restent exactes sous dépendance** — l'espérance d'une somme est la somme des espérances, quelle que soit la corrélation. En revanche la **variance** du nombre de franchissements en dépend, et la corrélation est forte : une brute et sa dérivée portent sur la même grandeur, les variantes `_best` et `_mean` d'une famille HADDOCK sur le même agrégat, et les deux fichiers DE-STRESS partagent 15 noms. Le nombre observé sera donc **plus dispersé** autour de son espérance que sous indépendance : voir plusieurs franchissements d'un coup est plus probable qu'un comptage naïf ne le suggère, **et moins informatif**. La variance n'est pas chiffrée, et son absence est déclarée plutôt que comblée par une hypothèse d'indépendance qui serait fausse.

**Motif.** Le refus de corriger est cohérent — aucun verdict global n'est formé. Mais l'absence de correction ne dispense pas de dire **combien de franchissements le hasard produit** : sans ce chiffre, deux ou trois colonnes franchissant la barre en R2 se liraient comme un résultat alors que c'est l'espérance sous l'hypothèse nulle. La contrepartie déclarée du refus de corriger n'est donc plus seulement « rapporter toutes les colonnes », mais **« rapporter toutes les colonnes et l'espérance de franchissements fortuits »**.

**Ce que cela n'autorise pas.** Ce chiffre ne devient pas un seuil. Il n'est pas permis de déclarer une colonne significative parce que le nombre de franchissements dépasse l'espérance du tour, ni de rejeter une colonne parce qu'il ne la dépasse pas : aucun verdict global n'est formé, et celui de chaque colonne reste celui du §6.

---

## 4 ter. Redondance du jeu — point 4 clos en version 0.4.0

**Constat de l'inventaire.** **Aucun** des deux dépôts ne contient de matrice de similarité design × design. Les deux fichiers de similarité mesurent la proximité de chaque design à des **bases externes** — `sequence_similarity.csv` par MMseqs2, `foldseek_results.tsv` par TM-score — et non la proximité des designs **entre eux** (inv. §6). Seule exception partielle : la base `first_round` de R2, où 53 designs ont pour plus proche voisin une séquence du tour 1, ce qui mesure une redondance **inter-tours**.

**Les quatre métriques chimiques restent retirées**, `auc_ponderee_par_grappe` comprise : le regroupement Tanimoto ECFP4 reste inapplicable à une séquence, et **aucune pondération de l'AUC n'est introduite**.

**Mais la redondance cesse d'être une limite non mesurée.** Mesure ajoutée, descriptive et obligatoire :

| | |
|---|---|
| mesure | similarité de **Jaccard sur les ensembles de 3-mers** : `|A ∩ B| / |A ∪ B|` |
| source | la colonne `sequence`, complète aux deux tours |
| dépendances | **aucune** — comptage d'ensembles, bibliothèque standard |
| **seuil** | **0,50, figé en version 0.4.0, et il ne bougera plus** |
| pondération de l'AUC | **aucune** |
| conditionne un verdict | **non** |

**Motif du seuil.** Un alphabet de 20 acides aminés offre 8 000 trimères possibles, quand une séquence de 100 résidus n'en porte qu'une centaine : le recouvrement attendu entre deux séquences non apparentées est faible, et une similarité de Jaccard de 0,50 désigne des séquences effectivement proches, du type variante à quelques positions près. Le seuil est **choisi avant tout calcul de redondance et avant toute AUC**.

**Ce qui est rapporté**, par tour : le nombre de designs ayant **au moins un voisin** à similarité ≥ 0,50, en valeur et en proportion de la population d'évaluation ; le même décompte **par classe** ; et, **indépendamment de tout seuil**, la distribution par quantiles de la similarité maximale au plus proche voisin de chaque design. La distribution est rapportée pour que le seuil unique ne soit pas le seul résultat : **s'il se révélait mal placé, les quantiles le montreraient sans qu'il faille le déplacer.**

#### Périmètre du voisinage — les deux mesures, déclarées en version 0.7.0

> Jusqu'en version 0.6.0 le gel comptait les designs ayant « au moins un voisin » **sans dire si ce voisin devait lui-même appartenir à la population d'évaluation**. Les deux lectures donnent des chiffres différents, et les deux sont utiles : elles sont donc **toutes deux déclarées et toutes deux rapportées**.

| | périmètre des paires | ce qu'elle décrit |
|---|---|---|
| **mesure principale** | **uniquement** entre designs de la population d'évaluation ; le voisin doit lui aussi en faire partie | l'**optimisme de l'intervalle** |
| **mesure secondaire** | entre **tous** les designs distribués du tour — 202 en R1, 402 en R2 — exclus compris | **le jeu** |

**Motif de la principale.** C'est l'indépendance **de cette population** qui affecte l'intervalle. Le bootstrap rééchantillonne les designs évalués et eux seuls : la redondance qui rend son intervalle optimiste est celle qui existe **entre eux**. Un design exclu ne participe à aucun rééchantillonnage et ne peut donc pas rendre l'intervalle optimiste.

**Motif de la secondaire.** Elle ne décrit pas l'optimisme de l'intervalle mais **le jeu** : combien de familles de designs proches la compétition a produites, indépendamment de ce que l'expérience a pu mesurer. C'est la grandeur qu'un lecteur voulant juger la diversité du jeu attend, et **elle ne se déduit pas de la précédente**.

Les deux figurent au verdict, nommées distinctement, **jamais l'une à la place de l'autre**.

**Ce que la mesure est.** Un **indicateur de proximité de composition locale**, non une identité d'alignement. Deux séquences de même composition en trimères mais d'ordre différent auraient une similarité élevée sans être homologues ; inversement, une insertion laisse la plupart des 3-mers intacts, de sorte que la mesure est plutôt **tolérante aux indels**. Elle ne remplace ni une identité MMseqs2, ni un TM-score. Ce qu'elle vaut est déclaré ici, et le verdict ne lui prête pas une précision qu'elle n'a pas.

**Ce que la mesure chiffre.** L'**optimisme de l'intervalle de confiance**. Le bootstrap du §9.3 rééchantillonne les designs comme s'ils étaient indépendants ; des designs quasi identiques n'en sont pas, et l'IC qui en résulte est plus étroit que la quantité d'information ne le justifie. Le verdict peut donc dire **sur quelle proportion de designs non indépendants l'IC repose**.

**Pourquoi rapportée et non corrigée.** Corriger exigerait de choisir une pondération ou un bootstrap par grappe, donc de fixer un regroupement **dont le seuil changerait le chiffre rapporté** — exactement ce que le point 4 interdisait de faire après avoir vu une AUC. Rapporter sans corriger laisse la décision au lecteur et ne déplace aucune barre.

---

## 5. Lignes de base — une référence de décision, cinq témoins triviaux

> **Ajouté en version 0.4.0.** La version 0.3.0 déclarait en limite 2 que *rien, dans ce protocole, ne distingue une performance d'un tri trivial sur une propriété grossière de la séquence*. **Cette limite cesse d'être une limite et devient une mesure.**

| Ligne de base | Obligatoire | Nature | Formule | Direction nominale |
|---|---|---|---|---|
| `hasard` — AUC = 0,5 analytique | **oui** | **référence de décision** | — | — |
| `longueur_sequence` | **oui** | témoin trivial | `len(sequence)` | plus grand est mieux |
| `fraction_hydrophobe` | **oui** | témoin trivial | part de `{A,V,I,L,M,F,W,Y}` | plus grand est mieux |
| `fraction_chargee` | **oui** | témoin trivial | part de `{D,E,K,R}` | plus grand est mieux |
| `charge_nette_ph7` | **oui** | témoin trivial | (K+R) − (D+E), comptage entier | plus grand est mieux |
| `fraction_aromatique` | **oui** | témoin trivial | part de `{F,W,Y}` | plus grand est mieux |

**Calculées depuis la colonne `sequence`**, complète aux deux tours — 202 et 402 séquences, zéro manquant (inv. §1.1 et §1.4). **Bibliothèque standard uniquement, aucune installation** : cinq comptages de caractères sur une chaîne en majuscules, sans alignement, sans structure, sans modèle appris. `charge_nette_ph7` est une approximation entière, sans histidine et sans correction de pKa — **c'est voulu** : un témoin trivial doit être trivial, et raffiner son calcul le rapprocherait d'un modèle.

**Pourquoi.** Le motif vient de l'étape 7 : sur `esr1`, les deux lignes de base triviales — similarité 2D et propriétés seules — ont **battu le pipeline d'environ 0,095 d'AUC**, et le verdict a dû écrire qu'une réussite éventuelle ne pouvait pas être attribuée à l'amarrage (`REPRISE.md` §9 ter). Un protocole qui ne compare ses colonnes qu'au hasard **ne peut pas faire ce constat** : comparer au seul hasard aurait rendu cet exercice incapable de reproduire le résultat le plus instructif de l'étape 7.

**Traitement.** Chacune des cinq est traitée exactement comme une colonne évaluée : AUC, intervalle de confiance par la méthode du §9.3, métriques secondaires, et figure au verdict au même titre. Elles **ne reçoivent pas** de verdict SEPARATION_ETABLIE ou NON_ETABLIE : ce ne sont pas des hypothèses à tester mais des témoins à dépasser.

**Deux objets, deux traitements — précisé en version 0.7.0.** Le gel voulait « AUC et intervalle au même titre » et une comparaison sur `max(AUC, 1−AUC)`, **sans dire laquelle des deux grandeurs recevait l'intervalle**.

| grandeur | intervalle |
|---|---|
| **AUC du témoin** | reçoit l'**intervalle bootstrap**, comme toute colonne : mêmes 10 000 réplicats, même niveau, même dérivation de graine |
| **`max(AUC, 1−AUC)`** | **valeur ponctuelle seule, sans intervalle** |

**Pourquoi la statistique sans orientation n'a pas d'intervalle.** Le bootstrap de l'AUC **n'est pas la loi de cette sélection**. `max(AUC, 1−AUC)` résulte d'un choix entre deux orientations fait sur les mêmes données ; transporter l'intervalle de l'AUC sur elle lui prêterait une loi qui n'est pas la sienne, et **sous-estimerait sa dispersion exactement là où elle est la plus grande, près de 0,5**.

La comparaison du §5.2 emploie la **valeur ponctuelle** — ce qui est déjà ce que le gel disait en déclarant la comparaison sans intervalle. L'amendement ne change pas la comparaison ; il nomme l'objet sur lequel elle porte.

### 5.1 La statistique de comparaison est sans orientation

`statistique_de_comparaison: "max(AUC, 1 − AUC)"`

Les cinq déclarent une direction nominale, mais toutes portent **`direction_non_predite: true`** : aucune direction ne se défend *a priori*, et prétendre le contraire serait inventer une hypothèse biophysique pour les besoins du rapport. La comparaison porte donc sur la statistique **sans orientation**, et le motif est que la question posée à un témoin n'est pas « prédit-il la liaison ? » mais **« l'information est-elle déjà dans cette propriété grossière ? »**. Un confondant qui classe parfaitement à l'envers est exactement autant un confondant.

C'est une règle **différente** de celle du §8.2, qui s'applique aux colonnes évaluées et exige une direction déclarée avant tout calcul. La différence est déclarée ici, non implicite.

**Le biais que cela introduit est déclaré.** Prendre le maximum sur deux orientations de la même statistique sur les mêmes données **est une sélection**. Sous l'hypothèse nulle, un témoin sans aucune information lira donc au-dessus de 0,5, et d'autant plus que l'effectif est faible : sur R1, où σ(AUC) vaut environ 0,106 aux effectifs de la règle principale (§9.5), un témoin purement bruité lira en moyenne autour de **0,58**. Le biais est borné, et il va dans le sens qui rend la comparaison **plus difficile à passer** pour les colonnes *in silico* : c'est le sens dans lequel on accepte de se tromper, puisque le risque dont on se garde est de créditer le pipeline. En contrepartie, un témoin trivial **ne peut jamais** être présenté comme « établissant une séparation » — le gel le lui interdit.

### 5.2 Règle de lecture — asymétrique, corrigée en version 0.5.0

**La barre des témoins est gonflée deux fois**, et les deux gonflements vont dans le même sens :

1. la statistique **sans orientation** `max(AUC, 1−AUC)`, déclarée et chiffrée en 0.4.0 ;
2. le choix du **meilleur des cinq** témoins — un maximum sur cinq variables, non la valeur d'une seule. **Non chiffré en 0.4.0.**

Les deux durcissent la comparaison pour les colonnes *in silico*, ce qui est le bon sens — le risque dont on se garde est de créditer le pipeline. Mais la conséquence sur la lecture est **asymétrique**, et elle s'inscrit avant tout calcul :

> - Une colonne qui **dépasse** la meilleure ligne de base triviale est un **résultat fort** : la barre est conservatrice par construction, et elle a été franchie malgré deux gonflements qui jouaient contre la colonne.
> - Une colonne qui **ne la dépasse pas** est un **résultat affaibli par le gonflement de la barre**, et **ne démontre pas l'absence d'apport**. Le verdict écrit « n'a pas dépassé une barre conservatrice ». Il lui est **interdit** d'écrire « ne démontre aucun apport » sans cette réserve.

**La formulation de la version 0.4.0 est corrigée.** Elle disait « ne démontrant aucun apport sur sa propre information », ce qui présentait **un échec à franchir une barre gonflée comme une démonstration d'absence**. C'était l'erreur symétrique de celle que la 0.2.0 avait corrigée sur le pire rang.

#### Où se situe la barre sous absence totale d'information

Sous absence d'information, l'AUC d'un témoin est centrée sur 0,5 d'écart type σ, et la statistique sans orientation vaut `0,5 + |AUC − 0,5|`. Si l'AUC est approchée par une normale, `|AUC − 0,5|` suit une demi-normale d'échelle σ, et l'espérance du maximum de *k* telles variables **indépendantes** vaut `σ · E[max de k |Z|]`, calculée par intégration numérique de `1 − (2Φ(x) − 1)^k` : **0,79788** pour *k* = 1 et **1,56983** pour *k* = 5. σ est pris sous l'hypothèse nulle par la formule de Hanley et McNeil, la même qu'au §9.5.

| tour | lecture | σ sous H₀ | un témoin | **max des cinq, borne** |
|---|---|---|---|---|
| R1 | règle principale | 0,1059 | 0,5845 | **0,6662** |
| R1 | sensibilité `kd` strict | 0,1322 | 0,6055 | **0,7075** |
| R2 | règle principale | 0,0421 | 0,5336 | **0,5661** |
| R2 | sensibilité `kd` strict | 0,0455 | 0,5363 | **0,5714** |

**C'est une borne supérieure, pas une estimation.** L'indépendance des cinq témoins est **fausse**, et fausse dans le sens qui gonfle le chiffre : `fraction_hydrophobe` et `fraction_aromatique` partagent F, W et Y **par construction** ; `fraction_chargee` et `charge_nette_ph7` partagent D, E, K et R ; et toutes les fractions sont liées à la longueur par leur dénominateur. L'espérance du maximum de cinq variables corrélées est **inférieure** à celle de cinq indépendantes. Le chiffre inscrit est donc un **plafond**, et la barre réelle sous bruit est plus basse.

**À huit positifs, le chiffre n'est pas fiable, et c'est dit.** L'approximation normale de la loi de l'AUC sous H₀ n'est pas valable à 8 positifs — et moins encore à 5. La statistique *U* de Mann-Whitney y est fortement **discrète**, sa loi nulle est irrégulière, et ses queues ne sont pas celles d'une normale. **Le 0,6662 de R1 est une indication d'ordre de grandeur, pas une valeur sur laquelle appuyer une lecture.** Celui de R2, à 55 positifs, est raisonnablement fiable.

**Ce qui est inscrit pour R1 est donc le constat qualitatif**, qui ne dépend pas de la précision du chiffre :

> Sous bruit pur, la barre des cinq témoins de R1 se situe **au voisinage de l'AUC minimale détectable du tour** : 0,666 contre 0,677 (§9.5). Les deux barres coïncident à un centième près, et aucune précision supplémentaire ne changerait cette conclusion.

#### Et la coïncidence est structurelle, non propre à R1

L'AUC minimale détectable vaut approximativement `0,5 + 1,645σ`. L'espérance du maximum de cinq témoins indépendants vaut `0,5 + 1,570σ`. **Le rapport est de 0,954 quel que soit σ.** La barre des témoins sous bruit pur se situe donc, **par construction**, juste sous le seuil de détectabilité — vérifié sur R2 : 0,5661 contre 0,5707.

**La conséquence s'écrit sans détour : sous l'hypothèse nulle, la comparaison aux témoins n'ajoute presque rien en sévérité à la règle de décision.** Ce qu'elle ajoute est ailleurs. Elle devient informative exactement quand les témoins portent un **vrai** signal — le cas plausible, non le cas nul : sur `esr1`, à l'étape 7, les lignes de base triviales atteignaient **0,89** d'AUC et battaient le pipeline de 0,095. **C'est contre ce cas-là que les témoins protègent**, et c'est pourquoi ils restent obligatoires.

**Ce que cela n'autorise pas.** Ce chiffre ne devient ni un seuil ni une correction. Il n'est pas permis de retrancher la barre sous bruit de la barre observée, ni de déclarer qu'une colonne a « quasiment dépassé » les témoins.

### 5.3 La règle de lecture ne décide de rien

**Cette règle est DESCRIPTIVE.** Elle ne modifie pas la règle de décision du §6, qui reste la seule : borne inférieure de l'IC 95 % > 0,5. Une colonne peut donc être **à la fois** SEPARATION_ETABLIE **et** sans apport démontré, et le verdict porte les deux mentions côte à côte sans que l'une annule l'autre. Elle est **figée en version 0.4.0, avant tout calcul**, et n'est pas une règle ajoutée après avoir vu un chiffre.

**Une absence déclarée plutôt que comblée.** La comparaison porte sur deux AUC calculées sur les mêmes designs, et le gel 07 enseigne que la comparaison pertinente est alors **appariée** (`REPRISE.md` §9). Le présent protocole **n'impose pas** de test apparié sur cet écart : la règle de lecture est descriptive et ne décide de rien, et lui adosser un test reviendrait à créer une seconde règle de décision que le protocole s'interdit. L'écart est rapporté **en valeur, sans intervalle**, et cette absence est déclarée plutôt que comblée par un test dont le résultat serait lu comme un verdict.

---

## 6. Règle de décision

> **Périmètre restreint en version 0.6.0 : la règle ci-dessous ne s'applique qu'à R2.** Aucune colonne de R1 ne reçoit de verdict — voir §9.6. La règle est inchangée dans son contenu ; seul son périmètre change.

**Par colonne de métrique évaluée, sur R2 :**

> **SEPARATION_ETABLIE** si borne inférieure de l'IC 95 % de l'AUC > **0,5**.
> **NON_ETABLIE** sinon.

`auc_ponctuelle_insuffisante: true`. Une AUC ponctuelle supérieure à 0,5 sans que la borne basse dépasse 0,5 donne **NON_ETABLIE**. Sur un jeu de quelques dizaines à quelques centaines de designs dont une faible fraction sont liants, l'IC est large : une AUC ponctuelle de 0,65 peut être compatible avec le hasard.

`unilateral: true`, comme dans l'étape 7. Une colonne qui classerait significativement **à l'envers** ressort donc en NON_ETABLIE, et non en résultat remarquable. Ce cas est signalé en toutes lettres au verdict : il indique soit une inversion de signe non détectée (§8), soit un effet réel opposé à l'attendu.

**Pas de verdict global.** Aucune règle d'agrégation entre colonnes n'est définie, et aucune ne sera ajoutée a posteriori. Les colonnes évaluées ne sont pas des hypothèses sur un même objet mais des classeurs distincts : conjoindre leurs verdicts n'a pas de sens, et une disjonction équivaudrait à retenir la plus favorable après l'avoir vue.

**Aucune correction de multiplicité**, par cohérence : chaque colonne est jugée pour elle-même et aucun verdict global n'est formé, il n'y a donc pas de risque de première espèce global à contrôler. **En contrepartie**, la liste des colonnes évaluées est arrêtée avant tout calcul (§9, point 3) et le verdict rapporte **toutes** les colonnes évaluées, y compris celles en NON_ETABLIE. Ne rapporter que la colonne favorable parmi plusieurs serait une sélection post hoc, et c'est ce que cette obligation interdit.

---

## 7. Décisions de traitement figées

### 7.0 Définition de la classe positive — point 1 levé en version 0.3.0

> **Point 1 de `en_attente` levé le 2026-11-29**, par inventaire et avant tout calcul. Source : `journal/inventaire_adaptyv_egfr.md`, §3 et §7. Aucun effectif, aucun nom de colonne et aucune équivalence de cette section n'est redérivé des données : tout renvoie à une section de l'inventaire.

**Règle principale : le drapeau `binding` d'Adaptyv.** C'est leur propre détermination, établie par des gens qui ont vu les courbes cinétiques, et le seul codage disponible pour les designs sans KD ajusté. Elle évite surtout la collision avec la borne de censure (ci-dessous).

| | R2 | R1 |
|---|---|---|
| colonne | `binding`, dans `r2/results/result_summary.csv`, **au niveau du design** (inv. §1.4) | `binding`, dans `r1/results/replicate_summary.csv`, **au niveau du réplicat** (inv. §1.2) |
| classe positive | `true` — **55 designs** (inv. §7) | liaison attestée sur les réplicats mesurés — **6** designs `True` + **2** designs `weak` = **8** (inv. §7) |
| classe négative | `false` — **325 designs** | `False` sur tous les réplicats mesurés — **119 designs** |

R1 **n'a aucune étiquette de liaison au niveau du design** : ni `binding` ni `binding_strength` ne figurent dans `r1/results/result_summary.csv` (inv. §3). L'étiquette du design s'obtient par la règle de concordance du §8.1.

**La valeur `weak` de R1 va en classe positive.** La colonne `binding` de R1 prend **quatre** valeurs — `True`, `False`, `unknown`, `weak` — cette dernière sur 4 réplicats, soit 2 designs (inv. §1.2 et §3). `weak` n'existe pas en R2, où la force est portée par la colonne distincte `binding_strength` (inv. §1.4). Elle atteste une liaison détectée, faiblement, **et non son absence** : la ranger en négatif contredirait une liaison attestée ; la traiter en statut non établi serait faux, la mesure existant et s'étant reproduite sur les deux réplicats des deux designs ; l'écarter serait une exclusion sans motif expérimental. Ce placement est **une lecture du quatrième état du drapeau**, rendue nécessaire pour que la règle soit opérationnelle ; il est nommé ici plutôt que laissé implicite, et contestable par une entrée de journal.

#### Sensibilité déclarée : seuil sur `kd`, strictement inférieur à 1,0·10⁻⁵ M

`statut: "sensibilite_declaree"`, `jamais_promue: true`. **Rapportée en regard de la règle principale, jamais à sa place.**

**L'unité molaire est une déduction, pas une lecture.** Elle n'est écrite dans aucune source : ni dans l'en-tête des fichiers, ni dans les README des deux dépôts. Elle se déduit de l'ordre de grandeur (10⁻⁹ à 3·10⁻⁵) et de ce que les README décrivent un ajustement BLI 1:1 produisant une constante d'affinité KD (inv. §3). Elle est inscrite **comme déduction**, et le manifeste la porte comme telle.

**Pourquoi le seuil est strict.** Onze designs portent exactement **1,0·10⁻⁵ M** : 9 en R2 et 2 en R1 (inv. §3). Une valeur ronde répétée à l'identique en borne supérieure du domaine est la signature d'une **censure** — « KD non ajustable au-delà de 10⁻⁵ M », rapporté à la borne — et non d'une mesure de 10 µM. Le critère envisagé par la version 0.1.0 était `KD ≤ 1·10⁻⁵`, donc **un seuil coïncidant exactement avec la borne de censure et l'incluant** : il aurait compté ces onze designs comme liants alors que tout ce qui est su d'eux est que leur KD n'a pas pu être ajusté sous la borne.

**Traitement des censurées.** Les onze valeurs sont déclarées censurées, comptées séparément au verdict, et **exclues de la classe positive** sous cette variante. Elles tombent en classe négative, le seuil n'étant pas atteint. Un troisième traitement serait concevable — les retirer entièrement de la population sous cette variante — il n'est pas retenu, et il est nommé ici pour que son absence soit un choix et non un oubli.

Effectifs sous la variante : **R1 — 5** designs sous le seuil strict (inv. §7, ligne « A bis ») ; **R2 — 46** (inv. §7, ligne « E bis »).

#### Le désaccord entre les deux codages est nommé, jamais arbitré en silence

Un design de R1 porte `kd` = **2,29·10⁻⁵ M** au niveau du design, donc **au-dessus** de 10⁻⁵, alors que ses trois réplicats portent `binding = True`, avec des KD de 1,26·10⁻⁵ à 3,18·10⁻⁵ (inv. §3). **La règle principale le classe liant ; la sensibilité le classe non-liant.** C'est le seul design de R1 que les deux codages séparent — mais il en sépare 1 sur les 8 qui portent un KD, et la classe positive de R1 n'en compte que 8.

En R2, **aucun désaccord** : `kd` renseigné ⟺ `binding = true` sur les 55 mêmes designs, et aucun KD ne dépasse 10⁻⁵ (inv. §3 et §7).

Ce design est **nommé au verdict**, avec son `kd`, son drapeau et sa classe sous chacune des deux lectures.

### 7.1 Décisions de traitement

| Décision | Choix | Motif |
|---|---|---|
| Unité d'analyse | **le design** | un design = une séquence = une ligne de classement |
| Clé de **jointure** | **`name`** | apparie un design à ses métriques — voir §7.2 |
| Clé d'**identité** | **`sha256_sequence_aa_majuscules`** | détecte les doublons de séquence sous des noms différents — voir §7.2. Empreinte de la séquence en majuscules, sans espace, sans retour à la ligne, sans en-tête FASTA : une casse hétérogène produirait deux empreintes pour une même séquence |
| Agrégation | **aucune** | voir ci-dessous |
| Doublon liant / non-liant | **erreur fatale** | contamination du jeu, pas un avertissement |
| Ex aequo | **rang moyen** | l'estimateur U les traite correctement, un tri naïf non |
| Estimateur de l'AUC | **U de Mann-Whitney** | repris de l'étape 7 |

### 7.2 Deux clés distinctes — amendé en version 0.7.0

> **Le gel les confondait.** Jusqu'en version 0.6.0 il ne déclarait qu'une clé, `cle_identite`, en laissant entendre qu'elle servait à apparier un design à ses métriques. Or **toutes les jointures entre fichiers distribués passent par `name`**. Les deux clés existent et servent à **deux choses différentes**.

**Clé de jointure : `name`.** C'est elle, et elle seule, qui apparie un design à ses métriques — parce que c'est ce que les fichiers portent.

| fichier | colonne de jointure |
|---|---|
| `r1`/`r2` `result_summary.csv`, `replicate_summary.csv` | `name` |
| `r1`/`r2` `sequence_similarity.csv` | `id` |
| xlsx, feuille `Experiments` | `candidate_id` |
| `r2/destress_binder_with_egfr.csv` | `design_name` |
| `r2/destress_binder_only.csv` | `design_name`, **après dé-suffixage** |
| `r2/foldseek_results.tsv` | `common_id` |

> **Forme réécrite en version 0.10.0.** La table est une **liste d'objets à trois champs distincts** — `chemin`, `colonne`, `annotation`. Le chemin et la colonne sont des valeurs machine et ne portent **aucun** commentaire ; `annotation` est le seul champ de prose, et **aucun code ne l'interprète**.
>
> **Défaut corrigé.** Jusqu'en 0.9.0 la table était un dictionnaire dont les **clés** et les **valeurs** portaient des annotations de prose — une clé valait `…predicted_binding_metrics.xlsx, feuille Experiments`, une valeur valait `design_name, apres de-suffixage`. Le code devait **découper sur la virgule** pour trouver un nom de colonne : interpréter de la prose pour décider sur quelle colonne joindre un fichier.
>
> **Motif.** Le gel sera bientôt gelé, et **un défaut connu laissé dans le gel devient permanent**. Celui-ci était dans la clause qui décide **sur quelle colonne chaque fichier est joint** : un accident d'analyse de chaîne — une annotation future contenant une virgule ailleurs, un espace en trop — y aurait fait joindre un fichier sur une colonne **devinée, en silence**, et une jointure fausse ne produit pas d'erreur visible mais une **population fausse**. Le découpage sur la virgule est supprimé du code.

**Règle de dé-suffixage, écrite en entier.** Un **seul** dé-suffixage est autorisé : dans `destress_binder_only.csv`, le suffixe littéral **`_chainA`** est retiré de la **fin** de `design_name` s'il y figure, et **rien d'autre** n'est retiré. Les 8 identifiants de la forme `<nom>___A_chainA` deviennent donc `<nom>___A`, ce qui est exactement ce que portent les autres fichiers ; après ce retrait les deux ensembles de 400 identifiants sont **identiques** (inv. §2). Aucun autre fichier ne subit de transformation d'identifiant.

**Aucune correspondance approchée**, aucune normalisation de casse, aucun rapprochement par préfixe. Un identifiant qui ne s'apparie pas **exactement** après cette seule règle est traité comme **absent**, et son design sort de la population réelle de la colonne concernée. Un identifiant présent dans un fichier de métrique et **absent** du `result_summary` du tour fait sortir en `CONFORMITE` : il signalerait que le fichier ne décrit pas le même jeu.

**Clé d'identité : `sha256_sequence_aa_majuscules`.** Elle **ne joint rien** ; elle **détecte** les doublons de séquence sous des noms différents.

> **Deux noms portant la même séquence ne sont jamais fusionnés en silence.** Le cas est compté, rapporté au verdict, et il **alimente la mesure de redondance** du §4 ter : une paire de séquence identique est le cas limite d'une similarité de Jaccard de 1,0, et la mesure doit la voir.

**Pourquoi pas de fusion.** Fusionner reviendrait à dédupliquer le contenu du fichier distribué, c'est-à-dire à défaire ce que les organisateurs ont soumis à l'expérience. Deux noms de même séquence ont été exprimés et mesurés **séparément** : ce sont deux observations expérimentales, et les réduire à une seule retirerait une mesure réelle. C'est l'analogue direct du refus, à l'étape 7, de dédupliquer par squelette InChIKey ce que DUD-E distribue (`REPRISE.md` §7).

À ne pas confondre avec `doublons_liants_non_liants`, qui reste une **erreur fatale** : celui-là porte sur une même séquence déclarée dans les **deux classes**, où l'étiquette n'est plus une fonction de la séquence. Deux noms de même séquence et de **même** classe sont comptés et conservés.

**Deux comptes rapportés, y compris et surtout quand ils valent zéro** — un compte absent se lirait comme un compte non fait :

| compte | attendu | si non nul |
|---|---|---|
| **collisions de nom** — valeurs de `name` apparaissant plus d'une fois | **0** (202/202 et 402/402, inv. §1.1 et §1.4) | sortie en `CONFORMITE` : la clé de jointure cesse d'être une clé |
| **collisions de séquence** — groupes de noms différents partageant une clé d'identité | **0** (202 et 402 séquences distinctes) | **non fatal** si dans une seule classe : rapporté et versé à la redondance |

### 7.3 Pourquoi aucune agrégation

**Pourquoi aucune agrégation.** `agreger_par_parente` et `normaliser_etats` de `src/criblage/validation/` **ne sont pas appelées**. Elles agrègent les états ionisés et stéréoisomères d'une même molécule parente, produits par l'étape 2 du pipeline chimique. Un design protéique n'a, dans ce sens, ni état de protonation ni stéréoisomère à énumérer : il n'y a rien à agréger, et un `max` sur un groupe de taille un serait une opération sans contenu.

**Doublons.** Une même séquence déclarée à la fois liante et non-liante signifie que l'étiquette n'est pas une fonction de la séquence : aucune AUC calculée dessus n'a de sens. Erreur fatale. Les doublons internes à une seule classe sont comptés et consignés au manifeste, sans être fatals.

**Ex aequo.** Le point est plus sensible ici que sur des scores d'amarrage continus : certaines métriques *in silico* produisent des valeurs arrondies ou bornées, donc des ex aequo nombreux.

---

## 8. Échecs d'expression, et sens des scores

### 8.1 Statut de liaison non établi — exclusion déclarée et chiffrée, deux cas

> **Corrigé en version 0.2.0**, puis **élargi en version 0.3.0.** La version 0.1.0 appliquait le rang le plus mauvais et interdisait l'exclusion, par analogie avec `echec_amarrage` de l'étape 7 : **cette analogie est fausse**, et la règle a été remplacée. La version 0.3.0 étend la clause à un second cas, les réplicats discordants, et fixe le codage de l'expression qui la rend applicable (point 2 de `en_attente`, levé le 2026-11-29). Entrées de journal datées du 2026-11-29.

`population_evaluation: "designs_dont_le_statut_de_liaison_est_etabli"`,
`traitement: "exclusion_declaree_et_chiffree"`,
`exclusion_silencieuse_interdite: true`, `rang_fictif_interdit: true`,
seuil d'alerte sur l'écart entre classes : **5,0 points**.

**La règle.** La population d'évaluation est l'ensemble des designs dont le statut de liaison est **établi**. En sortent, par exclusion déclarée et chiffrée, **deux cas et deux seulement** :

| cas | définition | R1 | R2 |
|---|---|---|---|
| **a** — non exprimés | aucune mesure de liaison n'a eu lieu | **55 designs** | **22 designs** |
| **b** — réplicats mesurés discordants | la mesure ne s'est pas reproduite | **20 designs** | **aucun** |

Jamais en silence, jamais par rang fictif. Le verdict porte **les deux effectifs séparément**, par tour et par colonne évaluée. Effectifs : inv. §4 et §7.

**Motif commun.** Dans les deux cas, la question « ce design lie-t-il ? » **n'a pas de réponse expérimentale**. Un design non exprimé n'a pas de mesure ; un design à réplicats discordants en a deux qui se contredisent. Ni l'un ni l'autre n'appartient à une des deux classes dont l'AUC mesure la séparation.

**R2 n'est pas concerné par le cas b** : son étiquette de liaison vit au niveau du design, et ses 22 non exprimés le sont sur tous leurs réplicats (inv. §4 et §9). La clause est écrite pour les deux tours parce qu'elle doit l'être avant de connaître le jeu ; son effectif y est nul, et le verdict l'écrit comme tel plutôt que de taire la ligne.

#### Codage de l'expression — point 2 levé en version 0.3.0

> Source : `journal/inventaire_adaptyv_egfr.md`, §4. Les deux équivalences ci-dessous sont des **constats de l'inventaire, exacts et non approchés**.

**Mécanisme, documenté aux README des deux dépôts** : les séquences produisant moins de 0,02 µg/mL de protéine ont été exclues de la caractérisation expérimentale ultérieure. Un design non exprimé **n'a jamais atteint l'essai de liaison** (inv. §8).

**R2 — colonne `expression`**, au niveau du design, valeur de non-expression `none` (chaîne littérale, non cellule vide). Équivalence constatée : `expression = none` ⟺ `binding = unknown` ⟺ `binding_strength = unknown`, sur **22 designs** ; et les **325** designs `binding = false` sont **tous exprimés**, en `high` ou `medium`. Trois colonnes indépendantes marquent la même partition : l'ambiguïté que redoutait le point 2 n'a pas lieu en R2.

**R1 — colonne `nc_adjusted_expression`, et surtout pas `expression`.** C'est un piège, et il s'écrit en toutes lettres : **la colonne `expression` de R1 ne vaut jamais `none`.** Elle prend `low`, `medium` ou `high` pour les 461 réplicats, **y compris pour les non exprimés** — 146 des 162 réplicats non exprimés portent `low`, 10 portent `medium`, et **six portent `high`**. S'en servir pour repérer les non exprimés en manquerait seize, dont six que rien ne distinguerait d'un design parfaitement exprimé.

Équivalence constatée sur la bonne colonne : `nc_adjusted_expression = none` ⟺ `binding = unknown`, sur **162 réplicats**.

Le README de R1 dit pourquoi : `expression` est le chargement protéique **brut** sur le capteur, qu'une liaison non spécifique élevée peut gonfler artificiellement ; `nc_adjusted_expression` est le même chargement **après soustraction du contrôle négatif** et recoupement par un dosage protéique indépendant (inv. §4 et §8). La colonne corrigée porte l'information, la brute ne la porte pas.

`nc_adjusted_expression` **n'existe pas en R2** (inv. §9). Le codage n'est donc pas porté par la même colonne d'un tour à l'autre, et le code ne peut pas appliquer une règle unique sans distinguer les deux tours.

#### Les quatre amendements du point 4 — version 0.9.0

> Quatre clauses sous-spécifiées révélées par l'écriture des points 1 à 4 de l'assemblage (commit `e084172`). Chacune est tranchée ici, avec son motif et avec le fait mesuré qui en chiffre la portée.
>
> **Une clause qui ne mord pas sur ce jeu n'est pas pour autant résolue.** Trois des quatre sont sans effet sur les effectifs d'Adaptyv EGFR, et c'est mesuré, non supposé. Cela ne les rend pas superflues : un autre jeu les ferait mordre, et une clause laissée implicite parce qu'elle ne mord pas aujourd'hui est une clause qu'on tranchera un jour **sous la pression d'un résultat**.

**A — `nc_adjusted_expression` gouverne.** Un réplicat est **mesuré** si et seulement si cette colonne ne vaut pas `none`. `binding = unknown` en est le **corollaire attendu**, non la définition. Une divergence entre les deux fait sortir en **`CONFORMITE`** : l'inventaire a établi leur coïncidence exacte sur les 461 réplicats de R1, donc si elle cessait, la donnée ne serait plus celle dont les effectifs sont consignés. *Fait mesuré : zéro divergence sur 461 réplicats.*

**B — un seul réplicat mesuré : concordant par défaut.** Le design **reste dans la population d'évaluation** et prend la classe de ce réplicat.

> **Le motif n'est pas l'accord avec l'inventaire**, et il n'est pas invoqué. Si l'autre lecture avait été retenue, c'est **l'inventaire qui aurait été corrigé** par une entrée de journal, non la lecture qui aurait été choisie pour lui donner raison. Le dire est nécessaire : l'inventaire portait déjà 127 depuis le 2026-11-29, et laisser croire que ce chiffre a motivé la décision inverserait l'ordre entre la mesure et la règle.

Le motif est la **cohérence entre tours**. Exiger la reproduction pour établir un statut serait défendable en soi, mais **R2 ne la satisfait sur aucun de ses 380 designs** : son étiquette vit au niveau du design, sans contrôle de concordance, et son cas b est vide par construction. Exiger la reproduction du singleton de R1 pendant que R2 en est dispensé — alors que **R2 porte seul l'exercice** — serait appliquer deux standards à une même question, et le plus exigeant ne serait pas appliqué au tour qui décide.

S'y ajoute la **lettre de la clause** : le cas b parle de réplicats mesurés « **discordants** », et un ensemble d'un élément n'a pas de discordance. La lecture écartée ajouterait une condition — *au moins deux réplicats mesurés* — qui n'est écrite nulle part.

**Contrepartie obligatoire** : le nombre de designs reposant sur un seul réplicat mesuré est **rapporté au verdict, par tour et par classe**. On ne les exclut pas, on les rend **visibles** : un lecteur doit pouvoir voir combien de la population tient sur une mesure non reproduite.

*Fait mesuré : R1 — **un** design, `blyncha-sequence42`, un seul réplicat, mesuré, `binding = False`, donc établi négatif. Sous la lecture écartée : 126 évalués, 118 négatifs, 21 au cas b. R2 — sans objet.* **C'est le seul des quatre amendements qui déplace un chiffre**, et les effectifs de l'inventaire ne tiennent que sous cette lecture, désormais écrite au lieu d'être tacite.

**C — le seuil de la sensibilité `kd` s'applique au niveau DESIGN**, et à ce niveau seul. Motif : la sensibilité **repartitionne** la classe positive, et celle-ci est définie au niveau du design dans les deux tours. Lire `kd` au niveau du réplicat partitionnerait à un autre grain que la classe repartitionnée, et exigerait une règle d'agrégation réplicat → design pour `kd` — une décision de plus, non écrite. *Fait mesuré : 5 positifs aux deux niveaux en R1, différence symétrique vide.*

**D — un design exclu n'est jamais positif sous la sensibilité**, quel que soit son `kd`. Motif : la population d'évaluation est définie par le **statut de liaison**, et la sensibilité repartitionne **à l'intérieur** de cette population — elle n'y fait entrer personne. Permettre à un `kd` de réintégrer un design exclu ferait de la sensibilité une seconde définition de la population, et non une seconde lecture de la classe positive. *Fait mesuré : aucun des 75 exclus de R1 ne porte de `kd`, à aucun niveau.*

#### Règle de concordance de R1, et définition du cas b

R1 n'ayant pas d'étiquette de liaison au niveau du design, celle du design s'obtient de ses réplicats :

- tous les réplicats non exprimés → **cas a** ;
- une partie seulement non exprimée, **ou** réplicats mesurés se contredisant sur la présence de liaison → **cas b** ;
- tous les réplicats mesurés et concordants → le design prend cette étiquette, statut **établi**.

La concordance porte sur la **présence** de liaison : `True` et `weak` attestent tous deux une liaison et sont concordants entre eux ; `False` opposé à `True` ou à `weak` est discordant.

Les cinq configurations relevées à l'inventaire se répartissent **sans reste** (inv. §7) : `{False}` 119 designs établis négatifs, `{True}` 6 établis positifs, `{weak}` 2 établis positifs, `{False, unknown}` 20 en cas b, `{unknown}` 55 en cas a. Les configurations non observées sont couvertes par la règle, non par l'énumération.

Le cas b ne se confond pas avec `doublons_liants_non_liants`, qui reste une **erreur fatale** et porte sur une même *séquence* déclarée dans les deux classes.

#### Sensibilité déclarée pour le cas b : majorité sur les réplicats mesurés

`statut: "sensibilite_declaree"`, `jamais_promue: true`.

Les designs du cas b sont réintégrés à la population avec l'étiquette **majoritaire parmi leurs réplicats mesurés**, les réplicats non exprimés étant ignorés dans ce décompte. **En cas d'égalité stricte, le design reste exclu.**

**Effet connu d'avance, et tiré de l'inventaire.** L'inventaire enregistre l'ensemble des valeurs de `binding` des 20 designs de R1 comme étant exactement `{False, unknown}` (inv. §4 et §7). Leurs réplicats mesurés ne portent donc que `False`, et la règle de majorité les réintègre **tous en classe négative, sans en faire passer aucun en positif**. Effectifs sous la variante : R1, classe négative portée de **119 à 139**, classe positive inchangée à **8**, population d'évaluation portée de **127 à 147** ; R2 inchangé.

**Les deux lectures du cas b sont figées maintenant**, avant de savoir lesquels des liants de R1 seraient concernés. L'inventaire établit qu'aucun ne l'est, et c'est ce qui rend la variante peu risquée ; mais la règle n'a pas été choisie au vu de ce fait — elle a été écrite, puis confrontée à lui.

#### Pourquoi l'analogie avec `echec_amarrage` ne tient pas

Chez DUD-E, un échec d'amarrage ne dit rien de l'activité de la molécule : l'étiquette actif/leurre vient du jeu de référence et **reste connue**. Le rang le plus mauvais y est donc une convention prudente appliquée à une molécule dont la classe est établie.

Ici l'étiquette elle-même est absente. Un design non exprimé porte `unknown`, **pas `false`** : aucune mesure de liaison n'a eu lieu. Lui donner le rang le plus mauvais revient à le compter comme **négatif certain** tout en le plaçant au bas du classement — et chaque paire qu'il forme avec un liant est alors comptée comme bien ordonnée **gratuitement**. Le rang le plus mauvais **fabrique du signal au lieu d'en mesurer**, et son effet ne dépend pas de la colonne : il s'applique même à une colonne qui classerait au hasard.

#### Ampleur, chiffrée sur les effectifs de l'inventaire

Le biais est exactement celui que le §7 de `REPRISE.md` a mesuré en régime A du filtrage : placer au rang le plus mauvais une fraction `f` de la classe négative gonfle l'AUC de **`f × (1 − A)`**, où `A` est l'AUC sur la population réellement mesurée. Les valeurs ci-dessous sont **le résultat de cette formule** appliquée aux effectifs relevés à l'inventaire du 2026-11-29 ; elles ne sont pas une mesure faite sur une colonne du jeu, et aucune AUC n'a été calculée pour les obtenir.

| tour | négatifs mesurés | non exprimés | `f` | AUC affichée pour `A` = 0,50 | gain au hasard | plafond (`A` = 0) |
|---|---|---|---|---|---|---|
| R2 | 325 | 22 | 0,0634 | 0,5317 | **+3,17 points** | +6,34 points |
| R1 | 119 | 55 | **0,3161** | **0,6580** | **+15,80 points** | +31,61 points |
| R1, variante : les 20 discordants comptés négatifs | 139 | 55 | 0,2835 | 0,6418 | +14,18 points | +28,35 points |

**R1 est le cas grave, et il n'avait pas été chiffré.** Sous la règle de la version 0.1.0, une colonne de R1 **sans aucun pouvoir de classement** aurait affiché une AUC de 0,658 par pure arithmétique, et un verdict SEPARATION_ETABLIE n'aurait rien établi.

Correction consignée : la rédaction initiale de cette correction avançait « environ 6 points pour toute colonne, y compris au hasard ». **C'est le plafond, non la valeur au hasard** : au hasard le gain est de 3,17 points sur R2. Le chiffre a été recalculé avant d'être inscrit, et c'est R1 — absent de la rédaction initiale — qui porte l'argument.

#### Contrôle obligatoire : distribution des exclus contre celle des inclus

`controle_distribution_exclus_inclus` — **obligatoire**, **descriptif**, et **ne conditionne aucun verdict**.

Pour chaque colonne évaluée et chaque tour, la distribution de la colonne est comparée entre les designs **exclus** et les designs **inclus**, et la comparaison est rapportée au verdict. Depuis la version 0.3.0 elle porte sur **les deux cas d'exclusion séparément** — les non exprimés du cas a d'une part, les réplicats discordants du cas b d'autre part, chacun contre la population incluse. Les deux cas n'ont pas la même cause et peuvent biaiser **dans des sens opposés** : les regrouper masquerait l'un par l'autre. Si un groupe exclu présente des valeurs systématiquement différentes, la population restante est **biaisée par sélection**, et le verdict doit l'écrire en toutes lettres.

**Statistique déclarée en version 0.7.0.** Jusque-là le gel rendait ce contrôle obligatoire en disant « comparer la distribution », **sans nommer aucune statistique** — et une clause obligatoire et non implémentable n'oblige à rien.

Pour **chaque** colonne évaluée, et pour **le cas a et le cas b séparément**, sur la colonne orientée selon sa direction déclarée : `n`, `mediane`, `q1`, `q3`, `min`, `max` — **sur les exclus et sur les inclus** — plus un **décalage normalisé** :

```
decalage = (mediane_exclus − mediane_inclus) / iqr_inclus
avec iqr_inclus = q3_inclus − q1_inclus
```

Si `iqr_inclus` vaut zéro — colonne quasi constante sur les inclus — le décalage est rendu à **`null`**, avec le motif inscrit à côté ; il n'est **pas** remplacé par une autre normalisation, et aucune valeur n'est fabriquée.

Un décalage de grande valeur absolue signale que les designs exclus ont des valeurs **systématiquement différentes** de ceux qui restent : la population d'évaluation est alors biaisée par sélection **dans le sens exact de la grandeur mesurée**, et le verdict doit l'écrire en toutes lettres.

**Statistiques robustes, et non moyenne et écart type.** Deux raisons. Les effectifs sont faibles — 22 exclus au cas a en R2, 55 et 20 en R1 — de sorte qu'une moyenne y est dominée par une ou deux valeurs extrêmes. Et les distributions sont possiblement dissymétriques : plusieurs colonnes évaluées sont des énergies bornées d'un côté, et `esm_pll` s'étend de −603 à −7,6, ce qui est l'allure d'une queue lourde. Une statistique robuste décrit ces distributions ; une moyenne les résume mal et un écart type suppose une symétrie qui n'est pas acquise.

**Aucune valeur-p, aucun test, aucun pouvoir décisionnel** — ce qui était déjà la règle, rappelée ici. En R2 le cas b est vide : ses statistiques y sont rendues avec `n = 0` et les autres champs à `null`, **plutôt que la ligne omise**, une ligne absente se lisant comme un contrôle non fait.

**Pourquoi il est obligatoire mais sans pouvoir décisionnel.** L'exclusion est le traitement juste, mais elle n'est pas neutre : elle retire du dénominateur des designs dont l'échec d'expression, ou la non-reproductibilité, peut être corrélé aux propriétés que les colonnes évaluées mesurent. Ce contrôle est ce qui rend l'exclusion **déclarée** plutôt que seulement chiffrée. Il ne conditionne aucun verdict, parce qu'une règle de décision adossée à ce contrôle reviendrait à écarter les colonnes qui lui déplaisent **après les avoir vues** ; il est obligatoire, parce qu'une limite non mesurée n'est pas une limite déclarée.

#### L'alerte des 5 points est conservée, et elle est tautologique

Le seuil de 5,0 points est conservé, mais **son déclenchement n'est pas un constat sur ce jeu**. Un design non exprimé n'a jamais atteint l'essai de liaison : il ne peut pas être déclaré liant, et le taux de non-expression dans la classe des liants est **nul par construction**. L'inventaire du 2026-11-29 le confirme — 0 % chez les liants contre ≈ 28 % chez les non-liants en R1, et 0 % contre ≈ 6 % en R2.

L'alerte se déclenchera donc **nécessairement sur les deux tours**. Elle est conservée parce que son chiffre renseigne sur l'ampleur de l'exclusion ; sa nature tautologique est inscrite au gel pour qu'elle ne soit **jamais lue comme un résultat**.

Le codage réel de l'expression, qui conditionnait l'application de cette règle, est **fixé ci-dessus** depuis la version 0.3.0 : le point 2 de `en_attente` est levé.

### 8.2 Sens des scores — déclaré, et vérifié avant tout calcul

Chaque colonne évaluée **déclare sa direction** dans la configuration : `plus_grand_est_mieux` ou `plus_petit_est_mieux`. La déclaration est obligatoire ; une colonne sans direction déclarée fait sortir le script en code `CONFIGURATION`.

`verifier_coherence_de_signe` (`src/criblage/validation/noyau.py`) est appelée sur chaque colonne, et son échec est **bloquant**.

> **Clause amendée en version 0.7.0.** La version 0.6.0 exigeait cet appel « **avant tout calcul de métrique** ». La clause était **irréalisable telle qu'écrite** : la fonction de l'étape 7 **prend l'AUC en argument**, et ne peut donc pas précéder son calcul. **C'est la clause qui est corrigée, non la fonction** — l'étape 7 est gelée depuis le 2026-09-25 et le présent protocole s'y appuie sans y toucher.

**Nouvelle règle.** La vérification porte sur l'**AUC brute** et précède tout **intervalle**, tout **verdict** et tout **report** au verdict. Elle ne précède pas le calcul de l'AUC elle-même, qui en est l'argument. L'ordre imposé est :

1. orientation de la colonne selon sa direction déclarée ;
2. AUC de Mann-Whitney ;
3. `verifier_coherence_de_signe` sur cette AUC ;
4. **si et seulement si** elle passe : bootstrap, intervalles, métriques secondaires, verdict.

**Un échec bloque la colonne** : aucun intervalle, aucune métrique secondaire, aucun verdict, et la colonne est **nommée au verdict comme bloquée** avec le détail rendu par la fonction. L'exécution sort en **code retour non nul**.

**Pourquoi bloquant.** Une incohérence de signe signifie que l'orientation déclarée contredit ce que les données montrent. Poursuivre produirait un intervalle et un verdict sur une grandeur dont on ne sait plus dans quel sens la lire — et une AUC lue à l'envers est parfaitement crédible, comme le dit le motif ci-dessous.

**Pourquoi c'est bloquant.** Une inversion de signe non détectée ne produit pas d'erreur visible : elle produit une **AUC symétrique, parfaitement crédible**. Une AUC de 0,28 lue à l'endroit est un mauvais classeur ; la même colonne prise dans le bon sens vaut 0,72 et serait un bon classeur. Rien dans le chiffre ne signale laquelle des deux lectures est la bonne.

Le risque est aggravé par l'hétérogénéité des conventions : certaines métriques *in silico* sont des énergies, où un minimum est recherché, d'autres des scores de confiance, où un maximum l'est — et certaines changent de convention d'une version à l'autre du programme qui les produit.

La direction déclarée est écrite au verdict **à côté de** l'AUC, pour qu'un lecteur puisse vérifier la lecture sans remonter à la configuration.

---

## 9. Jeux, incertitude, et points en attente

### 9.1 Les deux tours sont analysés séparément

`R1` et `R2`, **analyse séparée obligatoire**, mise en commun interdite sans déclaration.

Les deux tours ne relèvent pas du même règlement : règles de soumission, sélection des designs testés et conditions de mesure diffèrent, et le taux de touche annoncé passe d'environ 3 % à environ 13 %. Mettre les deux tours en commun mélangerait deux populations sélectionnées différemment, et l'AUC résultante **ne serait l'AUC d'aucune expérience**.

Une analyse sur `R1` et `R2` réunis n'est produite que si elle est déclarée, étiquetée `tours_reunis`, et rapportée **en plus** des deux analyses séparées, jamais à leur place.

Un tour dont l'effectif de liants est trop faible pour que l'IC 95 % soit informatif est rapporté **avec son IC tel quel**, et non écarté : la largeur de l'IC est le résultat.

### 9.2 Sources et manifeste

Sources autorisées : les **deux dépôts publics Adaptyv Bio** de la compétition EGFR, chacun épinglé **par empreinte de commit** — pas par branche, qui se déplace, ni par étiquette, qui se réécrit. Un dépôt dont le commit n'est pas épinglé n'est pas une source autorisée.

Les deux dépôts sont épinglés, et les empreintes sont inscrites au gel : R1 à `71e0d5a0bb2760dba7d98d1dbd830288ba952b9d`, R2 à `7076113f1a68873ff9ebdbef5a7369b90f4d920f`. Les deux clones locaux sont **superficiels** — `.git/shallow` présent, historique complet absent, seul le commit épinglé disponible. La règle n'exige que l'empreinte de commit et est satisfaite ; la remarque existe pour que le manifeste **ne prétende pas** disposer de l'historique.

Manifeste obligatoire : `data/reference/adaptyv_egfr/MANIFESTE.json`. `echec_si_source_introuvable: true`, `substitution_silencieuse_interdite: true` — aucun fichier d'une autre provenance ne remplace une source introuvable ; le script sort en `DONNEE_INTROUVABLE` plutôt que de poursuivre sur un fichier approchant.

#### Champs du manifeste — point 5 levé en version 0.4.0, et le fichier est écrit

Liste arrêtée, 15 champs : `schema`, `version`, `date_acquisition`, `date_inventaire`, `ne_contient_aucun_resultat`, `source`, `depots`, `licence`, `fichiers`, `definition_liant_appliquee`, `effectifs`, `exclusions`, `reperes_historiques`, `inventaire`, `gel`.

Portent notamment : les deux URL et les deux commits épinglés, le caractère superficiel des clones, le régime ODbL/Apache 2 et l'obligation de mention de provenance pour une œuvre dérivée, l'empreinte SHA-256 **de chacun des quatorze fichiers inventoriés**, la définition du liant avec sa règle principale et sa sensibilité, les effectifs par tour et par classe **sous chaque lecture**, les effectifs exclus **au titre du cas a et du cas b séparément**, et la source exacte des deux taux de touche conservés en repère historique.

> **Le manifeste ne contient aucun résultat** : ni AUC, ni intervalle, ni verdict. Un manifeste qui porterait un résultat cesserait d'être une description de la source. Il est réécrit à chaque changement d'une valeur qu'il porte, et ce changement est daté au journal comme celui du gel.

**Deux réserves inscrites au manifeste plutôt que tues.** D'abord, **les deux taux de touche ne figurent dans aucun des fichiers acquis** : ils proviennent de la communication des organisateurs, non du jeu distribué. L'exigence de traçabilité du §3 est donc satisfaite par une mention d'origine, et non par une source vérifiable dans les dépôts épinglés — ce qui est précisément pourquoi ils restent `repere_historique`. Ensuite, le manifeste est **le seul fichier que le projet écrit** sous `data/reference/adaptyv_egfr/` ; les deux clones `r1` et `r2` ne sont jamais modifiés, et la clause de lecture seule porte sur eux.

Le jeu est acquis depuis les dépôts déclarés, et depuis eux seuls : **aucune donnée ni aucun fichier d'un autre projet n'entre** dans `data/reference/adaptyv_egfr/`.

### 9.3 Incertitude — bloc hérité verbatim

Bootstrap stratifié, effectifs conservés, **10 000 réplicats**, IC 95 %, méthode **percentile** en primaire, **BCa** en contrôle. Si les bornes basses diffèrent de plus de **0,01**, l'écart est signalé et c'est **la borne basse la plus basse** qui sert au verdict.

#### Graine — déclarée en version 0.7.0, et dérivée par colonne

| | |
|---|---|
| valeur | **20261129** |
| valeurs admises | **20261129, et elle seule** |
| toute autre valeur | exige une **entrée de journal préalable**, datée avant le passage qui l'emploie |

**Défaut corrigé.** Jusqu'en version 0.6.0 le bloc `sorties.champs` exigeait une graine au verdict **sans que le gel en déclare aucune**, ni aucune liste de valeurs admises. Un passage n'aurait donc pas été reproductible, **ce qui contredit la première règle de travail du projet avant même le premier calcul.**

**Dérivation par colonne — c'est le point qui compte.** La graine employée par le bootstrap d'une colonne est **dérivée de façon déterministe** du triplet `(graine, tour, nom_de_colonne)`. Elle **n'est jamais tirée d'un flux unique** parcouru dans l'ordre des colonnes.

```
graine_colonne = int.from_bytes(
    sha256(f"{graine}|{tour}|{nom_de_colonne}".encode("utf-8")).digest()[:8],
    "big"
) % 2147483647
```

Séparateur `|`, dans cet ordre exact : la graine en base dix, le tour (`R1` ou `R2`), puis le nom de colonne **tel qu'il est rapporté au verdict** — donc `pae_interaction@R1`, `packing_density@binder_only`, `esm_pll_par_residu`, ou le nom du témoin pour une ligne de base. Encodage UTF-8, huit premiers octets lus en gros-boutien, modulo 2147483647.

**Pourquoi.** Sans cette dérivation, le résultat d'une colonne dépendrait de l'**ordre d'évaluation** : ajouter une colonne, en retirer une, ou simplement changer l'ordre de parcours modifierait les intervalles de **toutes les suivantes**. Les intervalles cesseraient d'être reproductibles indépendamment, et **une liste de colonnes figée ne suffirait pas à les figer**. La dérivation rend chaque colonne reproductible seule et rend l'ordre de parcours sans effet.

**Conséquence sur les sensibilités, inscrite pour ne pas être prise plus tard pour un défaut.** Une même colonne évaluée sous deux lectures de la classe positive reçoit la **même** graine de colonne, le triplet ne portant pas la lecture. C'est voulu : les deux lectures partagent ainsi le même tirage sur les designs communs, et la comparaison entre elles n'est pas brouillée par un changement de graine.

La mesure de redondance, le contrôle de distribution et le calcul des témoins **ne consomment aucune graine** : ils sont entièrement déterministes.

Le bloc est repris **verbatim** du gel 07 v0.9.0. Depuis la version 0.2.0, ses notes de lecture sont tenues **hors du bloc**, dans la clé sœur `incertitude_notes` : l'égalité `gel07["incertitude"] == gel08["incertitude"]` est ainsi vraie par **comparaison simple d'objets JSON**, sans retrait de clé, sans exception et sans dépilement. Une vérification à exceptions ne vérifierait plus l'héritage. Aucune valeur héritée n'a changé à ce déplacement.

`incertitude_notes` porte deux notes. La nomenclature des strates (`actifs`, `leurres`) désigne ici les deux classes du présent protocole — liants et non-liants — et n'est pas réécrite, l'héritage étant verbatim ; la clause de portée sur la variabilité stochastique de l'amarrage est conservée telle quelle et est **sans objet** ici, aucun amarrage n'étant exécuté.

**Effectifs faibles.** Le bootstrap stratifié conserve les effectifs d'origine. Sur un tour où les liants se comptent en unités ou en dizaines, les rééchantillonnages de cette strate sont très peu diversifiés et l'IC qui en résulte est large et irrégulier. Ce n'est pas un défaut de la méthode : c'est la quantité d'information disponible. L'IC est rapporté tel quel, et le nombre de liants est écrit à côté de lui. Depuis la version 0.4.0, **l'ampleur de ce phénomène est chiffrée avant tout calcul** : voir §9.5.

### 9.5 Puissance — AUC minimale détectable, point 6 ajouté en version 0.4.0

> **Ce calcul ne touche aucune colonne de métrique.** Il ne dépend **que** des effectifs par classe. Aucune AUC n'est calculée sur les données, et le résultat aurait été identique avant l'acquisition du jeu si les effectifs avaient été connus.

**Définition.** L'AUC minimale détectable est la plus petite AUC pour laquelle la borne inférieure de l'IC **unilatéral à 95 %** dépasserait 0,5, aux effectifs figés de chaque lecture.

**Méthode déclarée.** Résolution par dichotomie de `A − 1,645 · SE(A) = 0,5`, où `SE(A)` est l'erreur type de l'AUC par la formule de **Hanley et McNeil** :

```
SE = √( [ A(1−A) + (n₊−1)(Q₁−A²) + (n₋−1)(Q₂−A²) ] / (n₊·n₋) )
avec Q₁ = A/(2−A) et Q₂ = 2A²/(1+A)
```

**Cohérence avec le bloc hérité.** Le §9.3 impose un bootstrap stratifié à 10 000 réplicats et un IC percentile : c'est lui qui produira les bornes du verdict, et le présent calcul **ne le remplace pas**. L'approximation asymptotique est utilisée *ici* parce qu'une AUC minimale détectable doit être connue **avant tout calcul**, et qu'un bootstrap exige des données de colonne qu'on s'interdit de lire à ce stade. Le niveau et l'unilatéralité sont ceux du §9.3 et du §6.

**Limite de la méthode, déclarée.** L'approximation de Hanley et McNeil est asymptotique. À **8 positifs** — et plus encore à 5 — elle est elle-même peu fiable, et la borne bootstrap percentile sera probablement **plus basse** et plus irrégulière que ne le suggère ce calcul. **Le sens de l'écart est donc connu** : le seuil inscrit ci-dessous est, sur R1, plutôt **optimiste**, et la sous-puissance réelle est au moins celle qui est annoncée. C'est ce qui rend le constat défendable malgré l'approximation.

| tour | lecture | n₊ | n₋ | **AUC minimale détectable** |
|---|---|---|---|---|
| **R1** | règle principale, drapeau `binding` | 8 | 119 | **0,6769** |
| **R1** | sensibilité seuil `kd` strict | 5 | 122 | **0,7172** |
| **R1** | sensibilité majorité cas b | 8 | 139 | **0,6764** |
| **R1** | les deux sensibilités ensemble | 5 | 142 | **0,7168** |
| **R2** | règle principale, drapeau `binding` | 55 | 325 | **0,5707** |
| **R2** | sensibilité seuil `kd` strict | 46 | 334 | **0,5765** |

#### R1 est déclaré SOUS-PUISSANT

Avec 8 liants, **aucune AUC inférieure à 0,677 ne peut être distinguée de 0,5**. C'est l'un des deux motifs de la décision du §9.6 ; l'autre est que l'espérance de franchissements fortuits, 1,30, dépasse ce que le signal peut produire sur ce tour.

### 9.6 R1 ne reçoit aucun verdict — décidé en version 0.6.0

> **Aucune colonne de R1 ne reçoit de verdict.** Ni SEPARATION_ETABLIE, ni NON_ETABLIE. Ses **26** colonnes évaluées et ses **5** témoins triviaux reçoivent AUC, intervalle de confiance et population réelle, tous rapportés au verdict ; le champ de verdict par colonne y vaut **`SANS_VERDICT`**. Le régime est celui déjà prévu pour les témoins, étendu à tout le tour. **R2 conserve ses verdicts par colonne.**

**Motif.** Avec 26 colonnes jugées, un seuil de détectabilité à 0,677 et une espérance de **1,30** franchissement fortuit, R1 produit **par hasard plus de franchissements qu'il n'en peut produire par signal**. Un franchissement observé y est donc plus probablement du bruit qu'un résultat, et des verdicts par colonne y seraient trompeurs **quelle que soit leur formulation** : une mention de sous-puissance à côté d'un SEPARATION_ETABLIE ne corrige pas ce que le mot *établi* affirme. Mieux vaut ne pas rendre de verdict que d'en rendre un qu'il faut aussitôt retirer.

**Réduire la liste a été examiné et écarté.** Aucun sous-ensemble n'a de **principe de sélection indépendant du résultat**. Réduire à `pae_interaction` et `plddt` au motif qu'elles seraient les plus crédibles serait un choix d'autorité ; réduire aux colonnes HADDOCK au motif qu'elles sont les plus nombreuses serait arbitraire ; et toute réduction fondée sur ce que les colonnes mesurent revient à préjuger de laquelle sépare. Le problème n'est de surcroît **pas résolu** par la réduction : à 8 liants, même **une seule** colonne demanderait une AUC de 0,677 pour être détectable.

**Ce que R1 rapporte en plus.** Le nombre de ses colonnes dont l'**AUC ponctuelle** dépasse 0,677, placé **à côté** de l'espérance de 1,30, avec la mention explicite que **ce compte n'est pas informatif**. Les deux nombres sont rapportés ensemble ou pas du tout : le compte seul se lirait comme un résultat.

**Ce que cette décision n'autorise pas.** R1 ne pourra **pas**, après calcul, recevoir de verdicts au motif qu'une colonne y aurait bien séparé. La décision est prise avant tout calcul, elle porte sur la **puissance du tour** et non sur ce que ses colonnes donneront, et un résultat élevé observé sur R1 ne la rouvre pas. C'est la forme de clôture du §9 bis de `REPRISE.md` pour l'étape 6 : **rendre impossible, plutôt qu'interdire**, la recherche de la lecture qui sauve le résultat.

**Ce que la décision ne dit pas.** Elle ne dit pas que R1 est sans valeur ni qu'il faut l'écarter : R1 est rapporté en entier — AUC, intervalles, populations réelles, témoins, redondance, contrôles de distribution — et **la largeur de son intervalle est un résultat**, comme le dit le §9.1. Elle ne dit pas non plus que R2 serait suffisant.

**Ce que cela n'autorise pas, par ailleurs.** Il n'est pas permis de lire une AUC ponctuelle élevée sur R1 comme un résultat au motif que le tour est sous-puissant : `auc_ponctuelle_insuffisante` reste à `true`, et **l'absence de verdict ne crée aucune liberté de lecture**.

#### R2 porte l'exercice

Avec 55 liants et 325 non-liants, une AUC de **0,571** suffit à franchir la barre, ce qui place le protocole dans un régime où un effet modeste est détectable. **Les conclusions du présent protocole reposeront donc sur R2**, et le gel l'écrit **avant de voir le moindre chiffre**, de sorte que ce ne soit pas un choix fait après coup en faveur du tour le plus favorable.

**Réserve.** Porter l'exercice ne veut pas dire être suffisant. La barre de R2 reste le hasard, le protocole reste dépourvu de référence opposable, et franchir 0,5 n'établit qu'une séparation non nulle, pas une utilité pratique.

### 9.4 Points en attente — les cinq sont levés

**`en_attente` est VIDE.** Les cinq points d'origine sont levés, ainsi qu'un sixième ajouté en version 0.4.0. Le gel demeure néanmoins au statut **`redaction`** : le passage à `gele` est une **décision distincte**, non encore prise.

| # | Objet | Levé le | Bloc qui le porte | Source |
|---|---|---|---|---|
| 1 | Définition opérationnelle du liant | 2026-11-29, v0.3.0 | `definition_liant` — §7.0 | inv. §3 et §7 |
| 2 | Codage réel de l'expression | 2026-11-29, v0.3.0 | `codage_expression` — §8.1 | inv. §4 |
| 3 | Noms exacts des colonnes évaluées | 2026-11-29, v0.4.0 | `colonnes_evaluees` — §4 bis | inv. §5, §2, §1.7–1.9 |
| 4 | Analogue de similarité de séquence | 2026-11-29, v0.4.0 | `redondance_du_jeu` — §4 ter | inv. §6 et §10 |
| 5 | Champs exacts du manifeste | 2026-11-29, v0.4.0 | `jeux.champs_manifeste` — §9.2 | inv. en entier |
| 6 | **Puissance** — ajouté, hors liste d'origine | 2026-11-29, v0.4.0 | `puissance` — §9.5 | effectifs figés, inv. §7 |

**Le point 4 est clos, non construit.** L'analogue initialement envisagé — une transposition des métriques pondérées par grappe, fondée sur une identité d'alignement — **n'est pas construit** : aucun dépôt ne contient de matrice design × design, et les quatre métriques chimiques restent retirées. Le point est clos par une **mesure de redondance descriptive à seuil figé**, qui chiffre ce que le point voulait voir sans pondérer aucune AUC (§4 ter).

**Attestation.** Les six points sont levés **après** l'inventaire et **avant tout calcul** de métrique. Aucune AUC n'a été calculée sur ce jeu à la date de levée, le statut est demeuré `redaction` pendant toute l'opération, et **aucun point n'est levé post hoc** (`post_hoc: false` pour les six).

#### Pour mémoire — ce que les points demandaient

| # | Ce qui devait être établi |
|---|---|
| 3 | la liste des colonnes évaluées comme classeurs, par leur nom exact dans les fichiers, avec pour chacune la direction déclarée et le programme qui l'a produite. Arrêtée avant tout calcul, et **non allongée ensuite** |
| 4 | l'équivalent, fondé sur l'identité de séquence, des quatre métriques chimiques retirées (§4) : mesure retenue, seuil de regroupement, traitement des longueurs différentes et des designs tronqués |
| 5 | identifiants et URL des deux dépôts, empreintes de commit épinglées, dates d'acquisition, SHA-256 des fichiers retenus, effectifs par tour et par classe, doublons internes, définition du liant appliquée, source exacte des deux taux de touche cités en repère historique |

**Pourquoi ils devaient être levés avant les calculs.** Les points 3 et 4 portaient chacun sur une décision qui **change le chiffre rapporté** : la liste des colonnes détermine ce qui peut être rapporté ; le seuil de regroupement détermine la part de redondance mesurée. Les fixer après avoir vu une AUC aurait équivalu à choisir celle qui donne le meilleur résultat. Le point 5 rend applicables des règles déjà figées — les clauses d'introuvabilité et de non-substitution — qui restaient inopérantes sans lui.

**Règle de levée.** Un point levé après qu'une AUC a été calculée **ne compte pas comme levé** : il est consigné comme levé post hoc, et le passage correspondant est étiqueté `post_hoc=true` au verdict. **Aucun des six n'est dans ce cas.**

**Le passage de `redaction` à `gele` est une décision distincte**, datée dans `journal/decisions.md`, et **non une conséquence automatique de la levée des points**. Les points étant tous levés, c'est désormais la **seule** chose qui reste ouverte. Tant que `statut != "gele"`, `scripts/08_valider_externe.py` refuse de s'exécuter et sort en code `GEL_PROVISOIRE`.

---

## 10. Limites reconnues

Liste tenue à jour à chaque version. **Deux limites de la version 0.3.0 ont cessé d'être des limites** et sont devenues des mesures : le contrôle de trivialité (§5) et la redondance du jeu (§4 ter). Elles figurent ci-dessous sous leur forme nouvelle, non supprimées.

1. **Aucune référence opposable.** La barre est le hasard. La franchir est un résultat faible, et le verdict doit l'écrire.

2. **R1 est sous-puissant, et ne rend donc aucun verdict.** Avec 8 liants, aucune AUC inférieure à **0,677** n'y est distinguable de 0,5, et l'espérance de franchissements fortuits y vaut **1,30** (§9.5) : le tour produit par hasard plus de franchissements qu'il n'en peut produire par signal. La conséquence est portée jusqu'au bout en version 0.6.0 — **aucune colonne de R1 ne reçoit SEPARATION_ETABLIE ni NON_ETABLIE** (§9.6). C'est **la limite la plus sérieuse du protocole**, et elle coûte la moitié de son matériau : sur deux tours acquis, **un seul rend des verdicts**. R2, avec 55 liants et un seuil détectable de 0,571, porte seul l'exercice.

3. **Le contrôle de trivialité existe, mais sa barre est gonflée deux fois.** Les trois lignes de base chimiques de l'étape 7 restent non transposables ; cinq témoins triviaux de séquence les remplacent depuis la version 0.4.0 (§5). Mais la comparaison reste **descriptive, non appariée et sans intervalle** (§5.3), et sa barre est gonflée par la statistique sans orientation **et** par le choix du meilleur des cinq. Les deux gonflements sont chiffrés en §5.2, et la conséquence est inscrite : **un dépassement est un résultat fort, un non-dépassement ne démontre pas l'absence d'apport.** Conséquence plus gênante, également inscrite : sous bruit pur la barre des témoins se situe, **structurellement**, juste sous le seuil de détectabilité — 0,666 contre 0,677 sur R1, 0,566 contre 0,571 sur R2 — de sorte que **sous l'hypothèse nulle la comparaison n'ajoute presque rien en sévérité**. Elle protège contre le cas où les témoins portent un vrai signal, qui est le cas observé sur `esr1` et le motif de leur présence.

4. **Quatorze colonnes sont des sommes non normalisées sur les résidus**, dont douze des quatorze colonnes distribuées de R1. Chacune reçoit sa dérivée par résidu depuis la version 0.5.0 (§4bis.6), ce qui permet de voir ce qui reste la taille retirée. Mais la correction est **partielle pour deux familles** : `bsa` est une surface, donc **sur-corrigée** par une division par la longueur, et `bits` serait mieux normalisée par la longueur d'alignement. Les paires bornent l'effet de taille au lieu de l'éliminer.

5. **La population d'évaluation est réduite, et la réduction n'est pas aléatoire.** 75 designs de R1 sur 202 — **37 %** — et 22 de R2 sur 402 — **5,5 %** — sortent de l'évaluation au titre du §8.1. C'est le traitement juste, leur statut de liaison n'étant pas établi, mais la sortie est corrélée aux propriétés des designs. Le contrôle de distribution exclus/inclus la mesure **sans pouvoir la corriger**. Sur R1, une colonne est évaluée sur un tiers de designs en moins que le jeu distribué n'en contient.

6. **La couverture varie d'une colonne à l'autre, et l'asymétrie entre classes subsiste.** DE-STRESS manque 2 designs de R2 et Foldseek 9, avec **3,6 % des positifs perdus contre 2,2 % des négatifs** (§4bis.2). La population réelle est déclarée par colonne, ce qui rend l'asymétrie visible mais ne l'annule pas.

7. **La redondance est mesurée et non corrigée.** Depuis la version 0.4.0 elle est chiffrée par similarité de Jaccard sur les 3-mers, à seuil figé (§4 ter) : elle n'est plus « non mesurée ». Mais aucune pondération n'en découle, et l'intervalle de confiance reste **optimiste** dans la mesure où des designs quasi identiques n'y sont pas traités comme dépendants. La mesure est de plus un indicateur de composition locale, non une identité d'alignement.

8. **La multiplicité n'est pas corrigée, et elle a augmenté.** **26** colonnes jugées en R1, **50** en R2 depuis la version 0.5.0, sans correction, par cohérence avec l'absence de verdict global (§6). L'espérance de franchissements fortuits — **1,30 et 2,50** — est inscrite avant tout calcul (§4bis.7), ce qui rend le risque lisible mais ne le supprime pas. La hausse par rapport à la 0.4.0 est le **prix assumé** de la déconfusion par la longueur. S'y ajoute que la **variance** du nombre de franchissements n'est pas chiffrée, les colonnes étant fortement corrélées entre elles : plusieurs franchissements simultanés sont plus probables, et moins informatifs, qu'un comptage naïf ne le suggère.

9. **Jeu non construit pour cet usage.** Les designs testés ont été sélectionnés par le règlement de la compétition, non échantillonnés pour mesurer un pouvoir de classement. Les deux populations ne sont pas tirées de la même manière d'un tour à l'autre, et aucune n'est représentative de l'espace des designs.

10. **L'unité de `kd` est une déduction.** Elle n'est écrite dans aucune source (§7.0). La règle principale ne dépend pas d'elle — le drapeau `binding` n'a pas d'unité — mais la sensibilité déclarée en dépend entièrement.

11. **Portée de l'héritage.** Les trois blocs importés du gel 07 portent sur la métrique et sur la quantification de l'incertitude. Ils ne transportent ni ses références opposables, ni ses cibles, ni sa règle intersection-union, ni ses lignes de base, ni ses contrôles de biais chimiques. Ce qui est hérité est la **manière de calculer une AUC et son intervalle** — rien de plus.

---

## 11. Frontière du gel — inscrite AVANT de geler

> **Le corps n'a jamais tourné : le premier lancement échouera quelque part.** Sans cette frontière **écrite d'avance**, chaque erreur du premier lancement devient une **négociation** — on hésite entre corriger le code et assouplir la clause qui le contrarie — et **c'est exactement sous cette pression qu'un gel se défait**. Elle est donc posée maintenant, quand aucune erreur concrète ne pousse dans un sens.

**Ce que le gel fige** : les **décisions** et les **valeurs opérationnelles** — métrique primaire, règle de décision et son seuil, définition de la classe positive, population d'évaluation et ses deux cas d'exclusion, listes de colonnes et leurs directions, graine et sa dérivation, seuils de puissance, seuil de redondance, espérances de franchissement, champs de sortie. **Les changer après le gel est interdit**, et un point levé après avoir vu un chiffre ne compte pas comme levé.

**Ce que le gel ne fige pas** : l'**implémentation**. Corriger un bogue pour que le script se **conforme** au gel reste **permis** après le gel. Chaque correction est datée au journal, avec ce qu'elle corrige et en quoi le comportement corrigé est celui que le gel décrivait déjà.

> **La distinction.** Une correction qui rend le script **conforme** au gel est un **bogue**. Une correction qui exige de **changer ce que le gel dit** est un **amendement**, et un amendement après le gel est **interdit**.
>
> **Si le premier lancement exige un amendement, c'est le lancement qui s'arrête, pas le gel qui cède.** Le script sort en code non nul, rien n'est consigné de ce passage, et la clause contrariée est réexaminée hors de toute exécution — ou bien elle est maintenue, et le protocole conclut qu'il ne peut pas évaluer ce jeu sous ses propres règles. **Ce serait un résultat livrable.**

**Comment trancher un cas douteux.** La question à poser est : *le gel, lu **sans le code**, décrit-il déjà le comportement vers lequel je veux aller ?* Si oui, c'est un bogue. Si la réponse exige d'ajouter, de retirer ou de réinterpréter une clause, c'est un amendement. **En cas de doute persistant, le cas est traité comme un amendement** — le refus par défaut du §12 de `REPRISE.md` : une décision au journal peut se prendre à la légère, un refus par défaut oblige à écrire pourquoi on l'écarte.

| | exemple |
|---|---|
| **bogue** | le script lève une exception parce qu'il lit un champ du gel sous un nom qu'il n'a pas — le gel dit déjà ce qu'il doit lire |
| **amendement** | l'intervalle BCa est dégénéré à 8 positifs — s'en passer exigerait de changer le bloc d'incertitude hérité verbatim de 07 |

**Ce que cette frontière n'autorise pas.** Qualifier de bogue une correction qui **change un chiffre rapporté**. Si une correction d'implémentation modifie une AUC, un effectif ou un verdict déjà consigné, elle est datée au journal **avec l'ancien et le nouveau chiffre**, et l'ancien n'est pas effacé.
