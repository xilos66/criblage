# Étape 7 — Protocole de validation

| | |
|---|---|
| Version | 0.4.0 |
| Statut | **provisoire** — voir §13 |
| Date de rédaction | 2026-09-24 |
| Gel associé | `protocoles/07_validation.gel.json` |
| Gel — version | 0.3.0 |
| Gel — SHA-256 | `c50834197753a9d45649ee5a6ec07c0696037623cc234a44023ffaf6fc1a1549` |

---

## 0. Portée et règle de gel

Ce document fixe le protocole de validation **avant** l'écriture des étapes 1 à 6, afin que le protocole ne puisse pas être ajusté au vu des résultats qu'il doit juger.

Les valeurs opérationnelles sont dans `07_validation.gel.json`. Le code de validation les lit et ne les recalcule pas. À l'exécution, `scripts/07_valider.py` :

1. recalcule le SHA-256 du fichier de gel et le compare à celui inscrit ci-dessus ; en cas d'écart, il sort en code retour non nul ;
2. refuse de s'exécuter sur une cible d'étalonnage tant que `statut != "gele"` ;
3. n'écrit jamais de résultat partiel silencieux.

Toute modification du présent document ou du gel est datée dans `journal/decisions.md`, avec incrément de version. Les versions antérieures ne sont pas réécrites.

---

## 1. Question posée

Le classement produit par le pipeline sépare-t-il les actifs des leurres mieux que le pipeline antérieur, sur AChE et sur la cruzaïne ?

**Nature de la comparaison, assumée explicitement.** Les deux références (0,695 et 0,490) sont des constantes, pas des distributions. Les scores du pipeline antérieur ne sont pas disponibles ici et ne le seront pas : la règle d'étanchéité de `CLAUDE.md` interdit l'entrée de données d'un autre projet. Aucun test apparié n'est donc possible. On compare un intervalle de confiance à un nombre fixe. C'est structurellement plus faible qu'une comparaison appariée, et le protocole le consigne plutôt que de le masquer.

---

## 2. Statut des références externes

**Règle générale.** Une référence externe n'est **opposable** — c'est-à-dire utilisable comme seuil de décision — que si le jeu d'actifs et de leurres ayant servi à la produire est identifié et identique à celui utilisé ici : même source, même version, mêmes empreintes SHA-256 des fichiers. À défaut, elle est **déclassée en repère historique** : mentionnée dans le verdict, jamais opposée au résultat.

Motif : une AUC n'est comparable qu'à composition et ratio actifs/leurres comparables. Deux jeux différents sur la même protéine produisent des AUC qui ne se comparent pas, et l'écart entre eux peut excéder l'écart que l'on cherche à mesurer.

**Application aux deux cibles.** L'origine des deux chiffres est la même — un pipeline antérieur, distinct de ce projet, dont l'identité du jeu n'est pas garantie. La règle s'applique donc à `ache` comme à `cruzaine`. Les deux sont au statut `a_verifier`, `opposable: false`, jusqu'à vérification.

**Procédure de vérification**, à exécuter avant le passage au statut `gele` :

1. télécharger le jeu depuis les sources autorisées (DUD-E, LIT-PCBA) et remplir `data/reference/<cible>/MANIFESTE.json` ;
2. confronter source, version, `n_actifs`, `n_leurres` et ratio à ce qui est documenté du pipeline antérieur ;
3. inscrire la conclusion dans `journal/decisions.md` et basculer `statut` en `opposable` ou `repere_historique`.

**Points ouverts, non tranchés à ce stade** — je ne les donne pas pour acquis :

- AChE figure à ma connaissance dans DUD-E (cible `aces`), mais cela reste à confirmer par téléchargement effectif.
- Je ne peux pas affirmer que la cruzaïne figure dans DUD-E ; LIT-PCBA ne la contient pas à ma connaissance. `scripts/00_acquerir_references.py` **sort en code retour non nul** si le jeu n'est pas localisable dans les sources déclarées, au lieu de substituer une autre source. Si le jeu provient d'ailleurs, il ne peut pas être identique à celui du pipeline antérieur sans preuve, et la référence 0,490 devient un repère historique.

**Effet d'un déclassement.** Le verdict de la cible concernée devient `SANS_REFERENCE_OPPOSABLE`. La cible ne peut alors pas valoir REUSSITE au titre du critère externe, et le verdict global ne peut pas être REUSSITE. Le pipeline reste évalué — AUC, IC, lignes de base, contrôles de biais sont tous calculés et consignés — mais l'objectif de `CLAUDE.md` (« dépasser ces deux AUC ») n'est pas jugeable. Ce cas est un résultat, pas une panne.

---

## 3. Métriques

- **Primaire : AUC ROC.** Imposée par la forme des références. Une seule métrique décide du verdict.
- **Secondaires, consignées sans pouvoir décisionnel :** EF 0,5 % / 1 % / 5 %, BEDROC (α = 20 et α = 80,5), logAUC (borne 0,1 %), AUC pondérée par grappe.

Les secondaires mesurent l'enrichissement précoce, qui est ce qui compte en usage réel. La hiérarchie est figée ici précisément pour interdire de promouvoir après coup la métrique la plus favorable. `promotion_metrique_secondaire_interdite: true`.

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

**Condition de lecture sur la cruzaïne, non bloquante.** La référence 0,490 est sous le niveau du hasard. La dépasser n'établit pas la valeur du pipeline, seulement qu'il fait mieux qu'un prédécesseur défaillant sur cette cible. Le verdict consigne donc séparément si la borne inférieure de l'IC 95 % dépasse 0,5. Si elle ne le dépasse pas, le verdict écrit en toutes lettres que le pipeline n'est pas distinguable du hasard sur cette cible, quelle que soit la comparaison au prédécesseur. Cette condition **n'entre pas** dans REUSSITE/ECHEC : une référence au niveau du hasard ne fait pas un critère de réussite.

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
2. **AChE et la cruzaïne ne sont calculées qu'une fois les paramètres des étapes 1 à 6 figés et empreintés** (SHA-256 de la configuration et du code consignés avant le passage).
3. **Un passage par cible d'étalonnage est prévu.**
4. **Tout nouveau passage sur AChE ou la cruzaïne après modification d'un paramètre est consigné comme tel** : ligne au registre `journal/evaluations.md` (date, cible, SHA-256 de la config, du code et du gel, motif), et `post_hoc: true` dans `verdict.json`.
5. **Un résultat post-hoc ne peut pas valoir verdict de réussite.** Il est conservé et publié, étiqueté.
6. `scripts/07_valider.py` refuse de s'exécuter (code retour non nul) si la configuration a changé depuis le passage précédent sans entrée de registre correspondante.

**Cible de développement : ESR1, récepteur des œstrogènes α, mode antagoniste** (`esr1_ant` dans le gel). Choix arrêté le 2026-09-24.

Motif : seule candidate examinée à figurer dans DUD-E **et** dans LIT-PCBA, ce qui permet de régler les paramètres en voyant la même cible sous deux philosophies opposées de construction des leurres — appariement par propriétés chez DUD-E, actifs et inactifs expérimentaux à ratio réaliste chez LIT-PCBA. Un réglage qui tient dans les deux régimes est moins susceptible d'être un artefact d'un mode de construction des leurres. S'y ajoutent une poche bien délimitée et des structures à haute résolution.

À vérifier avant le statut `gele`, au même titre que les jeux d'étalonnage : la disponibilité effective d'ESR1 dans les deux sources et le code PDB de référence n'ont pas été confirmés par téléchargement à la date du choix.

Critères ayant servi au choix : actifs et leurres disponibles dans DUD-E ou LIT-PCBA, structure expérimentale de bonne résolution, site de liaison bien défini, difficulté intermédiaire — et, ajouté ici, **famille structurale distincte de celles des deux cibles d'étalonnage** (ni protéase à cystéine comme la cruzaïne, ni hydrolase à sérine comme AChE), pour que le réglage ne soit pas de fait un réglage sur un proche voisin des cibles d'évaluation.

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

1. **Comparaison non appariée à une constante** (§1). L'écart mesuré dépend de l'identité du jeu, que la règle du §2 cherche à garantir sans pouvoir la prouver au-delà des empreintes.
2. **Identité des jeux du pipeline antérieur non garantie.** C'est la limite principale. Si elle ne peut pas être levée, les deux références deviennent des repères historiques et le critère de réussite de `CLAUDE.md` n'est pas jugeable en l'état — le pipeline devra alors être évalué sur ses lignes de base et ses contrôles de biais, et le critère contractuel réécrit avec l'utilisateur.
3. **Référence cruzaïne sous le hasard** (§7). Dépasser 0,490 est une barre basse ; le protocole le dit dans le verdict plutôt que de le laisser lire comme un succès.
4. **Biais connus de construction des leurres.** Les leurres DUD-E sont appariés en propriétés et dissemblables en topologie, ce qui gonfle les performances apparentes des méthodes sensibles à la topologie. Les contrôles du §9 et la ligne de base « propriétés seules » l'objectivent, ils ne le corrigent pas.
5. **Une seule cible de développement** limite la généralité des paramètres retenus : rien ne garantit qu'ils transfèrent à AChE et à la cruzaïne. C'est le prix de l'absence de réglage sur les cibles d'évaluation, et c'est le bon prix à payer.
6. **Écart de famille structurale entre la cible de développement et les cibles d'étalonnage.** ESR1 est un récepteur nucléaire dont le site est une poche hydrophobe enfouie, fermée, sans partenaire catalytique. AChE et la cruzaïne sont des hydrolases à site catalytique : site ouvert ou en gorge, résidus catalytiques définis, reconnaissance gouvernée en partie par des interactions polaires orientées et par l'état de protonation de ces résidus. Les paramètres qui optimisent le criblage sur ESR1 — dimensions et centrage de la boîte, exhaustivité, pondération relative des termes hydrophobes et des liaisons hydrogène dans le rescoring, seuils de filtrage amont — n'ont **aucune raison mécanique** de rester optimaux sur une hydrolase. Le critère de famille distincte posé au §10 écarte le réglage sur un proche voisin des cibles d'évaluation ; il ne garantit pas le transfert, et le fait même d'écarter la proximité crée cet écart. **C'est une limite du protocole, pas un point réglé.** Conséquence de lecture : un ECHEC sur AChE ou sur la cruzaïne ne permet pas de distinguer un pipeline sans valeur d'un pipeline dont les paramètres, réglés hors famille, sont simplement mal transposés. Le protocole n'arbitre pas entre ces deux explications et ne doit pas être lu comme le faisant.
7. **Le bootstrap ne couvre pas l'incertitude de préparation** (protonation, choix du site, conformère de référence). Ces choix sont figés et empreintés, non échantillonnés.

---

## 13. Points en attente avant passage au statut `gele`

1. ~~Choix de la cible de développement (§10)~~ — **levé le 2026-09-24** : ESR1 antagoniste.
2. Vérification d'identité du jeu AChE (§2) — téléchargement et manifeste.
3. Vérification d'existence et d'identité du jeu cruzaïne (§2) — téléchargement et manifeste ; déclassement en repère historique si l'identité n'est pas établie.
4. Vérification de disponibilité du jeu ESR1 antagoniste dans DUD-E et LIT-PCBA, et du code PDB de référence (§10).

Tant que les points 2 à 4 ne sont pas levés, `statut` reste `provisoire` et aucun passage sur cible d'étalonnage n'est autorisé par le code.
