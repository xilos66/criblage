# Reprise de travail — projet « criblage »

Document de reprise, à lire entièrement avant d'agir. Il vit **dans le dépôt**
et non dans une sortie de terminal : une synthèse qui vit hors du dépôt a la
même fragilité que les chiffres d'un bac à sable.

Dernière mise à jour : 2026-12-02, à la clôture du protocole 08 — validation
externe, **hors étalonnage**. **Voir le §0 pour reprendre.**

Dépôt : `/home/xilos/criblage`. Environnement conda `criblage`, à activer avant
tout lancement : `export PATH=~/miniforge3/envs/criblage/bin:$PATH`.
16 cœurs disponibles. Travail en français.

---

## 0. ÉTAT AU 2026-12-02 — le protocole 08 est clos, deux décisions sont ouvertes

Le **protocole 08** — `protocoles/08_validation_externe.md`, validation externe
sur le jeu Adaptyv EGFR — est **clos**. Gel `08_validation_externe.gel.json`
**0.15.0**, empreinte
`bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5`, statut
`gele`, `en_attente` vide. Il est **hors étalonnage** (`hors_etalonnage: true`) :
il ne touche ni `aces` ni `casp3`, et **il ne déplace aucune des deux barres du
§1**.

> **L'entrée de clôture est au journal, à la date du 2026-12-02 — étape J17 —
> suivie du balayage de l'étape J18. Ce §0 y RENVOIE et ne la duplique pas** :
> elle porte les chiffres, les empreintes, les motifs et les lectures, et une
> seconde copie ici divergerait de l'original au premier écart de tenue. Lire
> `journal/decisions.md` à ces deux entrées avant toute action sur le 08.

**Les deux verdicts de référence** — quatre `verdict.json` existent, les quatre
sont conservés, les deux premiers sont périmés comme références (incomplets au
sens du gel, aucun chiffre démenti) et conservés comme artefacts :

| tour | verdict de référence | étape |
|---|---|---|
| **R2** | `resultats/validation_externe/adaptyv_egfr/R2/20261201T210109Z-bd313079/verdict.json` | **J15** |
| **R1** | `resultats/validation_externe/adaptyv_egfr/R1/20261201T210935Z-bd313079/verdict.json` | **J16** |

Les quatre sortent en **5 `CONFORMITE` avec verdict écrit** : le couple « code
non nul + verdict présent » est le cas **normal** prévu par le gel, non un
résultat manquant.

**Le résultat, en une ligne** : sur R2, **16 colonnes sur 50** en
`SEPARATION_ETABLIE`, **les 16 au-dessus de la meilleure ligne de base triviale**
(`fraction_aromatique`, 0,5959 sans orientation), tête
**`esm_pll_par_residu@result` à AUC 0,7308**, IC 95 % [0,6631 ; 0,7935]. R1 n'a
rendu **aucun** verdict de colonne : `SOUS_PUISSANT` et `SANS_VERDICT`, régime
inscrit au gel le 2026-11-29, **avant** le lancement. Les 16 ne sont pas 16
résultats indépendants — quatre familles effectives, et c'est une lecture, non
une mesure : aucune corrélation inter-colonnes n'a été calculée.

### 0.1 LES DEUX DÉCISIONS OUVERTES — ne pas les trancher en exécutant

Les deux sont **non tranchées** par refus par défaut
(`frontiere_du_gel.comment_trancher_un_cas_douteux` : « En cas de doute
persistant, le cas est traite comme un AMENDEMENT »). Les deux appartiennent à
**Djamal Lasri, datées au journal, hors de toute exécution**, comme à J10. Elles
ne se tranchent **pas** en lançant quoi que ce soit.

**(1) `scripts/08_valider_externe.py:1724` — `not None` compté comme un
dépassement.**
`sum(1 for c in colonnes if not c["auc_sous_le_seuil_detectable"])` compte la
colonne bloquée de R1, dont le champ est `null` faute d'être évalué.
→ **Changerait un chiffre consigné : le compte de substitution de R1 passe de
2 à 1**, dans les **deux** verdicts de R1. Le chiffre juste est 1
(`vdw_mean@classeur`, 0,6942) ; la seconde unité était
`desolv_best_par_residu@classeur`, bloquée, AUC 0,5043.
→ **N'atteint aucune AUC, aucune borne, aucun verdict de colonne, et pas R2** :
les **16 de R2 sont sûres par mécanisme** (`.count` sur une chaîne, égalité et
non véracité), et le défaut est le **seul de sa classe** dans le script —
établi par le balayage exhaustif de J18, 74 agrégations recensées.
→ Si la correction est retenue : R1 relancé une **troisième** fois sous
**nouvelle déclaration**, cinquième verdict, ancien chiffre conservé au journal.

**(2) `scripts/08_valider_externe.py:2128` — un témoin bloqué entrerait dans le
`max`.**
`evaluer_temoin` pose `statistique_sans_orientation` **inconditionnellement** :
un témoin bloqué pour incohérence de signe pourrait **devenir la barre** sans
qu'aucun intervalle ait été calculé sur lui, et ne serait pas compté par
`bloquees` — **le code retour resterait 0**.
→ **Ne changerait aucun chiffre consigné.** Le cas est **non réalisé** :
vérifié sur les quatre verdicts, les **20** enregistrements de témoins portent
`coherence_de_signe.verifiee: true`.

**Sous ce gel, les seules actions disponibles sont** : relancer à l'identique —
désormais sans objet, le déterminisme étant établi champ par champ sur les deux
tours, flottants compris ; ou trancher ces deux points. **Toute autre action est
un amendement**, et l'amendement n'est pas seulement interdit, il est
**impossible à écrire** : `garde_d_immuabilite` ne se déclenche que sur
`statut == "gele"`, et le seul moyen de la contourner est l'édition interdite.

### 0.2 LES CINQ LIMITES CONSIGNÉES — réparables par un protocole 09 seulement

Énumérées à l'entrée J17, chacune **avec le texte du gel qui en interdit la
réparation**. Quatre sont ouvertes, la cinquième est résolue et figure pour
qu'on ne la cherche pas :

| | limite | ce qui interdit la réparation |
|---|---|---|
| **(a)** | les deux lectures de sensibilité ne sont **pas calculées** — `null` nu sur les 26 colonnes de R1, où le cas b compte pourtant **20 designs** et a donc un objet | la forme des **champs de sortie** est figée (`ce_que_le_gel_fige`) |
| **(b)** | **`sha256_code` est aveugle à `scripts/`** : il n'empreinte que `src/criblage/**/*.py`, 40 fichiers. **Comparer deux `sha256_code` NE PROUVE PAS que le code est identique** — démontré par deux artefacts à J15. Le seul rattachement complet est `git.commit`, et il ne vaut que si l'arbre est propre au lancement | étendre le périmètre change la valeur d'un champ figé |
| **(c)** | le remède affiché par le contrôle de signe est de la **prose héritée du gel 07** (affinité Vina, agrégation « max »), inapplicable au 08. Sans effet sur un chiffre | `heritage.regle` : le 08 ne modifie ni le gel 07 ni aucun module de `src/criblage/` |
| **(d)** | la **ventilation de l'incertitude est absente des colonnes** : cinq champs calculés mais hors des 62 de `sorties.champs`. Les témoins les portent — asymétrie du chemin d'écriture, non exigence du gel | mêmes « champs de sortie » figés ; 62 → 67 |
| **(e)** | *signalement du cas unilatéral inverse* — **RÉSOLU** à J14, a tiré à J15 : 8 colonnes sur R2 | — |

> **La voie qui rouvre est un PROTOCOLE 09 SUCCESSEUR, pas un amendement du
> 08** — héritant par `heritage`, avec `gel_source`, `gel_source_version` et
> `gel_source_sha256`, blocs importés verbatim, vérification par égalité simple
> d'objets JSON. Épingler l'empreinte du gel source rend tout écart
> **détectable** au lieu d'ajustable en silence.

Il porterait les **quatre décisions demandées et refusées à J10** (motifs
reconnus solides, consignés intacts), plus ce que la clôture ajoute : le
périmètre de `sha256_code`, un libellé de contrôle de signe propre au 08, et la
règle générale que le **point 0 de l'entrée J17** fait apparaître — **un champ
non évalué ne doit jamais pouvoir entrer dans un compte**. Condition de forme, posée dès J10 :
écrire **d'abord** la procédure manquante — quel statut porte un gel en cours de
succession, où s'inscrit l'empreinte nouvelle sans réécrire une entrée passée,
dans quel ordre le `.md` et le `.sha256` se régénèrent. **Tant que cette
procédure n'est pas écrite, rien ne s'improvise.**

### 0.3 La frontière du gel est désormais dans l'outil

`.claude/settings.json` datait du 2026-09-25 et autorisait l'édition de
`protocoles/` et de `src/` — ce que le gel interdit. Depuis le 2026-12-02 il
refuse `Edit(/protocoles/**)`, `Edit(/resultats/**)` et `Edit(/src/criblage/**)`,
et met les deux scripts du protocole en `ask`. **Ce fichier ne fait pas partie du
gel** : il ne décide rien du protocole, il contraint l'outil. La frontière est
ainsi opposable à tout clone du dépôt, et non plus à la seule vigilance de
l'opérateur.

### 0.4 La procédure de succession EXISTE — à lire avant d'ouvrir un 09

**Sans cette lecture, une session fraîche ouvrirait un 09 sans savoir que la
procédure existe.**

`protocoles/00_succession.md` est la procédure générale de succession d'un
protocole gelé. Elle **se lit avant l'ouverture de toute succession**, et elle
dit à quelles conditions une succession a le droit de commencer. Version
**1.0.0**, empreinte
`bb97b28a8041a3feb648a4b6e9c47903d98edf3bc0c9bc515f1b8e45d359034e`, **valable au
commit `09e651c`**. Si le fichier a changé depuis, l'empreinte se recalcule :
**c'est le fichier qui fait règle, pas cette ligne.** Entrée de journal du
2026-12-10.

> **OBLIGATION DIFFÉRÉE — au moment de GELER un protocole 09, ajouter `09_*` à
> la liste de refus d'édition de `.claude/settings.json`.** Rien dans l'outil ne
> le rappellera. Le **§3 point 7** de la procédure l'écrit, mais il se lit à
> l'**ouverture** d'une succession, pas à son **gel** — et c'est au gel qu'il
> faut agir. D'où son inscription ici, où elle sera relue.

**Deux passages de ce §0 sont dépassés par là**, et ne sont pas réécrits :
le dernier paragraphe du **§0.2** dit la procédure non écrite — elle l'est
depuis le 2026-12-10 ; le **§0.3** énumère `Edit(/protocoles/**)` — ce refus est
depuis le 2026-12-10 ramené à `Edit(/protocoles/07_*)` et `Edit(/protocoles/08_*)`,
un refus général interdisant d'écrire `00_succession.md` lui-même.

---

## 0 bis. L'AMARRAGE D'`esr1` — toujours interrompu, protocole 07

**Inchangé depuis le 2026-10-05** : rien n'a été relancé entre cette date et
l'ouverture du protocole 08 le 2026-11-29, et les **6 354** poses sont toujours
au disque. Ce qui suit reste la procédure de reprise.

L'amarrage du jeu complet d'`esr1` a été **arrêté le 2026-10-05 à 12:29** à
**6 354 / 21 058 ligands** (30,2 %), machine éteinte pour déplacement. Arrêt
ordonné, poses vérifiées, 0 douteuse. Trois choses, dans cet ordre :

```bash
export PATH=~/miniforge3/envs/criblage/bin:$PATH && cd /home/xilos/criblage

# 1. Vérifier les poses AVANT de reprendre. Une extinction peut avoir tronqué
#    un fichier, et l'étape 4 compterait ce fichier comme déjà amarré.
python -u scripts/verifier_poses.py --poses data/amarrage/esr1/complet/m_6.5/poses --retirer

# 2. Reprendre l'amarrage. Reprenable : il ne réamarre que les absents.
#    ≈ 33 h restantes sur 14 travailleurs, à 451 ligands/h.
nohup python -u scripts/04_amarrer.py --cible esr1 --jeu complet \
    --graine 20260929 >> data/esr1_complet_execution.log 2>&1 &

# 3. Quand l'amarrage est fini : BILAN D'ABORD, rescoring ensuite. Ne pas
#    enchaîner automatiquement — 21 058 relevés dont aucun n'a été inspecté.
python -u scripts/05_rescorer.py --cible esr1 --jeu complet \
    --poses data/amarrage/esr1/complet/m_6.5
```

**Bilan attendu avant le rescoring** (demandé le 2026-10-05) : molécules
conclues, échecs par classe, **taux de poses hors boîte et dépassement maximal
comparés aux 2,15 % et 1,112 Å du sous-échantillon**. Un écart sur le jeu
complet est une information, et il faut la voir avant que le rescoring ne
s'empile dessus.

**Coût du rescoring : à mesurer sur une tranche prise dans le jeu complet**, non
extrapolée du sous-échantillon déjà rescoré ni d'un petit échantillon — voir au
§12 la quatrième forme du défaut des compteurs, apprise à ses dépens le
2026-10-04.

Puis la mesure du consensus, sous la règle déclarée au **§9 bis**, qui est
figée et ne se rouvre pas au vu du résultat.

---

## 1. Objet

Pipeline réutilisable de criblage virtuel de petites molécules, automatisé et
étalonné. **L'objectif est l'outil lui-même, pas un candidat.**

| cible | rôle | PDB | référence DUD-E |
|---|---|---|---|
| `aces` | étalonnage | 1e66 | AUC 0,8067 |
| `casp3` | étalonnage | 2cnk | AUC 0,7194 |
| `esr1` | **développement**, réservée au réglage | 1sj0 | — |

**Critère de réussite, figé avant tout calcul** : la borne inférieure de l'IC
95 % doit dépasser la référence, **sur les deux cibles d'étalonnage à la fois**.

Consigné également avant les calculs : **l'échec est l'issue la plus probable.**
Franchir les barres demande une AUC ponctuelle de l'ordre de 0,83 et 0,76, quand
un pipeline fondé sur Vina se situe habituellement vers 0,55-0,60 sur DUD-E. Un
verdict négatif documenté est un résultat livrable du projet.

---

## 2. Règles de travail non négociables

- Tout résultat chiffré est reproductible : graine consignée, empreintes
  SHA-256 du script et de la configuration, fichier de provenance.
- **Un échec silencieux est un bug.** Tout script qui ne peut pas conclure sort
  en code retour non nul, jamais 0. Un verdict **négatif** sort en 0 : la
  distinction est « a conclu » contre « n'a pas pu conclure », non « succès »
  contre « échec ».
- Les verdicts négatifs sont des résultats et se consignent comme tels.
- Aucune donnée ni aucun fichier d'un autre projet n'entre ici.
- **Aucun paramètre ne s'ajuste en ligne de commande.** Les options portent sur
  *ce qui* est traité, jamais sur *la manière* — sinon l'empreinte de
  configuration consignée au manifeste ne décrirait plus le passage. Les options
  qui *sélectionnent* parmi des valeurs déclarées (`--valeurs`, `--graine`) sont
  admises, et refusent toute valeur hors déclaration.
- Les configurations ne portent **aucun bloc par cible**, sauf nécessité
  structurale (URL, corrections d'`aces`). Motif : le §10.1 réserve tout réglage
  à `esr1` seule, et l'absence de bloc rend la faute **impossible** plutôt
  qu'interdite.

---

## 3. Protocole gelé

| fichier | rôle |
|---|---|
| `protocoles/07_validation.md` | protocole, **version 0.13.0**, gelé le 2026-09-25 |
| `protocoles/07_validation.gel.json` | valeurs opérationnelles, version 0.9.0 |
| `protocoles/07_validation.sha256` | empreinte du document |
| `protocoles/08_validation_externe.md` | protocole **08**, validation externe hors étalonnage, empreinte `739287bd…` |
| `protocoles/08_validation_externe.gel.json` | **version 0.15.0**, empreinte `bd313079…`, statut `gele` depuis le 2026-12-01 — **clos**, voir §0 |
| `protocoles/08_validation_externe.sha256` | empreinte du document |

Toute modification du document s'accompagne de la mise à jour de son empreinte
**dans le même commit** (§0.4), et d'une entrée de journal datée.

Le gel verrouille : la métrique primaire (AUC ROC), l'interdiction de promouvoir
une métrique secondaire, les références opposables, la règle de décision, le
dénominateur (effectifs bruts), les décisions de traitement du §5, la méthode
d'incertitude (bootstrap stratifié, 10 000 réplicats, IC 95 % percentile), les
quatre lignes de base obligatoires, la discipline d'évaluation du §10.

**Huit codes retour, verrouillés** : 0 `CONCLU`, 1 `ERREUR_INATTENDUE`,
2 `CONFIGURATION`, 3 `DONNEE_INTROUVABLE`, 4 `INTEGRITE`, 5 `CONFORMITE`,
6 `GEL_PROVISOIRE`, 7 `DISCIPLINE`. **Ne pas en ajouter** : le gel est gelé, et
un neuvième code supposerait de le modifier après coup.

---

## 4. Journaux — à lire avant toute décision

| fichier | contenu |
|---|---|
| `journal/decisions.md` | toutes les décisions, datées, avec motifs, coûts et moyens de les contester |
| `journal/evaluations.md` | registre des passages sur cibles d'étalonnage, **portée élargie** : toute exécution touchant `aces` ou `casp3`, pas seulement celles produisant un verdict |
| `journal/alertes.md` | registre des alertes non bloquantes, versionné |

**Règle de vérification, apprise à ses dépens** : toute affirmation d'antériorité
se vérifie sur **les dates du dépôt** (`git log`), non sur le seul contenu du
journal. Un journal dit ce qu'il contient ; seul `git log` dit *quand* il l'a
contenu. Trois fois dans ce projet une règle ou un chiffre a été présenté comme
antérieur alors que le dépôt le démentait.

---

## 5. Architecture

### Scripts

| script | rôle |
|---|---|
| `00_acquerir_references.py` | acquisition DUD-E, critères d'opposabilité, contamination actifs/leurres à l'InChIKey **et au squelette constitutionnel**, dénombrement des parentes à états multiples |
| `01_preparer_cible.py` | récepteur, normalisation colonne élément, corrections déclarées, PDBQT par Meeko, boîte, site, contrôle d'auto-amarrage, manifeste |
| `02_preparer_ligands.py` | conformère unique (ETKDG + MMFF), PDBQT, index `molecules.json`, sous-échantillon 3:1 |
| `03_filtrer.py` | filtrage amont en **régime C** (voir §7) |
| `04_amarrer.py` | amarrage Vina, reprenable |
| `05_rescorer.py` | rescoring Vina + Vinardo, `score_only` |
| `balayer_marge.py` | outil de réglage de `m` — sans numéro : ce n'est pas une étape |
| `diagnostiquer_reproductibilite.py` | diagnostic du §8 |
| `compter_motifs.py` | comptage SMARTS de motifs électrophiles |
| `07_valider.py` | **étape 7**, le verdict : §0, §10.6, lignes de base, primaire, secondaires, biais, règle de décision |
| `declarer_evaluation.py` | déclare un passage à venir au registre (§10.4). **Séparé exprès** : `07_valider.py` ne doit pas écrire sa propre autorisation |
| `eprouver_controles.py` | met les contrôles bloquants en échec délibérément. `--leger` omet ce qui calcule |

### Modules

`src/criblage/` : `erreurs.py` (Conclusion/Echec, codes, accord avec le gel),
`provenance.py`, `manifeste.py` (écriture commune, refus en `DISCIPLINE` si
impossible — un passage non consigné ne vaut rien), `alertes.py` (registre +
bandeau affiché **avant** le verdict), puis les paquets `cible/`, `ligands/`,
`filtrage/`, `amarrage/`, `rescoring/`, `validation/`.

**`validation/metriques_reglage.py` n'est pas l'étape 7** et son en-tête le dit.
Il calcule une AUC ponctuelle pour *ordonner des paramètres*, sans bootstrap
complet, sans contrôle BCa, sans ligne de base, sans règle de décision. Depuis
le 2026-10-05 il **consomme** `validation/noyau.py` au lieu de redéfinir les
primitives.

### Modules de l'étape 7

| module | rôle |
|---|---|
| `noyau.py` | agrégation, AUC de Mann-Whitney, contrôle de signe, contributions par molécule. **Partagé** avec `metriques_reglage` ; la contrepartie est `controler_non_regression`, qui l'oppose à l'AUC consignée le 2026-09-30 |
| `gel.py` | les quatre contrôles du §0, enfin codés, **plus un cinquième** : la cohérence document/gel, que le défaut du §13 a rendu nécessaire |
| `incertitude.py` | bootstrap stratifié, IC percentile, **BCa par jackknife en forme exacte** (O(1) par valeur au lieu de 21 046 recalculs), arbitrage des deux bornes |
| `metriques.py` | primaire et dix secondaires ; les **trois dénominateurs** de la décision du 2026-10-05 |
| `lignes_base.py` | les quatre lignes du §8, dont la régression logistique hors-pli |
| `biais.py` | §9 ter : asymétrie chimique exacte, grappes de Butina, AUC pondérée |
| `discipline.py` | §10.6 et le **registre lisible par machine** `journal/evaluations.json` |
| `verdict.py` | la règle du §7, et le refus d'écrire un verdict dont un champ n'est pas calculable |

---

## 6. État des étapes

| étape | état |
|---|---|
| 0 — acquisition | **fait**. `aces` 453/26 250, `casp3` 199/10 700, `esr1` 383/20 685. Zéro squelette partagé actifs/leurres sur les trois |
| 1 — préparation cible | **fait**, trois cibles à `m` = 6,5 Å figée. RMSD d'auto-amarrage : `aces` 0,459 / `esr1` 0,476 / `casp3` 7,961 |
| 2 — ligands | **fait sur le sous-échantillon 3:1 d'`esr1`** (1 532 parentes, 1 533 états, 1 530 conformères, 3 échecs). **Jeu complet d'`esr1` fait** le 2026-10-04 : 21 058 états sur 21 068, **10 échecs consignés** (1 actif, 9 leurres), 716 non convergées à 500 itérations, 0 en ETKDG brut, 21 058 PDBQT en correspondance exacte, 2 alertes. Durée **43 min**, contre 28 prédites — prédiction fausse, conclusion (pas de reprise) juste par marge, voir §12 quatrième forme. Jeux complets d'`aces` et `casp3` non produits |
| 3 — filtrage | **fait**, régime C, zéro rejet, artefact +0,000000. **Jeu complet d'`esr1` fait** le 2026-10-04 : 0 rejet sur 21 058 états, 0 sur 21 036 parentes, conforme à l'attente du gel |
| 4 — amarrage | **fait comme outil**. Jeu complet d'`esr1` **interrompu à 6 354 / 21 058** le 2026-10-05 à 12:29 (voir §0). Graine 20260929, travail `data/amarrage/esr1/complet/m_6.5`, stable et reprenable. Cadence 451 ligands/h, 0,0310 cœur-h/ligand contre 0,0285 prédit. **Vina n'écrit pas ses poses atomiquement** : vérifier avec `verifier_poses.py` avant toute reprise |
| 5 — rescoring | **fait sur le sous-échantillon**. Voir §9 |
| 6 — consensus | **n'existe pas, et son objet N'EST PAS MESURÉ** (§9 et note ci-dessous). La formule d'origine, conservée ici, disait « n'a pas d'objet démontré » — elle affirmait plus que ce qui est établi. La règle qui décidera de son sort est **déclarée depuis le 2026-10-04**, avant la mesure (§9 bis) |
| 7 — validation | **écrite ET exécutée de bout en bout** le 2026-10-05, sur le sous-échantillon d'`esr1`, code 0. Trois défauts trouvés à ce premier passage, qu'aucune épreuve de refus ne révélait (voir §9 ter). 22/22 contrôles légers éprouvés ; le §6 et le §3 éprouvés séparément |
| §8 — diagnostic | **fait**. σ(AUC) = 0,002626 contre demi-largeur d'IC 0,025718, rapport 10,2 %. Exhaustivité figée à **8** pour les trois cibles. Déterminisme vérifié : 1 530/1 530 scores identiques |

> ### ⚠ NOTE DU 2026-12-03 sur la ligne « 6 — consensus ». Décision du 2026-12-02, issue (ii)
>
> La formule d'origine — « n'a pas d'objet démontré » — est **conservée dans la
> ligne ci-dessus** et n'est pas effacée. Elle est annotée parce qu'elle affirmait
> une absence, quand ce qui est établi est une **absence de mesure** : le constat
> du §9 repose entièrement sur quatre intervalles de confiance **jamais calculés**,
> dont le code n'existe pas. Établissement aux entrées **J19 et J20** de
> `journal/decisions.md`, décision à l'entrée **J22**.
>
> **« NON MESURÉ » N'ENGAGE PAS À CONSTRUIRE L'ÉTAPE 6**, et c'est le point qu'une
> lecture rapide inverserait. Les deux moitiés de la ligne sont **compatibles et
> toutes deux vraies** :
>
> - **« n'existe pas »** est un fait de code, vérifié : il n'y a pas de
>   `scripts/06_*`, et `src/criblage/consensus/__init__.py` ne contient aucune
>   fonction. Ce fait n'est **pas** annoté — il tient.
> - **« son objet n'est pas mesuré »** est un fait de dossier : rien dans le dépôt
>   ne soutient ni l'utilité de cette étape, **ni son inutilité**.
>
> Ce que la note retire est donc une **justification**, pas une décision. La règle
> du §9 bis reste la seule chose qui décidera du sort de l'étape 6, elle est
> déclarée depuis le 2026-10-04, et **elle n'est pas rouverte ici** : la mesurer
> pour de vrai relève d'un **protocole 09 successeur**, l'issue (i) de J19, qui
> demande du code inexistant et porterait sur un jeu de portée déclarée moindre
> que celle que le §9 bis exige.

---

## 7. Décisions arrêtées, à ne pas rouvrir sans passer par le journal

- **Récepteur DUD-E tel quel**, trous non comblés, protonation conservée.
- **Exception nommée sur `aces`** : retrait des 4 hydrogènes `HSG` des cystéines
  engagées dans un pont disulfure (impossibilité chimique), et correction du
  rotamère d'`ARG46` qui s'interpénétrait avec `GLU163` (NE–OE1 à 1,953 Å). Les
  deux sont **nécessaires et suffisantes**. Conséquence déclarée au §12.7 : le
  récepteur d'`aces` n'est plus celui que DUD-E distribue, alors que la
  référence y a été mesurée.
- **Centre de boîte = centroïde** du ligand co-cristallisé ; **dimensions =
  étendue + 2m**, `m` = 6,5 Å. Le centroïde ne coïncide pas avec le milieu de
  l'étendue, donc les marges diffèrent d'une face à l'autre. **Et surtout : la
  boîte décrit l'espace de recherche, non l'enveloppe des poses** — 2,15 % des
  poses d'`esr1` en sortent, jusqu'à 1,112 Å.
  **Examen du 2026-12-02, étape J20 du journal — ce qui tient d'abord.** Le choix
  de `m` = 6,5 **est soutenu par ce qui est inscrit au dépôt** : la décision
  consignée est le *maximum observé du balayage*, et les **six** AUC du tableau
  qui le donnent concordent **exactement, à la sixième décimale, chacune avec son
  propre `auc_reglage.json`**. Le réglage que le pipeline applique n'est pas en
  cause. En revanche, les **deux commentaires secondaires** du balayage reposent
  sur un bootstrap apparié **jamais calculé** — aucun artefact ne porte ses
  bornes, et le code n'a jamais existé — et ils **tirent en sens contraires** :
  « `m` = 6,5 domine 3,5, 5,0 et 8,0 de façon distinguable du bruit » (journal du
  2026-09-29, absent d'ici) joue **pour** le réglage, et la limite du plateau du
  **§10 de ce document** joue **contre**. **Aucun des deux n'est établi, et aucun n'est démenti** :
  « non mesuré » n'est pas « faux ». Détail et preuves à l'entrée J20 ; rien n'est
  effacé ici.
- **Conformère unique** par molécule, ETKDG + MMFF, graine 20260927 passée **à
  chaque molécule** et non avancée d'appel en appel : indépendance à l'ordre et
  au parallélisme.
- **Amarrage** : exhaustivité 8, graine 20260929, **un seul fil par amarrage**.
  À graine égale, Vina n'est déterministe qu'à nombre de fils égal.
- **Agrégation des états multiples par identifiant DUD-E**, au meilleur score —
  non par squelette InChIKey, qui perdrait 1 837 leurres sur `esr1` et
  dédupliquerait les doublons exacts. Interprétation datée du 2026-09-28.
  `effectifs_bruts` est **infléchi** par cette lecture, et c'est écrit.
- **Convention de signe** : le score de classement est l'**opposé** de
  l'affinité Vina. L'agrégation « max » du gel porte sur ce score, non sur
  l'affinité brute — les confondre retiendrait la pire pose de chaque parente.
- **Rescoring** : Vina + Vinardo, `score_only`, API Python. **Critère
  d'admissibilité : une fonction est admissible si sa capacité de mémorisation
  est nulle**, non selon qu'elle a vu ou non nos cibles — Vina lui-même a été
  entraîné sur PDBbind 2007, et DOCK 3.6 a aussi des paramètres ajustés. Le
  critère écarte **toute fonction apprise**, délibérément ; son motif principal
  ne dépend d'aucune fuite : opposer un modèle appris de haute capacité à une
  référence physique **change la question posée**.
- **Dénominateur des métriques : la PARENTE**, décision du 2026-10-05 qui
  tranche la tension que le §5 du protocole et le manifeste de l'étape 2
  renvoyaient tous deux à l'étape 7. `effectifs_bruts` se lit **« non
  dédupliqués », non « non agrégés »** : états → parentes défait un artefact
  **qui est le nôtre** (notre étape 2 produit plusieurs conformères par
  identifiant DUD-E, et un identifiant désigne un composé), tandis que
  parentes → InChIKey défairait le contenu du fichier de DUD-E, ce que
  `effectifs_bruts` interdit. Sur `esr1` : 21 046 parentes contre 21 068 états,
  les 22 surnuméraires étant **toutes des leurres**, écart nul sur les actifs.
  **Écart à la lettre du gel, assumé au nom d'une autre clause du même gel**,
  donc jamais implicite : les **trois** AUC sont calculées et rapportées, celle
  sur parentes décide, et un `ecart_agregation_auc` est ajouté en métrique
  secondaire à côté de l'écart de déduplication que le gel exige déjà. Les deux
  écarts se signalent en toutes lettres au-delà d'un millième.
- **Filtrage en régime C** : le filtre rend un verdict et **n'est pas appliqué à
  l'évaluation**. Motif mesuré : en régime A, rejeter une fraction `f` de leurres
  au rang le plus mauvais gonfle l'AUC de `f × (1 − A)` par pure arithmétique —
  20 % de rejets portent l'AUC d'`esr1` de 0,798 à 0,838. Le pire rang est
  conservateur pour un **échec**, il devient une **pompe** pour un **rejet
  délibéré**. Et le gain se concentre là où l'amarrage échoue : rejeter les
  leurres aux meilleurs scores gagne +0,110, aux pires scores +0,004.
  **Examen du 2026-12-02, étape J20 — les deux jambes de ce motif ne sont pas
  dans le même état, et la première est un RENFORCEMENT.** La **jambe
  arithmétique** — les 20 % de rejets portant l'AUC de 0,798 à **0,8387** — est
  **vérifiée exacte à la main** contre la `formule_generale` de
  `src/criblage/filtrage/artefact.py:44`, à l'AUC artefactée 0,798352 : 12 cellules
  sur 12 de la grille `g × f`, 5 sur 5 de la colonne formule, 3 sur 3 de la table
  `f = g`. **Elle suffit seule à justifier le régime C**, et elle se démontre au
  tableau sans aucune donnée. La **jambe de concentration** — les +0,110 et
  +0,004 — est une **simulation Monte-Carlo à quarante répétitions par taux,
  irreproductible par construction** : aucune graine n'est consignée, aucun code
  du dépôt ne fait ce tirage, et une relance produirait d'autres chiffres au lieu
  de retrouver ceux-là. **Elle n'est pas démentie, elle n'est pas soutenue** — le
  mécanisme est arithmétique et le sens de l'effet évident, mais « probablement
  juste » n'est pas « mesuré ». À noter, parce que cela inverse l'ordre réel :
  l'entrée du 2026-09-30 titrait cette seconde jambe « **l'argument plus fort** ».
  C'est la jambe vérifiée qui porte la décision.
  **Et un MOTIF d'affichage, inscrit comme motif et non comme coquille : écrire
  dans la prose une valeur raccourcie en calculant avec la valeur complète.** Deux
  instances dans ce seul tiret, et c'est ce qui en fait un motif :

  | écrit | valeur du calcul | mécanisme du raccourci |
  |---|---|---|
  | « 20 % de rejets portent l'AUC […] à **0,838** » | 0,838682 | **troncature** à trois décimales — l'arrondi correct serait **0,839** |
  | « Table complète, **à A = 0,798** » (journal, 2026-09-30) | 0,798352 | **arrondi correct**, mais à une précision insuffisante : à 0,798 **une seule cellule sur douze** tombe juste, les douze tombent à 0,798352 |

  Les deux raccourcis ne sont donc pas la même opération — l'un n'arrondit même
  pas juste, l'autre arrondit juste mais trop court — et ils ont la **même
  conséquence pour le lecteur** : refaire le calcul sur la valeur écrite donne un
  résultat différent de celui consigné. **DÉFAUT D'AFFICHAGE, PAS DE CHIFFRE** :
  la valeur calculée est juste dans les deux cas, c'est son écriture qui est
  courte. Qui refait le gain à 20 % obtient **0,8387** et croira à un désaccord
  avec le « 0,838 » ; qui refait la table à A = 0,798 échouera sur onze cellules.
  Consigné pour que ni l'un ni l'autre ne soit pris pour une erreur de fond.

---

## 8. Contrôles — leur philosophie est le cœur du projet

267 refus bloquants dans le code. Les principaux :

- **conservation** des atomes (étape 1), des molécules (2), des observations (5),
  du dénominateur de poses (5) ;
- **additivité** de la normalisation, vérifiée sur le fichier **relu du disque** ;
- **exception sur les thiols** : la condition est vérifiée par le **code**, non
  déduite de la déclaration ; aucun atome lourd retirable ; **aucun atome
  corrigé ne peut être dans la boîte d'amarrage**, ce qui rend structurellement
  impossible qu'une correction modifie un score ;
- **cohérence de signe** de l'AUC (bloquant) ;
- **déterminisme** à graine égale (bloquant) ;
- **taux de rejet du filtre** nul attendu sur un jeu de référence, l'attente
  étant déclarée **par nature de jeu** et déterminée par le gel — imposer zéro
  partout rendrait le filtre inutilisable en prospectif, et *un contrôle qu'on
  désactive ne protège plus rien* ;
- **concordance grille/directe** du rescoring (bloquant, seuil 0,01 kcal/mol) ;
- **schéma des relevés versionné**, exigé par la reprise : vérifier la présence
  d'une clé ne suffit pas, la forme change dès qu'une décision change ;
- **tout rejet du filtre contredit par un amarrage réussi refuse** : un contrôle
  réfutable par les mesures déjà au dépôt doit l'être **automatiquement**, non
  sur relecture. C'est la différence entre un dépôt qui conserve des mesures et
  un dépôt qui s'en sert.

**Alertes non bloquantes**, consignées au registre et affichées en bandeau avant
le verdict : RMSD d'auto-amarrage > 2 Å (jamais bloquant — un diagnostic qui
arrêterait `aces` ou `casp3` déciderait de leur sort au vu d'une mesure faite
sur elles), asymétrie des échecs, marges asymétriques, récepteur corrigé, poses
hors boîte, fonctions quasi redondantes.

**Règle sur la place des contrôles** : un contrôle dont l'échec **bloque** se
voit ; un contrôle dont l'échec **n'alimente qu'un chiffre** ne se voit que si
quelqu'un lit le chiffre. Le sens d'erreur favorable n'est pas une propriété des
contrôles, c'est une propriété de **leur place dans le pipeline**.

---

## 9. Ce qui décide de l'étape 6

Rescoring du sous-échantillon d'`esr1`, 1 530 molécules, 26 524 poses-fonctions.

| | AUC |
|---|---|
| vina | 0,798696 |
| vinardo | 0,786087 |
| consensus, moyenne des rangs | 0,803317 |
| consensus, scores centrés-réduits | 0,802597 |

Spearman des rangs par molécule **0,836**, Kendall **0,650**, même pose retenue
dans **46,9 %** des cas. La divergence est donc réelle — mais nécessaire, non
suffisante.

**Bootstrap apparié, 2 000 réplicats, mêmes parentes :**

| différence | observée | IC 95 % | |
|---|---|---|---|
| consensus (rangs) − vina | +0,00462 | [−0,00512, +0,01407] | **contient 0** |
| consensus (centrés) − vina | +0,00390 | [−0,00593, +0,01343] | **contient 0** |
| vinardo − vina | −0,01261 | [−0,03100, +0,00520] | **contient 0** |
| entre les deux variantes | +0,00072 | [−0,00060, +0,00211] | **contient 0** |

**Aucune des quatre différences n'est distinguable de zéro.** L'étape 6 n'a donc
pas d'objet démontré, et ce constat est **consigné avant toute conception** —
c'est la seule chose qui empêchera plus tard de chercher la variante de
consensus qui sauve le résultat.

> ### ⚠ NOTE DU 2026-12-03 — CE CONSTAT N'EST PAS MESURÉ. Décision du 2026-12-02, issue (ii)
>
> Rien n'est effacé ci-dessus : le tableau, les quatre différences et la phrase
> restent. Ce qui est retiré est leur **statut d'établi**. Établissement complet
> aux entrées **J19 et J20 du 2026-12-02** de `journal/decisions.md`, et décision
> à l'entrée **J22** ; les preuves ne sont pas dupliquées ici.
>
> **« NON MESURÉ » N'EST PAS « FAUX ».** Les quatre différences sont
> peut-être indistinguables de zéro — **c'est même l'issue attendue**, le §9 bis
> ci-dessous ayant porté *avant tout calcul* la prédiction d'un IC ≈ [+0,0020 ;
> +0,0072], distinguable mais sous le seuil d'ampleur. Ce qui est établi est
> qu'**aucun artefact du dépôt ne le soutient**.
>
> **Les quatre intervalles de confiance n'ont jamais été calculés.** Zéro
> occurrence dans l'historique toutes branches, aucun fichier supprimé, et **le
> code n'existe pas** : ni `src/criblage/validation/incertitude.py:163` ni
> `src/criblage/validation/metriques_reglage.py:127` ne prennent deux vecteurs de
> scores sur les mêmes parentes, et aucune ne rend une différence. Or **la phrase
> en gras ci-dessus repose entièrement sur eux** — une différence observée ne dit
> rien seule.
>
> **Deux des quatre AUC du tableau sont CONTREDITES, et non simplement non
> soutenues** — par **quatre fichiers, sur trois chemins d'écriture et deux
> exécutions** :
>
> | | écrit ci-dessus | artefacts | |
> |---|---|---|---|
> | vina | 0,798696 | 0.798696 | **concorde** |
> | vinardo | 0,786087 | 0.786034 | **CONTREDITE** |
> | consensus, moyenne des rangs | 0,803317 | 0.803301 | **CONTREDITE** |
> | consensus, scores centrés-réduits | 0,802597 | 0.802597 | **concorde** |
>
> **Les quatre estimations ponctuelles sont les soustractions de ce tableau, et
> le partage est INÉGAL — trois empoisonnées, une saine.** Par la règle inscrite
> à J20 : un chiffre dérivé est sain si sa source concorde, empoisonné si sa
> source est démentie.
>
> | différence | écrite | depuis les artefacts | |
> |---|---|---|---|
> | consensus (rangs) − vina | +0,00462 | +0,004605 | empoisonnée |
> | consensus (centrés) − vina | +0,00390 | +0,003901 | **SAINE** |
> | vinardo − vina | −0,01261 | −0,012662 | empoisonnée |
> | entre les deux variantes | +0,00072 | +0,000704 | empoisonnée |
>
> La deuxième est mieux que dérivable : `data/rescoring_execution.log` l'émet
> **littéralement**, à `+0.003901`. La première y figure aussi — mais à
> `+0.004605`, c'est-à-dire **pas** la valeur écrite ci-dessus.
>
> **CE QUI TIENT DANS CE MÊME §9, et il ne faut pas lire la note plus largement
> qu'elle ne porte : le §9 est MIXTE, pas faux en entier.** Spearman **0,83602**,
> Kendall **0,65046** et les **46,9 %** ont du **code** —
> `scripts/05_rescorer.py:337-373` — **et un artefact** qui les porte aux trois
> valeurs exactes, `data/rescoring_execution.log`. **Ils concordent.** Deux des
> quatre AUC concordent également, dont `vina`. La divergence entre les fonctions
> de score, qui est ce que ce paragraphe établit de plus utile, **est mesurée**.
>
> **Ce que la note n'atteint pas** : le principe que la comparaison pertinente est
> **appariée**, invoqué plus bas et cité par le protocole 08 gelé, est un argument
> de méthode et ne dépend d'aucun de ces chiffres. En revanche l'**erreur type
> marginale 0,0145** du dernier paragraphe n'est portée par aucun artefact — les
> seules correspondances trouvées sous `data/` sont fortuites, dans des jeux
> d'entrée tiers, et refusées comme provenance.
>
> **CE QUE LA NOTE N'ÉTABLIT PAS** : elle n'établit pas que l'abandon de l'étape 6
> fût erroné. Elle établit qu'**il n'est pas justifié par ce qui est inscrit**, et
> c'est tout ce qu'on sait.

**Ce que le constat ne dit pas** : il ne dit pas que le consensus est inutile en
général. Il dit qu'il n'apporte rien de distinguable **sur ce sous-échantillon de
1 532 parentes à 3:1**. Le jeu complet d'`esr1` compte 21 068 états pour 21 046
parentes à 54:1, quatorze fois plus, où un gain de +0,0046 pourrait devenir
distinguable. **Le mesurer là serait légitime** — `esr1` est la cible de
développement, c'est exactement ce que le §10.1 autorise. Ce qui en sortirait
serait de le mesurer sur `aces` ou `casp3` pour décider. Coût : ≈ 600 cœur-heures
d'amarrage, ≈ 1,8 jour sur 14 travailleurs.

**La comparaison pertinente est toujours appariée.** L'erreur type marginale
d'une AUC vaut ici 0,0145 ; comparer à cette erreur-là un écart entre deux AUC
calculées sur les mêmes molécules serait trop conservateur.

### 9 bis. La règle qui décidera, déclarée le 2026-10-04 avant le lancement

Entrée complète au journal des décisions, 2026-10-04. Elle est écrite **avant**
l'amarrage du jeu complet, et son objet est de rendre la recherche de « la
variante qui sauve le résultat » impossible plutôt qu'interdite.

> **L'étape 6 est RETENUE si et seulement si la borne inférieure de l'IC 95 % de
> la différence appariée consensus − vina dépasse 0,002626. Sinon elle est
> ABANDONNÉE définitivement**, et le pipeline est figé au rescoring Vina seul.

- **Dispositif** : jeu complet d'`esr1`, 21 046 parentes, agrégation `max` sur le
  score de classement, bootstrap **apparié** sur les parentes, **10 000**
  réplicats (la méthode du gel, non les 2 000 d'un diagnostic), IC 95 %
  percentile.
- **Trois cas sont des abandons** : IC contenant zéro ; IC entièrement négatif ;
  IC excluant zéro par le haut sans que la borne basse dépasse le seuil —
  distinguable sans être exploitable.
- **Le seuil est σ(AUC) = 0,002626**, inter-réexécutions, mesuré le 2026-09-30.
  **Fixé sur une mesure déjà acquise, et non sur le σ du jeu complet** : celui-ci
  sera probablement plus petit, et l'adopter desserrerait le critère au moment
  où il décide.
- **Ce n'est pas une comparaison homogène** : σ est la variabilité d'une AUC
  marginale, le seuil s'applique à une différence appariée. La grandeur homogène
  — σ de la différence appariée entre réexécutions — n'est pas mesurée et
  coûterait ≈ 3 000 cœur-heures. Elle est très probablement **plus petite**, les
  deux AUC d'un même passage partageant le bruit d'amarrage. **Le sens de l'écart
  est donc connu : le seuil est plus sévère que nécessaire**, et c'est ce qui le
  rend défendable.
- **L'ensemble des variantes est clos à deux** — moyenne des rangs, scores
  centrés-réduits. Aucune troisième ne pourra être ajoutée après la mesure.
- **Choix de variante, si les deux franchissent le seuil : la moyenne des
  rangs**, sur un critère indépendant de toute AUC — elle est invariante sous
  toute transformation monotone de chaque fonction, quand le centrage-réduction
  suppose échelles et formes comparables. **La règle s'applique même si les
  centrés-réduits mesurent l'AUC la plus haute.** Réserve consignée : l'ordre des
  deux variantes sur le sous-échantillon est déjà connu et concorde avec le
  critère — celui-ci n'est donc pas choisi à l'aveugle, et l'entrée de journal
  le dit.
- **Prédiction datée, mise en jeu** : IC attendu ≈ **[+0,0020 ; +0,0072]**, donc
  distinguable mais **sous** le seuil d'ampleur ⇒ abandon attendu. Un démenti
  obligera à expliquer la projection par √n avant de conclure.

---

## 9 ter. Premier passage de l'étape 7 — les lignes de base battent le pipeline

Sous-échantillon 3:1 d'`esr1`, 1 532 parentes. **Passage de validation du code,
non une mesure opposable** : le gel réserve l'AUC opposable au jeu complet.
Entrée complète au journal, 2026-10-05.

| | AUC | IC 95 % |
|---|---|---|
| pipeline (rescoring Vina) | **0,796963** | [0,769586 ; 0,822507] |
| Vina brut | 0,798352 | [0,771640 ; 0,823686] |
| **similarité 2D** | **0,896706** | [0,871178 ; 0,919301] |
| **propriétés seules** | **0,891237** | [0,872753 ; 0,907596] |
| AUC pondérée par grappe | 0,782883 | — |

**Les deux lignes de base triviales battent le pipeline d'environ 0,095.** La
condition de lecture du §7 se déclenche dans le sens le plus défavorable : écart
pipeline − propriétés = **−0,0943**, négatif et non seulement faible. Le verdict
écrit en toutes lettres qu'*une réussite éventuelle ne peut pas être attribuée à
l'amarrage*. **Le rescoring n'apporte rien** : −0,0014 contre le score brut.

Ce qui l'explique, mesuré à ce passage : similarité au plus proche voisin **0,6775**
entre actifs contre **0,2003** des actifs aux leurres, écart **+0,4772**. C'est
le biais topologique des leurres DUD-E, déclaré au §12.4 du protocole et
désormais **mesuré sur nos données**. Et 383 actifs ne forment que **251
grappes**.

**Ce que cela ne dit pas** : rien sur `aces` ni `casp3` (§10.1), et rien sur le
jeu complet à 54:1. Ce que cela déplace : le franchissement des barres devient
encore moins probable qu'estimé le 2026-09-25, et une réussite serait d'autant
plus suspecte d'être un effet de jeu.

---

## 10. Limites déclarées, à ne pas oublier au verdict

- **§12.7 aggravé pour `aces` seule** : son récepteur est corrigé.
- **§12.10** : 51,76 % des actifs de `casp3` portent un motif électrophile de
  protéase à cystéine contre 7,93 % des leurres (6,52×), et le ligand de 2CNK
  est covalent (CYS163 SG — C7 à 1,816 Å). Spécificité établie par **deux
  témoins négatifs** : enrichissement 0,428 sur `aces`, 0,099 sur `esr1`.
  **Ce que cela n'implique pas** : aucun désavantage face à la référence, DOCK
  3.6 ayant mesuré 0,7194 en non covalent sur cette même population. Ce que cela
  implique : un plafond absolu, et un risque que l'enrichissement vienne du tri
  physicochimique (42,71 % d'acides chez les actifs contre 15,42 %).
- `m` est réglée sur le score Vina **brut**, non sur le consensus. Le jeu amarré
  **n'est pas filtré**. Le sous-échantillon est à **3:1** quand le verdict sera à
  54:1. Tout réglage de `m` postérieur aux étapes 3, 5 ou 6 est un **second
  réglage**, avec `post_hoc = true`.
- **Plateau de `m`** : 6,5 ne se distingue ni de 5,75 ni de 7,25. Le choix dans
  cet intervalle n'est pas soutenu par la mesure.
  **Annotation du 2026-12-02, étape J20 : CETTE LIMITE N'EST PAS MESURÉE.** Elle
  repose sur deux intervalles d'un bootstrap apparié **jamais calculé** — aucun
  artefact du balayage ne porte de borne, les 37 clés de ses artefacts n'en
  comportent aucune, et le code n'a jamais existé dans l'historique. **Le plateau
  existe peut-être ; rien au dépôt ne l'établit.** La limite est conservée telle
  quelle, non effacée, et lue désormais comme *non mesurée* et non comme mesurée.
  **Symétrie à ne pas perdre** : l'affirmation inverse — que 6,5 **domine** 3,5,
  5,0 et 8,0 — repose sur les intervalles du **même** bootstrap et n'est pas
  établie davantage. Annoter celle-ci ne crédite donc pas celle-là. Ce qui tient
  est le tableau d'AUC lui-même, concordant avec six artefacts : voir la note du
  **§7 de ce document**, au tiret sur la boîte, et l'entrée J20 pour les preuves.
  **Pourquoi cette annotation compte autant qu'une correction de chiffre
  flatteur** : le §12 l'écrit déjà — *une limite excessive n'est pas du côté sûr*,
  et **une limite infondée use la crédibilité de celles qui sont justes.** Les
  suivantes de cette liste ne sont pas levables ; celle-ci n'est pas mesurée.
- **Conformère unique** : biais **conservateur**, qui pénalise les actifs
  (41,8 % de cycles saturés contre 24,9 % chez les leurres) et déprime donc
  l'AUC — il ne peut pas fabriquer une fausse réussite.
- **σ d'amarrage sur les cibles d'étalonnage : critère affaibli, déclaré le
  2026-10-04.** Le §8 sera mesuré sur un **sous-échantillon 3:1** d'`aces` et de
  `casp3` (≈ 372 cœur-h, ≈ 1,1 jour) et non sur les jeux complets (5 358 cœur-h,
  ≈ 16 jours), le diagnostic ne dépendant pas de la taille du jeu. **Les deux
  termes du critère portent sur le sous-échantillon de la cible, jamais σ d'un
  sous-échantillon contre l'IC du jeu complet** — le piège que l'interprétation
  du 2026-09-28 a fermé. Conséquence déclarée : le critère étant un rapport, un
  petit jeu gonfle son dénominateur et **affaiblit le test** ; `casp3` n'a que
  199 actifs, son critère sera donc plus facile à franchir que celui d'`esr1`.
  Le rapport σ / demi-largeur est consigné par cible pour que ce soit visible.
  **Ce σ ne peut pas rouvrir l'exhaustivité** (ce serait régler un paramètre sur
  une cible d'évaluation) : s'il dépasse la demi-largeur, le verdict écrit que
  l'AUC de cette cible est moins stable que son IC ne le suggère. Rapporté, non
  décisionnel.
- ~~**Le §0.4 attend son code**~~ — **levé le 2026-10-05.** `validation/gel.py`
  recalcule les quatre empreintes du §0 et refuse en `INTEGRITE`, et un
  cinquième contrôle compare le document au gel. Les six refus sont **éprouvés**
  par `scripts/eprouver_controles.py`, dont celui qui reproduit le défaut réel
  du §13.
- ~~**L'étape 7 n'a jamais tourné de bout en bout.**~~ **Levé le 2026-10-05** :
  premier passage sur le sous-échantillon d'`esr1`, code 0. Il a révélé **trois**
  défauts qu'aucune épreuve de refus ne révélait — lignes de base calculées sur
  la mauvaise population, un `relative_to` de la même classe que celui corrigé
  la veille sur place et non en classe, et deux formes de relevés incompatibles.
  **L'étape 7 n'a en revanche jamais tourné sur un jeu complet** : le coût du
  bootstrap, de l'asymétrie chimique exacte (≈ 4,3 · 10⁸ paires) et du jackknife
  y est d'un autre ordre, et n'est pas mesuré.
- **Vina n'écrit pas ses poses atomiquement.** Une interruption laisse un fichier
  tronqué, que l'étape 4 reprendrait comme valide. `verifier_poses.py` le
  détecte, **sauf si la troncature tombe sur une frontière de modèle** — cas
  observé le 2026-10-05 : les 3 fichiers en vol passaient les quatre contrôles
  structurels. Seule la capture des ligands en vol **avant** l'arrêt permet de
  les écarter, d'où l'option `--aussi`. Après une coupure non préparée, cette
  information n'existe pas.

---

## 11. Ce qui reste à faire

1. **Trancher les deux décisions ouvertes du protocole 08** — la ligne 1724 et
   le témoin bloqué de la ligne 2128, détaillées au **§0.1** avec ce que chacune
   changerait ou non aux chiffres consignés. Ce sont les seules actions encore
   disponibles sous le gel 08, et elles appartiennent à Djamal Lasri, **datées au
   journal, hors de toute exécution**. Rien ne se tranche en lançant.
2. **Décider si l'étape 6 a un objet.** La règle est déclarée (§9 bis) et ne se
   rouvre pas au vu du résultat. **Mais la mesure qui l'applique n'a pas eu
   lieu** : elle demandait le jeu complet d'`esr1`, et l'amarrage s'est arrêté à
   **30,2 %** le 2026-10-05 (§0 bis). Elle reprend avec lui, pas avant.
   *Correction du 2026-12-02.* Ce point annonçait « la mesure qui l'applique est
   en production depuis le 2026-10-04 sur le jeu complet d'`esr1` ». **Aucun
   artefact ne porte cette mesure, à aucune date et sur aucun jeu**, et elle n'a
   pas d'implémentation : il n'existe pas de `scripts/06_*` — les scripts passent
   de 05 à 07 — et `src/criblage/consensus/` ne contient qu'un `__init__.py`. Le
   seul artefact de consensus du dépôt est `diagnostic_consensus`, dans le
   rapport de l'étape 5, **sous-échantillon 3:1**, AUC ponctuelles, daté des
   2026-09-30 et 2026-10-01 — un *diagnostic*, nommé tel, quand le §9 bis exige
   le jeu complet, un bootstrap apparié et 10 000 réplicats. Ce qui était
   effectivement en production le 2026-10-04 à 22:14 est **l'amarrage** du jeu
   complet, premier prérequis de la mesure : arrêté le 2026-10-05 à 12:29 à
   6 354 / 21 058, dernière écriture à 12:23, et **rien d'écrit sous `data/` ni
   `resultats/` entre le 2026-10-06 et le 2026-11-28**. Le commit `44a53e7`, qui
   consignait cet arrêt, n'a pas corrigé ce point.
   **Le doute qui reste, nommé plutôt que levé** : si « en production »
   désignait l'amarrage, la phrase était vraie à l'écriture (entrée en `bfa0fce`
   le 2026-10-04) et devenue fausse le lendemain — un défaut de tenue ; si elle
   désignait la mesure, elle était **aspirationnelle dès l'écriture**. Le texte
   d'origine ne permet pas de trancher, et il n'est pas tranché ici.
3. Produire les **jeux complets** de ligands (58 670 parentes, ≈ 1 672 cœur-h
   d'amarrage, ≈ 5 jours sur 14 travailleurs). `esr1` **interrompu**, 6 354 /
   21 058 ; `aces` et `casp3` restent à produire, et ne peuvent l'être qu'une
   fois les paramètres des étapes 1 à 6 figés et empreintés (§10.2 du protocole).
4. ~~Écrire l'**étape 7**.~~ **Fait le 2026-10-05** : écrite *et* exécutée de
   bout en bout sur le sous-échantillon d'`esr1`, code 0, avec bootstrap
   stratifié, contrôle BCa, quatre lignes de base, métriques secondaires,
   contrôles de biais, règle de décision et écart de déduplication. Trois défauts
   trouvés à ce passage, qu'aucune épreuve de refus ne révélait (§9 ter).
   **Jamais exécutée sur un jeu complet**, dont le coût n'est pas mesuré.
5. ~~Porter le **contrôle d'empreinte du §0.4**.~~ **Fait** le 2026-10-05
   (`validation/gel.py`), avec un cinquième contrôle de cohérence document/gel
   que le protocole ne prévoyait pas.
6. Mesurer **σ d'amarrage sur `aces` et `casp3`**, sous-échantillon 3:1,
   dispositif entièrement déclaré au journal le 2026-10-04 — **après** la
   décision sur l'étape 6, pour rendre la question du §10.2 sans objet plutôt
   que discutable. Ne consomme pas le passage unique du §10.3 :
   `diagnostiquer_reproductibilite.py` n'écrit pas de `verdict.json`, et c'est
   structural. Inscription au registre `journal/evaluations.md` obligatoire.
7. ~~**Contrôle de cohérence document/gel**, point ouvert du 2026-10-04.~~
   **Fait** : `controler_coherence_document_gel`,
   `src/criblage/validation/gel.py:159`, cinquième contrôle du §0 — **le même que
   celui du point 5**. Le §5 (tableau des modules de l'étape 7) et le §10 le
   donnaient déjà fait, quand ce point le laissait « ouvert » et « à trancher » :
   **contradiction interne au document, non simple doublon.** Les empreintes
   protègent contre une modification non déclarée, pas contre une incohérence
   interne : c'est ainsi que le §13 avait pu affirmer neuf jours durant un statut
   que le gel avait quitté.

---

## 12. Discipline de travail attendue

Ce projet a une exigence inhabituelle, et elle est le cœur du travail :
**l'honnêteté méthodologique prime sur l'avancement.**

- **Ne jamais affirmer un chiffre sans l'avoir mesuré.** Six défauts de ce type
  ont été commis et consignés ; chacun avait la même forme.
  **Un septième, daté du 2026-12-02, et il est instructif parce qu'il était
  inscrit dans un gel.** J'avais annoncé, depuis l'étape I et jusque dans
  `frontiere_du_gel.exemple_d_amendement` du gel 08 — version 0.13.0, écrite
  **avant** le gel — que « le jackknife est degenere a 8 positifs » et que
  c'était l'amendement probable. **Sans l'avoir vérifié.** L'étape J16 l'a
  mesuré : à 8 positifs, sur les **25** colonnes à bornes de R1, le BCa est
  **calculable partout** — zéro non calculable, les 18 alertes empruntant toutes
  la branche « désaccord chiffré » et aucune la branche « BCa non calculable ».
  L'exemple était faux **deux fois** : le cas était déjà traité par
  l'implémentation, et il ne se présente même pas. **Il reste en place**, le
  corriger étant un amendement du protocole : un défaut connu, reconnu, laissé
  et démenti au journal — le traitement que ce dépôt a déjà appliqué deux fois.
  *Le coût réel d'un chiffre non mesuré : celui-là a servi d'exemple canonique
  de ce qu'est un amendement, dans le gel lui-même, jusqu'à ce qu'on le mesure.*
  (Ce compteur est celui de ce tiret ; il ne se confond pas avec le « sixième
  défaut » de l'étape J17, qui compte les défauts trouvés depuis le gel 08 et
  qui est, lui, de la **troisième** forme ci-dessous.)
- **Un essai de validation se dimensionne par le mode de défaillance cherché**,
  pas par la commodité. *Un essai qui ne peut pas échouer ne valide rien.*
  Exemples réels : 20 actifs triés par nom ne pouvaient pas révéler un biais de
  classe ; deux statistiques ne pouvaient pas révéler une dispersion ; une
  molécule ne pouvait pas révéler un taux de 2 %.
- **Trois formes d'un compteur fautif, par gravité croissante** :
  compter **trop peu** (se corrige en agrandissant) ; compter **la mauvaise
  chose** (reste faux à n'importe quelle taille, et résiste donc à
  l'agrandissement) ; compter **la bonne chose sur la mauvaise population** (ne
  se corrige que par une question qu'on ne pense pas à poser — *sur quoi ce
  compte porte-t-il ?* — et une population sélectionnée par un échec antérieur
  est biaisée **dans le sens exact du phénomène mesuré**).
- **Quatrième forme, aggravation de la première, apprise le 2026-10-05** :
  **produire un intervalle de confiance qui masque qu'on a compté trop peu.**
  Un bootstrap ré-échantillonne *ce qui a été tiré* ; il ne dit donc rien de la
  masse non tirée. *Un IC calculé sur un échantillon qui n'a pas vu la queue ne
  dit rien de la queue* — et il est étroit **parce qu'**il est faux. Cas réel :
  coût de l'étape 2 prédit à 25,0 min, IC [23,1 ; 27,0], réalité 42 min 02 s,
  à partir de 400 états sur 21 068. Compter trop peu annonce au moins son
  incertitude par sa largeur ; un IC sur échantillon trop petit annonce une
  précision qu'il n'a pas. Pour une grandeur à queue lourde, prédire le
  **total** par un temps de mur, ou borner la queue par une variable
  structurale, plutôt que tirer à l'aveugle.
- **Un seuil ne protège rien s'il s'applique à une population non vérifiée.**
- Si l'utilisateur affirme qu'une règle, un chiffre ou une décision est
  antérieure, **vérifie-le dans le dépôt avant de l'écrire**. Cela s'est produit
  trois fois, et la mémoire resserrait toujours dans le même sens : une
  fourchette devenait un point, une discussion devenait une règle validée, une
  intention devenait une condition remplie.
- **Si une instruction repose sur une prémisse fausse, dis-le avant
  d'exécuter.** C'est arrivé : une conception entière a été élaborée pour
  résoudre un problème inexistant.
- Préfère **un contrôle qui refuse par défaut** à une autorisation sur renvoi :
  une décision au journal peut se prendre à la légère, un refus par défaut
  oblige à écrire pourquoi on l'écarte.
- **Écris les limites** plutôt que de les laisser déduire d'une absence —
  **et seulement celles qui sont réelles.** Appris le 2026-10-05 : *une limite
  excessive n'est pas du côté sûr.* Elle n'avance rien de faux au crédit du
  résultat, donc elle paraît sans coût ; son coût est ailleurs. **Une limite
  infondée use la crédibilité de celles qui sont justes** — un lecteur qui
  vérifie une limite et la trouve infondée cesse de vérifier les suivantes, et
  les suivantes ici sont le §12.2, le §12.3, le §12.6 et le §12.10, dont aucune
  n'est levable. La distinction qui compte : une limite **qu'on a cherché à
  lever sans y parvenir** se déclare ; une limite **qu'on déclare sans avoir
  cherché** est un aveu d'ignorance présenté comme une précaution. Cas réel :
  j'avais déclaré non vérifiable la convention d'accélération du BCa ; elle
  s'est vérifiée en dix lignes contre scipy.
- Ne choisis **jamais** un paramètre au vu d'un résultat sans le déclarer
  `post_hoc`.
- **Montre le code avant de l'exécuter** quand il engage une décision.

---

## 13. Commandes

```
export PATH=~/miniforge3/envs/criblage/bin:$PATH

python scripts/00_acquerir_references.py --hors-ligne
python scripts/01_preparer_cible.py --hors-ligne
python scripts/02_preparer_ligands.py --cibles esr1 --jeu sous-echantillon
python scripts/03_filtrer.py --cible esr1 --jeu sous_echantillon_3_1
python scripts/04_amarrer.py --cible esr1 --jeu sous_echantillon_3_1 \
    --graine 20260929 --travail <dossier stable>
python scripts/05_rescorer.py --cible esr1 --jeu sous_echantillon_3_1 \
    --poses data/reproductibilite_amarrage/esr1/sous_echantillon_3_1/graine_20260929
python scripts/balayer_marge.py
python scripts/diagnostiquer_reproductibilite.py
python scripts/compter_motifs.py

# Étape 7. La déclaration PRÉCÈDE le passage sur cible d'étalonnage (§10.6).
python scripts/declarer_evaluation.py --cible aces --nature verdict \
    --motif "<motif écrit, vingt caractères au moins>"
python -u scripts/07_valider.py --cible esr1 --jeu complet \
    --rescoring data/rescoring/esr1/complet/graine_20260929

# Intégrité des poses. À lancer AVANT toute reprise d'amarrage.
python -u scripts/verifier_poses.py --poses <dossier>/poses [--retirer] \
    [--aussi <fichiers qui étaient en cours d'écriture>]

# Épreuve des contrôles. --leger quand un amarrage occupe les cœurs.
python -u scripts/eprouver_controles.py
python -u scripts/eprouver_controles.py --leger
```

Les travaux longs se lancent en arrière-plan, **avec `python -u`**. Sans lui la
sortie est tamponnée et le journal reste muet : le 2026-10-04, quarante minutes
d'étape 2 sans une ligne, alors que le script affichait sa progression tous les
500 états. C'est la différence entre surveiller et attendre.

**Les dossiers de travail sont stables** (non horodatés) pour que la reprise
fonctionne ; les comptes rendus sont horodatés sous `resultats/`.
