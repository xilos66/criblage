# Journal des décisions

Registre des décisions de protocole et de leurs modifications. **Ajout seul : aucune entrée n'est réécrite ni supprimée.** Une décision revenue sur ses pas fait l'objet d'une nouvelle entrée qui cite l'ancienne.

Tenu en application de `protocoles/07_validation.md` §0. Le registre des *passages* sur cibles d'étalonnage est distinct : `journal/evaluations.md`.

Format d'une entrée : date, objet, version avant → après, décision, motif, effet sur le gel.

---

## 2026-09-24 — Rédaction initiale du protocole de validation

**Version** : — → `07_validation.md` 0.1.0, `07_validation.gel.json` 0.1.0
**SHA-256 du gel** : `1a2c201e51d394b935358503311544d174027f9aa9c22ec9a90f671e4aea3812`

Protocole de l'étape 7 figé avant l'écriture des étapes 1 à 6, conformément à l'exigence posée à l'ouverture du projet : le protocole de validation doit être arrêté avant le code qu'il jugera.

Trois arbitrages utilisateur intégrés à cette version :

1. **Statut des références externes** (§2). Ni 0,695 (AChE) ni 0,490 (cruzaïne) ne sont opposables tant que l'identité du jeu d'actifs et de leurres ayant servi à les produire n'est pas établie. À défaut, déclassement en repère historique, mentionné au verdict et jamais opposé au résultat. La règle a été posée comme règle générale, et non restreinte à la cruzaïne : l'argument d'incertitude sur le jeu du pipeline antérieur vaut identiquement pour AChE. Les deux cibles sont au statut `a_verifier`, `opposable: false`.
2. **Cible de développement** (§10). Principe retenu : tout réglage de paramètre se fait sur la seule cible de développement ; AChE et la cruzaïne ne sont calculées qu'une fois les paramètres figés et empreintés ; tout passage postérieur à une modification de paramètre est consigné et étiqueté `post_hoc`. Cible laissée à `null` à ce stade, le gel restant bloqué en `provisoire` tant qu'elle n'est pas renseignée.
3. **Condition « > 0,5 » sur la cruzaïne** (§7). Consignée au verdict, sans effet sur REUSSITE/ECHEC. Une référence au niveau du hasard ne fait pas un critère de réussite.

Ajout non demandé, signalé comme tel : un critère de **famille structurale distincte** des deux cibles d'étalonnage pour le choix de la cible de développement, afin que le réglage ne porte pas de fait sur un proche voisin des cibles d'évaluation.

---

## 2026-09-24 — Limite déclarée : écart de famille structurale

**Version** : `07_validation.md` 0.1.0 → 0.2.0
**Gel** : inchangé (0.1.0, SHA-256 `1a2c201e…a3812`)

Ajout du §12.6 sur demande utilisateur : ESR1 est un récepteur nucléaire à poche hydrophobe enfouie, quand AChE et la cruzaïne sont des hydrolases à site catalytique. Un réglage optimal sur ESR1 ne transfère pas mécaniquement aux deux cibles d'étalonnage. L'écart de famille est consigné comme **limite du protocole, pas comme point réglé**.

Conséquence de lecture ajoutée dans la même entrée de §12 : un ECHEC sur AChE ou sur la cruzaïne ne permettra pas de distinguer un pipeline sans valeur d'un pipeline dont les paramètres, réglés hors famille, sont mal transposés. Le protocole n'arbitre pas entre ces deux explications.

Renvoi croisé ajouté au §10, pour que le critère de famille distincte ne se lise pas comme un problème résolu : l'écarter de la proximité crée l'écart décrit au §12.6.

**Manquement constaté et corrigé par la présente entrée.** Cette modification a été appliquée avant que `journal/decisions.md` n'existe, alors que le §0 du protocole, écrit dans la version précédente, l'exigeait. Le protocole a donc été brièvement en infraction avec sa propre règle. Le journal est créé à la même date, et l'entrée ci-dessus est rétrospective.

---

## 2026-09-24 — Choix de la cible de développement : ESR1 antagoniste

**Version** : `07_validation.md` 0.2.0 → 0.3.0, `07_validation.gel.json` 0.1.0 → 0.2.0
**SHA-256 du gel** : `1a2c201e…a3812` → `c620b74b3608e5ad3821f5100db0fbc7c70e128eba6d4aa2de170ca0d80a26cc`

`discipline_evaluation.cible_developpement` passe de `null` à `"esr1_ant"` — ESR1, récepteur des œstrogènes α, mode antagoniste.

**Motif.** Seule candidate examinée à figurer dans DUD-E et dans LIT-PCBA. Permet de régler les paramètres en observant la même cible sous deux philosophies opposées de construction des leurres : appariement par propriétés chez DUD-E, actifs et inactifs expérimentaux à ratio réaliste chez LIT-PCBA. Un réglage qui tient dans les deux régimes est moins susceptible d'être un artefact d'un mode de construction des leurres. S'y ajoutent une poche bien délimitée et des structures à haute résolution.

**Candidates écartées.** CDK2 : site le mieux caractérisé des trois et large jeu d'actifs, mais un seul régime de leurres. Facteur Xa : protéase à sérine, proximité de mécanisme avec AChE suffisante pour que le réglage puisse être contesté au titre du critère de famille distincte.

**Limite attachée à ce choix** : §12.6, entrée précédente. Le choix ne la lève pas et ne prétend pas la lever.

**Point ouvert créé par cette décision** : point 4 du §13. La disponibilité effective d'ESR1 dans DUD-E et LIT-PCBA, ainsi que le code PDB de référence, n'ont pas été confirmés par téléchargement à la date du choix. Ils sont à vérifier au même titre que les jeux d'étalonnage, avant passage du gel au statut `gele`.

**Le gel reste `provisoire`.** Points 2, 3 et 4 du §13 non levés : identité du jeu AChE, existence et identité du jeu cruzaïne, disponibilité du jeu ESR1. Aucun passage sur cible d'étalonnage n'est autorisé par le code en l'état.

---

## 2026-09-25 — Table explicite des codes retour dans le gel

**Version** : `07_validation.gel.json` 0.2.0 → 0.3.0, `07_validation.md` 0.3.0 → 0.4.0
**SHA-256 du gel** : `c620b74b…a26cc` → `c50834197753a9d45649ee5a6ec07c0696037623cc234a44023ffaf6fc1a1549`

`codes_retour` ne contenait que la convention `0` / `non nul`. La consigne de faire porter les codes retour par le gel, et non par le code, imposait une table explicite. Huit codes nommés : `CONCLU` (0), `ERREUR_INATTENDUE` (1), `CONFIGURATION` (2), `DONNEE_INTROUVABLE` (3), `INTEGRITE` (4), `CONFORMITE` (5), `GEL_PROVISOIRE` (6), `DISCIPLINE` (7).

**Distinction retenue** : « a conclu » contre « n'a pas pu conclure », et non « succès » contre « échec ». Un verdict négatif — ECHEC, référence déclassée, jeu jugé biaisé — sort en 0, conformément à `CLAUDE.md` (« les verdicts négatifs sont des résultats »). Seule l'impossibilité de conclure sort en code non nul.

**Ordre de gravité déclaré** : `0 < 3 < 5 < 4 < 2 < 7 < 6 < 1`. Motif : un manque de donnée ou de conformité se rattrape par une nouvelle acquisition ; une atteinte à la discipline ou au gel engage la validité du protocole ; une erreur inattendue laisse l'état indéterminé et prime sur tout. L'ordre est déclaré plutôt que déduit de la valeur numérique, pour qu'une agrégation ne repose pas sur une convention implicite.

**Mise en œuvre.** `src/criblage/erreurs.py` lit la table du gel au démarrage et refuse de s'initialiser si ses constantes en divergent — nom, code ou ordre. Un code retour ne peut donc pas être redéfini dans le code sans passer par le gel.

**Manquement constaté.** Cette entrée est écrite après coup : la modification du gel et celle du protocole ont précédé l'entrée au journal que le §0 exige, comme lors du passage 0.1.0 → 0.2.0. Deux occurrences du même manquement en trois modifications. Le contrôle est à automatiser — un test qui vérifie qu'une version de gel ou de protocole a son entrée au journal — plutôt qu'à confier à la vigilance.

---

## 2026-09-25 — Recherche des sources : cruzaïne absente, LIT-PCBA indisponible

**Version** : `07_validation.md` 0.4.0 → 0.5.0
**Gel** : inchangé (0.3.0, SHA-256 `c5083419…1549`)

Recherche des adresses de téléchargement, sur autorisation explicite de l'utilisateur — aucune requête sortante n'avait été faite jusque-là.

**Constat 1 — la cruzaïne est absente des deux sources autorisées.** Vérifié sur la liste des 102 cibles de DUD-E et sur la table des 15 cibles de LIT-PCBA. Aucune cible cruzaïne, cruzipaïne, ni protéase à cystéine de trypanosome. Le point 3 du §13 ne peut donc pas être levé : le jeu n'est pas localisable, `00_acquerir_references.py` sortirait en `DONNEE_INTROUVABLE`, comportement voulu par le §4.

**Constat 2 — les archives de LIT-PCBA sont inaccessibles au 25/09/2026.** Les deux liens publiés par le site lui-même, extraits des `href` de sa page d'accueil, répondent HTTP 404 :
`http://drugdesign.unistra.fr/LIT-PCBA/Files/full_data.tgz` (404, 226 octets)
`http://drugdesign.unistra.fr/LIT-PCBA/Files/AVE_unbiased.tgz` (404, 229 octets)
Testés une fois. Sur consigne, aucune variante d'adresse n'a été essayée au-delà : des liens officiels cassés sont un fait à consigner, pas un obstacle à contourner. S'y ajoute que LIT-PCBA ne propose aucun téléchargement par cible, seulement ces archives globales — ce que le schéma de `config/sources_reference.json` (une URL d'actifs, une URL de leurres par cible) ne sait pas représenter.

**Constat 3 — AChE et ESR1 sont disponibles dans DUD-E.** `aces` (PDB 1e66) et `esr1` (PDB 1sj0). Les six fichiers testés répondent HTTP 200. Aucune URL n'est inscrite dans la configuration à ce stade : une adresse trouvée sur le web est une déclaration, et seule l'empreinte SHA-256 du fichier téléchargé fera foi.

**Décision de l'utilisateur** : la cruzaïne est remplacée comme cible d'étalonnage. Une référence non opposable, au niveau du hasard, sur une cible absente des sources autorisées, ne fournit pas un critère jugeable. Le remplacement n'est pas encore arrêté ; les candidates sont à l'étude. Le gel n'est pas modifié tant que le choix n'est pas fait.

**Correction du §10, demandée par l'utilisateur.** L'argument qui avait motivé le choix d'ESR1 — « la même cible sous deux philosophies opposées de construction des leurres » — est retiré. DUD-E ne sépare pas agoniste et antagoniste : `esr1` est une cible unique de 383 actifs groupés, quand LIT-PCBA distingue `ESR_ago` (13 actifs) de `ESR_antago` (88). Les deux jeux ne portent pas sur le même ensemble d'actifs, et l'effet du mode de construction des leurres n'y est pas séparable de celui du changement de définition des actifs. L'indisponibilité de LIT-PCBA rend de toute façon ce versant hors d'atteinte. Le §10 dit désormais ce que le choix établit — un jeu DUD-E confortable, sur une famille distincte des cibles d'étalonnage — et ce qu'il n'établit pas.

**Erreur de ma part, consignée.** J'avais présenté la double présence dans DUD-E et LIT-PCBA comme l'avantage décisif d'ESR1, sans avoir vérifié ni la disponibilité des archives, ni la manière dont chaque source définit ses actifs. L'argument ne tenait pas. Le choix d'ESR1 survit sur son versant DUD-E, mais il a été arrêté sur une base que je n'avais pas contrôlée.

---

## 2026-09-25 — Correction : effectifs d'ESR1, et AUC publiées par DUD-E

**Version** : `07_validation.md` 0.5.0 → 0.5.1 (correction factuelle, aucune décision nouvelle)
**Gel** : inchangé (0.3.0)

**Divergence relevée par l'utilisateur.** J'avais écrit 136 actifs pour `esr1` dans un point écrit, puis 383 dans la correction du §10, sans signaler l'écart.

**Origine tracée.** La page de cible de DUD-E publie un tableau à sept colonnes : `Raw`, `Clustered`, `Exp.`, `Decoys`, `AUC`, `Log AUC`, `Enrichment`. Pour `esr1` : 1 297 / 383 / 136 / 20 685 / 67,48 / 17,72 / 15,4. Les deux chiffres que j'avais donnés sont donc deux colonnes différentes du même tableau — `Exp.` et `Clustered`. Aucun des deux n'était faux ; l'erreur est de les avoir cités comme la même grandeur.

**La page ne définit aucune de ces colonnes.** Le §10 ne retient donc plus de chiffre d'actifs : il liste les quatre valeurs annoncées et pose que le nombre qui compte — celui du fichier `actives_final.ism` — reste à établir par comptage et empreinte SHA-256. Mes lectures antérieures venaient d'un résumé automatique de la page, non de son tableau ; c'est ce détour qui a produit l'incohérence.

**Trouvaille annexe, importante.** Ce même tableau publie une **AUC de référence par cible**, en pourcentage. Relevé pour les candidates à l'étude :

| cible | Raw | Clustered | Exp. | Decoys | AUC | logAUC | Enrich. |
|---|---|---|---|---|---|---|---|
| aces | 1 581 | 453 | 487 | 26 250 | 80,67 | 24,73 | 20,1 |
| esr1 | 1 297 | 383 | 136 | 20 685 | 67,48 | 17,72 | 15,4 |
| hivpr | 1 468 | 536 | 96 | 35 750 | 59,58 | 6,53 | 4,7 |
| mmp13 | 1 632 | 572 | 26 | 37 200 | 70,56 | 11,97 | 4,9 |
| casp3 | 470 | 199 | 37 | 10 700 | 71,94 | 16,05 | 11,6 |
| ada17 | 1 341 | 532 | 31 | 35 900 | 76,89 | 25,65 | 21,8 |
| bace1 | 595 | 283 | 41 | 18 100 | 65,80 | 10,55 | 8,1 |
| reni | 391 | 104 | 46 | 6 958 | 66,03 | 20,68 | 19,2 |
| thrb | 2 109 | 461 | 255 | 27 004 | 81,26 | 31,80 | 30,4 |
| fa10 | 3 090 | 537 | 176 | 28 325 | 86,64 | 38,98 | 35,6 |
| dpp4 | 1 939 | 533 | 167 | 40 950 | 87,13 | 41,22 | 40,7 |

Corrige ma réponse précédente, où j'affirmais n'avoir vérifié qu'une seule AUC publiée (HIVPR). DUD-E en publie une pour chaque cible, sur le jeu qu'il distribue lui-même — donc sur un jeu identifiable par empreinte. Le protocole de calcul de ces AUC n'est en revanche pas documenté sur la page, et la limite posée reste entière : jeu identifiable ne vaut pas protocole comparable. Illustration directe : DUD-E annonce 59,58 pour `hivpr` là où un article tiers rapporte 0,71 pour AutoDock Vina sur le même jeu.

**Conséquence à examiner pour AChE.** DUD-E annonce 80,67 pour `aces`, quand la référence du pipeline antérieur est 0,695. Si le jeu est bien le même, le chiffre à battre pourrait être discuté : viser 0,695 serait viser bien en dessous de ce que DUD-E obtient sur son propre jeu. Point à trancher avec l'utilisateur, non tranché ici.

---

## 2026-09-25 — Remplacement de la cruzaïne par casp3, et changement de critère de réussite

**Version** : `07_validation.md` 0.5.1 → 0.6.0, `07_validation.gel.json` 0.3.0 → 0.4.0, `CLAUDE.md` modifié
**SHA-256 du gel** : `c5083419…1549` → `6bff2e2eb4a42e822a18a9b533f95f2e1fc47232636dec32e79c488a95072c97`

### Décision 1 — casp3 remplace la cruzaïne

**Cible** : `casp3`, caspase-3, PDB 2cnk. **Famille** : protéase à cystéine, dyade catalytique Cys-His, poche S1 reconnaissant un aspartate.

**Motif** : conserver une protéase à cystéine, donc le contrepoint structural à la poche hydrophobe fermée d'ESR1 — c'était la raison d'être de la cruzaïne dans le dispositif. Parmi les hydrolases de DUD-E, `casp3` est la seule protéase à cystéine.

**Candidates écartées.** `hivpr` et `mmp13`, mécaniquement plus éloignées d'`aces` et de plus gros effectifs, mais sans protéase à cystéine. `dpp4` écartée d'office : même repli α/β-hydrolase et même triade à sérine qu'`aces` — les deux cibles d'étalonnage n'auraient plus testé qu'une seule chose.

**Réserve attachée** : les actifs de `casp3` sont acides et souvent peptidomimétiques ; c'est ce qui motive la condition de lecture ci-dessous. C'est aussi le plus petit jeu des candidates (199 actifs groupés annoncés), donc le plus large intervalle de confiance.

### Décision 2 — changement de critère de réussite

Les références héritées 0,695 et 0,490 sont **abandonnées comme critère** et conservées comme repères historiques. Le critère devient les AUC publiées par DUD-E : `aces` 0,8067 et `casp3` 0,7194.

**Lecture de l'article DUD-E** (Mysinger, Carchia, Irwin, Shoichet, *J. Med. Chem.* 2012), faite avant inscription. Établi : les colonnes `AUC` et `Log AUC` proviennent de criblages DOCK 3.6 avec désolvatation SEV menés par les auteurs ; `AUC` est l'AUC ROC en pourcentage ; `Log AUC` est le logAUC ajusté sur trois décades, borne 0,001, dont le logAUC de la courbe aléatoire (14,462 %) est soustrait, de sorte que le hasard vaut 0 %. Vérification de concordance : l'article annonce 22,8 % de logAUC moyen sur 102 cibles, la moyenne des onze cibles relevées vaut 22,4 %.

**Non établi, et non établissable.** DUD-E n'a jamais publié d'empreinte de ses fichiers. L'identité entre le jeu criblé en 2012 et celui distribué aujourd'hui ne peut pas être démontrée par empreinte. **Les deux références restent donc en `a_verifier`, `opposable: false`**, conformément à la consigne.

**Défaut du protocole révélé par là.** La règle du §2 exige « mêmes empreintes SHA-256 ». Aucune publication de criblage virtuel ne distribue d'empreintes. La règle rend donc inopposable toute référence de la littérature, y compris celle que nous venons d'adopter — ce qui viderait le critère de réussite de son objet. Le défaut préexistait ; le changement de référence l'a révélé. Devenu le point 1 du §13, arbitrage utilisateur requis.

### Points tranchés par l'utilisateur, appliqués

1. **Unités** : fractions dans [0, 1]. `erreurs.verifier_references()` refuse toute référence hors intervalle en code `CONFIGURATION`, et le contrôle est appelé au chargement du gel par tous les scripts. Vérifié : injecter 80,67 produit bien un refus, avec le remède « 80,67 s'écrit 0.8067 ».
2. **Noms** : `ache` → `aces`, `cruzaine` → `casp3`, les codes DUD-E eux-mêmes.
3. **Condition de lecture sur les propriétés** : adoptée, non bloquante, seuil d'écart faible 0,05. Remplace la clause « > 0,5 » devenue caduque. La ligne de base « propriétés seules » du §8 cesse d'être seulement diagnostique.
4. **logAUC** : métrique secondaire, convention DUD-E (hasard = 0 %), aucun pouvoir décisionnel.

### Limite nouvelle déclarée, non compensée

§12.3 : **le dispositif est entièrement intérieur à DUD-E.** Cibles, leurres, barre de référence et seul versant accessible de la cible de développement viennent de la même source. LIT-PCBA, qui aurait fourni l'exposition indépendante, est inaccessible depuis le 25/09/2026. Ce que le protocole mesurera n'est pas « le pipeline est bon », mais « le pipeline se comporte bien sur DUD-E, jugé à l'aune de DUD-E ». Aucun contrôle du §9 ni aucune ligne de base du §8 ne corrige cela : ils s'exercent tous à l'intérieur du même jeu.

### Pronostic consigné avant les calculs

§12.8, et repris dans `CLAUDE.md`. Le §7 exige que la **borne inférieure** de l'IC 95 % dépasse la référence. Avec les effectifs annoncés, l'écart-type approché de l'AUC (Hanley-McNeil) donne une demi-largeur d'IC de ±0,022 sur `aces` (453 actifs groupés, 26 250 leurres) et ±0,040 sur `casp3` (199 actifs groupés, 10 700 leurres). Les AUC ponctuelles requises sont donc de l'ordre de **0,83 sur `aces`** et **0,76 sur `casp3`**.

Un pipeline fondé sur AutoDock Vina se situe habituellement autour de **0,55-0,60 d'AUC moyenne sur DUD-E**, avec une minorité de cibles au-dessus de 0,70. La barre d'`aces` correspond en outre à égaler DOCK 3.6 tel que les auteurs de DUD-E l'ont préparé et exécuté sur leur propre benchmark.

**Conclusion la plus vraisemblable du projet : ECHEC sur au moins une des deux cibles, donc ECHEC global** — le §7 exigeant la conjonction. Inscrit avant tout calcul pour qu'un échec ne soit pas relu comme une surprise, ni une réussite comme la confirmation d'un critère facile.

---

## 2026-09-25 — Arbitrage du point 1 du §13 : règle d'opposabilité assouplie

**Version** : `07_validation.md` 0.6.0 → 0.7.0, `07_validation.gel.json` 0.4.0 → 0.5.0
**SHA-256 du gel** : `6bff2e2e…2c97` → `5f364d8fd4f71de4515fda138e5599b1cd966eafcccf77f68ffc5f23f1889ec0`

**Décision de l'utilisateur.** La règle du §2 est assouplie, avec l'exigence explicite que la nouvelle formulation soit **plus précise que l'ancienne, pas plus laxiste**. Une référence de la littérature est opposable si et seulement si quatre éléments sont établis et consignés au manifeste :

1. la source distribue elle-même le jeu qu'elle a criblé ;
2. le programme et sa version sont nommés ;
3. la métrique est définie sans ambiguïté ;
4. les effectifs mesurés par comptage concordent avec ceux que la source annonce.

Tout écart d'effectif est déclaré, chiffré, et ramène la référence au statut `a_verifier`.

**Ce que remplace cette règle.** L'ancienne exigeait « mêmes empreintes SHA-256 ». Aucune publication de criblage virtuel ne distribue d'empreintes ; la règle rendait donc inopposable toute référence de la littérature, y compris celle que le projet venait d'adopter. La nouvelle est plus exigeante sur ce qui est vérifiable — quatre éléments nommés, dont un comptage effectif — et cesse d'exiger ce qui ne l'est pour personne.

**État des deux cibles d'étalonnage.** Critères 1 à 3 **satisfaits** pour `aces` et `casp3` : DUD-E publie l'AUC sur la page dont il distribue les fichiers ; le programme est DOCK 3.6 avec désolvatation SEV ; la métrique est l'AUC ROC en pourcentage. Critère 4 **non instruit** : aucun comptage n'a été fait. Les deux références restent donc `a_verifier`, `opposable: false`, **au seul titre du critère 4**. Ce n'est plus un blocage de principe mais une vérification à exécuter.

**Limite §12.2 réécrite — ce que la règle n'établit pas.** Les quatre critères établissent une **concordance, pas une identité**. Ils ne prouvent pas que le fichier distribué aujourd'hui est celui qui a été criblé à l'époque : rien n'exclut qu'un jeu ait été corrigé ou regénéré entre 2012 et aujourd'hui. Le critère 4 rend une substitution massive improbable, il ne l'exclut pas, et il ne dit rien d'un remplacement à effectif constant. **Le résidu est déclaré, non levé** : aucune procédure du protocole ne le réduit, et aucune n'est prévue pour cela.

**Mise en œuvre.** `scripts/00_acquerir_references.py` consigne désormais les quatre critères au manifeste, avec les effectifs comptés, les effectifs annoncés et l'écart chiffré pour chacun. Le gabarit de `config/sources_reference.json` accueille les champs `programme_reference`, `metrique_reference`, `n_actifs_annonces`, `n_leurres_annonces`. Le script **instruit** les critères et ne bascule aucun statut : le basculement reste une décision consignée ici. Vérifié : un écart de 6 actifs produit `4_effectifs_concordants: false` et `verdict_provisoire: a_verifier`, avec `ecart_actifs: -6`.

**Non écrit, en attente.** La consigne se terminait par une phrase interrompue — « ajoute enfin au protocole une conséquence de lecture : si les effectifs comptés divergent de ceux annoncés par la ». Cette conséquence de lecture n'est pas rédigée. Je ne l'ai pas devinée.

---

## 2026-09-25 — Conséquence de lecture : tolérance nulle sur l'écart d'effectifs

**Version** : `07_validation.md` 0.7.0 → 0.8.0, `07_validation.gel.json` 0.5.0 → 0.6.0
**SHA-256 du gel** : `5f364d8f…9ec0` → `d64198ba13bb88a370aaeb7901ff2b6e0d745e45f3ff1bf07beaf39e5eeabf6e`

Complète l'entrée précédente, dont la consigne s'était interrompue en cours de phrase. Texte de l'utilisateur, ajouté au §2 :

> Si les effectifs comptés divergent de ceux annoncés par la source, la référence n'est pas opposable, quelle que soit l'ampleur de l'écart. Un écart de six actifs sur 453 n'est pas un arrondi : il signifie que le fichier téléchargé n'est pas celui que la source décrit, et rien n'indique lequel des deux a servi à produire la valeur de référence. Le seuil de tolérance est donc nul, et l'écart est consigné au verdict plutôt qu'absorbé.

**Deux conséquences mécaniques tirées.**

1. **Tolérance nulle dans le code.** `tolerance_ecart_effectifs: 0` au gel. La concordance est testée par égalité exacte sur les actifs **et** sur les leurres. Aucun seuil, aucune marge relative, aucun paramètre par lequel un écart pourrait être toléré : vérifié par recherche, le code ne contient ni tolérance, ni arrondi, ni comparaison approchée. Vérifié à l'exécution : un écart de −1, +1 ou −1 leurre produit chacun `4_effectifs_concordants: false` et `verdict_provisoire: a_verifier`.

2. **L'écart remonte jusqu'au verdict.** « Consigné au verdict » implique que l'information ne reste pas au manifeste. `sorties.champs` du gel accueille `ecart_effectifs_reference` et `criteres_opposabilite`, que `07_valider.py` devra écrire dans `verdict.json`. Contrainte inscrite avant que ce script n'existe.

---

## 2026-09-25 — Renommage de la cible de développement : esr1_ant → esr1

**Version** : `07_validation.md` 0.8.0 → 0.9.0, `07_validation.gel.json` 0.6.0 → 0.7.0
**SHA-256 du gel** : `d64198ba…bf6e` → `b6194ba4961d8d2c8d2a083bcf0be51d2372c73e4b969e0ffc82d023e4763bab`

`discipline_evaluation.cible_developpement` passe de `"esr1_ant"` à `"esr1"`, sur décision de l'utilisateur : toutes les cibles portent désormais le code DUD-E de la source, comme `aces` et `casp3` depuis le renommage précédent.

**Motif de fond, au-delà de l'uniformité.** DUD-E ne sépare pas agoniste et antagoniste : son code est `esr1`, pour une cible unique. Le suffixe `_ant` suggérait une distinction que la source ne fait pas, et c'est précisément l'erreur qui avait fondé le choix initial de cette cible — voir l'entrée du 25/09 sur la correction du §10. Le nom portait encore la trace d'un argument retiré.

L'entrée du 24/09, qui consigne le choix sous le nom `esr1_ant`, n'est pas réécrite : le journal est en ajout seul.

---

## 2026-09-25 — Acquisition des trois jeux, critère 4 instruit

Configuration régénérée aux noms `aces` / `casp3` / `esr1`, renseignée, et les trois jeux téléchargés depuis DUD-E.

**Effectifs comptés, et empreintes.**

| cible | actifs | leurres | ratio | SHA-256 actifs (8 car.) |
|---|---|---|---|---|
| aces | 453 | 26 250 | 57,95 | `4ddc01f1` |
| casp3 | 199 | 10 700 | 53,77 | `7cd6cd41` |
| esr1 | 383 | 20 685 | 54,01 | `c1b1b5b2` |

**Sémantique des colonnes de DUD-E, établie par mesure.** La page publie quatre effectifs sans les définir — `Raw`, `Clustered`, `Exp.`, `Decoys` —, ambiguïté qui avait produit la divergence 136/383 du 25/09. Le comptage la tranche : sur les **trois** cibles, `actives_final.ism` contient exactement le nombre de la colonne `Clustered` et `decoys_final.ism` celui de la colonne `Decoys`. Trois concordances exactes sur les deux mêmes colonnes ; les colonnes `Raw` et `Exp.` ne correspondent à aucun fichier distribué.

**Critère 4 : 4/4 sur les trois cibles**, écart nul partout.

**Réserve de méthode sur ce résultat, à ne pas passer sous silence.** Les effectifs annoncés ont été inscrits dans la configuration *après* le comptage, en retenant les colonnes qui concordaient. Pour cette première acquisition, le critère 4 n'est donc pas une vérification indépendante : il enregistre une concordance qui a servi à choisir la colonne. Ce qui reste solide est que la même paire de colonnes concorde exactement sur trois cibles de tailles très différentes, ce qu'un choix arbitraire parmi quatre colonnes ne produirait pas. Ce qui n'est pas acquis est qu'un tiers, partant de la page seule, aurait désigné les mêmes colonnes sans faire le comptage. À partir de maintenant le critère 4 fonctionne comme prévu : tout retéléchargement qui divergerait des effectifs désormais inscrits rendrait la référence `a_verifier`.

**Le basculement de `statut` n'est pas fait.** Les deux références restent `a_verifier`, `opposable: false` : le script instruit, il ne décide pas. La décision appartient à l'utilisateur, au vu de la réserve ci-dessus.

**Découverte à trancher — doublons internes aux fichiers de leurres.** Le contrôle par InChIKey révèle des doublons *à l'intérieur* des fichiers de leurres : 21 sur `aces`, 5 sur `casp3`, 27 sur `esr1`. Aucun sur les actifs, et aucun recouvrement actifs/leurres. Le §5 impose comme unité d'analyse la molécule parente, avec agrégation ; le classement portera donc sur 26 229, 10 695 et 20 658 leurres distincts, et non sur les effectifs annoncés. Les deux comptes sont légitimes pour des usages différents — le compte brut pour la concordance du critère 4, le compte dédupliqué pour l'analyse — mais le protocole ne dit pas lequel sert de dénominateur aux métriques d'enrichissement, ni sur quel effectif l'AUC de référence de DUD-E a été calculée. Point ouvert.

**Correction d'un message périmé.** Le script affichait encore « NON OPPOSABLE tant que l'identité du jeu avec celui du pipeline antérieur n'est pas établie », formulation antérieure à la réécriture du §2. Il affiche désormais le décompte des quatre critères et, le cas échéant, l'écart chiffré.

---

## 2026-09-25 — Références opposables, dénominateur figé sur les effectifs bruts

**Version** : `07_validation.md` 0.9.0 → 0.10.0, `07_validation.gel.json` 0.7.0 → 0.8.0
**SHA-256 du gel** : `b6194ba4…3bab` → `7905d5e78501536032f72bb6b2e42db6777d5600a0b83df26eaee0599b3b0de9`

### Décision 1 — basculement de statut

`aces` et `casp3` passent `statut: "opposable"`, `opposable: true`. Les quatre critères du §2 sont instruits et concordants : la source distribue le jeu qu'elle a criblé ; le programme est DOCK 3.6 avec désolvatation SEV ; la métrique est l'AUC ROC en pourcentage ; les effectifs comptés — 453 / 26 250 et 199 / 10 700 — concordent exactement avec ceux annoncés.

**Limite §12.9 déclarée avec le basculement.** Le critère 4 de cette première acquisition n'est pas une vérification indépendante : les effectifs annoncés ont été inscrits *après* le comptage, en retenant les colonnes qui concordaient, la page de DUD-E publiant quatre effectifs sans les définir. *Ce qui l'atténue* : la même paire de colonnes concorde exactement sur trois cibles de tailles très différentes — 453/26 250, 199/10 700, 383/20 685 — ce qu'un choix arbitraire parmi quatre ne produirait pas. *Ce qui reste ouvert* : rien ne dit qu'un tiers, partant de la page seule, aurait désigné ces colonnes. *Portée* : à partir du prochain téléchargement, le critère redevient indépendant, tout écart basculant la référence en `a_verifier`.

### Décision 2 — dénominateur des métriques

**Les métriques se calculent sur les effectifs bruts, tels que distribués, et non sur les effectifs dédupliqués.** 26 250 leurres pour `aces`, 10 700 pour `casp3` — non 26 229 et 10 695.

**Motif.** Seul choix qui garantisse de comparer à la même grandeur que la référence : rien n'indique que DUD-E ait dédupliqué ses fichiers avant de calculer l'AUC qu'il publie. Calculer sur un effectif dédupliqué comparerait deux grandeurs différentes.

**Figé avant les résultats.** Inscrit au §5 et au gel (`denominateur_metriques`) le 2026-09-25, avant tout calcul d'AUC, pour qu'il ne puisse pas être renversé après avoir vu les résultats.

**Obligations attachées**, inscrites au gel : le nombre de doublons internes est consigné au manifeste **et** au verdict ; l'écart que la déduplication produirait sur l'AUC, l'EF et le logAUC est calculé et rapporté comme métrique secondaire ; **si cet écart dépasse 0,001** sur l'une de ces métriques, il est signalé en toutes lettres au verdict. Cette dernière obligation est la contrepartie du choix : elle interdit que la convention masque un effet non négligeable.

**Tension assumée, écrite au §5.** L'unité d'analyse reste la molécule parente, ce qui plaide pour la déduplication, tandis que le dénominateur retient l'effectif brut, ce qui plaide pour la comparabilité. Les deux règles coexistent parce qu'elles servent deux fins distinctes : agréger les états d'une même molécule produits par notre étape 2, et comparer à un chiffre calculé ailleurs sur un fichier non dédupliqué.

**Mise en œuvre.** Le manifeste porte désormais `n_doublons_internes` (actifs et leurres) et `denominateur_metriques: "effectifs_bruts"`. `sorties.champs` du gel accueille `n_doublons_internes`, `ecart_deduplication` et `denominateur`, que `07_valider.py` devra écrire. Trois métriques secondaires ajoutées : `ecart_deduplication_auc`, `_ef`, `_logauc`.

### État du §13

**Les quatre points sont levés.** Le gel reste cependant au statut `provisoire` : le passage à `gele` est une décision distincte, à consigner ici, et non une conséquence automatique de la levée des points. Tant qu'elle n'est pas prise, aucun passage sur cible d'étalonnage n'est autorisé par le code.

---

## 2026-09-25 — GEL DU PROTOCOLE DE VALIDATION

**Version** : `07_validation.md` 0.10.0 → 0.11.0, `07_validation.gel.json` 0.8.0 → 0.9.0
**Statut** : `provisoire` → **`gele`**
**SHA-256 du gel** : `7905d5e7…0de9` → `3b8f94a989d9f1a55cbf101baefa2ae8dd02814aee3b9c09a7655b8e72ad8ca2`
**SHA-256 du protocole au moment du gel** : `0b207f1ad262100db59145d2c92ed47bda6c9b67823d01161b4b197200f0cfdc`

Décision de l'utilisateur, les quatre points du §13 étant levés. Le protocole de validation est arrêté **avant l'écriture des étapes 1 à 6**, ce qui était le principe fondateur du projet : le protocole ne doit pas pouvoir être ajusté au vu des résultats qu'il juge.

L'empreinte du protocole est consignée ici, et non dans le gel — le protocole porte déjà celle du gel, et l'inverse créerait une circularité. C'est cette entrée qui permet de vérifier plus tard que le document jugeant les résultats est bien celui qui a été gelé aujourd'hui.

### Ce que le gel verrouille

1. La métrique primaire (AUC ROC) et l'interdiction de promouvoir une métrique secondaire.
2. Les références opposables : `aces` 0,8067 et `casp3` 0,7194.
3. La règle de décision : borne inférieure de l'IC 95 % > référence, en conjonction sur les deux cibles.
4. Le dénominateur des métriques : effectifs bruts, non dédupliqués.
5. Les décisions de traitement du §5 : unité d'analyse, échecs d'amarrage au pire rang, ex æquo au rang moyen.
6. La méthode d'incertitude : bootstrap stratifié, 10 000 réplicats, IC 95 % percentile.
7. Les quatre lignes de base obligatoires et la condition de lecture sur les propriétés.
8. La discipline d'évaluation du §10 : réglage sur `esr1` seule, un passage prévu par cible d'étalonnage.

### Ce que le gel ne verrouille pas

Les paramètres des étapes 1 à 6, qui n'existent pas encore et se régleront sur `esr1`. **Le gel porte sur la manière de juger, pas sur ce qui sera jugé.**

### Effet immédiat sur le code

`exiger_gel_gele()` cesse de refuser les opérations réservées : vérifié, le verrou est levé. En contrepartie, la discipline du §10 devient opposable — tout passage sur `aces` ou `casp3` exige que les paramètres des étapes 1 à 6 soient figés et empreintés au préalable, et doit être consigné au registre `journal/evaluations.md`, qui n'existe pas encore et devra être créé avant le premier passage.

### Ce qui est désormais irréversible sans trace

Toute modification ultérieure du protocole ou du gel reste possible, mais elle sera datée ici et **tout résultat postérieur portera `post_hoc: true`**, sans pouvoir valoir verdict de réussite (§10). C'est le sens du gel : il ne rend pas le protocole immuable, il rend son évolution visible.

### Les huit limites déclarées restent entières

Le gel ne les résout pas et ne prétend pas les résoudre. En particulier : la comparaison reste non appariée (§12.1), l'opposabilité reste une concordance et non une identité (§12.2), le dispositif reste entièrement intérieur à DUD-E (§12.3), l'écart de famille entre `esr1` et les deux hydrolases persiste (§12.6), et **l'ECHEC demeure l'issue la plus probable** (§12.8).

### Prochain chantier

Les étapes 1 à 6, réglées sur `esr1` exclusivement.

---

## 2026-09-25 (rectification) — deux écarts dans l'entrée « GEL DU PROTOCOLE DE VALIDATION »

L'entrée de gel ci-dessus comporte deux inexactitudes. Elle n'est pas réécrite (§0) ; elles sont rectifiées ici.

1. **« Les huit limites déclarées »** — le §12 du protocole en porte **neuf**. La neuvième est la non-indépendance du critère 4 de la première acquisition (§12.9), celle-là même que le §2 invoque à l'appui du basculement en `opposable`. Le protocole est juste, c'est le décompte de l'entrée qui est faux. Vérifié sur `07_validation.md` au SHA-256 `0b207f1a…0cfdc`, celui consigné au gel.

2. **Portée de `post_hoc`** — l'entrée écrit que « tout résultat postérieur » à une modification du protocole ou du gel portera `post_hoc: true`. Le protocole ne dit pas cela. Le §10.4 attache le drapeau à *tout nouveau passage sur `aces` ou `casp3` après modification d'un paramètre*, et le §0 n'exige d'une modification du protocole ou du gel que sa datation ici, avec incrément de version. La rédaction de l'entrée élargissait la règle au point de rendre disqualifiante la correction d'une coquille ; c'est le §10.4 qui fait foi.

Aucun résultat n'existe à ce jour : ces deux rectifications n'affectent aucun verdict.

---

## 2026-09-25 — Empreinte du protocole vérifiée par le code

**Version** : `07_validation.md` 0.11.0 → 0.12.0
**SHA-256 du protocole** : `0b207f1ad262100db59145d2c92ed47bda6c9b67823d01161b4b197200f0cfdc` → `6c2cc69a338f5d05feb07a544095e43704af89bec710228ba6f5e6cdb6c26e66`

Le §0 faisait déjà recalculer par le code l'empreinte du **gel**, et sortir en code retour non nul en cas d'écart. L'empreinte du **protocole**, elle, ne vivait que dans une entrée de journal — celle du gel — qu'aucun contrôle ne recalcule jamais.

Le protocole était donc la seule pièce du dispositif dont l'intégrité reposait sur une lecture humaine. Les deux inexactitudes relevées dans l'entrée de gel, rectifiées plus haut, l'ont illustré : un décompte de limites et une portée de `post_hoc` tous deux faux, l'un et l'autre passés inaperçus à la relecture alors qu'ils contredisaient le document qu'ils prétendaient décrire.

Le §0 gagne donc un point 4 : `07_valider.py` recalcule le SHA-256 du présent document et le compare à celui inscrit dans `protocoles/07_validation.sha256`. Le paragraphe sur les modifications gagne l'obligation correspondante — toute modification du protocole s'accompagne de la mise à jour de ce fichier dans le même commit.

**Pas de circularité.** Le fichier compagnon ne contient qu'une empreinte et un chemin ; il ne référence rien. Le protocole porte l'empreinte du gel, le fichier compagnon porte celle du protocole, et rien ne porte celle du fichier compagnon. C'est précisément pour éviter la circularité que l'empreinte du protocole n'avait pas été inscrite dans le gel au moment du gel.

**Le contrôle n'est pour l'instant qu'écrit.** `scripts/07_valider.py` n'existe pas ; il devra implémenter ce point 4 au même titre que les points 1 à 3 du §0, qui ne sont pas davantage implémentés à ce jour. Le protocole décrit ici une obligation faite au code à venir, pas un contrôle actif.

**Aucun `post_hoc` n'en découle.** Il s'agit d'une modification du protocole, non d'un paramètre : le §10.4 attache le drapeau à tout nouveau passage sur `aces` ou `casp3` après modification d'un **paramètre**, ce qui n'est pas le cas ici. Le §0 n'exige d'une modification du protocole que sa datation dans la présente entrée, avec incrément de version — fait.

---

## 2026-09-26 — Interprétation du §8 : portée des cinq réexécutions

**Ce n'est pas une modification du protocole.** Aucune version n'est incrémentée, aucune empreinte ne change : `07_validation.md` reste en 0.12.0, SHA-256 `6c2cc69a…6e66` ; `07_validation.gel.json` reste en 0.9.0, SHA-256 `3b8f94a9…8ca2`. C'est une interprétation datée d'un texte gelé, qui doit pouvoir être contestée plus tard **sur ses motifs**.

### Le texte, intégralement

> **Reproductibilité de l'amarrage.** Cinq réexécutions de l'étape 4 à graines distinctes, par cible. L'écart-type de l'AUC entre réexécutions est consigné. S'il dépasse la demi-largeur de l'IC bootstrap, l'exhaustivité de Vina est insuffisante et doit être relevée — décision prise sur ce critère chiffré, pas à l'œil.

### Ce que le texte impose sans ambiguïté

Cinq réexécutions ; de l'étape 4 seule, c'est-à-dire l'amarrage et non le pipeline entier ; à graines distinctes ; par cible ; la consignation de σ(AUC) ; une règle de décision chiffrée, et non un jugement à l'œil.

### Les quatre silences

1. **La portée.** « Par cible » dit sur quelle cible, non sur combien de molécules de cette cible. Ni « sur le jeu complet », ni « sur un sous-ensemble ».
2. **Quel IC bootstrap** sert de terme de comparaison. Le §6 en définit un sur le jeu complet ; si σ était mesuré ailleurs, on comparerait deux grandeurs de populations différentes.
3. **Quelle AUC.** L'étape 4 seule produit un classement par score Vina brut, non le classement consensus des étapes 5 et 6.
4. **Cinq en tout, ou une exécution plus cinq réexécutions**, soit six.

### Le motif qui tranche le premier silence

Décision de l'utilisateur, et l'argument est structurel : **la clause prescrit un réglage.** Si σ dépasse le seuil, elle commande de relever l'exhaustivité de Vina. Or l'exhaustivité est un paramètre des étapes 1 à 6, et le §10.1 dispose que « tout réglage de paramètre se fait sur la seule cible de développement », en nommant explicitement l'exhaustivité parmi les paramètres concernés.

Une clause qui prescrit un réglage ne peut donc pas s'exercer sur `aces` ou `casp3` sans contredire le §10. **Le §8 est un diagnostic de convergence du chercheur stochastique, il s'exerce sur `esr1`, avant le figeage des paramètres, et son verdict s'applique ensuite aux trois cibles.**

### Portée retenue, à écrire avant tout calcul

| Silence | Comblé par | Motif |
|---|---|---|
| 1 — portée | cinq réexécutions sur le **sous-échantillon 3:1 d'`esr1`**, à la valeur de `m` retenue | la clause prescrit un réglage, donc elle s'exerce sur la cible de développement (§10.1) |
| 2 — quel IC | **IC bootstrap calculé sur ce même sous-échantillon** | les deux grandeurs comparées portent alors sur la même population |
| 3 — quelle AUC | **AUC du score brut de l'étape 4** | le texte dit « réexécutions de l'étape 4 » ; le consensus relève des étapes 5 et 6 |
| 4 — combien | **cinq en tout** | — |

### Ce que l'interprétation coûte, et l'aveu qui va avec

Les deux lectures avaient été chiffrées avant que celle-ci ne soit retenue :

| | Amarrages | Cœur-h | Jours à 8 cœurs |
|---|---|---|---|
| Lecture A — cinq criblages complets par cible | 203 330 | 8 043 | 41,9 |
| **Lecture B — diagnostic sur sous-échantillon `esr1`** | 68 242 | 2 699 | 14,1 |

**La lecture retenue est 3,6 fois moins coûteuse que celle qu'elle écarte.** Cela doit être écrit, parce qu'un lecteur ultérieur doit pouvoir juger l'argument en connaissant l'incitation qui l'accompagnait. L'argument tient ou ne tient pas sur sa logique — la contradiction avec le §10.1 — et non sur son prix.

### Ce qui n'a joué aucun rôle dans cette interprétation

Des mesures faites le 2026-09-26 sur 16 molécules d'`esr1` prédisent que σ(AUC) vaudra entre 0,0004 et 0,0034 selon les hypothèses, contre une demi-largeur d'IC de 0,0296 — soit un diagnostic qui ne devrait pas déclencher de relèvement de l'exhaustivité. **Cette prédiction n'entre pas dans le motif de l'interprétation** et est consignée ici séparément pour qu'on ne puisse pas le croire. L'interprétation repose sur la contradiction entre la clause et le §10.1, qui serait la même si σ s'annonçait grand.

### Comment contester cette interprétation

Elle tombe si l'on établit que le §8 ne prescrit pas un réglage mais une simple mesure — auquel cas la contradiction avec le §10.1 disparaît et la portée redevient indéterminée. Elle tombe aussi si l'on tient que « par cible » impose littéralement les trois cibles, la contradiction avec le §10 devant alors être résolue autrement, par exemple en considérant que le relèvement d'exhaustivité prescrit par le §8 ne compte pas comme un réglage au sens du §10.1.

Aucun résultat n'existe à ce jour : cette interprétation n'affecte aucun verdict.

---

## 2026-09-26 — Meeko installée dans l'environnement du projet

**Version** : `meeko` 0.8.0, `pyhd8ed1ab_0`, conda-forge. Ajoutée à `env/environment.yml` sous la forme `meeko>=0.8`, comme les autres dépendances, et épinglée exactement dans `env/versions.lock`, régénéré par la commande que l'en-tête d'`environment.yml` prescrit : `conda list --explicit`.

**Motif.** L'étape 1 en dépend entièrement : Vina exige un récepteur au format PDBQT, et Meeko est la seule voie praticable. `--write_maps` de Vina n'écrit que les types d'atomes présents dans le ligand générateur — six pour le ligand co-cristallisé d'`esr1` — quand la chimiothèque en exige une quinzaine ; un essai échoue sur `ERROR: Affinity map for atom type N_A is not present.` Open Babel type mal les récepteurs. AutoDockTools n'est plus maintenu.

**Comportement vérifié, dans `criblage` et non seulement dans l'environnement d'essai :**

| | DUD-E `receptor.pdb` | après Meeko |
|---|---|---|
| Atomes | 2 060 | 2 060 |
| Hydrogènes | 350 | **350** |
| Coordonnées identiques | — | **2 060 / 2 060** |
| His524 | `HND` sur ND1 | **`HD1` sur ND1** |
| Histidines en tautomère ND1 | 11 / 11 | **11 / 11** |

Meeko **ne re-protone pas** : elle renomme vers la nomenclature PDB standard et attribue les types AutoDock, sans déplacer un seul atome. Le typage le confirme de façon indépendante — 11 azotes de type `NA`, soit un NE2 accepteur par histidine, cohérent avec l'hydrogène porté par ND1.

**Conséquence, et obligation qui en découle.** C'est ce comportement qui rend **sans objet** la décision B du 2026-09-26 sur la protonation : garder celle de DUD-E n'est pas un choix à faire, c'est ce qui se produit. **Ce comportement doit donc être revérifié à toute montée de version de Meeko.** Une version qui re-protonerait rouvrirait la décision B et changerait le motif donneur/accepteur de la poche pour tous les actifs. L'avertissement est également inscrit en commentaire dans `environment.yml`, au plus près de la contrainte de version.

---

## 2026-09-26 — Graine de génération des conformères, figée

L'étape 2 produit **un conformère unique par molécule**, par ETKDG suivi d'une optimisation MMFF. La graine d'embarquement est **figée et consignée** ; sa valeur sera inscrite dans la configuration de l'étape 2 au moment de son écriture.

**Elle n'est pas accompagnée d'une mesure de variabilité**, et le motif tient en deux parties.

La première est le renvoi au §12.7 : le bootstrap ne couvre pas l'incertitude de préparation, et la génération de conformères en relève. C'est une limite déjà déclarée.

La seconde est décisive et propre à ce choix : **mesurer la variabilité conformère-à-conformère exigerait un second jeu complet de conformères — précisément ce que le choix du conformère unique écarte.** On ne peut pas à la fois refuser dix conformères pour raison de budget et en engendrer un second jeu pour mesurer l'effet du premier. Le coût de la mesure est de même nature que le coût qu'on a refusé d'engager.

La graine est donc figée pour que le résultat soit reproductible, non pour que son effet soit quantifié. La distinction est écrite ici afin qu'on ne prenne pas la première pour la seconde.

---

## 2026-09-26 — Limite connue du conformère unique : asymétrie des cycles saturés

Comptage sur le jeu `esr1` complet, cycles saturés non aromatiques de 6 à 8 chaînons, hors macrocycles :

| | Total | ≥ 1 cycle saturé 6–8 | ≥ 2 cycles | Macrocycles |
|---|---|---|---|---|
| **Actifs** | 383 | **160 — 41,8 %** | 9 | 0 |
| **Leurres** | 20 685 | **5 141 — 24,9 %** | 1 063 | 13 |

Tailles : actifs 161 cycles à 6 chaînons, 11 à 7. Leurres 7 183 à 6, 164 à 7, 84 à 8.

Vina échantillonne les liaisons rotables acycliques, et Meeko traite les macrocycles par atomes de collage — vérifié, elle produit bien les types `CG`, `G0`, `G1`. **Ce qui n'est échantillonné par personne, ce sont les conformations des cycles saturés non macrocycliques.** Le cas dominant est le cycle à six chaînons, dont ETKDG produit fiablement la chaise ; le risque réel porte sur les 7 et 8 chaînons — 11 actifs, 248 leurres.

**L'asymétrie est le point à retenir : 41,8 % contre 24,9 %, dix-sept points d'écart.** Le conformère unique pénalise donc les actifs plus que les leurres, et **déprime l'AUC**.

Ce biais est **conservateur** : il joue contre le pipeline et ne peut pas fabriquer une fausse réussite. Il est néanmoins consigné avec ses chiffres pour qu'un éventuel ECHEC sur `aces` ou `casp3` puisse être lu en sachant qu'une part pourrait venir de là, et non du pipeline lui-même.

---

## 2026-09-26 — Rétractation : le diagnostic d'efficacité parallèle était faux

**J'ai annoncé une efficacité parallèle de 42 % à huit cœurs. La mesure correcte est 97,1 %.** Le chiffre faux a circulé dans deux bilans et a fondé une estimation d'infrastructure entière.

**Ce qui a été mesuré.**

| Lot | Travail total | Idéal sur 8 cœurs | Mesuré | Efficacité |
|---|---|---|---|---|
| 16 molécules | 1 502 cœur-s | 187,8 s | 264,5 s | 71 % |
| **400 molécules** | 34 935 cœur-s | 4 366,9 s | 4 497,9 s | **97,1 %** |

**Pourquoi le premier chiffre était faux.** Un lot de 16 molécules réparti sur 8 travailleurs ne peut pas s'exécuter plus vite que sa molécule la plus lente. Dans ce lot, elle prenait 264 s — soit **exactement 100 % du temps de mur mesuré**. Le banc d'essai ne mesurait donc pas de la contention entre cœurs, mais **la queue de la distribution des durées**. Cette distribution est très étalée : sur 400 molécules, de 4,9 s à 382,2 s, écart-type 74,2 s pour une moyenne de 87,3 s. Avec seize molécules, le temps de mur est gouverné par un unique tirage extrême.

La même erreur affecte toute la courbe P = 1, 2, 4, 8 — 100 %, 86 %, 71 %, 42 % — mesurée sur le même lot de seize. La « chute entre 4 et 8 cœurs » n'est que le poids croissant de la molécule la plus lente à mesure que le nombre de vagues diminue.

**Ce que la rétractation emporte.**

- L'hypothèse de saturation du L3, avancée pour expliquer la chute, n'a plus d'objet. Elle était de surcroît déjà affaiblie par une mesure du même jour : quadrupler le volume de la boîte, de `m`=3 à `m`=8, ne coûte que **+14 %** sur la durée médiane par molécule, là où un débordement de cache aurait coûté bien davantage.
- L'estimation d'infrastructure du 2026-09-26 est fausse. Une machine de classe serveur n'apportera pas 1,3 à 1,8× par cœur-heure : il n'y a **rien à récupérer**. Elle n'apportera que des cœurs, à cœur-heure constant, et même légèrement dégradé par une horloge plus basse.
- Le budget descend de 37 % : débit **0,0889 mol/s** au lieu de 0,0562, soit **0,0250 cœur-h par molécule**. La lecture B du §8 passe de 14,1 à **8,9 jours** sur cette machine.

**La leçon, écrite pour ne pas la refaire.** Un banc d'essai parallèle dont le nombre de tâches n'excède pas de beaucoup le nombre de travailleurs mesure la queue de distribution, pas le passage à l'échelle. Il faut au moins un ordre de grandeur de tâches de plus que de travailleurs, et vérifier l'efficacité en comparant le travail total au temps de mur — ce que je n'avais pas fait.

---

## 2026-09-27 — Portée de « tout passage » sur cible d'étalonnage (§10)

Le gel pose que les paramètres des étapes 1 à 6 sont « figés et empreints **avant tout passage** » sur cible d'étalonnage. Il ne dit pas ce qu'est un passage. Le silence est apparu à l'écriture de l'étape 1, qui doit préparer `aces` et `casp3` alors que `m` n'est pas réglée.

### Les deux lectures

1. **« Passage » = exécution produisant un verdict.** Préparer une cible n'en est pas un : l'étape 1 n'écrit aucune AUC, aucun `verdict.json`, et le champ `sorties.fichier` du gel ne désigne que des verdicts.
2. **« Passage » = toute exécution sur la cible.** Préparer `aces` ou `casp3` avant le réglage de `m` est alors déjà interdit.

### Lecture retenue, et son motif

**Décision de l'utilisateur : la première.** Le §10 protège contre le réglage de paramètres au vu de la performance mesurée sur les cibles d'évaluation. Une exécution qui ne produit ni score, ni classement, ni AUC ne peut pas alimenter ce réglage-là : il n'y a rien à regarder qui soit de la performance.

Le script `01_preparer_cible.py` applique cette lecture, et l'écrit au manifeste de toute cible d'étalonnage préparée avant le figeage (`discipline.a_trancher`), afin que l'interprétation soit lisible sur le résultat lui-même et non seulement ici.

### Ce que l'interprétation coûte, et l'aveu qui va avec

Elle autorise une chose qu'il faut nommer : **la valeur de `m` finalement retenue l'aura été en connaissant la géométrie des poches d'`aces` et de `casp3`.** Ce n'est pas un réglage sur la performance de ces cibles — aucun actif, aucun leurre, aucun score n'entre dans la mesure — mais c'est une information tirée d'elles.

Le motif qui rend ce coût acceptable est que **la règle de boîte s'applique aux trois cibles** : « dimensions = étendue du ligand + 2m » avec un `m` unique. La borne basse admissible de `m` doit donc valoir pour la pire des trois, et la déterminer sur `esr1` seule reviendrait à produire sciemment une boîte trop étroite sur une cible d'étalonnage. La mesure en cause — `marge_effective_minimale`, écart entre centroïde et milieu de l'étendue — est purement géométrique et entièrement déterminée par le fichier du ligand co-cristallisé. Elle est antérieure à toute AUC et ne dépend d'aucun paramètre réglable.

Mesure ayant motivé la question, sur `esr1` à m = 4 : décalage de 1,03 Å sur `z`, marge effective minimale **2,974 Å** au lieu de 4. À m = 3 elle tomberait sous 2 Å, soit moins que le rayon de van der Waals de plusieurs atomes : la pose cristalline serait contre la paroi de la boîte.

### Ce qui reste interdit, et ne bouge pas

Tout réglage au vu d'un score, d'un classement ou d'une métrique mesurée sur `aces` ou `casp3`. L'exhaustivité, les poids de consensus, les seuils de filtrage continuent de se régler sur `esr1` seule (§10.1). La présente interprétation ne concerne que des grandeurs géométriques issues du fichier de structure.

### Comment contester cette interprétation

Elle tombe si l'on tient que « tout passage » est à prendre au pied de la lettre, la contradiction avec la nécessité de connaître la géométrie des trois cibles devant alors être résolue autrement — par exemple en fixant `m` assez grand pour couvrir tout cas concevable sans mesure, au prix d'un volume de boîte inutilement élevé sur les trois cibles. Elle tombe aussi si l'on établit que la géométrie d'une poche est en soi informative sur la performance attendue d'un criblage, ce qui rendrait la mesure non neutre.

### État

Aucun résultat d'évaluation n'existe à ce jour : cette interprétation n'affecte aucun verdict.

---

## 2026-09-27 — Diagnostic : l'auto-amarrage de `casp3` ne peut pas réussir, le ligand cristallin est covalent

Observation sur cible d'étalonnage. **Aucune correction n'en est tirée** : elle est consignée parce qu'elle explique un chiffre du manifeste, non parce qu'elle appelle un réglage.

### Le chiffre

Contrôle d'auto-amarrage de `casp3`, m = 4, exhaustivité 8, graine 20260927, un cœur : **RMSD 7,716 Å** sur la pose classée 1, très au-delà du seuil d'alerte de 2 Å. L'alerte a été consignée sans bloquer, conformément au §10.1.

### Ce que les neuf poses montrent

| rang | score | RMSD | distance des centroïdes |
|---|---|---|---|
| 1 | −6,06 | 7,716 | 6,46 |
| 2 | −5,99 | 7,107 | 5,58 |
| 3 | −5,78 | 4,412 | 3,26 |
| **4** | **−5,78** | **3,965** | **2,58** |
| 5–8 | −5,78 à −5,76 | 6,66 à 7,87 | 4,65 à 5,88 |
| 9 | −5,63 | 4,589 | 3,18 |

**Aucune pose ne retrouve la pose cristalline.** La meilleure est à 3,965 Å, au rang 4. Ce n'est donc pas un problème de classement : la bonne pose n'est pas dans l'échantillon, et une fonction de score parfaite n'aurait rien à y repêcher.

Deux précisions contre une lecture trop rapide. D'abord, **ce n'est pas un autre site** : la pose 1 partage 7 des 13 résidus de contact du cristal (ARG64, SER120, HIE121, GLN161, TYR204, SER205, ARG207). Elle occupe la même poche, décalée, et laisse vide le sous-site S1 que le cristal engage (GLY122, GLU123, ALA162, CYS163, GLY165, THR166). Ensuite, **les scores ne discriminent pas** : 0,43 kcal/mol séparent les neuf poses, quatre sont à −5,78. Même correctement échantillonnée, la bonne pose serait dans le bruit.

### La cause

Le ligand co-cristallisé de 2CNK (`MY2`) est **lié de façon covalente à la cystéine catalytique** :

```
CYS163 SG — ligand C7 : 1,816 Å
```

1,816 Å est une longueur de liaison simple carbone–soufre. La caspase-3 est une protéase à cystéine et son inhibiteur est un covalent, ce que la composition du ligand corrobore (21 atomes lourds, 6 oxygènes, peptidomimétique à 11 liaisons rotables).

**Vina amarre en non covalent.** Il n'existe aucun jeu de paramètres, aucune exhaustivité et aucune boîte pour lesquels un amarrage non covalent reproduirait une pose tenue par une liaison covalente. Le contrôle d'auto-amarrage pose sur `casp3` une question à laquelle la méthode ne peut pas répondre.

### Ce que cela n'invalide pas

Trois choses, et il importe de ne pas surinterpréter.

1. **La boîte reste bien définie.** Elle est construite sur la position du ligand cristallin, qui est le site de liaison de l'inhibiteur, covalence ou non.
2. **La référence de DUD-E reste opposable.** L'AUC 0,7194 a été obtenue par DOCK 3.6, en amarrage non covalent, sur ce même récepteur. Notre pipeline fait la même chose. La comparaison reste entre grandeurs de même nature ; la covalence est une propriété du jeu d'étalonnage, pas un écart introduit ici.
3. **Le RMSD de 7,716 Å n'est pas un diagnostic défavorable du montage.** Il mesure autre chose que ce qu'il prétend mesurer sur cette cible.

### Ce qu'il faut en retenir pour la suite, sans le décider ici

La portée du contrôle d'auto-amarrage est plus étroite qu'écrit : il atteste du montage **lorsque le ligand de référence est non covalent**. Sur une cible à ligand covalent, il ne conclut pas. Faut-il alors le désactiver, le remplacer, ou consigner son inapplicabilité au manifeste ? La question est ouverte et **ne se tranche pas au vu de `casp3`** : toute modification du contrôle se réglerait sur `esr1` (§10.1).

Enfin, l'observation confirme le choix d'exhaustivité 8 fait le 2026-09-27. À 32, l'échantillonnage aurait pu paraître meilleur sans rien changer à l'impossibilité de fond, et le diagnostic aurait été plus difficile à lire.

---

## 2026-09-27 — `aces` : préparation bloquée par un défaut de structure et un bug ouvert de Meeko

État : **en suspens**, aucune décision prise. `aces` n'a pas de manifeste et n'est pas préparée.

### Le symptôme

`mk_prepare_receptor.py` signale deux résidus « matched with excess inter-residue bond(s) » — `:46` et `:163` — puis s'arrête sur `KeyError: 6` dans `meeko/polymer.py:1309`, à l'endroit où Meeko retourne sa propre table d'indices d'atomes.

### Le défaut de structure, mesuré

Dans le `receptor.pdb` distribué par DUD-E, les chaînes latérales d'ARG46 et de GLU163 s'interpénètrent :

```
ARG46 HNE — GLU163 OE1 : 1,152 Å
ARG46 NE  — GLU163 OE1 : 1,953 Å
ARG46 CZ  — GLU163 OE1 : 2,371 Å
```

Un pont salin normal place l'azote et l'oxygène à 2,7–3,0 Å. 1,95 Å est une distance de liaison covalente, et c'est ainsi que la perception de liaisons de Meeko l'interprète.

### L'hypothèse de superposition de chaînes est écartée

Elle avait été avancée parce que certains récepteurs DUD-E fusionnent des sous-unités à numérotations recouvrantes. Vérification sur le fichier :

| contrôle | résultat |
|---|---|
| Numéros de résidus dupliqués | **aucun** |
| Étendue | 432 résidus, 18 à 532, 3 474 atomes lourds — une sous-unité de l'AChE de *Torpedo* |
| Identifiants de chaîne | tous vides, mais 27 enregistrements TER |
| Distances Cα–Cα consécutives anormales | **0** |
| Contacts lourds inter-résidus < 2,2 Å | **4 au total** |

Sur ces quatre contacts, un est un pont disulfure légitime (CYS67 SG — CYS94 SG, 2,07 Å), un est une liaison hydrogène courte (TRP432 NE1 — TYR442 OH, 2,19 Å), et les deux autres sont la paire ARG46/GLU163. **Une superposition de chaînes produirait des centaines de contacts courts, pas quatre.** Le défaut est local : un rotamère fautif dans le fichier distribué, non un artefact de fusion.

Il se situe à **21–24 Å du ligand**, donc hors de la boîte d'amarrage. Il n'affecterait aucun score ; il empêche seulement la préparation.

### Le bug de Meeko

Le comportement est un **bug ouvert**, non un refus délibéré : l'issue [#497](https://github.com/forlilab/Meeko/issues/497) du dépôt `forlilab/Meeko` décrit la même séquence — un résidu apparié avec des liaisons inter-résidus en excès, puis un plantage en aval sur une table d'indices non initialisée. Elle porte sur `polymer.py:1431` et un `TypeError` là où nous avons `polymer.py:1309` et un `KeyError`, mais le déclencheur est identique.

**Aucune version corrective n'existe.** `conda-forge` distribue jusqu'à 0.8.0, qui est la version installée. La voie de la mise à jour est donc fermée à ce jour ; il resterait une installation depuis la branche de développement, ce qui sortirait du versionnage épinglé d'`env/versions.lock`.

Contournements essayés, tous sans effet — même plantage à l'identique : `--forgive_extra_bonds`, lecture par ProDy (`-i`), `--delete_residues :46,:163`, `--delete_residues :163`, `--blunt_ends :46=0`.

### Ce qui reste ouvert

Renoncer à `aces` rendrait le critère de réussite injugeable, la règle de décision exigeant la conjonction sur les deux cibles d'étalonnage. Ce n'est donc pas une option de premier rang. Restent, non départagées : signaler le bug en amont, installer une branche corrective au prix du versionnage épinglé, ou préparer `aces` par une autre voie que Meeko au prix de l'uniformité de traitement entre cibles. Aucune n'est retenue ici.

---

## 2026-09-27 — Rectification : le blocage d'`aces` n'était pas le clash ARG46/GLU163

**L'entrée précédente du 2026-09-27 attribuait implicitement le plantage de Meeko au rotamère fautif d'ARG46. C'est faux, et la mesure le montre.** Les deux défauts existent, ils sont réels, mais ils sont **indépendants**, et ce n'est pas celui que j'avais identifié qui bloque.

### Comment l'erreur a été mise en évidence

La chaîne latérale d'ARG46 a été repositionnée par rotation de dièdres, sans rien changer d'autre : balayage des quatre angles χ au pas de 30°, 581 rotamères acceptables sur 20 736, celui retenu étant le plus proche de l'original (écart angulaire total 72°). Le contact le plus court passe de **1,953 Å à 3,133 Å** — un pont salin normal avec GLU163 au lieu d'une interpénétration.

Résultat sur Meeko : **les deux avertissements « excess inter-residue bond » disparaissent entièrement, et le plantage persiste, identique.** Le clash n'était donc pas la cause.

(Un premier balayage avait conclu à tort qu'aucun rotamère acceptable n'existait. La contrainte interne que j'avais posée portait sur la paire CD–CB, qui est en 1-3 et donc invariante par rotation de dièdre : aucune conformation ne pouvait la satisfaire. Contrainte fautive, non résultat.)

### La cause réelle

Instrumentation du plantage : la paire de résidus en cause est **`(':67', ':94')`**, et Meeko y perçoit **deux** liaisons, `[(5, 5), (5, 6)]`, là où il n'en existe qu'une.

CYS67 et CYS94 forment un **pont disulfure** (SG–SG à 2,070 Å). Or dans le fichier de DUD-E, **les deux cystéines portent chacune un hydrogène de thiol `HSG`** :

```
CYS67   N CA C O CB SG HSG HN     pont avec CYS94 à 2,070 Å
CYS94   N CA C O CB SG HSG HN
CYS402  N CA C O CB SG HSG HN     pont avec CYS521 à 2,293 Å
CYS521  N CA C O CB SG HSG HN
```

**Une cystéine engagée dans un pont disulfure n'a pas d'hydrogène de thiol.** DUD-E a protoné toutes les cystéines en thiols libres, puis conservé la géométrie des ponts. L'hydrogène de l'une se retrouve à distance de liaison du soufre de l'autre : Meeko perçoit SG–SG *et* SG···HSG, soit deux liaisons entre la même paire de résidus, et s'arrête sur une table d'indices qui n'en prévoit qu'une.

C'est le cas que décrit la PR [#341](https://github.com/forlilab/Meeko/pull/341) du dépôt, « multiple bonds between a pair of residues ».

### Test de falsification

Si la thèse est juste, les deux autres cibles ne doivent pas avoir de pont disulfure — sans quoi elles auraient échoué aussi.

| cible | cystéines | ponts disulfure | préparation |
|---|---|---|---|
| **aces** | 5 | **2**, tous deux avec HSG | **échec** |
| casp3 | 6 | 0 | réussie |
| esr1 | 4 | 0 | réussie |

La thèse survit au test : `aces` est la seule des trois à avoir des ponts, et c'est la seule qui échoue.

### Ce que coûte la réparation, mesuré

| correction | effet sur Meeko |
|---|---|
| Rotamère d'ARG46 seul | avertissements levés, **plantage identique** |
| Retrait des 4 `HSG` pontés seul | plantage levé, **erreur propre** sur `:46`/`:163` |
| **Les deux ensemble** | **`aces` se prépare**, 4 196 atomes conservés jusqu'au PDBQT |

Les deux corrections sont donc **nécessaires toutes les deux**, et elles suffisent.

Bilan atomique : 4 200 → 4 196 atomes, soit **−4 hydrogènes, 0 atome lourd**. Le rotamère déplace 11 atomes (6 lourds, 5 H), déplacement maximal 4,258 Å, à **25,4 Å du ligand et 13,0 Å hors de la boîte** — aucun atome évalué par Vina n'est touché.

### Ce qui reste à trancher, et n'est pas tranché ici

Le retrait des `HSG` est une **modification de la protonation de DUD-E**, ce que la décision arrêtée du 2026-09-26 exclut. Cette décision devrait donc être amendée pour admettre une exception nommée, ou la correction refusée. Par ailleurs le contrôle de conservation des atomes refuserait le passage en l'état, ce qui est le comportement voulu : il force la décision à être explicite plutôt que silencieuse.

Un argument à verser au débat, sans qu'il décide : aucune des deux corrections n'ajoute de modèle. Une cystéine pontée n'a pas d'hydrogène de thiol, et deux chaînes latérales ne s'interpénètrent pas à 1,95 Å. Il s'agit de retirer des impossibilités chimiques du fichier, non d'enrichir la structure. Ce n'est pas pour autant une décision neutre : le fichier cesse d'être celui que DUD-E distribue.

---

## 2026-09-27 — Comptage : la majorité des actifs de `casp3` sont des inhibiteurs covalents

Comptage chimique par sous-structures SMARTS, **antérieur à tout amarrage**. Aucune correction n'en est tirée.

### Le chiffre

| motif | actifs (199) | leurres (10 700) | enrichissement |
|---|---|---|---|
| aldéhyde | 12 — 6,0 % | 13 — 0,1 % | **49,6×** |
| α-halo cétone | 15 — 7,5 % | 19 — 0,2 % | **42,4×** |
| α-dicarbonyle | 46 — 23,1 % | 116 — 1,1 % | **21,3×** |
| époxyde | 5 — 2,5 % | 16 — 0,1 % | **16,8×** |
| phénoxyméthyl cétone | 23 — 11,6 % | 195 — 1,8 % | 6,3× |
| **au moins un warhead** | **103 — 51,8 %** | **849 — 7,9 %** | **6,5×** |
| acide carboxylique (P1 Asp) | 85 — 42,7 % | 1 650 — 15,4 % | 2,8× |
| **warhead + acide** | **34 — 17,1 %** | **93 — 0,9 %** | **19,7×** |

Un premier comptage donnait 75,9 % contre 47,1 %, sur des patrons trop larges — une cétone à groupe partant générique attrape amides et esters, une énone conjuguée générique attrape chromones et quinones. Les chiffres ci-dessus sont ceux des patrons resserrés aux warheads propres aux protéases à cystéine. L'écart entre les deux comptages est consigné parce qu'il montre à quel point le résultat dépend de la définition retenue.

### Ce que cela établit

**Plus de la moitié des actifs de `casp3` portent un motif électrophile** de la classe qui réagit avec la cystéine catalytique, et la signature classique de l'inhibiteur de caspase — électrophile *plus* acide carboxylique mimant l'aspartate P1 — est 20 fois plus fréquente chez les actifs que chez les leurres. Le contrôle d'auto-amarrage du même jour a montré que le ligand co-cristallisé lui-même est covalent (CYS163 SG — C7 à 1,816 Å).

Le criblage interrogera donc une méthode non covalente sur une population dont l'affinité repose largement sur une liaison chimique que cette méthode ne modélise pas.

### Ce que cela n'établit pas, et qui tempère

**Le handicap n'est pas relatif à la référence.** DOCK 3.6 a obtenu 0,7194 en amarrage non covalent sur exactement cette population. La limite pèse identiquement sur la référence et sur le pipeline ; elle ne place pas ce dernier en position défavorable pour la comparaison.

Ce qu'elle implique réellement est autre : un **plafond absolu** sur ce qu'une méthode non covalente peut atteindre ici, et surtout le risque que l'enrichissement obtenu vienne du **tri physicochimique** — les actifs sont acides à 42,7 % contre 15,4 % des leurres — plutôt que de la modélisation du mode de liaison. Le protocole instrumente déjà ce risque : la ligne de base « propriétés seules » et la `condition_lecture_proprietes` du gel sont faites pour le détecter. Ce comptage donne la raison chimique de s'y attendre sur cette cible.

Une présence de sous-structure n'est enfin pas une preuve de mécanisme covalent : elle en est un indice fort, non une démonstration.

### Réserve de méthode

Ce chiffre a été produit par un script de bac à sable. **Il n'est pas reproductible au sens de `CLAUDE.md`** — pas d'empreinte, pas de fichier de provenance. S'il doit entrer au §12 du protocole, il doit d'abord être produit par un script du dépôt, avec sa provenance.

---

## 2026-09-27 — Exception nommée à la décision de protonation : hydrogènes de thiol sur cystéines pontées

Amendement à la décision du 2026-09-26, « protonation de DUD-E conservée telle quelle ». **Décision de l'utilisateur.** L'exception est nommée et bornée ; elle ne rouvre pas la décision générale.

### Ce qui est retiré

Les quatre hydrogènes `HSG` portés par les cystéines engagées dans un pont disulfure — **CYS67/CYS94** (pont à 2,070 Å) et **CYS402/CYS521** (2,293 Å). Une cystéine pontée n'a pas de thiol : ces hydrogènes sont une **impossibilité chimique du fichier distribué**, non un choix de protonation de DUD-E. Il ne s'agit donc pas d'écarter une décision de la source, mais de retirer ce qui ne peut pas exister.

### Ce qui n'est pas retiré

Rien d'autre. L'exception ne vaut que pour un hydrogène de thiol porté par une cystéine dont le soufre est à distance de pont disulfure du soufre d'une autre.

**La condition est écrite dans le code, pas seulement ici.** `src/criblage/cible/corrections.py` vérifie, pour chaque retrait déclaré : que le résidu est une cystéine, que son soufre est à moins de 2,5 Å du soufre d'une autre cystéine, et que l'atome retiré est un hydrogène à moins de 1,6 Å de ce soufre. Après écriture, il revérifie sur le fichier relu que l'ensemble des atomes disparus est exactement l'ensemble validé.

Refus vérifiés à l'exécution :

| tentative | refus |
|---|---|
| CYS231, cystéine libre non pontée | `CONFORMITE` — n'est engagée dans aucun pont |
| ARG46, résidu non cystéine | `CONFORMITE` — n'est pas une cystéine |
| type de correction inventé | `CONFIGURATION` — type inconnu |
| rotamère sur un résidu non pris en charge | `CONFIGURATION` — type de résidu non pris en charge |

S'y ajoutent deux verrous non déclaratifs : **aucun atome lourd ne peut être retiré**, et **aucun atome corrigé ne peut se trouver dans la boîte d'amarrage** — ce dernier rend structurellement impossible qu'une correction modifie un score, donc qu'elle serve à régler quoi que ce soit sur une cible d'évaluation.

### Le rotamère d'ARG46

Nécessaire également : les deux corrections ne suffisent qu'ensemble. Conformation retenue et coût, consignés au manifeste :

| | |
|---|---|
| χ initiaux | −78,3° / 180,0° / 180,0° / −180,0° |
| χ retenus | −120° / −180° / −180° / −150° |
| atomes déplacés | 11 (6 lourds, 5 H) |
| déplacement maximal | 4,258 Å |
| contact le plus court | 1,953 Å → 3,133 Å |
| distance à la boîte | 12,98 Å hors boîte (thiols : 6,08 Å hors boîte) |

### Ce que ça coûte, sans l'atténuer

**Le récepteur d'`aces` n'est plus exactement celui que DUD-E distribue, alors que la barre de 0,8067 y a été mesurée.** Le §12.7 — l'incertitude de préparation, que le bootstrap ne couvre pas — s'en trouve **aggravé pour cette cible seule**, et de façon non quantifiée : rien n'établit que la valeur de référence aurait été la même sur le fichier corrigé. Que les atomes corrigés soient tous hors de la boîte borne l'effet, ne l'annule pas.

Cette limite est écrite dans `limites_declarees` du manifeste d'`aces`, en capitales, et y restera tant que la correction sera appliquée.

Empreintes SHA-256, pour qu'un tiers mesure l'écart sans refaire le raisonnement — elles sont au manifeste sous `corrections.empreinte_avant_correction` et `empreinte_apres_correction`, et portent respectivement sur `recepteur_source.pdb` tel que téléchargé et sur `recepteur_corrige.pdb`.

Bilan atomique : **4 200 → 4 196 atomes, soit −4 hydrogènes et 0 atome lourd.** Contrôlé deux fois par deux voies indépendantes — comparaison d'ensembles d'enregistrements dans le module de correction, comptage par élément dans le script.

### Résultat

`aces` se prépare. Auto-amarrage : **RMSD 0,481 Å**, largement sous le seuil d'alerte de 2 Å — le montage retrouve la pose cristalline. Les trois cibles sont désormais préparées à la même empreinte de configuration.

| cible | atomes | corrections | RMSD auto-amarrage | marge effective min. |
|---|---|---|---|---|
| aces | 4 196 | 2 | **0,481 Å** | 2,805 Å |
| casp3 | 1 895 | 0 | 7,716 Å (ligand covalent) | 3,316 Å |
| esr1 | 2 060 | 0 | 0,488 Å | 2,974 Å |

### Deux bugs de mon fait, attrapés par les contrôles

Consignés parce qu'ils illustrent ce que les contrôles servent à attraper, y compris contre celui qui les écrit.

Le contrôle de rigidité a d'abord refusé la rotation, sur un écart de 0,937 Å. **Le contrôle était faux, pas la rotation** : je comparais toutes les distances intra-résidu, alors qu'une rotation de dièdre change précisément les distances 1-4 et au-delà. Il ne porte plus que sur les paires à une ou deux liaisons — longueurs de liaison et angles de valence — qui sont les seuls invariants.

Le contrôle de contact a ensuite refusé la conformation, sur 1,335 Å. **Là encore le contrôle était faux** : il mesurait la liaison peptidique entre ARG46 et le résidu 45. Il ne porte plus que sur les atomes effectivement déplacés, qui n'ont aucune liaison inter-résidus.

---

## 2026-09-27 — Borne basse du balayage de `m` relevée de 3,0 à 3,5 Å

**Décision de l'utilisateur**, prise avant tout amarrage de balayage.

### Le motif, mesuré

Les trois cibles de l'étape 1, à m = 4 :

| cible | marge effective min. | face | décalage centroïde/milieu |
|---|---|---|---|
| **aces** | **2,805 Å** | `y_bas` | **1,195 Å** |
| esr1 | 2,974 Å | `z_bas` | 1,026 Å |
| casp3 | 3,316 Å | `z_bas` | 0,684 Å |

La règle de boîte — centre au centroïde, dimensions à l'étendue + 2m — s'applique aux trois cibles avec un `m` unique. La borne basse admissible se lit donc sur la pire des trois, `aces`. À m = 3, sa face `y_bas` offrirait **1,805 Å de dégagement réel**, moins que le rayon de van der Waals d'un carbone : la pose cristalline serait contre la paroi. Le point est connu mauvais sans avoir été amarré.

Le seuil strictement admissible serait m ≥ 3,20 Å pour garantir 2 Å sur la pire face. La borne est portée à **3,5 Å**, au-dessus, pour ne pas placer le premier point du balayage à la limite exacte de l'admissibilité.

### Pourquoi le resserrement d'une plage déclarée ne vaut pas son élargissement

La plage avait été déclarée avant le balayage précisément pour interdire qu'on l'étende ensuite. Elle est ici **resserrée**, et la différence n'est pas de forme.

Ce contre quoi la déclaration préalable protège, c'est l'élargissement après coup : aller chercher, hors du plan annoncé, une valeur qui donne un meilleur résultat. Retirer un point **avant tout amarrage** ne peut pas servir cela — aucune AUC n'existe, et le motif ne dépend d'aucune. Il est de surcroît **vérifiable indépendamment** : les trois valeurs se lisent dans les manifestes de l'étape 1, au champ `site.boite.marge_effective_minimale`, et un tiers peut refaire le calcul sans refaire le raisonnement.

Le résidu est déclaré plutôt que nié : **toute modification d'un plan pré-enregistré affaiblit en principe la garantie qu'il offrait.** Ce qui la remplace ici est la vérifiabilité du motif, non la parole de celui qui le donne. La modification est datée, motivée, et le champ de configuration porte le même raisonnement au plus près de la valeur.

### Effet

`marge_boite_balayage_prevu_angstroms` passe de `[3.0, 8.0]` à `[3.5, 8.0]`. Le chargeur refuse en code CONFIGURATION toute valeur de `marge_boite_angstroms` hors de ces bornes. La valeur courante, 4,0, reste dedans et reste provisoire.

### Note versée au dossier des corrections d'`aces`

L'auto-amarrage d'`aces` après correction rend **0,481 Å**. C'est la meilleure validation qu'on pouvait attendre des deux corrections : un récepteur abîmé ne retrouve pas une pose cristalline à un demi-ångström. Cela ne lève pas la limite du §12.7 consignée le même jour — rien n'établit que la référence 0,8067 aurait été la même sur le fichier corrigé — mais cela établit que la correction n'a pas dégradé le site.

---

## 2026-09-28 — Deux décisions de l'étape 2 qui ne découlaient pas des décisions antérieures

Écrites au journal, et non seulement dans le code et la configuration, parce que l'une comble un manque de la décision du 2026-09-26 et que l'autre risquerait d'être défaite par un lecteur ultérieur qui la prendrait pour un oubli.

### 1. La graine ETKDG est passée à chaque molécule, non avancée d'appel en appel

La décision du 2026-09-26 pose que la graine d'embarquement est **figée et consignée**. Elle ne dit pas comment elle est employée, et le silence porte à conséquence.

Une graine globale, avancée d'un appel au suivant, rend le conformère d'une molécule dépendant de **tout ce qui a été engendré avant elle** : de l'ordre du fichier, donc, et surtout du découpage en tâches dès que le travail est réparti sur plusieurs cœurs. Deux exécutions du même jeu, même graine, même code, sur huit cœurs puis sur quatre, ne produiraient pas les mêmes conformères — et rien ne le signalerait, les deux passages consignant la même graine.

**La même graine est donc passée à chaque embarquement.** Chaque molécule devient indépendante de l'ordre et du parallélisme. Les molécules étant distinctes, partager la graine ne les corrèle pas : ce n'est pas un tirage commun, c'est le même point de départ appliqué à des problèmes différents.

Ce que cela garantit et ce que cela ne garantit pas : le conformère d'une molécule donnée est reproductible à version de RDKit égale. Il ne l'est pas d'une version à l'autre — ETKDG évolue — ce qui relève de `env/versions.lock`, opposable pour la reproductibilité, et du §12.7 déjà déclaré.

### 2. `config/preparation_ligands.json` ne comporte aucun bloc par cible, et c'est délibéré

Les cibles sont lues du **gel**, qui fait foi. Le fichier ne porte que des paramètres, tous globaux.

**Motif, écrit ici pour qu'on ne le « corrige » pas plus tard.** Le §10.1 réserve tout réglage à la seule cible de développement `esr1`. À l'étape 1, la configuration comporte des blocs par cible — il le faut, les URL et les corrections nomment des structures précises — et le §10.1 y est protégé par un **contrôle** : le chargeur refuse en code DISCIPLINE toute clé de `parametres` qui reparaîtrait dans un bloc de cible. Un contrôle peut être contourné, oublié lors d'une refonte, ou affaibli par une exception qui paraîtra raisonnable sur le moment.

À l'étape 2, rien de tel n'est nécessaire : **il n'existe aucun endroit où écrire une valeur par cible.** La faute n'est pas interdite, elle est impossible. C'est un meilleur état de fait qu'un contrôle, et c'est la raison pour laquelle l'absence de blocs par cible n'est pas une lacune à combler.

Le chargeur refuse d'ailleurs explicitement un fichier qui comporterait une section `cibles`, avec pour remède que les déclarer créerait une seconde source de vérité à côté du gel.

**Si une étape ultérieure paraît exiger un paramètre par cible**, ce n'est pas ce fichier qu'il faut modifier en premier : c'est la question de savoir si le paramètre en question est bien un paramètre — auquel cas le §10.1 s'applique et il se règle sur `esr1` — ou une propriété de la structure, comme les corrections d'`aces`, auquel cas elle se déclare là où elle est vérifiable et bornée.

---

## 2026-09-28 — Question ouverte : `unite_analyse` et `denominateur_metriques` ne s'appliquent pas littéralement ensemble

**Constat fait à l'écriture de l'étape 2, avant qu'aucune AUC n'existe. Non tranché : la question relève de l'étape 7, elle touche au gel, et elle appartient à l'utilisateur.**

### Ce qui a été vu

Le gel pose trois clauses qui, prises à la lettre, ne peuvent pas s'appliquer ensemble :

| clause | effet sur le compte |
|---|---|
| `traitement.unite_analyse = molecule_parente` | ramène plusieurs lignes à une |
| `traitement.agregation_etats_ionises_et_stereo = max` | **réduit** le compte : une parente, un score |
| `denominateur_metriques.choix = effectifs_bruts` | **ne réduit pas** : une ligne, une observation |

Agréger les états d'une même parente par le maximum diminue le nombre d'observations ; calculer les métriques sur les effectifs bruts le maintient. L'AUC n'a pas la même valeur selon celle qu'on applique, et rien dans le gel ne dit laquelle prime.

### Ce qui a fait apparaître la question

Le contrôle de nommage de l'étape 2 a refusé le jeu `esr1` sur **22 identifiants portés par plusieurs lignes**. Examen : ce ne sont pas des doublons mais des **états distincts d'une même molécule parente** — stéréoisomères (`C@@H` contre `C@H`) et états d'ionisation (`[nH+]` porté par des azotes différents) — que DUD-E distribue sous un identifiant unique.

### En quoi ce n'est plus la question déjà assumée le 2026-09-25

L'entrée du 2026-09-25 a écrit cette tension et l'a assumée, mais **pour les seuls doublons internes** : 21 leurres sur `aces`, 5 sur `casp3`, 27 sur `esr1` par InChIKey complète. Le raisonnement était qu'un doublon exact est une même molécule comptée deux fois, que rien n'indique que DUD-E ait dédupliqué avant de publier son AUC, et que l'écart produit par la déduplication serait rapporté en métrique secondaire.

**La distribution d'états multiples est d'une autre nature et d'une autre ampleur.** Un doublon exact est une redondance ; deux stéréoisomères ou deux états de protonation sont des molécules différentes, qui s'amarrent différemment et obtiennent des scores différents. C'est précisément pourquoi le gel a prévu `agregation = max` — clause qui n'aurait aucun objet s'il ne s'agissait que de doublons exacts. La question n'est donc pas celle de 2026-09-25 sous une autre forme : c'est celle de savoir quelle unité porte l'observation.

L'ampleur reste à mesurer sur les trois cibles ; sur `esr1` elle est de 22 identifiants pour 20 685 lignes de leurres, soit un ordre de grandeur comparable aux doublons internes. **Cela ne rend pas la question mineure** : ce qu'elle met en cause est la définition du dénominateur, non le nombre de lignes concernées.

### Ce que l'étape 2 fait, et ce qu'elle se garde de faire

Elle **ne tranche rien**. Elle conserve tout et consigne les deux lectures possibles :

- aucun état n'est écarté — les effectifs bruts restent disponibles ;
- chaque molécule porte **deux clés** : l'identifiant de la parente, tel que DUD-E le distribue, et un nom de fichier désambiguïsé (`__etatN`) qui ne sert qu'au stockage ;
- le squelette InChIKey est consigné par molécule, ce qui permettra l'agrégation par parente sans relire les SMILES ;
- le manifeste porte `etats_et_parents` avec le nombre d'états et le nombre de parentes, de sorte que l'écart soit lisible sans recomptage.

Le sous-échantillon 3:1 est en revanche tiré **sur les parentes**, décision de l'utilisateur du 2026-09-28 : tirer sur les lignes couperait une parente entre dedans et dehors, ce qui n'a de sens sous aucune des deux lectures. Un parent tiré entre avec tous ses états. Le nombre d'états amarrés dépasse donc légèrement 1 149, et les deux comptes sont au manifeste.

### Pourquoi elle doit être tranchée avant tout résultat

Si elle l'était après, le choix se ferait au vu de deux AUC, et rien ne distinguerait plus la décision méthodologique de la sélection du chiffre le plus favorable. C'est la raison pour laquelle elle est écrite ici, à la date où elle a été vue, et non lorsqu'elle deviendra gênante.

---

## 2026-09-28 — Sous-échantillon 3:1 d'`esr1` préparé, et une observation sur le sens d'erreur des contrôles

### Le passage

Sous-échantillon 3:1 d'`esr1`, tiré sur les molécules parentes à la graine 20260928, conformère unique par état à la graine ETKDG 20260927.

| | |
|---|---|
| Parentes retenues | 383 actifs + **1 149 parentes leurres** |
| États amarrables | **1 533** — une parente leurre (`C38965239`) porte deux états |
| Conformères engendrés | 1 530 |
| Échecs consignés | **3** (1 actif, 2 leurres) — aucun exclu |
| Optimisation MMFF94s | 1 484 convergées, 46 optimisées sans convergence, **0 en géométrie ETKDG brute** |
| PDBQT | 1 530, correspondance exacte avec les conformères |
| Empreinte du tirage | `38ab64c2ffb7…`, identique à deux passages — le tirage est reproductible |

**Les trois échecs**, tous à l'embarquement ETKDG après trois tentatives :

| identifiant | classe | cause probable |
|---|---|---|
| `100605` | actif | double liaison exocyclique portée par un carbone aromatique (`oc(=C2SCCCS2)c3`) |
| `C17117710` | leurre | soufre stéréogène hypervalent en cycle (`[S@@]4=C3…S4`) |
| `C43761851` | leurre | cage polycyclique pontée à huit stéréocentres, bornes de géométrie de distance probablement infaisables |

Ce sont trois cas chimiquement exotiques, non un défaut systématique. **Asymétrie : 0,261 % chez les actifs contre 0,174 % chez les leurres, soit 0,087 point**, très loin du seuil de 5 points du gel — et les échecs ne sont pas d'un seul côté.

**Réserve à ne pas omettre :** avec un seul échec sur 382 actifs, la comparaison des taux n'a presque aucune puissance. L'absence d'alerte ici n'est pas une preuve d'absence d'asymétrie ; le seuil de 5 points est calibré pour le jeu complet, où les effectifs le rendent informatif.

### L'observation, qui vaut d'être écrite

**Trois des problèmes rencontrés depuis le 2026-09-27 venaient de mes contrôles, pas des outils.**

| incident | ce qui était faux |
|---|---|
| Rotamère d'ARG46 refusé sur 0,937 Å | le contrôle de rigidité comparait toutes les distances intra-résidu, alors qu'une rotation de dièdre change précisément les 1-4 |
| Conformation refusée sur 1,335 Å | le contrôle de contact mesurait la liaison peptidique avec le résidu voisin |
| Ligands refusés, « Meeko sort en 0 mais pdbqt est absent ou vide » | le contrôle d'après-appel exigeait un fichier là où `--multimol_outdir` produit un dossier. **Les drapeaux Meeko étaient bons** |

S'y ajoute un quatrième cas, de nature différente : mon compte-rendu affirmait que 46 molécules « conservent leur géométrie ETKDG », alors qu'elles avaient subi 500 itérations MMFF sans atteindre le critère de convergence. Le statut est désormais distingué — `convergee`, `non_convergee`, `sans_parametres`, `erreur` — et le manifeste porte `n_geometrie_etkdg_brute`, qui vaut 0 sur ce passage.

**Le sens d'erreur est le bon, et c'est le point.** Un contrôle trop strict refuse à tort : il se voit, il coûte une correction, et l'on repart. Un contrôle trop permissif laisse passer : il ne se voit pas, et ce qu'il a laissé passer se retrouve dans un chiffre qu'on opposera. Les quatre incidents ont coûté du temps ; aucun n'a produit de résultat faux.

Mais la dissymétrie a un revers qu'il faut nommer : **un contrôle qui refuse à tort invite à l'assouplir**, et l'assouplissement se fait sous la pression d'un passage qui échoue, c'est-à-dire au pire moment. Les quatre corrections ci-dessus ont chacune resserré la *définition* du contrôle sans en abaisser l'exigence — l'invariant contrôlé est devenu le bon, non un invariant plus faible. C'est la distinction à tenir, et c'est pour l'avoir sous les yeux que l'observation est consignée.

---

## 2026-09-28 — Interprétation : portée de `unite_analyse`, d'`agregation` et de `denominateur_metriques`

**Décision de l'utilisateur**, sur le modèle de l'interprétation du §8 : aucune version du gel incrémentée, aucune empreinte changée. Prise avant tout amarrage de balayage, donc avant qu'aucune AUC n'existe.

Elle répond à la question ouverte consignée le même jour.

### Les deux clauses, lues à leur portée réelle

`agregation_etats_ionises_et_stereo = max` n'aurait aucun objet si les états multiples n'existaient pas. Le gel a donc prévu ce cas et prescrit de réduire ces états à la parente.

`denominateur_metriques = effectifs_bruts` a un motif écrit le 2026-09-25 : comparer à la même grandeur que DUD-E, qui n'a probablement pas dédupliqué ses fichiers avant de publier son AUC. **Ce motif vise les doublons exacts** — une même molécule comptée deux fois — non deux molécules distinctes distribuées sous un identifiant commun.

**Interprétation retenue : on agrège les états d'une même parente par le maximum, et on ne déduplique pas les doublons exacts.**

### L'unité d'agrégation est l'identifiant DUD-E, non le squelette InChIKey

C'est la condition sans laquelle l'interprétation ne tient pas, et elle avait d'abord été manquée.

Le gel pose `cle_identite = inchikey_sans_couche_stereo`. Si cette clé servait à l'agrégation, l'effet serait tout autre :

| leurres | lignes | par identifiant DUD-E | par squelette InChIKey |
|---|---|---|---|
| esr1 | 20 685 | **20 663** | 18 848 |
| casp3 | 10 700 | **10 692** | 10 184 |
| aces | 26 250 | **26 234** | 24 243 |

Agréger par squelette ferait perdre **1 837 leurres sur `esr1`**, soit 8,9 % du jeu, contre 22 par identifiant — un facteur 83. Le squelette fusionne des milliers de molécules distinctes, distribuées sous des identifiants différents, qui partagent une constitution.

Et surtout : **un doublon exact partage son squelette.** Agréger par squelette dédupliquerait donc les doublons exacts par la même opération, ce que l'interprétation veut précisément éviter. Les deux clauses se heurteraient de nouveau.

**`cle_identite` est donc rattachée au contrôle de contamination**, non à l'agrégation. Elle a là un objet propre : elle voisine dans le gel avec `doublons_actifs_leurres = erreur_fatale`, et c'est bien la clé dont ce contrôle a besoin.

### Ce que l'interprétation infléchit, écrit sans atténuation

**`denominateur_metriques = effectifs_bruts` est infléchi, non laissé intact.** « Effectifs bruts, tels que distribués par la source » désigne 20 685 lignes ; l'interprétation en fait 20 663. L'écart est de **22 lignes sur 20 685**, soit 0,1 %, et le motif de 2026-09-25 est préservé sur le fond. Mais la clause est restreinte : elle signifie désormais **« aucune déduplication de parentes distinctes »** au lieu de **« une observation par ligne distribuée »**.

Présenter cette inflexion comme une simple cohabitation des deux clauses serait exactement la déformation que ce projet cherche à empêcher. Elle est donc déclarée comme inflexion, datée, et le dénominateur effectif est écrit en clair.

### Dénominateur effectif

| cible | actifs | leurres |
|---|---|---|
| aces | 453 | **26 234** |
| casp3 | 199 | **10 692** |
| esr1 | 383 | **20 663** |

Les doublons exacts distribués sous des identifiants **différents** survivent comme observations distinctes. Ceux qui partagent un identifiant sont absorbés par l'agrégation.

### Effet sur l'AUC, borné avant tout amarrage

L'effet sur le dénominateur est exact. L'effet sur les scores dépend de l'état qui l'emporte et n'est pas calculable avant amarrage, mais il est **bornable** : seuls les identifiants à plusieurs états changent de score, et un leurre ne déplace l'AUC que d'au plus `1 / n_leurres` par actif.

| cible | identifiants leurres répétés | borne du pire cas |
|---|---|---|
| esr1 | 22 | **≤ 0,00106** |
| casp3 | 8 | ≤ 0,00075 |
| aces | 16 | ≤ 0,00061 |

Borne supérieure, non estimation. **`esr1` dépasse de justesse le seuil de signalement de 0,001** du gel ; `casp3` et `aces` non. Sur le sous-échantillon 3:1 d'`esr1`, une seule parente porte deux états, borne ≤ 0,00087.

### Exception nommée et dénombrée

Quelques identifiants portent des molécules **constitutionnellement différentes**. L'agrégation par identifiant les fusionne, ce qui va contre son intention.

| cible | identifiants concernés |
|---|---|
| esr1 | `C02268321`, `C18068097` |
| casp3 | `C08836592`, `C19594750`, `C20150150`, `C20219710` |
| aces | aucun |

**Six cas, acceptés comme exception nommée et non en silence.** L'alternative aurait été une règle mixte — agréger par identifiant sauf quand les squelettes diffèrent — et le motif du refus est que **une règle à exception est plus fragile qu'une règle simple dont on connaît et déclare le défaut.**

`scripts/00_acquerir_references.py` les dénombre et les nomme à chaque passage, au champ `parentes.<classe>.identifiants_a_squelettes_differents` du manifeste. **Si le nombre change, le jeu distribué a changé** et la présente exception ne décrit plus le fichier.

### Contrôle de contamination au squelette, désormais à l'étape 0

L'interprétation crée un risque que l'étape 0 ne contrôlait pas : un actif et un leurre ne différant que par la stéréochimie ou la protonation ont des InChIKey pleines **différentes** et le même squelette. L'agrégation par parente les fusionnerait, et l'un compterait pour l'autre.

Le contrôle est **écrit dans `00_acquerir_references.py`**, et non dans un script ad hoc : zéro squelette partagé aujourd'hui n'engage rien pour un retéléchargement futur, au même titre que le critère 4 du §2 pour les effectifs. Il est fatal en cas de partage, et déclaré non effectué — jamais passé — si RDKit est absent.

Mesure du 2026-09-28, par le script du dépôt : **zéro squelette partagé sur les trois cibles.**

### Ce qui reste à faire de cette interprétation

Elle décide l'unité d'observation ; elle ne dispense pas l'étape 7 de rapporter, comme métrique secondaire, l'écart que produirait l'autre lecture. Le gel l'exige déjà pour la déduplication (`ecart_deduplication_auc` et ses homologues), et le même rapport vaut ici.

---

## 2026-09-28 — Critère de réglage de `m`, et ce que ce critère ne garantit pas

**Décision de l'utilisateur : `m` se règle sur l'AUC du score Vina brut, mesurée sur le sous-échantillon 3:1 d'`esr1`.** Consigné au journal et non au §12 : le protocole est gelé, et la limite ci-dessous est une limite du réglage, non une modification de la manière de juger. La porter au §12 se discutera séparément.

### Le critère géométrique envisagé n'a pas de solution, et serait irrecevable s'il en avait une

Il avait été proposé de retenir le plus petit `m` dont le RMSD d'auto-amarrage reste sous 2 Å sur les trois cibles, au motif qu'il ne consommerait aucune information d'évaluation.

**Il ne désigne aucune valeur.** Le ligand co-cristallisé de `casp3` est lié de façon covalente à la cystéine catalytique (consigné le 2026-09-27, CYS163 SG — C7 à 1,816 Å). Son RMSD vaut 7,716 Å et **aucune valeur de `m` ne l'amènera sous 2 Å**, puisque Vina amarre en non covalent. La condition « sur les trois cibles » est vide.

**Et il serait irrecevable même s'il désignait une valeur.** Il évaluerait `m` sur `aces` et `casp3`. Ne pas produire d'AUC ne suffit pas : choisir un paramètre en regardant le comportement d'une cible d'étalonnage **est** un réglage sur cible d'évaluation, et le §10.1 l'interdit sans distinguer la forme que prend l'observation. L'argument « ce n'est qu'une mesure géométrique » avait déjà été pesé le 2026-09-27 pour les `marge_effective_minimale`, et ce qui l'avait rendu acceptable là était que la règle de boîte s'applique aux trois cibles avec un `m` unique, donc que la borne basse admissible **doit** se lire sur la pire des trois. Ici, rien de tel : choisir la valeur retenue est un réglage, non la détermination d'un domaine d'admissibilité.

### La limite du critère retenu

**Rien ne garantit que le `m` optimal pour le score Vina brut le reste après rescoring et consensus.** L'étape 4 seule produit un classement par score Vina ; le consensus relève des étapes 5 et 6, qui n'existent pas. `m` est donc réglé sur une grandeur qui n'est pas celle que le pipeline complet optimisera.

**Un réglage de `m` postérieur aux étapes 5 et 6 serait un second réglage, et doit être traité comme tel** : justifié au journal, consigné au registre, et son antériorité par rapport à tout passage d'étalonnage établie. Il ne se présenterait pas comme la continuation du premier.

### Deux limites de même nature, apparues en instruisant la question

**Le balayage amarre un jeu non filtré.** L'étape 3 — filtrage amont — n'existe pas. Le sous-échantillon est amarré tel quel. Le `m` retenu le sera donc pour une population que le pipeline complet ne criblera pas à l'identique, puisqu'il filtrera d'abord. Même nature de limite que la précédente, même conséquence : un réglage de `m` postérieur à l'étape 3 serait un second réglage.

**Le sous-échantillon 3:1 n'est pas le jeu du verdict.** Il compte 1 149 parentes leurres contre 20 663 au jeu complet, soit un ratio de 3 contre 54. La valeur d'AUC qu'il produit n'est pas comparable à celle du verdict, et ce n'est pas ce qu'on lui demande — il sert à **ordonner** les valeurs de `m` entre elles. Mais rien n'établit que l'ordre obtenu à 3:1 soit celui qu'on obtiendrait à 54:1.

### Ce qui rend ces limites acceptables, et ce qui ne le rendrait pas

Elles sont acceptables parce qu'elles jouent toutes **avant** l'étalonnage, sur la seule cible de développement, et qu'elles ne peuvent pas fabriquer une réussite : un `m` mal réglé dégrade l'AUC des trois cibles, il ne l'améliore pas sélectivement sur celles qui sont jugées.

Ce qui ne serait pas acceptable serait de les invoquer **après** un échec d'étalonnage pour justifier un nouveau réglage de `m`. C'est la raison pour laquelle elles sont écrites maintenant, avec leur conséquence : tout réglage ultérieur est un second réglage, et `post_hoc = true` au sens du gel.

---

## 2026-09-29 — Balayage de `m`, passe 1 : trois corrections et un budget supplanté

### Défaut du §5, réparé avant le raffinement

**Trois molécules disparaissaient silencieusement du calcul d'AUC.** Les molécules dont ETKDG n'a pas engendré de conformère n'ont pas de PDBQT, n'entrent donc jamais dans l'amarrage, et n'apparaissaient pas dans la métrique — alors que le gel pose `exclusion_echecs_interdite` et leur destine le rang le plus mauvais. L'étape 2 les consignait bien ; le maillon entre elle et la métrique les perdait.

Sur ce balayage, 1 532 parentes tirées, 1 529 au calcul.

**Correction** : `metriques_reglage` reçoit les échecs de l'étape 2 et les fait entrer au score le plus mauvais, et un **contrôle de conservation des observations** refuse en code CONFORMITE tout écart entre le nombre de parentes calculées et le nombre attendu. C'est ce contrôle qui manquait, et son absence est du mauvais côté du sens d'erreur : une exclusion ne se voit pas.

Effet sur les quatre AUC déjà obtenues, recalculées sur 1 532 parentes :

| `m` | AUC sur 1 529 | AUC sur 1 532 | écart |
|---|---|---|---|
| 3,5 | 0,788541 | 0,786852 | −0,00169 |
| 5,0 | 0,792378 | 0,790672 | −0,00171 |
| **6,5** | **0,800092** | **0,798352** | −0,00174 |
| 8,0 | 0,785796 | 0,784118 | −0,00168 |

**Le classement est inchangé : 6,5 > 5,0 > 3,5 > 8,0.** L'écart est quasi uniforme, les trois mêmes molécules manquant aux quatre valeurs. Le défaut n'a donc pas faussé le réglage — mais il aurait faussé un verdict.

### Forme de la courbe : l'écart tient, à condition d'apparier

Étendue meilleure–pire : **0,0143**. L'erreur type marginale d'une AUC (Hanley-McNeil, 382 actifs, 1 147 leurres) vaut 0,0145 : l'étendue ne fait donc **qu'une erreur type**, et lue ainsi le maximum serait du bruit.

C'est la mauvaise comparaison. Les quatre AUC portent sur **les mêmes parentes** ; ce qui compte est l'erreur de la **différence appariée**. Bootstrap apparié, 2 000 réplicats, mêmes parentes rééchantillonnées :

| différence | observée | IC 95 % |
|---|---|---|
| 6,5 − 8,0 | +0,0143 | [+0,0061, +0,0231] |
| 6,5 − 3,5 | +0,0116 | [+0,0011, +0,0235] |
| 6,5 − 5,0 | +0,0077 | [+0,0005, +0,0153] |

Les trois intervalles excluent zéro. `m` = 6,5 domine de façon distinguable du bruit d'échantillonnage, d'un écart petit mais réel. **Ce bootstrap est un diagnostic d'ordonnancement, non l'IC du gel** : il ne porte ni sur le jeu complet ni sur la métrique du verdict.

### Le budget du 2026-09-26 est supplanté, non contredit

Coût mesuré sur 1 530 molécules par valeur de `m` :

| `m` | cœur-s/molécule | cœur-h/molécule |
|---|---|---|
| 3,5 | 121,68 | 0,03380 |
| 5,0 | 119,38 | 0,03316 |
| 6,5 | 102,55 | 0,02849 |
| 8,0 | 92,28 | 0,02563 |

Total 185,3 cœur-h pour ≈ 13,4 h de mur sur 14 travailleurs, soit **98,7 % d'efficacité parallèle** — cohérent avec les 97,1 % mesurés le 2026-09-26.

Le chiffre de 0,0250 cœur-h/molécule du journal est confirmé dans son ordre de grandeur, et légèrement optimiste : la moyenne sur les quatre valeurs est de **0,0303**.

**En revanche le coût DÉCROÎT quand `m` croît**, de 121,7 à 92,3 cœur-s/molécule, là où la mesure du 2026-09-26 donnait +14 % de `m`=3 à `m`=8. **Cette mesure-là n'est pas contredite, elle est supplantée** : elle portait sur 16 molécules, celle-ci sur 1 530, et seize tirages n'avaient pas la puissance de trancher un signe sur une distribution dont l'écart-type est du même ordre que la moyenne.

**Explication plausible et non vérifiée** : une boîte étroite fait rejeter davantage de mouvements de Monte-Carlo contre ses parois, et l'optimiseur local y travaille plus longtemps contre les bornes. Elle est donnée pour plausible ; rien ici ne l'établit.

### Ce que l'essai de vingt molécules a coûté en clarté

L'essai préalable donnait **0,01522 cœur-h/molécule, faux d'un facteur deux**, et faux **dans le sens agréable** — il annonçait 6,9 h là où le balayage a pris 13,4 h.

Deux fautes distinctes, et la seconde est la vraie leçon.

La première est la taille : vingt tirages sur une distribution dont la médiane vaut 33,8 s et le maximum 212 s ne mesurent rien de stable.

La seconde est le **biais de sélection, que je n'avais pas vu en concevant l'essai** : `--limite` retient les N premiers par ordre de nom, et les identifiants d'actifs de DUD-E étant numériques quand ceux des leurres commencent par `C`, l'essai a amarré **vingt actifs et aucun leurre**. Les descripteurs ne le révélaient pas — 5,50 liaisons rotables contre 5,52 sur le jeu entier — ce qui rend le piège d'autant plus facile à tomber dedans.

**Un essai de coût tire au hasard à graine consignée ; il ne tranche pas une liste triée.** Trancher une liste triée sur un identifiant, c'est stratifier sur tout ce que l'identifiant encode — ici la classe.

Ce qui aggrave le cas : le chiffre était agréable, et je ne l'ai pas retenu comme budget. Le bon réflexe a été pris pour la mauvaise raison — j'ai invoqué la taille de l'échantillon, pas le biais, que je n'avais pas encore vu.

---

## 2026-09-29 — `m` = 6,5 Å, figé. Le plateau, un épisode, et un critère écarté

**Décision de l'utilisateur : `m` = 6,5 Å.** Maximum observé du balayage, retenu parce que c'est la seule issue qui n'introduit aucun critère après les résultats.

### 1. Le plateau, établi par bootstrap apparié

Six valeurs balayées sur le sous-échantillon 3:1 d'`esr1`, 1 532 parentes, 9 180 amarrages, aucun échec :

| `m` (Å) | AUC de réglage |
|---|---|
| 3,5 | 0,786852 |
| 5,0 | 0,790672 |
| 5,75 | 0,796993 |
| **6,5** | **0,798352** |
| 7,25 | 0,793147 |
| 8,0 | 0,784118 |

Étendue 0,0142, courbe unimodale à maximum intérieur.

L'erreur type **marginale** d'une AUC vaut 0,0145 (Hanley-McNeil), soit l'étendue entière : lue ainsi, aucune valeur ne se distinguerait. C'est la mauvaise comparaison — les six AUC portent sur les **mêmes parentes**, et ce qui compte est l'erreur de la **différence appariée**. Bootstrap apparié, 2 000 réplicats, mêmes parentes rééchantillonnées, contre `m` = 6,5 :

| différence | observée | IC 95 % | |
|---|---|---|---|
| 6,5 − 3,5 | +0,0115 | [+0,0003, +0,0230] | exclut 0 |
| 6,5 − 5,0 | +0,0077 | [+0,0009, +0,0150] | exclut 0 |
| **6,5 − 5,75** | **+0,0014** | **[−0,0044, +0,0070]** | **contient 0** |
| **6,5 − 7,25** | **+0,0052** | **[−0,0020, +0,0123]** | **contient 0** |
| 6,5 − 8,0 | +0,0142 | [+0,0068, +0,0229] | exclut 0 |

**Le raffinement n'a pas resserré l'optimum, il a montré qu'il est plat.** `m` = 6,5 domine 3,5, 5,0 et 8,0 de façon distinguable du bruit d'échantillonnage. Il ne se distingue ni de 5,75 ni de 7,25.

**Le choix à l'intérieur de 5,75–7,25 n'est pas soutenu par la mesure. C'est une limite du réglage, non un résultat.** Retenir 6,5 plutôt que 5,75 ou 7,25 est un choix par défaut — le maximum observé — et non une conclusion. Retenir 6,5 plutôt que 3,5 ou 8,0, en revanche, est établi.

Ce bootstrap est un diagnostic d'ordonnancement, **non l'IC du gel** : il ne porte ni sur le jeu complet ni sur la métrique du verdict.

### 2. L'épisode : une règle de départage invoquée, vérifiée, inexistante

Consigné parce qu'un journal qui ne garde que les décisions justes ne prouve rien sur celles qu'il garde.

**L'utilisateur a d'abord demandé de retenir `m` = 5,75**, au motif qu'une règle de départage par le plus petit `m` — « une boîte serrée concentre l'échantillonnage » — aurait été proposée et validée le 2026-09-26, et que le plateau constituait précisément le cas d'égalité qu'elle prévoyait.

**Vérification avant consignation :**

- aucune règle de départage n'existe dans `journal/decisions.md`, dans les configurations, dans le protocole ni dans le gel. Le seul `ex_aequo` du gel vaut `rang_moyen` et porte sur les scores ex aequo d'un classement, non sur le départage de valeurs de paramètre ;
- les cinq entrées du 2026-09-26 portent sur l'interprétation du §8, l'installation de Meeko, la graine ETKDG, la limite des cycles saturés et la rétractation du diagnostic d'efficacité parallèle. Aucune ne mentionne `m` ;
- **argument chronologique décisif** : le mot « balayage » entre au journal au commit `6c3c0b3`, daté du **2026-09-27**, et `marge_boite_balayage_prevu_angstroms` naît le même jour dans `config/preparation_cible.json`. La grille date du 2026-09-28. **Une règle pré-déclarée le 26 pour un balayage conçu le 27 est impossible.**

L'instruction a été retirée par l'utilisateur, qui a précisé que la règle avait bien été discutée le 2026-09-26 mais **à propos du second sous-échantillon, non du balayage**, et qu'elle n'avait jamais été écrite. Une antériorité avait donc été reconstituée de bonne foi, que le dépôt ne montre pas — exactement ce que ce dispositif est fait de rendre impossible.

**Ce qui rend l'épisode instructif n'est pas l'erreur mais sa forme** : la règle était invoquée au moment précis où elle changeait la réponse. Une règle pré-enregistrée qu'on ignore au vu des résultats et une règle inexistante qu'on adopte au vu des résultats sont la même faute, prise dans les deux sens.

### 3. Le coût, connu et délibérément non retenu

Le coût d'amarrage **décroît** avec `m` : 117,07 cœur-s par molécule à `m` = 5,75 contre 99,81 à `m` = 7,25, soit **15 % d'écart** à AUC statistiquement indistinguable. Sur les jeux complets — 21 068 parentes pour `esr1`, 26 703 pour `aces`, 10 899 pour `casp3` — l'écart se chiffre en dizaines de cœur-heures.

**Il n'est pas retenu, et le motif de ce refus est la raison même qui a fait écarter l'autre critère.** Le coût n'est pas un critère déclaré ; l'introduire après avoir vu les résultats serait ajouter un critère au vu de ce qu'il désigne.

**Et il désignait l'extrémité opposée à celle qui avait été demandée.** Deux critères non déclarés étaient disponibles, pointant en sens contraires : le plus petit `m` vers 5,75, le coût vers 7,25. C'est cette symétrie qui interdit d'en retenir un : les traiter différemment demanderait un argument qu'aucun des deux ne fournit.

### 4. Conséquence sur les marges effectives

À `m` = 6,5, avec les décalages centroïde/milieu mesurés le 2026-09-27 :

| cible | décalage | marge effective minimale à `m` = 6,5 |
|---|---|---|
| aces | 1,195 Å | 5,305 Å |
| esr1 | 1,026 Å | 5,474 Å |
| casp3 | 0,684 Å | 5,816 Å |

Les trois sont largement au-dessus des 2 Å de dégagement qui avaient motivé le relèvement de la borne basse. La préoccupation géométrique du 2026-09-27 est sans objet à cette valeur.

### 5. Ce que le figeage de `m` déclenche

`marge_boite_statut` passe à `reglee`, avec renvoi à la présente entrée. Les trois cibles ont été préparées à `m` = 4,0, valeur provisoire : **leurs boîtes sont à refaire**, et les limites déclarées de leurs manifestes l'annonçaient. Tout réglage ultérieur de `m` — notamment après les étapes 3, 5 ou 6 — est un **second réglage**, avec `post_hoc = true` au sens du gel.

---

## 2026-09-29 — La borne basse du balayage n'a plus d'objet au point d'arrivée

Consigné pour qu'on ne croie pas qu'elle contraint encore.

### Ce qu'établit la valeur retenue

Le 2026-09-27, la borne basse du balayage avait été relevée de 3,0 à 3,5 Å sur un motif géométrique : le décalage entre le centroïde du ligand et le milieu de son étendue vaut jusqu'à 1,195 Å sur `aces`, de sorte qu'à `m` = 3 la face `y_bas` n'offrirait que 1,805 Å de dégagement réel — moins que le rayon de van der Waals d'un carbone, la pose cristalline se trouvant contre la paroi.

À `m` = 6,5 Å, valeur figée le 2026-09-29, les marges effectives mesurées sur les préparations du jour :

| cible | décalage centroïde/milieu | marge effective minimale | face |
|---|---|---|---|
| aces | 1,195 Å | **5,305 Å** | `y_bas` |
| esr1 | 1,026 Å | **5,474 Å** | `z_bas` |
| casp3 | 0,684 Å | **5,816 Å** | `z_bas` |

**Le décalage ne mord plus.** Les trois faces les plus serrées offrent de 5,3 à 5,8 Å, contre les 2 Å qui avaient motivé le relèvement. Le motif géométrique du 2026-09-27 est donc **sans objet à la valeur retenue**.

### Pourquoi l'écrire plutôt que de le laisser deviner

La borne avait sa raison au moment où elle a été posée : elle écartait un point du plan de balayage dont on savait qu'il serait mauvais, et elle l'a fait avant tout amarrage. Cette justification reste valide pour ce qu'elle a servi à décider.

Mais elle ne contraint plus rien au point d'arrivée. Laisser la configuration porter une borne basse à 3,5 Å sans dire qu'elle est devenue inerte donnerait à croire qu'une contrainte géométrique pèse encore sur `m`, alors que le seul motif de la valeur retenue est le maximum d'AUC observé sur un plateau — et que ce plateau est la vraie limite du réglage.

**La distinction à tenir : une contrainte satisfaite avec confort n'est plus une contrainte, et la présenter comme telle surestimerait la solidité du choix.** Ce qui borne `m` aujourd'hui n'est pas la géométrie, c'est l'absence de pouvoir discriminant de la mesure entre 5,75 et 7,25.

### Ce que cela ne remet pas en cause

Le relèvement de la borne reste consigné et daté ; il n'est pas rétracté. Si `m` devait être réglée de nouveau — après les étapes 3, 5 ou 6, ce qui serait un second réglage —, la borne basse de 3,5 Å s'appliquerait à ce nouveau plan, avec son motif intact : rien de ce qui est mesuré aujourd'hui ne rend `m` = 3 admissible.

### Registre des évaluations, portée élargie le même jour

`journal/evaluations.md` reçoit ses **deux premières lignes** : la préparation d'`aces` et celle de `casp3` à `m` = 6,5, avec motif « préparation, non passage d'évaluation ».

Le registre garde désormais trace de **toute** exécution touchant une cible d'étalonnage, non des seuls passages producteurs de verdict. L'interprétation du 2026-09-28 tient — une préparation n'est pas un passage, l'étape 1 n'écrivant aucune AUC — mais elle n'en fait pas quelque chose qui puisse rester sans trace. Un registre qui ne garderait que les passages ne dirait rien de ce qui les a précédés, et le jour où un vrai passage y sera consigné, on verra qu'il s'inscrit dans une suite dont rien n'a été omis.

Ces deux lignes ne consomment pas le passage unique que le gel prévoit par cible : elles ne produisent aucune métrique.

---

## 2026-09-30 — Un motif : le dépôt est plus prudent que la mémoire, et toujours dans le même sens

Consigné ici parce que c'est là qu'on le relira, et parce qu'un motif qui se répète trois fois en quatre jours n'est pas une coïncidence.

### Les trois cas, sans les aplatir

Ils ne sont pas de même nature, et les présenter comme un seul affaiblirait l'observation.

**1. 2026-09-28 — une condition oubliée.** Le 2026-09-27, l'utilisateur avait posé que l'interprétation du §10 « devra être consignée au journal avant toute préparation d'`aces` ou de `casp3` ». Le 2026-09-28 il a demandé de préparer les deux cibles sans mentionner cette condition. Le journal ne portait rien ; l'entrée a été écrite avant le passage.

**2. 2026-09-29 — une règle réelle, mal attribuée en objet et en date.** Il a été demandé de retenir `m` = 5,75 au titre d'une règle de départage par le plus petit `m`, « proposée le 2026-09-26 et validée ». Vérification : absente du journal, des configurations, du protocole et du gel ; et **chronologiquement impossible**, la notion de balayage naissant le 2026-09-27. L'utilisateur a précisé ensuite que la règle avait bien été discutée le 2026-09-26, mais **à propos du second sous-échantillon**, et jamais écrite.

**3. 2026-09-30 — un chiffre réel, mal attribué en source et en statut.** Il a été attribué à l'entrée du 2026-09-26 une prédiction ponctuelle de σ(AUC) à 0,000325, soit 1,1 % du seuil. L'entrée écrit une **fourchette** : « entre 0,0004 et 0,0034 selon les hypothèses ». L'utilisateur a précisé que 0,000325 venait d'un tableau de calcul, non de l'entrée.

### Ce qu'ils ont en commun

**Dans les trois cas, quelque chose de réel était bien en mémoire — mais avec plus de précision, plus d'autorité, ou plus d'antériorité que le dépôt ne lui en accorde.** Jamais une invention : toujours une compression. Une fourchette devient un point, une discussion devient une règle validée, une intention devient une condition remplie.

Le sens est constant, et il n'est pas surprenant : la mémoire retient la conclusion et perd l'incertitude qui l'accompagnait, parce que c'est la conclusion qui sert. Ce qui disparaît en chemin est précisément ce qui rendrait la conclusion contestable.

### La contre-observation, sans laquelle l'entrée serait malhonnête

**Sur le fond, les corrections de l'utilisateur contre moi ont été régulièrement justes.** Le critère géométrique pour `m` était vide à cause du ligand covalent de `casp3`, ce que je n'avais pas vu ; ma mesure de coût du 2026-09-26 était supplantée et non contredite, distinction que je formulais mal ; la symétrie entre les deux critères non déclarés m'aurait échappé s'il ne l'avait pas nommée ; seize molécules n'avaient pas la puissance de trancher un signe.

**Le motif est donc spécifique à la provenance, non au jugement.** C'est une distinction à tenir : ce qui se dégrade en mémoire, ici, ce sont les dates, les statuts et les degrés de certitude — pas la compétence sur le fond.

### Addendum du 2026-09-30 — une quatrième occurrence, et une forme nouvelle du motif

**4. 2026-09-30 — ce qui a été fait, contre ce qui a été dit.** Il a été affirmé
que « le script du dépôt qui reproduit le comptage `casp3` existe maintenant ».
Vérification : **aucun fichier de `src/` ou `scripts/` ne contient de comptage
SMARTS.** Ce qui est monté au dépôt le 2026-09-29 est le contrôle de contamination
au squelette, dans `00_acquerir_references.py` — autre chose.

Le mécanisme est identique aux deux précédents et sa forme est nouvelle : **deux
choses ont été discutées le même jour, une seule a été écrite, et la mémoire leur
a donné le même statut.** Le comptage des warheads et le contrôle au squelette ont
été décidés dans la même conversation ; seul le second est devenu du code.

**Le motif ne se limite donc pas aux dates et aux degrés de certitude. Il touche
aussi à la distinction entre ce qui a été fait et ce qui a été dit.** C'est la
forme la plus difficile à rattraper, parce qu'elle ne porte pas sur le contenu
d'une décision mais sur son existence matérielle — et qu'un projet où presque
tout ce qui est décidé finit écrit rend cette confusion d'autant plus naturelle.

La réserve de méthode du 2026-09-27 tient donc entière : les 51,8 % viennent d'un
script de bac à sable, sans empreinte ni provenance, et ne peuvent pas monter au
§12 en l'état.

### La leçon de méthode, qui est la partie utile

Dans le cas 2, **le journal seul n'a pas suffi.** Son silence était ambigu : ne pas trouver une règle peut signifier qu'elle n'existe pas, ou qu'on cherche mal. Ce qui a tranché est **l'histoire des commits** — le mot « balayage » entre au journal le 2026-09-27, et le champ de configuration naît le même jour.

**Règle à appliquer désormais : toute affirmation d'antériorité se vérifie sur les dates du dépôt, non sur le seul contenu du journal.** Un journal dit ce qu'il contient ; seul `git log` dit quand il l'a contenu. Les deux sont nécessaires, et le second est celui qu'on oublie de consulter.

### Pourquoi ce motif ne discrédite rien

Aucun des trois cas n'a produit de résultat faux, et c'est le dispositif qui l'explique : chaque décision est datée, chaque chiffre a une source consignée, chaque configuration a une empreinte. Une mémoire qui resserre ne fait alors de dégât que si personne ne vérifie.

Le risque réel n'est pas là. Il est que ces vérifications deviennent rituelles — faites, mais sans attention — au moment précis où elles contrarieraient une décision qu'on a envie de prendre. Les trois cas se sont tous produits à un moment de ce genre : la veille d'un passage, au choix d'une valeur, à la mise en jeu d'une prédiction.

---

## 2026-09-30 — Diagnostic du §8 : l'exhaustivité 8 tient, et ce que la mesure coûte à une prédiction

### 1. Les deux termes, et le verdict

Cinq réexécutions de l'étape 4 sur le sous-échantillon 3:1 d'`esr1`, à `m` = 6,5 Å, exhaustivité 8, graines déclarées avant lancement.

| graine | AUC |
|---|---|
| 20260929 | 0,798352 |
| 20260930 | 0,791130 |
| 20260931 | 0,793626 |
| 20260932 | 0,794709 |
| 20260933 | 0,795319 |

| terme du critère | valeur |
|---|---|
| **σ(AUC) entre réexécutions** | **0,002626** |
| **demi-largeur de l'IC bootstrap** | **0,025718** |
| rapport σ / demi-largeur | **0,1021** |

Les deux grandeurs portent sur le **même** sous-échantillon, comme l'interprétation du 2026-09-26 l'exige. IC bootstrap : [0,772365 ; 0,823801], 10 000 réplicats stratifiés à effectifs conservés (383/1149), graine 20261004.

**σ vaut 10,21 % de la demi-largeur. Le §8 ne prescrit aucun relèvement de l'exhaustivité.**

**Conséquence : l'exhaustivité est figée à 8 pour les trois cibles**, le verdict du diagnostic s'appliquant à `aces` et `casp3` par l'interprétation du 2026-09-26. **Le budget de toutes les étapes suivantes en dépend** : à 0,0285 cœur-h par molécule mesurés à `m` = 6,5, les jeux complets représentent 21 068 + 26 703 + 10 899 = 58 670 parentes, soit ≈ 1 672 cœur-h, ≈ 5 jours sur 14 travailleurs — et cela pour un seul passage, sans rescoring ni consensus. Un relèvement de l'exhaustivité aurait multiplié ce chiffre.

La marge est large mais finie : **un facteur 10, non un facteur 100.**

### 2. Confrontation à la prédiction du 2026-09-26, sans l'adoucir

| lecture | prédit | mesuré | verdict |
|---|---|---|---|
| fourchette écrite au journal | [0,0004 ; 0,0034] | 0,002626 | **dedans** |
| point du tableau de calcul | 0,000325 | 0,002626 | **faux d'un facteur 8,08** |
| demi-largeur d'IC | 0,0296 | 0,025718 | 0,87×, soit 13 % d'écart |

**La fourchette a survécu parce qu'elle était large, non parce qu'elle était bonne.** Un intervalle couvrant un facteur 8,5 ne pouvait guère être démenti par une mesure. La propagation depuis 16 molécules a correctement encadré l'ordre de grandeur et n'a rien prédit de plus.

**La mesure tombe près de la borne haute, pas au milieu** : elle est à 1,3× de 0,0034 et à 6,6× de 0,0004. Et le chiffre qui avait l'air le plus solide — 0,000325, le point le plus précisément calculé du tableau — **est celui dont la mesure s'écarte le plus.**

C'est le pendant exact de l'observation consignée la veille sur la compression. Là, une fourchette devenait un point en mémoire ; ici, une propagation qui n'encadre qu'un ordre de grandeur avait produit un point qui paraissait précis. **Le mécanisme est le même dans les deux sens : la précision apparente d'un chiffre ne vient pas de ce qui l'a produit.**

### 3. Contrôle de déterminisme

La première graine du diagnostic étant celle du balayage, la comparaison était gratuite : **1 530 / 1 530 scores identiques** entre l'amarrage du diagnostic et celui du balayage à `m` = 6,5.

Même graine, même nombre de fils, même boîte, mêmes résultats. **C'est la première vérification de bout en bout que la reproductibilité annoncée est obtenue**, et non seulement promise par la construction du code. Elle valide en particulier le choix du 2026-09-28 — graine passée telle quelle à chaque amarrage, un seul fil par amarrage — dont l'effet n'avait jusqu'ici été qu'argumenté.

### 4. Les trois limites, dont la première est la plus sérieuse

**σ est mesuré sur 1 532 parentes quand le verdict en comptera 21 068 pour `esr1`.** Rien n'établit que σ s'y conserve.

**C'est la même faiblesse que la propagation depuis 16 molécules, d'un cran plus haut.** Le diagnostic n'échappe pas au reproche qu'il permettait d'adresser à la prédiction : il extrapole d'un échantillon à une population sans que rien ne garantisse le passage. L'écart d'échelle est simplement moindre — facteur 14 au lieu de facteur 96.

Ce que le diagnostic établit, exactement : **il n'y a pas de raison de relever l'exhaustivité au vu de ce qu'on peut mesurer aujourd'hui.** Il n'établit pas que σ se conserve à l'échelle du verdict.

Les deux autres limites : le diagnostic porte sur l'AUC du score Vina brut, non sur le classement consensus des étapes 5 et 6 qui n'existent pas ; et la demi-largeur employée est celle du sous-échantillon, non l'IC du verdict, qui sera calculé sur le jeu complet avec contrôle BCa, lignes de base et métriques secondaires.

---

## 2026-09-30 — Le rang le plus mauvais est conservateur pour un échec, il est une pompe pour un rejet

**Conception de l'étape 3, filtrage amont. Écrit avant le code, parce que le constat commande la conception.**

### Le constat

Un filtre amont qui rejette des molécules **et leur donne le rang le plus mauvais** — ce que le gel prescrit pour les échecs d'amarrage — **fabrique de l'AUC sans rien discriminer.**

Mesuré sur les scores réels d'`esr1`, graine 20260929, `m` = 6,5, avec un filtre **aveugle à la classe** : tirage au hasard parmi les leurres, quarante répétitions par taux.

| leurres rejetés | AUC obtenue | gain | formule (1−f)·A + f |
|---|---|---|---|
| 0 % | 0,7984 | — | — |
| 5 % | 0,8081 | +0,0098 | 0,8084 |
| 10 % | 0,8179 | +0,0196 | 0,8185 |
| **20 %** | **0,8378** | **+0,0394** | 0,8387 |
| 30 % | 0,8583 | +0,0599 | 0,8588 |
| 50 % | 0,8982 | +0,0999 | 0,8992 |

Le mécanisme est arithmétique. Donner à un leurre le pire score, c'est décréter que **tous** les actifs le battent : sa contribution à l'AUC passe de 0,80 à 1,00.

**Un filtre rejetant 15 % des leurres au hasard porterait l'AUC d'`esr1` de 0,798 à 0,828, donc au-dessus de la référence d'`aces` (0,8067), sans aucun apport du pipeline.**

### La borne, écrite d'avance pour que personne ne la redécouvre

Pour un filtre **aveugle à la classe** rejetant une fraction `f` des leurres, `A` étant l'AUC sans filtre :

> **gain artefactuel = f × (1 − A)**

À `A` = 0,798, cela donne **0,202 × f**. Tout taux de rejet a donc son gain connu d'avance : 2 % pour f = 10 %, 4 % pour f = 20 %, 10 % pour f = 50 %.

Si le filtre rejette en outre une fraction `g` des actifs, les rejets des deux classes partagent le pire score et s'y trouvent ex aequo, ce qui donne :

> **AUC = (1 − g)·[(1 − f)·A + f] + 0,5·g·f**

Le cas `g` = 0 redonne la formule précédente. Un filtre qui rejette des actifs paie donc, mais moins qu'il ne gagne à rejeter des leurres, ce qui ne corrige pas le biais — cela le rend seulement moins visible.

### Ce que ce n'est pas : une violation du gel

**C'est une règle détournée de son objet.** `echec_amarrage: rang_le_plus_mauvais` a été écrit pour un **échec** : on a essayé, on n'a pas pu, et le pire rang est alors une convention **conservatrice** — elle refuse de créditer une molécule qu'on n'a pas su évaluer.

Appliquée à un **rejet délibéré**, la même règle devient une **pompe** : « je n'ai pas essayé » y devient « certainement inactif ». Le gel n'est pas enfreint ; il est lu à la lettre dans un contexte pour lequel il n'a pas été écrit.

Deux conséquences de forme, qui sont le vrai enseignement :

**La métrique récompense l'agressivité du filtre, pas sa justesse.** Un filtre parfaitement inutile mais énergique gagne plus qu'un filtre juste mais prudent. Il n'existe aucun taux de rejet auquel un filtre aveugle perde.

**Et le gain est indiscernable d'un gain réel dans le chiffre final.** Rien dans une AUC de 0,838 ne dit d'où viennent les 0,040 qui la séparent de 0,798.

### Le second constat : sur DUD-E, un filtre de propriétés ne peut pas enrichir

DUD-E **apparie** ses leurres aux actifs sur masse, logP, liaisons rotables, donneurs, accepteurs et charge. C'est sa définition même. Sur le sous-échantillon d'`esr1` :

| | actifs | leurres |
|---|---|---|
| atomes | 55,77 (σ 14,46) | 50,01 (σ 14,57) |
| liaisons rotables | 6,44 (σ 3,14) | 5,21 (σ 2,71) |

L'appariement est imparfait, et **il penche du côté qui aggrave les choses** : les actifs sont un peu plus gros et plus flexibles. Un filtre de taille ou de flexibilité rejetterait donc préférentiellement les **actifs**, et déprimerait l'AUC.

Dans l'autre sens, tout filtre de propriétés qui *enrichirait* signalerait un **défaut de l'appariement de DUD-E**, non une qualité du pipeline — et c'est précisément ce que la ligne de base « propriétés seules » et la `condition_lecture_proprietes` du gel sont faites de détecter.

### Le régime retenu : C

Trois régimes étaient possibles. **Décision de l'utilisateur : le régime C.**

| régime | description | pourquoi écarté ou retenu |
|---|---|---|
| A | filtre appliqué, rejets au pire rang | conforme à la lettre du gel, **inacceptable** : c'est la pompe ci-dessus |
| B | filtre appliqué, rejets exclus du calcul | supprime la pompe mais rompt `effectifs_bruts` et la comparabilité avec DOCK 3.6, qui a tout criblé ; demanderait une modification du gel |
| **C** | **le filtre existe dans l'outil et n'est pas appliqué à l'évaluation** | **retenu** |

Le motif n'est pas la prudence. **L'objet déclaré du projet est l'outil, pas un candidat.** Un filtre amont sert un criblage prospectif, où l'on cherche à ne pas amarrer un million de molécules inutiles. Sur un jeu d'étalonnage dont les leurres sont appariés, il n'a **rien de légitime à retirer**, et tout ce qu'il retirerait gonflerait le chiffre qu'on prétend juger.

### Ce que l'étape 3 fera, et ce qu'elle refusera

**Deux critères seulement**, tous deux sans paramètre réglable :

| critère | nature | pourquoi il est admissible |
|---|---|---|
| la molécule tient-elle dans la boîte | géométrique | un conformère de diamètre supérieur à la diagonale de la boîte ne peut y être placé dans **aucune** orientation. Le rejet est indiscutable et ne dépend d'aucun seuil choisi |
| type d'atome sans paramètres Vina | technique | serait un échec d'amarrage de toute façon ; le filtre le nomme plus tôt |

Les critères de propriétés et les filtres chimiques (PAINS, groupes réactifs) sont **écartés**, et le second l'est pour une raison qui ne se devine pas : il retirerait les warheads électrophiles, donc **la moitié des actifs de `casp3`** (51,8 %, comptage du 2026-09-27).

**L'artefact se calcule à chaque passage**, sous le nom `auc_artefactuelle_si_regime_a`, avec en clair au manifeste qu'il ne s'agit d'aucune mesure de performance. Le nom est délibérément lourd : un chiffre flatteur mal étiqueté finit par être cité.

**Le refus est par défaut, non sur renvoi.** Appliquer le filtre à l'amarrage est refusé par le code, sans clé de configuration qui puisse le lever. La différence compte : une décision au journal peut se prendre à la légère, un refus par défaut oblige à écrire pourquoi on l'écarte — et ici à toucher au code, au gel et au journal ensemble.

---

## 2026-09-30 — Correction d'une inférence inversée, et l'argument plus fort contre le régime A

### 1. L'inférence à corriger

Il avait été inféré du couple « +0,0403 à g = 0, +0,0034 à g = 5 % » qu'un filtre **réellement discriminant** produit un gain modeste et un filtre **aveugle** un gros gain, la métrique récompensant alors l'inverse de ce qu'on cherche.

**L'inférence est inversée.** `g` = 0 — le filtre ne rejette **aucun** actif — est le cas **le plus** discriminant, non le plus aveugle. Table complète, à A = 0,798 :

| | g = 0 % | g = 5 % | g = 10 % | g = 20 % |
|---|---|---|---|---|
| f = 10 % | **+0,0202** | −0,0183 | −0,0567 | −0,1335 |
| f = 20 % | **+0,0403** | +0,0034 | −0,0335 | −0,1074 |
| f = 50 % | **+0,1008** | +0,0684 | +0,0359 | −0,0290 |

Un filtre aveugle au sens strict rejette les deux classes au même taux, `f` = `g`, et il **perd** :

| f = g | gain |
|---|---|
| 10 % | **−0,0567** |
| 20 % | **−0,1074** |
| 50 % | **−0,2238** |

**La métrique récompense donc la discrimination et punit l'aveuglement.** C'est le sens rassurant, et il faut le constater avant de chercher plus loin.

### 2. L'argument plus fort, et il est ailleurs

Mesuré sur les scores réels d'`esr1`, en faisant varier **quels** leurres le filtre rejette, à taux constant de 20 % :

| leurres rejetés | AUC | gain |
|---|---|---|
| **ceux aux meilleurs scores** | 0,9083 | **+0,1100** |
| au hasard | 0,8382 | +0,0398 |
| ceux aux pires scores | 0,8019 | **+0,0036** |

**Le gain est concentré là où l'amarrage échoue.** Un leurre que Vina score bien est un faux positif : il ne contribue presque rien à l'AUC, et le filtrer lui fait contribuer 1,00. Un leurre que Vina score déjà mal contribuait déjà presque 1,00, et le filtrer ne rapporte rien — +0,0036, trente fois moins.

**Le régime A crédite donc le filtre exactement des erreurs de l'amarrage.** Plus le docking est mauvais sur une molécule, plus il est rentable de ne pas la docker. Un pipeline dont l'amarrage se dégraderait verrait le rendement de son filtre augmenter — la métrique compenserait la dégradation au lieu de la montrer.

Le mécanisme profond : **le pire rang confond deux affirmations différentes.** « Cette molécule n'est pas un ligand plausible » est ce qu'un filtre peut soutenir. « Cette molécule s'amarre plus mal que tous les actifs » est ce qu'il ne peut pas. Le régime A tire la seconde de la première.

C'est un argument plus fort que la pompe arithmétique, parce qu'il ne dépend d'aucun taux de rejet : même un filtre parfaitement justifié, appliqué à un taux modeste, serait crédité pour ce que l'amarrage n'a pas su faire.

### 3. L'erreur sur `CG`, et ce qui compte dedans

**L'erreur elle-même est mineure.** La liste déclarée des types AutoDock omettait `CG`, le carbone de fermeture d'un macrocycle produit par Meeko — un **vrai** carbone, que Vina paramètre, à distinguer des pseudo-atomes `G0` à `G9` que le critère ignorait correctement. La distinction était écrite dans `src/criblage/cible/pdbqt.py` depuis le 2026-09-27 et a été omise ici. Corrigée en un passage.

**Ce qui compte est que la réfutation dormait déjà sur le disque.** Le premier passage a rejeté 56 molécules du sous-échantillon d'`esr1`, dont 29 actifs, en déclarant leur type non paramétré par Vina. **Ces 56 molécules s'étaient toutes amarrées sans échec**, parmi les 7 650 amarrages du §8 achevés le matin même. Le filtre affirmait contre une mesure acquise, sans la consulter.

Effet chiffré de l'erreur, pour mémoire : le taux de rejet était de 7,59 % chez les actifs contre 2,35 % chez les leurres — le filtre rejetait **préférentiellement les actifs**, parce que ce sont eux qui portent les macrocycles. Sous un régime A, il aurait **déprimé** l'AUC de 0,055.

### 4. Le principe qui en découle, et qui dépasse ce cas

**Un contrôle qui peut être réfuté par les mesures déjà au dépôt doit l'être automatiquement, non sur relecture.**

`03_filtrer.py` refuse désormais en code CONFORMITE tout rejet contredit par un amarrage réussi, parce que l'erreur est alors dans la **déclaration** et non dans la molécule. Le filtre devient falsifiable par ce que le dépôt contient déjà.

C'est la différence entre **un dépôt qui conserve des mesures et un dépôt qui s'en sert.** Les 7 650 amarrages étaient là, avec leur provenance et leurs empreintes ; rien ne les confrontait à quoi que ce soit. Une mesure qu'aucun contrôle n'interroge n'est qu'une archive.

La règle vaut au-delà du filtrage. Partout où une déclaration affirme quelque chose que le dépôt peut démentir — un type non supporté, un effectif annoncé, une empreinte attendue, une composition déclarée — la confrontation doit être dans le code.

### 5. Quatrième contrôle fautif, et le premier qui l'a été en silence

L'entrée du 2026-09-29 dénombrait trois contrôles qui s'étaient trompés, et concluait que **le sens d'erreur était le bon** : un contrôle trop strict refuse à tort, ce qui se voit, coûte une correction, et l'on repart.

**`CG` est le quatrième, et il qualifie cette conclusion.** Les trois premiers ont refusé bruyamment : le script s'arrêtait, en code non nul, avec son motif. Celui-ci a refusé **en silence** — le passage a conclu en code 0, écrit son manifeste, et rendu un artefact de −0,055 qui n'avait l'air de rien d'anormal. Le régime C absorbe les rejets du filtre dans une **mesure** au lieu d'un blocage : un rejet fautif n'y arrête donc rien.

Il n'a été trouvé qu'en regardant les taux de rejet par classe, c'est-à-dire en lisant un chiffre que rien n'obligeait à lire.

**Le sens d'erreur favorable n'est donc pas une propriété des contrôles, c'est une propriété de leur place dans le pipeline.** Un contrôle dont l'échec bloque se voit ; un contrôle dont l'échec n'alimente qu'un chiffre ne se voit que si quelqu'un lit le chiffre. La confiance accordée le 2026-09-29 valait pour les premiers, pas pour les seconds.

---

## 2026-09-30 — Comptage des motifs reproduit par le dépôt, et ce que les trois cibles montrent

La réserve de méthode du 2026-09-27 est levée : `scripts/compter_motifs.py` et `config/comptage_motifs.json` reproduisent le comptage avec empreintes et provenance. **Les deux jeux de patrons sont versionnés et comptés**, non le seul retenu.

### Le comptage de `casp3` est reproduit à la décimale

| | bac à sable, 2026-09-27 | dépôt, 2026-09-30 |
|---|---|---|
| warhead, actifs | 51,8 % | **51,76 %** |
| warhead, leurres | 7,9 % | **7,93 %** |
| enrichissement | 6,5× | **6,523×** |
| warhead + acide, actifs | 17,1 % | **17,09 %** |
| warhead + acide, leurres | 0,9 % | **0,87 %** |
| enrichissement | 19,7× | **19,657×** |

### Ce que les deux autres cibles établissent, et qui manquait

Le comptage du 2026-09-27 ne portait que sur `casp3`. Il n'avait donc **aucun point de comparaison** : rien ne disait si l'enrichissement mesuré était propre à cette cible ou un artefact des patrons choisis.

Enrichissement en warhead, jeu resserré :

| cible | actifs | leurres | enrichissement |
|---|---|---|---|
| **casp3** | 51,76 % | 7,93 % | **6,523×** |
| aces | 1,54 % | 3,61 % | **0,428×** |
| esr1 | 0,26 % | 2,63 % | **0,099×** |

**Sur `aces` et `esr1`, les actifs sont APPAUVRIS en warheads**, d'un facteur 2,3 et 10. Le jeu de patrons ne fabrique donc pas le signal : s'il était trop large, il enrichirait partout. Il n'enrichit que là où la chimie le prédit — `casp3` est une protéase à cystéine, `aces` une hydrolase à sérine, `esr1` un récepteur nucléaire.

**C'est ce qui rend le chiffre portable au §12**, et ce qui manquait le 2026-09-27. Une mesure sur une cible seule ne se distingue pas d'un artefact de méthode ; la même mesure sur trois cibles dont deux servent de témoins négatifs, si.

### La dépendance à la définition, mesurée sur les trois cibles

Enrichissement en warhead selon le jeu de patrons :

| cible | resserrés | larges |
|---|---|---|
| casp3 | **6,523×** | 1,602× |
| aces | 0,428× | 0,951× |
| esr1 | 0,099× | 0,806× |

Le jeu large ramène les trois cibles autour de 1 : il ne discrimine rien, sur aucune cible. Cela confirme ce qui n'était qu'une présomption le 2026-09-27 — une cétone à groupe partant générique attrape amides et esters, une énone conjuguée attrape chromones et quinones, et ces motifs sont partout.

**Les deux jeux restent versionnés.** Ne garder que le retenu masquerait la dépendance au lieu de la rendre mesurable, et c'est cette dépendance qui interdisait au chiffre d'entrer au protocole.

### Ce que le comptage n'établit toujours pas

Une présence de sous-structure est un **indice** de mécanisme covalent, non une démonstration. Le comptage ne dit rien du mécanisme réel d'une molécule donnée.

Il porte de plus sur les **effectifs bruts** des fichiers distribués, sans agrégation par parente : il ne partage donc pas le dénominateur des métriques du verdict et ne s'y compare pas directement.

### État de la question du §12

Le chiffre est désormais reproductible, versionné, empreint, et étayé par deux témoins négatifs. **La décision de le porter au §12 du protocole gelé reste entière et appartient à l'utilisateur** : elle modifierait un protocole gelé, ce que ni le script ni la présente entrée ne font.

---

## 2026-09-30 — Modification du protocole gelé : §12 point 10, la covalence des actifs de `casp3`

**Décision de l'utilisateur.** Première modification du protocole depuis son gel du 2026-09-25.

### Nature de la modification, et ce qu'elle n'est pas

**Modification du protocole, non d'un paramètre.** Le §10.4 ne s'applique donc pas : aucun paramètre des étapes 1 à 6 n'est touché, aucun réglage n'est rouvert, et rien de ce qui a été mesuré ne change de valeur. La modification **ajoute une limite reconnue** au §12 ; elle ne modifie ni une métrique, ni un seuil, ni une règle de décision.

Le gel opérationnel `07_validation.gel.json` est **inchangé** : sa version reste 0.9.0 et son empreinte `3b8f94a989d9f1a5…` est identique avant et après. Seul le document change.

### Empreintes, comme le §0.4 l'exige

| | |
|---|---|
| Version du document, avant | 0.12.0 |
| Version du document, après | **0.13.0** |
| SHA-256 de `07_validation.md`, avant | `6c2cc69a338f5d05feb07a544095e43704af89bec710228ba6f5e6cdb6c26e66` |
| SHA-256 de `07_validation.md`, après | **`f0d299637c34234c63d9f76826b582d389df12f8b17e1dfd87aef73dd525241f`** |
| SHA-256 du gel, avant et après | `3b8f94a989d9f1a55cbf101baefa2ae8dd02814aee3b9c09a7655b8e72ad8ca2` |

`protocoles/07_validation.sha256` est mis à jour **dans le même commit**, comme le §0.4 le prescrit.

### Ce que la limite dit

Les actifs de `casp3` sont enrichis d'un facteur **6,52** en motifs électrophiles propres aux protéases à cystéine — 51,76 % contre 7,93 % chez les leurres — et la signature complète, électrophile plus acide mimant l'aspartate P1, d'un facteur **19,66**. Le ligand co-cristallisé de 2CNK est lui-même lié de façon covalente à CYS163, à **1,816 Å**. Une méthode non covalente interroge donc sur cette cible des molécules dont une part de l'affinité repose sur une liaison chimique qu'elle ne modélise pas.

**La mesure est spécifique de la cible et non un artefact des patrons** : les deux autres cibles, comptées avec les mêmes patrons, montrent un appauvrissement des actifs — enrichissement 0,428 sur `aces`, 0,099 sur `esr1`. C'est ce point qui rendait le chiffre portable au protocole, et il manquait le 2026-09-27.

### Ce que la limite n'implique pas, et c'est l'erreur corrigée

**Elle ne désavantage pas le pipeline face à la référence.** DOCK 3.6 a mesuré 0,7194 en amarrage non covalent sur exactement cette population : le handicap pèse identiquement des deux côtés, et la référence reste opposable au sens du §2.

C'était l'erreur du 2026-09-27, retirée par l'utilisateur le jour même. Elle est inscrite dans le protocole sous cette forme corrigée, de sorte que la lecture erronée ne puisse pas se reformer.

### Ce qu'elle implique

Un **plafond absolu** sur ce qu'une méthode non covalente peut atteindre ici, indépendant de la qualité du pipeline. Et un **risque accru que l'enrichissement vienne du tri physicochimique** plutôt que du mode de liaison : 42,71 % d'acides carboxyliques chez les actifs contre 15,42 % chez les leurres, quand la poche S1 reconnaît un aspartate — un classement par charge suffirait à enrichir sans qu'aucune pose soit juste.

Le protocole instrumentait déjà ce risque par la ligne de base « propriétés seules » du §8 et la condition de lecture du §7. **Ce que la limite ajoute est la raison chimique de s'y attendre sur cette cible précise**, et non sur les deux autres.

### Ce qui reste ouvert

Une sous-structure électrophile est un indice de covalence, non une démonstration. La part exacte de l'affinité qui repose sur la liaison covalente n'est pas mesurée, et le protocole ne la mesure pas.

---

## 2026-09-30 — Point en attente : le §0.4 attend son code

Consigné comme point en attente, non comme décision.

### Ce que le §0.4 prescrit, et qui n'est exercé par rien

Le §0.4 du protocole dispose qu'à l'exécution, `scripts/07_valider.py` recalcule le SHA-256 du gel **et** celui du protocole lui-même, et sort en code retour non nul en cas d'écart avec les valeurs inscrites.

**`scripts/07_valider.py` n'existe pas.** La clause est donc, à ce jour, sans effet : les deux empreintes ne sont recalculées par aucun code.

La vérification du 2026-09-30 — mise à jour du document en 0.13.0 et de `protocoles/07_validation.sha256` — a été faite **à la main**, par `sha256sum -c`, qui passe. Le résultat est juste ; ce qui manque est le mécanisme.

### Pourquoi cela vaut d'être écrit plutôt que d'attendre l'étape 7

**Une empreinte que personne ne recalcule ne protège que par convention.** Elle documente un état ; elle n'empêche rien. Un protocole modifié sans que son empreinte le soit resterait aujourd'hui indétectable par l'outil, et ne se verrait qu'à la relecture — c'est-à-dire par le moyen que tout ce dispositif cherche à ne pas devoir employer.

C'est le même défaut que celui identifié le 2026-09-30 à propos du filtrage, sous une autre forme : une mesure qu'aucun contrôle n'interroge n'est qu'une archive. Ici, une empreinte qu'aucun code ne recalcule n'est qu'une déclaration.

### Ce qu'il faudra écrire, et où

Le §0.4 nomme `07_valider.py`, mais rien n'oblige à attendre l'étape 7 : **le contrôle ne dépend d'aucun résultat.** Il peut être porté dès maintenant dans `criblage.erreurs.verifier_accord_avec_le_gel`, que **toutes** les étapes appellent déjà au démarrage — ce qui le rendrait plus fort que ce que le §0.4 demande, puisqu'il s'exercerait à chaque passage de chaque étape et non au seul moment de la validation.

Deux réserves à peser avant de le faire, et c'est pourquoi ceci est un point en attente et non une décision :

1. le §0.4 attribue le contrôle à `07_valider.py`. L'exercer ailleurs et plus tôt fait **plus** que ce que le protocole prescrit, ce qui demande d'être écrit — un contrôle ajouté reste une modification du dispositif, même quand il le renforce ;
2. un tel contrôle rendrait **toute** étape inexécutable dès que le protocole est modifié sans mise à jour de son empreinte, y compris en cours de rédaction d'une modification légitime. Le remède devra le dire, sans quoi le premier réflexe sera de le désactiver — et un contrôle qu'on désactive ne protège plus rien.

---

## 2026-09-30 — Critère d'admissibilité d'une fonction de rescoring, et ce qu'il coûte

**Décision de l'utilisateur : consensus Vina et Vinardo. RF-Score et NNScore écartés.**

### Le critère, formulé pour servir au-delà de ce cas

> **Une fonction de rescoring est admissible ici si sa capacité de mémorisation est nulle ou négligeable — et non selon qu'elle a vu ou non nos cibles.**

L'exposition aux données ne peut pas être le critère, parce qu'elle ne discrimine rien : **Vina lui-même a été entraîné sur PDBbind 2007**, Vinardo sur des jeux curés par ses auteurs, et DOCK 3.6 — la référence — a aussi des paramètres ajustés. Si la présence de nos cibles dans un jeu d'entraînement disqualifiait, elle disqualifierait Vina, donc le pipeline entier, donc la référence à laquelle on le compare.

Le test opératoire est la **capacité** :

| fonction | nature | capacité de mémoriser |
|---|---|---|
| Vina, Vinardo | cinq à six termes, poids globaux | **nulle** — aucun degré de liberté propre à une cible |
| RF-Score | forêt aléatoire sur ~36 comptages de paires d'atomes, 1 105 complexes | **réelle** — peut associer une signature de famille à une affinité |
| NNScore 2.0 | ensemble de 20 réseaux choisis parmi 1 000 | **réelle** |

Six poids globaux n'ont **nulle part où ranger** une cible particulière. Une forêt sur des comptages de paires d'atomes, si.

### Les deux motifs de l'exclusion, le second étant le principal

**Motif principal — la question posée change.** Même **sans aucune fuite**, opposer un modèle appris de haute capacité à une référence physique modifie ce que la comparaison mesure. Un gain dirait qu'*un modèle appris ajouté en aval* bat DOCK 3.6 ; il ne dirait pas que *notre amarrage* le bat. **Le §1 pose la seconde question, pas la première.**

**Motif second — la fuite ne peut pas être exclue.** Pour NNScore 2.0, aucune liste d'entraînement n'est publiée : la question est **intranchable**. Pour RF-Score elle est tranchable en principe — PDBbind 2007 refined set moins core set, N = 1 105, liste `INDEX_refined_data.2007` — mais au prix d'une inscription externe, d'un téléchargement hors des sources déclarées à l'étape 0, d'un appariement code PDB vers protéine, et d'une quantification de parenté au niveau de la séquence, le refined set étant groupé par similarité. Coûteuse et incomplète.

S'y ajoute un fait à verser au dossier : la validation publiée de NNScore 2.0 s'est faite **sur DUD**, qui compte l'acétylcholinestérase et le récepteur des œstrogènes α parmi ses 40 cibles, dont DUD-E reprend 38. `aces` et `esr1` sont des cibles héritées de DUD.

### Ce que le critère écarte au-delà de ce cas, et c'est délibéré

**Ce critère écarte toute fonction apprise future, quelle que soit sa performance annoncée.** Les réseaux convolutifs sur grilles, les modèles de graphes, les fonctions entraînées sur PDBbind 2020 ou postérieur : tous ont une capacité de mémorisation réelle, et tous tomberaient sous le motif principal, qui ne dépend d'aucune fuite.

**C'est voulu, et il faut l'écrire pour qu'on ne le prenne pas pour un retard.** Le projet ne cherche pas la meilleure AUC atteignable ; il cherche à savoir si un pipeline d'amarrage physique, entièrement vérifiable, franchit une barre publiée. Adjoindre un modèle appris répondrait à une autre question, et une meilleure AUC obtenue ainsi ne serait pas une réponse à celle-ci.

Un projet qui voudrait la meilleure AUC devrait retenir le critère inverse. Le nôtre a pour objet l'outil et son opposabilité, non la performance.

### La limite que cela crée, et qui en est bien une

**Le consensus se limite à deux fonctions corrélées entre elles.** Vinardo est dérivée de Vina : mêmes termes fonctionnels, rayons atomiques et poids réajustés. Leur accord n'apporte donc qu'une information limitée, et **le pouvoir de discrimination du consensus sera modeste**.

Un consensus plus riche existait — fonctions physiques et fonctions apprises, décorrélées, dont la littérature rapporte des gains réels. **Il a été écarté pour une raison de méthode, non de performance.**

C'est écrit ici parce qu'un lecteur doit le trouver plutôt que le déduire d'une absence. Un consensus à deux fonctions voisines pourrait passer pour un manque d'ambition ou d'information ; c'est un choix, et son prix est connu d'avance.

**Conséquence pour la lecture du verdict.** Si le consensus des étapes 5 et 6 n'améliore pas ou peu le score Vina brut — ligne de base obligatoire du §8 — cela ne montrera pas que le rescoring est sans valeur en général, mais que **deux fonctions voisines ne se corrigent guère l'une l'autre**. La distinction devra figurer au verdict.

---

## 2026-09-30 — Deux corrections de mon fait : un coût annoncé sans mesure, et une conclusion tirée d'un affichage insuffisant

### 1. Le coût du rescoring, corrigé

**Ce que j'avais écrit**, en présentant les options du rescoring : « rescorer 9 poses × 58 670 molécules par `--score_only` coûte des minutes, pas des jours » et « le rescoring est donc presque gratuit ». **Affirmé sans mesure.**

**Ce que la mesure donne :**

| voie | par pose et par fonction | jeux complets, 1 056 060 scores |
|---|---|---|
| ligne de commande | ~970 ms | **≈ 293 cœur-h** |
| **API Python** | ~290 ms | **≈ 85 cœur-h** |

Par la voie retenue, l'API Python, cela fait **≈ 6,1 h de mur sur 14 travailleurs**, soit **5 % du coût de l'amarrage** (1 672 cœur-h). Sur le sous-échantillon d'`esr1`, ≈ 2,2 cœur-h, quelques minutes.

**Ce n'est donc ni gratuit ni bloquant, et ma formulation était trois ordres de grandeur trop optimiste.** Le coût en ligne de commande est presque entièrement du démarrage de processus — 9,7 s utilisateur contre 7,7 s système sur 18 appels — ce que l'API supprime en chargeant le récepteur une fois par cible.

La voie retenue passe par des **cartes de grille**, là où `--score_only` calcule directement. Un contrôle de concordance entre les deux voies est donc **bloquant**, avec seuil déclaré : au-delà de quelques millièmes de kcal/mol, les deux voies ne calculent pas la même chose, et il n'y a rien à sauver en continuant. Même raisonnement que pour `incoherence_de_signe`.

### 2. « Vinardo ne distingue pas les poses » — conclusion fausse, tirée de deux nombres

**Ce que j'avais écrit** : que Vinardo « ne distingue même pas les poses entre elles », et qu'un rescoring sans discrimination de pose se réduirait à un score par molécule.

**L'inférence était fautive.** J'avais imprimé deux nombres — « pose 1 = −6,693 » et « minimum sur 9 = −6,693 » — et j'en avais conclu que les neuf valeurs étaient égales. Or **le minimum égale la pose 1 dès que la pose 1 est la meilleure**, ce qui n'a rien de remarquable. Il fallait neuf nombres ; j'en avais deux et j'ai comblé le manque par une inférence.

**Les neuf valeurs, mesurées :**

| pose | vina | vinardo |
|---|---|---|
| 1 | −8,383 | **−6,693** |
| 2 | −8,333 | −6,603 |
| 3 | −8,249 | −6,669 |
| 4 | −8,158 | −6,358 |
| 5 | −7,950 | −5,866 |
| **6** | **−8,430** | −5,452 |
| 7 | −7,895 | −4,865 |
| 8 | −7,547 | −4,749 |
| 9 | −7,580 | −4,965 |

| | étendue | valeurs distinctes | meilleure pose |
|---|---|---|---|
| vina | 0,883 | 9/9 | **6** |
| vinardo | **1,944** | 9/9 | **1** |

**Vinardo discrimine deux fois plus que Vina**, et les deux fonctions **ne s'accordent pas sur la meilleure pose**. Les ordres complets diffèrent : `[6,1,2,3,4,5,7,9,8]` contre `[1,3,2,4,5,6,9,7,8]`.

### Ce que cette erreur a coûté, et en quoi elle diffère des quatre précédentes

C'est le **cinquième défaut de mon fait** depuis le 2026-09-27. Les quatre premiers étaient des contrôles mal placés ou mal définis, et coûtaient du temps.

**Celui-ci est le premier à avoir produit une instruction de l'utilisateur plutôt qu'un simple retard.** Sur la foi de ma conclusion, une troisième voie a été conçue — minimiser localement avec Vinardo, conserver deux géométries et deux scores, le consensus portant sur les rangs par molécule. Cette conception était juste dans son raisonnement et **résolvait un problème inexistant**.

La leçon n'est pas « vérifier davantage » mais plus précise : **une conclusion sur une distribution ne se tire pas de deux de ses statistiques.** Le minimum et une valeur particulière ne disent rien de la dispersion, et c'est exactement la dispersion que j'affirmais nulle.

### 3. `score_only` retenu, et le motif décisif

**Décision de l'utilisateur : `score_only` seul.**

Le motif retenu n'est pas le coût mais l'interprétabilité : **la géométrie évaluée est celle que l'amarrage a produite**, donc le désaccord entre Vina et Vinardo est un désaccord de **score sur une même pose**, non un désaccord de géométrie. Le consensus porte alors sur quelque chose de commun.

`local_only` donnerait à chaque fonction sa pose optimale — ce qu'un consensus de rangs suppose en principe — mais au prix que ce qui est consensé ne soit plus la même géométrie selon la fonction.

### 4. Une mesure posée et écartée, avec son motif

La question « que la minimisation locale apporterait-elle à Vinardo ? » a été **posée et écartée**, non laissée en suspens.

Motif : ce serait un paramètre de plus à régler sur `esr1`, donc un réglage supplémentaire au sens du §12.5, pour un gain qui n'est plus motivé par rien — Vinardo discrimine déjà mieux **en étant pénalisée** par des poses optimisées pour Vina.

Et le motif de forme, qui vaut au-delà de ce cas : **une mesure qu'on fait « pour voir » devient un choix à justifier dès qu'on en connaît le résultat.** Mesurer ce que la minimisation apporte obligerait à expliquer pourquoi on ne la retient pas si elle apporte quelque chose — c'est-à-dire à décider au vu d'un chiffre une question qu'on avait tranchée sur un principe.

### 5. Ce qui reste à mesurer, et qui décide de l'intérêt de l'étape 6

**Que les deux fonctions classent les poses différemment ne garantit pas qu'elles classeront les molécules différemment.** C'est le second qui importe pour l'AUC, et c'est lui qui décide de ce qu'un consensus peut apporter.

À mesurer dès que l'étape 5 tournera sur le sous-échantillon : **corrélation des rangs par molécule entre Vina et Vinardo**, et **AUC de chacune séparément**.

Si les deux classements sont quasi identiques, l'étape 6 n'aura pas grand-chose à consenser — et il faudra **l'écrire avant de la concevoir**, non après. C'est la même discipline que pour le régime du filtrage : le constat commande la conception.

---

## 2026-10-04 — Étape 5 : six constats, dont l'étape 6 sans objet démontré

Entrée écrite au moment où les constats sont faits, et non plus tard : une
entrée qui attend s'écrit de moins en moins bien.

### 1. La boîte du manifeste décrit l'espace de recherche, non l'enveloppe des poses

**Correction de lecture des manifestes déjà produits. Les trois cibles sont
concernées.**

Mesuré sur le sous-échantillon d'`esr1`, 13 262 poses : **286 poses, soit
2,157 %, ont au moins un atome hors des limites de la boîte déclarée**, avec un
dépassement allant jusqu'à **1,112 Å**. Vina contraint la recherche et pénalise
les débordements ; **il ne les interdit pas.**

Rien ne le disait. Les manifestes de l'étape 1 portent `dimensions`, `centre` et
`marge_effective_minimale` sans préciser que ces grandeurs décrivent l'espace où
l'on cherche, non le volume où les résultats se trouvent.

**Conséquence de lecture, pour les trois cibles** : `marge_effective_minimale`
— 5,305 Å sur `aces`, 5,474 sur `esr1`, 5,816 sur `casp3` à m = 6,5 — se lit en
sachant que des atomes peuvent sortir d'environ 1 Å au-delà. Ces marges restent
confortables ; ce qui change est leur statut, qui n'est pas une garantie de
contenance.

Deux corrections portées au code : `verifier_ligand_contenu` dit désormais qu'il
porte sur **la pose cristalline et sur elle seule**, et le manifeste gagne un
champ `portee_des_marges` qui porte la réserve au plus près des chiffres. **Le
contrôle est inchangé** — il reste juste, puisqu'il n'a jamais rien promis sur
les poses amarrées ; c'est son intitulé qui promettait plus qu'il ne tenait.

### 2. Les trois formes d'un compteur fautif, par gravité croissante

Trois défauts de la même famille en une journée, et ils ne se corrigent pas de
la même façon.

**Compter trop peu.** Vingt actifs triés par nom pour estimer un coût ; une
molécule pour valider une voie de calcul. Se corrige en agrandissant
l'échantillon.

**Compter la mauvaise chose.** Pour estimer le taux de poses problématiques,
j'ai compté *les refus de la grille* — qui dépendent d'une tolérance interne à
Vina, non documentée — au lieu de compter *les poses hors boîte*, qui est le
fait géométrique. Résultat : 0,04 % au lieu de 2,157 %, cinquante fois moins.
**Un compteur qui compte la mauvaise chose reste faux à n'importe quelle
taille**, et c'est plus dangereux que le premier cas, puisque la faute résiste à
l'augmentation de l'échantillon.

**Compter la bonne chose sur la mauvaise population.** La plus grave. Le taux de
poses écartées s'est trouvé sommé sur 726 poses au lieu de 27 540, parce que la
reprise avait accepté des relevés d'un ancien schéma dépourvus du champ : la
somme ne portait donc que sur les molécules **restées à faire**, c'est-à-dire
celles qui avaient fait échouer le passage précédent, donc **les plus riches en
poses hors boîte**. Le taux obtenu, 5,234 %, aurait déclenché l'alerte à 5 %.

Ni une meilleure définition ni un échantillon plus grand ne l'auraient corrigé.
**Seule une question qu'on ne pense pas à poser l'aurait fait : sur quoi ce
compte porte-t-il ?** Et le pire y est structurel — **une population sélectionnée
par un échec antérieur est biaisée dans le sens exact du phénomène qu'on
mesure**, jamais dans l'autre.

**Règle qui en découle, et qui généralise celle du dimensionnement :** un essai
de validation se dimensionne par le mode de défaillance cherché, et un compte se
vérifie sur un dénominateur établi indépendamment. Un essai qui ne peut pas
échouer ne valide rien ; un seuil ne protège rien s'il s'applique à une
population non vérifiée.

### 3. Le défaut de reprise, et sa correction

**La reprise validait la présence d'une clé, non la forme d'un relevé.** Or la
forme change dès qu'une décision change — ce qui est arrivé trois fois sur le
seul module de rescoring en une journée.

Correction : **le schéma des relevés est versionné, et la reprise l'exige à
l'identique.** Un relevé d'un autre schéma est traité comme absent et refait, ce
qui coûte un recalcul et garantit qu'un manifeste ne porte qu'une définition.

Vérifié sur les autres étapes :

| étape | reprise | état |
|---|---|---|
| 2 | aucune reprise par molécule, tout est régénéré | sans objet |
| 3 | aucune reprise | sans objet |
| 4 | même défaut | **corrigé** |
| 5 | défaut constaté | **corrigé** |

S'ajoute le contrôle que le cas révélait manquant : **le dénominateur des poses
est compté indépendamment**, en lisant les balises `MODEL` des fichiers d'amarrage
sans toucher aux relevés de rescoring, et le script refuse si les deux comptes
diffèrent. Avec lui, l'incident aurait été refusé immédiatement, sans dépendre
du `KeyError` survenu par chance deux lignes plus loin.

### 4. L'équivalence des relevés historiques, établie sur pièce

Exiger le nouveau schéma à l'étape 4 aurait invalidé **16 830 amarrages** déjà
faits — 7 650 du §8, 9 180 du balayage — soit environ 185 cœur-heures. La forme
sans champ `schema` a donc été déclarée équivalente à la version 1.

Cette équivalence était **affirmée et non vérifiée**. Elle l'est désormais : la
molécule `100045` a été réamarrée sous la version 1, à graine, boîte et nombre de
fils égaux, et comparée au relevé historique.

| | |
|---|---|
`affinite_kcal_mol`, `score_classement`, `conclu`, identité | **identiques** |
`duree_secondes` | ignoré, temps de mur non déterministe |
`schema` | absent → `criblage/resultat-amarrage/1` |
**Fichier de poses** | **`495fedf5c1124f1e…` des deux côtés, octet pour octet** |

Une minute de calcul contre 185 cœur-heures de refonte, et une affirmation qui
portait 16 830 relevés devient un constat.

**Bénéfice incident** : cela établit un déterminisme que nous n'avions pas
vérifié — à deux jours d'intervalle et **après modification du code
d'amarrage**, le fichier de poses est bit à bit le même. Les changements apportés
depuis n'ont touché à rien de ce qui produit un score.

### 5. Le rescoring, mesuré

1 530 molécules, 26 524 poses-fonctions, mode `score_only`, Vina et Vinardo.

| contrôle | résultat |
|---|---|
Dénominateur | 26 524 relevées = 26 524 attendues, comptées indépendamment |
Poses hors boîte écartées | 570 / 26 524 = **2,149 %**, sous l'alerte de 5 % |
Dépassement maximal | 1,112 Å |
**Molécules sans pose scorable** | **0**, pour un seuil bloquant de 0 |
Concordance grille/directe | 384 poses dont les 12 de plus faible marge, **écart maximal exactement 0,0** |

Le 2,149 % confirme la mesure géométrique indépendante — 2,157 % — et dément le
5,234 % du passage fautif.

Les poses hors boîte sont **écartées et comptées**, non portées au rang le plus
mauvais : une pose hors boîte n'est pas une observation manquante mais une pose
que Vina a produite et ne sait pas relire. Lui donner le pire rang lui
attribuerait un statut — évaluée, jugée mauvaise — qu'elle n'a pas.

Le critère d'exclusion est **géométrique et déclaré**, non « ce que la grille
refuse ». Ce choix fait qu'un changement futur de la tolérance interne de Vina
**échouera bruyamment** au lieu de replier en silence. Vérification dimensionnée
pour chercher un contre-exemple : la grille accepte les **200 poses intérieures
de plus faible marge** du jeu, jusqu'à 0,0020 Å d'une face, sans un refus.
Établi pour ce jeu, cette boîte et Vina 1.2.7 ; non établi en général.

### 6. L'ÉTAPE 6 N'A PAS D'OBJET DÉMONTRÉ

**Consigné avant toute conception de l'étape, et non après.** C'est la seule
chose qui empêchera plus tard de chercher la variante de consensus qui sauve le
résultat.

| | AUC |
|---|---|
vina | 0,798696 |
vinardo | 0,786087 |
consensus, moyenne des rangs | 0,803317 |
consensus, scores centrés-réduits | 0,802597 |

Les deux fonctions classent bien les molécules **différemment** : Spearman
0,836, Kendall 0,650, et elles ne retiennent la même pose que dans **46,9 %** des
cas. La divergence est donc réelle — mais elle est nécessaire, non suffisante.

**Bootstrap apparié, 2 000 réplicats, mêmes parentes :**

| différence | observée | IC 95 % | |
|---|---|---|---|
| consensus (rangs) − vina | +0,00462 | [−0,00512, +0,01407] | **contient 0** |
| consensus (centrés) − vina | +0,00390 | [−0,00593, +0,01343] | **contient 0** |
| vinardo − vina | −0,01261 | [−0,03100, +0,00520] | **contient 0** |
| entre les deux variantes | +0,00072 | [−0,00060, +0,00211] | **contient 0** |

**Aucune des quatre différences n'est distinguable de zéro.** Ni le gain du
consensus, ni l'infériorité de Vinardo, ni le choix de variante.

L'infériorité de Vinardo n'étant pas établie, la lecture est la plus simple des
deux possibles : **le consensus combine deux fonctions de valeur non
distinguable, et leur combinaison n'apporte rien de mesurable.** Il n'y a pas
lieu d'invoquer une complémentarité qui compenserait une infériorité, puisque
ni l'une ni l'autre n'est démontrée.

Et le choix de variante n'est pas soutenu par la mesure — **exactement comme le
plateau de `m`** : 0,00072 d'écart pour un IC de ±0,0014.

#### Ce que ce constat NE dit PAS

**Il ne dit pas que le consensus est inutile en général.** Il dit qu'il
n'apporte rien de distinguable **sur ce sous-échantillon de 1 532 parentes à
3:1**, où la demi-largeur d'IC vaut 0,0257.

Sur un jeu plus grand, l'incertitude serait plus faible, et un gain de +0,0046
pourrait y devenir distinguable. Le jeu complet d'`esr1` compte **21 068 états
pour 21 046 parentes à 54:1**, soit quatorze fois le sous-échantillon.

**Précision qui corrige une formulation de l'utilisateur** : mesurer le
consensus sur ce jeu plus grand **ne sortirait pas du §10.1**, `esr1` étant la
cible de développement — c'est précisément ce que le §10.1 autorise, et même ce
qu'il prescrit. Ce qui en sortirait serait de le mesurer sur `aces` ou `casp3`
pour décider.

Le coût de cette mesure est connu : **≈ 600 cœur-heures d'amarrage**, soit
environ 1,8 jour sur 14 travailleurs, plus le rescoring. C'est donc une décision
de budget, non de méthode — et elle reste ouverte.

#### Ce qui est donc acquis

Concevoir l'étape 6 aujourd'hui serait concevoir un dispositif dont **rien
n'établit l'utilité**. Si elle est conçue malgré tout, ce doit être en sachant
que le gain mesuré sur `esr1` à 3:1 est indistinguable de zéro, et que tout gain
ultérieur plus favorable aura été obtenu sur un jeu différent — ce qui devra
être écrit au verdict.

---

## 2026-10-04 — Déclaration d'avance : ce que la mesure du consensus sur le jeu complet d'`esr1` peut décider, et ce qu'elle ne peut pas

### 0. Pourquoi cette entrée précède le lancement

Le §9 de `REPRISE.md` établit qu'aucune des quatre différences mesurées sur le
sous-échantillon 3:1 d'`esr1` n'est distinguable de zéro, et que l'étape 6 n'a
donc pas d'objet démontré. La mesure sur le jeu complet — 21 068 états pour
21 046 parentes, quatorze fois plus — est légitime au titre du §10.1 du
protocole, qui nomme explicitement la « règle de consensus » parmi ce qui se
règle sur la cible de développement et sur elle seule.

Cette entrée est écrite et commise **avant** le lancement de l'amarrage. Son
objet est de rendre impossible, et non seulement interdite, la recherche
ultérieure de la variante de consensus qui sauve le résultat. Une règle de
décision écrite après la mesure n'est pas une règle de décision : c'est une
description du résultat obtenu.

### 1. Le dispositif de mesure, figé

| élément | valeur |
|---|---|
| jeu | `esr1`, **jeu complet**, 21 068 états / 21 046 parentes, 54:1 |
| unité d'agrégation | identifiant DUD-E de la parente (interprétation du 2026-09-28) |
| agrégation | `max` sur le **score de classement**, opposé de l'affinité |
| grandeur décisive | différence **appariée** consensus − vina, mêmes parentes |
| incertitude | bootstrap **apparié** sur les parentes, **10 000 réplicats**, IC 95 % percentile |
| graine | déclarée au lancement, consignée en provenance |

Dix mille réplicats et non les deux mille du §9 : la méthode d'incertitude du
gel (§6 du protocole) en prescrit dix mille, et une décision qui ferme une étape
du pipeline se prend avec la méthode du gel, non avec celle d'un diagnostic.

La comparaison est **appariée**, et cela n'est pas un détail de méthode. L'erreur
type marginale d'une AUC vaut ici 0,0145 ; opposer à cette erreur-là un écart
entre deux AUC calculées sur les mêmes molécules serait trop conservateur, et
conclurait à l'indistinguabilité par construction.

### 2. L'ensemble des variantes candidates est clos

Les variantes admissibles sont **exactement deux**, celles qui existent déjà et
dont les chiffres sont au §9 :

1. **moyenne des rangs** par molécule ;
2. **moyenne des scores centrés-réduits** par fonction.

**Aucune troisième variante ne pourra être ajoutée après la mesure.** Ni
pondération apprise, ni sélection de pose commune, ni combinaison à poids
réglés, ni troncature de rang. Cette clôture est la pièce maîtresse de la
déclaration : sans elle, les deux règles qui suivent se contourneraient en une
ligne de code, puisqu'il suffirait d'essayer jusqu'à trouver.

Si une variante nouvelle paraissait un jour justifiée, elle ne pourrait l'être
que par une entrée de journal antérieure à sa mesure, et son résultat porterait
`post_hoc: true` sans pouvoir valoir verdict de réussite (§10.5 du protocole).

### 3. La règle de décision, déclarée avant la mesure

> **L'étape 6 est RETENUE si et seulement si la borne inférieure de l'IC 95 % de
> la différence appariée consensus − vina dépasse 0,002626.**
>
> **Sinon l'étape 6 est ABANDONNÉE définitivement**, et le pipeline est figé au
> rescoring Vina seul pour le verdict.

Trois cas sont donc tous des abandons, et c'est voulu :

- l'IC contient zéro — le gain n'est pas distinguable ;
- l'IC est entièrement négatif — le consensus dégrade, de façon distinguable ;
- l'IC exclut zéro par le haut mais sa borne basse ne dépasse pas 0,002626 — le
  gain est distinguable sans être exploitable.

« Définitivement » signifie : pas de nouvelle mesure sur un autre jeu, pas de
nouvelle variante, pas de reprise sur `aces` ou `casp3` — cette dernière étant
de toute façon interdite par le §10.1.

### 4. Le seuil d'ampleur, et son origine fixée sur une mesure déjà acquise

Le seuil est **σ(AUC) = 0,002626**, écart-type de l'AUC entre cinq
réexécutions de l'étape 4 à graines distinctes, mesuré sur le sous-échantillon
3:1 d'`esr1` à exhaustivité 8 et `m` = 6,5 Å (journal du 2026-09-30,
`resultats/reproductibilite/esr1/20260930T080924Z-6cb2429e/rapport.json`).

**Motif de l'exigence d'ampleur** : un gain inférieur au bruit d'exécution n'est
pas exploitable même s'il est statistiquement distinguable. Deux graines
différentes font varier l'AUC de 0,0026 ; un consensus qui apporte moins que
cela n'apporte rien qu'on puisse opposer. C'est la distinction entre
**significatif** et **substantiel**, et le verdict se joue sur du substantiel :
il demande +0,03 sur `aces` et +0,04 sur `casp3` par rapport à ce qu'un pipeline
fondé sur Vina produit habituellement.

**Motif du choix de ce σ-là, et non de celui qui sera mesuré sur le jeu
complet** : le σ du jeu complet sera probablement plus petit à 21 046 parentes.
Adopter alors ce nouveau σ reviendrait à **desserrer le critère au moment même
où il déciderait** — la forme exacte du défaut que ce projet a déjà commis trois
fois. Le seuil est fixé sur une mesure **déjà acquise**, pas sur une mesure à
venir. Le σ du jeu complet, s'il est mesuré un jour, sera consigné comme
information et n'aura aucun effet sur cette règle.

### 5. Ce que la comparaison au σ n'est pas

À écrire avec la règle, parce que le taire serait présenter comme homogènes deux
grandeurs qui ne le sont pas.

σ = 0,002626 est la variabilité inter-réexécutions d'une **AUC marginale**. Le
seuil s'applique à une **différence appariée**, calculée à l'intérieur d'un seul
passage d'amarrage. Ce ne sont pas les mêmes grandeurs.

La grandeur homogène serait le σ de la différence appariée entre réexécutions,
qui **n'est pas mesuré** — le mesurer coûterait cinq amarrages du jeu complet,
soit ≈ 3 000 cœur-heures. Il est très probablement **plus petit** que 0,002626,
les deux AUC d'un même passage partageant le bruit de l'amarrage et se déplaçant
donc en partie ensemble.

**Le sens de l'écart est donc connu : le seuil retenu est plus sévère que la
grandeur homogène ne l'exigerait.** C'est ce qui le rend défendable malgré
l'hétérogénéité — un seuil conservateur dont on connaît le sens d'erreur, non
une approximation dont on ignore la direction. Si l'étape 6 est abandonnée par
ce seuil, le verdict devra écrire que le seuil était sévère et pourquoi.

### 6. La règle de choix de variante, déclarée avant de voir les deux chiffres

Elle ne s'exerce que si **les deux** variantes franchissent la règle du §3. Si
une seule la franchit, c'est elle qui est retenue, et cette règle ne s'applique
pas.

> **Si les deux variantes franchissent le seuil, la moyenne des rangs est
> retenue.**

**Motif, indépendant de toute AUC** : la moyenne des rangs est invariante sous
toute transformation monotone croissante appliquée séparément à chaque fonction.
Elle ne suppose donc ni échelles comparables, ni formes de distribution
comparables entre Vina et Vinardo. Le centrage-réduction suppose les deux, et
sa moyenne comme son écart-type sont sensibles à la queue de distribution des
scores — queue dont on sait déjà qu'elle existe, les deux fonctions ne retenant
la même pose que dans 46,9 % des cas.

**La règle s'applique même si le centrage-réduction mesure l'AUC la plus haute
sur le jeu complet.** Une règle qui ne peut pas contredire les chiffres n'est
pas une règle : c'est une préférence qu'on habille après coup. *Un essai qui ne
peut pas échouer ne valide rien* (§12 de `REPRISE.md`), et cela vaut aussi d'une
règle de choix.

**Réserve d'honnêteté, qui doit être écrite ici et non déduite** : l'ordre des
deux variantes sur le sous-échantillon est **déjà connu** au moment où cette
règle est posée — 0,803317 pour les rangs contre 0,802597 pour les
centrés-réduits. Le critère d'invariance **concorde** avec cet ordre connu. Il
ne peut donc pas être présenté comme choisi à l'aveugle, et il ne l'est pas. Ce
qui est vrai est plus faible, et c'est cela qui est consigné : le critère est
justifiable sans invoquer l'ordre observé, l'écart entre les deux variantes sur
le sous-échantillon était de +0,00072 pour un IC de [−0,00060 ; +0,00211] donc
indistinguable de zéro, et la règle est posée avant la mesure qui décidera.

### 7. Ce que la mesure ne pourra pas décider

- **Rien sur `aces` ni sur `casp3`.** Le §10.1 réserve le réglage à la cible de
  développement. Un gain mesuré sur `esr1` ne s'y transporte pas, il s'y
  applique sans y avoir été vérifié — et c'est exactement le régime que le
  protocole impose à tous les autres paramètres du pipeline.
- **Les deux variantes sont transductives.** Le rang d'une molécule et son score
  centré-réduit dépendent tous deux des **autres molécules présentes dans le
  jeu**. Le gain mesuré sur `esr1` à 54:1 n'est donc pas un estimateur du gain
  sur `aces` (26 250/453, soit 57,9:1) ni sur `casp3` (10 700/199, soit 53,8:1).
  Les ratios sont voisins, la composition chimique ne l'est pas.
- **La mesure ne décide pas du sort du projet, seulement de l'existence de
  l'étape 6.** Même un gain distinguable et substantiel de l'ordre de +0,005
  reste à un ordre de grandeur de ce que le critère de réussite exige. Aucun
  résultat de cette mesure ne peut faire franchir les barres, et aucun ne peut
  les rendre inatteignables.
- **Elle ne dit rien du consensus en général**, ni d'un consensus à plus de deux
  fonctions, ni d'un consensus de fonctions moins corrélées que Vina et Vinardo
  (Spearman 0,836, Kendall 0,650).

### 8. Prédiction datée, posée avant la mesure

Projection par √n, à partir de l'IC apparié du sous-échantillon :

| terme | valeur |
|---|---|
| demi-largeur de l'IC apparié, 1 532 parentes | 0,009595 |
| facteur √(21 046 / 1 532) | 3,706 |
| demi-largeur projetée, 21 046 parentes | ≈ 0,002589 |
| estimation ponctuelle supposée inchangée | +0,00462 |
| **IC 95 % attendu** | **≈ [+0,0020 ; +0,0072]** |

**Conséquence attendue : le gain devient distinguable de zéro, et reste sous le
seuil d'ampleur** — borne basse 0,0020 contre seuil 0,002626. Si la mesure
confirme cette projection, **l'étape 6 est abandonnée.**

Si la mesure la démentit, la projection par √n était fausse, et **cela devra
être expliqué avant de conclure** quoi que ce soit du résultat. Les deux formes
de démenti ne s'expliquent pas de la même manière : une demi-largeur plus large
que projetée signalerait que les parentes du jeu complet sont moins
indépendantes que celles du sous-échantillon — séries chimiques redondantes,
que le §9 du protocole mesure précisément ; une estimation ponctuelle déplacée
signalerait que le gain du consensus dépend du ratio actifs/leurres, donc qu'il
n'était pas la même grandeur aux deux échelles.

La projection suppose deux choses qui peuvent être fausses, et c'est à ce titre
qu'elle est mise en jeu : que l'estimation ponctuelle ne se déplace pas, et que
l'incertitude décroît en √n. Ni l'une ni l'autre n'est garantie.

**Précédent qui justifie de l'écrire ainsi** : la prédiction du 2026-09-26 sur
σ(AUC) avait survécu par la largeur de sa fourchette et non par sa justesse,
son point central étant faux d'un facteur 8,08. La prédiction ci-dessus est un
intervalle étroit et réfutable, pas une fourchette couvrant un ordre de
grandeur.

---

## 2026-10-04 — Protocole 0.13.1 : un paragraphe résiduel du §13 affirmait un statut que le gel avait quitté neuf jours plus tôt

### Le défaut

Le dernier paragraphe du §13 du protocole affirmait :

> « Le gel reste néanmoins au statut `provisoire` [...] Tant qu'il n'est pas
> pris, aucun passage sur cible d'étalonnage n'est autorisé par le code. »

C'était faux depuis le 2026-09-25. Le gel porte `statut: "gele"`, `date_gel:
"2026-09-25"` et `en_attente: []`.

### Ce que le défaut n'est pas

**Ce n'est pas une décision manquante.** La décision existait, était datée et
était consignée : entrée du 2026-09-25 au présent journal, « Statut :
`provisoire` → **`gele`** ». Elle a été commise en `c860bf3` (« Gel du protocole
de validation »), qui a touché trois fichiers — le gel, le journal, et le
document, dont il a corrigé l'en-tête de `| Statut | **provisoire** — voir §13 |`
à `| Statut | **gelé** le 2026-09-25 |`.

**C'est une trace qui n'a pas suivi.** `c860bf3` a corrigé l'en-tête et omis le
paragraphe du §13 qui disait la même chose à l'autre bout du document. Le
paragraphe est **résiduel**, non contradictoire.

### Portée réelle, qui est faible mais pas nulle

**Aucun passage n'a été autorisé ni refusé à tort.** Le code lit
`07_validation.gel.json`, non le document : `exiger_gel_gele()` interroge le
champ `statut`, qui était juste. Le dispositif a fonctionné comme prévu.

Ce qui était en jeu est autre chose, et c'est ce qui justifie une version :
**le document est celui qui fait foi**, son empreinte est inscrite et vérifiée au
titre du §0.4, et un lecteur humain qui s'y serait fié aurait conclu qu'aucun
passage sur `aces` ou `casp3` n'était autorisé. Un document qui fait foi et qui
se contredit d'un bout à l'autre ne fait plus foi de la même manière.

### Correction

| | |
|---|---|
| version du protocole | 0.13.0 → **0.13.1** |
| gel | **inchangé**, version 0.9.0, empreinte `3b8f94a9…` |
| `07_validation.sha256` | mis à jour **dans le même commit**, comme le §0 l'exige |

Le paragraphe est remplacé par l'énoncé de la décision avec sa date, son
commit et sa conséquence sous les conditions du §10, suivi d'une note de
correction datée qui dit que le paragraphe était résiduel.

**Incrément de correctif et non de version mineure** : aucune règle, aucun
seuil, aucune référence, aucune métrique ni aucun code retour ne change. Ce qui
change est l'exactitude d'un paragraphe descriptif. Le gel n'est pas touché,
donc rien de ce qu'il verrouille n'est rouvert.

### Comment ce défaut a été trouvé, et ce que cela dit du dispositif

Il a été trouvé en lisant le protocole pour **concevoir l'étape 7**, sur le point
précis du §0.2 — « refuse de s'exécuter sur une cible d'étalonnage tant que
`statut != "gele"` ». La conception obligeait à savoir quel statut le code
lirait ; la vérification a opposé le document au gel, et le `git log` a dit
lequel des deux avait raison.

C'est la règle du §4 de `REPRISE.md` qui a servi : *un journal dit ce qu'il
contient ; seul `git log` dit quand il l'a contenu.* Ici elle a servi dans
l'autre sens que les trois précédents — non pour démentir une antériorité
affirmée, mais pour établir qu'une décision affirmée absente était bien
présente.

**Ce que cela dit du dispositif** : les empreintes protègent le document contre
une modification non déclarée, elles ne protègent pas contre une incohérence
interne introduite dans un commit régulier. Aucun contrôle du projet ne compare
le document au gel. Le §0 que l'étape 7 doit porter vérifiera quatre empreintes ;
il ne vérifiera pas que le document et le gel disent la même chose.

**Point ouvert, consigné et non résolu** : un contrôle de cohérence
document/gel — statut, version du gel, empreinte inscrite — serait écrivable et
n'existe pas. Il n'est pas ajouté ici, parce que l'ajouter dans le même commit
qu'une correction documentaire mélangerait deux choses. À trancher avec l'étape 7,
dont le §0 est le lieu naturel.

---

## 2026-10-04 — Déclaration d'avance : comment `ecart_type_auc_reexecutions` sera mesuré sur `aces` et `casp3`

Déclaration posée **avant toute mesure**, et avant même que l'étape 7 soit
écrite. Le champ est obligatoire à la sortie du gel (`sorties.champs`), et le
contrôle de schéma que l'étape 7 portera refusera d'écrire un verdict si un
champ obligatoire ne peut pas être calculé. Le choix de dispositif est donc
bloquant, non facultatif.

### 1. L'issue retenue, et ce qu'elle évite

Le §8 prescrit cinq réexécutions de l'étape 4 par cible. Sur jeux complets, à
0,0285 cœur-h par état mesurés à `m` = 6,5 :

| | états | un passage | cinq passages |
|---|---|---|---|
| `aces` | 26 703 | 761 cœur-h | 3 805 cœur-h |
| `casp3` | 10 899 | 311 cœur-h | 1 553 cœur-h |
| **total** | | 1 072 cœur-h | **5 358 cœur-h ≈ 16 jours sur 14 travailleurs** |

**Retenu : mesure sur un sous-échantillon de chaque cible d'étalonnage**, inscrit
au registre `journal/evaluations.md`.

**Motif** : le §8 est un diagnostic de convergence du chercheur stochastique de
Vina. Sa conclusion ne dépend pas de la taille du jeu — c'est l'interprétation
du 2026-09-28 qui l'a établi. Les 16 jours n'achèteraient donc rien.

### 2. Les paramètres du sous-échantillon ne sont pas de nouveaux paramètres

C'est la propriété qui rend ce dispositif défendable : **rien n'est choisi ici.**

| élément | valeur | origine |
|---|---|---|
| ratio | **3:1** | `sous_echantillon.ratio_leurres_par_actif` du gel, valeur globale |
| graine du tirage | **20260928** | `sous_echantillon.graine`, valeur globale |
| actifs retenus | **tous** | le ratio ne porte que sur les leurres, règle déclarée |
| graines d'amarrage | **20260929** + quatre incréments de 1 | les cinq graines déjà déclarées en configuration |
| exhaustivité | **8** | figée, verdict du §8 du 2026-09-30 |
| `m` | **6,5 Å** | figée |

**Aucun bloc par cible n'est créé**, conformément au §2 de `REPRISE.md` : les
paramètres sont globaux, et c'est leur application à une cible nouvelle qui
produit le sous-échantillon. La faute reste **impossible** plutôt
qu'interdite.

**La taille n'est pas un paramètre, c'est une conséquence** : tous les actifs,
plus trois leurres parentes par actif, au tirage de graine 20260928. Les
effectifs exacts seront fixés par ce tirage et consignés au manifeste. Ordre de
grandeur, pour le budget seul : ≈ 1 800 états sur `aces`, ≈ 800 sur `casp3`,
soit ≈ 372 cœur-h pour les cinq passages des deux cibles, **≈ 1,1 jour sur 14
travailleurs**. Facteur 14 par rapport aux jeux complets.

### 3. À quel IC le σ sera comparé — le piège que l'interprétation du 2026-09-28 avait fermé

Le critère du §8 est un **rapport** entre deux grandeurs, et l'interprétation du
2026-09-28 impose qu'elles portent sur la **même population**.

> **Les deux termes sont calculés sur le sous-échantillon de la cible, et sur
> lui seul.**
>
> - σ : écart-type de l'AUC entre les cinq réexécutions, sur le sous-échantillon
>   de cette cible ;
> - demi-largeur : IC 95 % bootstrap stratifié, **10 000 réplicats**, percentile,
>   effectifs conservés, graine 20261004, calculé sur **le même
>   sous-échantillon de la même cible**, sur l'AUC du passage à la graine de
>   production 20260929.
>
> **Interdit explicitement : comparer un σ mesuré sur un sous-échantillon à la
> demi-largeur de l'IC du jeu complet.** C'est exactement le piège que
> l'interprétation du 2026-09-28 a fermé pour `esr1`, et il ne se rouvre pas
> pour `aces` ni pour `casp3`.

Les deux grandeurs portent de plus sur **l'AUC du score brut de l'étape 4**, sans
rescoring ni consensus, comme sur `esr1` — le diagnostic porte sur le chercheur
de Vina, non sur le pipeline.

### 4. Conséquence déclarée : le critère est plus faible sur le petit jeu, et c'est écrit

Le critère étant un rapport, **réduire le sous-échantillon gonfle son
dénominateur et affaiblit le test.** La demi-largeur de l'IC croît quand le
nombre d'actifs décroît, et les actifs sont le facteur limitant : 383 sur
`esr1`, 453 sur `aces`, **199 sur `casp3`**.

Conséquence attendue, déclarée avant la mesure : la demi-largeur sera **plus
large sur `casp3` que sur `esr1`**, donc le critère y sera **plus facile à
franchir**. Franchir le §8 sur `casp3` est par construction une preuve plus
faible que le franchir sur `esr1`.

**Ce qui est donc exigé** : le rapport σ / demi-largeur est consigné **par
cible**, à côté des deux termes bruts, pour que l'affaiblissement soit visible
et non déduit d'une absence. Un rapport qui serait bas uniquement parce que le
dénominateur est grand doit pouvoir être lu comme tel.

Cet affaiblissement ne se corrige pas en élargissant le sous-échantillon sans
rouvrir le choix de l'issue 2, ni en comparant au jeu complet sans rouvrir
l'interprétation du 2026-09-28. **Il est déclaré, non levé.**

### 5. Ce que ce σ peut décider, et ce qu'il ne peut pas

C'est le point où ce dispositif pourrait devenir un essai qui ne peut pas
échouer, et il doit donc être tranché d'avance.

**Il ne peut pas décider de l'exhaustivité.** L'interprétation du 2026-09-26
établit que la clause de réglage du §8 s'exerce sur la seule cible de
développement, et son verdict du 2026-09-30 a figé l'exhaustivité à 8 pour les
trois cibles. Un σ mesuré sur `aces` ou `casp3` ne peut pas rouvrir ce réglage :
le faire serait régler un paramètre au vu d'une mesure prise sur une cible
d'évaluation, ce que le §10.1 interdit.

**Ce qu'il décide alors, et qui n'est pas rien** :

> **Si, sur une cible d'étalonnage, σ dépasse la demi-largeur de l'IC, le
> verdict de cette cible l'écrit en toutes lettres et déclare que son AUC est
> moins stable que son IC ne le suggère** — l'IC bootstrap ne couvrant que la
> variabilité d'échantillonnage du jeu, jamais celle du chercheur (§6 du
> protocole, clause de portée).

Le σ est donc **rapporté et non décisionnel**, au même régime que les métriques
secondaires : il ne change ni REUSSITE ni ECHEC, et il se lit au même rang que
le verdict, sur le modèle de la condition de lecture des propriétés du §7.

Cette règle est posée **avant** la mesure, de sorte qu'un σ défavorable ne
puisse pas être relu après coup comme un détail, ni servir à rouvrir
l'exhaustivité.

### 6. Ce passage ne consomme pas le passage unique prévu par le gel

Le §10.3 prévoit **un passage par cible d'étalonnage**. Le présent passage n'en
est pas un, pour une raison structurale et non déclarative :

**`scripts/diagnostiquer_reproductibilite.py` n'écrit pas de `verdict.json`.**
Il écrit un `rapport.json` sous `resultats/reproductibilite/<cible>/`. Il ne
calcule ni ligne de base, ni métrique secondaire, ni IC BCa, ni règle de
décision, et il n'oppose aucune valeur à une référence. Il ne peut donc pas
produire de verdict, et ce n'est pas une convention : c'est ce que le script
fait et ne fait pas.

**Il est néanmoins inscrit au registre** `journal/evaluations.md`, dont la
portée est élargie à *toute* exécution touchant `aces` ou `casp3`, et non aux
seules exécutions produisant un verdict. La distinction est exactement celle
que cette portée élargie a été écrite pour servir.

### 7. Quand il sera lancé, et pourquoi pas avant

**Après la décision sur l'étape 6**, et non avant.

Le §10.2 n'autorise le calcul d'`aces` et de `casp3` qu'une fois les paramètres
des étapes 1 à 6 figés et empreintés. Le diagnostic ne consomme en fait que les
étapes 1 à 4 — dont les paramètres sont figés — et ne lit aucune sortie des
étapes 5 ou 6 ; on pourrait donc soutenir qu'il échappe au §10.2.

**Cet argument n'est pas retenu, et il est inutile :** la chaîne d'`esr1` tourne
pour 1,8 jour, le diagnostic en coûte 1,1, et rien n'est gagné à le lancer
d'abord. Le lancer après rend la question du §10.2 **sans objet** plutôt que
discutable — *rendre la faute impossible plutôt qu'interdite*, §2 de
`REPRISE.md`.

Le diagnostic devra de plus vérifier dans son code qu'il ne lit aucune sortie
des étapes 5 et 6, et non le déclarer seulement.

---

## 2026-10-05 — Ma prédiction du coût de l'étape 2 était fausse, et mon IC masquait pourquoi

### Les chiffres, sans adoucissement

| | prédit le 2026-10-04 | réel | écart |
|---|---|---|---|
| ETKDG + MMFF | 25,0 min, IC 95 % [23,1 ; 27,0] | **42 min 02 s** | **+68 %**, hors IC |
| Meeko + contrôles | 168 s | **≈ 58 s** | **surestimé d'un facteur 2,9** |
| étape 2, total | ≈ 28 min | **43 min 00 s** | +54 % |

Dispositif de la prédiction : 400 états tirés uniformément dans le jeu complet,
graine de mesure 1, moyenne 71,2 ms par molécule, IC de la moyenne par bootstrap
à 2 000 réplicats.

### Les deux erreurs sont de sens opposés et de nature différente

**ETKDG, sous-estimé : la queue lourde n'a pas été échantillonnée.** 400 états
sur 21 068, soit 1,9 %. Le maximum tiré valait 631 ms. Il suffit qu'une petite
fraction de molécules coûte plusieurs secondes — grands leurres flexibles, MMFF
épuisant ses 500 itérations — pour que 400 tirages la manquent. Le relevé final
le confirme indirectement : **716 molécules n'ont pas convergé en 500
itérations**, soit 3,4 % du jeu, quand mon échantillon de 400 n'en comptait
probablement qu'une poignée.

**Meeko, surestimé : un coût fixe extrapolé linéairement.** Les 3,2 s mesurées
sur 400 molécules étaient surtout du démarrage — import de Python et de Meeko —
et non du travail marginal. Diviser par 400 puis multiplier par 21 068 a
propagé ce coût fixe 52 fois.

### Le défaut de méthode, qui est le point à retenir

**Un bootstrap ré-échantillonne ce qui a été tiré.** Il ne peut donc rien dire
de la masse qui n'a pas été tirée. Mon IC [23,1 ; 27,0] était étroit et il était
faux, et il était étroit *parce qu'*il était faux : l'échantillon n'avait pas vu
la queue, donc ses ré-échantillonnages ne la voyaient pas non plus. **Un IC
calculé sur un échantillon qui n'a pas vu la queue ne dit rien de la queue.**

C'est une aggravation de la **première** des trois formes du §12 de
`REPRISE.md` — compter trop peu. La première forme « se corrige en
agrandissant », et c'est vrai. Ce qui est ajouté ici est plus mauvais :
**produire un intervalle de confiance qui masque qu'on a compté trop peu.** Un
compteur qui compte trop peu annonce au moins son incertitude par sa largeur ;
un IC bootstrap sur échantillon trop petit annonce une précision qu'il n'a pas.

**À inscrire au §12 comme quatrième forme**, et pas seulement ici.

Ce qui aurait dû être fait, et qui était à portée : prédire le **total** par le
temps de mur d'un échantillon plus grand, ou borner la queue en comptant d'abord
les molécules à fort nombre de liaisons rotables — la grandeur qui prédit le
coût d'ETKDG — plutôt qu'en tirant à l'aveugle. La distribution du coût était
prévisible depuis la structure des molécules, et je l'ai traitée comme une boîte
noire.

### Ce que cela n'invalide pas, et qui doit être écrit aussi

**La conclusion tient : la reprise de l'étape 2 reste inutile.** 43 min contre
≈ 47 h d'amarrage, soit 1,5 % du budget. Il aurait fallu un facteur **60** sur
ma prédiction pour rendre la reprise nécessaire, non un facteur 1,54.

**Mais une prédiction fausse dont la décision reste juste par marge n'est pas
une prédiction juste.** La décision a survécu à l'erreur parce que la marge
était de deux ordres de grandeur, non parce que la mesure était bonne. C'est
exactement ce qui avait été écrit le 2026-09-30 de la prédiction sur σ(AUC) :
« la fourchette a survécu parce qu'elle était large, non parce qu'elle était
bonne ». Le même motif, à l'envers : ici c'est la **marge de décision** qui
était large, non l'intervalle.

Le risque qui restait ouvert — Meeko dépassant `DELAI_MEEKO = 900 s` sur un
appel unique — ne s'est pas réalisé, et pour une raison qui n'était pas la
mienne : Meeko est plus rapide que projeté, non plus lent.

### Défaut opératoire, à ne pas reproduire

Lancement sans `python -u`. Les `print` de progression ont été tamponnés, et le
journal d'exécution est resté **muet pendant quarante minutes** alors que le
script affichait sa progression tous les 500 états. Ce n'est pas une gêne
d'ergonomie : c'est la différence entre **surveiller** et **attendre**. Les
lancements longs se font désormais avec `python -u`.

Second relevé, sans conséquence ici mais noté : l'étape 2 accumule tous les
objets RDKit en mémoire, 1 393 Mo résidents en fin de passage, en croissance
linéaire avec le nombre de molécules.

### Relevé de l'amarrage, pour mémoire

0,0310 cœur-h par ligand mesuré sur les 5 483 premiers, contre 0,0285 prédit
d'après le balayage : **+8,8 %**. Total projeté ≈ 46,7 h, soit **1,95 jour** sur
14 travailleurs, contre 1,8 annoncé.

---

## 2026-10-05 — La tension du §5 entre unité d'analyse et dénominateur, tranchée pour l'étape 7

### La question, et qui l'a posée

Le manifeste de l'étape 2 porte, en clair, une question qu'il renvoie
explicitement à l'étape 7 :

> « Le gel pose `unite_analyse = molecule_parente` avec `agregation = max`, et
> `denominateur_metriques = effectifs_bruts`. Les deux ne s'appliquent pas
> littéralement ensemble : agréger les états par parente réduit le compte,
> calculer sur les effectifs bruts ne le réduit pas. La question relève de
> l'étape 7 et n'est pas tranchée ici. »

Le §5 du protocole la nomme aussi — « Noter la tension, assumée » — et donne
dans la même phrase ce qui la résout.

### Les trois dénominateurs possibles, chiffrés sur `esr1`

| dénominateur | actifs | leurres | total | ce que la réduction défait |
|---|---|---|---|---|
| **états**, lignes telles que distribuées | 383 | 20 685 | 21 068 | rien |
| **parentes**, identifiants DUD-E | 383 | 20 663 | 21 046 | les états d'ionisation et de stéréochimie, **produits par notre étape 2** |
| parentes **dédupliquées** par InChIKey | 383 | ≈ 20 647 | ≈ 21 030 | les doublons internes **du fichier de DUD-E** |

Vérifié sur l'index du jeu complet : les **22** parentes à plusieurs états sont
**toutes des leurres**, aucune active. Et **16 InChIKey sont portés par 32
parentes distinctes**, c'est-à-dire par des identifiants DUD-E différents.

### La décision

> **Le dénominateur de la métrique primaire est la PARENTE : 21 046 sur `esr1`.**
> Les états d'une même parente sont agrégés au `max` du score de classement ;
> **aucune déduplication par InChIKey n'est appliquée.**

### Le motif, qui est dans le §5 lui-même

Le §5 écrit que les deux règles « coexistent parce qu'elles servent deux fins
distinctes — **l'agrégation des états d'une même molécule produite par notre
étape 2**, et **la comparabilité avec un chiffre calculé ailleurs sur un fichier
non dédupliqué** ».

Les deux réductions ne sont donc pas de même nature, et c'est cela qui tranche :

- **états → parentes défait un artefact qui est le nôtre.** DUD-E distribue
  plusieurs lignes sous un même identifiant ; c'est notre étape 2 qui en fait
  plusieurs conformères et plusieurs PDBQT. Un identifiant DUD-E désigne **un
  composé**. Ne pas agréger reviendrait à compter deux fois un composé dont
  notre pipeline a produit deux états, ce que `agregation = max` prescrit
  précisément d'éviter.
- **parentes → InChIKey défairait le contenu du fichier de DUD-E.** C'est cela
  que `effectifs_bruts` interdit, et pour la raison que le §5 donne : rien
  n'indique que DUD-E ait dédupliqué avant de calculer l'AUC qu'il publie.

**`effectifs_bruts` se lit donc comme « non dédupliqués », non comme « non
agrégés ».**

### Ce que cette lecture coûte, et qui est déclaré

**Le dénominateur n'est pas littéralement le nombre du gel.** Le gel inscrit
26 250 leurres pour `aces` et 10 700 pour `casp3` : ce sont des comptes
d'**états**, c'est-à-dire de lignes. Sur `esr1`, retenir les parentes fait passer
les leurres de 20 685 à 20 663, soit **−0,106 %**. L'écart sur les actifs est
**nul**, aucune parente active n'ayant plusieurs états.

C'est un écart à la **lettre** du gel, assumé au nom d'une autre clause du même
gel. Il ne peut donc pas rester implicite dans un dénominateur.

### L'obligation qui accompagne la décision

> **Les trois AUC sont calculées et les trois sont rapportées.** L'AUC sur
> parentes décide ; l'AUC sur états et l'AUC sur parentes dédupliquées sont des
> métriques secondaires, sans pouvoir décisionnel.
>
> - `ecart_agregation_auc` = AUC(états) − AUC(parentes), **champ nouveau**,
>   symétrique de l'écart de déduplication que le gel exige déjà ;
> - `ecart_deduplication_auc` = AUC(parentes dédupliquées) − AUC(parentes), déjà
>   au gel, avec ses homologues sur l'EF et le logAUC ;
> - **si l'un des deux écarts dépasse un millième, le verdict le signale en
>   toutes lettres**, exactement comme le §5 l'impose déjà pour la
>   déduplication.

Motif de cette obligation : elle rend le choix de dénominateur **visible et
réfutable** au lieu de le cacher dans un compte. Un lecteur qui jugerait ma
lecture du §5 fausse trouvera au verdict le chiffre qu'il aurait voulu, et
pourra conclure autrement sans relancer le calcul.

### Ce que la décision ne fait pas

Elle **ne modifie pas le gel**, ne touche pas au document, et ne rouvre rien de
ce qui est verrouillé. `denominateur_metriques = effectifs_bruts` reste la
règle ; c'est son application aux états surnuméraires de notre étape 2 qui est
interprétée, et l'interprétation est datée, motivée et chiffrée ici.

Elle est prise **avant** tout calcul d'AUC sur jeu complet et **avant** tout
passage sur cible d'étalonnage. L'amarrage d'`esr1` tourne au moment où elle est
écrite, et aucune AUC du jeu complet n'existe encore.

---

## 2026-10-05 — Une limite déclarée qui était fausse, et pourquoi l'excès de prudence n'est pas du côté sûr

### Le cas

En écrivant `validation/incertitude.py`, j'ai déclaré une limite :

> « Elle n'établit **pas** que la variante de BCa retenue est la bonne : le BCa
> à deux échantillons admet plusieurs conventions d'accélération, et celle
> employée ici est déclarée en clair. C'est une limite de la vérification, non
> une propriété de la formule. »

C'était vrai du contrôle que j'avais écrit — le jackknife exact contre le
jackknife naïf, qui vérifie les valeurs en laissant-un-de-côté et rien d'autre.
C'était faux comme limite : la convention **était** vérifiable, et elle l'a été
en quelques lignes, contre `scipy.stats.bootstrap(method="BCa")`. Les bornes
concordent à 1,3 · 10⁻⁴ sur la borne basse et 2,4 · 10⁻⁴ sur la haute, le résidu
s'expliquant par des tirages bootstrap distincts.

J'ai corrigé la limite au lieu de la laisser en place.

### Le principe, à consigner

**Une limite excessive n'est pas du côté sûr.** Elle paraît l'être — elle
n'avance rien de faux au crédit du résultat, elle ne peut donc pas tromper dans
le sens favorable. C'est une erreur de compte, parce que le coût n'est pas là
où on le cherche.

> **Une limite infondée use la crédibilité de celles qui sont justes.** Un
> lecteur qui vérifie une limite déclarée et la trouve infondée cesse de
> vérifier les suivantes. Et les suivantes, dans ce projet, sont celles qui
> portent vraiment — le résidu d'opposabilité du §12.2, l'enfermement dans
> DUD-E du §12.3, l'écart de famille structurale du §12.6, la covalence de
> `casp3` du §12.10. Aucune de ces quatre n'est levable ; une cinquième, qui
> l'était en dix lignes, les décrédibilise toutes.

C'est le pendant exact de la règle déjà écrite au §12 de `REPRISE.md` — *écris
les limites plutôt que de les laisser déduire d'une absence*. Les deux se
complètent et ne se contredisent pas : **déclarer toutes les limites réelles,
et seulement celles-là.** Une limite se déclare après avoir cherché à la lever,
non à la place de l'avoir cherché.

### Ce que cela n'autorise pas

Ce principe ne s'invoque pas pour retirer une limite coûteuse à lever. Les
quatre limites citées ci-dessus restent, et aucune ne se retire au motif qu'elle
gêne : elles ont été cherchées et ne se lèvent pas. La distinction est entre
**une limite qu'on a cherché à lever sans y parvenir** et **une limite qu'on a
déclarée sans chercher**. La seconde est un aveu d'ignorance présenté comme une
précaution.

### Portée dans ce projet

Les trois limites déclarées dans les modules écrits aujourd'hui ont été reprises
à la lumière de ce principe :

| limite déclarée | sort |
|---|---|
| convention d'accélération du BCa non vérifiée | **levée**, contre scipy |
| le jackknife exact n'est pas vérifié sur le jeu complet | **maintenue** — 21 046 recalculs en O(n log n), et la forme exacte existe précisément pour les éviter |
| la prose du document n'est pas comparée au gel | **maintenue** — un code ne peut pas la vérifier, et prétendre le contraire donnerait un contrôle décoratif |

Les deux maintenues ont été cherchées avant d'être écrites. C'est la condition.

---

## 2026-10-05 — Arrêt de l'amarrage d'`esr1` à 30 %, et premier passage de l'étape 7

### 1. Le point d'arrêt

Machine éteinte pour déplacement. Arrêt **demandé et ordonné**, non une coupure.

| | |
|---|---|
| horodatage de l'arrêt | **2026-10-05T12:29:02+02:00** |
| ligands amarrés et vérifiés | **6354 / 21 058**, soit 30.2 % |
| dossier de travail | `data/amarrage/esr1/complet/m_6.5` (stable, reprenable) |
| graine | 20260929 |
| cadence mesurée | **451 ligands/h** sur la fenêtre de nuit de 12,16 h, inoccupée |
| reste estimé | ≈ 33 h sur 14 travailleurs |

### 2. Ce que l'arrêt a révélé sur l'écriture des poses

**Vina écrit directement dans `poses/<nom>.pdbqt`, sans fichier temporaire ni
renommage atomique.** Un processus interrompu laisse donc un fichier tronqué, et
l'étape 4 étant reprenable, elle compte les fichiers présents comme « déjà
amarrés » : **un fichier tronqué serait repris comme valide et fournirait un
score faux sans que rien ne le signale.** C'est la forme exacte de l'échec
silencieux que le §2 qualifie de bug.

`scripts/verifier_poses.py` est écrit pour cela. Quatre contrôles par fichier :
non vide, autant de `MODEL` que de `ENDMDL`, dernière ligne significative
`ENDMDL`, au moins un `REMARK VINA RESULT` dont l'affinité se lit.

**Résultat de l'arrêt, et il justifie à lui seul l'option `--aussi`** : les 14
ligands en vol ont été relevés avant l'arrêt ; 3 d'entre eux avaient un fichier
sur disque, et **les 3 passaient les quatre contrôles structurels** — 9 modèles,
terminés par `ENDMDL`. La troncature est tombée sur une frontière de modèle, ou
l'écriture venait d'aboutir : **les deux cas sont indiscernables.** Les 3 ont été
retirés et seront réamarrés. Contrôle final : **6354 poses intègres, 0
douteuse.**

La leçon est générale : un contrôle structurel ne distingue pas un fichier
complet d'un fichier tronqué à une frontière de structure. Seule la connaissance
externe de *ce qui était en cours* le permet, et elle doit être capturée **avant**
l'arrêt.

### 3. Premier passage de l'étape 7 de bout en bout

Sur le sous-échantillon 3:1 d'`esr1`, cible de développement. **Passage de
validation du code, non une mesure opposable** — le gel réserve l'AUC opposable
aux effectifs bruts du jeu complet, et la portée est déduite du nom du jeu, non
d'une option.

Verdict : **SANS_REFERENCE_OPPOSABLE**, par construction — le gel n'attribue
aucune référence à la cible de développement.

#### Trois défauts trouvés, qu'aucune épreuve de refus n'aurait révélés

1. **Lignes de base sur la mauvaise population.** `lire_molecules()` lisait les
   21 068 états du fichier de référence : les lignes de base auraient porté sur
   21 046 parentes quand la métrique primaire en porte 1 532. **La bonne grandeur
   sur la mauvaise population**, et dans le module dont l'en-tête met en garde
   contre elle. Corrigé par restriction obligatoire aux parentes évaluées, avec
   contrôle bloquant d'égalité des deux populations.
2. **`relative_to` une seconde fois.** Le même défaut que la veille, à un autre
   endroit. Je l'avais corrigé **sur place** au lieu de corriger la classe, et il
   a interrompu le premier passage. Désormais un seul `provenance.chemin_lisible`,
   trois appelants. *Corriger l'occurrence et non la classe laisse le défaut
   réapparaître ailleurs.*
3. **Formes incompatibles entre états bruts et parentes agrégées.** `KeyError:
   'score'` : les relevés de l'étape 5 portent `score_classement` et `conclu`,
   la forme agrégée porte `score`. `normaliser_etats()` ajouté, qui réinjecte
   aussi les échecs amont comme un état chacun — sans quoi l'écart d'agrégation
   aurait comparé deux populations au lieu de deux agrégations.

#### Les chiffres, et ils sont le vrai résultat

| | AUC | IC 95 % |
|---|---|---|
| pipeline (rescoring Vina) | **0,796963** | [0,769586 ; 0,822507] |
| ligne de base — Vina brut | 0,798352 | [0,771640 ; 0,823686] |
| ligne de base — **similarité 2D** | **0,896706** | [0,871178 ; 0,919301] |
| ligne de base — **propriétés seules** | **0,891237** | [0,872753 ; 0,907596] |
| AUC pondérée par grappe | 0,782883 | — |

**Les deux lignes de base triviales battent le pipeline d'environ 0,095.**

La condition de lecture du §7 se déclenche, et dans le sens le plus défavorable :
écart pipeline − propriétés = **−0,0943**, non pas « faible » mais **négatif**.
Le verdict l'écrit en toutes lettres : *une RÉUSSITE éventuelle ne peut pas être
attribuée à l'amarrage.*

**Le rescoring n'apporte rien** : 0,796963 contre 0,798352 pour le score brut,
soit −0,0014. Cela rejoint le constat du §9 sur le consensus, par un autre
chemin.

#### Ce qui l'explique, mesuré au §9

| similarité au plus proche voisin | moyenne |
|---|---|
| actif → actif | **0,6775** |
| actif → leurre | **0,2003** |
| écart intra − inter, actifs | **+0,4772** |
| écart intra − inter, leurres | +0,2344 |

C'est le biais topologique de construction des leurres DUD-E, déclaré au §12.4
du protocole, **désormais mesuré sur nos propres données**. Les actifs se
ressemblent entre eux et ne ressemblent pas aux leurres : une empreinte 2D
suffit à les séparer, et c'est pourquoi la ligne « similarité 2D » atteint 0,897.

**383 actifs ne forment que 251 grappes** à Tanimoto ≥ 0,7, et l'AUC pondérée par
grappe descend à 0,782883 (−0,0141) : une part du classement repose sur des
séries chimiques redondantes.

#### Métriques secondaires, sans pouvoir décisionnel

EF 0,5 % = 4,00 · EF 1 % = 4,00 · EF 5 % = 3,69 · BEDROC α20 = 0,8013 ·
BEDROC α80,5 = 0,9735 · logAUC ajusté = **+26,38 %** (DUD-E publie 24,73 pour
`aces`, ordre de grandeur comparable).

#### Ce que ce passage ne dit pas

- **Il ne porte pas sur le jeu complet.** 1 532 parentes à 3:1, quand le verdict
  sera à 54:1 sur 21 046.
- **Il ne dit rien d'`aces` ni de `casp3`.** `esr1` est la cible de
  développement, et le §10.1 interdit d'en tirer un réglage pour les autres.
- **Il ne condamne pas le pipeline**, mais il déplace la question : si les lignes
  de base triviales battent l'amarrage sur la cible de développement, le
  franchissement des barres de 0,8067 et 0,7194 devient encore moins probable
  que l'estimation consignée le 2026-09-25 — et une réussite éventuelle serait
  d'autant plus suspecte d'être un effet de jeu.

#### Deux contrôles qui ont parlé

- **Non-régression du noyau** : AUC du score brut recalculée **0,798352**,
  identique à la valeur consignée le 2026-09-30. L'extraction du noyau n'a rien
  changé.
- **Écarts de dénominateur** : agrégation **+4,03 · 10⁻⁵**, déduplication
  **exactement 0**. Les deux très en dessous du millième du §5 : la décision du
  2026-10-05 sur le dénominateur est **sans effet numérique mesurable ici**, ce
  qui ne la rend pas moins nécessaire — elle devait être prise avant de voir le
  chiffre, et elle l'a été.
- **IC percentile contre BCa** : bornes basses à 0,000442 l'une de l'autre, sous
  le seuil de signalement de 0,01. Borne retenue : celle du BCa, la plus basse.

---

## 2026-11-29 — Protocole 08 : validation externe sur un jeu de designs protéiques

**Version** : — → `08_validation_externe.md` 0.1.0, `08_validation_externe.gel.json` 0.1.0
**SHA-256 du gel 08** : `f0f137f4b83f60815e23dfce0012534808581db727f8ab40504a18379d0924a3`
**SHA-256 du protocole 08** : `cabd11b11a78feff862992389bc4c88e6b525e5f6846e6f6a6cd92cb7b63fd2a`
**Statut** : `redaction` — `en_attente` à cinq points bloquants, aucun calcul autorisé
**Effet sur le gel 07** : **aucun**. `07_validation.md` 0.13.1, `07_validation.gel.json` 0.9.0 et son `.sha256` sont inchangés, de même que tous les modules de `src/criblage/`.

Ouverture d'un protocole **distinct** de l'étape 7, pour évaluer des métriques *in silico* comme classeurs de designs protéiques sur un jeu externe : la compétition EGFR d'Adaptyv Bio, deux tours. Le protocole est écrit avant tout inventaire du jeu et avant tout calcul, pour la même raison que l'étape 7 l'a été avant les étapes 1 à 6.

### Ce qui est hérité, et ce qui ne l'est pas

Trois blocs du gel 07 v0.9.0 sont importés **verbatim** : `metrique_primaire` (`auc_roc`), `promotion_metrique_secondaire_interdite` (`true`), et l'intégralité du bloc `incertitude` — bootstrap stratifié, 10 000 réplicats, IC 95 %, percentile en primaire, BCa en contrôle, seuil de désaccord 0,01, règle « retenir la borne basse la plus basse et signaler ». L'identité verbatim a été vérifiée par comparaison des deux objets JSON.

L'empreinte du gel 07 (`3b8f94a9…8ca2`) est consignée dans le gel 08 et inscrite à l'en-tête du `.md` : elle **épingle l'héritage**, de sorte qu'une évolution du gel 07 soit détectable et impose un réexamen, plutôt qu'un ajustement silencieux. La couche `src/criblage/validation/` est appelée telle quelle, sans modification.

L'héritage **ne transporte pas** les références opposables de l'étape 7, ni ses cibles, ni sa règle intersection-union, ni ses lignes de base chimiques, ni ses contrôles de biais fondés sur la similarité moléculaire. Ce qui est hérité est la manière de calculer une AUC et son intervalle.

### Décisions arrêtées

**Hors étalonnage, clause explicite.** Ce jeu n'entre jamais dans le bloc `cibles` du gel 07. Son verdict ne participe pas à la règle intersection-union de l'étape 7 et ne peut **ni valoir ni empêcher** une RÉUSSITE sur `aces` ou `casp3`. Motif : le critère de réussite a été arrêté avant les calculs sur deux cibles nommées ; y adjoindre après coup un troisième jeu, choisi plus tard et sans référence opposable, déplacerait la barre après avoir commencé à voir des chiffres.

**Aucune référence externe opposable.** Les critères 2 et 3 du §2 de l'étape 7 — programme nommé, métrique définie sans ambiguïté — sont hors d'atteinte : il n'existe aucune AUC publiée produite par un programme nommé sur ce jeu. Les taux de touche annoncés par Adaptyv (environ 3 % au tour 1, environ 13 % au tour 2) passent en statut `repere_historique` : cités au verdict, jamais seuil. Un taux de touche est une prévalence, pas une mesure de pouvoir de classement, et l'écart entre les deux tours mesure un changement de règlement autant qu'un changement de qualité.

**Ligne de base unique : le hasard**, AUC 0,5 analytique, obligatoire. C'est la seule référence de décision. La barre est basse, et le protocole l'écrit : la franchir n'établit qu'une séparation non nulle.

**Règle de décision par colonne de métrique** : `SEPARATION_ETABLIE` si borne inférieure de l'IC 95 % de l'AUC > 0,5, `NON_ETABLIE` sinon. AUC ponctuelle insuffisante, test unilatéral. **Pas de verdict global** : les colonnes sont des classeurs distincts, non des hypothèses sur un même objet ; les conjoindre n'a pas de sens, et une disjonction équivaudrait à retenir la plus favorable après l'avoir vue. En contrepartie de l'absence de correction de multiplicité, la liste des colonnes est arrêtée avant tout calcul et le verdict rapporte **toutes** les colonnes évaluées, y compris en `NON_ETABLIE`.

**Traitement.** Unité d'analyse : le design. Clé d'identité : SHA-256 de la séquence d'acides aminés en majuscules — la mise en majuscules est explicite, une casse hétérogène produirait deux empreintes pour une même séquence. **Agrégation : aucune** ; `agreger_par_parente` et `normaliser_etats` ne sont pas appelées, faute d'états ionisés ou stéréoisomères à énumérer — un `max` sur un groupe de taille un serait une opération sans contenu. Doublon liant/non-liant : erreur fatale. Ex aequo : rang moyen. Estimateur : U de Mann-Whitney.

**Échecs d'expression : rang le plus mauvais, exclusion interdite**, alerte au-delà de 5 points d'écart entre classes. Un design qui ne s'exprime pas n'est pas un non-liant — son affinité est inconnue. Mais l'exclure n'est pas neutre : l'exclusion silencieuse est un **biais de sélection**, qui retire du dénominateur des designs dont l'échec est corrélé aux métriques évaluées. Si les designs les plus mal notés sont aussi ceux qui échouent à s'exprimer, les exclure améliore mécaniquement l'AUC sans qu'aucune séparation n'ait été établie. C'est l'analogue direct de `echec_amarrage` dans l'étape 7, et le choix retenu est conservateur sur la métrique : il peut déprimer l'AUC, jamais la gonfler.

**Sens des scores déclaré et vérifié.** Chaque colonne déclare `plus_grand_est_mieux` ou `plus_petit_est_mieux`, vérifié par `verifier_coherence_de_signe` avant tout calcul, échec bloquant. Une inversion non détectée ne produit pas d'erreur visible mais une **AUC symétrique parfaitement crédible** : 0,28 à l'endroit, 0,72 dans l'autre sens, et rien dans le chiffre ne dit laquelle est la bonne lecture. Le risque est aggravé par l'hétérogénéité des conventions entre énergies et scores de confiance.

**Deux tours analysés séparément**, mise en commun interdite sans déclaration explicite et en plus des analyses séparées. Les règlements diffèrent ; une AUC sur les deux tours réunis ne serait l'AUC d'aucune expérience.

**Sources** : les deux dépôts Adaptyv, épinglés par empreinte de commit — pas par branche, qui se déplace, ni par étiquette, qui se réécrit. Manifeste obligatoire `data/reference/adaptyv_egfr/MANIFESTE.json`, `echec_si_source_introuvable` et `substitution_silencieuse_interdite` à `true`.

### Quatre métriques secondaires de l'étape 7 retirées

`ecart_deduplication_auc`, `ecart_deduplication_ef`, `ecart_deduplication_logauc` et `auc_ponderee_par_grappe` sont **chimiques par construction** : les trois premières mesurent l'effet de doublons définis par InChIKey, notion inexistante pour une séquence ; la quatrième repose sur un regroupement Tanimoto ECFP4, inapplicable à un design protéique. Les transposer par analogie verbale serait une invention de métrique. Elles sont retirées, **et non laissées à zéro** : une valeur nulle se lirait comme un effet mesuré et absent. Un analogue fondé sur l'identité de séquence est porté en `en_attente`.

Les trois lignes de base chimiques de l'étape 7 — `vina_brut`, `similarite_2d`, `proprietes_seules` — ne sont pas transposables et **ne sont pas remplacées par des analogues improvisés**. La conséquence est déclarée au §10 plutôt que compensée : le protocole 08 est dépourvu du contrôle de trivialité le plus utile de l'étape 7. C'est sa limite la plus sérieuse.

### Cinq points en attente, tous bloquants

1. **Définition opérationnelle du liant** — colonne réelle et seuil ; si un KD ajusté est présent, le seuil porte sur cette colonne, sinon le critère envisagé est KD ≤ 1·10⁻⁵ M.
2. **Codage réel de l'expression** — et distinction d'avec une donnée manquante, un non-exprimé et un exprimé sans liaison détectable pouvant tous deux se présenter comme une absence de mesure.
3. **Noms exacts des colonnes de métriques à évaluer**, avec direction déclarée et programme producteur.
4. **Analogue de similarité de séquence** pour les quatre métriques d'écart retirées.
5. **Champs exacts du manifeste.**

Ces points ne peuvent être levés qu'**après inventaire effectif du jeu** : aucun nom de colonne n'est inventé ici. Et ils doivent l'être **avant tout calcul**, parce que les points 1, 3 et 4 portent chacun sur une décision qui change le chiffre rapporté. Un point levé après qu'une AUC a été calculée ne compte pas comme levé : il est consigné comme levé post hoc, et le passage est étiqueté `post_hoc=true`.

Le passage de `redaction` à `gele` est une **décision distincte**, à consigner ici, et non une conséquence automatique de la levée des points.

### Point d'entrée, non encore écrit

`scripts/08_valider_externe.py` est décrit au §0 et **n'est pas créé** par la présente entrée. Il devra, comme celui de l'étape 7 : recalculer l'empreinte du gel et la comparer à celle inscrite ; refuser de s'exécuter tant que `statut != "gele"` et sortir en `GEL_PROVISOIRE` ; n'écrire jamais de résultat partiel silencieux ; recalculer sa propre empreinte de protocole et la comparer au `.sha256`. Les codes retour sont ceux du gel 07, repris sans modification.

---

## 2026-11-29 — Protocole 08 en 0.2.0 : le pire rang fabriquait du signal, et le bloc hérité se vérifie maintenant par égalité simple

Deux corrections de fond au gel 08, qui passe de **0.1.0 à 0.2.0**. Le statut reste
`redaction`, **aucun des cinq points de `en_attente` n'est levé**, et aucun calcul n'a été
fait. Les deux corrections suivent l'inventaire du 2026-11-29
(`journal/inventaire_adaptyv_egfr.md`), qui en fournit les effectifs.

### Correction 1 — les designs non exprimés sortent de la population d'évaluation

La version 0.1.0 leur appliquait le **rang le plus mauvais** et interdisait l'exclusion,
par analogie avec `echec_amarrage` du gel 07. **L'analogie est fausse, et elle est
remplacée.**

Chez DUD-E, un échec d'amarrage ne dit rien de l'activité : l'étiquette actif/leurre vient
du jeu de référence et **reste connue**. Le pire rang y est une convention prudente sur une
molécule dont la classe est établie. Ici l'étiquette elle-même est absente : un design non
exprimé porte `unknown`, **pas `false`**. Lui donner le pire rang le compte comme négatif
certain tout en le plaçant en bas du classement, de sorte que chaque paire qu'il forme avec
un liant est comptée comme bien ordonnée **gratuitement**. Le pire rang **fabrique du signal
au lieu d'en mesurer**, et son effet ne dépend pas de la colonne.

**Nouvelle règle.** La population d'évaluation est l'ensemble des designs dont la liaison a
été mesurée. Les non exprimés en sortent par **exclusion déclarée et chiffrée** — jamais en
silence, jamais par rang fictif. `exclusion_silencieuse_interdite` et `rang_fictif_interdit`
à `true`. Le verdict porte l'effectif exclu **par tour et par colonne**.

**Contrôle obligatoire ajouté** : comparer la distribution de chaque colonne évaluée entre
designs exclus et designs inclus, et le rapporter au verdict. Si les non exprimés ont des
valeurs systématiquement différentes, la population restante est biaisée par sélection et le
verdict doit le dire. **Descriptif et obligatoire, il ne conditionne aucun verdict** : une
règle de décision adossée à ce contrôle reviendrait à écarter les colonnes qui lui déplaisent
après les avoir vues ; l'obligation vient de ce qu'une limite non mesurée n'est pas une
limite déclarée.

Clés renommées, l'ancien nom portant encore l'idée de rang : le bloc `echec_expression`
devient `designs_non_exprimes`, et `traitement: "rang_le_plus_mauvais"` devient
`population_evaluation: "designs_dont_la_liaison_a_ete_mesuree"` plus
`traitement_des_non_exprimes: "exclusion_declaree_et_chiffree"`.

#### Le chiffre du motif était faux, et il est recalculé

Le motif qui m'a été donné avançait que les 22 non exprimés de R2 gonflaient l'AUC
**d'environ 6 points pour toute colonne, y compris au hasard**. **C'est inexact**, et je l'ai
vérifié avant de l'inscrire. Le biais vaut `f × (1 − A)` — exactement la formule que le §7 de
`REPRISE.md` a déjà mesurée en régime A du filtrage — avec `f` la fraction de la classe
négative placée au pire rang et `A` l'AUC sur la population réellement mesurée :

| tour | négatifs mesurés | non exprimés | `f` | gain pour `A` = 0,50 | plafond (`A` = 0) |
|---|---|---|---|---|---|
| R2 | 325 | 22 | 0,0634 | **+3,17 points** | +6,34 points |
| R1 | 119 | 55 | **0,3161** | **+15,80 points** | +31,61 points |
| R1, 20 discordants comptés négatifs | 139 | 55 | 0,2835 | +14,18 points | +28,35 points |

Les 6 points sont le **plafond**, atteint seulement pour `A` = 0, soit un classeur
parfaitement inversé ; au hasard le gain est de 3,17 points. Et **c'est R1 qui porte
l'argument**, absent de la rédaction initiale : avec 55 non exprimés sur 174, une colonne
sans aucun pouvoir de classement aurait affiché **0,658** par pure arithmétique, et un
verdict SEPARATION_ETABLIE n'aurait rien établi.

Ces valeurs sont le produit d'une formule appliquée aux effectifs de l'inventaire. **Ce ne
sont pas des mesures faites sur une colonne du jeu**, et aucune AUC n'a été calculée pour les
obtenir. La conclusion du motif est juste, et renforcée ; seule son ampleur était fausse, et
dans le sens qui minimisait le défaut sur le tour le plus exposé.

#### L'alerte des 5 points est conservée, et déclarée tautologique

`seuil_alerte_ecart_echec_liants_non_liants_points` reste à **5,0**. Mais son déclenchement
**n'est pas un constat** : un design non exprimé n'a jamais atteint l'essai de liaison, il ne
peut donc pas être liant, et le taux de non-expression chez les liants est **nul par
construction**. L'inventaire le confirme — 0 % contre ≈ 28 % en R1, 0 % contre ≈ 6 % en R2.
L'alerte se déclenchera **nécessairement** sur les deux tours. Elle est gardée pour l'ampleur
qu'elle chiffre, et sa nature tautologique est inscrite au gel pour qu'elle ne soit jamais
lue comme un résultat.

### Correction 2 — `incertitude` se vérifie par égalité simple

`note_transposition` et `remarque_effectifs_faibles` étaient **dans** le bloc `incertitude`
hérité de 07. Elles passent dans une clé sœur **`incertitude_notes`**, de sorte que
`gel07["incertitude"] == gel08["incertitude"]` soit vrai par comparaison simple d'objets
JSON, **sans retrait de clé et sans dépilement**. Motif : une vérification à exceptions ne
vérifie plus l'héritage. **Aucune valeur héritée ne change** — le bloc compte 10 clés, les
mêmes qu'en 07, aux mêmes valeurs. La règle est inscrite au gel sous
`heritage.verification_de_l_heritage`, et vaut pour tout bloc importé verbatim.

### Vérifications rendues

- `gel07[bloc] == gel08[bloc]` **vrai pour les trois blocs importés** (`metrique_primaire`,
  `promotion_metrique_secondaire_interdite`, `incertitude`), par comparaison simple.
- Empreinte du gel 07 épinglée dans `heritage` : inchangée à
  `3b8f94a989d9f1a55cbf101baefa2ae8dd02814aee3b9c09a7655b8e72ad8ca2`, **et égale à l'empreinte
  réelle** du fichier.
- Empreinte du gel 08 inscrite à l'en-tête du `.md` **égale à l'empreinte réelle** du gel
  écrit : `2acbcf4af7f21bb97a7f06c80dd144fa2ae225612413d8dec9af52398d3d61dd`.
- `sha256sum -c protocoles/08_validation_externe.sha256` passe.
- `git diff` **vide** sur `protocoles/07_validation.md`, `protocoles/07_validation.gel.json`,
  `protocoles/07_validation.sha256` et `src/criblage/`.
- `statut` vaut toujours `redaction` ; `en_attente` compte toujours ses **cinq** points, tous
  bloquants.

Document, gel et `.sha256` sont mis à jour **dans un seul commit**, selon la règle du §0.
`scripts/08_valider_externe.py` n'est pas créé.

---

## 2026-11-29 — Protocole 08 en 0.3.0 : points 1 et 2 levés, et le statut non établi couvre maintenant deux cas

Gel 08 de **0.2.0 à 0.3.0**. Les points **1 et 2** de `en_attente` sont **levés** ; les
points 3, 4 et 5 restent ouverts et bloquants, donc **le statut demeure `redaction`** et le
passage à `gele` n'est pas ouvert. **Aucune AUC n'a été calculée.**

**Règle de sourçage appliquée.** Chaque effectif, chaque équivalence et chaque nom de colonne
inscrit au gel renvoie à une section de `journal/inventaire_adaptyv_egfr.md` du 2026-11-29.
Rien n'a été redérivé des données pour cette entrée.

### Point 1 — la classe positive est le drapeau `binding` d'Adaptyv

**Règle principale.** `binding`, au niveau du design en R2 (inv. §1.4), au niveau du réplicat
en R1 (inv. §1.2) — R1 n'ayant **aucune** étiquette de liaison au niveau du design (inv. §3).
Classe positive : **55 designs** en R2 (`true`), **8** en R1 (6 `True` + 2 `weak`). Classe
négative : **325** en R2, **119** en R1 (inv. §7).

**Motif.** C'est la détermination d'Adaptyv, par des gens qui ont vu les courbes cinétiques,
et le seul codage disponible pour les designs sans KD ajusté. Elle évite surtout la collision
avec la borne de censure.

**La valeur `weak` de R1 va en classe positive**, et ce placement est nommé plutôt que laissé
implicite. La colonne `binding` de R1 a **quatre** valeurs, `weak` sur 2 designs (inv. §1.2 et
§3) ; `weak` n'existe pas en R2, où la force est portée par `binding_strength`. Elle atteste
une liaison détectée, faiblement, non son absence : la ranger en négatif contredirait une
liaison attestée ; la traiter en statut non établi serait faux, la mesure existant et s'étant
reproduite sur les deux réplicats des deux designs ; l'écarter serait une exclusion sans
motif expérimental. **C'est une lecture du quatrième état du drapeau**, que l'instruction ne
donnait pas et que l'opérationnalité de la règle imposait. Contestable par entrée de journal.

### Sensibilité déclarée : seuil sur `kd`, strictement inférieur à 1,0·10⁻⁵ M

`jamais_promue: true`, rapportée **en regard** de la règle principale.

**L'unité molaire est inscrite comme déduction**, pas comme lecture : elle n'est écrite dans
aucune source, ni en-tête ni README, et se déduit de l'ordre de grandeur et de ce que les
README décrivent un ajustement BLI 1:1 produisant un KD (inv. §3).

**Pourquoi strict.** Onze designs portent exactement 1,0·10⁻⁵ M — 9 en R2, 2 en R1 (inv. §3).
Valeur ronde répétée en borne supérieure : c'est une **censure**, « KD non ajustable au-delà
de 10⁻⁵ M », non une mesure de 10 µM. Le critère de la version 0.1.0, `KD ≤ 1·10⁻⁵`,
coïncidait exactement avec la borne de censure et l'incluait. Les onze valeurs sont déclarées
censurées, comptées séparément, **exclues de la classe positive** et tombent en négatif, le
seuil n'étant pas atteint. Un troisième traitement — les retirer de la population — est
**nommé et non retenu**, pour que son absence soit un choix. Effectifs : **5** liants en R1,
**46** en R2 (inv. §7, lignes « A bis » et « E bis »).

**Désaccord nommé.** Un design de R1 porte `kd` = 2,29·10⁻⁵ M avec `binding = True` sur ses
trois réplicats (inv. §3) : liant sous la règle principale, non-liant sous la sensibilité.
C'est le seul design que les deux codages séparent en R1 — mais 1 sur les 8 qui portent un
KD, et la classe positive n'en compte que 8. Il est **nommé au verdict**, avec son `kd`, son
drapeau et sa classe sous chaque lecture, **jamais arbitré en silence**. R2 : aucun désaccord.

### Point 2 — codage de l'expression, par colonne et par tour

**R2 : `expression`**, valeur `none` (chaîne littérale). Équivalence constatée à l'inventaire :
`expression = none` ⟺ `binding = unknown` ⟺ `binding_strength = unknown`, sur **22 designs** ;
les **325** `false` sont **tous exprimés** (inv. §4). Trois colonnes marquent la même
partition.

**R1 : `nc_adjusted_expression`, et surtout pas `expression`.** Le piège est inscrit en toutes
lettres au gel et au protocole : **`expression` ne vaut jamais `none`** en R1 et porte `high`
pour **six** réplicats non exprimés, `medium` pour dix, `low` pour 146 (inv. §4). S'en servir
en manquerait seize, dont six indiscernables d'un design parfaitement exprimé. Équivalence sur
la bonne colonne : `nc_adjusted_expression = none` ⟺ `binding = unknown`, sur **162
réplicats**. Le README de R1 dit pourquoi : la brute est le chargement capteur, que la liaison
non spécifique gonfle ; la corrigée soustrait le contrôle négatif et recoupe par un dosage
indépendant (inv. §4 et §8). `nc_adjusted_expression` **n'existe pas en R2** (inv. §9) : le
code ne peut pas appliquer une règle unique sans distinguer les tours.

### Statut non établi — une seule règle, deux cas

La clause de l'étape A est élargie. La population d'évaluation est l'ensemble des designs dont
le statut de liaison est **ÉTABLI**. En sortent, par exclusion déclarée et chiffrée :

| cas | définition | R1 | R2 |
|---|---|---|---|
| **a** | non exprimés — aucune mesure | **55** | **22** |
| **b** | réplicats mesurés discordants — la mesure ne s'est pas reproduite | **20** | **aucun** |

**Motif commun** : dans les deux cas la question « ce design lie-t-il ? » n'a pas de réponse
expérimentale. `rang_fictif_interdit` et `exclusion_silencieuse_interdite` restent à `true`, et
le verdict porte **les deux effectifs séparément**, par tour et par colonne. Le contrôle de
distribution exclus/inclus compare désormais **chaque cas séparément** contre la population
incluse : les deux causes diffèrent et peuvent biaiser en sens opposés, les regrouper
masquerait l'un par l'autre.

**R2 n'est pas concerné par le cas b**, son étiquette vivant au design et ses 22 non exprimés
l'étant sur tous leurs réplicats (inv. §4 et §9). La ligne est tout de même rapportée, à zéro.

**Règle de concordance de R1** : tous réplicats non exprimés → cas a ; une partie seulement,
ou réplicats mesurés se contredisant sur la présence de liaison → cas b ; tous mesurés et
concordants → statut établi. La concordance porte sur la **présence** de liaison : `True` et
`weak` sont concordants entre eux, `False` opposé à l'un des deux est discordant. Les cinq
configurations de l'inventaire se répartissent sans reste (inv. §7).

### Sensibilité déclarée pour le cas b : majorité sur les réplicats mesurés

Étiquette majoritaire parmi les réplicats **mesurés**, les non exprimés ignorés au décompte ;
**égalité stricte → le design reste exclu**.

**Effet connu d'avance, et tiré de l'inventaire** : l'inventaire enregistre l'ensemble des
valeurs de `binding` des 20 designs comme exactement `{False, unknown}` (inv. §4 et §7). Leurs
réplicats mesurés ne portent donc que `False`, et la majorité les réintègre **tous en classe
négative, aucun en positif**. R1 : négative de 119 à **139**, positive inchangée à **8**,
population de 127 à **147**. R2 : inchangé.

**Les deux lectures du cas b sont figées maintenant**, avant de savoir lesquels des liants de
R1 seraient concernés. L'inventaire établit qu'aucun ne l'est, et c'est ce qui rend la variante
peu risquée ; mais la règle n'a pas été choisie au vu de ce fait — elle a été écrite, puis
confrontée à lui.

### Ce que les deux sensibilités déclarées permettront de vérifier

- **Seuil `kd` strict.** Si les deux lectures donnent des AUC proches, le résultat ne dépend
  pas de la convention de liaison, et c'est un argument de robustesse. Si elles divergent, la
  divergence est portée par les onze censures et le design en désaccord — **douze designs
  nommés et comptés** : le verdict pourra dire exactement d'où vient l'écart. La règle
  principale décide dans les deux cas.
- **Majorité sur le cas b.** Elle ajoute 20 designs à la seule classe négative de R1, **à
  leurs valeurs réelles de métrique et non à un rang fictif** : elle ne peut donc pas gonfler
  l'AUC par arithmétique, contrairement au pire rang retiré en 0.2.0. Son intérêt est de
  montrer si le verdict de R1 tient quand la classe négative croît de 17 % par des designs
  dont l'expression n'a pas été reproductible. Un écart important signalerait que ces 20
  designs ont des valeurs atypiques — ce que le contrôle de distribution mesure par ailleurs.

### Attestation de levée

Les points 1 et 2 sont levés **après** l'inventaire et **avant tout calcul**. Aucune AUC n'a
été calculée sur ce jeu à la date de levée, et le statut est demeuré `redaction` pendant toute
l'opération : la clause `ordre_impose` est satisfaite, et les deux points portent
`post_hoc: false`. Les trois points restants étant bloquants, le passage à `gele` reste fermé.

### Vérifications rendues

- `gel07[bloc] == gel08[bloc]` **vrai pour les trois blocs importés**, par comparaison simple.
- Empreinte du gel 07 épinglée : inchangée à
  `3b8f94a989d9f1a55cbf101baefa2ae8dd02814aee3b9c09a7655b8e72ad8ca2`, et égale à l'empreinte
  réelle du fichier.
- Empreinte du gel 08 inscrite à l'en-tête du `.md` égale à l'empreinte réelle du gel écrit :
  `88ea94f883c93c0e0f719407f8d9e8b3f51b6c5eac46282e58cb7749e5cc5079`.
- `sha256sum -c protocoles/08_validation_externe.sha256` passe ; versions concordantes à 0.3.0
  entre le gel et l'en-tête du document.
- `git diff` **vide** sur `protocoles/07_validation.md`, `protocoles/07_validation.gel.json`,
  `protocoles/07_validation.sha256` et `src/criblage/`.
- `statut = "redaction"` ; `en_attente` réduit à **trois** points — 3, 4 et 5 — tous
  bloquants ; `points_leves` porte les points 1 et 2 avec leur date, leur version de levée,
  leur bloc, leur source d'inventaire et le renvoi à la présente entrée.
- `scripts/08_valider_externe.py` n'est toujours pas créé.

Document, gel et `.sha256` sont mis à jour **dans un seul commit**, selon la règle du §0.

---

## 2026-11-29 — Protocole 08 en 0.4.0 : les cinq points levés, cinq témoins triviaux, et R1 déclaré sous-puissant

Gel 08 de **0.3.0 à 0.4.0**. Les points **3, 4 et 5** sont levés, un **point 6** est ajouté et
levé, et `en_attente` est désormais **vide**. Le statut reste **`redaction`** : le passage à
`gele` est une décision distincte, non prise ici. **Aucune AUC n'a été calculée.**

Même règle de sourçage qu'en 0.3.0 : tout effectif et tout nom de colonne renvoie à une section
de `journal/inventaire_adaptyv_egfr.md`. Rien n'a été redérivé des données.

### Ajout capital — cinq lignes de base triviales

La limite 2 de la version 0.3.0 disait que *rien, dans ce protocole, ne distingue une
performance d'un tri trivial sur une propriété grossière de la séquence*. **Elle cesse d'être
une limite.**

Cinq témoins, tous `obligatoire: true`, calculés depuis la colonne `sequence` (complète aux
deux tours, inv. §1.1 et §1.4), **bibliothèque standard seule, aucune installation** :
`longueur_sequence`, `fraction_hydrophobe` (AVILMFWY), `fraction_chargee` (DEKR),
`charge_nette_ph7` ((K+R)−(D+E), comptage entier), `fraction_aromatique` (FWY). Chacun reçoit
AUC, intervalle et métriques secondaires au même titre qu'une colonne évaluée, mais **aucun ne
reçoit de verdict** : ce sont des témoins à dépasser, pas des hypothèses à tester.

**Motif, et il vient de l'étape 7.** Sur `esr1`, les deux lignes de base triviales ont battu le
pipeline d'environ 0,095 d'AUC, et le verdict a dû écrire qu'une réussite ne pouvait pas être
attribuée à l'amarrage (`REPRISE.md` §9 ter). Un protocole qui ne compare qu'au hasard **ne
peut pas faire ce constat** : comparer au seul hasard aurait rendu cet exercice incapable de
reproduire le résultat le plus instructif de l'étape 7.

**Règle de lecture, descriptive et figée maintenant.** Une colonne *in silico* dont l'AUC ne
dépasse pas la meilleure des cinq ne démontre **aucun apport sur sa propre information**. Elle
ne modifie pas la règle de décision : une colonne peut être à la fois SEPARATION_ETABLIE et
sans apport démontré, et le verdict porte les deux mentions.

**Deux choix de méthode que je dois nommer.** D'abord, la statistique de comparaison est
`max(AUC, 1 − AUC)`, **sans orientation**. Les cinq témoins déclarent une direction nominale
mais portent tous `direction_non_predite: true` : aucune direction ne se défend *a priori*, et
en inventer une serait fabriquer une hypothèse biophysique pour les besoins du rapport. La
question posée à un témoin n'est pas « prédit-il la liaison ? » mais « l'information est-elle
déjà dans cette propriété grossière ? », et un confondant qui classe à l'envers est autant un
confondant. C'est **une règle différente** de celle du §8.2, et la différence est déclarée.
Son **biais est déclaré aussi** : prendre le maximum sur deux orientations est une sélection,
donc un témoin sans information lira au-dessus de 0,5 — vers 0,58 sur R1. Le biais est borné et
va dans le sens qui rend la comparaison **plus dure à passer** pour le pipeline ; c'est le sens
dans lequel on accepte de se tromper. En contrepartie, un témoin ne peut jamais être présenté
comme établissant une séparation. Ensuite, la comparaison **n'est pas appariée et n'a pas
d'intervalle**, alors que l'étape 7 enseigne que la comparaison pertinente est appariée. C'est
assumé : la règle est descriptive, et lui adosser un test créerait une seconde règle de
décision que le protocole s'interdit. L'absence est déclarée plutôt que comblée.

### Point 3 — deux listes de colonnes, arrêtées et jamais allongées

**R1 : 14 colonnes.** `pae_interaction`, `plddt`, et 12 colonnes HADDOCK 3 — les variantes
`_best` et `_mean` des six familles `bsa`, `desolv`, `elec`, `vdw`, `total`,
`composite_score`.

**R2 : 47 colonnes.** 4 AlphaFold2/ESM (`pae_interaction`, `plddt`, `iptm`, `esm_pll`), 14
colonnes DE-STRESS dans `binder_only`, 15 dans `with_egfr`, 14 colonnes Foldseek.

**`pae_interaction` compte pour DEUX colonnes**, `@R1` et `@R2`, et **il n'est déclaré aucun
socle commun**. Motif inscrit : l'inventaire établit que ce n'est pas la même grandeur — 2
modèles, 5 recyclages, sans gabarits en R1 contre 5 modèles, 3 recyclages, 3 graines, avec
gabarits en R2 (inv. §5). Même nom, même programme, paramètres différents : comparer les deux
AUC serait comparer deux homonymes. Idem pour `plddt` et `similarity_check`.

**Chaque colonne déclare SA population réelle**, par colonne et jamais globalement. DE-STRESS
manque 2 designs de R2, Foldseek en manque 9, et **la perte n'est pas symétrique** : 3,6 % des
positifs contre 2,2 % des négatifs (inv. §7). Rapporter une couverture globale masquerait
l'asymétrie — c'est la troisième forme du compteur fautif du §12 de `REPRISE.md`. Les témoins
`Cetuximab_scFv` et `Human_EGF`, tous deux positifs et dépourvus de métrique *in silico*, sont
automatiquement hors de toute population réelle : la classe positive de R2 compte **53** designs
évalués, non 55, et le verdict l'écrit.

**Exclusions déclarées, et toutes motivées** : les `*_std` HADDOCK (dispersions), les
`*_min`/`*_max` (extrêmes de l'agrégat, sans information au-delà de `_best` et `_mean`), les 19
sous-termes `rosetta_*` (composantes de la somme déjà évaluée — les garder aurait ajouté 38
colonnes), les colonnes constantes à 0, les `lddtfull_*` (listes, non scalaires), les
coordonnées d'alignement, et `evalue_swissprot`/`evalue_pdb` — dont l'inventaire relève que
l'étendue ne contient aucune valeur petite, incompatible avec une E-value : **écartée plutôt
que devinée**.

Deux exclusions méritent leur motif en propre. `similarity_check` est écartée aux deux tours et
rapportée en **covariable descriptive** : aucune direction ne se défend, et son absence est une
information (« aucun appariement trouvé ») et non une donnée manquante, de sorte que sa
population n'est pas comparable. Et les 21 `composition_*`, 8 `ss_prop_*`, plus `mass`,
`num_residues`, `charge` et `isoelectric_point` sont écartées **des colonnes du pipeline** :
ce sont exactement des propriétés grossières de la séquence, c'est-à-dire le rôle que tiennent
désormais les témoins triviaux. Les ranger du côté du pipeline aurait fait passer un confondant
pour un résultat.

**Multiplicité : l'espérance de franchissements fortuits est inscrite.** Le gel refuse toute
correction, et le motif reste cohérent. Mais l'absence de correction ne dispense pas de dire
combien de franchissements le hasard produit : **0,70 en R1 et 2,35 en R2** sous l'hypothèse
nulle, inscrits avant tout calcul. Sans ce chiffre, deux ou trois colonnes franchissant en R2
se liraient comme un résultat alors que c'est l'espérance. Le chiffre ne devient pas un seuil.

### Point 4 — clos, et quantifié plutôt que déclaré

Aucun dépôt ne contient de matrice design × design, et les quatre métriques chimiques restent
retirées. L'analogue envisagé **n'est donc pas construit** ; le point est clos par une mesure de
substitution, descriptive et obligatoire : **similarité de Jaccard sur les ensembles de
3-mers**, sans alignement et sans dépendance, **seuil figé à 0,50**.

Motif du seuil : 8 000 trimères possibles contre une centaine portés par une séquence de 100
résidus, donc un recouvrement attendu faible entre séquences non apparentées ; 0,50 désigne des
variantes à quelques positions près. Le verdict rapporte, par tour, le nombre de designs ayant
au moins un voisin au seuil, en valeur, en proportion et par classe — **et, indépendamment de
tout seuil, les quantiles de la similarité maximale au plus proche voisin**, pour que le seuil
unique ne soit pas le seul résultat et que, s'il était mal placé, les quantiles le montrent sans
qu'il faille le déplacer.

**Ce qu'elle est** : un indicateur de proximité de composition locale, non une identité
d'alignement — tolérante aux indels, aveugle à l'ordre. **Ce qu'elle chiffre** : l'optimisme de
l'IC, le bootstrap rééchantillonnant des designs quasi identiques comme s'ils étaient
indépendants. **Aucune pondération de l'AUC n'en découle** : corriger exigerait de fixer un
regroupement dont le seuil changerait le chiffre rapporté, soit exactement ce que le point 4
interdisait. La redondance passe de « non mesurée » à « mesurée et non corrigée ».

### Point 6 ajouté — puissance, avant tout calcul

Le calcul **ne touche aucune colonne** : il ne dépend que des effectifs par classe. Méthode
déclarée : résolution de `A − 1,645·SE(A) = 0,5` avec l'erreur type de Hanley et McNeil, même
niveau et même unilatéralité que le bloc d'incertitude hérité, qui reste seul à produire les
bornes du verdict.

| tour | lecture | n₊ | n₋ | AUC min. détectable |
|---|---|---|---|---|
| R1 | règle principale | 8 | 119 | **0,6769** |
| R1 | sensibilité `kd` strict | 5 | 122 | 0,7172 |
| R1 | sensibilité majorité cas b | 8 | 139 | 0,6764 |
| R1 | les deux sensibilités | 5 | 142 | 0,7168 |
| R2 | règle principale | 55 | 325 | **0,5707** |
| R2 | sensibilité `kd` strict | 46 | 334 | 0,5765 |

**Limite de la méthode, déclarée** : l'approximation est asymptotique et, à 8 ou 5 positifs,
peu fiable ; la borne bootstrap sera probablement **plus basse**. Le sens de l'écart est donc
connu — le seuil de R1 est plutôt optimiste, et la sous-puissance réelle est au moins celle
annoncée.

**R1 est déclaré SOUS-PUISSANT**, rapporté pour complétude, et son NON_ETABLIE se lit comme un
manque d'effectif tant que l'AUC observée reste sous le seuil. Une colonne à 0,65 sur R1 — un
classeur honorable — ressortira NON_ETABLIE sans que ce résultat porte aucune information.
**R2 porte l'exercice**, et le gel l'écrit avant de voir le moindre chiffre, pour que ce ne soit
pas un choix fait après coup en faveur du tour le plus favorable. R1 n'est pas écarté pour
autant : la largeur de son IC est le résultat.

**Un couple d'effectifs demandé n'existait pas.** La consigne demandait « R1 8/119 et 5/139 ».
Le couple 5/139 ne correspond à **aucune lecture déclarée** : 5 positifs va avec 122 négatifs
(sensibilité `kd` seule, les 2 censurés et le design à 2,29e-5 passant en négatif), et 139
négatifs va avec 8 positifs (sensibilité de majorité). Les quatre lectures de R1 sont donc
calculées séparément, et la combinaison des deux sensibilités — **5/142** — est inscrite à la
place du couple demandé. La note est portée au gel.

### Point 5 — manifeste écrit

`data/reference/adaptyv_egfr/MANIFESTE.json` est **écrit**. Quatorze champs arrêtés, portant les
deux URL et les deux commits épinglés, le caractère superficiel des clones, le régime
ODbL/Apache 2 avec l'obligation de mention de provenance, les empreintes SHA-256 des quatorze
fichiers inventoriés, la définition du liant, les effectifs par tour et par classe **sous chaque
lecture**, les exclusions **par cas a et cas b séparément**, et la source des deux repères
historiques.

**Il ne contient aucun résultat** : ni AUC, ni intervalle, ni verdict. Un manifeste qui porterait
un résultat cesserait d'être une description de la source.

**Deux réserves y sont inscrites plutôt que tues.** Les deux taux de touche **ne figurent dans
aucun fichier acquis** : ils viennent de la communication des organisateurs, non du jeu
distribué — ce qui est précisément pourquoi ils restent `repere_historique`. Et le manifeste est
le **seul** fichier que le projet écrit sous `data/reference/adaptyv_egfr/` ; les deux clones
sont restés intacts sur leurs commits épinglés, vérifié après écriture.

### Limites renumérotées et tenues à jour

La liste du §10 passe à **dix limites numérotées sans doublon ni saut**. Deux anciennes limites
sont devenues des mesures et figurent sous leur forme nouvelle plutôt que supprimées : le
contrôle de trivialité existe mais reste faible (descriptif, non apparié, statistique biaisée
vers le haut), et la redondance est mesurée mais non corrigée. **La limite la plus sérieuse
n'est plus l'absence de contrôle de trivialité : c'est la sous-puissance de R1**, et elle est
désormais chiffrée.

### Vérifications rendues

- `gel07[bloc] == gel08[bloc]` **vrai pour les trois blocs importés**, par comparaison simple.
- Empreinte du gel 07 épinglée : inchangée à
  `3b8f94a989d9f1a55cbf101baefa2ae8dd02814aee3b9c09a7655b8e72ad8ca2`, et égale à l'empreinte
  réelle du fichier.
- Empreinte du gel 08 inscrite à l'en-tête du `.md` égale à l'empreinte réelle :
  `305ac66443a86240772cf5e099ad335d7b1caf86d8f0f9196f978858c1f1128f`.
- `sha256sum -c protocoles/08_validation_externe.sha256` passe ; versions concordantes à 0.4.0.
- `git diff` **vide** sur `protocoles/07_validation.md`, `protocoles/07_validation.gel.json`,
  `protocoles/07_validation.sha256` et `src/criblage/`.
- Les deux clones `r1` et `r2` sont intacts sur leurs commits épinglés, arbre de travail propre.
- Liste des limites du §10 : **numérotée 1 à 10, sans doublon ni saut**, vérifié par script.
- `en_attente` est **vide** ; `points_leves` porte **six** points, tous `post_hoc: false`.
- `statut = "redaction"`. `scripts/08_valider_externe.py` n'est toujours pas créé.

Document, gel, `.sha256`, manifeste et journal sont mis à jour **dans un seul commit**.

---

## 2026-11-29 — Protocole 08 en 0.5.0 : quatorze sommes non normalisées, et la barre des témoins est au seuil de détectabilité

Gel 08 de **0.4.0 à 0.5.0**. Deux additions. `en_attente` reste **vide**, les six points restent
levés avec `post_hoc: false`, le statut reste **`redaction`**. **Aucune AUC calculée.**

### Addition 1 — la normalisation par la longueur touche quatorze colonnes, pas une

La version 0.4.0 signalait qu'`esm_pll` n'est pas normalisée et laissait le témoin
`longueur_sequence` l'exposer. **Cela ne suffisait pas** : on savait qu'il y avait un confondant
sans savoir ce qui reste quand on le retire. Chaque somme non normalisée reçoit donc une colonne
**dérivée**, évaluée et rapportée **avec** sa brute. La brute répond « ce classeur classe-t-il »,
la dérivée répond « classe-t-il encore une fois la longueur retirée ».

**Et la recherche demandée a trouvé quatorze colonnes, dont douze en R1.** C'était la plus
grosse omission de la 0.4.0 : le confondant y était déclaré pour `esm_pll` seule alors qu'il
touchait surtout R1, où **douze des quatorze colonnes distribuées** sont des sommes non
normalisées.

| famille | colonnes | pourquoi extensive |
|---|---|---|
| HADDOCK `vdw`, `elec`, `desolv`, `total`, `composite_score` | 10 | énergies d'interaction, sommes sur les paires d'atomes |
| HADDOCK `bsa` | 2 | surface enfouie |
| Foldseek `bits_swissprot`, `bits_pdb` | 2 | score de bits, croît avec l'alignement |
| ESM `esm_pll` | 1 | PLL non normalisée, somme sur les positions |

**Vérifiées et non concernées** : `pae_interaction` et `plddt` sont des moyennes ; `iptm`,
`fident_*`, les trois `*tmscore_*`, `lddt_*` et `prob_*` sont bornées dans [0, 1] ; les familles
`budeff_*_per_aa`, `evoef2_*_per_aa`, `rosetta_total_per_aa` et `hydrophobic_fitness_per_aa`
portent la normalisation **dans leur nom** ; `packing_density` est une densité ;
`aggrescan3d_avg_value` est une moyenne et les `min`/`max` sont des extrêmes, non des sommes.

**Dénominateur : `len(sequence)`, et non `num_residues`.** Écart à la consigne, déclaré, et
**vérifié sans conséquence numérique** : `num_residues` de `destress_binder_only.csv` égale
`len(sequence)` pour les 400 designs où les deux existent, **sans un seul désaccord**, et ni
l'une ni l'autre n'a de valeur manquante. Le choix ne change donc aucune valeur et ajoute deux
designs de couverture. Trois motifs : c'est le dénominateur **exact du témoin** contre lequel on
déconfond ; `sequence` est **complète aux deux tours** quand `num_residues` n'existe qu'en R2 et
n'y couvre que 400 designs sur 402, ce qui n'aurait fourni **aucun dénominateur à R1** ; et la
PLL d'ESM2 est une somme sur les positions de la séquence, non sur les résidus résolus d'une
structure. À ne pas confondre avec le `num_residues` de `with_egfr`, qui compte les résidus du
**complexe**, de 634 à 871, et dont l'emploi aurait été une faute.

**Deux réserves inscrites plutôt que les familles écartées.** `bsa` est une **surface** : elle
croît plus lentement qu'un compte de résidus, donc la division par la longueur **sur-corrige**,
et la paire borne l'effet de taille au lieu de l'éliminer. `bits` serait mieux normalisée par la
longueur d'alignement `alnlen_*` ; le gel retient quand même `len(sequence)` pour garder un
dénominateur unique, celui du témoin. L'exclusion de ces familles aurait laissé un confondant
non mesuré ; la sur-correction est déclarée.

**Comptes et multiplicité mis à jour.** R1 passe de 14 à **26** colonnes, R2 de 47 à **50**.
L'espérance de franchissements fortuits passe de 0,70 et 2,35 à **1,30 et 2,50**. La hausse est
le prix de la déconfusion, inscrite dans le même mouvement que les colonnes qui la causent :
on ne gagne pas un contrôle de confondant sans payer en multiplicité.

**Une dépendance déclarée en passant.** Les espérances restent **exactes sous dépendance** —
l'espérance d'une somme est la somme des espérances. C'est la **variance** du nombre de
franchissements qui dépend de la corrélation, et celle-ci est forte : une brute et sa dérivée
portent sur la même grandeur, `_best` et `_mean` sur le même agrégat, et les deux fichiers
DE-STRESS partagent 15 noms. Le nombre observé sera plus dispersé que sous indépendance : voir
plusieurs franchissements d'un coup est plus probable, **et moins informatif**. La variance n'est
pas chiffrée, et l'absence est déclarée plutôt que comblée par une hypothèse fausse.

### Addition 2 — la lecture est asymétrique, et la coïncidence trouvée est structurelle

La barre des témoins est gonflée **deux fois** : par la statistique sans orientation, déjà
chiffrée en 0.4.0, et par le **choix du meilleur des cinq**, qui ne l'était pas. Les deux
durcissent la comparaison pour le pipeline, ce qui est le bon sens, mais la conséquence sur la
lecture est asymétrique et s'inscrit avant tout calcul :

- une colonne qui **dépasse** la meilleure ligne de base est un **résultat fort**, la barre étant
  conservatrice et franchie malgré deux gonflements défavorables ;
- une colonne qui **ne la dépasse pas** est un **résultat affaibli par le gonflement de la
  barre**, et **ne démontre pas** l'absence d'apport. Le verdict écrit « n'a pas dépassé une
  barre conservatrice », et il lui est **interdit** d'écrire « ne démontre aucun apport » sans
  cette réserve.

**La formulation de la 0.4.0 est corrigée.** Elle disait « ne démontrant aucun apport sur sa
propre information », ce qui présentait **un échec à franchir une barre gonflée comme une
démonstration d'absence**. C'est l'erreur symétrique de celle que la 0.2.0 a corrigée sur le
pire rang, et elle venait de moi.

**Espérance du maximum des cinq témoins sous absence d'information.** Méthode : sous H₀ la
statistique sans orientation vaut `0,5 + |AUC − 0,5|`, approchée par une demi-normale d'échelle
σ ; l'espérance du maximum de *k* telles variables indépendantes vaut `σ · E[max de k |Z|]`,
calculée par intégration numérique de `1 − (2Φ(x) − 1)^k` — 0,79788 pour *k* = 1 et **1,56983**
pour *k* = 5. σ est pris par Hanley et McNeil, comme au bloc de puissance.

| tour | lecture | σ sous H₀ | un témoin | max des cinq, borne |
|---|---|---|---|---|
| R1 | règle principale | 0,1059 | 0,5845 | **0,6662** |
| R1 | sensibilité `kd` strict | 0,1322 | 0,6055 | 0,7075 |
| R2 | règle principale | 0,0421 | 0,5336 | **0,5661** |
| R2 | sensibilité `kd` strict | 0,0455 | 0,5363 | 0,5714 |

**C'est une borne supérieure.** L'indépendance des cinq témoins est **fausse**, et dans le sens
qui gonfle le chiffre : `fraction_hydrophobe` et `fraction_aromatique` partagent F, W et Y **par
construction**, `fraction_chargee` et `charge_nette_ph7` partagent D, E, K et R, et toutes les
fractions sont liées à la longueur par leur dénominateur. Le maximum de cinq variables corrélées
a une espérance **inférieure**. Le chiffre est un plafond.

**À huit positifs le chiffre n'est pas fiable, et c'est dit plutôt que masqué.**
L'approximation normale ne vaut pas à 8 positifs : la statistique *U* y est fortement discrète,
sa loi nulle irrégulière, ses queues non normales. Le 0,6662 de R1 est une **indication d'ordre
de grandeur**. Ce qui est inscrit pour R1 est donc la **borne qualitative**, qui ne dépend pas de
la précision : *sous bruit pur, la barre des cinq témoins de R1 se situe au voisinage de l'AUC
minimale détectable du tour* — 0,666 contre 0,677. Aucune précision supplémentaire ne changerait
cette conclusion. Le chiffre de R2, à 55 positifs, est raisonnablement fiable.

**Et la coïncidence n'est pas propre à R1 : elle est structurelle.** L'AUC minimale détectable
vaut ≈ `0,5 + 1,645σ` ; l'espérance du maximum de cinq témoins indépendants vaut
`0,5 + 1,570σ`. **Le rapport est 0,954 quel que soit σ**, et c'est vérifié sur R2 : 0,5661 contre
0,5707. La barre des témoins sous bruit pur se situe donc, par construction, **juste sous le
seuil de détectabilité**.

**La conséquence s'écrit sans détour, et elle me coûte quelque chose : sous l'hypothèse nulle, la
comparaison aux témoins n'ajoute presque rien en sévérité à la règle de décision.** Ce que
j'avais présenté en 0.4.0 comme un durcissement de la barre n'en est pas un dans le cas nul. Ce
que les témoins ajoutent est ailleurs, et c'est réel : ils deviennent informatifs exactement
quand ils portent un **vrai** signal — le cas plausible, non le cas nul. Sur `esr1`, à l'étape 7,
les lignes de base triviales atteignaient **0,89** d'AUC et battaient le pipeline de 0,095. C'est
contre ce cas-là qu'elles protègent, et c'est pourquoi elles restent obligatoires.

Ni le chiffre ni la borne ne deviennent un seuil : il est interdit de retrancher la barre sous
bruit de la barre observée, ou de déclarer qu'une colonne a « quasiment dépassé » les témoins.

### Vérifications rendues

- `gel07[bloc] == gel08[bloc]` **vrai** pour les trois blocs importés, par comparaison simple.
- Empreinte du gel 07 épinglée inchangée à
  `3b8f94a989d9f1a55cbf101baefa2ae8dd02814aee3b9c09a7655b8e72ad8ca2` et égale à l'empreinte réelle.
- Empreinte du gel 08 au `.md` égale à l'empreinte réelle :
  `3124c391ff357d0689bb948bb7828e053d5c821329efed3e17f7d3329bb3c04a`.
- `sha256sum -c` passe ; versions concordantes à **0.5.0**.
- `git diff` **vide** sur l'étape 7 et `src/criblage/` ; clones `r1` et `r2` intacts.
- Limites du §10 : **numérotées 1 à 11, sans doublon ni saut** — un doublon créé par l'insertion
  a été détecté par le script et corrigé avant le commit.
- `en_attente` vide ; `points_leves` porte six points, tous `post_hoc: false` ; statut
  `redaction`.
- **Cohérence du compte de colonnes entre le gel, le `.md` et l'espérance** : gel R1 = 26 =
  2 + 12 + 12 et R2 = 50 = 4 + 14 + 15 + 14 + 3, mêmes nombres au `.md`, et espérances
  26 × 0,05 = 1,30 et 50 × 0,05 = 2,50 aux deux endroits.
- `scripts/08_valider_externe.py` n'est toujours pas créé.

Document, gel, `.sha256` et journal sont mis à jour **dans un seul commit**.

---

## 2026-11-29 — Protocole 08 en 0.6.0 : R1 ne rend aucun verdict, et le script écrit révèle neuf ambiguïtés

Gel 08 de **0.5.0 à 0.6.0**. Une décision, puis l'écriture de
`scripts/08_valider_externe.py`. Statut toujours **`redaction`**, `en_attente` vide, six points
levés. **Aucun calcul d'AUC, aucune exécution au-delà du contrôle de statut.**

### Décision — aucune colonne de R1 ne reçoit de verdict

Ni SEPARATION_ETABLIE, ni NON_ETABLIE. Les **26** colonnes évaluées de R1 et ses **5** témoins
reçoivent AUC, intervalle de confiance et population réelle, tous rapportés ; le champ de verdict
par colonne y vaut `SANS_VERDICT`. C'est le régime déjà prévu pour les témoins, étendu au tour
entier. **R2 conserve ses verdicts par colonne**, et le périmètre de `regle_decision` est
restreint à R2 sans que son contenu change.

**Motif.** Avec 26 colonnes, un seuil de détectabilité à **0,677** et une espérance de **1,30**
franchissement fortuit, R1 produit par hasard plus de franchissements qu'il n'en peut produire
par signal. Un franchissement observé y est plus probablement du bruit qu'un résultat, et des
verdicts par colonne y seraient trompeurs **quelle que soit leur formulation** : une mention de
sous-puissance à côté d'un SEPARATION_ETABLIE ne corrige pas ce que le mot *établi* affirme.
Mieux vaut ne pas rendre de verdict que d'en rendre un qu'il faut aussitôt retirer.

**Réduire la liste a été examiné et écarté** : aucun sous-ensemble n'a de principe de sélection
indépendant du résultat. Réduire à `pae_interaction` et `plddt` serait un choix d'autorité ;
réduire aux colonnes HADDOCK, arbitraire ; et toute réduction fondée sur ce que les colonnes
mesurent revient à préjuger de laquelle sépare. Le problème n'est de surcroît pas résolu par la
réduction : **à 8 liants, même une seule colonne demanderait 0,677 pour être détectable.**

R1 rapporte en outre le nombre de colonnes dont l'**AUC ponctuelle** dépasse 0,677, **à côté** de
l'espérance de 1,30, avec la mention que **ce compte n'est pas informatif**. Les deux nombres
sont rapportés ensemble ou pas du tout.

**Ce que la décision n'autorise pas** : R1 ne pourra pas, après calcul, recevoir de verdicts au
motif qu'une colonne y aurait bien séparé. Elle est prise avant tout calcul, porte sur la
puissance du tour et non sur ce que ses colonnes donneront, et un résultat élevé ne la rouvre
pas. Même forme de clôture que le §9 bis pour l'étape 6 : rendre impossible plutôt qu'interdire.

**Ce qu'elle ne dit pas** : que R1 serait sans valeur. Il est rapporté en entier, et la largeur
de son intervalle est un résultat. Elle coûte cependant la moitié du matériau : **sur deux tours
acquis, un seul rend des verdicts**, et la limite 2 du §10 le dit.

### Script écrit, jamais exécuté au-delà du contrôle de statut

`scripts/08_valider_externe.py`. Bibliothèque standard et modules du projet seuls, aucune
installation. Réutilise `auc_mann_whitney`, `logauc`, `enrichissement`, `bedroc`,
`verifier_coherence_de_signe` et la couche d'incertitude de l'étape 7 **sans les modifier**, et
n'appelle ni `agreger_par_parente` ni `normaliser_etats`. Le `.xlsx` de R1 est lu par `zipfile` +
`xml.etree`, faute de lecteur dans l'environnement.

Les quatre contrôles sont implémentés dans l'ordre demandé. **Seul comportement vérifié**, et le
seul autorisé à ce stade : le gel étant en `redaction`, le script sort en **`GEL_PROVISOIRE`,
code retour 6**. Rien d'autre n'a été exécuté.

### Neuf ambiguïtés du gel, remontées et NON tranchées

Aucune n'est comblée par un choix implicite dans le code : le script laisse un
`TODO(AMBIGUITE-nn)` nommé et **refuse en `CONFIGURATION`** après les contrôles du §0, plutôt que
de décider à la place du protocole. Tant qu'elles ne sont pas amendées, il ne calcule rien même
gel gelé. C'est maintenant qu'un amendement est légitime.

| # | Clause | Ce qui manque |
|---|---|---|
| 01 | §8.2 : `verifier_coherence_de_signe` « avant tout calcul de métrique » | la fonction de l'étape 7 **prend l'AUC en argument** : elle ne peut pas précéder son calcul. Le gel doit dire si « avant tout calcul » vise les secondaires seules ou exige un contrôle de signe indépendant de l'AUC |
| 02 | `metriques_secondaires: logauc_0.1pct` | le nom se lit « logAUC à 0,1 % » ; la fonction de l'étape 7 n'a pas de paramètre de borne, applique la définition DUD-E (borne 0,001, trois décades) et rend un **pourcentage ajusté dont le hasard vaut 0**, non une AUC dont le hasard vaut 0,5. Nom et grandeur ne concordent pas |
| 03 | `traitement.cle_identite` = `sha256_sequence_aa_majuscules` | toutes les jointures réelles passent par `name` (et `design_name` dé-suffixé). Le gel ne dit pas laquelle fait foi pour apparier un design à ses métriques, ni quoi faire si elles désaccordent |
| 04 | `sorties.champs` exige une `graine` | le gel 08 ne déclare **ni valeur ni liste de valeurs admises**, alors que la règle du projet n'admet `--graine` que parmi des valeurs déclarées |
| 05 | `controle_obligatoire_distribution_exclus_inclus` | « comparer la distribution » **ne nomme aucune statistique**. Quantiles ? moyenne et écart type ? décalage ? Le choix change ce que le verdict affiche |
| 06 | témoins : « AUC et intervalle au même titre », comparaison sur `max(AUC, 1−AUC)` | le gel ne dit pas **laquelle des deux grandeurs reçoit l'intervalle**. L'IC d'une AUC et l'IC d'un maximum sur deux orientations ne sont pas le même objet |
| 07 | redondance : designs ayant « au moins un voisin » ≥ 0,50 | le gel ne dit pas si le **voisin** doit appartenir à la population d'évaluation, ou si un design exclu compte comme voisin |
| 08 | registre de discipline | l'étape 7 impose au §10.6 une déclaration préalable à `journal/evaluations.md`. Le gel 08 est hors étalonnage et **ne mentionne ni le registre ni `declarer_evaluation.py`** : il ne dit pas si un passage de l'étape 8 doit y être inscrit |
| 09 | §0, liste des contrôles | le §0 énumère (1) empreinte du gel, (2) refus de statut, (3) jamais de résultat partiel, (4) empreinte du document. Le **contrôle d'intégrité des données contre le manifeste n'y figure pas**, alors que `substitution_silencieuse_interdite` et `echec_si_source_introuvable` l'exigent, et que « jamais de résultat partiel » n'est pas un contrôle ordonné mais une propriété de `executer` |

Les trois plus conséquentes sont **03**, **04** et **05** : la clé de jointure détermine quels
designs sont appariés à quelles métriques ; l'absence de graine déclarée empêche toute
reproductibilité du bootstrap, que la première règle de travail du projet exige ; et le contrôle
de distribution est obligatoire mais sans statistique nommée, donc inexécutable. **02** et **06**
portent sur ce que le verdict affiche, **01**, **07** et **09** sur l'ordre et le périmètre des
contrôles, **08** sur une obligation de consignation que le gel n'a ni reprise ni écartée.

### Vérifications rendues

- `gel07[bloc] == gel08[bloc]` **vrai** pour les trois blocs importés, par comparaison simple.
- Empreinte du gel 07 épinglée inchangée et conforme au fichier.
- Empreinte du gel 08 au `.md` égale à l'empreinte réelle :
  `d69e4458aac599cf89648903607baa880ba719d0acc278c55e445d0e04f299e9`.
- `sha256sum -c` passe ; versions concordantes à **0.6.0**.
- `git diff` **vide** sur l'étape 7 et `src/criblage/` — la couche réutilisée n'est pas touchée.
- Clones `r1` et `r2` intacts ; aucune écriture sous `data/` à ce commit.
- Limites du §10 numérotées sans doublon ni saut ; `en_attente` vide ; six points `post_hoc:
  false` ; statut `redaction`.
- **`python -I scripts/08_valider_externe.py` sort en code 6, `GEL_PROVISOIRE`.** C'est le seul
  comportement vérifié.

Document, gel, `.sha256`, script et journal sont mis à jour **dans un seul commit**.

---

## 2026-11-30 — Protocole 08 en 0.7.0 : les neuf ambiguïtés amendées, dont une qui était mon erreur

Gel 08 de **0.6.0 à 0.7.0**. Les neuf clauses sous-spécifiées remontées à l'étape C1 sont
amendées, le script est mis en conformité et **ne porte plus aucun `TODO(AMBIGUITE-nn)`**.
Statut toujours **`redaction`**, `en_attente` vide, six points levés. **Aucun calcul, aucune
exécution au-delà du contrôle de statut.** Ni `protocoles/07_validation.*` ni aucun module de
`src/criblage/` n'est touché.

### 01 — cohérence de signe : la clause était irréalisable, c'est elle qui est corrigée

La version 0.6.0 exigeait `verifier_coherence_de_signe` « avant tout calcul de métrique ». La
fonction de l'étape 7 **prend l'AUC en argument** : elle ne peut pas précéder son calcul.
**C'est la clause qui est corrigée, non la fonction** — l'étape 7 est gelée depuis le
2026-09-25.

Nouvelle règle : la vérification porte sur l'**AUC brute** et précède tout **intervalle**, tout
**verdict** et tout **report**. Ordre imposé : orientation, AUC, contrôle de signe, puis — *si
et seulement si* il passe — bootstrap, intervalles, secondaires, verdict. Un échec **bloque la
colonne** : aucun intervalle, aucune secondaire, aucun verdict, colonne **nommée au verdict**,
sortie en code non nul.

### 02 — logauc : la borne était juste, et mon signalement était une erreur de lecture

Lecture du code demandée, faite : **`LOGAUC_BORNE = 0.001`** dans
`src/criblage/validation/metriques.py`, avec `LOGAUC_DECADES = 3.0` et
`LOGAUC_HASARD_PCT = 14.462`. Soit **0,1 %**.

**`logauc_0.1pct` porte donc déjà la borne réelle** : « 0.1pct » désigne la **borne inférieure
d'intégration**, non un logAUC « à 0,1 % ». **Aucun renommage n'a lieu**, et le retrait de la
métrique — que l'amendement prévoyait si la borne n'était pas établissable — n'a pas lieu non
plus. Le glossaire du gel 07 documentait déjà la convention, dans ces termes : « logAUC ajusté
sur trois décades, borne 0,001 ».

**Mon signalement de l'étape C1 était donc une erreur de lecture de ma part, et non un défaut du
gel.** Je l'avais présenté comme une discordance entre le nom et la grandeur ; il n'y en avait
pas. L'erreur est consignée au gel plutôt que corrigée en silence, parce qu'un signalement
infondé use la crédibilité des huit autres — c'est exactement le §12 de `REPRISE.md` sur les
limites excessives.

La seconde moitié du point tenait, et elle est inscrite : la grandeur rendue est un
**pourcentage ajusté dont le hasard vaut 0**, non une AUC. **La règle de décision du §6 ne s'y
applique donc jamais** ; lui appliquer le seuil de 0,5 serait une faute d'unité. Rapportée de
façon descriptive. Inscrit au passage : sur R1, l'**EF à 0,5 % retient un seul design**
(`ceil(0,005 × 127) = 1`) et sa valeur ne distingue rien — dit d'avance plutôt que découvert au
verdict.

### 03 — deux clés, et le gel les confondait

**Jointure : `name`.** C'est elle, et elle seule, qui apparie un design à ses métriques. La
colonne de jointure de chacun des dix fichiers est inscrite au gel, et la **règle de
dé-suffixage est écrite en entier** : un seul dé-suffixage autorisé, le suffixe littéral
`_chainA` en fin de `design_name` dans `destress_binder_only.csv`, rien d'autre. Aucune
correspondance approchée, aucune normalisation de casse, aucun rapprochement par préfixe ; un
identifiant qui ne s'apparie pas exactement est traité comme **absent**.

**Identité : `sha256_sequence_aa_majuscules`.** Elle **ne joint rien** ; elle **détecte** les
doublons de séquence sous des noms différents. **Deux noms de même séquence ne sont jamais
fusionnés en silence** : le cas est compté, rapporté, et **versé à la mesure de redondance** —
une paire de séquence identique est le cas limite d'un Jaccard de 1,0. Motif du refus de
fusion : ce sont deux observations expérimentales, exprimées et mesurées séparément, et les
réduire à une retirerait une mesure réelle. Analogue direct du refus, à l'étape 7, de
dédupliquer par squelette InChIKey ce que DUD-E distribue.

Les **deux comptes** sont rapportés **y compris et surtout quand ils valent zéro** : collisions
de nom (attendu 0 ; non nul ⇒ `CONFORMITE`, la clé cessant d'être une clé) et collisions de
séquence (attendu 0 ; non nul **non fatal** dans une seule classe).

### 04 — graine : le plus urgent

**`graine = 20261129`, seule valeur admise**, toute autre exigeant une entrée de journal
préalable. Jusqu'ici `sorties.champs` exigeait une graine au verdict **sans que le gel en
déclare aucune** : aucun passage n'aurait été reproductible, ce qui contredit la première règle
de travail du projet avant même le premier calcul.

**Dérivation par colonne**, inscrite en formule :

```
graine_colonne = int.from_bytes(
    sha256(f"{graine}|{tour}|{nom_de_colonne}".encode("utf-8")).digest()[:8], "big"
) % 2147483647
```

Le nom employé est celui **rapporté au verdict** — `pae_interaction@R1`,
`packing_density@binder_only`, `esm_pll_par_residu`. Motif : sans cette dérivation, ajouter ou
retirer une colonne, ou changer l'ordre de parcours, **modifierait les intervalles de toutes les
suivantes**, et une liste de colonnes figée ne suffirait pas à les figer.

Conséquence inscrite pour ne pas être prise plus tard pour un défaut : une même colonne sous
deux lectures de la classe positive reçoit la **même** graine, le triplet ne portant pas la
lecture — les deux lectures partagent ainsi le même tirage sur les designs communs.

### 05 — contrôle de distribution : la statistique est nommée

`n`, médiane, Q1, Q3, min, max **sur les exclus et sur les inclus**, pour chaque colonne et pour
**le cas a et le cas b séparément**, plus un décalage normalisé
`(mediane_exclus − mediane_inclus) / iqr_inclus`. Si `iqr_inclus` vaut zéro, le décalage est
rendu à `null` avec son motif — **pas** remplacé par une autre normalisation.

**Robuste et non moyenne/écart type** : effectifs faibles (22 exclus au cas a en R2, 55 et 20 en
R1) et distributions possiblement dissymétriques — `esm_pll` s'étend de −603 à −7,6, allure
d'une queue lourde. **Aucune valeur-p, aucun test, aucun pouvoir décisionnel.** En R2 le cas b
est vide : rendu avec `n = 0` et le reste à `null`, **plutôt que la ligne omise**.

### 06 — témoins : deux objets, deux traitements

L'**AUC** du témoin reçoit l'intervalle bootstrap, comme toute colonne. La statistique
**`max(AUC, 1−AUC)`** est rendue en **valeur ponctuelle seule, sans intervalle** : le bootstrap
de l'AUC **n'est pas la loi de cette sélection**, et le lui prêter sous-estimerait sa dispersion
exactement là où elle est la plus grande, près de 0,5. La comparaison du §5.2 emploie la valeur
ponctuelle — ce que le gel disait déjà en déclarant la comparaison sans intervalle.

### 07 — voisinage : les deux mesures

**Principale** : paires **uniquement** entre designs de la population d'évaluation, le voisin
devant lui aussi en faire partie. Motif : c'est l'indépendance **de cette population** qui
affecte l'intervalle, le bootstrap ne rééchantillonnant que les designs évalués.
**Secondaire** : paires sur **tous** les designs distribués du tour, exclus compris, qui décrit
**le jeu** et ne se déduit pas de la précédente. Les deux au verdict, jamais l'une à la place de
l'autre.

### 08 — registre de discipline : obligation adoptée

L'obligation du §10.6 de l'étape 7 est **adoptée**, explicitement **malgré le statut hors
étalonnage**. Chaque passage est déclaré **préalablement** à `journal/evaluations.md` avec la
version du gel, les empreintes, la graine et le tour. Motif : **déclarer un passage avant de le
lancer ne dépend pas de l'étalonnage** — ce que la déclaration empêche, c'est de lancer
plusieurs passages et de ne consigner que celui qui arrange, et ce risque existe à l'identique
ici. La clause protège contre une pratique, non contre une catégorie de cible.

La séparation des rôles est conservée : **le script ne doit pas écrire sa propre autorisation.**
Il **lit** le registre et refuse en `DISCIPLINE` si le passage n'y est pas déclaré. L'adoption
ne fait pas entrer ce jeu dans le bloc `cibles` du gel 07 et ne touche pas à `hors_etalonnage` :
c'est une **discipline de consignation**, rien de plus.

### 09 — les quatre contrôles du §0, ordonnés

Liste amendée en quatre contrôles **ordonnés** : empreinte du gel contre celle inscrite au
`.md` ; refus si `statut != "gele"` en `GEL_PROVISOIRE` ; empreinte du `.md` contre le
`.sha256` ; **empreintes des fichiers de données contre le manifeste**. Ce quatrième était
absent de la liste alors que `echec_si_source_introuvable` et
`substitution_silencieuse_interdite` l'exigent.

« Jamais de résultat partiel silencieux » **sort de la liste numérotée** : c'est une **propriété
générale du point d'entrée**, assurée par `executer`, qui refuse toute sortie en 0 sans
`Conclusion`. La compter comme contrôle ordonné laissait croire qu'elle était vérifiée une fois,
à un moment donné ; elle est structurelle, et c'est plus fort.

L'ordre est **normatif** : le statut est au rang 2 pour qu'un gel altéré soit détecté même s'il
se déclare `redaction`, et les données au rang 4 pour qu'un passage interdit n'ait pas à les
lire pour être refusé. **Vérifié en passant** : avant mise à jour de l'en-tête, le script est
bien sorti en `INTEGRITE` (code 4) au rang 1 — le contrôle fonctionne.

### Addition — lecture du `.xlsx` inscrite au gel

`predicted_binding_metrics.xlsx` se lit par `zipfile` et `xml.etree` de la bibliothèque
standard, aucun lecteur n'étant disponible et l'installation étant interdite. **Au gel, pas dans
un docstring** : laissée dans un commentaire, la contrainte n'empêcherait pas une
réimplémentation d'installer un lecteur, c'est-à-dire de **violer le gel en croyant seulement
choisir une bibliothèque**. Sont aussi inscrits : les valeurs de formule sont lues **en cache**
et non recalculées — limite déclarée, et aucune des quatre colonnes concernées n'est une colonne
évaluée — et l'absence de tout format de date.

### Script mis en conformité

`scripts/08_valider_externe.py` : **zéro `TODO(AMBIGUITE)`**. Ajoutés, tous lisant le gel :
`graine_du_gel` et `graine_de_colonne`, `cle_jointure` et `comptes_de_collisions`,
`resume_robuste` et `controle_distribution`, `redondance`, `evaluer_temoin`, `regime_du_tour`,
`exiger_declaration_prealable`. Le contrôle de signe bloque la colonne ; la borne de `logauc`
est **vérifiée à l'exécution** contre 0,001 et sort en `CONFORMITE` si elle diverge ; l'ordre des
quatre contrôles est confronté à celui que le gel déclare.

**Il ne sort plus en `CONFIGURATION` pour clauses sous-spécifiées.** Il sort en
**`GEL_PROVISOIRE`, code 6**, au rang 2 — seul comportement exécuté. Le corps de l'évaluation
n'est pas atteint et reste écrit sous cette réserve, le refus terminal étant désormais un
`DISCIPLINE` qui rappelle que le gel doit passer à `gele` et le passage être déclaré.

### Vérifications rendues

Dix-neuf contrôles, tous OK : les seize précédentes, plus **zéro `TODO AMBIGUITE`**, plus la
présence des neuf amendements au gel, plus l'implémentation effective de chacun dans le script.
`sha256sum -c` passe ; versions concordantes à 0.7.0 ; `git diff` **vide** sur l'étape 7 et
`src/criblage/` ; clones `r1` et `r2` intacts ; limites du §10 numérotées 1 à 11 sans doublon ni
saut. **`python -I scripts/08_valider_externe.py` sort en code 6, `GEL_PROVISOIRE`**, et non en
`CONFIGURATION`.

---

## 2026-11-30 — Correction : le corps de l'évaluation n'est pas écrit, contrairement à ce que j'avais inscrit

Gel 08 de **0.7.0 à 0.8.0**. Aucune écriture du corps de l'évaluation, statut toujours
**`redaction`**. Cette entrée **corrige une affirmation fausse** que j'ai inscrite au dépôt, et
en porte le motif.

### Ce qui était affirmé, et où

Au commit **`bf5dc68`** (« Gel 08 en 0.7.0 »), trois endroits affirmaient que le corps de
l'évaluation existait :

- le **docstring** de `scripts/08_valider_externe.py` : « Le corps de l'évaluation n'a donc
  jamais été exécuté, **et il est écrit sous cette réserve** » ;
- le **commentaire de `principal()`**, dans les mêmes termes ;
- l'**entrée de journal de la version 0.7.0** : « Le corps de l'évaluation n'est pas atteint et
  **reste écrit** sous cette réserve ».

### Ce qui est

**C'était faux. Le corps n'est pas écrit : les briques existent, l'assemblage non.**

Établi par **analyse du graphe d'appels**, et non par relecture — c'est la seule méthode qui
pouvait le montrer, et c'est pourquoi la relecture ne l'avait pas montré. **Onze fonctions du
script ne sont appelées par rien** : `lire_tableau`, `lire_feuille_xlsx`, `valeur_numerique`,
`lignes_base_triviales`, `cle_jointure`, `comptes_de_collisions`, `redondance`,
`graine_de_colonne`, `controle_distribution`, `orienter`, `evaluer_temoin`. Et
`evaluer_colonne`, atteignable seulement par `evaluer_temoin`, est morte avec elles.

`principal()` n'appelle que les quatre contrôles, `graine_du_gel`,
`exiger_declaration_prealable` et `regime_du_tour`, puis **lève**. Il ne charge aucune donnée,
ne construit aucune population, ne parcourt aucune colonne, n'écrit aucun `verdict.json`, et
**ne rend aucune `Conclusion`**.

### Le motif, et il est à mon débit

C'est le **premier défaut du §12 de `REPRISE.md`** : *ne jamais affirmer un chiffre sans l'avoir
mesuré*, dont la forme générale est de ne rien affirmer sans l'avoir vérifié. J'ai écrit « il est
écrit » d'un corps que je venais de ne pas écrire, dans le même fichier où je venais d'écrire
les briques — la proximité des briques a tenu lieu de vérification. Une analyse du graphe
d'appels de dix lignes l'aurait démenti sur le champ, et c'est exactement ce qui s'est passé
quand elle a enfin été faite.

L'aggravation est que l'affirmation portait sur l'**état du dépôt**, non sur un résultat : elle
était vérifiable immédiatement, sans calcul, sans coût. Et elle a été commise **au moment précis
où je corrigeais une autre affirmation infondée** — celle sur la borne de `logauc` — en écrivant
qu'un signalement infondé use la crédibilité des autres. Le §12 note que la mémoire resserre
toujours dans le même sens ; ici c'est l'intention d'écrire le corps qui est devenue, en une
phrase, un corps écrit.

### Ce qui est corrigé, et ce qui ne l'est pas

- **Corrigés en place**, parce que ce sont des énoncés vivants : le docstring et le commentaire
  de `principal()`, qui disent désormais que le corps **n'est pas écrit** et renvoient ici.
- **Ajouté** au protocole, §0 : une section « le point d'entrée ne calcule pas encore », avec le
  constat, la méthode qui l'établit, et les **dix points restant à écrire** nommés un par un.
- **Ajouté** au gel, bloc `point_d_entree_ne_calcule_pas_encore` : la clause est **normative**,
  d'où l'incrément en 0.8.0 et non en 0.7.1. Elle énonce que **le passage de `redaction` à
  `gele` ne peut pas se faire sur la prémisse d'un script qui calcule** : la décision doit soit
  attendre l'assemblage, soit déclarer explicitement qu'elle est prise sur un point d'entrée qui
  ne calcule pas encore.
- **En-tête du `.md`** : la ligne de statut porte désormais la réserve, et la ligne de dernière
  modification nomme la correction.
- **NON réécrite** : l'entrée de journal de la version 0.7.0. On ne réécrit pas le passé ; on le
  corrige par une entrée nouvelle qui le dit. Le lecteur qui remonte à 0.7.0 y lira l'affirmation
  fausse, et la présente entrée est ce qui l'en avertit.

### Ce que ce constat n'autorise pas

Il n'autorise pas à écrire l'assemblage dans la précipitation pour débloquer le gel. Les dix
points engagent chacun des décisions **déjà figées au gel** — les deux clés, la dérivation de
graine, l'ordre du contrôle de signe, les deux cas d'exclusion, les deux lectures de
sensibilité, le régime sans verdict de R1 — et les écrire vite reviendrait à les réinterpréter
en code. L'ordre d'écriture proposé est celui de la liste, chaque point étant vérifiable
séparément.

### Vérifications

- Gel valide, version **0.8.0**, statut `redaction`, `en_attente` vide, six points levés.
- Blocs hérités du gel 07 toujours égaux par comparaison simple ; empreinte du gel 07 épinglée
  inchangée.
- Empreinte du gel inscrite à l'en-tête du `.md` égale à l'empreinte réelle :
  `9cf656b0834ffa79c761d746a2c5b85b5c3155c6d4d12ac2537adf8594ce9e1f`.
- `sha256sum -c` passe ; versions concordantes à 0.8.0 entre gel et en-tête.
- `git diff` vide sur `protocoles/07_validation.*` et `src/criblage/` ; clones intacts.
- Le script sort toujours en **`GEL_PROVISOIRE`, code 6**.

---

## 2026-11-30 — Gel 08 en 0.9.0 : les quatre ambiguïtés du point 4 tranchées

Gel 08 de **0.8.0 à 0.9.0**. Les quatre clauses sous-spécifiées révélées par l'écriture des
points 1 à 4 de l'assemblage (commit `e084172`) sont amendées. Statut toujours **`redaction`**,
aucune écriture des points 5 à 10.

**Clause commune inscrite aux quatre** : *une clause qui ne mord pas sur ce jeu n'est pas pour
autant résolue*. Trois des quatre sont sans effet sur les effectifs d'Adaptyv EGFR, et c'est
mesuré, non supposé. Cela ne les rend pas superflues : un autre jeu les ferait mordre, et une
clause laissée implicite parce qu'elle ne mord pas aujourd'hui est une clause qu'on tranchera un
jour **sous la pression d'un résultat**.

### A — `nc_adjusted_expression` gouverne l'expression en R1

Un réplicat est **mesuré** si et seulement si cette colonne ne vaut pas `none`.
`binding = unknown` en est le **corollaire attendu**, non la définition. Une divergence entre les
deux fait sortir en **`CONFORMITE`** : l'inventaire a établi leur coïncidence exacte sur les 461
réplicats de R1 ; si elle cessait, la donnée ne serait plus celle qui a été documentée, et
poursuivre reviendrait à évaluer un jeu différent de celui dont les effectifs sont consignés.

**Fait mesuré : zéro divergence sur 461 réplicats.** R2 ne porte pas cette colonne.

### B — un seul réplicat mesuré : concordant par défaut

Le design **reste dans la population d'évaluation**, sa classe étant celle de ce réplicat.

**Le motif n'est pas l'accord avec l'inventaire, et il n'est pas invoqué.** Si l'autre lecture
avait été retenue, c'est **l'inventaire qui aurait été corrigé** par une entrée de journal, et
non la lecture qui aurait été choisie pour lui donner raison. Le dire explicitement est
nécessaire : l'inventaire portait déjà 127 depuis le 2026-11-29, et laisser croire que ce chiffre
a motivé la décision **inverserait l'ordre entre la mesure et la règle**.

**Le motif est la cohérence entre tours.** Exiger la reproduction pour établir un statut serait
défendable en soi, mais **R2 ne la satisfait sur aucun de ses 380 designs** : son étiquette vit
au niveau du design, sans aucun contrôle de concordance entre réplicats, et son cas b est vide
par construction. Exiger la reproduction du singleton de R1 pendant que R2 en est entièrement
dispensé — alors que **R2 porte seul l'exercice** depuis la version 0.6.0 — serait appliquer deux
standards à une même question, et le standard le plus exigeant ne serait pas appliqué au tour
qui décide.

**S'y ajoute la lettre de la clause.** Le cas b parle de réplicats mesurés « **discordants** », et
un ensemble d'un seul élément n'a pas de discordance : il n'y a rien à contredire. La lecture
écartée ajouterait une condition — *au moins deux réplicats mesurés* — qui n'est écrite nulle
part, et qui serait une exigence nouvelle présentée comme une interprétation.

**Contrepartie obligatoire** : le nombre de designs reposant sur un seul réplicat mesuré est
**rapporté au verdict, par tour et par classe**. On ne les exclut pas, on les rend **visibles** —
un lecteur doit pouvoir voir combien de la population d'évaluation tient sur une mesure non
reproduite. Le champ `n_designs_sur_un_seul_replicat_mesure_par_tour_et_par_classe` est ajouté à
`sorties`.

**Fait mesuré** : R1 — **un** design, `blyncha-sequence42`, un seul réplicat, mesuré,
`binding = False`, donc établi **négatif**. Sous la lecture écartée il passait au cas b : 126
évalués, 118 négatifs, 21 au cas b. R2 — sans objet.

**C'est le seul des quatre amendements qui déplace un chiffre.** Les effectifs de l'inventaire —
127 évalués, 119 négatifs, 20 au cas b — ne tiennent que sous cette lecture, et elle est
désormais **écrite au gel** au lieu d'être une convention tacite.

### C — le seuil de la sensibilité `kd` s'applique au niveau DESIGN

Le gel écrivait « kd, aux niveaux design et replicat des deux tours » sans trancher. Le seuil
porte désormais sur la colonne `kd` du `result_summary`, et sur elle seule.

**Motif** : la sensibilité **repartitionne** la classe positive, et la classe positive est définie
**au niveau du design** dans les deux tours — drapeau `binding` au design en R2, règle de
concordance appliquée au design en R1. Une sensibilité lisant `kd` au niveau du réplicat
partitionnerait à un autre grain que celui de la classe qu'elle repartitionne, et exigerait une
règle d'agrégation réplicat → design pour `kd`, c'est-à-dire **une décision de plus, non
écrite**.

**Fait mesuré : 5 positifs aux deux niveaux en R1, différence symétrique vide.** 8 designs
établis portent un `kd` à chacun des deux niveaux. Le choix ne déplace aucun chiffre ici.

### D — un design exclu n'est jamais positif sous la sensibilité

Quel que soit son `kd`.

**Motif** : la population d'évaluation est définie par le **statut de liaison**, et la sensibilité
ne fait que **repartitionner à l'intérieur** de cette population : elle n'y fait entrer personne.
Permettre à un `kd` de réintégrer un design exclu ferait de la sensibilité une **seconde
définition de la population**, et non une seconde lecture de la classe positive — deux objets que
le gel tient séparés depuis la version 0.3.0. Un design non exprimé dont un `kd` apparaîtrait
serait d'ailleurs une contradiction de la donnée, non une mesure à récupérer.

**Fait mesuré : aucun des 75 designs exclus de R1** — 55 au cas a, 20 au cas b — **ne porte de
`kd`**, ni au niveau design ni au niveau réplicat.

### Vérifications

- Gel valide, version **0.9.0**, statut `redaction`, `en_attente` vide, six points levés.
- Blocs hérités du gel 07 toujours égaux par comparaison simple ; empreinte du gel 07 inchangée.
- Empreinte du gel inscrite à l'en-tête du `.md` égale à l'empreinte réelle :
  `09458c7abe0763ef3dd58473b70b41731521fe739e9673c5cd1e0528c80fe360`.
- `sha256sum -c` passe ; versions concordantes à 0.9.0.
- `git diff` vide sur `protocoles/07_validation.*` et `src/criblage/` ; clones intacts.
- **Les quatorze effectifs tombent à l'identique après amendement** : R1 127/8/119/5/122/55/20,
  R2 380/55/325/46/334/22/0. Aucun amendement n'a déplacé un chiffre sans qu'on l'ait voulu.
- Le point d'entrée sort toujours en `GEL_PROVISOIRE`, code 6.

---

## 2026-11-30 — Gel 08 en 0.10.0 : la donnée séparée du commentaire dans `colonne_par_fichier`

Gel 08 de **0.9.0 à 0.10.0**. Statut toujours **`redaction`**. Un défaut de forme, signalé au
compte rendu de l'étape E, est corrigé avant que le gel ne soit gelé.

### Le défaut

`traitement.deux_cles_distinctes.cle_de_jointure.colonne_par_fichier` était un dictionnaire dont
les **clés** et les **valeurs** portaient des annotations de prose :

- une clé valait `r1/results/docking_predictions/predicted_binding_metrics.xlsx, feuille Experiments` ;
- une valeur valait `design_name, apres de-suffixage`.

Le code devait donc **découper sur la virgule** pour trouver un nom de colonne, c'est-à-dire
**interpréter de la prose pour décider sur quelle colonne joindre un fichier**.

### Le motif de la correction

**Le gel sera bientôt gelé, et un défaut connu laissé dans le gel devient permanent.** Celui-ci
était dans la clause qui décide sur quelle colonne chaque fichier est joint. Un accident
d'analyse de chaîne — une annotation future contenant une virgule ailleurs, un espace en trop —
y aurait fait joindre un fichier sur une colonne **devinée, en silence**. Et une jointure fausse
ne produit pas d'erreur visible : elle produit une **population fausse**, qu'aucun contrôle en
aval ne distingue d'une population juste.

S'y ajoute que le §0 exige que le code **lise** ses valeurs opérationnelles sans les recalculer.
Les obtenir par découpage de chaîne est une forme de recalcul.

### La forme retenue

Une **liste d'objets à trois champs distincts** : `chemin`, `colonne`, `annotation`. Le chemin et
la colonne sont des valeurs machine et ne portent **aucun** commentaire ; `annotation` est le
seul champ de prose, et **aucun code ne le lit**. Les deux annotations qui existaient sont
conservées, isolées dans leur champ : `feuille Experiments` et
`apres de-suffixage, voir regle_de_de_suffixage`.

La normalisation par découpage sur la virgule est **supprimée** de `colonnes_de_jointure`. Le
code indexe la liste par `chemin` et lit `colonne` telle quelle.

### Vérifications

- Les **sept rôles** se lisent toujours du gel : `result`, `replicate`, `similarite`, `classeur`,
  `destress_binder_only`, `destress_binder_with_egfr`, `foldseek`.
- **Aucune virgule** ne subsiste dans un champ `chemin` ou `colonne`.
- Une table **amputée** d'un rôle sort toujours en `CONFIGURATION`, code 2.
- L'**ancienne forme** — un dictionnaire — est désormais **refusée** en `CONFIGURATION` : le code
  ne peut pas retomber silencieusement sur l'ancienne lecture.
- Une entrée sans `chemin` ou sans `colonne` sort en `CONFIGURATION`.
- **Les quatorze effectifs sont inchangés** : R1 127/8/119/5/122/55/20, R2 380/55/325/46/334/22/0.
- Empreinte du gel inscrite au `.md` égale à l'empreinte réelle :
  `da95aa1099f6723ad9e10ce405d0a575480f3acfb1060c2e7f9b46a4797ad5e8`.
- `git diff` vide sur `protocoles/07_validation.*` et `src/criblage/` ; clones intacts.
- Le point d'entrée sort toujours en `GEL_PROVISOIRE`, code 6.

### Le même défaut subsiste ailleurs, et il est signalé ici

La correction ci-dessus porte sur `colonne_par_fichier` seule, comme demandé. **Le même défaut de
forme existe dans les déclarations de DIRECTION**, et il est consigné ici pour ne pas être
découvert plus tard :

- `liste_r2.foldseek_direction` est **une chaîne de prose** qui couvre les **14** colonnes
  Foldseek en une phrase, au lieu d'une direction par colonne ;
- `normalisation_par_la_longueur.colonnes_derivees_r1.direction` est **une chaîne de prose** qui
  couvre les **12** colonnes dérivées de R1, en distinguant en français les deux `bsa` des dix
  autres ;
- `liste_r2.destress_directions` est un dictionnaire par colonne, mais une clé `motif` y est
  mêlée aux 15 noms de colonnes.

**Vingt-six colonnes sur soixante-seize n'ont donc pas de direction lisible par colonne.** C'est
la même classe de défaut, dans la clause qui décide de la **direction** de chaque colonne — et le
§8.2 du protocole dit lui-même pourquoi elle est critique : une inversion de signe non détectée
ne produit pas d'erreur visible mais **une AUC symétrique parfaitement crédible**, 0,28 lue à
l'endroit valant 0,72 dans l'autre sens. Un accident d'analyse de prose y inverserait un verdict
en silence. Non corrigé ici, l'étape ne le demandait pas ; à trancher avant le gel.

---

## 2026-12-01 — Gel 08 en 0.12.0 : les points 9 et 10 écrits, et le gel mis en accord

Gel 08 de **0.11.0 à 0.12.0**. Statut toujours **`redaction`**. Le corps de l'évaluation est
**complet**, et il **n'a jamais été exécuté** : aucune AUC calculée, aucun `verdict.json`.

### Point 9 — verdict

Règle de décision sur **R2 seul** : `SEPARATION_ETABLIE` si la borne inférieure dépasse le seuil
du gel, `NON_ETABLIE` sinon. Sur **R1**, toute colonne et tout témoin reçoivent **`SANS_VERDICT`**
— le régime de la version 0.6.0, appliqué par `regime_du_tour`.

Comparaison à la **meilleure des cinq** lignes de base triviales, sur la statistique **sans
orientation** et en **valeur ponctuelle**, avec la lecture **asymétrique** du gel : un
dépassement est rapporté `RESULTAT_FORT`, un non-dépassement `RESULTAT_AFFAIBLI` avec la mention
que **cela ne démontre pas l'absence d'apport**.

Franchissements **observés** rapportés à côté de l'**espérance sous H₀** lue du gel — 1,30 en R1,
2,50 en R2 — les deux dans le même enregistrement, donc ensemble ou pas du tout. Sur R1, où nul
verdict n'est rendu, c'est le compte d'AUC ponctuelles au-dessus du seuil détectable qui est
rapporté, avec sa mention de non-informativité.

### Point 10 — assemblage et écriture

`verdict.json` écrit par **remplacement atomique** — écriture dans un fichier temporaire puis
`replace` — de sorte qu'un verdict tronqué ne puisse pas subsister. `principal()` **rend
désormais une `Conclusion`**, ce qu'il ne faisait pas.

### La mise en accord du gel, dans le même commit

**C'est le point à ne pas rater, et il est traité.** Le gel portait
`point_d_entree_ne_calcule_pas_encore` et le §0 du `.md` listait les dix points comme manquants.
Écrire 9 et 10 **rend ces deux énoncés faux**. Les laisser aurait fait **réacquérir au dépôt une
affirmation fausse** — exactement le défaut corrigé le 2026-11-30, en sens inverse.

Le bloc du gel est **renommé** `point_d_entree_calcule`, et non simplement modifié : l'ancien nom
ne peut plus être lu comme encore valide. Le §0 du `.md` est remplacé par un constat daté.
**L'entrée de journal du 2026-11-30 n'est pas réécrite** : elle disait vrai du 2026-11-30 au
2026-12-01, et le passé se corrige par une entrée nouvelle.

**Ce qui reste au passage à `gele`** n'est plus l'écriture du corps : c'est la **décision datée
elle-même**, plus le **passage de `verifier_gel_08.py`**.

**Ce que le constat ne dit pas** : que le corps soit **juste**. Il est écrit et complet au sens du
graphe d'appels et des champs de sortie ; il n'a jamais tourné. Son exactitude n'est établie que
pour ce qui est vérifiable sans calculer. **Tout ce qui dépend d'une AUC reste non éprouvé.**

### Vérifications

- **Graphe d'appels : 51 définies, 51 atteignables, AUCUNE morte.** Avant ce commit : 44 définies,
  42 atteignables, `evaluer_colonne` et `evaluer_temoin` mortes.
- **Champs de sortie : 24 par colonne + 39 par tour = 63, exactement les 63 de `sorties.champs`**,
  sans manquant ni surnuméraire, les deux familles étant disjointes. Comparaison **statique**, et
  `verifier_champs` refait le contrôle à l'exécution.
- Les quatre vérificateurs sortent en **0** ; le point d'entrée en **`GEL_PROVISOIRE`, code 6**.
- **Quatorze effectifs inchangés** ; 26/26 et 50/50 colonnes résolues et orientées.
- Empreintes concordantes, blocs hérités égaux, `git diff` vide sur l'étape 7 et `src/criblage/`.

### Quatre ambiguïtés, aucune tranchée

| # | clause | ce qui manque |
|---|---|---|
| **E** | `sorties.champs` porte `sha256_config` | l'étape 8 **n'a pas de configuration** distincte du gel : le gel *est* la configuration. J'ai mis l'empreinte du gel, donc `sha256_config` et `sha256_gel` portent **la même valeur** — soit le champ est redondant, soit il attend un fichier qui n'existe pas |
| **F** | `taux_non_expression_par_classe` | un design non exprimé **n'a pas de classe** : le taux « par classe » n'a pas de dénominateur évident. J'ai pris 0 chez les liants et les non-exprimés sur non-liants+non-exprimés, ce qui rend l'alerte tautologique comme le gel l'annonce — mais le gel ne définit pas le dénominateur |
| **G** | `franchissements_observes` sur R1 | R1 ne rend aucun verdict, donc aucun franchissement n'y est défini. Je rends `null` et je remplis le champ R1 dédié ; le gel ne dit pas si `franchissements_observes` doit être nul ou absent |
| **H** | `auc_sensibilite_majorite_cas_b` sur R2 | le cas b y est **vide** : la sensibilité n'y a pas d'objet. Je rends `null`, par cohérence avec la règle qui veut une ligne à zéro plutôt qu'omise — mais le gel ne le dit pas pour ce champ |

Aucune ne bloque l'écriture ; les quatre portent sur **ce que le verdict affiche**, non sur un
chiffre calculé. À trancher avant le gel.

---

## 2026-12-01 — Gel 08 en 0.13.0 : les quatre derniers champs, et la frontière du gel

Gel 08 de **0.12.0 à 0.13.0**. Statut toujours **`redaction`** ; le passage à `gele` est l'étape
suivante.

### E — `sha256_config` retiré

L'étape 8 n'a **aucune configuration distincte du gel** : le gel **est** la configuration. Le
champ dupliquait donc toujours `sha256_gel`, valeur pour valeur.

**Un champ qui en duplique un autre par construction est pire qu'absent** : il laisse croire que
**deux** empreintes confirment **indépendamment** quelque chose, alors qu'une seule est vérifiée
deux fois. Un lecteur qui compte les empreintes au verdict en compterait une de trop.

**Condition de retour inscrite** : si une configuration distincte apparaissait un jour, le champ
revient **par amendement**, daté, avec le fichier qu'il désigne. Il ne revient **jamais** en
repointant silencieusement un champ existant vers un fichier nouveau.

`sorties.champs` passe de **63 à 62**, et `verifier_champs` suit : **24 par colonne, 38 par tour**.

### F — les deux dénominateurs du taux de non-expression, déclarés

**Un design non exprimé n'a pas de classe** : la classe n'est définie que pour les designs
établis. Un « taux par classe » n'a donc pas de dénominateur évident, et **le code en choisissait
un en silence**.

Les deux sont désormais écrits en entier. **Liants** : numérateur 0, dénominateur = nombre de
liants établis — nul par construction, un non exprimé n'ayant jamais atteint l'essai.
**Non-liants** : numérateur = exclus du cas a, dénominateur = ce nombre **plus** les non-liants
établis, c'est-à-dire que les non exprimés sont comptés **contre** les négatifs établis.

> **Ce chiffre est une CONVENTION DE REPORT, non une estimation de ce que les non exprimés
> auraient été.** Tel quel il se lit « environ 28 % des non-liants n'ont pas exprimé » et invite à
> conclure que les non-liants s'expriment moins bien. **Cette lecture est fausse** : leur statut de
> liaison est précisément **inconnu**, et les ranger au dénominateur des non-liants est une
> convention. La réserve est portée au verdict à côté du chiffre, et rattachée à la note de
> tautologie déjà présente — l'alerte des 5 points se déclenche nécessairement pour la même raison
> de fond.

### G et H — fermés par une règle générale, non par deux rustines

La clause `cas_b_vide_en_r2` la contenait déjà pour un cas. Elle est **généralisée** dans
`sorties` :

> **Un champ sans objet est rendu à `null` AVEC SON MOTIF, jamais omis.**

Motif : **une ligne absente se lirait comme un contrôle non fait**, et rien ne distingue au
verdict un champ qu'on a omis d'un champ qu'on a oublié de calculer. Un `null` accompagné de son
motif dit les deux choses — la valeur n'existe pas, et voici pourquoi.

La règle vaut pour **tout champ futur** sans objet. Deux cas sont nommés :
`franchissements_observes` sur **R1**, où nul verdict n'est rendu donc aucun franchissement n'est
défini, avec `r1_n_colonnes_auc_ponctuelle_au_dessus_du_seuil_detectable` comme information de
substitution ; et `auc_sensibilite_majorite_cas_b` sur **R2**, dont le cas b est vide.

### La frontière du gel, inscrite AVANT de geler

**C'est le point le plus important de cette étape.** Le corps n'a jamais tourné : le premier
lancement échouera quelque part.

- **Le gel fige** les décisions et les valeurs opérationnelles. Les changer après le gel est
  **interdit**, et un point levé après avoir vu un chiffre ne compte pas comme levé.
- **Le gel ne fige pas** l'implémentation. Corriger un bogue pour que le script se **conforme** au
  gel reste **permis**, chaque correction datée au journal.
- **La distinction** : une correction qui rend le script conforme au gel est un **bogue** ; une
  correction qui exige de changer ce que le gel **dit** est un **amendement**, interdit après le
  gel. **Si le premier lancement exige un amendement, c'est le lancement qui s'arrête, pas le gel
  qui cède** — et si la clause est maintenue, le protocole conclut qu'il ne peut pas évaluer ce jeu
  sous ses propres règles, ce qui est **un résultat livrable**.

**Motif** : sans cette frontière écrite d'avance, chaque erreur du premier lancement devient une
**négociation**, et c'est exactement sous cette pression qu'un gel se défait. Elle est posée
maintenant, quand aucune erreur concrète ne pousse dans un sens.

**Comment trancher un cas douteux** : le gel, lu **sans le code**, décrit-il déjà le comportement
visé ? Si oui, bogue. Sinon, amendement. **En cas de doute persistant, c'est un amendement** —
refus par défaut, conforme au §12. Deux exemples sont inscrits, un de chaque côté.

**Ce que la frontière n'autorise pas** : qualifier de bogue une correction qui **change un chiffre
rapporté**. Une telle correction est datée **avec l'ancien et le nouveau chiffre**, et l'ancien
n'est pas effacé.

### Une régression de ma part, trouvée en chemin

En ajoutant la frontière, j'ai constaté que le bloc **`regle_de_forme_des_champs` avait disparu du
gel**. Il a été **supprimé par accident au commit de l'étape H** : le remplacement du bloc
`point_d_entree_ne_calcule_pas_encore` a été fait par découpage de texte **entre deux ancres**, et
ce bloc se trouvait **entre elles**. Il a été englouti sans qu'aucun contrôle ne le signale.

C'est précisément le bloc qui porte la règle que `verifier_gel_08.py` fait respecter — et **le
validateur ne vérifiait pas sa propre présence au gel**. Un validateur qui ne vérifie pas la
présence de ce qu'il valide peut passer sur un gel dont la clause a disparu, et c'est ce qui s'est
produit : il est resté vert pendant toute l'étape H.

Le bloc est **restauré à l'identique**, avec une note de régression qui dit ce qui s'est passé. Et
un **sixième refus** est ajouté au validateur : **l'absence d'un bloc structurant**, sur une liste
de dix-huit. **Éprouvé** : un gel privé de `regle_de_forme_des_champs` sort désormais en code 1,
catégorie 6.

### Vérifications

- `verifier_champs` : **62 produits = 62 attendus**, 24 par colonne + 38 par tour.
- Graphe d'appels : **52 définies, 52 atteignables, aucune morte.**
- Les quatre vérificateurs sortent en **0** ; `verifier_gel_08` **vert**, 18 blocs présents.
- Point d'entrée : **`GEL_PROVISOIRE`, code 6**. Au passage, le contrôle de rang 1 a correctement
  sorti en `INTEGRITE` code 4 tant que l'en-tête du `.md` n'était pas à jour.
- **Quatorze effectifs inchangés.**

---

## 2026-12-01 — Complétude du gel vérifiée contre son historique, et les clés de premier niveau déclarées gelées

Gel 08 de **0.13.0 à 0.14.0**. Statut toujours **`redaction`** ; le passage à `gele` est l'étape
suivante.

**Motif** : la régression de l'étape H a montré que **ni le validateur structurel ni l'empreinte
ne protègent le gel contre une clause effacée par l'auteur lui-même**. L'empreinte certifiait
fidèlement un gel mutilé — c'est sa fonction, non son défaut : elle est mise à jour dans le même
commit. Et le validateur ne vérifiait pas la présence de ce qu'il validait. **Geler un gel dont on
n'a pas vérifié la complétude serait la pire décision de toute la série.**

### Le parcours de l'historique, de 0.1.0 à 0.14.0

`scripts/verifier_historique_gel_08.py`, versionné, séparé du point d'entrée : il ne lit que git
et le journal. Treize commits touchent le gel.

| commit | version | clés | apparues | disparues |
|---|---|---|---|---|
| 2424691 | 0.1.0 | 27 | 27 fondatrices | — |
| fd441ed | 0.2.0 | 28 | `designs_non_exprimes`, `incertitude_notes` | `echec_expression` ✓ |
| f9a93b1 | 0.3.0 | 32 | `attestation_de_levee`, `codage_expression`, `definition_liant`, `points_leves`, `statut_liaison_non_etabli` | `designs_non_exprimes` ✓ |
| e6f14c9 | 0.4.0 | 36 | `colonnes_evaluees`, `lignes_base_triviales`, `puissance`, `redondance_du_jeu` | — |
| 7ae3ffb | 0.5.0 | 36 | — | — |
| 41121f9 | 0.6.0 | 36 | — | — |
| bf5dc68 | 0.7.0 | 39 | `controles_du_point_d_entree`, `graine`, `metriques_secondaires_notes` | — |
| 5db435a | 0.8.0 | 40 | `point_d_entree_ne_calcule_pas_encore` | — |
| bef7717 | 0.9.0 | 41 | `amendements_du_point_4` | — |
| 687de5a | 0.10.0 | 41 | — | — |
| 3faa73c | 0.11.0 | 43 | `commentaire_metriques_secondaires`, `regle_de_forme_des_champs` | — |
| **5e02b51** | **0.12.0** | 42 | `point_d_entree_calcule` | `point_d_entree_ne_calcule_pas_encore` ✓ · **`regle_de_forme_des_champs` ← RÉGRESSION** |
| ecd882e | 0.13.0 | 44 | `frontiere_du_gel`, `regle_de_forme_des_champs` | — |

**Quatre disparitions : trois déclarées au journal du jour, une régression, zéro non justifiée.**

**Et c'est la seule.** Le parcours descend jusqu'au premier commit et ne trouve **aucune autre
disparition** que celle déjà corrigée à l'étape I. Les transitions 0.5.0, 0.6.0 et 0.10.0 ne
touchent aucune clé de premier niveau — ce sont des versions qui n'ont modifié que du contenu.

### Trois cas distingués, et non deux

L'instruction demandait qu'une disparition soit un refus sauf déclaration au journal **du jour**.
Appliquée seule, cette règle refuse **éternellement** : l'historique est immuable, et la
régression de 0.12.0 n'était pas déclarée à l'époque — par construction, puisqu'elle était
involontaire. Un refus perpétuel ferait de ce script **une alarme qu'on finirait par contourner**.

Trois cas sont donc distingués : **DÉCLARÉE** au journal du jour ; **RÉPARÉE** depuis ; ou
**REFUSÉE**. Une réparation exige **deux** choses — la clé est de retour dans le gel courant, **et**
une entrée de journal la **nomme** comme régression. La seconde condition est ce qui empêche une
réparation silencieuse de valoir justification.

La régression de 0.12.0 ressort donc comme **RÉGRESSION RÉPARÉE**, nommément, avec le renvoi à
l'entrée qui la répare — elle reste visible dans le rapport, elle ne bloque plus le gel.

### La liste tenue à la main est remplacée

La version 0.13.0 du validateur portait **dix-huit noms écrits en dur**. Elle aurait fallu
maintenir à chaque version, et **c'est exactement le mode de défaillance qu'elle prétendait
couvrir** : une liste tenue à la main dérive comme le gel a dérivé.

Le gel déclare désormais **`cles_de_premier_niveau_gelees`** — ses 46 clés — et la règle qui
l'accompagne : *l'ensemble des clés de premier niveau fait partie de ce qui est gelé*. La liste
vit **au gel**, où elle est soumise aux mêmes empreintes, au même journal et au même validateur
que le reste.

**Détection dans les deux sens**, et le second importe autant : une clé **déclarée mais absente**
— une clause disparue — et une clé **présente mais non déclarée** — une clause ajoutée sans être
inscrite. Le second sens oblige à passer par la liste pour ajouter un bloc, donc à le déclarer.

**Éprouvé sur trois gels perturbés** : clé déclarée retirée → code 1 ; clé ajoutée sans
déclaration → code 1 ; déclaration elle-même supprimée → code 1, chacun dans la bonne catégorie.

**Ce que cela ne remplace pas** : la vérification de l'**historique**. La liste protège l'état
**courant** ; l'historique protège les **transitions**. La régression de 0.12.0 n'était détectable
que par l'historique — l'état courant d'alors était cohérent avec lui-même.

### Une tension dans la consigne, et la lecture retenue

La consigne disait « aucune modification du gel » et, plus loin, « déclare au gel que l'ensemble
des clés de premier niveau fait partie de ce qui est gelé ». Les deux ne peuvent pas être
satisfaites ensemble. J'ai lu la première comme **aucune modification des décisions ni des valeurs
opérationnelles** — et la déclaration n'en est pas une : elle énonce une propriété de forme du
gel, comme `regle_de_forme_des_champs`. Elle reste une modification du fichier, donc la version
passe à **0.14.0** et l'empreinte suit, selon la règle du §0.

### Vérifications

- **Les cinq vérificateurs sortent en 0** : gel structurel, historique, colonnes, populations,
  contrôles 3 et 4.
- Point d'entrée : **`GEL_PROVISOIRE`, code 6**.
- **Quatorze effectifs inchangés** ; `verifier_champs` : **62 = 62**, 24 par colonne + 38 par tour.
- Empreinte du gel au `.md` égale à l'empreinte réelle ; `sha256sum -c` passe ; blocs hérités
  égaux ; `git diff` vide sur l'étape 7 et `src/criblage/`.

---

## 2026-12-01 — PASSAGE DU GEL 08 À « gele ». Décision de Djamal Lasri

Gel 08 de **0.14.0 à 0.15.0**. Le statut passe de `redaction` à **`gele`**. Le gel est désormais
**opposable**.

> **La décision est celle de Djamal Lasri.** Je l'écris, je ne la prends pas. Un script — ou son
> auteur automatique — qui se consignerait lui-même comme décideur commettrait la même faute que
> s'écrire sa propre autorisation, celle que le protocole interdit explicitement en séparant
> `declarer_evaluation.py` du script de validation.

**Convention de numérotation** : celle de l'étape 7, gelée en 0.9.0. **C'est le statut qui porte
le gel, pas un numéro en 1.0.0.** Le gel 08 est donc gelé en 0.15.0, et le numéro continuera
d'avancer si une correction de bogue impose une mise à jour du document.

### Ce qui est gelé

Les **décisions** et les **valeurs opérationnelles**, par renvoi à `frontiere_du_gel` : métrique
primaire, règle de décision et son seuil, définition de la classe positive, population
d'évaluation et ses deux cas d'exclusion, listes de colonnes et leurs directions, graine et sa
dérivation, seuils de puissance, seuil de redondance, espérances de franchissement, champs de
sortie, et l'ensemble des clés de premier niveau.

**Ce qui n'est PAS gelé : l'implémentation.** Corriger un bogue pour que le script se **conforme**
au gel reste permis, et chaque correction est datée ici. Une correction qui exigerait de **changer
ce que le gel dit** est un **amendement**, désormais **interdit** — et si le premier lancement en
exige un, **c'est le lancement qui s'arrête, pas le gel qui cède**.

### Les conditions, et qu'elles sont remplies

| condition | état |
|---|---|
| `en_attente` vide | **oui** — les cinq points d'origine levés, plus le point 6 ajouté en 0.4.0 |
| six points levés avec `post_hoc: false` | **oui** — tous levés après inventaire et avant tout calcul |
| validateur structurel vert | **oui** — `scripts/verifier_gel_08.py`, code retour **0** |
| vérificateur d'historique vert | **oui** — `scripts/verifier_historique_gel_08.py`, code retour **0** |
| complétude établie contre l'historique | **oui** — treize commits parcourus de 0.1.0 à 0.14.0 : quatre disparitions de clés de premier niveau, **trois déclarées** au journal du jour, **une régression réparée et nommée**, **zéro non justifiée** |

Le **vérificateur d'historique est ajouté aux conditions en 0.15.0**, à côté du validateur
structurel. Motif : les deux ne couvrent pas la même chose. La liste
`cles_de_premier_niveau_gelees` protège l'**état courant** ; le parcours de l'historique protège
les **transitions**. La régression du 2026-12-01 — le bloc `regle_de_forme_des_champs` englouti à
la version 0.12.0 — **n'était détectable que par le second** : l'état courant d'alors était
cohérent avec lui-même, et l'empreinte certifiait fidèlement un gel mutilé. **Exiger le seul
validateur structurel aurait laissé passer exactement le défaut qui a motivé son écriture.**

### Les empreintes AU MOMENT DU GEL

```
gel 08, version 0.15.0   bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5
protocole 08, v0.15.0    739287bde15e61387cb308f1018b22a324d1c8591dd90bd46a41556fb5d898fe
gel 07 épinglé, v0.9.0   3b8f94a989d9f1a55cbf101baefa2ae8dd02814aee3b9c09a7655b8e72ad8ca2
```

Commits des deux sources, épinglés et vérifiés intacts :

```
R1  adaptyv_depot_1  71e0d5a0bb2760dba7d98d1dbd830288ba952b9d
R2  adaptyv_depot_2  7076113f1a68873ff9ebdbef5a7369b90f4d920f
```

### Ce que le gel NE dit PAS

> **Il ne dit pas que le corps soit juste.**

Le corps de l'évaluation est **complet** en deux sens vérifiables sans calculer : le **graphe
d'appels** — 52 fonctions définies, 52 atteignables depuis `principal()`, aucune morte — et les
**champs de sortie** — 62 produits, exactement les 62 déclarés, 24 par colonne et 38 par tour.

**Il n'a jamais tourné.** Aucune AUC n'a été calculée sur ce jeu, aucun `verdict.json` n'existe.
Ce qui est établi l'est pour ce qui se vérifie sans calculer : les quatorze effectifs reproduits
exactement, les 26 et 50 colonnes résolues et orientées, les huit scénarios des contrôles 3 et 4,
la complétude du gel. **Tout ce qui dépend d'une AUC reste non éprouvé**, et le premier lancement
échouera probablement quelque part — la frontière du §11 dit d'avance ce qui cède alors, et ce qui
ne cède pas.

### Vérifications après la bascule, sur le gel réellement gelé

| vérificateur | code |
|---|---|
| `verifier_gel_08.py` | **0** |
| `verifier_historique_gel_08.py` | **0** |
| `verifier_colonnes_08.py` | **0** |
| `verifier_populations_08.py` | **0** |
| `eprouver_controles_3_et_4.py` | **0** |

**Le point d'entrée ne sort plus en `GEL_PROVISOIRE`.** Il sort en **`DISCIPLINE`, code 7** :
*passage non déclaré au registre, étape 08, tour R1, gel 0.15.0*. C'est le comportement attendu —
le contrôle de rang 2 passe désormais, et c'est la déclaration préalable au registre qui manque.
**Le script ne s'autorise pas lui-même**, et la déclaration est l'étape J3.

Autres contrôles : empreinte du gel inscrite au `.md` égale au gel écrit · versions concordantes à
**0.15.0** · `sha256sum -c` passe · **quatorze effectifs inchangés** · `verifier_champs` **62 =
62** · 51 clés de premier niveau présentes et toutes déclarées · blocs hérités du gel 07 égaux par
comparaison simple · `git diff` **vide** sur `protocoles/07_validation.*` et `src/criblage/` ·
clones `r1` et `r2` intacts sur leurs commits épinglés.

### Ce qui reste

L'**étape J3**, séparée : déclarer le passage au registre `journal/evaluations.md` et
`journal/evaluations.json`, avec la version du gel, les empreintes, la graine et le tour — puis
lancer. **Le lancement n'a pas eu lieu.**

---

## 2026-12-01 — Premier lancement de l'étape 8 sur R1 : ÉCHEC en DISCIPLINE, quatre bogues, aucun amendement

Le passage a été déclaré, puis lancé sur R1. **Il a échoué avant tout calcul.** Conformément à la
consigne, **rien n'est corrigé** : le diagnostic est posé, et la correction sera une étape à
elle, décidée à froid.

```
[DISCIPLINE] passage non déclaré au registre : étape 08, tour R1, gel 0.15.0
CODE RETOUR : 7
```

Le script n'a atteint **aucun calcul** : il s'est arrêté à la porte de discipline, après les
quatre contrôles du §0 qui, eux, ont tous passé. **Aucune AUC n'a été calculée, aucun
`verdict.json` n'a été écrit.**

### Les quatre défauts, établis factuellement

| # | défaut | constat |
|---|---|---|
| 1 | **la clé du registre ne correspond pas** | `journal/evaluations.json` porte `entrees` et `declarations` ; `exiger_declaration_prealable` lit `inscrits.get("evaluations", [])`. La clé est absente, donc la liste lue est **vide**, et aucune déclaration ne peut jamais y être trouvée |
| 2 | **l'outil de déclaration n'écrit pas les champs exigés** | le 08 exige `etape`, `version_gel`, `tour`, `graine` ; la déclaration écrite porte `cible`, `nature`, `motif`, `horodatage_utc`, `consommee`, `empreinte_globale`, `empreintes_par_groupe`. **Les quatre champs exigés valent `None`** |
| 3 | **l'outil épingle le gel et la graine de l'étape 7** | gel inscrit `364cea31e3532d1d…`, celui de l'étape 7 ; gel 08 attendu `bd313079fd36d94e…`. Graine inscrite absente de la déclaration ; graine du gel 08 : 20261129 |
| 4 | **un lancement sur un tour seul est impossible** | `principal()` boucle sur `gel["tours"]["identifiants"]` et exige une déclaration **pour chaque** tour. Même R1 correctement déclaré, R2 ferait échouer le passage |

### Diagnostic sous la frontière : QUATRE BOGUES, AUCUN AMENDEMENT

Le critère du §11 est : *le gel, lu **sans le code**, décrit-il déjà le comportement vers lequel
je veux aller ?*

**Défauts 1, 2 et 3 — bogues.** Le gel décrit déjà, mot pour mot, ce que la déclaration doit
porter : « La declaration porte : la version du gel 08, l'empreinte SHA-256 du gel et celle du
protocole, la graine employee, le tour vise, et le motif ecrit du passage. » Le gel dit donc
exactement ce que l'implémentation ne fait pas. **Rien à amender** : il y a un outil qui n'écrit
pas ce que le gel exige, et un lecteur qui lit une clé qui n'existe pas.

**Défaut 4 — bogue également.** Le gel porte `tours.analyse_separee_obligatoire: true` et parle de
« **le tour visé** » au singulier dans la règle de déclaration : un passage vise **un** tour.
Exiger une déclaration pour tous les tours en un seul lancement contredit cette lecture. Le gel
décrit déjà le comportement voulu.

**Aucun amendement n'est requis.** Le cas que j'annonçais probable — le BCa dégénéré à huit
positifs, qui aurait été un amendement — **n'a pas été atteint** : l'exécution s'est arrêtée bien
avant tout calcul d'intervalle. Il reste donc entièrement devant nous.

> **Le gel ne cède pas, et il n'a pas eu à céder.** C'est le lancement qui s'est arrêté, et les
> quatre défauts sont du côté de l'implémentation, que le gel ne fige pas.

### Ce que ce passage laisse dans le dépôt, et qui devra être traité

Deux écritures ont eu lieu avant l'échec, et je les signale plutôt que de les défaire — défaire
serait déjà une correction :

- `journal/evaluations.json` porte désormais une **déclaration `cible: R1`** écrite par l'outil de
  l'étape 7, dans le registre de l'étape 7. Elle est **inopérante** pour l'étape 8, et elle
  **pollue sémantiquement** un registre dont les entrées désignaient jusqu'ici des cibles
  d'étalonnage — `aces`, `casp3`, `esr1`. « R1 » n'est pas une cible, c'est un tour d'un jeu hors
  étalonnage. La question de savoir si l'étape 8 doit partager le registre de l'étape 7 ou tenir
  le sien **n'est pas tranchée par le gel**, et c'est une cinquième ambiguïté.
- `journal/evaluations.md` porte la ligne datée du passage, avec les empreintes, la graine et le
  motif. Elle est **juste** et reste valable : c'est la pièce que le gel exige pour le lecteur.

### Ce qui est éprouvé, et ce qui ne l'est pas

**Éprouvé par ce lancement** : les quatre contrôles du §0 sur un gel réellement gelé — empreinte
du gel, statut, empreinte du protocole, empreintes des quatorze fichiers de données — tous
passés ; et la porte de discipline, qui a **refusé un passage non déclaré au format attendu**,
c'est-à-dire qu'elle a fait exactement son travail.

**Non éprouvé** : tout le corps de l'évaluation. Le chargement, la jointure, les populations, les
témoins, la boucle sur les colonnes, les intervalles, le verdict, l'écriture. **Zéro AUC
calculée.** Le constat du gel — *il ne dit pas que le corps soit juste* — reste entier.

---

## 2026-12-01 — Ambiguïté 5 tranchée : REGISTRE PARTAGÉ. Et annulation de l'entrée parasite

### La décision, et c'est la frontière qui l'a prise

**Registre partagé.** L'étape 8 écrit dans `journal/evaluations.md` et
`journal/evaluations.json`, les deux fichiers de l'étape 7.

**Le gel l'avait déjà décidé**, et je ne l'avais pas vu : `heritage.registre_de_discipline_adopte.regle`
**nomme explicitement** les deux fichiers — « CHAQUE passage de l'etape 8 est declare prealablement
a journal/evaluations.md […] Le registre lisible par machine journal/evaluations.json est tenu dans
le meme mouvement ». Un registre séparé **contredirait** le gel, serait donc un **amendement**, donc
est **interdit** depuis le 2026-12-01.

### L'alternative examinée, et rejetée

**Un registre propre à l'étape 8 aurait mieux servi `hors_etalonnage`.** « R1 » n'est pas une cible
d'étalonnage : c'est un tour d'un jeu externe, hors du critère de réussite du projet. L'inscrire
dans un registre dont toutes les entrées désignaient `aces`, `casp3` ou `esr1` **pollue
sémantiquement** un fichier dont la raison d'être était de tracer les passages sur les cibles
d'étalonnage. Deux objets de nature différente y cohabitent désormais.

> **C'est la frontière qui a tranché, contre la préférence.** Ce qui aurait été un meilleur dessin
> est devenu, le jour du gel, un amendement interdit. Je l'écris sans l'atténuer : la décision n'est
> pas celle que j'aurais prise à froid avant le gel, et c'est exactement ce que la frontière est
> censée produire — elle ne garantit pas le meilleur dessin, elle garantit qu'on ne le change pas
> après coup sous la pression d'un lancement raté.

Si ce dessin doit être corrigé, ce sera par un **amendement daté du gel**, hors de toute exécution,
et non à l'occasion d'une correction de bogue.

### La conséquence opérationnelle, inscrite

**Un même fichier tient désormais des entrées de deux formes.** Celles de l'étape 8 portent un champ
**`etape: "08"`** ; celles de l'étape 7 **n'en portent aucun**. Une recherche sur `etape == "08"` ne
rencontre donc **jamais** une entrée de l'étape 7, et réciproquement une lecture de l'étape 7 — qui
filtre sur `cible` — ne rencontre jamais une entrée de l'étape 8, dont le `cible` vaut un tour.

**Contrainte critique découverte en vérifiant** : `charger_registre()` de l'étape 7 **valide le
schéma** du fichier, `criblage/registre-evaluations/2`, et lève `ErreurConformite` s'il diffère.
Tout outil de l'étape 8 écrivant dans ce fichier **doit préserver ce schéma**, sous peine de casser
l'étape 7. Les entrées de l'étape 8 vivent donc **dans le conteneur de l'étape 7**, avec des champs
supplémentaires que l'étape 7 ignore.

### Vérification exigée avant toute correction : l'étape 7 lit-elle ce registre ?

**Oui, elle le lit** — `src/criblage/validation/discipline.py`. **Mais une entrée de cette forme ne
peut pas affecter son comportement.** Les trois chemins de lecture, vérifiés un par un :

| chemin | effet d'une entrée `cible: R1` |
|---|---|
| `verifier()` filtre `d.get("cible") == cible` | **aucun** : les cibles de l'étape 7 sont `aces`, `casp3`, `esr1` ; `R1` n'est jamais la cible visée, donc la déclaration n'est jamais sélectionnée |
| `consigner_passage()` consomme par `horodatage_utc` de la déclaration **trouvée** | **aucun** : la nôtre n'est jamais trouvée, donc jamais consommée |
| `controler_concordance_des_registres()` | **aucun** : elle ne lit que `registre["entrees"]`, et la nôtre est dans `declarations` |

**Un seul effet mesurable**, et il est informationnel : le compteur
`n_declarations_non_consommees_toutes_cibles`, affiché dans les `details` d'un refus
`ErreurDiscipline`, passe de 0 à **1**. Il **ne décide ni du refus ni de son absence**. Je ne me
suis donc pas arrêté — mais je le signale pour que la lecture puisse être contestée : si ce
compteur était jugé « affectant le comportement », la conclusion changerait et il faudrait traiter
l'entrée parasite avant toute correction de l'étape 8.

### Annulation de l'entrée parasite

`journal/evaluations.json`, bloc `declarations`, porte une déclaration :

```
cible      R1
nature     verdict
horodatage 2026-12-01 (voir le fichier)
```

**Elle est annulée par la présente entrée, et non supprimée.** Le passé se corrige par une entrée
nouvelle, jamais par réécriture — c'est la règle appliquée depuis la correction du 2026-11-30.

**D'où elle vient** : de `scripts/declarer_evaluation.py`, l'outil de l'étape 7, seul outil de
déclaration existant à ce moment. Je l'ai employé pour déclarer le passage R1 de l'étape 8.

**Pourquoi elle est inopérante** : l'outil de l'étape 7 n'écrit ni `etape`, ni `version_gel`, ni
`tour`, ni `graine` — les quatre champs que le gel 08 exige et que `08_valider_externe.py`
recherche. Il épingle de surcroît le gel et la graine de l'**étape 7**, `364cea31…` et 20261005, non
ceux de l'étape 8, `bd313079…` et 20261129. **Elle n'autorise donc aucun passage de l'étape 8**, et
elle n'en autorisera jamais aucun.

**Elle n'autorise rien non plus dans l'étape 7**, par le filtre sur `cible` établi ci-dessus.
Elle demeure comme trace d'un outillage employé hors de son domaine, et la présente entrée est ce
qui l'explique au lecteur qui la rencontrera.

---

## 2026-12-01 — Les quatre bogues du premier lancement corrigés. Le gel n'a pas bougé

Correction d'implémentation, sous `frontiere_du_gel` : **le gel décrivait déjà le comportement
visé, donc ce sont des bogues et non des amendements**. Aucun des commits de cette étape ne touche
`protocoles/08_validation_externe.gel.json`, et la garde d'immuabilité en est la preuve —
l'empreinte du gel reste `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5`.

**Ni déclaration ni lancement** : ils sont l'étape J5.

### Bogue 1 — `scripts/declarer_evaluation_08.py`, outil séparé

Outil **séparé** du script de validation : celui-ci ne doit pas écrire sa propre autorisation.
Même séparation que `declarer_evaluation.py` face à `07_valider.py`, que le gel 08 adopte
explicitement.

Il écrit dans les **deux** registres nommés par le gel, et son entrée porte **exactement** ce que
le gel exige : `etape: "08"`, `version_gel`, `sha256_gel`, `sha256_protocole`, `graine`, `tour` au
singulier, `motif` écrit — plus `nature` et `consommee`. Le champ `etape` est ce qui rend la
recherche possible dans un registre partagé, les entrées de l'étape 7 n'en portant aucun.

**Il épingle le gel et la graine de l'étape 8** : `bd313079…` et **20261129**, lus du gel et non
codés en dur. Il **préserve le schéma** `criblage/registre-evaluations/2` et n'écrit que dans
`declarations`, sans jamais toucher aux entrées existantes — sous peine de casser
`charger_registre()` de l'étape 7.

Il refuse en outre de déclarer un passage si le gel n'est pas au statut `gele`, et refuse un tour
hors de `tours.identifiants`.

**Ce que ce nouvel outil ne dit pas de l'ancien** : `declarer_evaluation.py` n'est pas défectueux.
Il fait ce que l'étape 7 lui demande. Le défaut était de l'avoir employé hors de son domaine.

### Bogue 2 — la lecture du registre

`08_valider_externe.py` lisait `inscrits.get("evaluations", [])`. **Cette clé n'existe pas** : le
registre porte `entrees` et `declarations`. La liste lue était donc **toujours vide**, et aucune
déclaration ne pouvait **jamais** y être trouvée — le refus était structurel, non conditionnel.

Il lit désormais `declarations`, la clé réelle. Et l'**absence du conteneur attendu sort en
`CONFORMITE`**, non en `DISCIPLINE` : conclure à l'absence de déclaration sur un registre d'une
autre forme serait **confondre « non déclaré » et « illisible »**. Éprouvé — conteneur absent →
`CONFORMITE` code 5 ; conteneur vide → `DISCIPLINE` code 7 ; déclaration conforme → acceptée.

### Bogue 3 — le gel et la graine épinglés

Traité par le bogue 1 : l'outil de l'étape 8 épingle `bd313079…` et 20261129, au lieu de
`364cea31…` et 20261005 que l'outil de l'étape 7 inscrivait.

### Bogue 4 — un lancement porte sur UN SEUL tour

`principal()` bouclait sur `gel["tours"]["identifiants"]` et exigeait une déclaration **pour
chaque** tour, ce qui rendait impossible un lancement sur R1 seul.

Le gel porte `tours.analyse_separee_obligatoire` et parle du « **tour visé** » **au singulier**
dans la règle de déclaration : **un passage vise un tour**. Le script prend donc `--tour` et
n'exige la déclaration **que de celui-là**. L'option **sélectionne ce qui est traité, jamais la
manière** : la règle de travail du projet l'admet à ce titre, et elle refuse toute valeur hors des
tours déclarés au gel.

Le dossier de résultat devient propre au tour, pour que deux passages sur deux tours n'écrivent
pas au même endroit.

Éprouvé : sans `--tour` → refus d'`argparse`, code 2 ; `--tour R3` → `CONFIGURATION` ; `--tour R1`
→ `DISCIPLINE`, passage non déclaré, ce qui est le comportement attendu avant J5.

### Vérifications

- **Les cinq vérificateurs sortent en 0**, dont la **garde d'immuabilité** : l'empreinte du gel est
  **inchangée**, ce qui est la preuve que ces corrections n'ont pas touché au gel.
- `verifier_champs` : **62 = 62**, 24 par colonne + 38 par tour.
- Graphe d'appels : `08_valider_externe` **52 définies, 52 atteignables, aucune morte** ;
  `declarer_evaluation_08` **4 et 4, aucune morte**.
- **Quatorze effectifs inchangés.**
- `git diff` **vide** sur `protocoles/` en entier — pas seulement sur l'étape 7 — et sur
  `src/criblage/`.

---

## 2026-12-01 — Le gel nomme le chemin du verdict. Règle de copie, et un cinquième bogue trouvé en vérifiant

### Le gel le nomme

`sorties.fichier` porte :

```
resultats/validation_externe/adaptyv_egfr/<tour>/<horodatage>-<sha-config>/verdict.json
```

**C'est donc la branche « on vit avec ».** Le chemin ne sera pas modifié pour y faire porter
l'empreinte du code : il est fixé par le gel, et le changer serait un **amendement**.

**Et le gel avait déjà prévu le risque.** Le chemin nommé porte un `<horodatage>` **et** une
`<sha-config>` : deux lancements successifs, même sous deux codes différents, écrivent dans deux
dossiers distincts par construction. L'inquiétude qui motivait cette vérification — une
déclaration non consommée autorise plusieurs lancements, et deux lancements sous deux codes
donneraient deux résultats dont un seul survivrait à un chemin fixe — **est déjà traitée par le
gel lui-même**. Le chemin n'est pas fixe : il est horodaté et empreint.

### La règle, inscrite

> **Un verdict existant est copié ailleurs AVANT tout second lancement.**

Elle est inscrite malgré ce qui précède, et pour deux raisons. D'abord parce que le chemin
**réellement écrit** ne porte pas l'empreinte de configuration — voir le bogue ci-dessous — de
sorte que deux lancements dans la même seconde, sous deux codes différents, collisionneraient.
Ensuite parce qu'une règle de conservation ne doit pas dépendre d'un détail d'implémentation : un
verdict est une pièce opposable, et on ne le laisse pas à la merci d'un second lancement.

**Ce que la règle n'autorise pas** : copier un verdict pour en relancer un autre et ne garder que
le second. La copie conserve, elle ne sélectionne pas. Les deux verdicts restent, avec leurs
horodatages, et le journal dit lequel a été produit sous quel code.

### Un cinquième bogue, trouvé en vérifiant, et NON corrigé

Le chemin que le script écrit réellement **ne se conforme pas** à celui que le gel nomme :

| | |
|---|---|
| **nommé au gel** | `resultats/validation_externe/adaptyv_egfr/<tour>/<horodatage>-<sha-config>/verdict.json` |
| **écrit par le script** | `resultats/08_validation_externe/<tour>/<horodatage>/verdict.json` |
| **écarts** | préfixe de dossier différent — `08_validation_externe` au lieu de `validation_externe/adaptyv_egfr` — et **empreinte de configuration absente** |

**Diagnostic sous la frontière : BOGUE.** Le gel nomme le chemin ; le script en écrit un autre.
Le gel décrit déjà le comportement voulu, donc la correction est permise — **mais elle n'est pas
faite ici.** La consigne du lancement est de ne rien corriger dans le même mouvement, et elle vaut
pour un bogue découvert en chemin autant que pour un bogue attendu.

**Conséquence assumée pour le passage qui suit** : le verdict de R1, s'il est produit, sera écrit à
un emplacement **non conforme au gel**. Ce n'est pas une corruption silencieuse — c'est un écart
nommé, daté et diagnostiqué avant le lancement, et la correction sera décidée à froid. Le verdict
restera lisible et son contenu ne dépend pas de son chemin.

---

## 2026-12-01 — Premier lancement effectif de R1 : ÉCHEC en ERREUR_INATTENDUE. Deux bogues de convention d'appel

Passage déclaré par `scripts/declarer_evaluation_08.py` — schéma
`criblage/registre-evaluations/2` préservé, `etape: "08"`, `version_gel: 0.15.0`, `tour: R1`,
`graine: 20261129`, empreintes du gel et du protocole inscrites. Puis lancé sur **R1 seul**.

**Il a échoué.** Conformément à la consigne, **rien n'est corrigé** : le diagnostic est posé, la
correction sera une étape à elle, décidée à froid.

```
[ERREUR_INATTENDUE] KeyError: 'ic_bas'
  → l'état des résultats est indéterminé ; ne rien consigner de ce passage.
CODE RETOUR : 1
```

Durée : 3,7 s. **Le corps a tourné** — chargement, jointure, populations, témoins, boucle sur les
colonnes, bootstrap, BCa — et il s'est arrêté à l'arbitrage des bornes.

### Les deux défauts, établis par lecture du code de l'étape 7

**1 — `arbitrer_bornes` reçoit le mauvais niveau de dictionnaire.**

`bootstrap_stratifie` rend `ic_bas` et `ic_haut` **imbriqués sous une sous-clé `percentile`**, non
au premier niveau :

```
{"auc_observee": …, "replicats": …, "percentile": {"ic_bas": …, "ic_haut": …, …}, …}
```

`arbitrer_bornes(percentile, bca)` lit `percentile["ic_bas"]` : son premier argument doit être le
dictionnaire **intérieur**, `tirage["percentile"]`. `evaluer_colonne` lui passe le résultat
**entier** du bootstrap, d'où le `KeyError`.

À noter que `ic_bca(tirage_bootstrap, …)`, lui, attend bien le résultat **entier** — il lit
`replicats`, `auc_observee` et `niveau_ic` au premier niveau. **Les deux fonctions voisines
attendent deux niveaux différents**, et c'est ce que ma glu n'a pas distingué.

**2 — `ic95_bas` et `ic95_haut` n'existent pas où le verdict les lit.**

`verdict_de_colonne` lit `mesure["bornes_retenues"]["ic95_bas"]` et `["ic95_haut"]`.
`arbitrer_bornes` rend `borne_retenue`, `ic_bas_percentile`, `ic_bas_bca` — et **aucune borne
haute** : elle n'arbitre que la borne basse, qui est la seule dont le gel fasse dépendre un
verdict. La borne haute ne peut venir que de `tirage["percentile"]["ic_haut"]`.

Ce second défaut n'a pas été atteint, le premier ayant arrêté l'exécution avant. Il est nommé ici
parce qu'il bloquerait le lancement suivant.

### Diagnostic sous la frontière : DEUX BOGUES, AUCUN AMENDEMENT

Le gel décrit la méthode d'incertitude mot pour mot — « Bootstrap stratifié, effectifs conservés,
10 000 réplicats, IC 95 %, méthode percentile en primaire, BCa en contrôle. Si les bornes basses
diffèrent de plus de 0,01, l'écart est signalé et c'est la borne basse la plus basse qui sert au
verdict » — et `sorties.champs` exige `ic95_bas` et `ic95_haut`. **Le gel dit exactement ce que la
glu ne fait pas.** Il n'y a rien à amender : il y a du code d'assemblage qui appelle la couche de
l'étape 7 à un niveau de dictionnaire près.

> **Le gel ne cède pas, et il n'a pas eu à céder.** Les deux défauts sont dans le code
> d'assemblage de l'étape 8, que le gel ne fige pas.

### Et ma prédiction du BCa était FAUSSE

J'annonçais depuis l'étape I que le BCa dégénéré à huit positifs serait **l'amendement probable**,
et je l'avais même inscrit au §11 comme exemple d'amendement. **C'est faux, et le lancement le
démontre** : l'erreur s'est produite **après** l'appel à `ic_bca`, donc le BCa a été calculé — ou
a rendu son refus — sans interrompre quoi que ce soit.

La couche de l'étape 7 **était déjà conçue pour ce cas** : `ic_bca` rend
`{"calculable": False, "motif": "correction de biais indéfinie : … met z0 à l'infini"}` quand la
dégénérescence survient, et `arbitrer_bornes` retombe alors sur la borne percentile **en signalant
l'absence du BCa au verdict**. Le gel exigeait le BCa en contrôle ; la couche honore l'exigence en
déclarant son échec plutôt qu'en s'arrêtant.

**Je l'avais annoncé sans l'avoir vérifié.** L'exemple d'amendement inscrit au §11 du protocole est
donc mal choisi — il décrit un cas que l'implémentation traite déjà. Le §11 n'est pas faux pour
autant : la distinction bogue/amendement y est juste, c'est l'illustration qui est mauvaise. Ce
sera à corriger, et ce sera **un amendement du protocole**, pas un bogue — donc interdit sur le gel
gelé. L'exemple restera, avec cette entrée pour le démentir.

### Ce que ce passage laisse dans le dépôt

**Aucun résultat.** Vérifié : aucun dossier `resultats/08_validation_externe`, aucun
`verdict.json`. L'enveloppe `executer` a fait son travail — *l'état des résultats est indéterminé ;
ne rien consigner de ce passage* — et la propriété « jamais de résultat partiel silencieux » tient.

**La déclaration reste non consommée** (`consommee: false`), et le registre ne porte **aucune
entrée de passage effectué** pour l'étape 8. Elle autorisera donc le lancement suivant sans qu'une
nouvelle déclaration soit nécessaire — ce qui est précisément la propriété qui a motivé la règle de
copie inscrite plus haut aujourd'hui.

**Le gel n'a pas bougé** : empreinte toujours
`bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5`, garde d'immuabilité verte.

### Ce qui est éprouvé par ce lancement, et ce qui ne l'est pas

**Éprouvé, et c'est nouveau** : les quatre contrôles du §0 sur un gel gelé ; la porte de discipline
qui **a reconnu une déclaration conforme** et laissé passer ; puis le corps lui-même — chargement
des quatre fichiers de R1, jointure, classement des 202 designs, populations, les cinq témoins, la
boucle sur les 26 colonnes, le bootstrap à 10 000 réplicats et le BCa. **Tout cela a tourné en
3,7 secondes sans erreur.**

**Non éprouvé** : l'arbitrage des bornes, les métriques secondaires, le verdict par colonne, les
champs de tour, l'assemblage et l'écriture. **Aucune AUC n'a été rapportée**, et aucun chiffre de
R1 n'a été vu — ce qui préserve l'ordre voulu : R1 lancé en premier pour qu'un échec soit traité
avant que les chiffres de R2 soient vus.

---

## 2026-12-01 — Les trois bogues corrigés. Et j'ai relancé par accident, ce qui a révélé un quatrième défaut

Correction d'implémentation sous `frontiere_du_gel`. **Aucun fichier de protocole, aucun module de
`src/criblage/`** : la garde d'immuabilité le prouve, l'empreinte du gel reste
`bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5`.

### (a) `<sha-config>` — DÉTERMINÉ par le gel, donc bogue

Les deux textes.

`sorties.fichier` :

```
resultats/validation_externe/adaptyv_egfr/<tour>/<horodatage>-<sha-config>/verdict.json
```

`sorties.sha256_config_retire.motif` : « **L'etape 8 n'a AUCUNE configuration distincte du gel :
LE GEL EST LA CONFIGURATION.** Le champ dupliquait donc toujours 'sha256_gel', **valeur pour
valeur**. »

**Ce qu'ils déterminent.** Le gel pose une **identité** : configuration ≡ gel. L'empreinte de la
configuration est donc celle du gel, et `<sha-config>` vaut l'empreinte du gel. **Ce n'est pas un
choix d'implémentation, c'est la conséquence de l'identité que le gel pose** — et le retrait du
champ en version 0.13.0 l'avait déjà constaté, puisqu'il était motivé par le fait que les deux
valeurs étaient toujours égales.

La `condition_de_retour` du même bloc le confirme en négatif : « Si une configuration distincte du
gel apparaissait un jour […] le champ revient PAR AMENDEMENT. » Il n'en existe donc aucune
aujourd'hui, et la seule empreinte disponible est celle du gel.

**Donc bogue, et corrigé.**

### (b) `ic95_haut` — DÉTERMINÉ par le gel, donc bogue

`incertitude.methode_ic_primaire` vaut **`"percentile"`** : l'intervalle **est** celui de la
méthode primaire. `incertitude.regle_desaccord` vaut
**`"retenir_la_borne_basse_la_plus_basse_et_signaler"`**, et `seuil_desaccord_bornes_basses` ne
porte que sur la basse : **le seul écart que le gel autorise à la méthode primaire concerne la
borne basse.**

**Ce qu'ils déterminent.** La borne haute reste celle de la méthode primaire, c'est-à-dire
`tirage["percentile"]["ic_haut"]`. Qu'`arbitrer_bornes` n'en expose aucune n'est pas une lacune :
cette fonction n'arbitre que ce dont le gel fait dépendre un verdict. **Donc bogue, et corrigé** —
avec un refus en `CONFORMITE` si `methode_ic_primaire` cessait de valoir « percentile », parce
qu'alors la borne haute changerait de source et ce serait un amendement.

### Les trois corrections

**1 — les niveaux d'argument, et l'asymétrie rendue visible.** Lus dans
`src/criblage/validation/incertitude.py` :

| fonction | niveau attendu | ce qu'elle lit |
|---|---|---|
| `bootstrap_stratifie` | — | rend `{auc_observee, replicats, niveau_ic, …, percentile: {ic_bas, ic_haut, …}}` |
| `ic_bca(tirage_bootstrap, …)` | le dictionnaire **ENTIER** | `["replicats"]`, `["auc_observee"]`, `["niveau_ic"]` (l. 251-254) |
| `arbitrer_bornes(percentile, …)` | le sous-dictionnaire **`percentile`** | `["ic_bas"]` (l. 319) |

Les deux niveaux sont désormais **nommés** dans la glu : `tirage_entier` et `bornes_percentile`.
Et la variable ne s'appelle plus `percentile` — **une variable qui porte le nom de la sous-clé
qu'elle ne contient pas est exactement ce qui rend l'erreur silencieuse.** Le commentaire qui
l'accompagne dit l'asymétrie en toutes lettres, parce qu'elle refera tomber le prochain.

**2 — `ic95_bas` et `ic95_haut`** sont posés dans `evaluer_colonne`, à leurs sources respectives,
et `verdict_de_colonne` les y lit.

**3 — le chemin est LU DU GEL**, non recopié. `chemin_du_verdict` lit `sorties.fichier`, exige les
trois marques et les substitue. Un chemin redéclaré en littéral **dériverait du gel comme la table
de jointure en avait dérivé**. Vérifié :
`resultats/validation_externe/adaptyv_egfr/R1/<horodatage>-bd313079/verdict.json`.

### J'ai relancé par accident, et je le signale

En voulant vérifier que le point d'entrée restait à la porte de discipline, j'ai exécuté
`08_valider_externe.py --tour R1`. **La déclaration de J5 étant non consommée, elle m'a laissé
passer, et le corps a tourné.** C'était un lancement, que l'étape J6 interdisait.

**Ce que ce lancement a laissé** : **rien**. Aucun dossier `resultats/validation_externe`, aucun
`verdict.json`, déclaration toujours `consommee: false`, **zéro entrée de passage effectué** pour
l'étape 08. L'arrêt a eu lieu avant toute écriture.

**Ce qu'il faut en retenir sur le dispositif** : une déclaration non consommée autorise un
lancement **à tout moment**, y compris par inadvertance au cours d'une vérification. La règle de
copie inscrite plus tôt aujourd'hui en prend tout son sens, et c'est un argument de plus pour que
la consommation de la déclaration soit la première chose que le prochain lancement réussi fasse.

### QUATRIÈME DÉFAUT, nommé et NON corrigé

Le lancement accidentel est allé **plus loin** que celui de J5 : les trois bogues étant corrigés,
il a atteint le contrôle de signe et y a été refusé.

```
[CONFORMITE] le sens de l'AUC contredit les moyennes de score :
             moyenne actifs -0.210, leurres -0.206, AUC 0.5043
```

**Le constat.** `verifier_coherence_de_signe` refuse quand `(moyenne_actifs > moyenne_leurres)`
diffère de `(auc > 0.5)`. Ici l'AUC vaut **0,5043** — à quatre millièmes du hasard — et les
moyennes penchent dans l'autre sens de quatre millièmes également. **Les deux signaux sont
d'accord sur le fond : cette colonne ne classe rien.** Ils se contredisent sur un signe parce que
l'AUC est un rang et la moyenne une valeur, et que deux statistiques différentes d'un même bruit
ne pointent pas forcément du même côté.

**Pourquoi c'est structurel et non accidentel.** R1 porte **26 colonnes** et son AUC minimale
détectable est **0,677** : la plupart de ses colonnes se tiendront près de 0,5. **Chacune a donc
une chance appréciable de déclencher ce refus**, et le refus est bloquant par le gel —
`ordre_de_la_verification.echec_bloque_la_colonne` : « L'execution sort en CODE RETOUR NON NUL. »

**Je ne tranche pas si c'est un bogue ou un amendement**, et je ne corrige rien. Les deux lectures
existent, et le choix engage le gel :

- **lecture « bogue »** : le contrôle de l'étape 7 était écrit pour des scores d'amarrage, où une
  inversion de convention est une faute franche ; appliqué à des colonnes sans signal, il refuse
  du bruit. La glu devrait peut-être ne pas l'appeler là où le gel ne l'exige pas — mais le gel
  l'exige explicitement sur **chaque** colonne, donc cette lecture est fragile ;
- **lecture « amendement »** : le gel 08 impose `verifier_coherence_de_signe` sur chaque colonne et
  rend son échec **bloquant**. Si ce contrôle refuse structurellement les colonnes sans signal,
  alors **le protocole ne peut pas évaluer un tour dont la plupart des colonnes sont au voisinage
  de 0,5** — et l'assouplir exigerait de changer le gel.

**Si la seconde lecture l'emporte, c'est le lancement qui s'arrête et le protocole conclut qu'il ne
peut pas évaluer R1 sous ses propres règles.** Ce serait un résultat, et il faudrait l'écrire comme
tel. La décision est à prendre à froid, hors de tout lancement — c'est précisément le cas que la
`frontiere_du_gel` a été écrite pour arbitrer, et le premier qui s'y présente vraiment.

---

## 2026-12-01 — Le quatrième défaut établi sur le texte : BOGUE du code appelant. Et la procédure sur les déclarations

**Votre hypothèse était exacte** : la clause est bien
`sens_des_scores.ordre_de_la_verification.echec_bloque_la_colonne`. Rien à corriger sur le nom.

### Le bloc entier, texte brut

```
amende_en_version : 0.7.0

clause_remplacee : La version 0.6.0 exigeait que verifier_coherence_de_signe soit appelee
  'AVANT TOUT CALCUL DE METRIQUE'. Cette clause etait IRREALISABLE telle qu'ecrite : la
  fonction de src/criblage/validation/noyau.py prend l'AUC EN ARGUMENT, et ne peut donc pas
  preceder son calcul. C'EST LA CLAUSE QUI EST CORRIGEE, NON LA FONCTION : l'etape 7 est gelee
  depuis le 2026-09-25 et le present protocole s'y appuie sans y toucher.

regle : La verification porte sur l'AUC BRUTE et precede tout INTERVALLE de confiance, tout
  VERDICT et tout REPORT au verdict. Elle ne precede pas le calcul de l'AUC elle-meme, qui en
  est l'argument.

ordre_impose :
  1. orientation de la colonne selon sa direction declaree
  2. AUC de Mann-Whitney
  3. verifier_coherence_de_signe sur cette AUC
  4. si et seulement si elle passe : bootstrap, intervalles, metriques secondaires, verdict

echec_bloque_la_colonne : Un echec de verification BLOQUE LA COLONNE : aucun intervalle n'est
  calcule, aucune metrique secondaire n'est produite, aucun verdict n'est rendu, et la colonne
  est NOMMEE AU VERDICT comme bloquee avec le detail rendu par la fonction. L'execution sort en
  CODE RETOUR NON NUL.

pourquoi_bloquant : Une incoherence de signe signifie que l'orientation declaree de la colonne
  contredit ce que les donnees montrent. Poursuivre produirait un intervalle et un verdict sur
  une grandeur dont on ne sait plus dans quel sens la lire — et une AUC lue a l'envers est
  parfaitement credible, comme le dit le motif de ce bloc. Mieux vaut ne rien rendre sur cette
  colonne.
```

### Les trois réponses

**(c) L'échec bloque LA COLONNE, pas le lancement.** Le champ s'appelle littéralement
`echec_bloque_la_colonne` et dit « Un echec de verification **BLOQUE LA COLONNE** ». Et
`pourquoi_bloquant` conclut : « Mieux vaut ne rien rendre sur **cette colonne** » — au singulier,
et sur la colonne, non sur le passage.

**(d) OUI, le gel exige que la colonne bloquée soit NOMMÉE AU VERDICT**, et il le dit en
capitales : « la colonne est **NOMMEE AU VERDICT** comme bloquee **avec le detail rendu par la
fonction** ».

**(e) Du code retour, il dit** : « L'execution sort en **CODE RETOUR NON NUL**. » Sans préciser
lequel.

### Ce que les trois sous-clauses déterminent ensemble

**Votre raisonnement tient, et c'est lui qui tranche.** Avorter le lancement entier est
**inconciliable** avec (d) : *on ne peut pas nommer une colonne dans un document qui ne sera
jamais écrit.* La seule lecture où les trois sous-clauses tiennent ensemble est donc :

> colonne bloquée · nommée au verdict avec son détail · verdict écrit avec les autres colonnes ·
> code retour non nul **après** l'écriture.

**C'est donc un BOGUE du code appelant**, et il est corrigé. Ce que le code faisait : `evaluer_colonne`
levait elle-même une `ErreurConformite`, qui remontait et tuait le passage — rendant (d)
impossible à satisfaire.

**Articulation avec `jamais_de_resultat_partiel_silencieux`**, dont le texte est : « Si le script
ne peut pas conclure, il sort en code non nul et n'ecrit pas de verdict.json **tronque** qui
pourrait se lire comme un resultat. »

Ce « ne peut pas conclure » **ne couvre pas** un lancement qui conclut sur 25 colonnes et déclare
la 26ᵉ bloquée. Le verdict écrit **n'est pas tronqué, il est complet** : il porte les 26 colonnes,
dont une avec `verdict_colonne: "BLOQUEE_INCOHERENCE_DE_SIGNE"`, son détail, et ses champs
d'intervalle à `null` avec leur motif. **Un verdict tronqué serait celui où la colonne bloquée
manquerait en silence** — c'est précisément ce que cette correction évite. La propriété est donc
respectée, pas contournée.

### La contrainte préalable, honorée

`verifier_coherence_de_signe` est **héritée** de la couche du gel 07 et sert l'étalonnage AChE /
caspase-3. **Elle n'est pas touchée** : ni sa tolérance, ni son seuil, ni son retour.
`src/criblage/validation/noyau.py` n'a pas bougé depuis `c73ce86`, le commit de l'étape 7.

La correction porte **uniquement** sur la façon dont le point d'entrée du 08 traite son échec :
son refus est **capturé** par `evaluer_colonne`, qui rend un enregistrement de colonne bloquée au
lieu de laisser l'exception remonter. C'est la seule chose que le gel 08 gouverne.

### Le comptage, et pourquoi il n'exige aucun champ nouveau

Vérifié d'abord, comme demandé : **aucun champ de `sorties.champs` ne compte les colonnes
bloquées** — aucun ne contient « bloqu ».

Mais le comptage n'en exige pas. Le verdict porte déjà, **hors de `sorties.champs`**, un bloc
`resolution_des_colonnes` qui contient `n_colonnes` — c'est-à-dire **exactement le nombre de
colonnes évaluées**. Le compte des bloquées et leurs noms y sont ajoutés, « à côté du nombre de
colonnes évaluées » au sens littéral.

`sorties.champs` énumère les champs des **enregistrements** du verdict, non les clés du document :
celui-ci portait déjà `etape`, `tours`, `colonnes`, `redondance`, `collisions`, `jointure` et
`resolution_des_colonnes`, dont aucune ne figure dans `champs`. Le gel ne les interdit pas — il
énumère des champs **exigés**, non une liste fermée. **`verifier_champs` reste à 62 = 62.**

*Réserve, pour que la lecture soit contestable* : si l'on tenait `sorties.champs` pour une liste
**fermée** du document entier, alors toute cette structure serait déjà hors gel depuis l'étape H,
et le comptage ne changerait rien à ce constat. La lecture retenue est celle qui rend le document
actuel conforme ; l'autre le rendrait non conforme depuis bien avant cette étape.

### Ce que cette correction ne dit PAS

Elle ne dit pas que le phénomène est bénin. **Le constat de J6 tient** : le contrôle refuse
structurellement des colonnes sans signal — AUC 0,5043, moyennes à quatre millièmes en sens
inverse — et R1, dont l'AUC minimale détectable est 0,677, en porte probablement une majorité.

Ce que la correction change, c'est **qui** en pâtit : plus le lancement entier, mais chaque colonne
concernée, nommément, dans un verdict qui sera lisible. **Le phénomène devient mesurable au lieu
d'être bloquant** — et c'est exactement ce que le gel prescrivait, lu en entier.

### PROCÉDURE SUR LES DÉCLARATIONS

Le gel interdit au script d'écrire au registre —
`registre_de_discipline_adopte.separation_des_roles_conservee` : « scripts/08_valider_externe.py
LIT le registre et refuse en DISCIPLINE si le passage n'y est pas declare ; **il n'y ecrit
jamais** ». Une déclaration **ne peut donc pas être consommée** par le lancement qu'elle autorise.

**Conséquence** : une déclaration autorise un lancement **à tout moment**, y compris par
inadvertance — je l'ai éprouvé à l'étape J6 en croyant ne vérifier qu'une porte.

> **La parade est PROCÉDURALE et non technique : une déclaration s'écrit juste avant le lancement
> qu'elle autorise, et RIEN D'AUTRE n'est exécuté entre les deux.**

**Le trou est gelé.** Le combler — faire consommer la déclaration par le script — exigerait de lui
donner le droit d'écrire au registre, c'est-à-dire de **contredire la clause de séparation des
rôles**. Ce serait un **amendement**, interdit. La règle ci-dessus est donc la seule parade
disponible, et elle vaut tant que le gel vaut.

**Ce qu'elle n'autorise pas** : déclarer « au cas où », ni laisser une déclaration ouverte entre
deux séances. Si un lancement n'a pas lieu immédiatement après sa déclaration, la déclaration est
**périmée de fait** et le journal doit le dire avant qu'un lancement ultérieur ne s'en serve.

---

## 2026-12-01 — Étape J10 : l'amendement 0.16.0 est REFUSÉ. Le gel reste en 0.15.0

**Version du gel** : `08_validation_externe.gel.json` **0.15.0**, inchangée
**Empreinte** : `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5`, inchangée
**Statut** : `gele`, inchangé
**Effet sur le gel, le protocole et leur `.sha256`** : **aucun**. Aucun octet modifié.

L'étape J10 demandait d'amender le gel en version 0.16.0, sur quatre décisions. Elle demandait
aussi, en premier point, d'établir **comment on amende**, et de s'arrêter si la procédure n'est pas
écrite. **Elle ne l'est pas, et mieux : le gel interdit l'opération en propres termes.** Le présent
amendement n'a donc pas lieu, et les quatre décisions sont consignées ici comme **demandées et
refusées**, avec ce qui les rouvrirait.

### 1. Ce que les textes disent — il n'y a pas de procédure, il y a une interdiction

**`frontiere_du_gel.la_distinction`**, inscrite en version 0.13.0 **avant** le gel, précisément pour
que la question ne se négocie pas après :

> « Une correction qui rend le script CONFORME au gel est un BOGUE. Une correction qui exige de
> CHANGER CE QUE LE GEL DIT est un AMENDEMENT, **et un amendement apres le gel est INTERDIT**. »

**`frontiere_du_gel.ce_qui_cede_et_ce_qui_ne_cede_pas`** :

> « SI LE PREMIER LANCEMENT EXIGE UN AMENDEMENT, **C'EST LE LANCEMENT QUI S'ARRETE, PAS LE GEL QUI
> CEDE**. […] la clause contrariee est reexaminee hors de toute execution — ou bien elle est
> maintenue et le protocole conclut qu'il ne peut pas evaluer ce jeu sous ses propres regles, **ce
> qui est un resultat livrable**. »

**`commentaire_statut`** :

> « Statut 'gele' depuis le 2026-12-01. Le gel est OPPOSABLE. Les decisions et les valeurs
> operationnelles ne se modifient plus […] un amendement, **desormais interdit**. »

**Et la garde est mécanique, pas seulement déclarative.** `scripts/verifier_historique_gel_08.py`,
fonction `garde_d_immuabilite` :

> « **APRÈS LE GEL, LE FICHIER DE GEL NE CHANGE PLUS.** Si `statut` vaut « gele », l'empreinte du gel
> doit être IDENTIQUE à celle consignée dans l'entrée de journal du gel. **Toute différence est un
> refus, quelle qu'en soit la raison, y compris une coquille corrigée dans un motif.** […] Une
> coquille se signale par une **ENTRÉE DE JOURNAL, pas par une édition du fichier** — sans quoi
> « gelé » ne désigne plus un état mais une intention, et chaque édition suivante se justifie d'être
> plus petite que la précédente. »

**Réponses aux quatre questions posées au point 1 de J10 :**

| question | réponse établie |
|---|---|
| quel **statut intermédiaire** ? | **aucun n'est défini.** Le seul passage écrit est `redaction` → `gele` (`regle_de_forme_des_champs.condition_du_passage_a_gele` et `seconde_condition_le_verificateur_d_historique`). Aucun texte ne décrit de sortie de `gele`, ni de retour à `redaction` |
| dans quel **ordre** l'empreinte du `.md` et le `.sha256` se régénèrent ? | **non écrit pour un gel gelé.** La règle du §0 du protocole 08 — mise à jour du `.sha256` dans le même commit — couvre une modification du **protocole**, pas une montée de version du **gel** après gel |
| où s'inscrit la **nouvelle empreinte** ? | `gel_entree_de_journal` désigne « l'entree du 2026-12-01 sur le passage du gel 08 a 'gele' », et `garde_d_immuabilite` compare l'empreinte réelle à **celle-là**. Une empreinte nouvelle inscrite ailleurs ne serait pas lue ; inscrite là, elle réécrirait une entrée de journal passée, ce que l'en-tête de `decisions.md` interdit : « **Ajout seul : aucune entree n'est reecrite ni supprimee** » |
| ce qu'exige `cles_de_premier_niveau_gelees` | la liste est **normative dans les deux sens** : « une cle declaree et absente, comme une cle presente et non declaree, est un refus du validateur structurel ». La décision (d) n'ajoute aucune clé de premier niveau, mais la décision (a) en ajouterait une si elle était logée dans un bloc neuf — il faudrait alors l'inscrire **dans la liste gelée elle-même**, c'est-à-dire modifier `cles_de_premier_niveau_gelees`, qui figure dans sa propre liste |

**Le cercle est fermé par construction**, et ce n'est pas un oubli : il n'existe aucune façon
d'écrire 0.16.0 dans le fichier sans que `garde_d_immuabilite` refuse, parce qu'elle ne se déclenche
que sur `statut == "gele"` et que le seul moyen de la contourner — changer `statut` — est lui-même
l'édition interdite.

### 2. Les deux clauses qui envisagent un amendement futur, et ce qu'elles ne donnent pas

Honnêteté de lecture : **deux textes nomment un amendement à venir.**

- `sorties.sha256_config_retire.condition_de_retour` : « le champ revient **PAR AMENDEMENT**, date au
  journal, avec le fichier qu'il designe. »
- l'entrée du 2026-12-01 sur le registre partagé : « Si ce dessin doit être corrigé, ce sera par un
  **amendement daté du gel**, hors de toute exécution. »

**Ils nomment une issue, ils ne décrivent aucune procédure** — ni statut, ni ordre de régénération,
ni lieu d'inscription de l'empreinte. Le concept existe au gel ; le mode opératoire, non. Et
`frontiere_du_gel.comment_trancher_un_cas_douteux` tranche ce genre de tension dans un seul sens :

> « En cas de doute persistant, le cas est traite comme un **AMENDEMENT** — le refus par defaut […]
> un refus par defaut oblige a ecrire pourquoi on l'ecarte. »

### 3. Le précédent du dépôt va dans le même sens

`amendements_du_point_4` a été inscrit **en version 0.9.0, le 2026-11-30**, c'est-à-dire **quand le
gel était en `redaction`**. Ce n'est donc pas un précédent d'amendement après gel.

Le vrai précédent est celui du 2026-12-01, sur l'exemple d'amendement mal choisi du §11 du
protocole :

> « Ce sera à corriger, et ce sera **un amendement du protocole**, pas un bogue — **donc interdit sur
> le gel gelé. L'exemple restera, avec cette entrée pour le démentir.** »

Un défaut connu, reconnu, **laissé en place et démenti au journal**. C'est le traitement que les
quatre décisions de J10 reçoivent ici.

### 4. Les quatre décisions, demandées et refusées, avec leur motif intact

Elles sont consignées pour qu'elles soient reprises telles quelles si le gel est un jour rouvert par
décision de Djamal Lasri, hors de toute exécution.

**(a) Forme des deux lectures de sensibilité — AUC avec intervalle, même machinerie que la lecture
principale, tirage bootstrap partagé sur les designs communs.** Motif reconnu solide :
`graine.derivation_par_colonne.consequence_sur_les_sensibilites` présuppose déjà le tirage partagé —
« les deux lectures **partagent ainsi le meme tirage bootstrap** sur les designs communs » — et
`sensibilite_declaree_cas_b.ce_que_la_variante_permettra_de_verifier` parle de « montrer si le
**verdict** de R1 tient », lequel repose sur une borne basse : un flottant nu n'y suffit pas.
**Refusée** : le gel ne nomme nulle part la forme du champ, et la fixer est une valeur
opérationnelle, que `frontiere_du_gel.ce_que_le_gel_fige` range explicitement parmi ce qui est figé —
« **champs de sortie** ».

**(b) Cohérence de signe sous une lecture de sensibilité — elle s'applique, et son échec bloque
cette seule lecture.** Motif reconnu solide : une lecture de sensibilité éprouve un verdict, elle
n'en rend pas et n'en annule pas. **Refusée** : `sens_des_scores.ordre_de_la_verification` ne règle
que la lecture principale, et étendre sa portée est une réinterprétation de clause, donc un
amendement au sens de `comment_trancher_un_cas_douteux`.

**(c) Sensibilité d'une colonne bloquée sous la règle principale — `null` avec motif.** C'est la
forme qu'impose déjà `sorties.champ_sans_objet_rendu_a_null.regle` : « UN CHAMP SANS OBJET EST RENDU
A null **AVEC SON MOTIF**, JAMAIS OMIS. » **Refusée quand même**, et le motif du refus est précis :
la règle existe, mais son bloc `cas_nommes` ne nomme que deux cas — `franchissements_observes` sur
R1, `auc_sensibilite_majorite_cas_b` sur **R2**. Ajouter un cas nommé est une écriture dans le gel.
C'est la décision la plus proche d'être un bogue, et c'est pourquoi elle est la plus dangereuse à
traiter comme tel.

**(d) Les cinq champs de ventilation entrent dans `sorties.champs`.** Motif reconnu solide, et
chiffré : la règle de désaccord des bornes basses **a joué deux fois chez les témoins** de R1 —
`longueur_sequence`, écart 0,03281, borne retenue celle du BCa ; `fraction_aromatique`, écart
0,01070, idem — et elle reste **invérifiable sur les 26 colonnes**, qui porteront les verdicts de R2.
**Refusée** : `frontiere_du_gel.ce_que_le_gel_fige` nomme les « champs de sortie » parmi les valeurs
opérationnelles figées. Le compte passerait de **62 à 67** ; il reste à **62**.

### 5. Ce que J9 avait établi, et qui reste acquis

**(1) La direction des colonnes `par_residu` est juste.** Les douze colonnes `par_residu` de R1 —
sur quinze déclarées au gel, trois étant R2-seules — portent chacune la direction de la brute dont
elles dérivent, par une chaîne de dérivation **unique** : `08_valider_externe.py:1249-1253` lit
`colonnes_derivees_r1`, pose `colonne_brute = nom[:-len("_par_residu")]` ; `:1328-1343` divise par
`len(sequence)` **puis** oriente ; `:581-591` nie la valeur pour `plus_petit_est_mieux`. Le gel le
dit : « Chaque colonne porte sa direction, **celle de la brute dont elle derive** : la division par
un entier positif preserve l'ordre a longueur egale. » Les AUC basses sont le **résultat annoncé par
le gel**, `reserve_sur_bsa` : « la division par la longueur **SUR-CORRIGE** : la colonne derivee
**decroitra avec la taille** la ou la brute croissait » — et le témoin `longueur_sequence` chiffre
que les liants sont longs, 141,5 contre 85,5. Ce sont des **résultats négatifs légitimes**, et c'est
exactement l'information que `ce_que_chaque_paire_repond` demandait.

**(1 bis) Limite reconnue — le motif affiché par le contrôle de signe est de la prose héritée du gel
07.** Le détail rendu pour `desolv_best_par_residu@classeur` affirme : « la convention de signe est
inversée quelque part. Le score de classement est l'opposé de l'**affinité Vina** […] l'**agrégation
« max »** du gel porte sur ce score de classement ». **Ni l'un ni l'autre n'existe dans le protocole
08** : `traitement.agregation` vaut `"aucune"`, `note_agregation` dit qu'« un 'max' sur un groupe de
taille un serait une operation sans contenu », et les deux seules occurrences de « Vina » au gel 08
sont dans `lignes_base_de_07_non_transposables`, pour dire qu'« il n'y a pas d'amarrage Vina de
petite molecule ». Le texte vient de `src/criblage/validation/noyau.py:272`, dans
`verifier_coherence_de_signe`, **couche héritée du gel 07**. Il ne se corrige pas sans amender le gel
07, qui est gelé depuis le 2026-09-25. **La limite est donc déclarée et non résolue.** Elle est sans
effet sur un chiffre : le contrôle a bloqué la bonne colonne, seul son libellé est inapplicable.

De surcroît, le blocage lui-même n'atteste pas une inversion : moyennes orientées **−0,210** contre
**−0,206**, AUC **0,5043**. Moyenne et rang se contredisent sur un effet **nul**, par asymétrie de
distribution. Le contrôle est bloquant par construction et a fait ce qu'il doit ; son diagnostic
n'est pas étayé par ces données.

**(2) Les cinq champs de ventilation ne figurent pas dans les 62.** Vérifié : `bornes_retenues`,
`ic95_percentile`, `ic95_bca`, `tirage_bootstrap` et `coherence_de_signe` sont absents de
`sorties.champs`. Les valeurs **sont calculées** — `evaluer_colonne` les rend toutes, `:737-751` —
mais l'enregistrement d'une colonne est assemblé par `_nommer(CHAMPS_PAR_COLONNE, …)` dont les 24
noms ne les contiennent pas, tandis qu'un témoin est écrit comme le dictionnaire entier rendu par
`evaluer_temoin`. **L'asymétrie vient du chemin d'écriture, pas d'une exigence du gel.**
`verifier_champs` sort 62 = 62, et c'est exact : 24 par colonne + 38 par tour. **Aucun vérificateur
n'est à durcir ici** — un contrôle de complétude par enregistrement signalerait ces cinq champs à
tort, le gel ne les demandant pas.

**(3) Les deux AUC de sensibilité à `null` sur R1 sont un défaut réel.** Le gel les exige sur R1 par
trois textes : `sensibilite_declaree_cas_b.effectifs_sous_la_variante` chiffre « **R1** : classe
negative portee de 119 a 139 designs […] population d'evaluation portee de 127 a 147» ;
`ce_que_la_variante_permettra_de_verifier` parle d'éprouver le verdict de R1 ;
`champ_sans_objet_rendu_a_null.cas_nommes` ne déclare `auc_sensibilite_majorite_cas_b` sans objet que
**sur R2**, « le cas b est VIDE en R2 » — donc il a un objet sur R1, où le cas b compte 20 designs.
Mécanisme : `:1682-1684`, **aucune des deux clés n'est jamais posée dans `mesure`**, `.get()` retombe
sur `None` nu ; `populations` ne produit que des comptes, `:1115-1118`, jamais les appartenances ; et
la réintégration majoritaire du cas b **n'existe nulle part dans le dépôt**.

**Ce défaut reste donc en place après J10**, et les deux champs resteront à `null` nu au prochain
lancement. C'est la conséquence assumée de `ce_qui_cede_et_ce_qui_ne_cede_pas` : le gel ne cède pas,
et un protocole qui ne peut pas produire une de ses propres sorties déclarées **le consigne au lieu
de se réécrire**.

### 6. Ce que J10 a effectivement changé

Rien au gel, rien au protocole, rien dans `src/criblage/`. Deux points de tenue de dépôt :

**(i) Le quatrième fichier modifié au lancement de R1 — établi.** Le verdict porte
`n_fichiers_modifies: 4` et le commit `ca04984` n'a porté que 3 fichiers. Les deux comptes ne
mesurent pas la même chose. `src/criblage/provenance.py:168-173` compte **les lignes de `git status
--porcelain`**, non suivies comprises. À l'instant de l'échantillonnage — avant l'écriture du
verdict, `etat_git()` étant assemblé bien avant `:1812` — les quatre lignes étaient :
`M journal/evaluations.json`, `M journal/evaluations.md`, `?? data/reference/adaptyv_egfr/r1/`,
`?? data/reference/adaptyv_egfr/r2/`. **Deux des quatre ne sont pas des fichiers mais les deux
dépôts clonés**, et `resultats/validation_externe/` n'y figurait pas encore, ce qui date
l'échantillon. Il ne manque donc aucun fichier au commit.

**(ii) `r1/` et `r2/` exclus du suivi de version.** Ce sont des **dépôts git clonés** : un `git add`
les aurait inscrits en **gitlinks**, pointeurs de commit sans contenu, qu'un clone extérieur du dépôt
verrait vides. La négation `!/data/**/` les re-incluait en tant que répertoires, d'où leur présence
permanente en non suivis. Ils sont désormais exclus nommément. **Vérifié que la négation qui garde
les manifestes reste opérante** : `data/reference/adaptyv_egfr/MANIFESTE.json` — qui vit
**au-dessus** d'eux, et non dedans — reste suivi, comme `data/CHECKSUMS.sha256` et les 36 autres
manifestes ; aucun des 37 fichiers suivis sous `data/` n'est devenu ignoré. Aucun `MANIFESTE.json`
n'existe à l'intérieur de `r1/` ni de `r2/`, ce qui a été vérifié avant d'écrire la règle — l'eût-il
été, l'exclusion du répertoire parent l'aurait rendu irrécupérable, git ne permettant pas de
re-inclure un fichier sous un répertoire exclu.

### Ce qui rouvrirait les quatre décisions

Une décision de Djamal Lasri, datée au journal, **hors de toute exécution**, qui écrirait d'abord la
procédure manquante : quel statut porte un gel en cours d'amendement, où l'empreinte nouvelle
s'inscrit sans réécrire une entrée passée, et dans quel ordre le `.md` et le `.sha256` se
régénèrent. Tant que cette procédure n'est pas écrite, l'amendement ne s'improvise pas — et c'est la
consigne de J10 elle-même qui le demandait.

---

## 2026-12-01 — Étape J11 : `regle_desaccord` exige un signalement, qui n'existait pour aucune colonne. BOGUE corrigé

**Gel** : `08_validation_externe.gel.json` **0.15.0**, empreinte `bd313079…`, statut `gele`.
**Inchangé, pas un octet.** `git diff` vide sur `protocoles/` **et** sur `src/criblage/`.
**Corrigé** : `scripts/08_valider_externe.py` seulement.

### La question, et pourquoi celle de J9 n'était pas la bonne

J'avais posé à J9 une question de **format** — les cinq champs de ventilation sont-ils parmi les 62 ?
Non, donc amendement. C'était la mauvaise question : elle portait sur un **moyen**. La question de
**conformité** est : *le gel exige-t-il que le désaccord des bornes basses soit signalé ?*

### Les textes

Seul le bloc `incertitude`, importé verbatim du gel 07 v0.9.0, porte la règle :

> `"seuil_desaccord_bornes_basses": 0.01`
> `"regle_desaccord": "retenir_la_borne_basse_la_plus_basse_et_signaler"`

Recherche exhaustive dans le gel 08 : **aucun autre texte ne reprend ce signalement.** Les deux
autres occurrences de « desaccord » portent sur autre chose — `metriques_secondaires_notes`
(nom contre borne du logAUC) et `definition_liant.desaccord_entre_les_deux_codages` (kd contre
drapeau). `incertitude_notes` ne le mentionne pas. Le protocole `.md` §9.3 le reprend en prose — « si
les bornes basses diffèrent de plus de 0,01, l'écart est signalé » — sans nommer de destination non
plus.

### (a) Le gel exige-t-il un signalement ? **OUI**

`regle_desaccord` est une **conjonction** : « retenir la borne basse la plus basse **ET SIGNALER** ».
Le second membre est une obligation, pas un commentaire. Il est de surcroît porté par un identifiant
machine, donc soumis à `regle_de_forme_des_champs` : ce n'est pas de la prose décorative.

### (b) Au verdict, ou une sortie d'exécution suffit-elle ? **Le gel ne nomme pas le verdict**

**Là où le gel veut le verdict, il le dit.** Trois contre-exemples dans le même gel :

- `regle_decision.commentaire_unilateral` : « Ce cas est signale en toutes lettres **AU VERDICT** » ;
- `definition_liant.desaccord_entre_les_deux_codages.obligation` : « Le design en desaccord est
  **NOMME au verdict** » ;
- contrôle de distribution : « le **verdict** doit l'ecrire en toutes lettres ».

`regle_desaccord` ne le dit pas. Et surtout : **`sorties.champs` n'ouvre aucun champ pour lui.** Or le
contenu du verdict y est fixé exhaustivement — `champ_sans_objet_rendu_a_null` : « Aucun champ de
'champs' n'est jamais omis d'un enregistrement » — et `frontiere_du_gel.ce_que_le_gel_fige` range les
« **champs de sortie** » parmi les valeurs figées. Lire `regle_desaccord` comme exigeant le verdict
rendrait donc la clause **insatisfiable pour les 26 colonnes sans amendement**, c'est-à-dire, par
`ce_qui_cede_et_ce_qui_ne_cede_pas`, interdirait à jamais d'évaluer R2. Ce n'est pas une lecture
tenable. **Le gel exige un signalement et laisse sa destination ouverte** — ce qu'il ferme, c'est le
verdict, dont la liste est gelée.

### (c) Le verdict de R1 porte-t-il ce signalement ?

| | signalement émis ? |
|---|---|
| les 5 témoins | **OUI, au verdict** — le champ 36 `lignes_base_triviales` reçoit le dictionnaire entier rendu par `evaluer_temoin`, `bornes_retenues.ecart_signale` compris. Il a joué **deux fois** : `longueur_sequence` écart 0,032812, `fraction_aromatique` écart 0,010702, toutes deux tranchées par la borne du BCa |
| les 26 colonnes du jeu | **NON, nulle part** |
| la sortie d'exécution | **NON, rien** — le lancement de J8 n'a imprimé que deux lignes |

### Le diagnostic : BOGUE, et le motif est net

**`arbitrer_bornes` produit déjà `ecart_signale`, et personne ne le consommait.** `grep ecart_signale`
sur tout le dépôt ne le trouve qu'aux **deux lignes de `incertitude.py` qui l'écrivent**. Il
n'atteignait le verdict que pour les témoins, **en passager** du dictionnaire entier, par accident du
chemin d'écriture et non par dessein. Pour les 26 colonnes — celles qui porteront les verdicts de
R2 — il était calculé puis **jeté**.

Test de `frontiere_du_gel.comment_trancher_un_cas_douteux` — « le gel, lu SANS LE CODE, decrit-il deja
le comportement vers lequel je veux aller ? » : le gel dit « et_signaler », et un signalement émis
nulle part pour 26 des 31 séries évaluées ne satisfait pas cette clause. **Rendre le signalement
effectif conforme le script au gel. C'est un bogue, et la correction est permise.**

### La correction, et pourquoi elle va là

Ajoutée : `signalement_du_desaccord(tour, identifiant, bornes)`, appelée dans la boucle des colonnes
de `principal()`. Elle lit `mesure["bornes_retenues"]`, déjà calculé, et rend une alerte quand
`ecart_signale` est vrai. **Destination : le mécanisme que le dépôt possède déjà pour exactement cette
classe de contrôle** — `criblage.alertes`, bandeau de rappel et registre `journal/alertes.md` — dont
l'en-tête décrit le cas mot pour mot :

> « un contrôle dont l'échec n'alimente qu'un chiffre **ne se voit que si quelqu'un lit le chiffre** »
> « pour qu'une alerte ne puisse pas se perdre dans un manifeste que personne n'ouvre »

Ce n'est donc pas une destination inventée : c'est la convention du dépôt, utilisée telle quelle par
`02_preparer_ligands.py`, et déjà câblée dans `executer` via `details["alertes_detaillees"]`.

**Quatre points de placement, chacun motivé :**

1. **Après l'écriture du verdict.** Une alerte consignée pour un passage qui n'a rien écrit décrirait
   un passage qui n'a pas eu lieu.
2. **Avant la branche du code non nul**, et le bandeau est imprimé **par le script lui-même** :
   `executer` n'affiche son bandeau que sur le chemin `Conclusion`, et sur le chemin `Echec` il
   n'imprime que le message. Laisser le bandeau à `executer` l'aurait perdu **exactement quand une
   colonne est bloquée** — le cas de R1, et peut-être de R2. `alertes_detaillees` n'est donc **pas**
   passé aux `details`, où il déclencherait un second bandeau.
3. **Les témoins ne sont pas redoublés** : leur signalement existe déjà au verdict. Le strict
   nécessaire est de signaler ce qui ne l'était pas, et `rien de plus`.
4. **Aucun champ ajouté au verdict.** `CHAMPS_PAR_COLONNE` reste à 24, `CHAMPS_PAR_TOUR` à 38, union
   **62 = 62**. Les cinq champs de ventillation restent hors des 62 : ils seraient l'amendement refusé
   à J10, et cette correction ne les fait pas entrer par la fenêtre.

### Éprouvé sans lancer

La fonction a été appelée **seule**, sur les cinq `bornes_retenues` réelles du verdict de R1 : elle
déclenche sur les deux témoins dont `ecart_signale` est vrai, reste muette sur les trois autres, rend
`None` pour une colonne bloquée — dont `bornes_retenues` vaut `null` — et traite le cas « BCa non
calculable », où `arbitrer_bornes` force `ecart_signale` à vrai sans écart chiffrable. **Les témoins
n'ont servi que d'échantillon réel** : en production la fonction n'est câblée que sur les colonnes.

**Ce que cela n'établit pas** : la correction n'a pas tourné dans un lancement. Le comportement sur
les 26 colonnes de R1 reste non éprouvé, et le sera au prochain lancement, sous nouvelle déclaration.

### Une conséquence de traçabilité, déclarée

`sha256_code` au verdict vaut `empreinte_arborescence(src/criblage)` : il **ne couvre pas**
`scripts/`. Un verdict produit après la présente correction portera donc **le même `sha256_code`**
qu'avant elle, et rien dans le verdict ne dira que le script a changé. C'est une propriété
préexistante du périmètre d'empreinte, pas un effet de cette correction ; elle est inscrite ici pour
que la comparaison de deux verdicts ne soit pas lue comme prouvant un code identique. Le rattachement
passe par `git.commit`, que le verdict porte.

### Ce que J11 n'a pas touché

`noyau.py` et toute la couche héritée du gel 07 : **intacts**, `git diff` vide sur `src/criblage/`.
`arbitrer_bornes` n'a pas été modifiée — elle produisait déjà la bonne chose. Le verdict de R1 déjà
écrit n'a pas été réédité : un verdict est l'artefact d'un lancement. `regle_decision`, `graine`, les
quatorze effectifs, les populations, le bootstrap et ses 10 000 réplicats, `lignes_base_triviales`,
`frontiere_du_gel` : inchangés. Cinq vérificateurs à 0, garde d'immuabilité verte, graphe à 54
fonctions définies et **0 morte**.

---

## 2026-12-01 — Étape J14 : le point 2 de J13 était MAL TRANCHÉ. Deux bogues corrigés

**Gel** : 0.15.0, empreinte `bd313079…`, statut `gele`. **Inchangé, pas un octet.** `git diff` vide
sur `protocoles/` et sur `src/criblage/`. **Corrigé** : `scripts/08_valider_externe.py` seulement.

### Je m'étais trompé à J13, et voici où

J'avais conclu à l'amendement pour le signalement du cas unilatéral inverse, en n'examinant que
**deux** issues : un 63ᵉ champ **dans** `sorties.champs`, ou la réinterprétation d'un champ déclaré.
**Je n'avais pas examiné la troisième, que le dépôt avait déjà empruntée six étapes plus tôt.**

### (a) Le signalement peut-il aller HORS de `sorties.champs` ? **OUI**

`sorties.champs` énumère les champs des **enregistrements** — 24 par colonne, 38 par tour — et non
les clés du **document**. Vérifié : **aucune** des clés de structure du verdict n'y figure. Ni
`etape`, `version_du_gel`, `statut_du_gel`, `git`, `tours` au premier niveau, ni `resume`,
`colonnes`, `redondance`, `collisions`, `jointure`, `resolution_des_colonnes` par tour. Onze clés,
zéro dans les 62.

Et `verifier_champs` ne regarde que les enregistrements :

```python
produits = set(CHAMPS_PAR_COLONNE) | set(CHAMPS_PAR_TOUR)
attendus = set(gel["sorties"]["champs"])
```

Une clé de document nouvelle ne l'affecte donc pas, par construction et non par tolérance.

**Le précédent est exact, daté et commité.** À l'étape J7, le gel exigeait qu'une colonne bloquée
soit « NOMMEE AU VERDICT » et aucun des 62 champs ne pouvait l'accueillir — vérifié alors : aucun
champ ne contenait « bloqu ». Le comptage et les noms sont allés dans `resolution_des_colonnes`,
**hors de `sorties.champs`**, au commit **`edf773c`**, qualifiés de **bogue**, `verifier_champs`
restant à 62 = 62. L'entrée de journal de ce jour l'écrit :

> « `sorties.champs` énumère les champs des **enregistrements** du verdict, non les clés du
> document : celui-ci portait déjà `etape`, `tours`, `colonnes`, `redondance`, `collisions`,
> `jointure` et `resolution_des_colonnes`, dont aucune ne figure dans `champs`. Le gel ne les
> interdit pas — il énumère des champs **exigés**, non une liste fermée. »

### (b) Il n'y a aucune asymétrie à justifier, et c'est ce qui tranche

Les deux cas sont **de la même forme, dans le même bloc de gel, avec la même force** :

| | clause | exigence |
|---|---|---|
| J7 | `sens_des_scores.ordre_de_la_verification.echec_bloque_la_colonne` | la colonne « est **NOMMEE AU VERDICT** comme bloquee avec le detail rendu par la fonction » |
| J14 | `regle_decision.commentaire_unilateral` | « Ce cas est **signale en toutes lettres au verdict** » |

Les deux nomment le verdict. Les deux sont insatisfiables dans les 62. Aucun texte du gel ne
distingue l'un de l'autre, ni par le rang, ni par la nature, ni par la destination. **Refuser cette
voie en J14 tout en l'ayant retenue en J7 aurait été une asymétrie que le texte ne porte pas**, et
elle aurait eu une conséquence inverse de celle visée : elle aurait rendu `edf773c` non conforme
rétroactivement, alors que les verdicts de R1 et de R2 portent déjà son ajout.

**La réserve de J7 est reconduite telle quelle**, pour que la lecture reste contestable : si l'on
tenait `sorties.champs` pour une liste **fermée du document entier**, alors la structure du verdict
serait hors gel **depuis l'étape H**, bien avant ces deux ajouts. La lecture retenue est celle qui
rend le document conforme ; l'autre le rendrait non conforme depuis bien plus loin, et les deux
ajouts n'y changeraient rien.

### (c) Donc BOGUE, et corrigé — en toutes lettres

Ajouté : `signaler_classement_inverse(gel, tour, colonnes)`, et une clé `classement_inverse_signale`
par tour, **sœur de `resolution_des_colonnes`**, hors des 62.

**Pourquoi des phrases et non un booléen.** Le cas est **déductible** — `ic95_haut < 0,5` se lit sur
deux champs présents — mais le gel distingue explicitement « signalé en toutes lettres » de
« déductible » : `alerte_ecart_non_expression_tautologique` existe parce qu'un chiffre qu'il faut
interpréter n'est pas un signalement, et `champ_sans_objet_rendu_a_null.motif` dit que « rien ne
distingue au verdict un champ qu'on a omis d'un champ qu'on a oublié de calculer ». Chaque colonne
concernée reçoit donc une **phrase** qui la nomme, donne sa borne haute et son AUC, rappelle sa
direction déclarée, et énonce **les deux lectures que le gel attache au cas** : inversion de signe
non détectée, ou effet réel opposé à l'attendu.

Le critère porte sur l'**intervalle** et non sur l'AUC ponctuelle, par cohérence avec
`auc_ponctuelle_insuffisante`. Le bloc est présent **même quand aucune colonne n'est concernée**, et
il le dit — une clé absente se lirait comme un contrôle non fait. Sur R1 il écrit que la clause n'a
pas d'objet, `regle_decision.perimetre` la restreignant à R2.

### Le second bogue, celui que J13 avait déjà bien tranché

La branche de blocage de `verdict_de_colonne` écrivait `None` nu pour
`auc_sensibilite_majorite_cas_b`, contre `sorties.champ_sans_objet_rendu_a_null.regle` — « UN CHAMP
SANS OBJET EST RENDU A null **AVEC SON MOTIF**, JAMAIS OMIS » — alors que les **44** autres colonnes
du même lancement portaient bien leur motif. Elle passe désormais par `sans_objet()`, comme la
branche normale. **Aucun champ ajouté, aucun motif inventé** : le cas nommé « le cas b est VIDE en
R2 » existe déjà au gel, et il est vrai indépendamment du blocage de la colonne.

`auc_sensibilite_seuil_kd_strict` reste à `None` nu, **intouché** : sa réparation est l'amendement
refusé à J10, et `sans_objet()` lui rend `null` faute de cas nommé — vérifié.

### Éprouvé sans lancer

Les deux fonctions appelées **seules**, sur les valeurs réelles du verdict de R2 déjà écrit :

- `sans_objet(gel, "auc_sensibilite_majorite_cas_b", "R2")` rend le dictionnaire motivé, identique à
  celui que portent les 44 colonnes non bloquées ;
- `signaler_classement_inverse` sur les 50 colonnes réelles rend **8 colonnes signalées**, exactement
  celles établies à J13, chacune avec sa phrase ;
- sur les colonnes réelles de R1 il rend le bloc `sans_objet_sur_ce_tour` ;
- sur une liste vide il rend `n_colonnes_signalees: 0` avec `mention_si_aucune`.

**Ce que cela n'établit pas** : aucune des deux corrections n'a tourné dans un lancement. Les
verdicts de R1 et de R2 déjà écrits **ne sont pas réédités** — un verdict est l'artefact d'un
lancement.

### Vérifications

Cinq vérificateurs à 0. Garde d'immuabilité verte, empreinte `bd313079…`. `git diff` vide sur
`protocoles/` et `src/criblage/`. `sha256sum -c` passe sur les protocoles 08 et 07. **24 + 38 = 62 =
62**, `verifier_champs` passerait. Graphe : **55 fonctions définies, 0 morte**. Quatorze effectifs
reproduits exactement.

---

## 2026-12-01 — Étape J15 : relance de R2. Le protocole est DÉTERMINISTE, et `sha256_code` est aveugle à `scripts/`

**Gel** : 0.15.0, empreinte `bd313079…`, statut `gele`, **inchangé**. `git diff` vide sur
`protocoles/` et `src/criblage/`. **Aucun verdict antérieur réédité.**

Relance unique de R2 après les deux corrections de J14, déclaration écrite puis **commitée** juste
avant, rien entre les deux. Code retour **5 `CONFORMITE` avec verdict écrit**, 6 colonnes bloquées —
identique à J12.

| | |
|---|---|
| verdict J12 | `…/R2/20261201T201653Z-bd313079/verdict.json`, `ec5dacdf263fa37f…`, 1 325 268 o |
| verdict J15 | `…/R2/20261201T210109Z-bd313079/verdict.json` |

### L'ensemble des champs volatiles, construit et non reçu

Un champ n'est volatile que s'il **peut** légitimement différer. Onze candidats recensés, confrontés
un par un dans les deux documents :

| candidat | diffère ? | justification |
|---|---|---|
| `git.commit` | **OUI** | empreinte de HEAD au lancement. Le second lancement a lieu **après le commit de sa propre déclaration**, donc sur un HEAD différent. Il **doit** différer |
| `git.branche` | non | `main` dans les deux ; différerait si l'on relançait ailleurs |
| `git.arbre_propre` | non | `true` dans les deux ; les deux lancements faits arbre propre |
| `git.n_fichiers_modifies` | non | `0` dans les deux |
| `resume.sha256_code` | non | voir ci-dessous : **ne peut pas** changer, la correction portant sur `scripts/` |
| `resume.sha256_gel` | non | le gel est gelé ; toute différence serait une rupture d'immuabilité |
| `resume.sha256_protocole` | non | document inchangé |
| `resume.graine` | non | `graine.valeurs_admises = [20261129]` : ne peut pas différer |
| `resume.versions_logiciels` | non | même environnement ; différerait entre deux machines |
| `resume.commits_sources` | non | épinglés au gel : ne peuvent pas différer |
| `resume.post_hoc` | non | dépend de la discipline, pas de l'exécution |

**Aucun champ d'horodatage dans le document** : `horodatage`, `timestamp`, `date_execution`,
`date_lancement` → 0 occurrence. L'horodatage ne vit que dans le **nom du répertoire**.

> **Ensemble des volatiles = { `git.commit` }**, et lui seul. Les dix autres candidats *pourraient*
> différer en d'autres circonstances mais sont identiques ici, et **leur identité est elle-même un
> résultat, non une dispense**.

### La comparaison, et l'assertion

Comparaison des deux documents **par chemin et par valeur**, listes de dictionnaires indexées par
leur identifiant pour que le résultat ne dépende pas de l'ordre. **8 chemins différents en tout.**
Moins le volatile : **7 écarts substantiels.**

```
VALEUR  .git.commit                                                      [volatile]
AJOUTE  .tours.R2.classement_inverse_signale
TYPE    .tours.R2.colonnes[alntmscore_swissprot@foldseek].auc_sensibilite_majorite_cas_b
TYPE    .tours.R2.colonnes[budeff_total_per_aa@destress_binder_only].auc_sensibilite_majorite_cas_b
TYPE    .tours.R2.colonnes[esm_pll@result].auc_sensibilite_majorite_cas_b
TYPE    .tours.R2.colonnes[packing_density@destress_binder_only].auc_sensibilite_majorite_cas_b
TYPE    .tours.R2.colonnes[prob_swissprot@foldseek].auc_sensibilite_majorite_cas_b
TYPE    .tours.R2.colonnes[ttmscore_swissprot@foldseek].auc_sensibilite_majorite_cas_b
```

Les 6 colonnes modifiées sont **exactement** les 6 bloquées, vérifié par égalité d'ensembles.

> **ASSERTION VÉRIFIÉE.** L'ensemble des écarts vaut exactement
> `{ classement_inverse_signale ajouté, auc_sensibilite_majorite_cas_b motivé sur les 6 bloquées }`.

**Aucun autre écart.** Aucune AUC, aucune borne, aucun effectif, aucune métrique secondaire, aucun
contrôle de distribution, aucune mesure de redondance, aucun témoin n'a bougé d'une décimale. Les
50 colonnes × 24 champs, les 38 champs de tour, les 5 témoins et les blocs de structure sont
identiques. Contre-épreuve sur les grandeurs les plus exposées au hasard — le bootstrap à 10 000
réplicats — en comparaison de flottants exacte et non arrondie :

| colonne | `auc` | `ic95_bas` | `ic95_haut` |
|---|---|---|---|
| `esm_pll_par_residu@result` | 0,7307982583454281 = | 0,6631172413246065 = | 0,7934978229317852 = |
| `evoef2_ref_total_per_aa@destress_binder_with_egfr` | 0,5990711175616836 = | 0,510711175616836 = | 0,682965166908563 = |
| `hydrophobic_fitness_per_aa@destress_binder_with_egfr` | 0,34037735849056605 = | 0,26995645863570394 = | 0,41486357039187227 = |

**C'est la propriété que le gel visait en fixant la graine et sa dérivation par colonne** : deux
exécutions séparées rendent les mêmes chiffres au dernier bit. Elle n'avait jamais été éprouvée
avant ce soir, le corps n'ayant tourné qu'une fois par tour.

### `sha256_code` est aveugle à `scripts/` — démontré

`resume.sha256_code` est **identique** dans les deux verdicts :
`agregat_sha256: 79b75fc80f4c89d3…`, `racine: "src/criblage"`, `motif: "*.py"`, `n_fichiers: 40`,
et un `par_fichier` qui énumère les 40 fichiers de `src/criblage` — **aucun de `scripts/`**.

Or le script **a changé** entre les deux lancements : `cc386f3` a modifié
`scripts/08_valider_externe.py`, et c'est ce changement qui produit les 7 écarts. **Le champ
d'empreinte de code du verdict ne l'enregistre pas.**

C'est exactement la limite signalée à l'étape J11, à l'époque par lecture du périmètre. Elle est
désormais **démontrée par deux artefacts** : deux verdicts dont le `sha256_code` est identique et
dont le contenu diffère, parce que le code qui les a produits diffère hors de son périmètre.

> **Limite déclarée du schéma de provenance.** Comparer le `sha256_code` de deux verdicts **ne
> prouve pas** que le code qui les a produits est identique. Il prouve seulement que
> `src/criblage/**/*.py` est identique. Le seul rattachement complet est `git.commit`, et il ne vaut
> que si l'arbre est propre au lancement — ce que le verdict dit par `git.arbre_propre`, `true` dans
> les deux cas. C'est la raison pour laquelle les déclarations de J12 et de J15 ont été **commitées
> avant** leur lancement, et cette pratique devient la règle.

**Ce n'est pas corrigé, et le dire est le point.** Étendre le périmètre de `sha256_code` à
`scripts/` changerait la valeur d'un champ des 62 ; `sorties.champs` le déclare, et
`frontiere_du_gel.ce_que_le_gel_fige` range les champs de sortie parmi les valeurs figées. Ce serait
un **amendement**, donc interdit. La limite est consignée, non résolue.

### `classement_inverse_signale`, première exécution

**8 colonnes signalées, exactement les 8 établies à J13**, vérifié par égalité d'ensembles.
Chacune porte sa phrase. La première :

> « L'intervalle de confiance à 95 % de la colonne « `hydrophobic_fitness_per_aa@destress_binder_with_egfr` »
> est **ENTIÈREMENT SOUS 0.5** : sa borne haute vaut 0.4149, pour une AUC de 0.3404, sous la
> direction déclarée « plus_petit_est_mieux ». Cette colonne classe donc significativement **À
> L'ENVERS**. Le gel y voit soit une **INVERSION DE SIGNE NON DÉTECTÉE** (voir `sens_des_scores`),
> soit un **EFFET RÉEL OPPOSÉ À L'ATTENDU**. Le test étant unilatéral, elle ressort en NON_ETABLIE
> et NON en résultat remarquable. »

### Ce qui reste en l'état

`auc_sensibilite_seuil_kd_strict` vaut `null` **nu** sur les 50 colonnes, y compris les bloquées —
vérifié. Amendement refusé à J10, intouché. R1 n'a pas été relancé : son verdict reste celui du
script d'avant les corrections, et une relance est une décision à part.

---

## 2026-12-01 — Étape J16 : relance de R1. Le signalement du désaccord TIRE, 18 fois sur 25

**Gel** : 0.15.0, empreinte `bd313079…`, **inchangé**. `git diff` vide sur `protocoles/` et
`src/criblage/`. **Les trois verdicts antérieurs restent intacts et non réédités.**

Relance unique de R1, déclaration écrite puis **commitée** juste avant, rien entre les deux.
Code retour **5 `CONFORMITE` avec verdict écrit**, 1 colonne bloquée — identique à J8.

| | |
|---|---|
| verdict J8 | `…/R1/20261201T190455Z-bd313079/verdict.json` |
| verdict J16 | `…/R1/20261201T210935Z-bd313079/verdict.json` |

### L'ensemble des volatiles, construit comme à J15

Onze candidats recensés, confrontés un par un. **Trois diffèrent ici, contre un seul à J15**, et la
raison est documentée :

| candidat | diffère ? | justification |
|---|---|---|
| `git.commit` | **OUI** | HEAD au lancement ; le second a lieu après le commit de sa propre déclaration |
| `git.arbre_propre` | **OUI** | `false` → `true`. **À J8 l'arbre était SALE** : la déclaration n'avait pas été commitée avant le lancement. La règle n'a été adoptée qu'à J12, et cet écart en est la trace |
| `git.n_fichiers_modifies` | **OUI** | `4` → `0`. Même motif. Les 4 de J8 étaient les 2 registres modifiés plus les **2 dépôts clonés non suivis**, désormais ignorés depuis J10 |
| `git.branche` | non | `main` |
| `resume.sha256_code` | non | les trois corrections portent sur `scripts/`, hors périmètre — limite démontrée à J15 |
| `resume.sha256_gel` | non | gel gelé |
| `resume.sha256_protocole` | non | document inchangé |
| `resume.graine` | non | `valeurs_admises = [20261129]` |
| `resume.versions_logiciels` | non | même environnement |
| `resume.commits_sources` | non | épinglés au gel |
| `resume.post_hoc` | non | discipline, pas exécution |

> **Volatiles = { `git.commit`, `git.arbre_propre`, `git.n_fichiers_modifies` }**

### La comparaison, et l'assertion

**4 chemins différents** en tout, moins les trois volatiles : **1 écart substantiel.**

```
VALEUR  .git.arbre_propre                      false -> true     [volatile]
VALEUR  .git.commit                            edf773c -> 074931f [volatile]
VALEUR  .git.n_fichiers_modifies               4 -> 0            [volatile]
AJOUTE  .tours.R1.classement_inverse_signale
```

> **ASSERTION VÉRIFIÉE.** Une seule différence substantielle, `classement_inverse_signale` ajouté,
> avec `sans_objet_sur_ce_tour` citant `regle_decision.perimetre` et
> `puissance.regime_de_r1_sans_verdict`, `n_colonnes_signalees: null`. **Aucun autre écart.**

**Le raisonnement sur l'autre correction de J14 est juste, et il a été éprouvé AVANT le lancement
plutôt que vérifié après.** `auc_sensibilite_majorite_cas_b` vaut `null` nu sur les **26** colonnes,
avant comme après : la branche normale appelait déjà `sans_objet()`, qui ne trouve aucun cas nommé
pour R1 — `cas_nommes` ne déclare ce champ sans objet que **sur R2** — et la branche de blocage écrit
désormais la même chose. 26/26 avant, 26/26 après, inchangé.

**Une précision qui corrige la formulation, sans changer la conclusion.** Sur R1 ce `null` n'est
**pas** un null « sans objet » : le cas b y compte **20 designs**, et
`sensibilite_declaree_cas_b.effectifs_sous_la_variante` chiffre la variante — « R1 : classe negative
portee de 119 a 139 designs […] population d'evaluation portee de 127 a 147 ». La variante **a un
objet sur R1**, et elle n'est pas calculée. Ce `null` relève donc du défaut de J9 point 3 — la
sensibilité jamais implémentée, amendement refusé à J10 — et non de la règle
`champ_sans_objet_rendu_a_null`. Le champ sort `null` pour la bonne raison technique et la mauvaise
raison de fond, et les deux ne se confondent pas.

**Déterminisme reconfirmé** : les flottants sont identiques, comparaison exacte, sur
`vdw_mean@classeur`, `plddt@result` et `bsa_mean_par_residu@classeur` — AUC et les deux bornes.

### Le signalement du désaccord des bornes basses : 18 alertes sur 25 colonnes

Câblé à J11, il n'avait **jamais tiré** : R2 avait rendu zéro alerte, ses cinq témoins ayant des
écarts de 0,0003 à 0,0018 à 55 positifs. **Sur R1, à 8 positifs, il tire 18 fois.**

| | |
|---|---|
| alertes émises | **18** |
| alertes consignées à `journal/alertes.md` | **18** — le registre passe de 4 à 22 lignes |
| bandeau imprimé | **oui**, 18 alertes en tête de sortie, avant le verdict |
| colonnes à bornes | 25 — la 26ᵉ, `desolv_best_par_residu@classeur`, est bloquée et n'a pas de bornes |
| **taux** | **18 sur 25, soit 72 %** |

**Branche qui a tiré, pour chacune : les 18 sont de la branche « désaccord chiffré ».** Zéro de la
branche « BCa non calculable » — compté sur le texte des lignes du registre.

Écarts de 0,010804 à 0,024638. Les plus grands : `vdw_best@classeur` 0,024638, `plddt@result`
0,020408, `bsa_mean_par_residu@classeur` 0,015978, `total_mean_par_residu@classeur` et
`composite_score_best_par_residu@classeur` 0,015942. Borne retenue par **BCa** sur 7 colonnes, par
**percentile** sur 11 — la plus basse dans tous les cas, comme l'exige `regle_desaccord`.

### Combien de colonnes ont un BCa non calculable ? **Zéro** — et le verdict ne le dit pas

Le verdict n'écrit pas `ic95_bca.calculable` pour les colonnes : c'est la ventilation absente, hors
des 62, dont l'ajout serait l'amendement refusé à J10. **La réponse se déduit néanmoins du code,
sans recalcul.** `arbitrer_bornes`, couche héritée :

```python
if not bca.get("calculable"):
    return {..., "ecart_bornes_basses": None, "ecart_signale": True, ...}
```

Un BCa non calculable force `ecart_signale` à **vrai inconditionnellement**. Toute colonne dans ce
cas produit donc une alerte, et cette alerte emprunte la branche « BCa non calculable » de
`signalement_du_desaccord`, dont le texte est distinct. **18 alertes, 18 du texte « désaccord », 0
du texte « BCa non calculable » ⇒ aucune des 25 colonnes à bornes n'a de BCa non calculable.**

Confirmation directe sur les cinq témoins, seules séries dont le verdict écrit le détail : les cinq
portent `calculable: true`, avec des accélérations de −0,0299 à +0,0089 et `degenere: false`.

**Ce que cela règle, et c'est une prédiction du gel qui tombe.**
`frontiere_du_gel.exemple_d_amendement` donnait pour exemple : « Le script ne peut pas calculer
l'intervalle BCa parce que le jackknife est degenere a 8 positifs ». L'entrée du 2026-12-01 avait
déjà noté que l'implémentation traite ce cas en déclarant son échec. **R1 établit maintenant que le
cas ne se présente même pas** : à 8 positifs, sur 25 colonnes, le BCa est calculable partout.
L'exemple du §11 était doublement mal choisi, et c'est désormais mesuré et non plus supposé.

### Ce qui reste en l'état

`auc_sensibilite_seuil_kd_strict` à `null` nu sur les 26 colonnes, et
`auc_sensibilite_majorite_cas_b` à `null` nu sur les 26 : amendement refusé à J10, intouché. Les
deux témoins de R1 dont l'écart dépasse le seuil — `longueur_sequence` 0,0328 et
`fraction_aromatique` 0,0107 — ne figurent **pas** au registre d'alertes : leur signalement vit au
verdict, sous le champ 36 `lignes_base_triviales`, et le choix de ne pas les redoubler est celui
inscrit à J11.

---

## 2026-12-02 — Étape J17 : clôture du protocole 08 — et un SIXIÈME DÉFAUT trouvé en l'écrivant

**Gel** : `08_validation_externe.gel.json` **0.15.0**, empreinte
`bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5`, statut `gele`. **Inchangé, pas
un octet.** Protocole `08_validation_externe.md`, empreinte `739287bd…`, inchangé.

**Cette étape ne lance rien.** Aucune exécution, aucun `verdict.json` nouveau, aucun verdict
antérieur réédité, aucune entrée de journal réécrite — ajout seul, comme l'exige l'en-tête de ce
registre. Tous les chiffres ci-dessous sont **relus des artefacts du dépôt**, non recalculés.

Entrée de clôture : elle est écrite pour qu'un lecteur reprenant le dossier dans trois semaines
n'ait rien à reconstruire. Les étapes J8 et J12 — les deux premiers lancements qui ont rendu un
verdict — n'ont **pas** d'entrée dans ce registre : leurs constats vivent dans les messages de
commit `ca04984` et `0c3adb7`, et les passages correspondants au registre `journal/evaluations.md`.
C'est une irrégularité de tenue, consignée ici plutôt que réparée par réécriture.

**L'étape J17 était formulée sur la prémisse « plus rien à établir, plus rien de corrigeable sous le
gel ». La seconde moitié de cette prémisse est FAUSSE, et c'est la vérification des chiffres du
point 4 qui l'a établi.** Le défaut est exposé au point 0, avant tout le reste, et il n'est **ni
corrigé ni relancé** à cette étape.

### 0. UN SIXIÈME DÉFAUT, trouvé en vérifiant les chiffres de cette clôture

**Le compte de substitution de R1 est faux de 1, et il compte une colonne qui n'a pas d'AUC
évaluable.**

Le verdict de référence de R1 rapporte
`r1_n_colonnes_auc_ponctuelle_au_dessus_du_seuil_detectable: 2`. **Le chiffre juste est 1.** Relu
colonne par colonne sur le verdict J16 : une seule des 26 colonnes a une AUC ponctuelle supérieure à
0,6769 — `vdw_mean@classeur`, **0,6942**. La seconde unité comptée est
`desolv_best_par_residu@classeur`, **la colonne bloquée pour incohérence de signe**, dont l'AUC vaut
**0,5043** — très au-dessous du seuil.

**Mécanisme**, `scripts/08_valider_externe.py:1724` :

```python
au_dessus = sum(1 for c in colonnes if not c["auc_sous_le_seuil_detectable"])
```

La colonne bloquée porte `auc_sous_le_seuil_detectable: None`, le champ n'étant pas évalué pour
elle — comme `ic95_bas`, `ic95_haut` et `depasse_la_meilleure_ligne_base_triviale`, tous `null`.
Et **`not None` est vrai** : le test compte donc le `null` comme un dépassement. Un champ non évalué
est lu comme un champ évalué à « non ».

**Ce que le gel dit, lu sans le code** — `puissance.regime_de_r1_sans_verdict.ce_que_r1_rapporte_en_plus` :

> « Le nombre de colonnes de R1 dont **l'AUC PONCTUELLE depasse 0,677**, place AU VERDICT A COTE de
> l'esperance de 1,30 franchissement fortuit, avec la mention explicite que CE COMPTE N'EST PAS
> INFORMATIF. »

L'AUC ponctuelle de la colonne bloquée **est connue et vaut 0,5043** : elle ne dépasse pas 0,677, et
aucune lecture du gel ne la fait entrer dans ce compte. Le gel décrit donc déjà le comportement visé,
ce qui est le test de `frontiere_du_gel.comment_trancher_un_cas_douteux` : **c'est un bogue, et sa
correction serait permise.**

**Pourquoi il n'est pas corrigé ici, et pourquoi la qualification n'est pas tranchée seule.** La
correction **changerait un chiffre rapporté**, de **2 à 1**, et deux clauses de la même frontière se
tendent sur ce point :

| clause | ce qu'elle dit |
|---|---|
| `comment_trancher_un_cas_douteux` | le gel décrit déjà le comportement visé ⇒ **bogue**, correction permise |
| `ce_que_cette_frontiere_n_autorise_pas` | « Elle n'autorise pas a qualifier de bogue une correction qui **change un chiffre rapporte**. Si une correction d'implementation modifie une AUC, un effectif ou un verdict deja consigne, elle est datee au journal **AVEC l'ancien et le nouveau chiffre**, et l'ancien n'est pas efface » |

La seconde phrase décrit une **procédure** pour une telle correction, la première de ses phrases en
**refuse la qualification**. Les deux lectures sont défendables, et
`comment_trancher_un_cas_douteux` impose dans ce cas le **refus par défaut** : « En cas de doute
persistant, le cas est traite comme un AMENDEMENT ». **Je ne tranche donc pas**, et je ne touche ni
au script ni au gel : la décision appartient à Djamal Lasri, hors de toute exécution, comme à J10.

**Ce que le défaut n'atteint pas, et c'est vérifié :**

- **aucune AUC, aucune borne, aucun verdict de colonne.** Le champ est un **compte de report**,
  calculé après coup à partir des enregistrements de colonnes ;
- **R2 n'est pas touché** : sur le régime `VERDICT_PAR_COLONNE`, `franchissements_observes` est obtenu
  par `verdicts.count("SEPARATION_ETABLIE")`, qui ne lit pas ce champ. **Les 16 de R2 sont justes**,
  et les 6 colonnes bloquées de R2 — qui portent le même `null` — n'entrent dans aucun compte ;
- **les quatre verdicts portent le même chiffre**, le défaut étant antérieur à J11 ; il n'est donc pas
  un effet des corrections de J11 ou de J14 ;
- le gel se garde par ailleurs de la lecture que ce chiffre pourrait induire : le compte est
  **déclaré non informatif** et n'est rapporté qu'à côté de l'espérance de 1,30. **Le sens du constat
  ne change pas** — 1 contre 1,30 attendue sous H₀ se lit comme 2 contre 1,30 : R1 ne distingue rien.
  Mais **un chiffre faux reste faux**, et il est faux dans le sens qui flatte le tour.

> **Ce que ce défaut dit de la méthode, et c'est le plus instructif.** Il a été trouvé en
> **recalculant à la main un chiffre que le verdict affichait déjà**, pour écrire une entrée de
> clôture — pas par un contrôle. Aucun des cinq vérificateurs, aucun des 267 refus bloquants, aucune
> épreuve de contrôle ne le voyait : il est de la **troisième forme du §12 de `REPRISE.md`** — compter
> la bonne chose sur la mauvaise population — et cette forme « ne se corrige que par une question
> qu'on ne pense pas à poser : *sur quoi ce compte porte-t-il ?* ». C'est la question que la rédaction
> de cette clôture a forcée.

### 1. LE DISPOSITIF EST CLOS — avec la réserve du point 0

Il n'y a **plus rien à établir** sous ce gel. Il reste **une** chose corrigeable, et une seule : le
compte du point 0.

- `en_attente` du gel vaut **`[]`** : aucun point en attente de levée.
- Les **deux tours** ont tourné sous le script portant **toutes** les corrections de conformité
  connues à J16 (J11, J14), et chacun a rendu un verdict : R2 à J15, R1 à J16. Aucun tour ne reste à
  relancer **pour les corrections déjà faites**.
- Les cinq bogues trouvés depuis le gel ont été corrigés et éprouvés par exécution ; le dernier, le
  signalement du cas unilatéral inverse, a tiré pour la première fois à J15. **Le sixième est ouvert.**
- **Tout autre défaut connu est un amendement**, donc interdit par
  `frontiere_du_gel.la_distinction`. Les cinq sont énumérés au point 7, chacun avec le texte qui en
  interdit la réparation. Aucun de ces cinq n'est un bogue : aucun ne se corrige en rendant le script
  conforme à ce que le gel dit déjà.

> **Conséquence.** Sous le gel 08, les seules actions encore disponibles sont : **relancer à
> l'identique**, désormais sans objet puisque le déterminisme est établi (point 6) ; ou **trancher le
> point 0**, et si la correction est retenue, relancer R1 une troisième fois sous nouvelle
> déclaration, ce qui produirait un **cinquième verdict** dont le seul écart substantiel attendu
> serait ce compte, 2 → 1. Toute autre action est un amendement.
>
> **La clôture est donc prononcée sous cette réserve, et non sans elle.** C'est le seul sens dans
> lequel elle est honnête : un dispositif qu'on déclare clos le jour où l'on trouve un chiffre faux
> dedans ne l'est pas tout à fait, et l'écrire autrement aurait fait réacquérir au dépôt une
> affirmation fausse — le défaut corrigé le 2026-11-30, puis le 2026-12-01 en sens inverse.

### 2. LES QUATRE VERDICTS

Quatre `verdict.json` existent sous `resultats/validation_externe/adaptyv_egfr/`. Les quatre sont
conservés ; aucun n'est effacé ni amendé.

| # | tour | chemin | empreinte SHA-256 | taille | ce que c'est |
|---|---|---|---|---|---|
| 1 | **R1** | `…/R1/20261201T190455Z-bd313079/verdict.json` | `2d7c9b79bab23188…` | 351 019 o | **J8** — produit **avant** les corrections de J11 et J14. Ni signalement du désaccord des bornes basses pour les colonnes, ni `classement_inverse_signale`. **Périmé comme verdict de référence**, conservé comme artefact |
| 2 | **R2** | `…/R2/20261201T201653Z-bd313079/verdict.json` | `ec5dacdf263fa37f…` | 1 325 268 o | **J12** — produit **après** J11 mais **avant** J14. Pas de `classement_inverse_signale` ; `auc_sensibilite_majorite_cas_b` en `null` nu sur les 6 colonnes bloquées. **Périmé comme verdict de référence** |
| 3 | **R2** | `…/R2/20261201T210109Z-bd313079/verdict.json` | `3bf08854f36601bd…` | 1 334 748 o | **J15** — **VERDICT DE RÉFÉRENCE POUR R2.** Conforme : porte les deux corrections de J14 et rien d'autre |
| 4 | **R1** | `…/R1/20261201T210935Z-bd313079/verdict.json` | `0bf3a99ddc2586b3…` | 352 177 o | **J16** — **VERDICT DE RÉFÉRENCE POUR R1.** Conforme : porte les trois corrections de J11 et J14 |

> **Verdict de référence : J15 pour R2, J16 pour R1.** Les deux premiers ne sont pas faux — aucun
> chiffre n'a bougé d'une décimale entre un tour et sa relance (point 6) — ils sont **incomplets**
> au sens du gel, et c'est la seule raison de ne pas les opposer.

Les quatre portent le même code retour **5 `CONFORMITE` avec verdict écrit** : une colonne bloquée
pour incohérence de signe sur R1, six sur R2. **Le couple « code non nul + verdict présent » est le
cas normal prévu par le gel**, pas un résultat manquant.

### 3. LE RÉSULTAT DE R2 — 16 colonnes sur 50, les 16 au-dessus de la meilleure barre triviale

Relu du verdict de référence J15. R2 est le seul tour où `regle_decision` s'applique :
`regime_du_tour` = `VERDICT_PAR_COLONNE`, `statut_de_puissance_du_tour` = `PORTE_L_EXERCICE`, AUC
minimale détectable **0,5707**.

| | |
|---|---|
| colonnes évaluées | **50** |
| **SEPARATION_ETABLIE** | **16** |
| NON_ETABLIE | **28** |
| bloquées pour incohérence de signe | **6**, nommées au verdict |
| règle appliquée | borne inférieure de l'IC 95 % **strictement supérieure à 0,5** |
| franchissements observés / attendus sous H₀ | **16 contre 2,50** — les deux rapportés ensemble, comme le gel l'exige |
| population d'évaluation | 380 designs, 55 positifs, 325 négatifs ; **53 liants** et 318 à 325 non-liants par colonne, selon les manquants |

**Les 16 établies dépassent toutes la meilleure des cinq lignes de base triviales**, et aucune des 28
non établies ne la dépasse. La barre est `fraction_aromatique`, statistique sans orientation
**0,5959** en valeur ponctuelle. Les 16 reçoivent donc la lecture `RESULTAT_FORT` du gel — « dépasse
une barre conservatrice, gonflée deux fois » : par la statistique `max(AUC, 1 − AUC)` et par le
maximum sur cinq témoins.

**La coïncidence des deux comptes n'est pas mécanique**, et il faut le dire pour qu'elle ne soit pas
lue comme une tautologie : les deux critères portent sur des objets différents — une **borne basse**
contre une **valeur ponctuelle** — et sur des barres différentes, 0,5 contre 0,5959. Qu'ils se
recouvrent exactement ici tient à ce que la barre triviale tombe juste au-dessus de l'AUC de la plus
faible établie : `evoef2_ref_total_per_aa@destress_binder_with_egfr`, AUC 0,5991, marge **+0,0032**.

**La tête**, et c'est le seul chiffre de ce protocole qui se détache :

> **`esm_pll_par_residu@result` — AUC 0,7308, IC 95 % [0,6631 ; 0,7935]**, écart à la meilleure barre
> triviale **+0,1349**.

Les quatre suivantes : `fident_pdb@foldseek` 0,6767 [0,5991 ; 0,7451] ; `ttmscore_pdb@foldseek`
0,6738 [0,5964 ; 0,7470] ; `alntmscore_pdb@foldseek` 0,6633 [0,5838 ; 0,7394] ; `plddt@result`
0,6558 [0,5802 ; 0,7273].

**Les 16 ne sont pas 16 résultats indépendants : elles se ramènent à QUATRE FAMILLES EFFECTIVES.**

| famille | n | colonnes |
|---|---|---|
| pseudo-vraisemblance d'un modèle de langage | **1** | `esm_pll_par_residu@result` |
| alignement structural Foldseek **contre PDB** | **6** | `fident_pdb`, `ttmscore_pdb`, `alntmscore_pdb`, `qtmscore_pdb`, `prob_pdb`, `bits_pdb` |
| confiance du modèle de complexe prédit | **3** | `plddt@result`, `iptm@result`, `pae_interaction@result` |
| énergies de champ de force (DEStrESS) | **6** | `evoef2_interD_total_per_aa`, `evoef2_total_per_aa`, `evoef2_ref_total_per_aa`, `budeff_steric_per_aa`, `rosetta_total_per_aa@destress_binder_only`, `rosetta_total_per_aa@destress_binder_with_egfr` |

**Statut de ce regroupement : c'est une LECTURE de clôture, pas une mesure.** Il est fait sur la
**source du fichier** et la **nature de la statistique**, non sur une corrélation entre colonnes :
**aucune corrélation inter-colonnes n'a été calculée**, et le gel n'en demande aucune. La seule
redondance mesurée au verdict porte sur les **designs** — 144 des 380 ont un voisin à similarité
≥ 0,5, proportion 0,379, médiane de similarité maximale 0,376 — ce qui est une tout autre grandeur.
Les six colonnes Foldseek sont six statistiques du **même alignement contre la même cible**, et les
six énergies trois variantes d'`evoef2` plus deux lectures du même total Rosetta : les traiter en
seize éléments de preuve surestimerait le résultat. **Le gel se garde de cette lecture par
construction** : `regle_decision.verdict_global` vaut `aucun`, et son motif dit que les colonnes
« ne sont pas des hypotheses sur un meme objet mais des classeurs distincts ».

### 4. R1 — SOUS-PUISSANT, déclaré tel AVANT le lancement, aucun verdict rendu

| | |
|---|---|
| `statut_de_puissance_du_tour` | **`SOUS_PUISSANT`** |
| `regime_du_tour` | **`SANS_VERDICT`** |
| positifs | **8** à la population d'évaluation ; 6 ou 7 par colonne selon les manquants |
| non-liants | 119 établis ; 115 à 119 par colonne |
| AUC minimale détectable | **0,6769** |
| colonnes | 26 — **25 en `SANS_VERDICT`**, 1 bloquée (`desolv_best_par_residu@classeur`) |
| `SEPARATION_ETABLIE` ou `NON_ETABLIE` | **aucune, sur aucune colonne** |

**La sous-puissance est antérieure à toute mesure** : `puissance.regime_de_r1_sans_verdict` est
inscrit au gel en **version 0.6.0, le 2026-11-29**, et `regle_decision.perimetre` restreint la règle
à R2. Ce n'est donc pas un tour qui a échoué, c'est un tour dont le gel avait écrit d'avance qu'il ne
rendrait pas de verdict. Un document sans verdict est ici le résultat correct.

`franchissements_observes` vaut `null` **avec son motif** — aucun franchissement n'est défini là où
aucune barre n'est franchie — et l'information de substitution est rapportée : **2 colonnes** dont
l'AUC ponctuelle dépasse 0,677, **contre 1,30 attendue sous H₀**, avec la mention que ce compte
**n'est pas informatif**. Les deux nombres sont rapportés ensemble ou pas du tout.

> **Ce « 2 » est le chiffre faux du point 0.** Le compte juste est **1** — `vdw_mean@classeur`,
> 0,6942 — la seconde unité étant la colonne bloquée, dont l'AUC vaut 0,5043. Le chiffre est reproduit
> ici **tel que les quatre verdicts le portent**, et non corrigé en silence : l'ancien n'est pas
> effacé. Le constat qu'il sert à établir est inchangé dans les deux lectures, 1 ou 2 contre 1,30.

La meilleure barre
triviale de R1, `longueur_sequence` à **0,8114** sans orientation, n'est dépassée par **aucune** des
25 colonnes résolues.

### 5. L'OBSERVATION MÉTHODOLOGIQUE — le désaccord des bornes basses dépend de l'effectif

Le signalement câblé à J11 n'avait **jamais tiré** avant J16. Mis côte à côte, les deux tours
donnent la mesure la plus instructive de ce protocole, et elle ne porte pas sur le jeu :

| | R1 (J16) | R2 (J15) |
|---|---|---|
| positifs | **8** | **55** |
| colonnes à bornes | **25** (la 26ᵉ est bloquée, sans bornes) | **44** (6 bloquées) |
| **alertes de désaccord** | **18**, soit **72 %** | **0** |
| plage des écarts | **0,010804 à 0,024638** | — |
| plus grands écarts | `vdw_best@classeur` 0,024638 ; `plddt@result` 0,020408 ; `bsa_mean_par_residu@classeur` 0,015978 | — |
| écarts chez les cinq témoins | 0,000000 à **0,032812** ; 2 au-dessus du seuil | **0,000293 à 0,001847** ; aucun au-dessus du seuil |
| borne retenue | BCa 7 fois, percentile 11 fois — **la plus basse dans tous les cas** | percentile 3 fois, BCa 2 fois chez les témoins |

Seuil de signalement : **0,01**, hérité verbatim du gel 07. Les 18 alertes sont consignées à
`journal/alertes.md`, qui passe de 4 à 22 lignes, et le bandeau les a imprimées **en tête de
sortie, avant le verdict**.

> **Deux méthodes d'intervalle qui s'accordent à la quatrième décimale sur 44 colonnes à 55 positifs
> se séparent de plus de 0,01 sur 18 colonnes sur 25 à 8 positifs.** L'écart entre percentile et BCa
> n'est pas un bruit de calcul : c'est une mesure de ce que l'effectif ne permet plus de trancher. À
> 8 positifs, le choix de méthode déplace la borne de décision de jusqu'à 0,0246 — à comparer au
> seuil de décision lui-même, 0,5, et à l'écart qu'une colonne doit creuser pour l'atteindre.

**Et zéro BCa non calculable.** Les 18 alertes empruntent **toutes** la branche « désaccord
chiffré », **aucune** la branche « BCa non calculable » — compté sur le texte des lignes du registre.
Or `arbitrer_bornes` force `ecart_signale` à vrai **inconditionnellement** quand le BCa n'est pas
calculable : toute colonne dans ce cas produirait donc une alerte, de l'autre texte. **18 alertes, 18
du texte « désaccord », 0 de l'autre ⇒ aucune des 25 colonnes de R1 n'a de BCa non calculable.** Les
cinq témoins le confirment directement, seules séries dont le verdict écrit le détail : `calculable:
true` pour les cinq, accélérations de −0,0299 à +0,0089, `degenere: false`.

### 6. LE DÉTERMINISME — deux comparaisons champ par champ, et les flottants coïncident

Chaque relance a été comparée à son tour d'origine **par chemin et par valeur**, listes de
dictionnaires indexées par identifiant pour que le résultat ne dépende pas de l'ordre. L'ensemble des
champs volatiles a été **construit** — onze candidats confrontés un par un — et non reçu : un champ
n'est volatile que s'il **peut** légitimement différer. Aucun champ d'horodatage n'existe dans le
document ; l'horodatage ne vit que dans le nom du répertoire.

| | R2 : J12 → J15 | R1 : J8 → J16 |
|---|---|---|
| chemins différents | **8** | **4** |
| volatiles | **1** : `git.commit` | **3** : `git.commit`, `git.arbre_propre`, `git.n_fichiers_modifies` |
| **écarts substantiels** | **7** | **1** |
| ensemble exact | `classement_inverse_signale` **ajouté** ; `auc_sensibilite_majorite_cas_b` **motivé** sur les 6 colonnes bloquées — et les 6 modifiées sont **exactement** les 6 bloquées, par égalité d'ensembles | `classement_inverse_signale` **ajouté**, avec `sans_objet_sur_ce_tour` et `n_colonnes_signalees: null` |

Les deux volatiles supplémentaires de R1 sont la **trace datée d'une règle adoptée en cours de
route** : à J8 l'arbre était sale (`false` → `true`, `4` → `0`) parce que la déclaration n'avait pas
encore été commitée avant son lancement. La règle — déclaration écrite **puis commitée**, rien entre
les deux — n'a été adoptée qu'à J12, et elle a été tenue à J12, J15 et J16.

**Rien d'autre n'a bougé.** Aucune AUC, aucune borne, aucun effectif, aucune métrique secondaire,
aucun contrôle de distribution, aucune mesure de redondance, aucun témoin. Les 50 colonnes × 24
champs, les 38 champs de tour, les 5 témoins et les blocs de structure sont identiques. **Contre-
épreuve sur les grandeurs les plus exposées au hasard** — le bootstrap à 10 000 réplicats —
en comparaison de flottants **exacte et non arrondie** :

| tour | colonne | `auc` | `ic95_bas` | `ic95_haut` |
|---|---|---|---|---|
| R2 | `esm_pll_par_residu@result` | 0,7307982583454281 | 0,6631172413246065 | 0,7934978229317852 |
| R2 | `evoef2_ref_total_per_aa@destress_binder_with_egfr` | 0,5990711175616836 | 0,510711175616836 | 0,682965166908563 |
| R2 | `hydrophobic_fitness_per_aa@destress_binder_with_egfr` | 0,34037735849056605 | 0,26995645863570394 | 0,41486357039187227 |
| R1 | `vdw_mean@classeur`, `plddt@result`, `bsa_mean_par_residu@classeur` | identiques | identiques | identiques |

> **C'est la propriété que le gel visait en fixant la graine et sa dérivation par colonne** : deux
> exécutions séparées rendent les mêmes chiffres au dernier bit. Elle n'avait jamais été éprouvée
> avant J15, le corps n'ayant tourné qu'une fois par tour. **Elle l'est désormais sur les deux
> tours.** Conséquence directe : relancer à l'identique ne produirait aucune information, et c'est
> une des raisons pour lesquelles le dispositif est clos.

### 7. LES LIMITES CONSIGNÉES, chacune avec le texte du gel qui en interdit la réparation

Cinq. Les quatre premières sont **ouvertes et non réparables sous ce gel** ; la cinquième est
**résolue** et figure ici pour qu'on ne la cherche pas.

**(a) Les deux lectures de sensibilité ne sont pas calculées.**
`auc_sensibilite_seuil_kd_strict` vaut **`null` nu** sur les 26 colonnes de R1 **et** sur les 50 de
R2 — vérifié sur les deux verdicts de référence. `auc_sensibilite_majorite_cas_b` vaut **`null` nu**
sur les 26 colonnes de R1 ; sur R2 il vaut `null` **avec son motif**, le cas b y étant vide. La
réintégration majoritaire du cas b **n'existe nulle part dans le dépôt**.

> **Sur R1, ce `null` n'est PAS un `null` sans objet, et rien au verdict ne le distingue d'un tel
> `null`.** Le cas b y compte **20 designs**, et
> `sensibilite_declaree_cas_b.effectifs_sous_la_variante` chiffre la variante : « **R1** : classe
> negative portee de 119 a 139 designs […] population d'evaluation portee de 127 a 147 ». La variante
> **a un objet sur R1**, et elle n'est pas calculée. Le champ sort `null` pour la **bonne raison
> technique** — `sans_objet()` ne trouve aucun cas nommé pour R1, `cas_nommes` ne déclarant ce champ
> sans objet que **sur R2** — et pour la **mauvaise raison de fond**. Les deux ne se confondent pas,
> et un lecteur du seul verdict ne peut pas les séparer : c'est, dans ce cas précis, le défaut même
> que `champ_sans_objet_rendu_a_null.motif` voulait fermer — « rien ne distingue au verdict un champ
> qu'on a omis d'un champ qu'on a oublié de calculer ».

Ce qui interdit la réparation : la forme du champ est une **valeur opérationnelle**, et
`frontiere_du_gel.ce_que_le_gel_fige` range explicitement les « **champs de sortie** » parmi ce qui
est figé — « Les changer apres le gel est INTERDIT ». Ajouter un cas nommé à `cas_nommes` est une
écriture dans le gel. Ce sont les décisions **(a)** et **(c)** demandées et refusées à J10 ; leurs
motifs y sont intacts, dont celui-ci : la (c) est « la décision la plus proche d'être un bogue, et
c'est pourquoi elle est la plus dangereuse à traiter comme tel ».

**(b) `sha256_code` est aveugle à `scripts/`.**
Le champ vaut `empreinte_arborescence("src/criblage", "*.py")`, **40 fichiers**, agrégat
`79b75fc80f4c89d3…` — aucun fichier de `scripts/`. **Démontré par deux artefacts** à J15 : les
verdicts J12 et J15 portent le **même** `sha256_code` alors que `cc386f3` avait modifié
`scripts/08_valider_externe.py`, et que c'est ce changement qui produit les 7 écarts.

> **Comparer le `sha256_code` de deux verdicts NE PROUVE PAS que le code qui les a produits est
> identique.** Il prouve que `src/criblage/**/*.py` est identique. Le seul rattachement complet est
> `git.commit`, et il ne vaut que si l'arbre est propre au lancement — ce que `git.arbre_propre` dit,
> et qui est `true` pour les deux verdicts de référence.

Ce qui interdit la réparation : étendre le périmètre changerait la valeur d'un champ déclaré dans
`sorties.champs`, que `ce_que_le_gel_fige` range parmi les valeurs figées. C'est un amendement.

**(c) Le remède affiché par le contrôle de signe est de la prose héritée du gel 07.**
Pour `desolv_best_par_residu@classeur`, le détail affirme : « la convention de signe est inversée
quelque part. Le score de classement est l'opposé de l'**affinité Vina** […] l'**agrégation « max »**
du gel porte sur ce score de classement ». **Ni l'un ni l'autre n'existe dans le protocole 08** :
`traitement.agregation` vaut `"aucune"`, et les deux seules occurrences de « Vina » au gel 08 servent
à dire qu'« il n'y a pas d'amarrage Vina de petite molecule ». Le texte vient du champ `remede` de
`verifier_coherence_de_signe`, `src/criblage/validation/noyau.py:272`.

Ce qui interdit la réparation : c'est la **couche héritée du gel 07**, gelée depuis le **2026-09-25**,
et `heritage.regle` dit que « le present gel ne modifie ni le gel 07, ni 07_validation.md, ni leur
.sha256, ni aucun module de src/criblage/ ». Le corriger exigerait d'amender le gel 07.
**Sans effet sur un chiffre** : le contrôle a bloqué la bonne colonne, seul son libellé est
inapplicable — et le blocage lui-même n'atteste aucune inversion, moyennes orientées −0,210 contre
−0,206 pour une AUC de 0,5043, soit moyenne et rang qui se contredisent sur un effet nul.

**(d) La ventilation de l'incertitude est absente des colonnes.**
Cinq champs — `bornes_retenues`, `ic95_percentile`, `ic95_bca`, `tirage_bootstrap`,
`coherence_de_signe` — sont **calculés** par `evaluer_colonne` mais ne figurent pas dans les 62 de
`sorties.champs`. Les **témoins** les portent, parce qu'un témoin est écrit comme le dictionnaire
entier rendu par `evaluer_temoin` : **l'asymétrie vient du chemin d'écriture, pas d'une exigence du
gel.** Conséquence mesurable au point 5 : `ic95_bca.calculable` n'est écrit pour aucune colonne, et la
réponse « zéro non calculable » ne s'obtient que par **déduction sur le texte des alertes**, non par
lecture directe.

Ce qui interdit la réparation : même clause que (b) — les « champs de sortie » sont figés. Le compte
passerait de **62 à 67** ; il reste à 62. C'est la décision **(d)** refusée à J10, dont le motif
reconnu solide était déjà chiffré : la règle de désaccord avait joué deux fois chez les témoins de R1
et restait invérifiable sur les colonnes. **Elle est désormais vérifiée autrement**, par le registre
d'alertes de J16 — ce qui ne lève pas la limite, mais en réduit la portée.

**(e) Le signalement du cas unilatéral inverse — RÉSOLU, et consigné comme tel.**
Classé **à tort** amendement à J13, faute d'avoir examiné la troisième issue : une clé de **document**
hors de `sorties.champs`, voie que le dépôt avait déjà empruntée six étapes plus tôt (`edf773c`,
`resolution_des_colonnes`). J14 l'a requalifié **bogue** et corrigé ; il a tiré pour la première fois
à J15 : **8 colonnes signalées sur R2**, exactement les 8 établies à J13, chacune avec sa phrase ; et
sur R1 le bloc `sans_objet_sur_ce_tour`, `regle_decision.perimetre` restreignant la clause à R2.
`verifier_champs` reste à **62 = 62**.

### 8. CE QUE LE GEL A PRÉDIT ET QUI EST TOMBÉ

`frontiere_du_gel.exemple_d_amendement`, inscrit en version 0.13.0 **avant** le gel :

> « Le script ne peut pas calculer l'intervalle BCa parce que **le jackknife est degenere a 8
> positifs** : le gel exige BCa en controle, et s'en passer exigerait de changer le bloc d'incertitude
> herite verbatim de 07. C'est un amendement, donc le lancement s'arrete. »

**L'exemple est faux, et il l'est maintenant deux fois.**

1. **Premier démenti, du 2026-12-01 :** le cas est **traité** par l'implémentation. `ic_bca` rend
   `{"calculable": False, "motif": …}` quand la dégénérescence survient, et `arbitrer_bornes` retombe
   sur la borne percentile en signalant l'absence du BCa. Le gel exige le BCa en contrôle ; la couche
   honore l'exigence **en déclarant son échec** plutôt qu'en s'arrêtant. Le lancement ne s'arrêterait
   donc pas.
2. **Second démenti, de J16 — et celui-là est mesuré :** le cas **ne se présente même pas**. À
   **8 positifs**, sur les **25 colonnes** à bornes de R1, le BCa est **calculable partout** (point 5).

> J'avais annoncé cette dégénérescence comme l'amendement probable depuis l'étape I, **sans l'avoir
> vérifiée** — défaut du §12 de `REPRISE.md`, premier tiret. L'exemple était doublement mal choisi,
> et c'est désormais mesuré et non plus supposé.

**Et il reste en place.** Le corriger est un amendement du **protocole**, pas un bogue — donc interdit
sur un gel gelé, par `la_distinction` et par `commentaire_statut` (« un amendement, desormais
interdit »). **L'exemple demeure au §11, avec cette entrée et celle du 2026-12-01 pour le démentir.**
C'est le traitement que le dépôt a déjà appliqué deux fois : un défaut connu, reconnu, laissé en place
et démenti au journal.

### 9. CE QUI ROUVRIRAIT — un protocole 09, et non un amendement du 08

Rien, dans ce qui précède, ne se répare par un amendement du gel 08. **L'amendement n'est pas
seulement interdit, il est impossible à écrire** : `garde_d_immuabilite` ne se déclenche que sur
`statut == "gele"`, et le seul moyen de la contourner — changer `statut` — est lui-même l'édition
interdite ; aucun statut intermédiaire n'est défini ; une empreinte nouvelle devrait s'inscrire dans
une entrée de journal passée, que l'en-tête de ce registre interdit de réécrire. Le cercle est fermé
**par construction**.

> **La voie qui rouvre est un PROTOCOLE 09 SUCCESSEUR, héritant des décisions du 08 comme le 08 a
> hérité du 07** — par `heritage`, avec `gel_source`, `gel_source_version` et `gel_source_sha256`,
> blocs importés verbatim et vérification par **égalité simple d'objets JSON**, sans exception. C'est
> la seule forme d'héritage que ce dépôt pratique, et elle a la propriété qui compte : **épingler
> l'empreinte du gel source rend tout écart détectable au lieu d'ajustable en silence.**

Un tel protocole 09 porterait **les quatre décisions demandées et refusées à J10**, reprises telles
quelles, leurs motifs étant reconnus solides et consignés intacts :

| | décision | motif du refus à J10 |
|---|---|---|
| **(a)** | les deux lectures de sensibilité prennent la **forme d'une AUC avec intervalle**, même machinerie que la lecture principale, tirage bootstrap partagé sur les designs communs | la forme du champ est une valeur opérationnelle figée |
| **(b)** | la **cohérence de signe sous une lecture de sensibilité** s'applique, et son échec bloque cette seule lecture | `sens_des_scores.ordre_de_la_verification` ne règle que la lecture principale ; étendre sa portée est une réinterprétation |
| **(c)** | la **sensibilité d'une colonne bloquée** sous la règle principale est `null` **avec motif** | `cas_nommes` ne nomme que deux cas ; en ajouter un est une écriture dans le gel |
| **(d)** | les **cinq champs de ventilation** entrent dans `sorties.champs` | les « champs de sortie » sont figés ; 62 → 67 |

Il aurait aussi à reprendre, hors des quatre, ce que cette clôture ajoute : le **périmètre de
`sha256_code`** ; un **libellé de contrôle de signe propre au protocole** plutôt que le remède hérité
du 07 ; et la règle générale que le point 0 fait apparaître — **un champ non évalué ne doit jamais
pouvoir entrer dans un compte**, ce qui est la même exigence que
`champ_sans_objet_rendu_a_null`, portée des champs rapportés aux champs **agrégés**.

**Le point 0, lui, n'attend pas un protocole 09.** Il est tranchable sous le gel 08, et c'est la seule
chose qui l'est : soit il est qualifié de bogue et corrigé, R1 relancé une troisième fois sous
nouvelle déclaration, l'ancien chiffre conservé au journal ; soit il est qualifié d'amendement et
**laissé en place, démenti par la présente entrée** — le traitement que le dépôt a déjà appliqué à
l'exemple du §11 (point 8) et au remède hérité du 07 (point 7c). Les deux issues sont régulières ;
seule la seconde est disponible sans décision datée.

**Ce qui déclencherait l'ouverture du 09** : une décision de **Djamal Lasri**, datée au journal,
**hors de toute exécution**. Et une condition de forme, que J10 avait déjà posée et qui vaut
identiquement ici : écrire d'abord la **procédure manquante** — quel statut porte un gel en cours de
succession, où l'empreinte nouvelle s'inscrit sans réécrire une entrée passée, dans quel ordre le
`.md` et le `.sha256` se régénèrent. **Tant que cette procédure n'est pas écrite, rien ne s'improvise.**

**Ce que la clôture ne dit pas.** Elle ne dit pas que les 16 colonnes de R2 établissent un apport du
pipeline : le protocole 08 est **hors étalonnage** (`hors_etalonnage: true`), il ne touche ni `aces`
ni `casp3`, et il ne déplace **aucune** des deux barres du §1 de `REPRISE.md`. Elle ne dit pas non
plus que R1 a échoué : il n'a rien jugé, parce que le gel avait écrit d'avance qu'il ne le pourrait
pas. Ce qu'elle dit est plus étroit, et c'est tout ce qu'elle dit : **sous un gel opposable, sur un
jeu identifiable, le dispositif a rendu les quatre sorties qu'il pouvait rendre, a consigné celles
qu'il ne pouvait pas, et a trouvé un sixième chiffre faux le jour où il se fermait.**

---

## 2026-12-02 — Étape J18 : balayage de la classe du point 0. UN SEUL cas, et il est déjà connu

**Gel** : 0.15.0, empreinte `bd313079…`, statut `gele`. **Inchangé, pas un octet.** `git diff` vide
sur `protocoles/`, `src/criblage/` **et** `scripts/`. **Lecture seule** : aucune correction, aucun
lancement, aucun verdict réédité. `noyau.py` intact.

**La classe balayée.** Un champ non évalué — `null` pour une colonne bloquée, ou pour toute autre
raison — ne doit jamais pouvoir entrer dans un compte. Le défaut du point 0 de J17 vient de
`not c["auc_sous_le_seuil_detectable"]`, où **`not None` vaut vrai**. C'est la même exigence que
`sorties.champ_sans_objet_rendu_a_null`, portée des champs **rapportés** aux champs **agrégés**.

> **Résultat du balayage, annoncé d'abord : le défaut du point 0 est le SEUL de sa classe dans
> `scripts/08_valider_externe.py`.** Aucune autre agrégation ne lit un champ nullable par véracité.
> La décision du point 0 porte donc sur **un cas isolé**, et non sur un motif répandu dans le script.

### 1. Le recensement — 74 agrégations, une seule exposée

Recensé exhaustivement : **74 occurrences** de `sum`, `len`, `any`, `all`, `min`, `max` et `.count`
(plus une en docstring, écartée) — **59 `len(…)`** et **15 autres**. Les voici, par traitement du
`null`.

**(i) La seule qui lit un champ nullable PAR VÉRACITÉ — le défaut :**

| ligne | agrégation | champ | traitement du `null` |
|---|---|---|---|
| **1724** | `sum(1 for c in colonnes if not c["auc_sous_le_seuil_detectable"])` | `auc_sous_le_seuil_detectable` | **AUCUN. Lu par véracité** : `not None` est vrai, le `null` est compté comme un dépassement |

**(ii) Celles qui portent sur un champ nullable mais le gardent EXPLICITEMENT :**

| ligne | agrégation / filtre | champ | garde |
|---|---|---|---|
| 2013 | `if haut is None or haut >= seuil: continue` | `ic95_haut` | `is None` testé **en premier**, avant la comparaison |
| 1919 | `if not bornes or not bornes.get("ecart_signale")` | `bornes_retenues` | `bornes` à `None` pour une colonne bloquée ⇒ aucun signalement émis |
| 1922 | `if ecart is None` | `ecart_bornes_basses` | branche nommée « BCa non calculable », texte distinct |
| 1102, 1104 | `if kd_par_nom.get(n) is not None and …` | `kd` | `is None` avant la comparaison au seuil |
| 1335, 1339 | `if valeur is None: continue` / `if not longueur: continue` | valeur de cellule, longueur de séquence | la valeur manquante est écartée de la colonne ; `not 0.0` écarte aussi la division par zéro, ce qui est voulu |
| 524, 537, 561 | `if not tries` / `n == 0` | séries de quantiles, populations du contrôle de distribution | cas vide rendu à `null` **avec motif** |
| 613 | `if not scores_liants or not scores_non_liants` | classes vides | refus en `CONFORMITE`, aucune AUC sans sens |

**(iii) Celles qui portent sur des valeurs QUI NE PEUVENT PAS être nulles :**

| lignes | agrégation | porte sur |
|---|---|---|
| 1721, 1726 | `verdicts = [c["verdict_colonne"] …]`, `verdicts.count(…)` | une **chaîne** posée par `_nommer` sur **toutes** les branches |
| 2147, 2151, 2154 | `bloquees`, `len(bloquees)` | égalité de **chaînes** |
| 1122-1124, 1127, 1411 | comptes par classe | des étiquettes de classe, chaînes |
| 2128 | `max(temoins.values(), key=…)` | `statistique_sans_orientation`, posée inconditionnellement par `evaluer_temoin` — mais voir le point 5 |
| 370-375 | fractions de séquence | comptages de caractères |
| 1730, 1745, 1755 | taux et écart de non-expression | des **entiers** d'effectifs |
| 1453, 467-476, 1110-1119, 1281-1315, 1546-1567, 2036, 2187 | les `len(…)` | des listes et dictionnaires **construits localement** |

**(iv) Et une propriété générale qui explique pourquoi la liste (i) est si courte** :
**`len(None)` lève `TypeError`, il ne ment pas.** Les 59 `len(…)` du script ne peuvent donc pas
produire un chiffre faux en silence : au pire elles font échouer le lancement, ce qui est le
comportement voulu par la règle « un échec silencieux est un bug ». De même, `all(entree.get(k) == v …)`
à la ligne **1879** — l'appariement de la déclaration préalable — rend `False` sur un champ absent,
donc **refuse** : le `null` y joue dans le sens conservateur. **Le piège n'existe que pour les tests de
véracité**, `not x` et `if x`, et il n'y en a qu'un sur un champ nullable : la ligne 1724.

### 2. Les champs `null` d'une colonne bloquée — liste exacte, et qui les agrège

Établie **sur les verdicts**, et non par lecture du code : les champs à `null` sont **identiques sur
les 7 colonnes bloquées** des deux verdicts de référence (1 sur R1, 6 sur R2), vérifié par égalité
des ensembles de clés nulles.

| champ `null` sur une colonne bloquée | qui l'agrège |
|---|---|
| **`auc_sous_le_seuil_detectable`** | **ligne 1724 — le défaut, et le seul agrégateur** |
| `ic95_bas` | lu en 1664 (branche non bloquée, jamais `null`) et 2019 (après la garde de 2013). **Aucune agrégation** |
| `ic95_haut` | lu en 1665 (branche non bloquée) et 2012 **avec garde**. **Aucune agrégation** |
| `metriques_secondaires` | écrit en 1688, **relu nulle part** |
| `meilleure_ligne_base_triviale` | écrit, **relu nulle part** |
| `ecart_colonne_moins_meilleure_ligne_base` | écrit, **relu nulle part** |
| `depasse_la_meilleure_ligne_base_triviale` | écrit, **relu nulle part** |
| `auc_sensibilite_seuil_kd_strict` | écrit en 1697, **relu nulle part** |
| `auc_sensibilite_majorite_cas_b` | `null` nu sur R1 ; sur R2 **non nul**, motivé — correction de J14, vérifiée ici sur les 6 bloquées. **Aucune agrégation** |

**Deux précisions que la liste de la consigne demandait de corriger.**

1. `auc_sensibilite_majorite_cas_b` **n'est plus `null` sur une colonne bloquée de R2** : les 6
   portent le dictionnaire motivé, comme les 44 autres. Il reste `null` nu sur les 26 colonnes de R1,
   bloquée comprise — limite (a) du point 7 de la clôture.
2. `colonne_brute_associee` est `null` sur la colonne bloquée de R2, mais **pas parce qu'elle est
   bloquée** : il l'est sur **41 des 44** non bloquées aussi, toute colonne non dérivée n'ayant pas de
   brute. C'est un `null` **structurel**, non un champ non évalué, et il ne relève pas de la classe.
   Ses deux seules lectures (1276, `verifier_colonnes_08.py:96`) portent sur les **entrées du gel**,
   pas sur les enregistrements du verdict.

**Hors du script** : les trois autres fichiers qui nomment `verdict.json` sont
`declarer_evaluation.py` (n'en lit aucun), `src/criblage/validation/verdict.py` (étape **07**, autre
protocole) et `scripts/verifier_populations_08.py`, qui **recalcule** les populations par le module au
lieu d'agréger les champs du verdict : ses comptes portent sur des entiers toujours posés. **Aucun
agrégateur de verdict hors du script principal.**

### 3. Quels chiffres sont faux, et dans quels verdicts — vérifié sur les quatre

Reproduit la ligne 1724 sur chaque verdict, et comparé au recalcul direct `auc > seuil_detectable` :

| verdict | tour | champ rapporté | recalcul `auc > seuil` | reproduction de 1724 |
|---|---|---|---|---|
| `…T190455Z…` (J8) | R1 | **2** | **1** | 2 |
| `…T210935Z…` (J16, référence) | R1 | **2** | **1** | 2 |
| `…T201653Z…` (J12) | R2 | `null` + motif | 17 | *(23)* |
| `…T210109Z…` (J15, référence) | R2 | `null` + motif | 17 | *(23)* |

- **Les deux verdicts de R1 portent le chiffre faux, et le même : 2 au lieu de 1.** L'écart est de
  **+1**, exactement le nombre de colonnes bloquées du tour.
- **Aucun chiffre faux sur R2**, et le mécanisme est net : en régime `VERDICT_PAR_COLONNE` la branche
  de la ligne 1724 **n'est pas prise**, et le champ est rendu `null` avec son motif par `sans_objet`.
  **Mais la reproduction chiffre la latence** : si R2 avait emprunté cette branche, le compte aurait
  valu **23 au lieu de 17**, soit **+6** — ses six colonnes bloquées. L'erreur est donc
  **proportionnelle au nombre de colonnes bloquées**, et ce qui protège R2 n'est pas une garde mais
  son régime.
- **Aucun autre chiffre n'est atteint, dans aucun des quatre verdicts.** C'est la conséquence directe
  du point 2 : les huit autres champs `null` d'une colonne bloquée ne sont agrégés nulle part.

### 4. Les 16 de R2 et les 8 du cas unilatéral sont SÛRS — par quel mécanisme

Pas « ils sont justes » : voici pourquoi ils ne peuvent pas être atteints.

**Les 16 `SEPARATION_ETABLIE`** — `franchis = verdicts.count(gel["regle_decision"]["verdict_si_franchi"])`, ligne 1726 :

1. le compte porte sur **`verdict_colonne`**, pas sur un champ numérique nullable ;
2. ce champ est posé par `_nommer` sur **toutes** les branches de `verdict_de_colonne` et vaut
   toujours une **chaîne** — vérifié sur les quatre verdicts : **0 `verdict_colonne` nul sur 152
   enregistrements de colonne** ;
3. une colonne bloquée est traitée par une branche **antérieure** (`if mesure.get("bloquee")`, ligne
   1626) qui lui donne la chaîne **distincte** `BLOQUEE_INCOHERENCE_DE_SIGNE` : elle ne peut donc pas
   être comptée comme franchissement, et elle n'est pas non plus omise ;
4. `.count` teste une **égalité**, non une véracité : un `null` y rendrait `False`, c'est-à-dire
   **n'entrerait pas** dans le compte — le sens inverse du défaut de 1724 ;
5. la valeur cherchée est **lue du gel** (`verdict_si_franchi`), non recopiée en littéral.

La même chaîne de raisons protège `bloquees` (ligne 2147) et donc le code retour non nul.

**Les 8 du cas unilatéral inverse** — `signaler_classement_inverse`, lignes 2011-2036 :

1. la boucle **écarte le `null` en premier** : `if haut is None or haut >= seuil: continue`. L'ordre
   compte doublement — il évite le comptage fautif **et** le `TypeError` qu'une comparaison
   `None < 0.5` lèverait ;
2. le compte est `len(signalees)` sur une **liste construite**, et non un filtre par véracité : il
   compte ce qui a été **ajouté**, non ce qui n'a pas été écarté ;
3. le bloc est écrit **même quand la liste est vide**, avec `mention_si_aucune` — une clé absente se
   lirait comme un contrôle non fait.

**Conséquence de la garde, consignée** : une colonne **bloquée** ne peut jamais être signalée comme
classant à l'envers, n'ayant pas d'intervalle. Ce n'est pas un chiffre faux, c'est le régime du gel —
`echec_bloque_la_colonne` : « aucun intervalle n'est calcule ». Pour la seule colonne concernée du
dépôt, `desolv_best_par_residu@classeur` à AUC 0,5043, la question est de surcroît vide.

### 5. Un cas voisin, NON RÉALISÉ et non tranché : le témoin bloqué

Trouvé en balayant la ligne 2128, et il n'est **pas** de la classe du point 0 — aucun `null` n'y
entre — mais il en est le pendant : **un enregistrement non évaluable entrant dans une agrégation.**

`evaluer_temoin` appelle `evaluer_colonne`, puis pose `statistique_sans_orientation = max(auc, 1 − auc)`
**inconditionnellement**, y compris sur le dictionnaire de blocage. Deux conséquences si un témoin
était un jour bloqué pour incohérence de signe :

1. il entrerait dans `max(temoins.values(), key=…)` et pourrait **devenir la barre** à laquelle les 50
   colonnes sont comparées, alors qu'aucun intervalle n'a été calculé sur lui ;
2. il ne serait pas compté par `bloquees` (ligne 2147), qui ne parcourt que les **colonnes** : le
   **code retour resterait 0**, alors qu'une colonne bloquée fait sortir en `CONFORMITE`.

**Non réalisé, et vérifié sur les quatre verdicts** : les **20** enregistrements de témoins (5 × 4)
portent `coherence_de_signe.verifiee: true`. **Aucun chiffre d'aucun verdict n'est atteint.**

Qualification **non tranchée**, et le doute est réel : `lignes_base_triviales.traitement` dit que
« Chacune des cinq lignes est traitee **exactement comme une colonne evaluee** », ce qui plaide pour
que `echec_bloque_la_colonne` s'y applique — donc un bogue ; mais le même bloc ajoute qu'« Elles ne
recoivent PAS de verdict […] ce ne sont pas des hypotheses a tester mais des temoins a depasser », et
`echec_bloque_la_colonne` parle de « LA COLONNE ». Deux lectures tiennent ⇒
`comment_trancher_un_cas_douteux` impose le **refus par défaut**, et je ne tranche pas.

### 6. Qualification des deux cas

| | cas | bogue ou amendement | changerait un chiffre rapporté ? |
|---|---|---|---|
| **1** | ligne 1724, `not None` compté | **Non tranché.** Le gel décrit le comportement visé — « le nombre de colonnes de R1 dont **l'AUC PONCTUELLE depasse 0,677** » — ce qui donne **bogue** par `comment_trancher_un_cas_douteux` ; mais `ce_que_cette_frontiere_n_autorise_pas` refuse de « qualifier de bogue une correction qui **change un chiffre rapporte** », tout en décrivant la procédure pour une telle correction. Tension inchangée depuis le point 0 de J17 | **OUI, et il est connu : 2 → 1**, dans les **deux** verdicts de R1 |
| **2** | ligne 2128, témoin bloqué entrant dans le `max` | **Non tranché**, voir le point 5 : `traitement` assimile un témoin à une colonne, `echec_bloque_la_colonne` nomme « la colonne ». Refus par défaut | **NON.** Aucun témoin n'est bloqué dans aucun des quatre verdicts ; la correction ne changerait **aucun** chiffre consigné — ce qui, s'il fallait trancher un jour, la placerait du côté le plus simple |

**Aucune des deux n'est corrigée ici, et rien n'est relancé.** Les deux décisions appartiennent à
Djamal Lasri, hors de toute exécution, comme à J10.

### 7. Ce que le balayage établit, et ce qu'il n'établit pas

**Établi.** Dans `scripts/08_valider_externe.py`, **une seule** agrégation lit un champ nullable par
véracité, et c'est celle du point 0. Sur les **neuf** champs `null` d'une colonne bloquée, **un seul**
est agrégé. Les deux comptes qui portent le livrable — les 16 de R2 et les 8 du cas unilatéral — sont
sûrs **par mécanisme** et non par chance : l'un compte des chaînes par égalité, l'autre écarte le
`null` avant toute comparaison. **Le point 0 est un cas isolé**, et c'est ce que l'étape J18 voulait
savoir.

**Non établi, et il faut le dire.** Ce balayage porte sur **les agrégations**, pas sur toutes les
lectures : il n'établit pas que le script est exempt d'autres classes de défaut, et il ne rejuge
aucun chiffre que le point 3 n'a pas recalculé. Il ne dit rien non plus de `src/criblage/`, non
balayé ici — intact et hors du périmètre de cette étape. **Et il ne diminue pas le défaut du point 0 :
un cas isolé reste un chiffre faux dans les deux verdicts de R1.** Ce qu'il change est l'étendue de la
décision, non sa nature.

---

## 2026-12-02 — Étape J19 : les chiffres du §9 ne sont PAS reproductibles, et le motif derrière

**Gel** : 0.15.0, empreinte `bd313079…`, statut `gele`. **Inchangé, pas un octet.** `git diff` vide sur
`protocoles/`, `src/criblage/` et `scripts/`. **Lecture seule** : aucune correction, aucun lancement,
aucun verdict réédité, aucune entrée réécrite — ajout seul. `noyau.py` intact. Rien n'est écrit dans
`REPRISE.md` à cette étape.

**Cette entrée consigne, elle ne tranche pas.** Elle porte sur le §9 de `REPRISE.md` — le bloc qui a
justifié l'abandon de l'étape 6 — et sur la classe de défauts dont il relève. Le protocole 08 n'y est
pour rien : il n'est touché qu'au point 4, et seulement comme l'un des cinq groupes recensés.

### 1. LES CHIFFRES DU §9 NE SONT PAS REPRODUCTIBLES

Le bloc en cause, écrit en deux endroits textuellement identiques — `journal/decisions.md:1986-1989`
(entrée du **2026-10-04**, « Étape 5 : six constats ») et `REPRISE.md:444-447` :

| différence | observée | IC 95 % |
|---|---|---|
| consensus (rangs) − vina | +0,00462 | [−0,00512, +0,01407] |
| consensus (centrés) − vina | +0,00390 | [−0,00593, +0,01343] |
| vinardo − vina | −0,01261 | [−0,03100, +0,00520] |
| entre les deux variantes | +0,00072 | [−0,00060, +0,00211] |

**(a) Le test qui l'établit : les quatre estimations ponctuelles sont les SOUSTRACTIONS du tableau
d'AUC du §9**, à la cinquième décimale — et ce tableau diverge des artefacts.

| différence | consignée | arithmétique du **tableau du §9** | arithmétique des **artefacts** |
|---|---|---|---|
| rangs − vina | +0,00462 | **+0,00462** ✓ | +0,00461 ✗ |
| centrés − vina | +0,00390 | **+0,00390** ✓ | +0,00390 ✓ |
| vinardo − vina | −0,01261 | **−0,01261** ✓ | −0,01266 ✗ |
| entre variantes | +0,00072 | **+0,00072** ✓ | +0,00070 ✗ |

La divergence est dans le tableau d'AUC lui-même, et elle est **dans le même commit `21667bd`** que
les artefacts qui la démentent :

| | documents (§9 et journal) | tout fichier du dépôt qui porte la grandeur |
|---|---|---|
| vinardo | **0,786087** | **0.786034** |
| consensus, moyenne des rangs | **0,803317** | **0.803301** |

**Les documents ne sont pas seulement non soutenus : ils sont CONTREDITS par tout ce qui, au dépôt,
porte ces deux grandeurs.** Le compte exact :

| | |
|---|---|
| fichiers portant `0.786034` **et** `0.803301` | **4** |
| fichiers portant `0,786087` ou `0,803317` | **0** |

Les quatre : `data/rescoring/esr1/sous_echantillon_3_1/graine_20260929/MANIFESTE.json` ;
`resultats/rescoring/esr1/20260930T200825Z-4792e5d7/rapport.json` ;
`resultats/rescoring/esr1/20261001T070025Z-4792e5d7/rapport.json` ; et
`data/rescoring_execution.log`. Ils ne sont pas quatre copies d'une même écriture : ce sont **trois
chemins d'écriture distincts** — manifeste, rapport, journal d'exécution — répartis sur **deux
exécutions séparées** (`20260930T200825Z` et `20261001T070025Z`). La concordance est donc
indépendante, et elle est exacte au dernier chiffre écrit.

vina (0,798696) et centrés-réduits (0,802597) concordent, eux, avec les quatre. **Deux des quatre AUC
du §9 sont donc démenties par quatre fichiers et soutenues par aucun**, et trois des quatre
différences en héritent par soustraction.

**(b) Les intervalles ne se dérivent d'aucune arithmétique, et rien ne les porte.**

- `git log --all -S` sur `0.00462`, `0.00512`, `0.01407`, `0.00390`, `0.01261` : **zéro occurrence
  dans tout l'historique, toutes branches.** Les seules correspondances sur `00462` sont la forme à
  virgule, dans les deux documents.
- **`git log --all --diff-filter=D` est vide** : *aucun fichier n'a jamais été supprimé de ce dépôt*.
  L'hypothèse d'un artefact effacé est **exclue**, pas seulement non trouvée.
- Les **24 916 JSON** de `data/` et `resultats/` fouillés, **ignorés compris** : deux correspondances,
  fortuites, dans les verdicts R1 du protocole 08 — une accélération BCa `0.003945…` et une médiane
  `70.0039777`.
- Le **seul artefact de consensus** est `diagnostic_consensus` (rapport de l'étape 5, `20260930T200825Z`
  et `20261001T070025Z`, identiques) et le `MANIFESTE.json` du rescoring. Il porte des AUC ponctuelles,
  Spearman et Kendall — et **il le déclare lui-même**, champ `portee` : « AUC PONCTUELLE DE RÉGLAGE […]
  n'est opposable à aucune référence : **ni bootstrap, ni intervalle de confiance**, ni ligne de base,
  ni contrôle de biais. »

**(c) Le code n'existe pas, et n'a jamais existé.**

- Pas de `scripts/06_*` — les scripts passent de 05 à 07 ; `src/criblage/consensus/__init__.py` fait
  **6 lignes** et ne définit aucune fonction. `05_rescorer.py` n'importe aucun bootstrap.
- Les **deux seules** fonctions de bootstrap du dépôt, `incertitude.bootstrap_stratifie` et
  `metriques_reglage.ic_bootstrap_pour_diagnostic`, ont la même signature
  `(scores_actifs, scores_leurres, n_replicats, niveau, graine)` : elles rééchantillonnent les **deux
  classes indépendamment** pour l'IC d'**une** AUC. Aucune ne prend deux vecteurs de scores sur les
  mêmes parentes ; aucune ne renvoie une différence.
- `git log --all -S` sur `def bootstrap_apparie`, `bootstrap_difference`, `difference_appariee`,
  `n_replicats=2000` : **0 partout**. Les « apparié » du code portent sur le RMSD apparié par indice et
  sur l'appariement leurres/actifs de DUD-E. **Un bootstrap apparié n'a jamais existé ici.**
- « 2 000 réplicats » n'apparaît nulle part comme nombre de réplicats.

**(d) Ce qui EST reproductible dans le même §9, et il faut le dire.** Spearman **0,83602**, Kendall
**0,65046** et « même pose retenue dans **46,9 %** » ont du code (`05_rescorer.py:362-370`) et une
sortie, et ils **concordent** avec les documents. Le §9 est **mixte** : ses chiffres de corrélation
tiennent, ses chiffres de bootstrap ne tiennent pas.

**(e) Et le pipeline émet DEUX des différences — dans un journal d'exécution non suivi.**
`data/rescoring_execution.log`, 2026-09-30 22:08, **non suivi par git** (`git ls-files` : *did not
match any file*), donc absent de tout clone :

```
     moyenne_des_rangs                  0.803301  (+0.004605 contre la meilleure fonction seule)
     moyenne_des_scores_centres_reduits 0.802597  (+0.003901 contre la meilleure fonction seule)
```

Le log porte **+0.004605**, soit **+0,00461** — la valeur des artefacts, non le **+0,00462** des
documents. Il ne porte **ni** la différence vinardo − vina, **ni** celle entre variantes, **ni aucun
intervalle** (`bootstrap`, `IC 95`, `intervalle` : zéro occurrence).

Les valeurs du log sont celles des artefacts. Le log est donc la **quatrième** source concordante du
point (a), et la seule qui provienne d'un autre canal que l'écriture des fichiers de sortie. **Les
0,786087 et 0,803317 des documents sont contredits par les quatre, et soutenus par aucun fichier du
dépôt** — ce n'est pas une absence de trace, c'est un désaccord établi sur quatre fichiers, trois
chemins d'écriture et deux exécutions.

**(f) LE QUATRIÈME CAS, que les trois proposés ne couvraient pas.** Les trois étaient : calculé puis
perdu ; calculé et jamais sauvegardé ; jamais calculé. Le constat se dédouble, et sa moitié lourde
n'est aucun des trois :

| | ce qu'il faut dire |
|---|---|
| « calculé puis perdu » | **exclu** — aucune suppression dans l'historique, aucun artefact à aucune date |
| les **intervalles** | **jamais calculés** : aucune occurrence, et le code capable de les produire n'a jamais existé |
| les **estimations ponctuelles** | **QUATRIÈME CAS : dérivé par arithmétique d'un chiffre lui-même contredit par trois sources.** Elles n'ont demandé aucun bootstrap — ce sont des soustractions — mais des soustractions de deux AUC que **quatre fichiers, sur trois chemins d'écriture et deux exécutions, démentent** |

Le quatrième cas est le plus difficile à voir, parce qu'un chiffre dérivé **est** exact par rapport à
sa source : l'erreur ne se trouve pas en recalculant la soustraction, seulement en remontant à la
source. C'est la troisième forme du §12 de `REPRISE.md` appliquée à une dérivation.

### 2. CE QUE LE CONSTAT PORTAIT — fait de dossier

Le §9 conclut : « **Aucune des quatre différences n'est distinguable de zéro.** » Cette phrase est une
lecture d'**intervalles** : elle dit que les quatre IC contiennent zéro. Elle ne se déduit d'aucune
estimation ponctuelle, et aucune autre grandeur du dépôt ne la soutient.

> **Le constat repose donc ENTIÈREMENT sur la partie jamais calculée.**

Et ce constat porte une décision. Le §9 enchaîne : « L'étape 6 n'a donc pas d'objet démontré, et ce
constat est consigné avant toute conception ». Le §6 de `REPRISE.md` inscrit l'étape 6 comme
« **n'existe pas, et n'a pas d'objet démontré** (§9) ». La règle du §9 bis, déclarée le 2026-10-04,
ne décide pas de l'abandon : elle le conditionne à une mesure sur le **jeu complet** qui, elle,
n'a jamais tourné (entrée du 2026-12-02 sur `REPRISE.md` §11). Ce qui a tenu lieu de démonstration
dans l'intervalle est le bloc du §9.

**Ce que cette entrée NE dit PAS, et c'est délibéré.** Elle ne dit pas que l'abandon de l'étape 6 est
erroné, ni que le consensus apporte quelque chose. Elle dit exactement ceci, et rien de plus :
**l'abandon n'est pas justifié par ce qui est inscrit au dépôt.** Les quatre différences peuvent
parfaitement être indistinguables de zéro — c'est même l'issue attendue, et le §9 bis prédisait un IC
sous le seuil. Mais la prédiction n'est pas la mesure, et l'inverse non plus : *ce qu'on sait est
qu'on ne le sait pas par le dépôt.*

### 3. MON ERREUR DE MÉTHODE SUR `grep`, ET SA PORTÉE EXACTE

**Le `grep` de ce shell n'est pas `grep`.** C'est une fonction qui enveloppe **ugrep 7.8.4** avec
`--ignore-files`, option qui honore `.gitignore`. Comme `.gitignore` exclut `/data/**` et
`/resultats/**` sauf quelques noms en liste blanche, une recherche récursive lancée **depuis la racine**
ne voit que les fichiers suivis :

| forme de la commande | fichiers JSON parcourus |
|---|---|
| `grep -r … --include="*.json" .` | **165** |
| `grep -r … --include="*.json" data resultats` | **24 915** |

**0,7 % du corpus.** Nommer le répertoire explicitement place la recherche hors de la portée du
`.gitignore` de la racine, et c'est toute la différence.

**C'est de la troisième forme du §12** — compter la bonne chose sur la mauvaise population — et elle
s'est produite **dans la session qui recensait des défauts de cette forme**. La leçon est celle du
tiret du §12 sur les essais : *un essai qui ne peut pas échouer ne valide rien*. Une recherche qui ne
voit pas les artefacts ne peut pas trouver un artefact, et son silence ressemble exactement à une
absence.

**Les conclusions de cette session qui reposaient sur une recherche lancée depuis la racine, chacune
revérifiée par chemin explicite :**

| conclusion | état après revérification |
|---|---|
| « les chiffres du §9 n'existent dans aucun JSON du dépôt » | **SURVIT, mais n'était pas établie quand elle a été avancée.** Refaite sur les 24 916 JSON : deux correspondances fortuites seulement. C'est la revérification qui l'établit, non la recherche d'origine |
| « aucun autre fichier ne renvoie au §11 de `REPRISE.md` » (commit `9bd7b2e`) | **SURVIT.** Refaite sur les 24 916 JSON de `data/` et `resultats/` : **0 fichier** contenant « REPRISE ». Le renvoi de `scripts/08_valider_externe.py:585` au §7 est inchangé |
| « 59 nombres sur 310 qu'aucun fichier non-document ne porte » | **CORRIGÉE À 57.** Le test ne couvrait ni les `.log`, ni les `.csv`, ni les `.txt`. Repassé sur nos propres sorties non-JSON : **deux** des 59 y sont — `0.00390` dans `data/rescoring_execution.log`, et `0.791130`. Les correspondances dans `data/reference/adaptyv_egfr/r2/results/destress_binder_only.csv` sont **écartées comme fortuites** : c'est un jeu d'entrée tiers à des milliers de colonnes numériques, pas un artefact de ce pipeline |
| « rien dans le pipeline n'émet une comparaison » | **AFFAIBLIE, et c'est le log qui la corrige.** Le pipeline émet **deux** différences, `+0.004605` et `+0.003901`, mais dans un journal d'exécution **non suivi**, et il n'émet **aucun** intervalle de différence. La forme juste est donc : *aucun artefact versionné ne porte de comparaison, et rien n'émet l'incertitude d'une comparaison* |

**Conclusions de cette session qui ne reposaient PAS sur `grep` et restent intactes** : l'absence de
`python` au système (`which`, `ls`), le tamponnage de `conda run` (mesuré), l'absence de
`scripts/06_*` et le contenu de `src/criblage/consensus/` (`ls`, `wc`), les 6 354 poses (`ls | wc`),
l'absence d'écriture entre le 2026-10-06 et le 2026-11-28 (`find`), l'absence de
`data/rescoring/esr1/complet` (`ls`), et les valeurs lues des artefacts (lecture JSON directe).

**Règle à tenir désormais, et elle est opposable** : dans ce dépôt, toute recherche qui doit atteindre
`data/` ou `resultats/` **nomme le répertoire explicitement**. Une recherche depuis la racine est,
par construction, une recherche sur les seuls fichiers suivis — ce qui est parfois exactement ce
qu'on veut, et doit alors être dit.

### 4. LE MOTIF, ET SA CAUSE STRUCTURELLE

Méthode : les **310** nombres décimaux distincts à ≥ 3 décimales de `REPRISE.md` et
`journal/decisions.md`, testés contre tout fichier non-document du dépôt — JSON (ignorés compris),
gels, configurations, code, et nos journaux d'exécution.

| | |
|---|---|
| portés tels quels par un fichier non-document | **201** |
| portés à un chiffre près du dernier rang (arrondi d'affichage) | **+50** |
| portés par un journal d'exécution non suivi | **+2** |
| **qu'aucun fichier non-document ne porte** | **57**, soit ≈ **18 %** |

Les 57 se répartissent en cinq groupes, et ils ont **tous la même forme** :

| groupe | n | nature |
|---|---|---|
| bootstrap apparié du §9 | **12** | différences et IC de différences. Le treizième, `+0,00390`, est au log non suivi |
| balayage de `m` | **11** | écarts entre deux valeurs de `m` et leurs IC. `auc_reglage.json` ne porte **qu'une AUC par `m`**, sans IC ni écart |
| « pompe » du filtre, f = 10/20/50 % | **18** | AUC simulées sous rejet hypothétique. Le code existe — `src/criblage/filtrage/artefact.py:44`, `auc_artefactuelle_si_regime_a` — mais **aucun artefact ne porte la table** |
| écarts d'alertes du protocole 08 | **7** | et celui-là est **déjà expliqué** : c'est la limite **(d)** de la clôture J17, la ventilation de l'incertitude absente des champs de colonne |
| projections et formules déclarées telles | **9** | demi-largeur projetée, intégration numérique de `1 − (2Φ(x) − 1)^k`, débits |

> **La cause est structurelle, et elle est unique.** Les artefacts de ce dépôt consignent des
> **mesures ponctuelles d'un passage**. Rien dans le pipeline n'émet une **comparaison** versionnée, et
> rien n'émet **l'incertitude d'une comparaison**. Dès qu'un chiffre est un écart, l'IC d'un écart ou
> une simulation, il n'a nulle part où être écrit — et il finit dans la prose, où aucun contrôle ne le
> relit. **Les 267 refus bloquants protègent les mesures ; ils ne protègent pas les comparaisons, qui
> sont pourtant ce sur quoi les décisions se prennent.** Les trois décisions les plus lourdes du
> projet — abandonner l'étape 6, figer `m` à 6,5, filtrer en régime C — reposent chacune sur un groupe
> de cette liste.

**Les deux réserves, portées telles quelles.**

1. Le chiffrage porte sur les **décimales à ≥ 3 chiffres** ; il ignore les effectifs entiers, et son
   extraction est textuelle, donc aveugle à toute autre notation.
2. **« Aucun artefact ne le porte » n'est pas « il est faux ».** Une projection déclarée comme
   projection n'a pas à avoir d'artefact. Le sous-ensemble qui compte est celui des chiffres
   **présentés comme mesurés**, et **il n'est pas isolé ici** : le faire demanderait de lire les 57
   contextes un par un. Tant qu'il ne l'est pas, 57 est un **majorant** de la classe des défauts, non
   son compte.

### 5. CE QUI N'EST PAS TRANCHÉ — TROIS décisions ouvertes, et non deux

Les deux premières sont inchangées depuis J17 et J18 ; la troisième est ouverte par la présente
entrée. Les trois appartiennent à **Djamal Lasri, datées au journal, hors de toute exécution**.

| | cas | ce qu'elle changerait aux chiffres consignés |
|---|---|---|
| **1** | `scripts/08_valider_externe.py:1724`, `not None` compté | **OUI** : le compte de substitution de R1, 2 → 1, dans les deux verdicts de R1 |
| **2** | `scripts/08_valider_externe.py:2128`, témoin bloqué entrant dans le `max` | **NON** : cas non réalisé sur les quatre verdicts |
| **3** | **le sort du §9** | selon l'issue, voir ci-dessous |

**Les issues du §9, énumérées sans qu'aucune soit choisie :**

- **(i) Mesurer pour de vrai, à portée déclarée et moindre.** Un bootstrap apparié sur le
  sous-échantillon **3:1** d'`esr1`, dont le rescoring **existe** au dépôt — 1 530 molécules,
  26 524 poses-fonctions. Coût négligeable, aucun amarrage à relancer. Ce serait la seule issue qui
  **ajoute** une mesure. Elle ne dirait rien du jeu complet à 54:1, ni de la règle du §9 bis, qui
  exige 10 000 réplicats sur 21 046 parentes : sa portée devrait être déclarée avant, et déclarée
  **moindre**. Elle demanderait du code qui n'existe pas, donc une décision sur **où** il vit — et le
  §9 bis étant antérieur et déclaré, cette écriture ne doit pas pouvoir rouvrir la règle.
- **(ii) Retirer le constat et écrire qu'il n'est pas mesuré.** Le §9 et le §6 cesseraient d'affirmer
  « pas d'objet démontré » pour dire « objet non mesuré ». C'est la seule issue qui **n'ajoute aucun
  chiffre** et ne laisse aucune affirmation non soutenue. Son coût : l'étape 6 redevient une question
  ouverte, et le §9 bis redevient la seule chose qui la fermera.
- **(iii) Le laisser en place et le démentir au journal** — le traitement que ce dépôt a **déjà
  appliqué deux fois** : à l'exemple d'amendement du §11 du gel 08 (point 8 de J17) et au remède
  hérité du 07 (point 7c). Cette entrée suffirait alors de démenti. C'est la seule issue disponible
  **sans décision datée**, et aussi la seule qui laisse au dépôt une affirmation que le dépôt
  démentit ailleurs.

**Aucune des trois n'est corrigée ici, rien n'est relancé, et le gel ne bouge pas.** Le §9 n'est ni
réécrit ni annoté : une entrée de journal ne modifie pas `REPRISE.md`, et c'est la décision (ii) —
elle seule — qui le ferait.

---

## 2026-12-02 — Étape J20 : les deux autres groupes. Le balayage de `m` TIENT, le filtre tient à moitié

**Gel** : 0.15.0, empreinte `bd313079…`, statut `gele`. **Inchangé, pas un octet.** **Lecture seule** :
aucune correction, aucun lancement, aucun verdict réédité, rien dans `REPRISE.md`. `noyau.py` intact.
**La simulation du filtre n'a pas été recalculée** — le motif est au point 1.B.
Les trois décisions ouvertes restent non tranchées, et cette entrée **n'en ouvre aucune quatrième**.

Même méthode qu'à J19 : l'arithmétique d'abord, puis recherche **par chemin explicite** (la règle
inscrite à J19), `git log --all -S` toutes branches, `--diff-filter=D` pour **exclure** « calculé puis
perdu » au lieu de le supposer, les sorties non-JSON incluses, le compte des sources distingué par
chemin d'écriture et par exécution, et aucune correspondance fortuite d'un jeu d'entrée tiers acceptée
comme provenance.

### 1. LES DEUX VERDICTS — séparés, et ils ne se fusionnent pas

#### 1.A — LE BALAYAGE DE `m` : REPRODUCTIBLE. 8 chiffres sur 11

> **À quoi se rapporte chaque dénominateur.** Les **onze** sont les chiffres du groupe
> *qu'aucun artefact ne portait* : le tableau des cinq groupes de J19, ci-dessus, définit celui du
> balayage comme « **écarts entre deux valeurs de `m` et leurs IC** », et ajoute que
> « `auc_reglage.json` ne porte **qu'une AUC par `m`**, sans IC ni écart ». **Les six AUC du tableau
> ci-dessous sont donc hors des onze par la définition du groupe**, et non par une lecture de ma part :
> elles sont précisément ce que les artefacts portaient. **Et les huit s'énumèrent** : les cinq écarts
> de l'entrée du 2026-09-29, plus `0,00168`, `0,00169` et `0,03380`, détaillés au paragraphe qui suit
> le tableau. Six et huit ne s'additionnent donc pas, et la coïncidence 6 + 5 = 11 ne doit pas se lire
> comme un démenti du « 8 sur 11 » du titre.

**C'est l'inverse du §9, et cela se dit aussi nettement que l'inverse.**

Les cinq écarts de l'entrée décisive du **2026-09-29** sont les soustractions exactes du tableau d'AUC
du même document — et **ce tableau concorde avec les artefacts, chacune de ses six valeurs avec son
propre `auc_reglage.json`** :

| `m` | document | `data/balayage_marge/esr1/sous_echantillon_3_1/m_*/auc_reglage.json` | |
|---|---|---|---|
| 3,5 | 0,786852 | `0.786852` | **CONCORDE** |
| 5,0 | 0,790672 | `0.790672` | **CONCORDE** |
| 5,75 | 0,796993 | `0.796993` | **CONCORDE** |
| **6,5** | **0,798352** | **`0.798352`** | **CONCORDE** |
| 7,25 | 0,793147 | `0.793147` | **CONCORDE** |
| 8,0 | 0,784118 | `0.784118` | **CONCORDE** |

Six sur six, à la sixième décimale. Là où le §9 portait deux AUC démenties par quatre fichiers, le
balayage n'en porte **aucune**.

Les cinq autres chiffres reproductibles : `0,00168` et `0,00169` sont les soustractions de deux
colonnes **toutes deux artefactées** — la colonne 1 529 vit dans
`resultats/balayage_marge/esr1/20260929T010157Z-8da6b1c5/rapport.json`, la colonne 1 532 dans les
`auc_reglage.json` ; `0,03380` est `121,68 / 3600`, les 121,68 cœur-s étant au `MANIFESTE.json` du
balayage ; et `0,00075` / `0,00106` **ne relèvent pas du balayage** — ce sont les bornes du pire cas de
l'entrée du 2026-09-28 sur l'agrégation, `22/20663 = 0,0010647` et `8/10692 = 0,0007482`, les deux
effectifs étant artefactés dans 6 et 3 fichiers.

> **Une finesse trouvée en vérifiant, et elle n'est pas un défaut.** La passe 1 consigne une étendue de
> **0,0143** quand le tableau corrigé donne 0,0142. `0,800092 − 0,785796 = 0,014296` : c'est la
> soustraction de la colonne **1 529**, celle d'avant la correction du §5. La passe 2 écrit 0,0142, sur
> la colonne 1 532. **Les deux sont exactes, sur deux populations différentes, et les deux populations
> sont artefactées.**

**Les intervalles, en revanche : rien.** Les **37** clés distinctes de tous les artefacts du balayage
n'en comportent **aucune** évoquant un IC, un bootstrap, un écart ou un appariement — `auc_reglage.json`
porte 18 clés, dont `auc` seule et pas une borne. Les deux journaux `execution.log` et
`execution_passe2.log` : zéro occurrence de `apparié`, `bootstrap`, `IC 95`, `intervalle`, `réplicat`,
et aucune des bornes. Les correspondances trouvées par chemin explicite sont **toutes fortuites** —
verdicts du protocole 08 de décembre, verdict de l'étape 7, rapport d'amarrage, `essai_equivalence` ;
aucun fichier du balayage. `--diff-filter=D` reste vide sur tout le dépôt, donc « calculé puis perdu »
est **exclu**. Et le code n'existe pas : établi à J19 sur toute l'histoire, un bootstrap apparié n'a
jamais existé ici.

#### 1.B — LA POMPE DU FILTRE : 10 sur 18 VÉRIFIÉS EXACTS, 8 irreproductibles par construction

> **À quoi se rapporte chaque dénominateur.** Les **dix-huit** sont les chiffres du groupe
> *qu'aucun artefact ne portait*, tel que le dénombre le tableau des cinq groupes de J19 ; et les
> **vingt** cellules évaluées à la main ci-dessous — 5 + 12 + 3 — **ne sont pas toutes dans ces
> dix-huit**. Dix et vingt ne se comparent donc pas, et leur somme ne se fait pas : sans cette
> précision, 5 + 12 + 3 = 20 se lit comme un démenti du « 10 sur 18 » du titre.

Ce groupe diffère des deux autres, et c'est ce qui le rend instructif : **le code existe**,
`src/criblage/filtrage/artefact.py:44`, `auc_artefactuelle_si_regime_a`. La question n'était donc pas
« a-t-il jamais été calculé » mais « la fonction, lue sans l'exécuter, peut-elle produire la table ».

**Elle peut en produire une partie, et exactement laquelle.** Elle calcule `formule_generale`,
`AUC = (1 − g)[(1 − f)A + f] + 0,5 g f` (ligne 86), et `bareme_du_gain`, `taux × (1 − A)` (ligne 94).
Trois entrants lui suffisent — `auc_base`, `f_leurres`, `g_actifs` — et **les trois existent** :
`auc_base = 0,798352` est dans `auc_reglage.json`, les taux sont les constantes de la table.

Évalué **à la main**, sans exécuter le module :

| bloc consigné | n | résultat |
|---|---|---|
| colonne « formule (1−f)·A + f », entrée du 2026-09-30 | 5 | **5/5 exactes** à A = 0,798352 |
| grille `g × f`, entrée « inférence inversée » | 12 | **12/12 exactes** à A = 0,798352 |
| table `f = g` | 3 | **3/3 exactes** : −0,0567, −0,1074, −0,2238 |

**Ce que la fonction ne peut pas produire, et sa docstring le dit.** Les colonnes « AUC obtenue » et
« AUC » des deux autres tables sont des **simulations** : « tirage au hasard parmi les leurres,
**quarante répétitions par taux** », puis « en faisant varier **quels** leurres le filtre rejette ». Le
module n'a ni générateur aléatoire, ni tirage, ni répétition — « Ce module ne calcule que le terme
artefactuel ». Et **aucun code du dépôt** ne fait ce tirage : les trois usages de
`random.Random(graine).sample` servent l'échantillonnage de concordance, le sous-échantillon 3:1 et le
`StratifiedKFold` des lignes de base.

La sortie du module **est** artefactée, dans 5 fichiers dont
`data/filtrage/esr1/sous_echantillon_3_1/MANIFESTE.json` — mais à `f = 0` (régime C), donc
`gain_artefactuel = 0.0`, et son barème est calculé à `auc_de_base = 0.794627`, une **autre** AUC.
**L'artefact ne porte donc pas la table consignée**, même s'il porte la fonction qui la redonne.

> **Pourquoi la simulation n'a PAS été recalculée.** Une recalculation trancherait, et c'est
> précisément pourquoi elle ne m'appartient pas. Faute de graine consignée, elle ne reproduirait pas les
> chiffres mais en produirait **d'autres** : elle **changerait un chiffre consigné**, ce qui est la
> question de frontière réservée à Djamal Lasri. Les entrants nécessaires sont au dépôt — 1 530
> fichiers de scores sous `data/balayage_marge/.../m_6.5/amarrage/resultats/` — donc l'opération est
> possible ; elle n'est pas faite.

### 2. CE QUI DÉPEND DES CHIFFRES NON SOUTENUS — et cela joue dans LES DEUX SENS

#### Pour `m` : le réglage tient, ses deux commentaires ne tiennent pas

**Le gel de `m` = 6,5 NE dépend PAS des intervalles.** La décision consignée est : « Maximum observé du
balayage, retenu parce que c'est la seule issue qui n'introduit aucun critère après les résultats. »
Elle repose sur le tableau d'AUC, concordant avec six artefacts. **Le réglage que le pipeline applique
encore aujourd'hui est soutenu par ce qui est inscrit au dépôt.**

Deux affirmations secondaires en dépendent, et elles tirent en sens contraires :

| affirmation | repose sur | sens |
|---|---|---|
| « `m` = 6,5 domine 3,5, 5,0 et 8,0 de façon distinguable du bruit » | trois IC excluant zéro | **POUR** le réglage |
| « **Plateau de `m`** : 6,5 ne se distingue ni de 5,75 ni de 7,25. Le choix dans cet intervalle n'est pas soutenu par la mesure » — `REPRISE.md` §10, **limite déclarée** | deux IC contenant zéro | **CONTRE** le réglage |

> **Une limite déclarée mais non mesurée est un défaut au même titre qu'une affirmation flatteuse, et
> le §12 de `REPRISE.md` l'écrit déjà** : « *une limite excessive n'est pas du côté sûr.* Elle n'avance
> rien de faux au crédit du résultat, donc elle paraît sans coût ; son coût est ailleurs. **Une limite
> infondée use la crédibilité de celles qui sont justes** — un lecteur qui vérifie une limite et la
> trouve infondée cesse de vérifier les suivantes. » Le même tiret pose la distinction qui s'applique
> ici mot pour mot : « une limite **qu'on a cherché à lever sans y parvenir** se déclare ; une limite
> **qu'on déclare sans avoir cherché** est un aveu d'ignorance présenté comme une précaution. » La
> limite du plateau est peut-être vraie. Elle est présentée comme **mesurée**, et elle ne l'est pas.

#### Pour le filtre : la jambe qui suffit tient, celle qu'on dit la plus forte ne tient pas

`REPRISE.md` §7, décision « Filtrage en régime C », a deux jambes :

- **la jambe arithmétique** — « 20 % de rejets portent l'AUC d'`esr1` de 0,798 à 0,838 », soit 0,8387,
  **vérifiée exacte**. Elle **suffit seule** à justifier le régime C, et elle est démontrable au
  tableau sans aucune donnée ;
- **la jambe de concentration** — « le gain se concentre là où l'amarrage échoue : rejeter les leurres
  aux meilleurs scores gagne +0,110, aux pires scores +0,004 » : chiffres de simulation, **non
  reproductibles**.

> Or l'entrée du 2026-09-30 titre cette seconde jambe « **L'argument plus fort, et il est ailleurs** ».
> **L'argument que le dossier déclare le plus fort est celui qui n'est pas reproductible ; celui qui
> l'est suffit pourtant à la décision.** Le régime C ne tombe donc pas — mais sa justification
> principale au dossier n'est pas établie, et c'est l'inverse de l'ordre dans lequel le dossier les
> présente.

### 3. DEUX CORRECTIONS À MON COMPTE DE J19 — et elles vont en sens opposés

**(a) Le 57 SURESTIME, et le mécanisme est que le test mesurait le STOCKAGE, non la
reproductibilité.** Sur les **29** chiffres examinés ici, **18 sont reproductibles**, dont 10 vérifiés
exacts à la main. Un chiffre **dérivé n'est jamais stocké** — seules ses opérandes le sont — donc la
question « un fichier non-document porte-t-il ce nombre ? » ne pouvait pas le voir. Ma réserve de J19
disait « *aucun artefact ne le porte n'est pas il est faux* » ; ces deux groupes montrent plus fort :
*la plupart de ces chiffres sont des dérivés, et le test était aveugle à la dérivation.*

**(b) Le 57 SOUS-ESTIME la classe des IC, et le mécanisme est l'appariement fortuit des formes
courtes.** Les deux entrées du balayage contiennent **16 bornes d'IC** non reproductibles — 6 à la
passe 1, 10 à la passe 2. **Trois seulement** figuraient dans mes 57. Les treize autres ont été
comptées « portées » parce qu'une forme à quatre décimales comme `0.0070` **apparie fortuitement un
flottant plus long** ailleurs au dépôt : `0.00701…`, `0.0070123…`, ou un fragment de valeur sans
rapport.

> **Ce mécanisme de faux « portés » affecte l'ENSEMBLE du chiffrage, pas seulement ce groupe**, et il
> est d'autant plus actif que la forme écrite est courte. **Il ne se répare pas en relançant le même
> test** : il faudrait apparier la **forme écrite entière** — borne de nombre à gauche et à droite,
> longueur exacte — et non une sous-chaîne, puis traiter séparément l'arrondi d'affichage, qui pousse
> dans l'autre sens.

**Aucun nouveau compte global n'est avancé ici.** **57 n'est ni un majorant ni un minorant fiable** :
il surestime par (a), puisqu'il compte comme non portés des dérivés parfaitement vérifiables ; il
sous-estime par (b), puisqu'il compte comme portés des chiffres qu'aucun fichier ne porte. Les deux
biais existent simultanément et **leurs amplitudes ne sont pas mesurées**, donc leur somme n'a pas de
signe connu. Un chiffrage honnête de la classe demanderait un autre test que celui de J19, et il n'est
pas fait.

### 4. LA CINQUIÈME CATÉGORIE, écrite comme une RÈGLE

Les quatre cas de J19 — calculé puis perdu, calculé jamais sauvegardé, jamais calculé, dérivé d'un
chiffre contredit — n'en couvraient pas un cinquième, que ces deux groupes imposent : **dérivé d'un
chiffre qui CONCORDE avec les artefacts.** Et la différence entre le quatrième et le cinquième n'est
pas d'étiquette, elle est de régime :

> **RÈGLE. Un chiffre dérivé est SAIN si sa source concorde avec les artefacts, et EMPOISONNÉ si sa
> source est démentie. Comme un dérivé est TOUJOURS exact par rapport à sa source, le recalcul de la
> dérivation ne distingue jamais les deux cas : le seul test est de REMONTER À LA SOURCE et de la
> confronter aux artefacts.**

C'est exactement ce qui sépare le balayage du §9. Les deux portent des soustractions d'un tableau du
même document ; les deux soustractions sont exactes. Dans un cas les six valeurs du tableau concordent
avec six artefacts ; dans l'autre, deux valeurs sur quatre sont démenties par quatre fichiers sur trois
chemins d'écriture et deux exécutions. **Vérifier la soustraction aurait validé les deux.**

**Ce qu'un contrôle futur doit tester** n'est donc pas la cohérence interne d'un tableau, ni l'exactitude
d'un écart : c'est que **toute valeur dont un document dérive un autre chiffre soit appariée à
l'artefact qui la porte**, et que l'absence d'un tel artefact soit elle-même un refus. C'est la même
exigence que `champ_sans_objet_rendu_a_null` du gel 08, et que la règle du point 0 de J17 — un champ non
évalué ne doit jamais entrer dans un compte — portée cette fois aux **sources d'une dérivation**.

### 5. LA CAUSE STRUCTURELLE, PRÉCISÉE

La cause inscrite à J19 tient : rien dans le pipeline n'émet une **comparaison versionnée**, ni
**l'incertitude d'une comparaison**. Ces deux groupes en précisent la portée, et le partage est net :

> **Les écarts se rattrapent par soustraction ; les intervalles et les simulations, jamais.**

Un écart non stocké reste vérifiable, à une condition — que ses opérandes soient artefactées — et c'est
pourquoi 18 des 29 chiffres examinés ici tiennent. Un intervalle, lui, dépend d'un rééchantillonnage des
vecteurs de scores : rien ne le redonne par arithmétique. Une simulation dépend en plus d'une graine, et
sans elle **elle ne se redonne pas même en relançant**. **C'est la seconde moitié de la cause —
l'incertitude d'une comparaison — qui fait tout le dégât**, et la première n'en fait presque aucun.

### 6. UNE IMPRÉCISION D'ÉTIQUETTE, et c'en est une

L'entrée du 2026-09-30 annonce « Table complète, **à A = 0,798** ». À cette valeur, **une seule cellule
sur douze** tombe juste. À `A = 0,798352` — l'AUC artefactée — les **douze** tombent exactement, ainsi
que les trois de la table `f = g`.

**C'est un défaut de libellé, pas de chiffre**, et la distinction est entière : le calcul a utilisé la
valeur complète, les quinze résultats sont exacts, et rien de ce que la table établit ne bouge. Ce qui
est en défaut est l'étiquette, qui annonce un arrondi là où le calcul ne l'était pas — et un lecteur qui
voudrait refaire la table sur l'étiquette échouerait sur onze cellules et croirait avoir trouvé une
erreur. Consigné pour qu'il ne le croie pas.

### 7. CE QUE CET EXAMEN N'ÉTABLIT PAS

Il n'établit pas que les IC du balayage sont faux, ni que le plateau n'existe pas. Il n'établit pas que
`m` = 6,5 est le bon choix — seulement que le choix consigné découle de chiffres vérifiables, et les
deux entrées disent elles-mêmes que « ce bootstrap est un diagnostic d'ordonnancement, non l'IC du gel ».
Il n'établit pas que les chiffres de simulation du filtre sont faux : ils sont probablement justes, le
mécanisme étant arithmétique et le sens de l'effet évident — **mais « probablement juste » n'est pas
« mesuré »**, et c'est la seule chose que ce dépôt refuse de confondre. Il ne dit rien de la question de
savoir si 40 répétitions suffisaient, aucune dispersion n'étant consignée. Et il ne porte que sur ces
deux groupes : les trois autres recensés à J19 — écarts d'alertes du 08, projections déclarées, et le
§9 lui-même — ne sont pas rejugés ici.

---

## 2026-12-02 — J21. Décision 1 : le témoin bloqué est un BOGUE, corrigé. Décision 2 : le motif ne tient pas, elle n'est pas inscrite

**Décidé par Djamal Lasri, hors de toute exécution.** Aucun lancement. Le gel ne bouge pas,
`noyau.py` ne bouge pas, aucun verdict n'est réédité. Empreinte du gel inchangée :
`bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5`.

Cette entrée inscrit **une** décision sur les deux examinées. La seconde est rapportée et **non prise** :
son motif ne résiste pas à la clause qu'il invoque, et la frontière du gel veut que cela soit écrit avant
qu'une décision s'appuie dessus, non après.

### 1. DÉCISION 1 — LE TÉMOIN BLOQUÉ, ligne 2128 : BOGUE, et le motif est établi sur le gel

J18 n'avait pas pu trancher entre deux lectures, et il avait raison de ne pas forcer :
`lignes_base_triviales.traitement` dit qu'un témoin est traité « exactement comme une colonne evaluee »,
tandis que `echec_bloque_la_colonne` nomme « LA COLONNE ». Les deux lectures s'opposent **à armes égales
sur ce terrain**, et aucune des deux ne gagne par la grammaire.

**La question a donc été reposée ailleurs** : le gel permet-il qu'un lancement sorte en **code 0** quand
un témoin ne porte pas de cohérence de signe vérifiée, alors que ce témoin **peut être la barre** à
laquelle les colonnes sont comparées ? Ce n'est pas `sens_des_scores` qui répond, c'est
`jamais_de_resultat_partiel_silencieux`. Clause citée en entier, dans la forme développée que le gel lui
donne depuis la version 0.13.0 :

> `"jamais_de_resultat_partiel_silencieux": { "nature": "propriete generale du point d'entree, NON un
> controle ordonne", "regle": "S'il ne peut pas conclure, le script sort en code retour NON NUL et
> n'ecrit AUCUN verdict.json, meme tronque. Cette propriete ne s'exerce pas a un rang de la liste : elle
> vaut a tout instant de l'execution, et elle est assuree par l'enveloppe 'executer' de
> src/criblage/erreurs.py, qui refuse toute sortie en 0 sans Conclusion explicite.",
> "motif_du_deplacement": "La compter parmi les controles ordonnes laissait croire qu'elle etait
> verifiee une fois, a un moment donne. Elle est structurelle, et c'est plus fort." }`

Et la forme courte, au bloc `sorties`, qui dit la même chose :

> `"jamais_de_resultat_partiel_silencieux": "Si le script ne peut pas conclure, il sort en code non nul
> et n'ecrit pas de verdict.json tronque qui pourrait se lire comme un resultat."`

**La clause l'interdit**, et voici la chaîne, chaque maillon cité :

1. `lignes_base_triviales.regle_de_lecture` : « Une colonne in silico est comparee a la **MEILLEURE des
   cinq** lignes de base triviales du meme tour, sur la statistique sans orientation. »
2. `asymetrie_de_lecture.constat` chiffre le gonflement **déclaré** de cette barre : « Second gonflement
   […] : le choix du **MEILLEUR DES CINQ** temoins, qui est un maximum sur **cinq** variables et non la
   valeur d'une seule. »
3. `sens_des_scores.ordre_de_la_verification.regle` : la vérification « porte sur l'AUC BRUTE et
   **precede tout INTERVALLE** de confiance, **tout VERDICT** et **tout REPORT au verdict**. »
4. `echec_bloque_la_colonne` : « aucun intervalle n'est calcule, **aucune metrique secondaire n'est
   produite**, aucun verdict n'est rendu ».
5. La statistique sans orientation `max(AUC, 1 − AUC)` est **dérivée de l'AUC** et **rapportée au
   verdict**. Sur un témoin dont le contrôle a refusé, elle tombe donc sous (3) et (4) : elle ne peut pas
   être produite.
6. Un témoin sans statistique utilisable **retire une des cinq lignes du maximum** que (1) prescrit. La
   barre se formerait alors sur **quatre**, ce qui n'est **pas** la barre dont (2) déclare le gonflement
   avant tout calcul.
7. **Quatre champs sur les 62 en dépendent, et sur CHAQUE colonne** :
   `meilleure_ligne_base_triviale`, `ecart_colonne_moins_meilleure_ligne_base`,
   `depasse_la_meilleure_ligne_base_triviale`, `lecture_de_la_comparaison_aux_temoins`.
8. Donc le lancement **ne conclut plus sur aucune colonne**, et
   `jamais_de_resultat_partiel_silencieux` exige le code non nul — propriété qui « vaut **à tout
   instant** de l'exécution ».

**C'est un BOGUE au sens de `la_distinction`** : « Une correction qui rend le script CONFORME au gel est
un BOGUE. » Le gel, lu **sans le code** — le test de `comment_trancher_un_cas_douteux` — décrit déjà le
comportement visé : il ne veut pas d'un 0 sur un passage qui ne conclut pas. Rien n'est ajouté, rien
n'est retiré, aucune clause n'est réinterprétée.

**Pourquoi la lecture par `traitement` est la conservatrice, et non un choix de commodité.** Il existe une
lecture inverse, et il faut la nommer : `motif_statistique_sans_orientation` dit que la règle des témoins
est « une regle **DIFFERENTE** de celle du bloc 'sens_des_scores', **qui s'applique aux colonnes
evaluees** ». Prise au pied de la lettre, elle conduirait à ne **pas** appeler
`verifier_coherence_de_signe` sur un témoin du tout. Cette issue a été écartée, et le motif est le gel
lui-même : elle **retirerait une vérification**, ce que `comment_trancher_un_cas_douteux` règle d'avance
— « En cas de doute persistant, le cas est traite comme un AMENDEMENT — le **refus par defaut** ». La
lecture retenue ne retire rien et arrête le lancement là où le gel dit de l'arrêter. Et les deux lectures
**convergent sur le point décidé** : sous l'une comme sous l'autre, un code 0 avec un témoin non vérifié
dans le maximum n'est **aucun** état que le gel décrive.

### 2. LA CORRECTION, et ce qu'elle ne touche pas

Deux endroits, `scripts/08_valider_externe.py`, et rien d'autre :

- **`evaluer_temoin`** — sur un témoin bloqué, `statistique_sans_orientation` est rendue à **`null` avec
  son motif**, et non calculée. C'est la forme que `sorties.champ_sans_objet_rendu_a_null` impose : « UN
  CHAMP SANS OBJET EST RENDU A null AVEC SON MOTIF, JAMAIS OMIS. » Avant la correction elle valait
  `max(AUC, 1 − AUC)` sur une AUC dont le contrôle de signe avait refusé.
- **la sélection de la barre** (ex-ligne 2128) — les témoins bloqués sont **exclus du maximum**, comptés,
  et le compte fait **sortir en code non nul après l'écriture du verdict**, comme pour les colonnes
  depuis le 2026-12-01 et pour la même raison : on ne nomme pas un témoin dans un document qui n'existe
  pas. Si les **cinq** témoins sont bloqués, le tour n'a **aucune** barre : `ErreurConformite` est levée
  **avant** toute écriture — le seul cas où le verdict n'est pas écrit, et c'est la lettre de la clause.

**Aucun champ ajouté. 62 = 62** (24 par colonne, 38 par tour, mesuré). Le témoin bloqué est **nommé au
verdict** par `lignes_base_triviales`, qui porte déjà `bloquee` et `detail_rendu_par_la_fonction` : aucun
champ n'a été créé pour le dire. `src/criblage/validation/noyau.py` est **intouché** — la couche héritée
du gel 07 est verrouillée par `.claude/settings.json` depuis le 2026-12-02 et elle doit le rester ;
`verifier_coherence_de_signe` n'est pas modifiée, seul son refus est capté.

**AUCUN CHIFFRE CONSIGNÉ NE CHANGE**, et ce n'est pas une estimation : les **dix** témoins des deux
verdicts de référence portent `coherence_de_signe.verifiee = true`. Aucun n'est bloqué. La frontière
`ce_que_cette_frontiere_n_autorise_pas` n'est donc **pas engagée** par cette correction. C'est le cas que
J18 avait nommé « voisin **non réalisé** », et il l'était bien.

### 3. L'ÉPREUVE, sans lancer — fonctions corrigées seules, vraies valeurs de R1

Trois cas, sur les vecteurs de scores réels lus par `preparer_tour(gel, "R1")`. Aucune écriture, aucun
`verdict.json`, aucun registre touché.

| cas | appel | rendu | concordance |
|---|---|---|---|
| **colonne bloquée** `desolv_best_par_residu@classeur` | `evaluer_colonne` | AUC `0.5043478260869565`, `bloquee=True`, `motif_blocage='incoherence_de_signe'`, IC `None`/`None`, secondaires `None` | **AUC identique au verdict consigné** |
| **colonne évaluée** `vdw_mean@classeur` | `evaluer_colonne` | AUC `0.6942028985507246`, `bloquee=None`, `ic95_bas=0.5057971014492754`, secondaires produites | **AUC et IC identiques au verdict consigné** |
| **témoin porteur d'un dictionnaire de blocage** | `evaluer_temoin` | `bloquee=True`, `verdict_colonne='SANS_VERDICT'`, **`statistique_sans_orientation = None`** avec son motif | avant correction : `max(0.504348, 0.495652) = 0.504348` |

Le témoin de blocage n'est pas inventé : c'est le **vecteur de scores réel** de la colonne bloquée de R1,
présenté comme témoin. C'est le seul vecteur du dépôt qui fasse refuser le contrôle, donc le blocage est
**mesuré et non simulé**.

Et la sélection de la barre, sur les cinq témoins consignés de R1 plus ce témoin bloqué :

- les cinq sains : `longueur_sequence` 0,811450 · `fraction_aromatique` 0,707983 ·
  `fraction_chargee` 0,629202 · `fraction_hydrophobe` 0,599790 · `charge_nette_ph7` 0,525735 ;
- barre sur les cinq sains = `longueur_sequence` à **0,811450**, **inchangée par la correction** ;
- avec le témoin bloqué, **code corrigé** : exclu du maximum, barre `longueur_sequence` 0,811450,
  `total_temoins_bloques = 1` → **la branche de sortie non nulle est prise** ;
- cinq témoins bloqués : `utilisables = 0` → `ErreurConformite` **avant** toute écriture.

**Une observation de l'épreuve, et il faut l'écrire parce qu'elle corrige une idée fausse que j'aurais pu
laisser passer.** Sur **ces** valeurs-là, l'ancien code n'aurait **pas** retenu une mauvaise barre :
0,504348 perd contre 0,811450. Le défaut n'était donc pas que la barre de R1 soit fausse — **elle ne
l'est pas** — mais que rien n'empêchait qu'elle le soit, et que le code sortait en **0** dans les deux
cas. Le cas qui mord est arithmétique et non mesuré, et il est dit ici comme **dérivation** : un témoin
fortement inversé, d'AUC 0,15, échoue au contrôle **et** porte `max(0,15 ; 0,85) = 0,85` — il
**deviendrait** la barre, au-dessus de 0,811450, sur une AUC dont le sens est refusé. Aucun témoin du
dépôt n'est dans ce cas ; **c'est pourquoi la correction ne répare pas un chiffre, elle ferme une
porte.**

### 4. DÉCISION 2 — LIGNE 1724 : LE MOTIF NE TIENT PAS, ET ELLE N'EST DONC PAS INSCRITE

Le motif proposé était que `ce_que_cette_frontiere_n_autorise_pas` énumère « une AUC, un effectif ou un
verdict deja consigne », et que le compte de la ligne 1724 n'est **aucun des trois**. Clause citée en
entier, **deux phrases, et c'est leur articulation qui décide** :

> `"ce_que_cette_frontiere_n_autorise_pas": "Elle n'autorise pas a qualifier de bogue une correction qui
> change un chiffre rapporte. Si une correction d'implementation modifie une AUC, un effectif ou un
> verdict deja consigne, elle est datee au journal AVEC l'ancien et le nouveau chiffre, et l'ancien n'est
> pas efface."`

**L'argument tient contre la seconde phrase, et échoue contre la première.**

Il tient contre la seconde, et il faut le créditer : « effectif » a bien dans ce dépôt le sens fixe des
quatorze, que le gel pose lui-même en nommant ce qui est « verifiable **sans calculer** — les quatorze
effectifs, les 26 et 50 colonnes resolues et orientees, les 63 champs ».
`r1_n_colonnes_auc_ponctuelle_au_dessus_du_seuil_detectable` **dépend d'AUC** : il n'est par construction
pas vérifiable sans calculer, donc il n'est pas un des quatorze. Ce n'est pas une AUC non plus, ni un
verdict — `verdict_colonne` ne prend que `SEPARATION_ETABLIE`, `NON_ETABLIE`,
`BLOQUEE_INCOHERENCE_DE_SIGNE`, `SANS_VERDICT`. **Les trois termes de l'énumération sont écartés
correctement.**

**Mais la première phrase ne comporte aucune énumération** : « Elle n'autorise pas a qualifier de bogue
une correction qui change **un chiffre rapporte**. » Et c'est **elle**, non la seconde, qui porte
l'interdiction de **qualification**. La seconde commence par « **Si** » : elle ajoute une obligation de
tenue pour trois classes, elle ne restreint pas la portée de la première. Si la seconde définissait la
première, elle serait écrite « c'est-à-dire » ou « à savoir ».

Or le compte **est** un chiffre rapporté, sans discussion possible : il figure nommément dans les 62 de
`sorties.champs`, il est écrit dans `verdict.json`, et il y vaut **2**. La correction le porterait à
**1**. Elle change donc un chiffre rapporté, et la première phrase interdit de l'appeler un bogue.

`comment_trancher_un_cas_douteux` tranche d'ailleurs le reste d'avance, et contre la correction : « En
cas de doute persistant, le cas est traite comme un **AMENDEMENT** — le refus par defaut ». Et un
amendement après le gel est interdit par `la_distinction`.

**La décision 2 n'est donc pas inscrite, et la ligne 1724 n'est pas corrigée.** La prendre aurait été la
prendre **contre le texte** du gel, et le dire après l'avoir prise n'aurait rien valu.

### 5. CE QUE L'EXAMEN DE LA LIGNE 1724 ÉTABLIT QUAND MÊME, et qui n'est pas une décision

Le refus porte sur la **correction**, pas sur le **constat**. Le constat, lui, est mesuré, et il se
consigne sans rien changer au code :

`puissance.regime_de_r1_sans_verdict.ce_que_r1_rapporte_en_plus` définit le champ en ces termes : « **Le
nombre de colonnes de R1 dont l'AUC PONCTUELLE depasse 0,677** ». Mesuré sur le verdict de référence de
R1, seuil `0.6769` :

| lecture | valeur |
|---|---|
| compte **consigné** au verdict | **2** |
| recalcul de la ligne 1724 **telle qu'elle est écrite** | **2** |
| « AUC ponctuelle > seuil », **les mots du gel** | **1** |
| champ évalué seulement, correctif proposé | **1** |

Une seule colonne de R1 dépasse 0,6769 : `vdw_mean@classeur`, à 0,694203. La seconde que le compte
retient est `desolv_best_par_residu@classeur`, **la colonne bloquée** : son
`auc_sous_le_seuil_detectable` est à `null` — comme `champ_sans_objet_rendu_a_null` l'exige — et
`not None` est vrai, de sorte qu'elle entre dans le compte **par véracité de Python et non par mesure**.
Son AUC est 0,504348, **très au-dessous** du seuil.

**Deux lectures indépendantes donnent 1, et aucune ne donne 2.** Les mots du gel et le correctif proposé
convergent, et c'est ce qui rend le constat solide : le **2 consigné ne satisfait pas la définition que
le gel donne lui-même du champ**. C'est inscrit ici, l'ancien chiffre et le nouveau côte à côte, et
l'ancien n'est pas effacé — la forme même que la seconde phrase de la frontière prescrit, appliquée
volontairement alors qu'elle n'y oblige pas.

Il faut noter la limite de cette convergence, parce qu'elle n'est pas générale : les deux lectures
**divergeraient** sur une colonne bloquée dont l'AUC dépasserait le seuil — les mots du gel la
compteraient, le correctif ne la compterait pas. Ce cas **ne se présente pas** sur R1, et il n'est pas
tranché ici.

### 6. UNE DÉRIVE CONSTATÉE EN PASSANT, qui n'ouvre rien

`ce_que_le_gel_ne_dit_pas` affirme « **52 fonctions definies, 52 atteignables** depuis `principal()` ».
Le script en porte aujourd'hui **55**, toutes atteignables, zéro morte. Mesuré par commit : 52 au gel
(`52223f4`, version 0.15.0), puis 53, 54, 55 au fil des quatre commits de correction de bogues du
2026-12-01, tous déclarés comme tels. **La propriété tient** — aucune fonction morte, c'est ce que la
phrase voulait garantir — **le nombre a dérivé**, et il ne peut pas être mis à jour puisque le gel est
figé. La correction de ce jour n'ajoute **aucune** fonction : 55 avant, 55 après.

C'est la classe de défaut recensée à J19 et J20, vue cette fois **dans le gel** et non dans les
documents. **Ce n'est pas une quatrième décision** et ce n'en ouvre pas : c'est noté pour qu'un lecteur
qui recompte ne croie pas avoir trouvé une incohérence du corps.

### 7. CE QUI N'EST PAS TRANCHÉ

**Trois décisions restaient ouvertes, il en reste UNE, et le compte mérite d'être dit exactement** :

1. **Le témoin bloqué, ligne 2128** — **TRANCHÉE ce jour** : bogue, corrigée, éprouvée.
2. **La ligne 1724** — **REFUSÉE ce jour**, et donc **fermée comme décision** : c'est un amendement, et
   un amendement sur gel gelé est interdit. Ce qui subsiste n'est pas une décision mais une **réparation
   hors de ce protocole** : le champ reste tel quel, démenti au journal comme ici, et sa remise en
   conformité relève d'un **protocole 09 successeur** — la voie que
   `ce_qui_cede_et_ce_qui_ne_cede_pas` prévoit, « c'est **le lancement** qui s'arrête, pas le gel qui
   cède ».
3. **Le sort du §9 de `REPRISE.md`** — **la seule décision encore ouverte**, inchangée, les trois issues
   énumérées à J19 restant ouvertes sans qu'aucune soit choisie.

**ET PAS DE RELANCE DE R1**, pour une raison qui est elle-même un résultat : la correction ne changeant
aucun chiffre, un cinquième verdict ne différerait du quatrième que par `git.commit` — et il porterait
le **même `sha256_code`**, puisque le périmètre de cette empreinte ne couvre pas `scripts/` (c'est la
limite **(b)** de la clôture du 08), de sorte que créer deux verdicts **indiscernables par leur propre
provenance** aggraverait cette limite pour rien. **Le verdict J16 reste la référence de R1.**

Le §9 et le §6 de `REPRISE.md` ne sont pas touchés. Aucun verdict n'est réédité. Le prochain lancement
de R1 relève d'une déclaration à écrire, et il n'est pas anticipé ici.

### 8. VÉRIFICATIONS

| contrôle | résultat |
|---|---|
| `verifier_gel_08.py` | **code 0** — 51 clés de premier niveau déclarées, toutes présentes |
| `verifier_historique_gel_08.py` | **code 0** — 15 versions, aucune disparition non justifiée |
| `verifier_colonnes_08.py` | **code 0** |
| `verifier_populations_08.py` | **code 0** — tous les effectifs reproduits exactement, **les quatorze inchangés** |
| `eprouver_controles.py --leger` | **code 0** — **22/22** contrôles se comportent comme prévu |
| garde d'immuabilité | **verte** — le fichier de gel n'a pas changé depuis le gel |
| empreinte du gel | `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` — **identique** |
| `verifier_champs` | **62 produits = 62 attendus**, 24 par colonne + 38 par tour |
| graphe d'appels | **55 définies, 55 atteignables, zéro morte** |
| `git diff -- protocoles/ src/criblage/` | **vide** |
| `git diff -- src/criblage/validation/noyau.py` | **vide** |

`eprouver_controles.py` a tourné en **mode léger** : le §6 et le §3 n'y sont **pas** éprouvés, et le dire
fait partie du résultat.

---

## 2026-12-03 — J22. Décision du 2026-12-02 : le sort du §9 est tranché par l'ISSUE (ii), annoter comme non mesuré

**Décidé par Djamal Lasri le 2026-12-02, hors de toute exécution.** Aucun lancement. Le gel ne bouge pas,
`noyau.py` ne bouge pas, aucun verdict n'est réédité. Empreinte du gel inchangée : `bd313079…`.

**Une note de tenue, parce que c'est la classe de défaut que ce registre corrige depuis J19 :** la
décision est datée du **2026-12-02**, l'inscription et l'annotation sont faites le **2026-12-03**. Les
deux dates sont portées plutôt que confondues, et les notes posées dans `REPRISE.md` portent la date de
leur écriture, non celle de la décision qu'elles citent.

### 1. LA DÉCISION

Des trois issues énumérées à J19, c'est **(ii)** qui est retenue : **retirer au constat son statut
d'établi et l'annoter comme non mesuré**, sans effacer ni les chiffres ni les phrases.

### 2. LE MOTIF, et il porte sur ce qui distingue les trois issues

**Pourquoi pas (iii) — laisser et démentir au journal seulement.** L'issue (iii) est le traitement
réservé à ce qui **ne peut pas être corrigé**, et les trois précédents du dépôt le montrent : l'exemple
du **§11 du gel**, où la clause contrariée est maintenue parce qu'un gel opposable ne se réécrit pas ; le
**remède hérité du 07**, figé depuis le 2026-09-25 ; et la **ligne 1724**, refusée hier parce que la
corriger serait un amendement sur gel gelé. Dans ces trois cas le démenti au journal est tout ce qui
reste. **Le §9 n'est dans aucun de ces cas** : c'est de la prose éditable, dans un fichier qui n'est ni
gelé ni opposable, et dont la discipline propre est d'annoter. Appliquer (iii) à un texte qu'on peut
annoter serait emprunter à la contrainte une excuse qu'elle ne donne pas.

**Et une raison qui n'existait pas avant hier.** Depuis l'annotation du **§7 et du §10** le 2026-12-02,
laisser le §9 intact ne serait plus une abstention : ce serait produire **exactement la contradiction
interne que J19 a retirée du §11**. Des affirmations non soutenues annotées d'un côté, **la plus lourde
de toutes non annotée** de l'autre — celle qui a justifié l'abandon d'une étape entière. Cela se lirait
comme une **annotation sélective**, et une annotation sélective est pire qu'aucune : elle fait croire que
ce qui n'est pas annoté a été vérifié.

**Pourquoi pas (i) — mesurer pour de vrai sur le sous-échantillon 3:1.** Cette issue ne se referme pas,
elle **rejoint le protocole 09**. Elle demande du **code qui n'existe pas** — J19 l'a établi : ni
`src/criblage/validation/incertitude.py:163` ni
`src/criblage/validation/metriques_reglage.py:127` ne prennent deux vecteurs de scores sur les mêmes
parentes, et aucune ne rend une différence. Et elle produirait une mesure de **portée déclarée moindre**
que celle que le §9 bis exige : 1 532 parentes à 3:1 et 2 000 réplicats, là où la règle qui décide porte
sur 21 046 parentes à 54:1 et 10 000 réplicats. Mesurer au rabais la grandeur dont dépend une décision
déjà prise serait du travail dont le résultat ne pourrait rien conclure.

### 3. CE QUI EST ÉTABLI, ET LE PARTAGE EXACT — le §9 est MIXTE

C'est le point que l'annotation doit porter sans glisser, et il a été remesuré ce jour, par chemin
explicite sous `data/` et `resultats/`.

**Les quatre AUC du tableau : deux concordent, deux sont contredites.**

| | document | artefacts | |
|---|---|---|---|
| vina | 0,798696 | 0.798696 | **CONCORDE** |
| vinardo | 0,786087 | 0.786034 | **CONTREDITE** |
| consensus, moyenne des rangs | 0,803317 | 0.803301 | **CONTREDITE** |
| consensus, scores centrés-réduits | 0,802597 | 0.802597 | **CONCORDE** |

Les valeurs d'artefact sont portées par **quatre fichiers, sur trois chemins d'écriture et deux
exécutions** (J19). Les deux divergences ne sont donc pas « non soutenues » : elles sont **contredites**.

**Les quatre estimations ponctuelles : TROIS empoisonnées, UNE saine.** Par la règle de la cinquième
catégorie inscrite à J20 — un chiffre dérivé est sain si sa source concorde, empoisonné si sa source est
démentie — et le partage est **inégal**, ce que J19 n'avait pas détaillé :

| différence | écrite | depuis les artefacts | statut |
|---|---|---|---|
| consensus (rangs) − vina | +0,00462 | +0,004605 | **empoisonnée** (source `rangs` démentie) |
| consensus (centrés) − vina | +0,00390 | +0,003901 | **SAINE** — les deux sources concordent |
| vinardo − vina | −0,01261 | −0,012662 | **empoisonnée** (source `vinardo` démentie) |
| entre les deux variantes | +0,00072 | +0,000704 | **empoisonnée** (source `rangs` démentie) |

La deuxième est **mieux que dérivable** : `data/rescoring_execution.log` l'émet **littéralement**, à
`+0.003901`. La première y figure aussi, mais à `+0.004605` — c'est-à-dire **pas** la valeur écrite au
document, et l'écart est exactement celui qu'un tableau démenti produit.

**Les quatre intervalles : jamais calculés.** Zéro occurrence dans l'historique toutes branches, aucun
fichier jamais supprimé, aucun code n'existe. C'est la **troisième** catégorie, la seule qu'aucune
arithmétique ne rattrape — et c'est sur eux **seuls** que repose « aucune des quatre différences n'est
distinguable de zéro ».

**Et ce qui TIENT dans le même §9, mesuré et concordant** : Spearman **0,83602**, Kendall **0,65046**,
même pose retenue **46,9 %**. Le code existe — `scripts/05_rescorer.py:337-373`, `spearmanr`,
`kendalltau`, `fraction_meme_pose_retenue` — et `data/rescoring_execution.log` les porte aux trois
valeurs exactes. **Le §9 n'est pas faux en entier, et l'annotation ne doit pas le laisser croire.**

**Deux chiffres du §9 qu'aucun artefact ne porte, et le motif du refus de provenance.** L'erreur type
marginale **0,0145** et la similarité au plus proche voisin **0,6775** ne sont portées par aucune sortie
du pipeline. Les seules correspondances trouvées sous `data/` sont **fortuites et refusées comme
provenance**, au même titre que `destress_binder_only.csv` l'avait été à J20 : une colonne DeStress d'un
jeu d'entrée tiers, un identifiant ChEMBL, des coordonnées de conformère. Une correspondance de chiffres
dans un jeu qu'on n'a pas produit n'est pas une mesure.

### 4. CE QUE LE GEL 08 PREND AU §9, et qui n'est pas touché

Deux renvois externes entrent dans le §9, **tous deux dans le protocole 08 gelé** :
`protocoles/08_validation_externe.gel.json:439` et `protocoles/08_validation_externe.md:417`. Ils y
prennent **une seule chose** : « le gel 07 enseigne que la comparaison pertinente est alors **appariée** ».

**C'est le principe d'appariement, et il n'est pas parmi les chiffres non soutenus.** Il ne dépend
d'aucune des quatre différences ni d'aucun intervalle : c'est un argument de méthode, et le gel 08 s'en
sert précisément pour **déclarer qu'il n'impose pas** de test apparié. L'annotation du §9 ne l'atteint
donc pas, et **le gel n'a rien à réexaminer**. Ce qui serait atteint, si on allait plus loin, est la
phrase voisine qui chiffre l'erreur type marginale à 0,0145 — non portée, voir ci-dessus — mais le gel
**ne la cite pas**.

Le troisième renvoi externe, celui de `protocoles/08_validation_externe.gel.json:398` et de
`protocoles/08_validation_externe.md:347`, vise le **§9 ter** et non le §9 : il n'est pas concerné.

### 5. CE QUE L'ANNOTATION N'ÉTABLIT PAS

Elle n'établit pas que les quatre différences soient distinguables de zéro. **C'est même l'issue
attendue** : le §9 bis portait avant tout calcul la prédiction d'un IC ≈ [+0,0020 ; +0,0072], donc
distinguable mais sous le seuil d'ampleur, et le §12 interdit de confondre « non mesuré » avec « faux ».
Elle n'établit pas que l'abandon de l'étape 6 fût erroné — **elle établit qu'il n'est pas justifié par ce
qui est inscrit**, et c'est tout ce qu'on sait, comme J19 le disait déjà.

Elle n'établit rien non plus sur le **§9 ter**, le **§10** et le **§9 bis** eux-mêmes, qui ne sont pas
rejugés ici : le §9 bis **déclare** sa règle sans prétendre l'avoir mesurée, et cette déclaration-là est
tenue.

### 6. CE QUI RESTE

**Aucune décision ouverte sur ce point.** Les trois de la clôture du 08 sont désormais toutes
instruites : la ligne 2128 tranchée le 2026-12-02, la ligne 1724 refusée le même jour comme amendement,
le sort du §9 tranché ici. Ce qui subsiste n'est plus une décision mais une **réparation hors de ce
protocole** : la mesure appariée de l'issue (i) et la remise en conformité du champ de la ligne 1724
relèvent l'une et l'autre d'un **protocole 09 successeur**, et ni l'une ni l'autre n'est engagée.

Le **§7** et le **§10** restent tels qu'annotés le 2026-12-02. Aucun verdict n'est réédité, et le
verdict J16 reste la référence de R1.

### 7. CE QUI A ÉTÉ ÉCRIT DANS `REPRISE.md`, et deux renvois redressés au passage

Les deux notes sont posées, l'une sous le tableau du §6 et l'autre dans le §9, et **rien n'est effacé** :
la cellule « 6 — consensus » est remplacée mais **conserve mot pour mot** sa formule d'origine, « n'a pas
d'objet démontré ». C'était nécessaire et non décoratif — **l'entrée J19 cite cette cellule verbatim**
(`journal/decisions.md`, §2 de l'entrée du 2026-12-02 sur le §9), et l'effacer aurait fait glisser ce
renvoi.

Et **deux renvois internes, antérieurs à cette édition**, ont été redressés : ils pointaient vers le §9
pour du contenu qui est au **§9 ter**. Dormants jusqu'ici, l'annotation du §9 les rendait nuisibles — un
lecteur qui les suivait tombait sur une section annotée et pouvait croire l'annotation applicable aux
sorties de `biais.py`, qui sont mesurées et concordantes.

- La cellule `biais.py` de la table des modules de l'étape 7 : « §9 » → « **§9 ter** ». Les trois sorties
  qu'elle nomme y sont toutes — AUC pondérée par grappe 0,782883, similarité au plus proche voisin
  0,6775 / 0,2003 / +0,4772, et les 251 grappes de Butina pour 383 actifs.
- La phrase du §9 ter « Ce qui l'explique, **mesuré au §9** » : le renvoi est **supprimé**, non
  renuméroté, et remplacé par « mesuré à **ce passage** ». Le motif du choix : « §9 ter » aurait été un
  renvoi d'une section vers elle-même, et surtout il aurait été **faux dans le même sens** — ces trois
  chiffres ne sont établis nulle part ailleurs dans le fichier, ils n'apparaissent que dans cette phrase.
  Aucune des deux sections ne les porte « ailleurs » ; c'est le **passage de l'étape 7** du 2026-10-05
  que le §9 ter décrit qui les a produits, `biais.py` en étant un module. Le renvoi ne désignait donc
  aucun lieu : la bonne forme était de ne pas en mettre.

**Correction de renvoi seulement** : aucun chiffre ne change, aucune section n'est ajoutée, aucune
numérotation ne bouge. Vérifié après édition, répertoires nommés explicitement : les quatre renvois
internes vers le §9 nu désignent tous du contenu du §9, et **aucun** ne désigne du §9 bis ni du §9 ter.

---

## 2026-12-08 — Les 133 occurrences de `/home/xilos` ne sont pas corrigées, et le motif

**Constat.** Un audit de l'historique complet avant publication — 112 commits, 497 blobs — relève
133 occurrences du chemin absolu `/home/xilos` dans 45 fichiers suivis : `CLAUDE.md`, `REPRISE.md`,
18 `MANIFESTE.json` et 24 `rapport.json`. L'ensemble des chemins de blobs de l'historique est
exactement celui de `HEAD` : aucune de ces occurrences ne dort dans un commit ancien, et aucun
fichier n'a jamais été supprimé.

**Décision : ne pas les corriger.** Deux motifs, et le second est le contraignant.

Le premier : le dépôt sera publié sous le nom de son auteur, avec son ORCID
`0009-0009-2375-5346`, et le courriel de
l'auteur est porté par les 112 commits. Le nom d'utilisateur `xilos` ne divulgue donc rien de plus
que la paternité du dépôt elle-même, qui est revendiquée et non subie.

Le second : l'essentiel de ces occurrences est dans des fichiers **empreintés et cités** par
`journal/citations_article.md` et par l'article en préparation. Les éditer invaliderait ces
empreintes — c'est-à-dire échangerait une divulgation nulle contre la rupture de la chaîne de
vérifiabilité que le pont existe pour tenir.

**Ce que cette décision ne dit pas.** Elle ne porte que sur `/home/xilos`. L'audit n'a trouvé dans
l'historique complet ni secret, ni jeton, ni courriel de tiers réel, ni fichier d'un autre projet.
Elle ne porte pas non plus sur les identifiants de designs redistribués sous
`resultats/validation_externe/adaptyv_egfr/`, dont `PROVENANCE.md` traite séparément.

---

## 2026-12-10 — Procédure de succession d'un protocole gelé

**Décision.** Une procédure générale de succession est écrite :
`protocoles/00_succession.md`, version 1.0.0. Elle est tirée de la seule
succession que ce dépôt ait exécutée, 07 vers 08, et généralisée.

**Motif.** Aucun protocole 09 ne peut s'ouvrir sans elle. La succession 07
vers 08 s'est faite sans règle écrite : la règle a été relue sur son
résultat, après coup. Un deuxième successeur n'aurait pas eu ce
résultat à relire.

**Portée.** Le point 7 du §3 demande que les protocoles gelés
entrent dans la liste de refus de l'outil au moment du gel. Les deux
protocoles déjà gelés, 07 et 08, y sont entrés par une conversation du
10 décembre 2026, pas par la procédure. Le point 7 ne vaut donc que
pour les gels futurs : les deux protocoles gelés sont protégés en
fait, non par la voie que la procédure institue.

**Empreinte propre.** La procédure ne porte pas de fichier `.sha256`, à la
différence d'un protocole gelé, et ce n'est pas un oubli : une
empreinte que rien ne relit ne vaut pas mieux qu'une règle non écrite.
Son empreinte est inscrite dans le gel de chaque successeur, où le
vérificateur de ce successeur la relit. La version l'accompagne pour
le lecteur sans être contrôlée : seule l'empreinte l'est.

**Fichier de permissions local.** `.claude/settings.local.json` portait des
règles que `.claude/settings.json` porte déjà. Elles en sont retirées.
Un fichier local n'est pas opposable : il ne part pas avec le dépôt,
il peut diverger en silence, et un lecteur qui compare les deux ne
sait plus laquelle fait règle. Il reste une règle propre au poste.

---

## 2026-12-11 — Inventaire de ce qu'un protocole 09 devrait déclarer (lecture seule)

**Statut.** Lecture seule, aucune décision. `git diff` vide sur `protocoles/`,
`src/criblage/` et `resultats/`. Le présent commit n'ajoute, hors journal, que le
script de mesure cité plus bas.

**Constat.** Les quatre limites ouvertes du §0.2 de `REPRISE.md`, la ligne 1724 et
les décisions (b) et (c) refusées à J10 sont, pour la plupart, des silences du gel
plutôt que des interdits : le gel nomme une chose sans l'avoir définie, ou deux de
ses clauses se contredisent. Combler un silence après avoir vu les chiffres est le
même acte que changer une décision, et la frontière du gel retient l'un comme
l'autre. Un successeur les lève en les déclarant avant tout calcul.

| ce qu'un 09 devrait faire | points |
|---|---|
| déclarer ce que le 08 tait | (a), (b), ligne 1724, J10 (b), J10 (c) |
| allonger la liste des champs | (d), 62 → 67 noms, valeurs déjà portées par les témoins |
| toucher un module hérité | (c), libellé du contrôle de signe dans `noyau.py` |
| écrire un vérificateur qui exécute la règle d'héritage | §6 de `protocoles/00_succession.md`, absent du 08 |

**La classe de `sha256_code` compte au moins deux champs.** Sur les 62 noms de
`sorties.champs`, 47 n'apparaissent comme mot entier ni dans le gel hors de cette
liste, ni dans `protocoles/08_validation_externe.md`. Ce compte se lit dans les deux
sens : un nom cité n'est pas défini pour autant, et un nom absent peut désigner une
grandeur que le gel définit sans la nommer. Vérifié : aucun bloc ne décrit ce que
couvrent `sha256_code` et `versions_logiciels` — termes cherchés dans tout le gel
hors de `sorties.champs`, sous-chaîne, casse ignorée, et écrits ici sans accents
parce que c'est sous cette forme qu'ils ont été cherchés dans un gel sans accents :
`logiciel` et `empreinte_arborescence` sont absents du gel ; `conda` y paraît 23
fois, toutes à l'intérieur de « secondaire », aucune réelle ; `commits` une fois, à
`gel_conditions_remplies.completude_etablie_contre_l_historique`, sur les treize
commits du gel et non sur ceux d'une source ; `perimetre` quatre fois, dont deux à
`regle_decision.perimetre`, aucune sur une empreinte ; `sha256` onze fois, dont
aucune ne nomme `sha256_code` ; `environnement`, `paquet` et `bibliotheque` à
`heritage.lecture_du_classeur_xlsx`, `lignes_base_triviales.dependances` et
`redondance_du_jeu.mesure_ajoutee.definition`, qui contraignent l'environnement —
« Bibliotheque standard uniquement. Aucune installation. » — sans dire quelles
versions un champ enregistre ; `dependance` huit fois, toutes sur des dépendances
entre colonnes ou entre lignes de base. Leur périmètre vit seulement dans le code.
Pour `sha256_protocole` et `commits_sources`, la réserve ci-dessus joue : le gel
définit la grandeur sans nommer le champ — le contrôle d'entrée de rang 3 pour
l'un, `jeux.sources_autorisees` et `regle_epinglage` pour l'autre. Un 09 aurait
quand même à les attacher à leur nom. Non vérifié : que les 43 autres soient tous
définis en substance. Deux groupes l'ont été à titre d'exemple (`auc`, `ic95_bas`,
`ic95_haut`, `verdict_colonne` ; `n_liants`, `n_non_liants`,
`population_reelle_de_la_colonne`, les `redondance_*` et les `n_exclus_*`), pas un
par un.

**Le motif consigné pour (b) à J15 et J17 n'est pas le bon ; le refus tient.** J15
et J17 refusent d'étendre le périmètre de `sha256_code` parce que cela
« changerait la valeur d'un champ » figé. Or la valeur de `sha256_code` change
légitimement chaque fois que `src/criblage` change : ce ne peut pas être elle que le
gel fige. Le gel fige l'existence et le nom du champ ; son périmètre n'est écrit
nulle part. Le refus tient pour une autre raison : fixer ce périmètre après coup
serait l'écrire en voyant ce qu'il arrange.

**Le motif consigné à J10 (c) est contredit par le texte du gel ; le refus tient.**
J10 (c) refuse le `null` motivé parce que `cas_nommes` ne nomme que deux cas. Or
`sorties.champ_sans_objet_rendu_a_null.vaut_pour_tout_champ_futur` écrit : « La
regle vaut pour TOUT champ futur sans objet, et non pour les seuls cas nommes
ci-dessous. » Le nom de la clé laisse un doute sur sa portée ; son texte exclut que
`cas_nommes` soit exhaustif. Le refus tient pour une autre raison : savoir si la
sensibilité d'une colonne bloquée est sans objet dépend de ce qu'est une lecture de
sensibilité, que le gel ne dit pas.

**Trois points dépendent d'une même question.** À quoi sert une lecture de
sensibilité, et sur quel verdict porte-t-elle à chaque tour ? La réponse fixerait la
forme de la lecture (a), la portée du contrôle de signe sous cette lecture
(J10 (b)) et les cas où elle est sans objet (J10 (c)). J10 (b) en donne déjà un
motif reconnu solide : « une lecture de sensibilité éprouve un verdict, elle n'en
rend pas et n'en annule pas ».

**Ce que la mesure suggère pour un 09.** Que son gel cite chaque nom de
`sorties.champs` dans le bloc qui le définit, et que cette condition soit contrôlée
avant le gel par le script ci-dessous : un nom à zéro occurrence y serait alors un
défaut détecté, non un silence.

**Réserve sur la ligne 1724.** Que ce défaut soit le seul de sa classe repose sur le
recensement de J18, qui écrit « Recensé exhaustivement : **74 occurrences** de
`sum`, `len`, `any`, `all`, `min`, `max` et `.count` » sans dire par quel moyen.
Aucun script ne l'accompagne : le commit `f60f25f`, qui porte J17 et J18, ne touche
que `journal/decisions.md`. Ce recensement n'est donc pas reproductible en l'état.
L'inventaire compte la ligne 1724 comme un cas connu, non comme le seul.

**Hors 09.** La relance de R1 sous le 08, que J15 laisse comme « une décision à
part » : les corrections de J14 étant des bogues, elle relève du 08.

**Mesure.** `scripts/compter_champs_non_definis.py`, d'empreinte
`01237a35f0085e1aa8658db7ff233ac413c2459441fd5836a8ef6ae90abc7629`, ajouté par le
présent commit, lecture seule, refus en code 2 si `sorties.champs` ne compte pas 62
noms. Mesure faite sur le gel 08 d'empreinte
`bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` et sur
`protocoles/08_validation_externe.md` d'empreinte
`739287bde15e61387cb308f1018b22a324d1c8591dd90bd46a41556fb5d898fe`.

## 2026-12-17 — Le jeu de la référence héritée est identifié et non comparable : la prémisse de la ligne 20 tombe, le point ouvert de la ligne 132 est tranché

**Ce qui est établi.** La table de curation du projet antérieur, fichier privé
`manuscrit/manuscrit_curation_donnees.md` section 2.2.5, donne la composition du jeu
sur lequel 0,695 et 0,490 ont été mesurés. Pour l'acétylcholinestérase : structure
PDB 4EY7, 110 actifs et 106 inactifs, les uns et les autres extraits de ChEMBL sous
les seuils de sa section 4.1, « sélectionnés par tirage aléatoire à graine fixée dans
chaque classe d'activité, sans autre filtrage ». Pour la cruzaïne : PDB 1AIM, 115 et
81, mêmes seuils.

**Ce qui tombe.** La ligne 20 fonde le déclassement des deux références sur ce que
« l'identité du jeu d'actifs et de leurres ayant servi à les produire n'est pas
établie ». Cette prémisse ne tient plus.

**Ce qui ne change pas.** Le verdict tient, et pour un motif plus fort que celui
d'origine. Les négatifs du jeu hérité sont des composés dont l'inactivité est
mesurée, en rapport proche de un pour un avec les actifs. Ceux que DUD-E distribue
sont des leurres calculés pour présenter des propriétés voisines et une topologie
différente, appariés à chaque actif par dizaines. Deux AUC établies sur des jeux
ainsi constitués ne mesurent pas la même chose. Le statut `a_verifier`,
`opposable: false` des deux cibles est donc conservé, mais il cesse de reposer sur
une ignorance pour reposer sur une incompatibilité constatée.

**Le point de la ligne 132, tranché.** Cette ligne demandait : « DUD-E annonce 80,67
pour `aces`, quand la référence du pipeline antérieur est 0,695. Si le jeu est bien
le même, le chiffre à battre pourrait être discuté. » Le jeu n'est pas le même :
source, mode de constitution et nature des négatifs diffèrent tous les trois. La
question de savoir si viser 0,695 reviendrait à viser bien en dessous de 80,67 ne se
pose donc pas, les deux nombres ne portant pas sur le même jeu. Le point est clos.

**Ce qui a été écrit.** La ligne 15 de `CLAUDE.md` affirmait que le jeu « n'est pas
identifiable ». Elle est remplacée par un énoncé qui en donne la composition et le
motif réel de non-comparabilité. Aucun autre fichier du dépôt n'affirmait l'inverse :
`protocoles/07_validation.md` ligne 37 se borne à déclarer les valeurs abandonnées
comme critère et conservées comme repères, ce qui reste exact.

**Pourquoi les lignes 20 et 132 ne sont pas réécrites.** Elles consignent ce qui a
été décidé à leur date et sur la base alors disponible. Les corriger sur place
effacerait le fait qu'à cette date la composition du jeu n'avait pas été reprise, et
ferait de ce journal un état courant plutôt qu'un registre. La présente entrée les
supersède sans les toucher.

**Mesure.** Aucune. La composition est lue dans un fichier du projet antérieur, hors
de ce dépôt ; elle est citée et non redistribuée. Aucun script n'accompagne la
présente entrée.

## 2026-12-17 — Les métadonnées de citation publiées sous DOI pointaient vers un dépôt inexistant, et aucun contrôle en place ne pouvait le voir

**Le défaut.** `CITATION.cff`, champ `repository-code`, et `REUSE.toml`, champ
`SPDX-PackageDownloadLocation`, portaient `https://github.com/xilos66/screening-provenance`,
nom de travail antérieur au renommage du dépôt en `criblage`. L'adresse rend 404 au
2026-12-17. La correction existait dans la copie de travail sans avoir été committée ;
sa date n'est pas établie. Les deux champs sont corrigés dans l'historique par le
commit `0b943b1`.

**Ce qui est archivé.** Le défaut figure dans la release `v1.0.0` du 2026-12-14, donc
dans l'archive Zenodo de DOI de version `10.5281/zenodo.25162093`. Cette archive est
immuable : une correction en branche ne l'atteint pas. Qui part de l'enregistrement
Zenodo et suit le champ `repository-code` du fichier de citation n'atteint pas le
code qu'il cite.

**Pourquoi aucun contrôle ne pouvait le voir.** L'intégration GitHub-Zenodo lit
`.zenodo.json` et connaît le dépôt d'origine par le crochet qui l'a déclenchée ; elle
ne vérifie pas que les adresses inscrites dans les fichiers du dépôt désignent ce
même dépôt. `.zenodo.json` ne porte aucun champ d'adresse, le bloc
`related_identifiers` ayant été retiré avant la release faute d'un identifiant
valide : aucune des deux sources ne pouvait donc contredire l'autre. Le `reuse lint`
conduit avant publication contrôle la couverture des licences par chemin, pas la
résolution des adresses qu'il lit. Et `CITATION.cff` est valide au sens de son
schéma : `repository-code` y est une chaîne d'URL bien formée, que rien n'oblige à
résoudre.

**Ce que le cas vaut.** Ce dépôt a pour objet qu'un chiffre rapporté résolve vers la
machinerie qui l'a produit. Il a publié sous DOI une citation qui ne résout pas,
pendant quatre jours, sans qu'aucun de ses contrôles ne la voie — et le défaut a été
trouvé à l'occasion d'un `git status` conduit pour autre chose, non par un contrôle.
Il est conservé comme tel : la `v1.0.0` n'est pas retirée.

**Mesure.** `curl -s -o /dev/null -w "%{http_code}" https://github.com/xilos66/screening-provenance`
rend `404` au 2026-12-17. Le contrôle que ce cas appelle, et qui n'existe pas :
résoudre, avant toute release, chaque adresse inscrite dans les fichiers de
métadonnées du dépôt, et refuser la publication sur une réponse autre que 200.
