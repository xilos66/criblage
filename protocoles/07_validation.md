# Étape 7 — Protocole de validation

| | |
|---|---|
| Version | 0.13.1 |
| Statut | **gelé** le 2026-09-25 |
| Date de rédaction | 2026-09-24 |
| Gel associé | `protocoles/07_validation.gel.json` |
| Gel — version | 0.9.0 |
| Gel — SHA-256 | `3b8f94a989d9f1a55cbf101baefa2ae8dd02814aee3b9c09a7655b8e72ad8ca2` |

---

## 0. Portée et règle de gel

Ce document fixe le protocole de validation **avant** l'écriture des étapes 1 à 6, afin que le protocole ne puisse pas être ajusté au vu des résultats qu'il doit juger.

Les valeurs opérationnelles sont dans `07_validation.gel.json`. Le code de validation les lit et ne les recalcule pas. À l'exécution, `scripts/07_valider.py` :

1. recalcule le SHA-256 du fichier de gel et le compare à celui inscrit ci-dessus ; en cas d'écart, il sort en code retour non nul ;
2. refuse de s'exécuter sur une cible d'étalonnage tant que `statut != "gele"` ;
3. n'écrit jamais de résultat partiel silencieux ;
4. recalcule le SHA-256 du **présent document** et le compare à celui inscrit dans `protocoles/07_validation.sha256` ; en cas d'écart, il sort en code retour non nul.

Toute modification du présent document ou du gel est datée dans `journal/decisions.md`, avec incrément de version. Les versions antérieures ne sont pas réécrites. Toute modification du présent document s'accompagne de la mise à jour de `protocoles/07_validation.sha256` dans le même commit.

---

## 1. Question posée

Le classement produit par le pipeline sépare-t-il les actifs des leurres mieux que le criblage DOCK 3.6 publié par DUD-E sur ses propres jeux, sur `aces` (acétylcholinestérase) et sur `casp3` (caspase-3) ?

**Nature de la comparaison, assumée explicitement.** Les deux références (0,8067 et 0,7194) sont des constantes, pas des distributions. Les scores individuels du criblage DUD-E ne sont pas disponibles : seules les valeurs agrégées sont publiées. Aucun test apparié n'est donc possible. On compare un intervalle de confiance à un nombre fixe. C'est structurellement plus faible qu'une comparaison appariée, et le protocole le consigne plutôt que de le masquer.

**Ce point n'est pas réglé par le changement de référence.** Passer d'une référence héritée à une référence publiée rend le jeu identifiable ; cela ne rend pas la comparaison appariée. La faiblesse décrite ici subsiste intégralement.

**Références héritées.** Les valeurs 0,695 (AChE) et 0,490 (cruzaïne), issues d'un pipeline antérieur distinct de ce projet, sont abandonnées comme critère. Elles sont conservées comme repères historiques : mentionnées au verdict, jamais opposées au résultat.

---

## 2. Statut des références externes

**Règle générale** *(assouplie le 2026-09-25 ; voir §13 point 1 et le journal)*. Une référence externe est **opposable** — c'est-à-dire utilisable comme seuil de décision — si et seulement si les quatre éléments suivants sont établis **et consignés au manifeste** :

1. **la source distribue elle-même le jeu qu'elle a criblé** ;
2. **le programme et sa version sont nommés** ;
3. **la métrique est définie sans ambiguïté** ;
4. **les effectifs mesurés par comptage concordent avec ceux que la source annonce**.

À défaut, la référence est **déclassée en repère historique** : mentionnée dans le verdict, jamais opposée au résultat.

**Écart d'effectif.** Tout écart entre les effectifs comptés et les effectifs annoncés est **déclaré, chiffré, et ramène la référence au statut `a_verifier`**. Il n'est jamais absorbé ni arrondi.

**Conséquence de lecture — le seuil de tolérance est nul.** Si les effectifs comptés divergent de ceux annoncés par la source, la référence n'est pas opposable, **quelle que soit l'ampleur de l'écart**. Un écart de six actifs sur 453 n'est pas un arrondi : il signifie que le fichier téléchargé n'est pas celui que la source décrit, et rien n'indique lequel des deux a servi à produire la valeur de référence. L'écart est consigné au verdict plutôt qu'absorbé.

Mise en œuvre : la concordance est testée par égalité exacte sur les actifs **et** sur les leurres. Aucun seuil, aucune marge relative, aucune tolérance paramétrable — il n'existe pas de réglage par lequel un écart pourrait être toléré.

Motif de la règle : une AUC n'est comparable qu'à composition et ratio actifs/leurres comparables. Deux jeux différents sur la même protéine produisent des AUC qui ne se comparent pas, et l'écart entre eux peut excéder l'écart que l'on cherche à mesurer.

**Pourquoi la règle antérieure a été remplacée.** Elle exigeait des empreintes SHA-256 concordantes. Aucune publication de criblage virtuel ne distribue les empreintes de ses jeux — DUD-E pas davantage. La règle rendait donc inopposable *toute* référence de la littérature, ce qui vidait le critère de réussite de son objet. La nouvelle formulation est plus exigeante sur ce qui est vérifiable — quatre éléments nommés, dont un comptage effectif — et cesse d'exiger ce qui ne l'est pour personne.

**Unités.** Une `reference_auc` est une fraction dans [0, 1]. DUD-E publie des pourcentages : 80,67 se transcrit `0.8067`. `src/criblage/erreurs.py` refuse toute référence hors de cet intervalle et sort en code `CONFIGURATION`, jamais en 0. Le contrôle est appliqué au chargement du gel par tous les scripts.

**Ce que la lecture de l'article établit.** L'article fondateur de DUD-E (Mysinger, Carchia, Irwin, Shoichet, *J. Med. Chem.* 2012) et les pages de cible permettent d'établir :

- les colonnes `AUC` et `Log AUC` proviennent de criblages **DOCK 3.6 avec désolvatation de ligand SEV**, menés par les auteurs sur leurs propres jeux ;
- `AUC` est l'AUC ROC exprimée en pourcentage — l'article définit le logAUC comme « complètement analogue à l'AUC, dans l'espace transformé » ;
- `Log AUC` est le logAUC ajusté sur trois décades (borne 0,001), duquel est soustrait le logAUC de la courbe aléatoire (14,462 %), de sorte que le hasard vaut 0 % ;
- la concordance est vérifiable : l'article annonce un logAUC moyen de 22,8 % sur les 102 cibles, et la moyenne des onze cibles que j'ai relevées vaut 22,4 %.

**Ce que la lecture n'établit pas, et ne pourra pas établir.** DUD-E n'a jamais publié d'empreinte de ses fichiers. L'identité exacte entre le jeu criblé en 2012 et celui distribué aujourd'hui **n'est pas démontrable par empreinte**. Elle ne peut être étayée que par concordance de source, de programme, de métrique et d'effectifs.

**Application des quatre critères aux deux cibles d'étalonnage.**

| Critère | `aces` et `casp3` |
|---|---|
| 1 — la source distribue le jeu qu'elle a criblé | **satisfait** : DUD-E publie l'AUC sur la page de la cible dont il distribue `actives_final.ism` et `decoys_final.ism` |
| 2 — programme et version nommés | **satisfait** : DOCK 3.6, désolvatation de ligand SEV |
| 3 — métrique définie sans ambiguïté | **satisfait** : AUC ROC en pourcentage, le logAUC étant défini dans l'article comme son analogue en espace transformé |
| 4 — effectifs concordants | **satisfait** le 2026-09-25 : 453 / 26 250 comptés sur `aces`, 199 / 10 700 sur `casp3`, écart nul |

**Les deux références sont `opposable: true` depuis le 2026-09-25.** Le comptage a par ailleurs établi la sémantique des colonnes de DUD-E, que la source ne documente pas : `actives_final.ism` contient le nombre de la colonne `Clustered`, `decoys_final.ism` celui de la colonne `Decoys`, concordance exacte sur les trois cibles téléchargées. Les colonnes `Raw` et `Exp.` ne correspondent à aucun fichier distribué.

Ce basculement porte une limite propre, déclarée au **§12.9** : le critère 4 de cette première acquisition n'est pas une vérification indépendante.

**Procédure de vérification**, à exécuter avant le passage au statut `gele` :

1. télécharger les jeux depuis DUD-E et remplir `data/reference/<cible>/MANIFESTE.json` ;
2. y consigner les quatre critères, dont les effectifs comptés **et** les effectifs annoncés par la source, avec leur écart chiffré ;
3. inscrire la conclusion dans `journal/decisions.md` et basculer `statut`.

**Effet d'un déclassement.** Le verdict de la cible concernée devient `SANS_REFERENCE_OPPOSABLE`. La cible ne peut alors pas valoir REUSSITE au titre du critère externe, et le verdict global ne peut pas être REUSSITE. Le pipeline reste évalué — AUC, IC, lignes de base, contrôles de biais sont tous calculés et consignés — mais l'objectif de `CLAUDE.md` (« dépasser ces deux AUC ») n'est pas jugeable. Ce cas est un résultat, pas une panne.

---

## 3. Métriques

- **Primaire : AUC ROC.** Imposée par la forme des références. Une seule métrique décide du verdict.
- **Secondaires, consignées sans pouvoir décisionnel :** EF 0,5 % / 1 % / 5 %, BEDROC (α = 20 et α = 80,5), **logAUC**, AUC pondérée par grappe, et les **écarts de déduplication** sur l'AUC, l'EF et le logAUC (§5).

Les secondaires mesurent l'enrichissement précoce, qui est ce qui compte en usage réel. La hiérarchie est figée ici précisément pour interdire de promouvoir après coup la métrique la plus favorable. `promotion_metrique_secondaire_interdite: true`.

**Sur le logAUC.** Il est calculé selon la définition de DUD-E : logAUC ajusté sur trois décades, borne 0,001, duquel est soustrait le logAUC de la courbe aléatoire (14,462 %), de sorte que **le hasard vaut 0 %**. Cette convention est retenue pour que nos valeurs soient lisibles à côté de celles que DUD-E publie — 24,73 pour `aces`, 16,05 pour `casp3`, moyenne 22,8 sur les 102 cibles. **Aucun pouvoir décisionnel** : le logAUC est consigné au verdict, il n'entre ni dans REUSSITE ni dans ECHEC, et il ne peut pas être promu après coup.

---

## 4. Jeux de référence

Manifeste obligatoire par cible (`data/reference/<cible>/MANIFESTE.json`) : source, version, URL, date de téléchargement, SHA-256 des fichiers d'actifs et de leurres, effectifs, ratio. Absence ou non-conformité du manifeste ⇒ code retour non nul.

Les données de `data/` sont en lecture seule une fois acquises et ne sont pas versionnées ; seules les empreintes le sont (`data/CHECKSUMS.sha256`).

---

## 5. Décisions de traitement figées

| Décision | Choix | Motif |
|---|---|---|
| Unité d'analyse | molécule parente (InChIKey sans couche stéréo) | un composé = une ligne de classement |
| Tautomères, protomères, stéréoisomères | agrégation par `max` du score | l'étape 2 en génère plusieurs par molécule |
| Doublon actif/leurre | erreur fatale | contamination du jeu, pas un avertissement |
| Échec d'amarrage | rang le plus mauvais, **jamais exclusion** | exclure avantage ou pénalise selon que l'échec touche actifs ou leurres, et rend l'AUC non comparable |
| Écart de taux d'échec actifs vs leurres | signalé au-delà de 5 points | indice de biais différentiel |
| Ex aequo | rang moyen | l'estimateur U de Mann-Whitney les traite correctement, un tri naïf non |
| **Dénominateur des métriques** | **effectifs bruts, tels que distribués** | voir ci-dessous |

### Dénominateur : effectifs bruts, non dédupliqués

*Décision arrêtée le 2026-09-25, avant tout calcul d'AUC.*

Les fichiers de leurres distribués par DUD-E contiennent des **doublons internes** : molécules distinctes par leur ligne SMILES mais identiques par InChIKey. Relevé à l'acquisition — 21 sur `aces`, 5 sur `casp3`, 27 sur `esr1`. Aucun sur les actifs, aucun recouvrement actifs/leurres.

**Toutes les métriques se calculent sur les effectifs bruts**, tels que distribués : 26 250 leurres pour `aces`, 10 700 pour `casp3`. Pas sur les effectifs dédupliqués (26 229 et 10 695).

**Motif.** C'est le seul choix qui garantit de comparer à la même grandeur que la référence. Rien n'indique que DUD-E ait dédupliqué ses fichiers avant de calculer l'AUC qu'il publie ; calculer sur un effectif dédupliqué comparerait deux grandeurs différentes. Le choix est figé ici, avant les résultats, pour qu'il ne puisse pas être renversé après les avoir vus.

**Obligations qui l'accompagnent.**

1. Le nombre de doublons internes est consigné **au manifeste et au verdict**.
2. L'écart que la déduplication produirait sur l'**AUC**, l'**EF** et le **logAUC** est calculé et rapporté comme métrique secondaire.
3. **Si cet écart dépasse un millième (0,001)** sur l'une de ces métriques, il est signalé **en toutes lettres** dans le verdict.

Cette troisième obligation est la contrepartie du choix : elle interdit que la convention retenue masque un effet qui ne serait pas négligeable. Le choix n'est pas révisable au vu du résultat, mais son coût est mesuré et publié.

Noter la tension, assumée : l'unité d'analyse du tableau ci-dessus est la molécule parente, ce qui plaide pour la déduplication, tandis que le dénominateur retient l'effectif brut, ce qui plaide pour la comparabilité. Les deux règles coexistent parce qu'elles servent deux fins distinctes — l'agrégation des états d'une même molécule produite par notre étape 2, et la comparabilité avec un chiffre calculé ailleurs sur un fichier non dédupliqué.

---

## 6. Estimation de l'incertitude

- **Bootstrap stratifié** : rééchantillonnage avec remise, séparément dans les actifs et dans les leurres, effectifs d'origine conservés. La stratification est nécessaire : un bootstrap non stratifié fait varier le ratio actifs/leurres, ce qui déplace les métriques d'enrichissement.
- **10 000 réplicats**, graine consignée dans `provenance.json`.
- **IC 95 % par percentile** (2,5 % / 97,5 %), IC BCa calculé en parallèle pour contrôle. Si les bornes basses diffèrent de plus de 0,01, l'écart est signalé et c'est la borne la plus basse qui sert au verdict.

**Portée.** Le bootstrap capture la variabilité d'échantillonnage du jeu. Il ne capture pas la variabilité stochastique de l'amarrage, mesurée séparément (§8). Les deux ne se confondent pas et ne s'additionnent pas dans l'IC rapporté.

---

## 7. Règle de décision

Pour chaque cible d'étalonnage :

> **SANS_REFERENCE_OPPOSABLE** si `opposable == false` (§2).
> Sinon **REUSSITE** si borne inférieure de l'IC 95 % de l'AUC > référence.
> Sinon **ECHEC**, y compris lorsque l'AUC ponctuelle dépasse la référence sans que la borne basse la dépasse.

**Verdict global : REUSSITE si et seulement si les deux cibles sont en REUSSITE.** Test intersection-union : l'exigence de conjonction contrôle déjà le risque de première espèce. Aucune correction de multiplicité n'est appliquée, et aucune ne sera ajoutée a posteriori.

**Condition de lecture sur les propriétés, non bloquante.** Elle remplace la clause « > 0,5 » de la cruzaïne, devenue sans objet : les deux références sont désormais largement au-dessus du hasard.

Le verdict consigne, pour chaque cible, **l'écart entre l'AUC du pipeline et celle de la ligne de base « propriétés seules »** (§8). Si cet écart est inférieur à 0,05, le verdict écrit en toutes lettres que l'avantage du pipeline sur un simple tri physicochimique est faible, et qu'une REUSSITE éventuelle ne peut pas être attribuée à l'amarrage.

Motif, particulièrement aigu sur `casp3` : la poche S1 de la caspase-3 reconnaît un aspartate, ses actifs sont donc acides et souvent peptidomimétiques. Un enrichissement obtenu par tri physicochimique franchirait la barre sans rien démontrer — une REUSSITE par biais de propriétés, c'est-à-dire un faux succès pré-enregistré. La condition **n'entre pas** dans REUSSITE/ECHEC, mais elle se lit au même rang que le verdict.

---

## 8. Lignes de base obligatoires

Calculées sur les mêmes jeux, avec les mêmes IC, **avant** de regarder le résultat du pipeline complet.

| Ligne de base | Ce qu'elle teste |
|---|---|
| Hasard (AUC = 0,5 analytique) | repère |
| Score Vina brut, sans rescoring ni consensus | les étapes 5 et 6 apportent-elles quelque chose |
| Similarité 2D (Tanimoto ECFP4 max contre le ligand co-cristallisé) | le pipeline 3D bat-il un calcul trivial |
| Propriétés seules (masse, logP, charge nette, donneurs, accepteurs → régression logistique en validation croisée) | le classement n'est-il qu'un tri physicochimique |

La dernière est la plus importante et la plus souvent omise. Les leurres DUD-E sont construits pour ressembler aux actifs en propriétés et différer en topologie ; un enrichissement élevé conjoint à une ligne de base « propriétés seules » élevée signale un biais du jeu, pas une performance du pipeline.

**Elle a cessé d'être seulement diagnostique.** Depuis l'adoption de `casp3` comme cible d'étalonnage, la ligne « propriétés seules » alimente la condition de lecture du §7. Elle n'est plus une information de contexte parmi d'autres : elle conditionne la manière dont une REUSSITE doit être lue.

**Reproductibilité de l'amarrage.** Cinq réexécutions de l'étape 4 à graines distinctes, par cible. L'écart-type de l'AUC entre réexécutions est consigné. S'il dépasse la demi-largeur de l'IC bootstrap, l'exhaustivité de Vina est insuffisante et doit être relevée — décision prise sur ce critère chiffré, pas à l'œil.

---

## 9. Contrôles de biais du jeu

Consignés systématiquement comme contexte de lecture de l'AUC, sans effet sur le verdict :

- asymétrie chimique actifs/leurres : distribution de similarité intra-classe contre inter-classe (type AVE / DOE) ;
- redondance des actifs : regroupement par Tanimoto ECFP4 ≥ 0,7, nombre de grappes rapporté à côté du nombre d'actifs ;
- **AUC pondérée par grappe**, pour éviter qu'une seule série chimique surreprésentée porte le résultat.

---

## 10. Discipline d'évaluation

C'est la partie du protocole la plus facile à contourner sans s'en apercevoir, donc la plus explicitement contrainte.

1. **Tout réglage de paramètre se fait sur la seule cible de développement.** Boîte d'amarrage, seuils de filtrage, exhaustivité, choix et poids des fonctions de rescoring, règle de consensus : tout cela se règle sur la cible de développement et sur elle seule.
2. **`aces` et `casp3` ne sont calculées qu'une fois les paramètres des étapes 1 à 6 figés et empreintés** (SHA-256 de la configuration et du code consignés avant le passage).
3. **Un passage par cible d'étalonnage est prévu.**
4. **Tout nouveau passage sur `aces` ou `casp3` après modification d'un paramètre est consigné comme tel** : ligne au registre `journal/evaluations.md` (date, cible, SHA-256 de la config, du code et du gel, motif), et `post_hoc: true` dans `verdict.json`.
5. **Un résultat post-hoc ne peut pas valoir verdict de réussite.** Il est conservé et publié, étiqueté.
6. `scripts/07_valider.py` refuse de s'exécuter (code retour non nul) si la configuration a changé depuis le passage précédent sans entrée de registre correspondante.

**Cible de développement : ESR1, récepteur des œstrogènes α** (`esr1` dans le gel). Choix arrêté le 2026-09-24, renommée le 2026-09-25 pour porter le code DUD-E — la source ne séparant pas agoniste et antagoniste, le suffixe `_ant` suggérait une distinction qu'elle ne fait pas.

**Ce que le choix établit réellement.** ESR1 offre un jeu DUD-E de bonne taille — `esr1`, PDB 1sj0 — sur une poche hydrophobe enfouie et bien délimitée, avec des structures à haute résolution.

*Effectifs annoncés par DUD-E, non vérifiés.* La page de la cible publie quatre nombres sous les en-têtes `Raw` 1 297, `Clustered` 383, `Exp.` 136, `Decoys` 20 685. **La page ne définit aucune de ces colonnes.** Le nombre d'actifs du fichier `actives_final.ism`, qui est le seul qui compte pour ce protocole, n'est aucun des quatre tant qu'il n'a pas été établi par comptage et empreinte SHA-256. Les mêmes en-têtes pour `aces` donnent 1 581 / 453 / 487 / 26 250. C'est une cible de réglage confortable, et elle appartient à une famille distincte de celle des cibles d'étalonnage. Cela suffit au rôle qu'on lui demande : régler des paramètres ailleurs que sur les cibles jugées.

**Ce que le choix n'établit pas.** La justification initiale — « la même cible sous deux philosophies opposées de construction des leurres » — était trop forte et est retirée. Deux raisons :

1. **DUD-E ne sépare pas agoniste et antagoniste.** `esr1` est une cible unique, quand LIT-PCBA distingue `ESR_ago` (13 actifs) de `ESR_antago` (88 actifs / 3 820 inactifs). Les deux jeux ne portent donc pas sur le même ensemble d'actifs, et un réglage qui tiendrait dans les deux ne démontrerait pas ce que j'avançais : la différence observée mélangerait l'effet du mode de construction des leurres et celui du changement de définition des actifs. Les deux facteurs ne sont pas séparables ici.
2. **LIT-PCBA est indisponible.** Au 25/09/2026, les deux archives publiées par le site (`full_data.tgz`, `AVE_unbiased.tgz`) répondent 404, et LIT-PCBA n'offre aucun téléchargement par cible — seulement ces archives globales. Le versant LIT-PCBA du raisonnement est donc, en pratique, hors d'atteinte.

Le choix d'ESR1 reste valable sur son versant DUD-E seul. Il est simplement moins argumenté qu'annoncé, et cette réduction est consignée plutôt que compensée par un autre argument.

**À vérifier avant le statut `gele`** : l'identité et les effectifs réels du jeu `esr1` par téléchargement et empreinte SHA-256. Les chiffres ci-dessus sont lus sur la page de DUD-E — ce sont des déclarations, pas des mesures.

Critères ayant servi au choix : actifs et leurres disponibles dans DUD-E ou LIT-PCBA, structure expérimentale de bonne résolution, site de liaison bien défini, difficulté intermédiaire — et, ajouté ici, **famille structurale distincte de celles des deux cibles d'étalonnage** (ni protéase à cystéine comme `casp3`, ni hydrolase à sérine comme `aces`), pour que le réglage ne soit pas de fait un réglage sur un proche voisin des cibles d'évaluation.

Ce critère a une contrepartie qui doit être lue avec lui : écarter la proximité de famille crée un écart de famille entre la cible de réglage et les cibles jugées, et cet écart n'est pas résolu par le protocole. Voir §12.6, où il est consigné comme limite déclarée.

---

## 11. Sorties

`verdict.json` par cible et par passage, sous `resultats/<cible>/<horodatage>-<sha-config>/` : AUC ponctuelle, bornes de l'IC 95 %, référence et son statut d'opposabilité, verdict, condition plancher-hasard le cas échéant, métriques secondaires, lignes de base avec leurs IC, indicateurs de biais, taux d'échec d'amarrage par classe, écart-type entre réexécutions, graine, empreintes du code, de la configuration et du gel, versions des logiciels, drapeau `post_hoc`.

**Codes retour.** La distinction structurante est **« a conclu » contre « n'a pas pu conclure »**, et non « succès » contre « échec ». Un verdict négatif est une conclusion : il sort en 0.

| Code | Nom | Sens |
|---|---|---|
| 0 | `CONCLU` | conclusion rendue et écrite, quel qu'en soit le sens |
| 1 | `ERREUR_INATTENDUE` | exception non prévue ; l'état du résultat est indéterminé |
| 2 | `CONFIGURATION` | configuration ou gel absent, illisible, incohérent avec le protocole |
| 3 | `DONNEE_INTROUVABLE` | jeu, structure ou fichier non localisable dans les sources déclarées |
| 4 | `INTEGRITE` | donnée obtenue mais empreinte SHA-256 attendue non respectée |
| 5 | `CONFORMITE` | donnée acquise mais non conforme (effectif nul, doublon actif/leurre, format) |
| 6 | `GEL_PROVISOIRE` | opération interdite tant que le gel n'est pas au statut `gele` |
| 7 | `DISCIPLINE` | règle du §10 enfreinte (passage non consigné, config modifiée sans justification) |

La table fait foi dans le gel (`codes_retour`), pas dans le code : `src/criblage/erreurs.py` la lit au chargement et **refuse de s'initialiser** si ses propres constantes en divergent. Cela interdit qu'un code retour soit redéfini dans le code sans passer par le gel.

**Agrégation.** Lorsqu'une exécution rencontre plusieurs défaillances, le code retenu est le plus grave selon `ordre_gravite` — `0 < 3 < 5 < 4 < 2 < 7 < 6 < 1`. Un manque de donnée ou de conformité se rattrape par une nouvelle acquisition ; une atteinte à la discipline ou au gel engage la validité du protocole ; une erreur inattendue laisse l'état indéterminé et prime sur tout. Une exécution partielle ne sort jamais en 0.

Un verdict ECHEC est livré et versionné au même titre qu'une réussite.

---

## 12. Limites reconnues

Inscrites ici pour être lues avec le résultat, pas découvertes après.

1. **Comparaison non appariée à une constante** (§1). Les valeurs publiées par DUD-E sont des agrégats ; les scores individuels du criblage DOCK 3.6 ne sont pas distribués. Le changement de référence n'a rien réglé ici : il a rendu le jeu identifiable, pas la comparaison appariée.

2. **La règle d'opposabilité établit une concordance, pas une identité.** C'est la limite principale.

   Les quatre critères du §2 sont vérifiables et ils sont vérifiés. Ils n'établissent pas pour autant que **le fichier distribué aujourd'hui est celui qui a été criblé à l'époque**. DUD-E n'a jamais publié d'empreinte de ses jeux, et aucune publication de criblage virtuel ne le fait ; rien ne permet donc d'exclure qu'un jeu ait été corrigé, complété ou regénéré entre la publication de 2012 et le téléchargement d'aujourd'hui. Le critère 4 — concordance des effectifs — rend une substitution massive improbable, il ne l'exclut pas, et il ne dit rien d'un remplacement à effectif constant.

   **Ce résidu est déclaré, non levé.** Aucune procédure du protocole ne le réduit, et aucune n'est prévue pour cela. Une REUSSITE comme un ECHEC se lisent sous cette réserve : la comparaison porte sur un jeu concordant avec celui de la publication, non sur un jeu prouvé identique.

3. **Le dispositif est entièrement intérieur à DUD-E.** Les deux cibles d'étalonnage (`aces`, `casp3`), leurs leurres, la barre de référence à franchir et le seul versant accessible de la cible de développement (`esr1`) proviennent tous de la même source. LIT-PCBA, qui aurait fourni une exposition indépendante, est inaccessible depuis le 25/09/2026 et ne figure plus au dispositif que nominalement.

   Conséquences. Une particularité systématique de la construction des jeux DUD-E affecte les deux côtés de la comparaison — ce qui en annule une partie, mais enferme la validation dans les hypothèses d'un unique benchmark. Ce que le protocole mesurera n'est pas « le pipeline est bon », mais « le pipeline se comporte bien sur DUD-E, jugé à l'aune de DUD-E ». Une REUSSITE ne serait pas transposable hors de ce cadre sans validation sur une source indépendante, qui n'est pas prévue.

   **Cette limite n'est pas compensée.** Aucun contrôle du §9, aucune ligne de base du §8 ne la corrige : ils s'exercent tous à l'intérieur du même jeu. Elle est déclarée, et c'est tout ce que le protocole en fait.

4. **Biais connus de construction des leurres.** Les leurres DUD-E sont appariés en propriétés et dissemblables en topologie, ce qui gonfle les performances apparentes des méthodes sensibles à la topologie. Les contrôles du §9 et la ligne de base « propriétés seules » l'objectivent, ils ne le corrigent pas. Le point 3 ci-dessus en aggrave la portée : le biais est désormais présent des deux côtés de la comparaison.

5. **Une seule cible de développement** limite la généralité des paramètres retenus : rien ne garantit qu'ils transfèrent à `aces` et à `casp3`. C'est le prix de l'absence de réglage sur les cibles d'évaluation, et c'est le bon prix à payer.

6. **Écart de famille structurale entre la cible de développement et les cibles d'étalonnage.** ESR1 est un récepteur nucléaire dont le site est une poche hydrophobe enfouie, fermée, sans partenaire catalytique. `aces` et `casp3` sont des hydrolases à site catalytique : site ouvert ou en gorge, résidus catalytiques définis, reconnaissance gouvernée en partie par des interactions polaires orientées et par l'état de protonation de ces résidus. Les paramètres qui optimisent le criblage sur ESR1 — dimensions et centrage de la boîte, exhaustivité, pondération relative des termes hydrophobes et des liaisons hydrogène dans le rescoring, seuils de filtrage amont — n'ont **aucune raison mécanique** de rester optimaux sur une hydrolase. Le critère de famille distincte posé au §10 écarte le réglage sur un proche voisin des cibles d'évaluation ; il ne garantit pas le transfert, et le fait même d'écarter la proximité crée cet écart. **C'est une limite du protocole, pas un point réglé.** Conséquence de lecture : un ECHEC sur `aces` ou sur `casp3` ne permet pas de distinguer un pipeline sans valeur d'un pipeline dont les paramètres, réglés hors famille, sont simplement mal transposés. Le protocole n'arbitre pas entre ces deux explications et ne doit pas être lu comme le faisant.

   L'adoption de `casp3` atténue cet écart sans le supprimer : elle restaure la protéase à cystéine que la cruzaïne apportait, mais la cible de réglage reste un récepteur nucléaire face à deux hydrolases.

7. **Le bootstrap ne couvre pas l'incertitude de préparation** (protonation, choix du site, conformère de référence). Ces choix sont figés et empreintés, non échantillonnés. Cette limite passe au premier plan avec le changement de référence : la comparaison oppose désormais notre préparation d'`aces` et de `casp3` à celle des auteurs de DUD-E sur les mêmes protéines. L'écart de préparation devient une source de différence de premier ordre, et il n'est pas mesuré.

8. **La barre est haute et l'ECHEC est l'issue la plus probable** (§7). Voir l'estimation portée au journal le 2026-09-25 : franchir les références demande une AUC ponctuelle de l'ordre de 0,83 sur `aces` et 0,76 sur `casp3`, quand un pipeline Vina se situe habituellement autour de 0,55-0,60 sur DUD-E. Cette limite est inscrite **avant** les calculs pour qu'un ECHEC ne puisse pas être relu après coup comme une surprise, ni une REUSSITE comme une confirmation d'un critère facile.

9. **Le critère 4 de la première acquisition n'est pas indépendant.** Les effectifs annoncés ont été inscrits dans la configuration **après** le comptage, en retenant les colonnes qui concordaient — la page de DUD-E publie quatre effectifs (`Raw`, `Clustered`, `Exp.`, `Decoys`) sans les définir. Le « 4/4 » du 2026-09-25 enregistre donc une concordance qui a servi à choisir la colonne, et non une vérification indépendante.

   *Ce qui l'atténue* : la même paire de colonnes concorde **exactement** sur trois cibles de tailles très différentes — 453/26 250, 199/10 700, 383/20 685. Un choix arbitraire parmi quatre colonnes ne produirait pas cela.

   *Ce qui reste ouvert* : rien ne dit qu'un tiers, partant de la page seule et sans faire le comptage, aurait désigné ces mêmes colonnes. La sémantique retenue est inférée, pas documentée par la source.

   *Portée dans le temps* : la limite ne vaut que pour cette première acquisition. Les effectifs sont désormais inscrits au gel et à la configuration ; **à partir du prochain téléchargement, le critère 4 redevient indépendant** et tout écart basculera la référence en `a_verifier`.

10. **Les actifs de `casp3` sont en majorité des inhibiteurs covalents, et la méthode ne modélise pas la covalence.**

    Comptage de sous-structures par `scripts/compter_motifs.py`, patrons déclarés et versionnés dans `config/comptage_motifs.json`, antérieur à tout amarrage : **51,76 % des actifs de `casp3` portent un motif électrophile** de la classe qui réagit avec une cystéine catalytique — aldéhyde, cétone α-halogénée, α-dicarbonyle, époxyde, cétone à méthylène activé — contre **7,93 % des leurres**, soit un enrichissement de **6,52**. La signature classique de l'inhibiteur de caspase, motif électrophile **et** acide carboxylique mimant l'aspartate P1, est présente chez **17,09 %** des actifs contre **0,87 %** des leurres, soit **19,66**.

    **La mesure est spécifique de la cible, non un artefact des patrons.** Les deux autres cibles, comptées avec les mêmes patrons, montrent un **appauvrissement** des actifs : enrichissement **0,428** sur `aces`, **0,099** sur `esr1`. Des patrons trop larges enrichiraient partout ; ceux-ci n'enrichissent que là où la chimie le prédit — protéase à cystéine contre hydrolase à sérine et récepteur nucléaire.

    **Le ligand co-cristallisé de la structure de référence est lui-même covalent.** Dans 2CNK, le soufre de CYS163 se trouve à **1,816 Å** du carbone C7 du ligand `MY2` : c'est une longueur de liaison simple carbone–soufre, non un contact.

    Une méthode d'amarrage non covalente interroge donc, sur `casp3`, des molécules dont une part de l'affinité repose sur une liaison chimique qu'elle ne modélise pas.

    *Ce que cette limite n'implique pas.* **Elle ne désavantage pas le pipeline face à la référence.** DOCK 3.6 a mesuré 0,7194 en amarrage non covalent sur exactement cette population : le handicap pèse identiquement des deux côtés de la comparaison, et la référence reste opposable au sens du §2.

    *Ce qu'elle implique.* D'abord un **plafond absolu** sur ce qu'une méthode non covalente peut atteindre sur cette cible, indépendant de la qualité du pipeline. Ensuite un **risque accru que l'enrichissement obtenu vienne du tri physicochimique plutôt que du mode de liaison** : les actifs de `casp3` portent un acide carboxylique à **42,71 %** contre **15,42 %** des leurres, et la poche S1 reconnaissant un aspartate, un classement par charge suffirait à produire de l'enrichissement sans qu'aucune pose soit juste.

    Le protocole instrumente déjà ce second risque — ligne de base « propriétés seules » du §8, condition de lecture des propriétés du §7 — et ne l'instrumente pas mieux du fait de la présente limite. **Ce que la limite ajoute est la raison chimique de s'y attendre sur cette cible précise**, et non sur les deux autres. Un enrichissement sur `casp3` proche de celui de la ligne de base « propriétés seules » devra donc être lu comme le §7 le prescrit, en sachant pourquoi il était prévisible.

    *Ce qui reste ouvert.* Le comptage établit la présence d'un motif, non le mécanisme réel d'une molécule donnée : une sous-structure électrophile est un indice de covalence, pas une démonstration. La part exacte de l'affinité qui repose sur la liaison covalente n'est pas mesurée, et le protocole ne la mesure pas.

    Chiffres reproductibles par `scripts/compter_motifs.py` ; manifestes sous `data/comptage_motifs/<cible>/MANIFESTE.json`. Consigné au journal les 2026-09-27 et 2026-09-30.

---

## 13. Points en attente avant passage au statut `gele`

**Aucun.** Les quatre points sont levés au 2026-09-25 :

~~Vérification du critère 4 sur `aces`~~ — 453 / 26 250 comptés, écart nul, référence `opposable`.
~~Vérification du critère 4 sur `casp3`~~ — 199 / 10 700 comptés, écart nul, référence `opposable`.
~~Vérification des effectifs du jeu `esr1`~~ — 383 / 20 685 comptés, PDB 1sj0.
~~Régénération de `config/sources_reference.json`~~ — régénérée aux noms `aces`, `casp3`, `esr1`.

~~Critère d'opposabilité d'une référence de la littérature~~ — tranché le 2026-09-25 : règle assouplie à quatre critères vérifiables (§2), résidu déclaré au §12.2.
~~Choix de la cible de développement~~ — levé le 2026-09-24 : ESR1.
~~Existence d'un jeu cruzaïne~~ — tranché le 2026-09-25 : absent des sources autorisées, cible remplacée par `casp3`.

Le passage à `gele` était une **décision distincte**, à consigner au journal, et non une conséquence automatique de la levée des points. **Cette décision a été prise le 2026-09-25**, consignée dans `journal/decisions.md` (« Statut : `provisoire` → `gele` ») et commise en `c860bf3`, qui a porté `statut` à `"gele"` dans `07_validation.gel.json` et vidé son champ `en_attente`. Les passages sur cible d'étalonnage sont donc autorisés par le code depuis cette date, sous les conditions du §10 — paramètres des étapes 1 à 6 figés et empreintés, et entrée au registre `journal/evaluations.md`.

*Correction du 2026-10-04, version 0.13.1.* Les deux phrases précédentes remplacent un paragraphe **résiduel** qui affirmait encore le statut `provisoire` et l'interdiction de tout passage. Le paragraphe n'était pas contradictoire avec une décision manquante : la décision existait et était datée, c'est sa trace dans le présent §13 qui n'avait pas suivi. `c860bf3` a corrigé l'en-tête du document et omis ce paragraphe. Le code lisant le gel et non le présent document, aucun passage n'a été autorisé ou refusé à tort ; seul un lecteur humain du document qui fait foi pouvait en être trompé.
