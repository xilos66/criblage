# Étape 8 — Validation externe sur un jeu de designs protéiques

| | |
|---|---|
| Version | 0.2.0 |
| Statut | **rédaction** — aucun calcul autorisé |
| Date de rédaction | 2026-11-29 |
| Dernière modification | 2026-11-29 — deux corrections de fond, voir §8.1 et §9.3 |
| Gel associé | `protocoles/08_validation_externe.gel.json` |
| Gel — version | 0.2.0 |
| Gel — SHA-256 | `2acbcf4af7f21bb97a7f06c80dd144fa2ae225612413d8dec9af52398d3d61dd` |
| Gel 0.1.0 — SHA-256, remplacée | `f0f137f4b83f60815e23dfce0012534808581db727f8ab40504a18379d0924a3` |
| Hérite de | `protocoles/07_validation.gel.json` v0.9.0, SHA-256 `3b8f94a989d9f1a55cbf101baefa2ae8dd02814aee3b9c09a7655b8e72ad8ca2` |

---

## 0. Portée et règle de gel

Ce document fixe un protocole d'évaluation **distinct** de celui de l'étape 7, sur un jeu externe de designs protéiques issu de la compétition EGFR d'Adaptyv Bio (deux tours). Il est écrit **avant tout inventaire du jeu et avant tout calcul**, pour la même raison que l'étape 7 l'a été avant les étapes 1 à 6 : un protocole ajusté au vu des chiffres qu'il doit juger ne juge plus rien.

**Ce qu'il réutilise.** La couche de métriques et d'incertitude de l'étape 7 — `src/criblage/validation/` — est appelée telle quelle. Trois blocs du gel 07 sont importés **verbatim** : la métrique primaire, l'interdiction de promouvoir une métrique secondaire, et l'intégralité du bloc d'incertitude. L'empreinte du gel 07 est inscrite ci-dessus et consignée dans le gel 08 : elle épingle l'héritage, de sorte qu'une évolution du gel 07 soit détectable et impose un réexamen, plutôt qu'un ajustement silencieux.

**Ce qu'il ne touche pas.** Ni `07_validation.md`, ni `07_validation.gel.json`, ni `protocoles/07_validation.sha256`, ni aucun module de `src/criblage/`. L'étape 7 est gelée depuis le 2026-09-25 ; le présent protocole s'y appuie sans y toucher.

**Point d'entrée.** Les valeurs opérationnelles sont dans `08_validation_externe.gel.json`. Le code les lit et ne les recalcule pas. À l'exécution, `scripts/08_valider_externe.py` — **non encore écrit** :

1. recalcule le SHA-256 du fichier de gel et le compare à celui inscrit ci-dessus ; en cas d'écart, il sort en code retour non nul ;
2. **refuse de s'exécuter tant que `statut != "gele"`**, et sort en code `GEL_PROVISOIRE` ;
3. n'écrit jamais de résultat partiel silencieux : s'il ne peut pas conclure, il sort en code non nul et n'écrit pas de `verdict.json` tronqué qui pourrait se lire comme un résultat ;
4. recalcule le SHA-256 du **présent document** et le compare à celui inscrit dans `protocoles/08_validation_externe.sha256` ; en cas d'écart, il sort en code retour non nul.

Les codes retour sont ceux du gel 07, repris sans modification, y compris la convention `0 = CONCLU` et l'ordre de gravité. Aucun code nouveau n'est créé.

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
- **Secondaires, sans pouvoir décisionnel :** EF 0,5 % / 1 % / 5 %, BEDROC (α = 20 et α = 80,5), logAUC ajusté (borne 0,001). `promotion_metrique_secondaire_interdite: true`.

### Quatre métriques secondaires de l'étape 7 sont retirées

`ecart_deduplication_auc`, `ecart_deduplication_ef`, `ecart_deduplication_logauc`, `auc_ponderee_par_grappe`.

**Elles sont chimiques par construction.** Les trois écarts de déduplication mesurent l'effet de doublons définis par InChIKey — notion qui n'existe pas pour une séquence d'acides aminés. L'AUC pondérée par grappe repose sur un regroupement Tanimoto ECFP4 ≥ 0,7, c'est-à-dire sur une empreinte de structure moléculaire inapplicable à un design protéique. Les transposer par analogie verbale sans définir leur équivalent serait une **invention de métrique**.

Elles sont **retirées, et non laissées à zéro** : une valeur nulle se lirait comme un effet mesuré et absent, alors qu'aucune mesure n'a eu lieu.

**Un analogue fondé sur l'identité de séquence est à définir**, et porté en attente (§9, point 4). Il viserait la même fin : mesurer la part du classement qui repose sur des designs redondants plutôt que sur un signal indépendant. Une compétition de design produit des familles de designs proches, parfois des variantes à quelques positions près ; sans cette mesure, une AUC élevée peut refléter la redondance du jeu. Sa définition exige de fixer la mesure d'identité retenue, le seuil de regroupement et le traitement des designs tronqués — trois décisions qui ne peuvent être prises avant inventaire, et aucune après avoir vu une AUC.

### Les trois lignes de base chimiques de l'étape 7 ne sont pas transposables

Pas d'amarrage Vina de petite molécule ; pas de ligand co-cristallisé contre lequel calculer un Tanimoto ECFP4 ; pas de propriétés physicochimiques de petite molécule à régresser. `vina_brut`, `similarite_2d` et `proprietes_seules` sont donc sans objet, et **ne sont pas remplacées par des analogues improvisés**.

**La conséquence est déclarée plutôt que compensée** : le présent protocole est dépourvu du contrôle le plus utile de l'étape 7, celui qui distingue une performance d'un tri trivial. Cette limite est portée au verdict.

---

## 5. Ligne de base — seule référence de décision

| Ligne de base | Obligatoire | Ce qu'elle est |
|---|---|---|
| Hasard — AUC = 0,5 analytique | **oui** | la seule référence de décision du présent protocole |

---

## 6. Règle de décision

**Par colonne de métrique évaluée :**

> **SEPARATION_ETABLIE** si borne inférieure de l'IC 95 % de l'AUC > **0,5**.
> **NON_ETABLIE** sinon.

`auc_ponctuelle_insuffisante: true`. Une AUC ponctuelle supérieure à 0,5 sans que la borne basse dépasse 0,5 donne **NON_ETABLIE**. Sur un jeu de quelques dizaines à quelques centaines de designs dont une faible fraction sont liants, l'IC est large : une AUC ponctuelle de 0,65 peut être compatible avec le hasard.

`unilateral: true`, comme dans l'étape 7. Une colonne qui classerait significativement **à l'envers** ressort donc en NON_ETABLIE, et non en résultat remarquable. Ce cas est signalé en toutes lettres au verdict : il indique soit une inversion de signe non détectée (§8), soit un effet réel opposé à l'attendu.

**Pas de verdict global.** Aucune règle d'agrégation entre colonnes n'est définie, et aucune ne sera ajoutée a posteriori. Les colonnes évaluées ne sont pas des hypothèses sur un même objet mais des classeurs distincts : conjoindre leurs verdicts n'a pas de sens, et une disjonction équivaudrait à retenir la plus favorable après l'avoir vue.

**Aucune correction de multiplicité**, par cohérence : chaque colonne est jugée pour elle-même et aucun verdict global n'est formé, il n'y a donc pas de risque de première espèce global à contrôler. **En contrepartie**, la liste des colonnes évaluées est arrêtée avant tout calcul (§9, point 3) et le verdict rapporte **toutes** les colonnes évaluées, y compris celles en NON_ETABLIE. Ne rapporter que la colonne favorable parmi plusieurs serait une sélection post hoc, et c'est ce que cette obligation interdit.

---

## 7. Décisions de traitement figées

| Décision | Choix | Motif |
|---|---|---|
| Unité d'analyse | **le design** | un design = une séquence = une ligne de classement |
| Clé d'identité | **`sha256_sequence_aa_majuscules`** | empreinte de la séquence en lettres majuscules, sans espace, sans retour à la ligne, sans en-tête FASTA. La mise en majuscules est explicite : une casse hétérogène produirait deux empreintes pour une même séquence |
| Agrégation | **aucune** | voir ci-dessous |
| Doublon liant / non-liant | **erreur fatale** | contamination du jeu, pas un avertissement |
| Ex aequo | **rang moyen** | l'estimateur U les traite correctement, un tri naïf non |
| Estimateur de l'AUC | **U de Mann-Whitney** | repris de l'étape 7 |

**Pourquoi aucune agrégation.** `agreger_par_parente` et `normaliser_etats` de `src/criblage/validation/` **ne sont pas appelées**. Elles agrègent les états ionisés et stéréoisomères d'une même molécule parente, produits par l'étape 2 du pipeline chimique. Un design protéique n'a, dans ce sens, ni état de protonation ni stéréoisomère à énumérer : il n'y a rien à agréger, et un `max` sur un groupe de taille un serait une opération sans contenu.

**Doublons.** Une même séquence déclarée à la fois liante et non-liante signifie que l'étiquette n'est pas une fonction de la séquence : aucune AUC calculée dessus n'a de sens. Erreur fatale. Les doublons internes à une seule classe sont comptés et consignés au manifeste, sans être fatals.

**Ex aequo.** Le point est plus sensible ici que sur des scores d'amarrage continus : certaines métriques *in silico* produisent des valeurs arrondies ou bornées, donc des ex aequo nombreux.

---

## 8. Échecs d'expression, et sens des scores

### 8.1 Designs non exprimés — exclusion déclarée et chiffrée

> **Corrigé en version 0.2.0.** La version 0.1.0 appliquait le rang le plus mauvais et interdisait l'exclusion, par analogie avec `echec_amarrage` de l'étape 7. **Cette analogie est fausse**, et la règle est remplacée. L'entrée de journal est datée du 2026-11-29.

`population_evaluation: "designs_dont_la_liaison_a_ete_mesuree"`,
`traitement_des_non_exprimes: "exclusion_declaree_et_chiffree"`,
`exclusion_silencieuse_interdite: true`, `rang_fictif_interdit: true`,
seuil d'alerte sur l'écart entre classes : **5,0 points**.

**La règle.** La population d'évaluation est l'ensemble des designs dont la liaison a été mesurée. Les designs non exprimés en sortent **par exclusion déclarée et chiffrée** — jamais en silence, jamais par rang fictif. Le verdict porte l'effectif exclu **par tour et par colonne évaluée**.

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

Pour chaque colonne évaluée et chaque tour, la distribution de la colonne est comparée entre les designs **exclus** (non exprimés) et les designs **inclus** (liaison mesurée), et la comparaison est rapportée au verdict. Si les non exprimés présentent des valeurs systématiquement différentes, la population restante est **biaisée par sélection**, et le verdict doit l'écrire en toutes lettres.

**Pourquoi il est obligatoire mais sans pouvoir décisionnel.** L'exclusion est le traitement juste, mais elle n'est pas neutre : elle retire du dénominateur des designs dont l'échec d'expression peut être corrélé aux propriétés que les colonnes évaluées mesurent. Ce contrôle est ce qui rend l'exclusion **déclarée** plutôt que seulement chiffrée. Il ne conditionne aucun verdict, parce qu'une règle de décision adossée à ce contrôle reviendrait à écarter les colonnes qui lui déplaisent **après les avoir vues** ; il est obligatoire, parce qu'une limite non mesurée n'est pas une limite déclarée.

#### L'alerte des 5 points est conservée, et elle est tautologique

Le seuil de 5,0 points est conservé, mais **son déclenchement n'est pas un constat sur ce jeu**. Un design non exprimé n'a jamais atteint l'essai de liaison : il ne peut pas être déclaré liant, et le taux de non-expression dans la classe des liants est **nul par construction**. L'inventaire du 2026-11-29 le confirme — 0 % chez les liants contre ≈ 28 % chez les non-liants en R1, et 0 % contre ≈ 6 % en R2.

L'alerte se déclenchera donc **nécessairement sur les deux tours**. Elle est conservée parce que son chiffre renseigne sur l'ampleur de l'exclusion ; sa nature tautologique est inscrite au gel pour qu'elle ne soit **jamais lue comme un résultat**.

Le **codage réel** de l'expression dans le jeu distribué conditionne l'application de cette règle (§9, point 2).

### 8.2 Sens des scores — déclaré, et vérifié avant tout calcul

Chaque colonne évaluée **déclare sa direction** dans la configuration : `plus_grand_est_mieux` ou `plus_petit_est_mieux`. La déclaration est obligatoire ; une colonne sans direction déclarée fait sortir le script en code `CONFIGURATION`.

`verifier_coherence_de_signe` (`src/criblage/validation/noyau.py`) est appelée sur chaque colonne **avant tout calcul de métrique**, et son échec est bloquant.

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

Manifeste obligatoire : `data/reference/adaptyv_egfr/MANIFESTE.json`. `echec_si_source_introuvable: true`, `substitution_silencieuse_interdite: true` — aucun fichier d'une autre provenance ne remplace une source introuvable ; le script sort en `DONNEE_INTROUVABLE` plutôt que de poursuivre sur un fichier approchant.

Le jeu est acquis depuis les dépôts déclarés, et depuis eux seuls : **aucune donnée ni aucun fichier d'un autre projet n'entre** dans `data/reference/adaptyv_egfr/`.

### 9.3 Incertitude — bloc hérité verbatim

Bootstrap stratifié, effectifs conservés, **10 000 réplicats**, IC 95 %, méthode **percentile** en primaire, **BCa** en contrôle. Si les bornes basses diffèrent de plus de **0,01**, l'écart est signalé et c'est **la borne basse la plus basse** qui sert au verdict.

Le bloc est repris **verbatim** du gel 07 v0.9.0. Depuis la version 0.2.0, ses notes de lecture sont tenues **hors du bloc**, dans la clé sœur `incertitude_notes` : l'égalité `gel07["incertitude"] == gel08["incertitude"]` est ainsi vraie par **comparaison simple d'objets JSON**, sans retrait de clé, sans exception et sans dépilement. Une vérification à exceptions ne vérifierait plus l'héritage. Aucune valeur héritée n'a changé à ce déplacement.

`incertitude_notes` porte deux notes. La nomenclature des strates (`actifs`, `leurres`) désigne ici les deux classes du présent protocole — liants et non-liants — et n'est pas réécrite, l'héritage étant verbatim ; la clause de portée sur la variabilité stochastique de l'amarrage est conservée telle quelle et est **sans objet** ici, aucun amarrage n'étant exécuté.

**Effectifs faibles.** Le bootstrap stratifié conserve les effectifs d'origine. Sur un tour où les liants se comptent en unités ou en dizaines, les rééchantillonnages de cette strate sont très peu diversifiés et l'IC qui en résulte est large et irrégulier. Ce n'est pas un défaut de la méthode : c'est la quantité d'information disponible. L'IC est rapporté tel quel, et le nombre de liants est écrit à côté de lui.

### 9.4 Points en attente avant passage au statut `gele`

Les cinq points sont **bloquants**. `en_attente` n'est pas vide, et le gel est au statut `redaction`.

| # | Objet | Ce qui doit être établi |
|---|---|---|
| 1 | **Définition opérationnelle du liant** | la colonne réelle portant l'étiquette ou la mesure de liaison, et le seuil appliqué. Deux cas à trancher sur le jeu : si un **KD ajusté** est présent, le seuil porte sur cette colonne ; sinon le critère envisagé est **KD ≤ 1·10⁻⁵ M**. Nom exact de la colonne, unité, traitement des valeurs censurées ou non ajustées |
| 2 | **Codage réel de l'expression** | colonne et valeurs distinguant un design exprimé d'un design non exprimé, et distinguant les deux d'une donnée simplement manquante — un non-exprimé et un exprimé sans liaison détectable peuvent tous deux se présenter comme une absence de mesure, et ne reçoivent pas le même traitement |
| 3 | **Noms exacts des colonnes de métriques à évaluer** | la liste des colonnes évaluées comme classeurs, par leur nom exact dans les fichiers, avec pour chacune la direction déclarée et le programme qui l'a produite. Arrêtée avant tout calcul, et **non allongée ensuite** |
| 4 | **Analogue de similarité de séquence** | l'équivalent, fondé sur l'identité de séquence, des quatre métriques chimiques retirées (§4) : mesure retenue, seuil de regroupement, traitement des longueurs différentes et des designs tronqués |
| 5 | **Champs exacts du manifeste** | identifiants et URL des deux dépôts, empreintes de commit épinglées, dates d'acquisition, SHA-256 des fichiers retenus, effectifs par tour et par classe, doublons internes, définition du liant appliquée, source exacte des deux taux de touche cités en repère historique |

**Pourquoi ces points ne peuvent pas être levés maintenant.** Aucun nom de colonne n'est inventé ici. Les cinq points dépendent du jeu distribué et ne peuvent être établis que **par inventaire effectif**, depuis les dépôts épinglés.

**Pourquoi ils doivent être levés avant les calculs.** Les points 1, 3 et 4 portent chacun sur une décision qui **change le chiffre rapporté** : la définition du liant détermine la classe positive donc l'AUC elle-même ; la liste des colonnes détermine ce qui peut être rapporté ; le seuil de regroupement détermine la part de redondance mesurée. Les fixer après avoir vu une AUC équivaudrait à choisir celle qui donne le meilleur résultat. Les points 2 et 5 rendent applicables des règles déjà figées — le traitement des échecs d'expression, et les clauses d'introuvabilité et de non-substitution — qui restent inopérantes sans eux.

**Règle de levée.** Un point levé après qu'une AUC a été calculée **ne compte pas comme levé** : il est consigné comme levé post hoc, et le passage correspondant est étiqueté `post_hoc=true` au verdict.

**Le passage de `redaction` à `gele` est une décision distincte**, datée dans `journal/decisions.md`, et non une conséquence automatique de la levée des points. Il intervient **après** la levée des cinq points et **avant** tout calcul. Tant que `statut != "gele"`, `scripts/08_valider_externe.py` refuse de s'exécuter et sort en code `GEL_PROVISOIRE`.

---

## 10. Limites reconnues

1. **Aucune référence opposable.** La barre est le hasard. La franchir est un résultat faible, et le verdict doit l'écrire.
2. **Aucun contrôle de trivialité.** Les trois lignes de base chimiques de l'étape 7 ne sont pas transposables (§4) et ne sont pas remplacées. Rien, dans ce protocole, ne distingue une performance d'un tri trivial sur une propriété grossière de la séquence — longueur, composition. C'est la limite la plus sérieuse du présent protocole.
3. **Effectifs faibles et IC larges.** Voir §9.3. Une NON_ETABLIE pourra signifier « pas de séparation » autant que « trop peu de liants pour le dire ». Les deux lectures sont distinguées par le nombre de liants rapporté à côté de l'IC, pas par le verdict.
4. **Redondance du jeu non mesurée à ce jour.** Tant que le point 4 du §9.4 n'est pas levé, aucune métrique ne mesure la part du classement attribuable à des designs quasi identiques.
5. **Jeu non construit pour cet usage.** Les designs testés ont été sélectionnés par le règlement de la compétition, non échantillonnés pour mesurer un pouvoir de classement. Les deux populations ne sont pas tirées de la même manière d'un tour à l'autre, et aucune n'est représentative de l'espace des designs.
6. **Portée de l'héritage.** Les trois blocs importés du gel 07 portent sur la métrique et sur la quantification de l'incertitude. Ils ne transportent ni ses références opposables, ni ses cibles, ni sa règle intersection-union, ni ses lignes de base, ni ses contrôles de biais chimiques. Ce qui est hérité est la **manière de calculer une AUC et son intervalle** — rien de plus.
