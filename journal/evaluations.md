# Registre des passages sur cibles d'étalonnage

Exigé par le §10 de `protocoles/07_validation.md` : une ligne y est portée par exécution sur `aces` ou `casp3`, au moment du passage.

**Portée élargie le 2026-09-29.** Le registre reçoit désormais une ligne pour **toute** exécution touchant `aces` ou `casp3`, y compris celles qui ne sont pas des passages d'évaluation au sens du §10 — les préparations de cible, notamment. L'interprétation du 2026-09-28 établit qu'une préparation n'est pas un passage, l'étape 1 ne produisant aucun verdict ; elle n'en devient pas pour autant sans trace. Le motif de chaque ligne dit ce qu'elle est, et la colonne `post_hoc` reste réservée à ce que le gel lui destine.

Ce que cet élargissement sert : le jour où un passage d'évaluation y sera consigné, on verra qu'il s'inscrit dans une suite dont rien n'a été omis. Un registre qui ne garderait que les passages producteurs de verdict ne dirait rien de ce qui les a précédés.

Les empreintes sont tronquées à 16 caractères hexadécimaux pour la lisibilité. Les valeurs complètes sont dans le bloc `provenance` du manifeste de chaque cible, à `data/cible/<cible>/MANIFESTE.json`.

| date | cible | SHA-256 config | SHA-256 code | SHA-256 gel | motif | post_hoc |
|---|---|---|---|---|---|---|
| 2026-09-29 | `aces` | `3aa8046786aae926` | `f35c3fe9db630039` | `3b8f94a989d9f1a5` | préparation, non passage d'évaluation — étape 1 à m = 6.5 Å réglée | false |
| 2026-09-29 | `casp3` | `3aa8046786aae926` | `f35c3fe9db630039` | `3b8f94a989d9f1a5` | préparation, non passage d'évaluation — étape 1 à m = 6.5 Å réglée | false |

| 2026-09-30 | `aces` | `d0207458d8021d63` | `30c487c58e61b565` | `3b8f94a989d9f1a5` | comptage de motifs, non passage d'évaluation — enrichissement en warhead 0.428 | false |
| 2026-09-30 | `casp3` | `d0207458d8021d63` | `30c487c58e61b565` | `3b8f94a989d9f1a5` | comptage de motifs, non passage d'évaluation — enrichissement en warhead 6.523 | false |
### Détail des lignes du 2026-09-29

Première inscription au registre. Les deux lignes consignent la préparation des cibles d'étalonnage à `m` = 6,5 Å, valeur réglée le même jour sur la seule cible de développement.

| cible | commit | RMSD d'auto-amarrage | ce que la ligne n'est pas |
|---|---|---|---|
| `aces` | `792f904e732c` | 0.459 Å | aucune AUC, aucun classement, aucun verdict |
| `casp3` | `792f904e732c` | 7.961 Å | aucune AUC, aucun classement, aucun verdict |

Ces deux préparations ne consomment pas le passage d'évaluation unique que le gel prévoit par cible (`n_passages_prevus: 1`) : elles ne produisent aucune métrique. Le RMSD d'auto-amarrage y figure parce qu'il est la seule mesure que ces passages produisent, et qu'il est un diagnostic de montage — non bloquant, jamais opposable.

`casp3` y présente un RMSD de 7,961 Å, au-delà du seuil d'alerte de 2 Å. La cause est établie depuis le 2026-09-27 et n'est pas un défaut du montage : le ligand co-cristallisé de 2CNK est lié de façon covalente à la cystéine catalytique, et Vina amarre en non covalent.


### Détail des lignes du 2026-09-30

Comptage de motifs électrophiles, par `scripts/compter_motifs.py`. **Aucune AUC, aucun classement, aucun amarrage** : le comptage est chimique et antérieur à tout amarrage.

Ces lignes figurent au registre au titre de sa portée élargie du 2026-09-29 : il garde trace de **toute** exécution touchant `aces` ou `casp3`, non des seuls passages producteurs de verdict. Elles ne consomment pas le passage d'évaluation unique que le gel prévoit par cible.

`esr1` n'y figure pas, étant la cible de développement et non une cible d'étalonnage — mais son comptage a bien été fait, et c'est lui qui donne le point de comparaison décisif.

## 2026-12-01 — étape 8, validation externe, tour R1 — passage déclaré

| | |
|---|---|
| étape | **08** — validation externe, hors étalonnage |
| tour | **R1** et R1 seul ; R2 fera l'objet d'une déclaration distincte |
| gel | `protocoles/08_validation_externe.gel.json` **version 0.15.0**, statut `gele` |
| empreinte du gel | `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` |
| empreinte du protocole | `739287bde15e61387cb308f1018b22a324d1c8591dd90bd46a41556fb5d898fe` |
| graine | **20261129**, seule valeur admise au gel |
| nature | verdict |
| déclaré par | `scripts/declarer_evaluation.py`, l'outil séparé — le script de validation ne s'autorise pas lui-même |

**Motif du passage.** Premier lancement du corps de l'évaluation de l'étape 8, qui **n'a jamais
tourné**. Le gel est gelé depuis le 2026-12-01 par décision de Djamal Lasri, ses six points sont
levés avec `post_hoc: false`, et sa complétude est établie contre son historique. Ce qui est
vérifiable sans calculer l'est : quatorze effectifs reproduits exactement, 26 colonnes de R1
résolues et orientées, 62 champs de sortie, cinq vérificateurs verts. **Tout ce qui dépend d'une
AUC reste non éprouvé**, et ce passage est précisément ce qui l'éprouvera.

**R1 est déclaré SOUS-PUISSANT** par le gel : 8 liants, AUC minimale détectable 0,677, espérance
de 1,30 franchissement fortuit. **Aucune de ses colonnes ne recevra de verdict** — régime
`SANS_VERDICT` — et le passage ne peut donc pas produire de SEPARATION_ETABLIE sur ce tour. Il est
lancé **pour complétude**, et pour éprouver le corps sur le tour le moins exposé.

**Ce qui pourra être contesté plus tard.** Que R1 ait été lancé avant R2 alors qu'il ne rend aucun
verdict : le motif est qu'un premier lancement doit échouer là où l'échec coûte le moins, et R1 ne
porte aucune conclusion. Si l'ordre inverse était jugé préférable, la contestation portera sur ce
choix-là, inscrit ici avant le lancement.

## 2026-12-01 — étape 08, tour R1 — passage déclaré (verdict)

| | |
|---|---|
| étape | **08** — validation externe, hors étalonnage |
| tour visé | **R1**, au singulier |
| gel | version **0.15.0**, statut `gele` |
| empreinte du gel | `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` |
| empreinte du protocole | `739287bde15e61387cb308f1018b22a324d1c8591dd90bd46a41556fb5d898fe` |
| graine | **20261129** |
| déclaré par | `scripts/declarer_evaluation_08.py`, outil séparé |

**Motif.** Premier lancement du protocole 08, sur R1, le tour sous-puissant, lance en PREMIER a dessein pour qu un echec eventuel soit traite avant que les chiffres de R2 soient vus.

## 2026-12-01 — Péremption des deux déclarations R1 antérieures, consignée en prose

**Écrit avant la déclaration de J8, et avant tout lancement.** En application de la règle inscrite
le 2026-12-01 dans `journal/decisions.md`, section « PROCÉDURE SUR LES DÉCLARATIONS » : *« Si un
lancement n'a pas lieu immédiatement après sa déclaration, la déclaration est périmée de fait et le
journal doit le dire avant qu'un lancement ultérieur ne s'en serve. »*

### Les deux déclarations périmées

Le registre `journal/evaluations.json` porte **deux** déclarations à `consommee: false`, et non une.
Les deux sont **périmées de fait** : aucun lancement n'a suivi immédiatement l'une ni l'autre, et
`entrees` ne porte **aucun passage de l'étape 08**.

| horodatage | écrite par | forme | correspond aux quatre critères du 08 |
|---|---|---|---|
| `2026-12-01T10:44:51Z` | `declarer_evaluation.py`, l'outil de l'étape 7 | `cible: R1`, sans `etape` | **non** |
| `2026-12-01T10:58:00Z` | `declarer_evaluation_08.py` | `etape: 08`, `version_gel: 0.15.0`, `tour: R1`, `graine: 20261129` | **oui** |

**Précision sur la première.** Elle est celle de J5. Elle ne porte pas de champ `etape`, donc
`exiger_declaration_prealable` ne peut jamais la sélectionner : elle est inerte pour l'étape 08. Elle
est inerte aussi pour l'étape 7, dont `verifier()` filtre sur `cible` parmi `aces`, `casp3`, `esr1`.
Sa péremption est donc consignée pour l'ordre du registre, non parce qu'elle autoriserait quoi que ce
soit.

**La seconde est celle qui compte.** Elle correspond exactement aux quatre critères que
`exiger_declaration_prealable` exige, et elle autoriserait un lancement à l'instant. C'est elle que
la présente entrée périme.

### Pourquoi en prose seulement, et dans aucun champ du registre

Le registre porte le schéma `criblage/registre-evaluations/2`, **partagé avec l'étape 7**, dont
`charger_registre()` lève `ErreurConformite` si le schéma diffère. Aucun champ n'a été ajouté et
aucune entrée existante n'a été modifiée. La question posée était : le schéma 2 permet-il de
consigner la péremption dans un champ qui existe déjà ? **Non**, pour trois raisons distinctes.

1. **Aucun champ ne dénote la péremption.** L'union des champs d'une déclaration sous schéma 2 est
   `cible`, `consommee`, `consommee_par`, `empreinte_globale`, `empreintes_par_groupe`,
   `horodatage_utc`, `motif`, `nature`, `sha256_gel`, `sha256_protocole`, `tour`, `version_gel`,
   `etape`, `graine`. Les deux seuls candidats, `consommee` et `consommee_par`, dénotent la
   **consommation par un passage effectué**, ce qui est autre chose.
2. **Les y écrire serait une fausse déclaration.** `consigner_passage()` pose `consommee: true` et
   `consommee_par: <horodatage de l'entrée de passage>`. Or `entrees` ne porte aucun passage de
   l'étape 08 : il n'existe aucun horodatage à inscrire. Poser `consommee: true` affirmerait au
   registre qu'un passage a eu lieu, alors qu'aucun n'a eu lieu. Une entrée de registre qui affirme
   un passage inexistant est pire qu'une absence.
3. **Le champ serait inopérant de toute façon.** `exiger_declaration_prealable`
   (`scripts/08_valider_externe.py`) apparie sur `etape`, `version_gel`, `tour` et `graine`, et
   **ne lit jamais `consommee`**. Marquer la déclaration consommée ne la retirerait donc pas de
   celles qui autorisent un lancement de l'étape 08. Le champ qui ressemble au bon n'a pas le
   pouvoir qu'on lui prêterait.

Rien n'a été inventé : ni champ, ni valeur, ni convention. La péremption vit dans la présente prose,
et c'est la seule place que le schéma gelé lui laisse.

### Conséquence assumée, et non masquée

Parce que `consommee` n'est pas lu, la déclaration du `10:58:00Z` **restera techniquement
sélectionnable** par le prochain lancement, et c'est elle, non la nouvelle, que la boucle
rencontrera peut-être d'abord — la boucle retourne au premier appariement. La parade n'est pas
technique : le gel interdit au script d'écrire au registre
(`registre_de_discipline_adopte.separation_des_roles_conservee`), et le combler serait un amendement,
interdit. La parade est **procédurale**, et elle est appliquée ici : la déclaration de J8 est écrite,
puis le lancement est exécuté immédiatement, **sans rien entre les deux**. La présente entrée est ce
qui établit, pour un lecteur ultérieur, laquelle des déclarations est l'autorisation de ce lancement.

## 2026-12-01 — étape 08, tour R1 — passage déclaré (verdict)

| | |
|---|---|
| étape | **08** — validation externe, hors étalonnage |
| tour visé | **R1**, au singulier |
| gel | version **0.15.0**, statut `gele` |
| empreinte du gel | `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` |
| empreinte du protocole | `739287bde15e61387cb308f1018b22a324d1c8591dd90bd46a41556fb5d898fe` |
| graine | **20261129** |
| déclaré par | `scripts/declarer_evaluation_08.py`, outil séparé |

**Motif.** Etape J8. Declaration ecrite juste avant le lancement qu elle autorise, conformement a la parade procedurale inscrite au journal des decisions le 2026-12-01 : rien n est execute entre cette declaration et le lancement. Les deux declarations R1 anterieures sont perimees de fait et leur peremption est consignee en prose dans journal/evaluations.md, le schema 2 du registre ne portant aucun champ qui puisse la recevoir sans fausse affirmation. Tour R1 seul, gel 0.15.0, empreinte bd313079, graine 20261129. R1 est declare SOUS-PUISSANT par le gel : il portera des chiffres et AUCUN verdict, ce qui est son resultat correct. R2 n est ni lance ni lu.

## 2026-12-01 — étape 08, tour R2 — passage déclaré (verdict)

| | |
|---|---|
| étape | **08** — validation externe, hors étalonnage |
| tour visé | **R2**, au singulier |
| gel | version **0.15.0**, statut `gele` |
| empreinte du gel | `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` |
| empreinte du protocole | `739287bde15e61387cb308f1018b22a324d1c8591dd90bd46a41556fb5d898fe` |
| graine | **20261129** |
| déclaré par | `scripts/declarer_evaluation_08.py`, outil séparé |

**Motif.** Etape J12, LE LIVRABLE. Tour R2, le seul ou regle_decision s applique et ou des verdicts par colonne sont rendus. Declaration ecrite juste avant le lancement qu elle autorise, et commitee dans le meme mouvement pour que git.commit soit une provenance complete : sha256_code au verdict ne couvre que src/criblage et pas scripts/, de sorte que la correction du signalement de J11 n y serait pas visible autrement. Gel 0.15.0, empreinte bd313079, graine 20261129. Defaut connu et consigne : auc_sensibilite_seuil_kd_strict sortira a null nu, consequence assumee de ce_qui_cede_et_ce_qui_ne_cede_pas apres le refus de l amendement a J10. Le signalement du desaccord des bornes basses, corrige a J11, tourne ici pour la premiere fois.

## 2026-12-01 — Péremption de la déclaration R2 de J12, consignée en prose

**Écrit avant la déclaration de J15, et avant tout lancement.** En application de la règle inscrite
le 2026-12-01 dans `journal/decisions.md`, section « PROCÉDURE SUR LES DÉCLARATIONS » : *« Si un
lancement n'a pas lieu immédiatement après sa déclaration, la déclaration est périmée de fait et le
journal doit le dire avant qu'un lancement ultérieur ne s'en serve. »*

### Ce qui est périmé

La déclaration **`2026-12-01T20:15:44Z`** — `etape: 08`, `tour: R2`, `version_gel: 0.15.0`,
`graine: 20261129` — est **périmée de fait**. Elle avait autorisé le lancement de J12, qui a eu
lieu immédiatement après elle et a produit le verdict
`resultats/validation_externe/adaptyv_egfr/R2/20261201T201653Z-bd313079/verdict.json`. Elle a donc
servi, et elle a servi régulièrement ; mais le script n'écrit jamais au registre et ne l'a pas
consommée, de sorte qu'elle autoriserait un second lancement sans qu'aucune nouvelle déclaration
soit écrite. C'est exactement ce que la règle de J7 interdit.

**Elle ne couvre pas le lancement de J15.** Deux corrections de code sont intervenues depuis
(étape J14, commit `cc386f3`) : le signalement du cas unilatéral inverse, et le passage de la
branche de blocage par `sans_objet()`. La relance de J15 est faite **pour conformité**, sur un
script différent de celui que la déclaration du `20:15:44Z` accompagnait. Une déclaration ne peut
pas autoriser rétroactivement un lancement d'un autre code.

Les **trois déclarations R1** encore à `consommee: false` — `10:44:51Z`, `10:58:00Z`, `19:04:29Z` —
sont **également périmées de fait**, et leur péremption a déjà été consignée en prose le même jour
pour les deux premières. Elles sont sans effet sur R2 : `exiger_declaration_prealable` apparie sur
`{etape, version_gel, tour, graine}`, ce qui a été vérifié par appel de la fonction à l'étape J12.

### Pourquoi en prose seulement, et dans aucun champ du registre

Inchangé depuis la première fois que la question s'est posée, et pour les mêmes trois raisons. Le
registre porte le schéma `criblage/registre-evaluations/2`, **partagé avec le gel 07**, dont
`charger_registre()` lève `ErreurConformite` si le schéma diffère. **Aucun champ n'a été ajouté, et
aucune entrée existante n'a été modifiée.**

1. **Aucun champ ne dénote la péremption.** Les deux seuls candidats, `consommee` et
   `consommee_par`, dénotent la **consommation par un passage effectué**, ce qui est autre chose.
2. **Les y écrire serait une fausse déclaration.** `consigner_passage()` pose `consommee: true`
   **avec** `consommee_par: <horodatage de l'entrée de passage>`. Or `entrees` ne porte **aucun**
   passage de l'étape 08 — vérifié, zéro — et il n'existe donc aucun horodatage à inscrire.
3. **Le champ serait inopérant.** `exiger_declaration_prealable` **ne lit jamais `consommee`**.

### Conséquence assumée

La déclaration du `20:15:44Z` restera techniquement sélectionnable, et la boucle retourne au premier
appariement. La parade est **procédurale** : la déclaration de J15 est écrite, commitée, puis le
lancement est exécuté immédiatement, **sans rien entre les deux**. La présente entrée est ce qui
établit, pour un lecteur ultérieur, laquelle des déclarations est l'autorisation de ce lancement-ci.

## 2026-12-01 — étape 08, tour R2 — passage déclaré (verdict)

| | |
|---|---|
| étape | **08** — validation externe, hors étalonnage |
| tour visé | **R2**, au singulier |
| gel | version **0.15.0**, statut `gele` |
| empreinte du gel | `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` |
| empreinte du protocole | `739287bde15e61387cb308f1018b22a324d1c8591dd90bd46a41556fb5d898fe` |
| graine | **20261129** |
| déclaré par | `scripts/declarer_evaluation_08.py`, outil séparé |

**Motif.** Etape J15. RELANCE POUR CONFORMITE, apres les deux corrections de l etape J14, commit cc386f3 : le signalement du cas unilateral inverse, exige par regle_decision.commentaire_unilateral et place hors de sorties.champs comme le comptage de J7 ; et le passage de la branche de blocage par sans_objet pour auc_sensibilite_majorite_cas_b, exige par champ_sans_objet_rendu_a_null.regle. Le verdict de J12 reste commite tel quel, comme l etat produit par le script d avant ces corrections : il n est pas reedite, et la comparaison champ par champ entre les deux documents est l objet de la presente etape. Deux ecarts seulement sont attendus, tout autre serait un defaut de determinisme. La declaration du 20:15:44Z est perimee de fait et sa peremption est consignee en prose dans journal/evaluations.md. Gel 0.15.0 inchange, empreinte bd313079, graine 20261129. auc_sensibilite_seuil_kd_strict reste a null nu, amendement refuse a J10.

## 2026-12-01 — Péremption des quatre déclarations R1, consignée en prose

**Écrit avant la déclaration de J16, et avant tout lancement.** En application de la règle inscrite
le 2026-12-01 dans `journal/decisions.md`, section « PROCÉDURE SUR LES DÉCLARATIONS » : *« Si un
lancement n'a pas lieu immédiatement après sa déclaration, la déclaration est périmée de fait et le
journal doit le dire avant qu'un lancement ultérieur ne s'en serve. »*

### Les quatre déclarations R1 encore à `consommee: false`

| horodatage | forme | état |
|---|---|---|
| `2026-12-01T10:44:51Z` | écrite par `declarer_evaluation.py`, outil de l'étape 7 : `cible: R1`, **sans `etape`** | **périmée** ; déjà consignée comme telle le même jour |
| `2026-12-01T10:58:00Z` | `etape: 08`, `tour: R1`, gel 0.15.0 | **périmée** ; déjà consignée comme telle le même jour |
| `2026-12-01T19:04:29Z` | `etape: 08`, `tour: R1`, gel 0.15.0 | **périmée par la présente entrée** : elle a autorisé le lancement de J8, qui a eu lieu immédiatement après elle et a produit le verdict `…/R1/20261201T190455Z-bd313079/verdict.json`. Elle a donc servi, régulièrement ; mais le script n'écrit jamais au registre et ne l'a pas consommée |
| `2026-12-01T20:15:44Z` | `etape: 08`, `tour: **R2**` | périmée le même jour ; **sans effet sur R1**, l'appariement portant sur le tour |

**Aucune des quatre ne couvre le lancement de J16.** Trois corrections de code sont intervenues
depuis le lancement de J8 : le signalement du désaccord des bornes basses (étape J11, commit
`8b73d08`), puis le signalement du cas unilatéral inverse et le passage de la branche de blocage par
`sans_objet()` (étape J14, commit `cc386f3`). La relance de J16 est faite **pour conformité**, sur un
script différent de celui que la déclaration du `19:04:29Z` accompagnait. Une déclaration n'autorise
pas rétroactivement un lancement d'un autre code.

### Pourquoi en prose seulement, et dans aucun champ du registre

Inchangé, et pour les trois mêmes raisons qu'aux entrées précédentes. Le registre porte le schéma
`criblage/registre-evaluations/2`, **partagé avec le gel 07**, dont `charger_registre()` lève
`ErreurConformite` si le schéma diffère. **Aucun champ n'a été ajouté, aucune entrée existante
modifiée.**

1. Aucun champ ne dénote la péremption : `consommee` et `consommee_par` dénotent la **consommation
   par un passage effectué**.
2. Les y écrire serait une fausse déclaration : `entrees` ne porte **aucun** passage de l'étape 08,
   donc aucun horodatage à inscrire dans `consommee_par`.
3. Le champ serait inopérant : `exiger_declaration_prealable` **ne lit jamais `consommee`**.

### Conséquence assumée

Les déclarations R1 périmées restent techniquement sélectionnables, et la boucle retourne au premier
appariement. La parade est **procédurale** : la déclaration de J16 est écrite, commitée, puis le
lancement est exécuté immédiatement, **sans rien entre les deux**. La présente entrée est ce qui
établit, pour un lecteur ultérieur, laquelle des déclarations est l'autorisation de ce lancement-ci.

## 2026-12-01 — étape 08, tour R1 — passage déclaré (verdict)

| | |
|---|---|
| étape | **08** — validation externe, hors étalonnage |
| tour visé | **R1**, au singulier |
| gel | version **0.15.0**, statut `gele` |
| empreinte du gel | `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` |
| empreinte du protocole | `739287bde15e61387cb308f1018b22a324d1c8591dd90bd46a41556fb5d898fe` |
| graine | **20261129** |
| déclaré par | `scripts/declarer_evaluation_08.py`, outil séparé |

**Motif.** Etape J16. RELANCE POUR CONFORMITE du tour R1, apres les trois corrections intervenues depuis le lancement de J8 : le signalement du desaccord des bornes basses (J11, commit 8b73d08), le signalement du cas unilateral inverse et le passage de la branche de blocage par sans_objet (J14, commit cc386f3). Le verdict de J8 reste commite tel quel et n est pas reedite ; la comparaison champ par champ est l objet de l etape. Attente a eprouver : une seule difference substantielle, l ajout de classement_inverse_signale avec sans_objet_sur_ce_tour, R1 ne rendant aucun verdict. Point d interet principal : R1 porte 8 positifs, ou le BCa est expose a la degenerescence, et le signalement du desaccord des bornes basses n a jamais tire jusqu ici, R2 ayant rendu zero alerte. Les quatre declarations R1 anterieures sont perimees de fait, peremption consignee en prose dans journal/evaluations.md. Gel 0.15.0 inchange, empreinte bd313079, graine 20261129.
