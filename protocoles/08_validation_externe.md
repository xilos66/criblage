# Étape 8 — Validation externe sur un jeu de designs protéiques

| | |
|---|---|
| Version | 0.3.0 |
| Statut | **rédaction** — aucun calcul autorisé. Trois points de `en_attente` restent bloquants |
| Date de rédaction | 2026-11-29 |
| Dernière modification | 2026-11-29 — **points 1 et 2 de `en_attente` levés**, et cas b ajouté au §8.1 |
| Gel associé | `protocoles/08_validation_externe.gel.json` |
| Gel — version | 0.3.0 |
| Gel — SHA-256 | `88ea94f883c93c0e0f719407f8d9e8b3f51b6c5eac46282e58cb7749e5cc5079` |
| Gel — empreintes remplacées | 0.2.0 `2acbcf4af7f21bb97a7f06c80dd144fa2ae225612413d8dec9af52398d3d61dd` · 0.1.0 `f0f137f4b83f60815e23dfce0012534808581db727f8ab40504a18379d0924a3` |
| Inventaire source des levées | `journal/inventaire_adaptyv_egfr.md`, du 2026-11-29 |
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

**Pourquoi il est obligatoire mais sans pouvoir décisionnel.** L'exclusion est le traitement juste, mais elle n'est pas neutre : elle retire du dénominateur des designs dont l'échec d'expression, ou la non-reproductibilité, peut être corrélé aux propriétés que les colonnes évaluées mesurent. Ce contrôle est ce qui rend l'exclusion **déclarée** plutôt que seulement chiffrée. Il ne conditionne aucun verdict, parce qu'une règle de décision adossée à ce contrôle reviendrait à écarter les colonnes qui lui déplaisent **après les avoir vues** ; il est obligatoire, parce qu'une limite non mesurée n'est pas une limite déclarée.

#### L'alerte des 5 points est conservée, et elle est tautologique

Le seuil de 5,0 points est conservé, mais **son déclenchement n'est pas un constat sur ce jeu**. Un design non exprimé n'a jamais atteint l'essai de liaison : il ne peut pas être déclaré liant, et le taux de non-expression dans la classe des liants est **nul par construction**. L'inventaire du 2026-11-29 le confirme — 0 % chez les liants contre ≈ 28 % chez les non-liants en R1, et 0 % contre ≈ 6 % en R2.

L'alerte se déclenchera donc **nécessairement sur les deux tours**. Elle est conservée parce que son chiffre renseigne sur l'ampleur de l'exclusion ; sa nature tautologique est inscrite au gel pour qu'elle ne soit **jamais lue comme un résultat**.

Le codage réel de l'expression, qui conditionnait l'application de cette règle, est **fixé ci-dessus** depuis la version 0.3.0 : le point 2 de `en_attente` est levé.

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

**Deux points sur cinq sont levés depuis la version 0.3.0.** Les **trois restants sont bloquants**, `en_attente` n'est pas vide, et le gel demeure au statut `redaction`.

#### Points levés

| # | Objet | Levé le | Bloc qui le porte | Source |
|---|---|---|---|---|
| 1 | **Définition opérationnelle du liant** | 2026-11-29, v0.3.0 | `definition_liant` — voir §7.0 | inv. §3 et §7 |
| 2 | **Codage réel de l'expression** | 2026-11-29, v0.3.0 | `codage_expression` — voir §8.1 | inv. §4 |

**Attestation.** Les deux points sont levés **après** l'inventaire du jeu distribué et **avant tout calcul** de métrique. Aucune AUC n'a été calculée sur ce jeu à la date de levée, et le statut est demeuré `redaction` pendant toute l'opération : la condition de la règle de levée est satisfaite, et les deux points **ne sont pas levés post hoc** (`post_hoc: false`).

#### Points restants

| # | Objet | Ce qui doit être établi |
|---|---|---|
| 3 | **Noms exacts des colonnes de métriques à évaluer** | la liste des colonnes évaluées comme classeurs, par leur nom exact dans les fichiers, avec pour chacune la direction déclarée et le programme qui l'a produite. Arrêtée avant tout calcul, et **non allongée ensuite** |
| 4 | **Analogue de similarité de séquence** | l'équivalent, fondé sur l'identité de séquence, des quatre métriques chimiques retirées (§4) : mesure retenue, seuil de regroupement, traitement des longueurs différentes et des designs tronqués |
| 5 | **Champs exacts du manifeste** | identifiants et URL des deux dépôts, empreintes de commit épinglées, dates d'acquisition, SHA-256 des fichiers retenus, effectifs par tour et par classe, doublons internes, définition du liant appliquée, source exacte des deux taux de touche cités en repère historique |

**Pourquoi ils ne peuvent pas être levés par le seul inventaire.** Le point 5 en dépend et peut l'être ; les points 3 et 4 exigent en plus des décisions que l'inventaire documente sans trancher — quelles colonnes, sur quel socle commun aux deux tours, et selon quelle mesure de redondance, l'inventaire ayant établi qu'aucune matrice design × design n'existe dans les dépôts.

**Pourquoi ils doivent être levés avant les calculs.** Les points 3 et 4 portent chacun sur une décision qui **change le chiffre rapporté** : la liste des colonnes détermine ce qui peut être rapporté ; le seuil de regroupement détermine la part de redondance mesurée. Les fixer après avoir vu une AUC équivaudrait à choisir celle qui donne le meilleur résultat. Le point 5 rend applicables des règles déjà figées — les clauses d'introuvabilité et de non-substitution — qui restent inopérantes sans lui.

**Règle de levée.** Un point levé après qu'une AUC a été calculée **ne compte pas comme levé** : il est consigné comme levé post hoc, et le passage correspondant est étiqueté `post_hoc=true` au verdict.

**Le passage de `redaction` à `gele` est une décision distincte**, datée dans `journal/decisions.md`, et non une conséquence automatique de la levée des points. Il intervient **après** la levée des cinq points — deux l'étant, trois restant — et **avant** tout calcul. Tant que `statut != "gele"`, `scripts/08_valider_externe.py` refuse de s'exécuter et sort en code `GEL_PROVISOIRE`.

---

## 10. Limites reconnues

1. **Aucune référence opposable.** La barre est le hasard. La franchir est un résultat faible, et le verdict doit l'écrire.
2. **Aucun contrôle de trivialité.** Les trois lignes de base chimiques de l'étape 7 ne sont pas transposables (§4) et ne sont pas remplacées. Rien, dans ce protocole, ne distingue une performance d'un tri trivial sur une propriété grossière de la séquence — longueur, composition. C'est la limite la plus sérieuse du présent protocole.
3. **Effectifs faibles et IC larges.** Voir §9.3. Une NON_ETABLIE pourra signifier « pas de séparation » autant que « trop peu de liants pour le dire ». Les deux lectures sont distinguées par le nombre de liants rapporté à côté de l'IC, pas par le verdict. Depuis la version 0.3.0 les effectifs sont connus et figés : **R1 compte 8 liants** sous la règle principale, **5** sous la sensibilité, pour une population d'évaluation de **127 designs** sur 202 — les 75 autres sortant au titre des deux cas du §8.1. **R2 compte 55 liants** sous la règle principale, **46** sous la sensibilité, pour **380 designs** sur 402. La limite n'est donc plus une prévision : sur R1, l'IC sera large parce que la classe positive compte moins d'une dizaine de designs, et aucun choix de méthode ne peut y remédier.
4. **La population d'évaluation est réduite, et la réduction n'est pas aléatoire.** 37 % des designs de R1 et 5,5 % de ceux de R2 sortent de l'évaluation au titre du §8.1. C'est le traitement juste — leur statut de liaison n'est pas établi — mais la sortie est corrélée aux propriétés des designs, et c'est précisément ce que le contrôle de distribution exclus/inclus mesure sans pouvoir le corriger. Sur R1, une colonne évaluée l'est sur un tiers de designs en moins que le jeu distribué n'en contient.
5. **Redondance du jeu non mesurée à ce jour.** Tant que le point 4 du §9.4 n'est pas levé, aucune métrique ne mesure la part du classement attribuable à des designs quasi identiques. L'inventaire a par ailleurs établi qu'aucun des deux dépôts ne contient de matrice de similarité design × design : la mesure devra être produite depuis les colonnes `sequence`, qui sont complètes aux deux tours.
6. **Jeu non construit pour cet usage.** Les designs testés ont été sélectionnés par le règlement de la compétition, non échantillonnés pour mesurer un pouvoir de classement. Les deux populations ne sont pas tirées de la même manière d'un tour à l'autre, et aucune n'est représentative de l'espace des designs.
7. **Portée de l'héritage.** Les trois blocs importés du gel 07 portent sur la métrique et sur la quantification de l'incertitude. Ils ne transportent ni ses références opposables, ni ses cibles, ni sa règle intersection-union, ni ses lignes de base, ni ses contrôles de biais chimiques. Ce qui est hérité est la **manière de calculer une AUC et son intervalle** — rien de plus.
