# Citations pour l'article — pont de provenance

**Ce fichier n'est pas une synthèse.** C'est un pont entre un article en
préparation et le dépôt : pour chaque clause qu'un article citerait, son texte
**verbatim**, son **chemin complet dans la structure**, son **fichier**, et la
**version du gel** qui la porte. Un relecteur doit pouvoir retrouver chaque
citation sans lire le reste du dépôt, et constater qu'elle n'a pas été
retouchée.

Généré le **2026-12-06**, par extraction programmatique des fichiers sources —
**aucune clause n'a été recopiée à la main**. C'est la seule garantie de
verbatim qui ne dépende pas de la vigilance de celui qui écrit.

## Ce que « verbatim » veut dire ici, et ce qu'il ne veut pas dire

- **Aucun repli de ligne n'est modifié.** Les citations tirées de fichiers
  Markdown conservent leurs retours à la ligne d'origine, y compris quand une
  phrase est coupée au milieu. Reformater aurait été une retouche.
- **Aucune coquille n'est corrigée.** Si une clause en porte une, elle est là.
- **Aucune troncature silencieuse.** Les clauses longues sont données
  **entières**. Là où une coupe a été faite, elle est marquée en toutes lettres
  par `[…coupe…]`. Il n'y en a aucune dans ce fichier.
- **Les marqueurs Markdown sont conservés** : `**`, `>`, `-`, `«` »`, tirets
  cadratins. Une citation « propre » serait une citation modifiée.
- **LE GEL EST ÉCRIT SANS ACCENTS, ET CE N'EST PAS UNE ERREUR DE
  TRANSCRIPTION.** Le fichier `08_validation_externe.gel.json` contient
  **un seul** caractère accentué dans ses 178 214 octets — un `é` dans une
  glose du README R1, clause sans rapport avec celles citées ici. Toutes les
  clauses du gel reproduites plus bas sont donc accent-free **telles qu'elles
  sont stockées**. Un correcteur orthographique appliqué à cet article les
  abîmerait.
- **Les numéros de ligne bougent.** Ceux donnés pour les fichiers Markdown
  valent **à l'état du dépôt décrit ci-dessous**. Chaque citation porte aussi
  une **amorce textuelle** cherchable, qui survit aux déplacements.

## État du dépôt au moment de l'extraction

| | |
|---|---|
| Commit d'extraction | `2dd97919a0f32e5fa39937782665a2256c2a92f7`, 2026-12-03 19:06:15 +0100 |
| sujet du commit d'extraction | §9 et §6 annotés comme non mesurés : décision du 2026-12-02, issue (ii), inscrite le 2026-12-03 |
| Commit du dernier contrôle d'ensemble | `266949738d63eb3ad91fe46ba9bc87628dff6d0a`, 2026-12-07 20:27:38 +0100 |
| sujet du commit du dernier contrôle d'ensemble | J20, entrée 1.A : à quoi se rapporte chaque dénominateur, avec la raison |
| arbre de travail | **NON PROPRE** au commit d'extraction — description non consignée (voir ci-dessous) |

Les deux commits sont **deux faits distincts** et l'en-tête les porte
séparément. Le premier est celui dont les clauses ont été extraites, le
2026-12-06 ; il ne change pas. Le second est celui contre lequel les
empreintes et les numéros de ligne ont été recontrôlés, et c'est lui que
nomme la colonne « vaut au commit » du tableau ci-dessous.

La première rédaction de cet en-tête annonçait une description de
l'arbre de travail par un renvoi « voir ci-dessous ». Ce renvoi ne
pointait sur aucun texte : la description n'a jamais été écrite, ce qui
a été établi le 2026-12-08 par recherche sur l'ensemble du fichier.
Elle n'est pas reconstituée ici. L'état d'un arbre de travail à une
date passée ne se retrouve pas depuis le dépôt, et l'écrire de mémoire
dans un document de provenance serait le défaut même que ce document
sert à éliminer. Le fait est donc consigné avec son motif, selon la
règle du gel, `sorties.champ_sans_objet_rendu_a_null`, citée en section
I.1 de ce pont : un champ sans objet est rendu avec son motif, jamais
omis.

Empreintes SHA-256 des fichiers cités. **Chaque empreinte vaut au commit
nommé sur sa ligne, et non dans l'absolu** : un fichier du dépôt bouge, et
une empreinte sans commit a le même défaut qu'une étiquette qui se réécrit.
C'est la raison pour laquelle le gel du protocole 08 épingle ses sources par
commit et non par branche ni par étiquette ; la même règle s'applique ici.

| fichier | SHA-256 | vaut au commit |
|---|---|---|
| `protocoles/08_validation_externe.gel.json` | `bd313079fd36d94ebaf78ef9b87c688c8b93c175d7ceaf5e2f77d4002ee024b5` | `2dd9791`, inchangé à `2669497` |
| `protocoles/08_validation_externe.md` | `739287bde15e61387cb308f1018b22a324d1c8591dd90bd46a41556fb5d898fe` | `2dd9791`, inchangé à `2669497` |
| `REPRISE.md` | `0f3ecf345ebdbbfe078251edf2a3d49eac88b78f2339e405c63a4f90ec0be807` | `2dd9791`, inchangé à `2669497` |
| `journal/decisions.md` | `e6ee1fd367344839d467a4bb2542202e5b3a29f97bb45cb7bad7d708e6a76d29` | **`2669497`** — voir ci-dessous |
| `scripts/verifier_historique_gel_08.py` | `63fc4c12e4814aadb927221b30c944cc2f91340bca4880aa2352370a8bcf1857` | `2dd9791`, inchangé à `2669497` |

**`journal/decisions.md` a changé après l'extraction, et l'empreinte d'origine
de ce pont est périmée.** Elle était juste quand ce fichier a été écrit : au
commit d'extraction `2dd9791`, le registre portait
`c612785f15f5c7c538af4be776817ec0654d941a7d872bb86424b91ea81db2ab`. Les deux
entrées J20 du 2026-12-07 — `89950c1` puis `2669497` — l'ont fait passer à
l'empreinte ci-dessus. L'ancienne valeur est conservée ici comme périmée, et
non effacée : l'effacer ferait perdre la trace que le pont était exact à sa
date. Les quatre autres fichiers cités sont inchangés entre `2dd9791` et
`2669497`, vérifié par `git diff`.

Ce pont est un relevé à des commits nommés, et non un miroir de l'arbre
de travail. Vérifier une empreinte suppose donc de se placer au commit
que porte sa ligne : `git checkout <commit>` puis `sha256sum`. Un
fichier cité qui change après ce commit ne rend aucune ligne fausse et
n'appelle aucun ré-épinglage — la ligne dit à quel commit elle vaut, et
ce commit ne bouge plus. Le pont n'est mis à jour que lorsqu'on y
ajoute des citations.

Ce champ date un contrôle, il n'affirme pas un état : il dit qu'un
contrôle d'ensemble des empreintes et des bornes a eu lieu à ce commit,
non qu'il vaut encore. Il ne se met donc pas à jour, et les lignes du
tableau se défendent par leur propre commit sans lui.

L'empreinte du gel est celle que le protocole déclare et que la garde
d'immuabilité vérifie. **Elle est reproductible par `sha256sum` sur le
fichier**, sans outil du dépôt.

---

# I. Clauses du gel 08

**Fichier** : `protocoles/08_validation_externe.gel.json`
**Version du gel** : `0.15.0` — **statut** `gele` depuis le
2026-12-01, décidé par Djamal Lasri.

Chaque clause est donnée telle que le fichier JSON la stocke. Les blocs à
plusieurs champs sont rendus en JSON indenté, **sans qu'aucun champ soit
omis** : un bloc amputé de son motif se lirait comme une règle sans raison.

## I.1 `sorties.champ_sans_objet_rendu_a_null`

**Chemin** : `sorties` → `champ_sans_objet_rendu_a_null`
**Ce que l'article en tire** : qu'un `null` au verdict est une valeur déclarée
et non une omission — ce qui est la prémisse du défaut de la ligne 1724.

La règle et son motif sont **deux champs distincts** du même bloc, et c'est
ainsi qu'ils sont cités. La règle seule serait une convention de forme ; le
motif dit pourquoi elle est une garantie.

**La règle**, champ `regle` :

```text
UN CHAMP SANS OBJET EST RENDU A null AVEC SON MOTIF, JAMAIS OMIS.
```

**Le motif**, champ `motif` :

```text
Generalisation de la clause 'cas_b_vide_en_r2' du bloc 'statut_liaison_non_etabli', qui la contenait deja pour un cas : une LIGNE ABSENTE SE LIRAIT COMME UN CONTROLE NON FAIT, et rien ne distingue au verdict un champ qu'on a omis d'un champ qu'on a oublie de calculer. Un null accompagne de son motif dit les deux choses : la valeur n'existe pas, et voici pourquoi.
```

**Le bloc entier**, les cinq champs, pour qu'aucun ne manque — dont
`vaut_pour_tout_champ_futur`, qui étend la règle au-delà des deux cas nommés :

```json
{
  "inscrite_en_version": "0.13.0",
  "regle": "UN CHAMP SANS OBJET EST RENDU A null AVEC SON MOTIF, JAMAIS OMIS.",
  "motif": "Generalisation de la clause 'cas_b_vide_en_r2' du bloc 'statut_liaison_non_etabli', qui la contenait deja pour un cas : une LIGNE ABSENTE SE LIRAIT COMME UN CONTROLE NON FAIT, et rien ne distingue au verdict un champ qu'on a omis d'un champ qu'on a oublie de calculer. Un null accompagne de son motif dit les deux choses : la valeur n'existe pas, et voici pourquoi.",
  "vaut_pour_tout_champ_futur": "La regle vaut pour TOUT champ futur sans objet, et non pour les seuls cas nommes ci-dessous. Aucun champ de 'champs' n'est jamais omis d'un enregistrement.",
  "cas_nommes": [
    {
      "champ": "franchissements_observes",
      "sans_objet_sur": "R1",
      "motif": "R1 ne rend AUCUN verdict par colonne — voir 'puissance.regime_de_r1_sans_verdict' — donc aucun franchissement n'y est defini : il n'y a pas de barre franchie ou non franchie a compter.",
      "information_de_substitution": "r1_n_colonnes_auc_ponctuelle_au_dessus_du_seuil_detectable, qui porte l'information et sa mention de non-informativite, et qui est rapporte a cote de l'esperance sous H0."
    },
    {
      "champ": "auc_sensibilite_majorite_cas_b",
      "sans_objet_sur": "R2",
      "motif": "Le cas b est VIDE en R2, son etiquette de liaison vivant au niveau du design : la sensibilite de majorite sur les replicats mesures n'y a aucun design a reintegrer.",
      "information_de_substitution": null
    }
  ]
}
```

## I.2 `frontiere_du_gel.la_distinction`

**Chemin** : `frontiere_du_gel` → `la_distinction`
**Ce que l'article en tire** : la définition opposable de « bogue » contre
« amendement ». C'est la phrase qui a autorisé chacune des corrections
post-gel et refusé le correctif de la ligne 1724.

```text
Une correction qui rend le script CONFORME au gel est un BOGUE. Une correction qui exige de CHANGER CE QUE LE GEL DIT est un AMENDEMENT, et un amendement apres le gel est INTERDIT.
```

## I.3 `frontiere_du_gel.ce_qui_cede_et_ce_qui_ne_cede_pas`

**Chemin** : `frontiere_du_gel` → `ce_qui_cede_et_ce_qui_ne_cede_pas`
**Ce que l'article en tire** : qu'un protocole gelé préfère ne pas conclure
plutôt que s'assouplir — et que ne pas pouvoir conclure est **un résultat
livrable**, non un échec.

```text
SI LE PREMIER LANCEMENT EXIGE UN AMENDEMENT, C'EST LE LANCEMENT QUI S'ARRETE, PAS LE GEL QUI CEDE. Le script sort en code non nul, rien n'est consigne de ce passage, et la clause contrariee est reexaminee hors de toute execution — ou bien elle est maintenue et le protocole conclut qu'il ne peut pas evaluer ce jeu sous ses propres regles, ce qui est un resultat livrable.
```

## I.4 `frontiere_du_gel.comment_trancher_un_cas_douteux`

**Chemin** : `frontiere_du_gel` → `comment_trancher_un_cas_douteux`
**Ce que l'article en tire** : le test opérationnel — *le gel, lu sans le
code, décrit-il déjà le comportement visé ?* — et la règle du **refus par
défaut** en cas de doute persistant.

```text
La question a poser est : le gel, lu SANS LE CODE, decrit-il deja le comportement vers lequel je veux aller ? Si oui, c'est un bogue et la correction est permise. Si la reponse exige d'ajouter, de retirer ou de reinterpreter une clause, c'est un amendement. En cas de doute persistant, le cas est traite comme un AMENDEMENT — le refus par defaut, conforme au paragraphe 12 de REPRISE.md : une decision au journal peut se prendre a la legere, un refus par defaut oblige a ecrire pourquoi on l'ecarte.
```

## I.5 `frontiere_du_gel.ce_que_cette_frontiere_n_autorise_pas` — LES DEUX PHRASES

**Chemin** : `frontiere_du_gel` → `ce_que_cette_frontiere_n_autorise_pas`

**Pourquoi la structure compte, et non seulement le contenu.** Le refus du
correctif de la ligne 1724, le 2026-12-02, a tenu **exactement** à
l'articulation de ces deux phrases. Le motif proposé portait sur
l'énumération de la seconde — « une AUC, un effectif ou un verdict deja
consigne » — et il tenait contre elle : le compte en cause n'est aucun des
trois. Mais **la première phrase ne comporte aucune énumération**, et c'est
elle qui porte l'interdiction de qualification. La seconde commence par
« Si » : elle ajoute une obligation de tenue pour trois classes, elle ne
restreint pas la portée de la première.

Les deux sont donc numérotées **séparément**, pour qu'un lecteur de l'article
puisse vérifier cette lecture sans ouvrir le dépôt.

**Phrase 1** — l'interdiction, sans énumération :

```text
Elle n'autorise pas a qualifier de bogue une correction qui change un chiffre rapporte.
```

**Phrase 2** — l'obligation de tenue, conditionnelle, sur trois classes
nommées :

```text
Si une correction d'implementation modifie une AUC, un effectif ou un verdict deja consigne, elle est datee au journal AVEC l'ancien et le nouveau chiffre, et l'ancien n'est pas efface.
```

**La clause entière, non découpée**, pour que le recollage soit vérifiable —
et il l'est : phrase 1 + espace + phrase 2 redonne exactement la chaîne
stockée, ce que le générateur de ce fichier vérifie par assertion avant de
l'écrire :

```text
Elle n'autorise pas a qualifier de bogue une correction qui change un chiffre rapporte. Si une correction d'implementation modifie une AUC, un effectif ou un verdict deja consigne, elle est datee au journal AVEC l'ancien et le nouveau chiffre, et l'ancien n'est pas efface.
```

## I.6 `puissance.regime_de_r1_sans_verdict`

**Chemin** : `puissance` → `regime_de_r1_sans_verdict`
**Ce que l'article en tire** : qu'un tour sous-puissant a été privé de verdict
**avant tout calcul**, sur un argument de puissance et non au vu des
résultats — et que cette décision est **déclarée irréversible**.

Le bloc est long et il est donné **entier**, ses huit champs. L'amputer de
`alternative_examinee_et_ecartee` ou de `ce_que_la_decision_ne_dit_pas`
laisserait croire à une décision moins instruite qu'elle ne l'est.

```json
{
  "decide_en_version": "0.6.0",
  "date": "2026-11-29",
  "regle": "AUCUNE colonne de R1 ne recoit de verdict. Ni SEPARATION_ETABLIE, ni NON_ETABLIE. Les 26 colonnes evaluees et les 5 lignes de base triviales de R1 recoivent AUC, intervalle de confiance et population reelle, qui sont rapportes au verdict ; le champ de verdict par colonne y vaut 'SANS_VERDICT'. Le regime est celui deja prevu pour les lignes de base triviales, etendu a l'ensemble du tour. R2 CONSERVE ses verdicts par colonne.",
  "motif": "Avec 26 colonnes jugees, un seuil de detectabilite a 0,677 et une esperance de 1,30 franchissement fortuit, R1 produit PAR HASARD plus de franchissements qu'il n'en peut produire par signal. Un franchissement observe y est donc plus probablement du bruit qu'un resultat, et des verdicts par colonne y seraient trompeurs QUELLE QUE SOIT LEUR FORMULATION : une mention de sous-puissance a cote d'un SEPARATION_ETABLIE ne corrige pas ce que le mot etabli affirme. Mieux vaut ne pas rendre de verdict que d'en rendre un qu'il faut aussitot retirer.",
  "alternative_examinee_et_ecartee": "Reduire la liste des colonnes de R1 a ete examine et ECARTE : aucun sous-ensemble n'a de principe de selection independant du resultat. Reduire a 'pae_interaction' et 'plddt' au motif qu'elles seraient les plus credibles serait un choix d'autorite ; reduire aux colonnes HADDOCK au motif qu'elles sont les plus nombreuses serait arbitraire ; et toute reduction fondee sur ce que les colonnes mesurent revient a prejuger de laquelle separe. Le probleme n'est de surcroit pas resolu par la reduction : a 8 liants, meme UNE SEULE colonne demanderait une AUC de 0,677 pour etre detectable.",
  "ce_que_r1_rapporte_en_plus": "Le nombre de colonnes de R1 dont l'AUC PONCTUELLE depasse 0,677, place AU VERDICT A COTE de l'esperance de 1,30 franchissement fortuit, avec la mention explicite que CE COMPTE N'EST PAS INFORMATIF. Les deux nombres sont rapportes ensemble ou pas du tout : le compte seul se lirait comme un resultat.",
  "ce_que_cette_decision_n_autorise_pas": "R1 ne pourra PAS, apres calcul, recevoir de verdicts au motif qu'une colonne y aurait bien separe. La decision est prise avant tout calcul, elle porte sur la PUISSANCE du tour et non sur ce que ses colonnes donneront, et un resultat eleve observe sur R1 ne la rouvre pas. C'est la meme forme de cloture que celle du paragraphe 9 bis de REPRISE.md pour l'etape 6 : rendre impossible, plutot qu'interdire, la recherche de la lecture qui sauve le resultat.",
  "ce_que_la_decision_ne_dit_pas": "Elle ne dit pas que R1 est sans valeur ni qu'il faut l'ecarter. R1 est rapporte en entier — AUC, intervalles, populations reelles, temoins, redondance, controles de distribution — et sa largeur d'intervalle EST un resultat, comme le dit le bloc 'tours'. Elle ne dit pas non plus que R2 serait suffisant : R2 porte l'exercice, avec les reserves deja inscrites.",
  "effet_sur_la_regle_de_decision": "Le bloc 'regle_decision' n'est pas modifie : il continue de definir SEPARATION_ETABLIE et NON_ETABLIE pour les colonnes qui recoivent un verdict. Le present bloc restreint le PERIMETRE d'application de cette regle au seul tour R2. L'absence de verdict global, l'absence de correction de multiplicite et l'obligation de rapporter toutes les colonnes demeurent inchangees."
}
```

## I.7 `regle_decision` — avec son seuil et son périmètre

**Chemin** : `regle_decision` (bloc de premier niveau)
**Ce que l'article en tire** : le critère de décision par colonne, son seuil
numérique, et le fait qu'il ne s'applique **qu'à R2**.

Le **seuil** et le **périmètre** demandés sont des champs machine du bloc, et
non de la prose :

| champ | valeur stockée |
|---|---|
| `seuil_borne_inferieure` | `0.5` |
| `comparaison` | `"strictement_superieur"` |
| `verdict_si_franchi` | `"SEPARATION_ETABLIE"` |
| `verdict_sinon` | `"NON_ETABLIE"` |
| `portee` | `"par_colonne_de_metrique, sur le seul tour R2 depuis la version 0.6.0"` |
| `verdict_global` | `"aucun"` |
| `correction_multiplicite` | `"aucune"` |

**Le périmètre**, champ `perimetre` :

```text
R2 uniquement. Aucune colonne de R1 ne recoit de verdict : voir 'puissance.regime_de_r1_sans_verdict'. La regle ci-dessous est inchangee dans son contenu ; seul son perimetre d'application est restreint.
```

**Le bloc entier**, ses treize champs — dont les deux motifs d'absence, qui
sont ce qu'un relecteur statisticien cherchera d'abord :

```json
{
  "portee": "par_colonne_de_metrique, sur le seul tour R2 depuis la version 0.6.0",
  "perimetre": "R2 uniquement. Aucune colonne de R1 ne recoit de verdict : voir 'puissance.regime_de_r1_sans_verdict'. La regle ci-dessous est inchangee dans son contenu ; seul son perimetre d'application est restreint.",
  "seuil_borne_inferieure": 0.5,
  "comparaison": "strictement_superieur",
  "verdict_si_franchi": "SEPARATION_ETABLIE",
  "verdict_sinon": "NON_ETABLIE",
  "commentaire_par_colonne": "SEPARATION_ETABLIE si la borne inferieure de l'IC 95 % depasse strictement 0,5 ; NON_ETABLIE sinon. Le seuil, la comparaison et les deux verdicts sont des champs machine depuis la version 0.11.0.",
  "auc_ponctuelle_insuffisante": true,
  "commentaire_auc_ponctuelle": "Une AUC ponctuelle superieure a 0.5 sans que la borne basse de l'IC 95 % depasse 0.5 donne NON_ETABLIE. Sur un jeu de quelques dizaines a quelques centaines de designs dont une faible fraction sont liants, l'IC est large : une AUC ponctuelle de 0.65 peut etre compatible avec le hasard.",
  "unilateral": true,
  "commentaire_unilateral": "Le test est unilateral, comme dans 07. Une metrique qui classerait significativement a l'envers ressort donc en NON_ETABLIE, et non en resultat remarquable. Ce cas est signale en toutes lettres au verdict, car il indique soit une inversion de signe non detectee (voir 'sens_des_scores'), soit un effet reel oppose a l'attendu.",
  "verdict_global": "aucun",
  "motif_absence_verdict_global": "Aucune regle d'agregation entre colonnes de metriques n'est definie, et aucune ne sera ajoutee a posteriori. Les colonnes evaluees ne sont pas des hypotheses sur un meme objet mais des classeurs distincts : il n'y a pas de sens a conjoindre leurs verdicts, et une disjonction equivaudrait a retenir la plus favorable apres l'avoir vue.",
  "correction_multiplicite": "aucune",
  "motif_absence_correction": "Chaque colonne est jugee pour elle-meme, et aucun verdict global n'est forme a partir de plusieurs colonnes ; il n'y a donc pas de risque de premiere espece global a controler. En contrepartie, le nombre de colonnes evaluees est fixe en 'en_attente' (point 3) AVANT tout calcul, et le verdict rapporte toutes les colonnes evaluees, y compris celles en NON_ETABLIE. Rapporter la seule colonne favorable parmi plusieurs serait une selection post hoc, et c'est ce que cette obligation interdit."
}
```

## I.8 `lignes_base_triviales.regle_de_lecture`

**Chemin** : `lignes_base_triviales` → `regle_de_lecture`
**Ce que l'article en tire** : que chaque colonne est comparée à la meilleure
de cinq lignes de base triviales, et que l'échec à franchir cette barre
**n'est pas** une démonstration d'absence d'apport.

La clause porte **sa propre correction** : elle cite la formulation de la
version 0.4.0 et dit pourquoi elle a été corrigée en 0.5.0. Couper cette
seconde moitié transformerait une clause autocritique en clause assurée.

```text
Une colonne in silico est comparee a la MEILLEURE des cinq lignes de base triviales du meme tour, sur la statistique sans orientation. Si elle la depasse, c'est un RESULTAT FORT, la barre etant conservatrice. Si elle ne la depasse pas, le verdict ecrit qu'elle N'A PAS DEPASSE UNE BARRE CONSERVATRICE — et non qu'elle ne demontre aucun apport : voir 'asymetrie_de_lecture'. La formulation de la version 0.4.0, qui parlait de 'ne demontrant aucun apport sur sa propre information', est corrigee en 0.5.0 : elle presentait un echec a franchir une barre gonflee comme une demonstration d'absence.
```

---

# II. La garde d'immuabilité

**Fichier** : `scripts/verifier_historique_gel_08.py`
**Fonction** : `garde_d_immuabilite`, déclarée ligne 89
**SHA-256 du fichier** : `63fc4c12e4814aadb927221b30c944cc2f91340bca4880aa2352370a8bcf1857`

**Ce que l'article en tire** : que « gelé » désigne un **état vérifié par un
programme**, et non une intention — et que la garde refuse *toute* différence,
y compris une coquille corrigée.

Ce n'est pas une clause du gel mais du **code qui la fait tenir**. Le texte
est le docstring de la fonction, cité intégralement, suivi du corps qui
l'exécute : un docstring sans son corps serait une promesse.

```text
def garde_d_immuabilite(gel_courant: dict, journal_courant: str,
                        empreinte_reelle: str) -> dict[str, str] | None:
    """APRÈS LE GEL, LE FICHIER DE GEL NE CHANGE PLUS.

    Si `statut` vaut « gele », l'empreinte du gel doit être IDENTIQUE à celle
    consignée dans l'entrée de journal du gel. **Toute différence est un refus,
    quelle qu'en soit la raison, y compris une coquille corrigée dans un motif.**

    Motif : un artefact gelé qu'on peut corriger légèrement n'est pas gelé. Une
    coquille se signale par une ENTRÉE DE JOURNAL, pas par une édition du
    fichier — sans quoi « gelé » ne désigne plus un état mais une intention, et
    chaque édition suivante se justifie d'être plus petite que la précédente.

    Une correction de bogue ne touche jamais au gel : elle touche au SCRIPT. Tout
    ce qui exigerait de modifier le gel est un amendement, donc interdit par
    `frontiere_du_gel`.
    """
    if gel_courant.get("statut") != "gele":
```

**Et le corps qui l'applique**, lignes 107 à 115 — trois refus possibles,
dont l'absence d'empreinte consignée :

```text
        return None
    consignee = empreinte_consignee_au_gel(journal_courant)
    if consignee is None:
        return {"motif": "aucune empreinte consignée dans l'entrée de journal du gel",
                "consignee": "(absente)", "reelle": empreinte_reelle}
    if consignee != empreinte_reelle:
        return {"motif": "le gel a été modifié après avoir été gelé",
                "consignee": consignee, "reelle": empreinte_reelle}
    return None
```

---

# III. Extraits de `REPRISE.md`

**Fichier** : `REPRISE.md`
**SHA-256** : `0f3ecf345ebdbbfe078251edf2a3d49eac88b78f2339e405c63a4f90ec0be807`

Les numéros de ligne valent au commit `2dd9791`. Chaque extrait porte son
amorce cherchable.

> **Avertissement de lecture, et il est à reprendre dans l'article.** Trois des
> cinq extraits ci-dessous sont, depuis le 2026-12-02 et le 2026-12-03,
> **annotés dans le document lui-même comme non mesurés**. Les annotations ne
> sont **pas** incluses dans les citations, pour que celles-ci restent
> verbatim ; elles sont signalées sous chacune, avec leur emplacement. **Citer
> l'une de ces phrases sans sa réserve serait citer le dépôt contre
> lui-même.**

## III.1 La phrase de conclusion du §9, telle qu'écrite

**Emplacement** : §9 « Ce qui décide de l'étape 6 », lignes 521 à 524
**Amorce cherchable** : `Aucune des quatre différences`

```text
**Aucune des quatre différences n'est distinguable de zéro.** L'étape 6 n'a donc
pas d'objet démontré, et ce constat est **consigné avant toute conception** —
c'est la seule chose qui empêchera plus tard de chercher la variante de
consensus qui sauve le résultat.
```

**⚠ RÉSERVE ATTACHÉE À CETTE PHRASE, dans le document même.** Immédiatement
après, lignes 526 et suivantes, une note datée du **2026-12-03** porte :
*« CE CONSTAT N'EST PAS MESURÉ »*. Les quatre intervalles de confiance sur
lesquels la phrase repose **n'ont jamais été calculés** et le code qui les
produirait n'existe pas ; deux des quatre AUC du tableau source sont
**contredites** par les artefacts. La note précise aussi que « non mesuré »
n'est pas « faux », et que le §9 est **mixte** : Spearman, Kendall et la
fraction de poses communes, elles, ont du code, un artefact, et concordent.
Établissement aux entrées **J19 et J20** de `journal/decisions.md`, décision
à l'entrée **J22**.

## III.2 La règle du §9 bis

**Emplacement** : §9 bis « La règle qui décidera, déclarée le 2026-10-04 avant
le lancement », lignes 612 à 614
**Amorce cherchable** : `L'étape 6 est RETENUE si et seulement si`

Citée avec ses marqueurs de citation Markdown (`> `), tels que le document les
porte :

```text
> **L'étape 6 est RETENUE si et seulement si la borne inférieure de l'IC 95 % de
> la différence appariée consensus − vina dépasse 0,002626. Sinon elle est
> ABANDONNÉE définitivement**, et le pipeline est figé au rescoring Vina seul.
```

**Cette règle n'est PAS annotée** — et la distinction vaut d'être dite dans
l'article. Le §9 bis **déclare** un critère et ne prétend pas l'avoir mesuré ;
cette déclaration-là est tenue. C'est le **constat** du §9 qui affirmait une
mesure, et c'est lui seul qui est annoté.

## III.3 Le motif consigné du choix de `m`

**Emplacement** : §7 « Décisions arrêtées, à ne pas rouvrir sans passer par le
journal », tiret sur la boîte d'amarrage, lignes 365 à 382
**Amorce cherchable** : `Centre de boîte = centroïde`

Le tiret est donné **entier**, du tiret d'ouverture à sa dernière ligne. Il
porte à la fois la valeur de `m`, le motif de la décision, et l'annotation du
2026-12-02 — les trois sont indissociables : la valeur sans le motif se lirait
comme un choix arbitraire, le motif sans l'annotation comme un choix mesuré de
part en part.

```text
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
```

**Ce que l'article peut en tirer sans réserve** : « la décision consignée est
le *maximum observé du balayage* », et les **six** AUC qui le donnent
concordent **exactement, à la sixième décimale**, chacune avec son propre
`auc_reglage.json`. **Le réglage que le pipeline applique est soutenu par un
artefact.** Ce qui ne l'est pas, et le tiret le dit lui-même, sont les **deux
commentaires secondaires**, qui tirent en sens contraires.

## III.4 La limite du plateau, au §10

**Emplacement** : §10 « Limites déclarées, à ne pas oublier au verdict »,
tiret « Plateau de `m` », lignes 698 à 714
**Amorce cherchable** : `Plateau de ` + backtick + `m`

Tiret entier, annotation comprise :

```text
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
```

**La symétrie est dans la citation, et il faut la garder.** Cette limite joue
**contre** le réglage et elle n'est pas mesurée ; l'affirmation inverse — que
6,5 **domine** 3,5, 5,0 et 8,0 — repose sur les intervalles du **même**
bootstrap jamais calculé et n'est pas établie davantage. Citer l'annotation de
la limite sans sa symétrie laisserait croire que la domination, elle, est
acquise.

## III.5 Le tiret du §12 sur les limites — ENTIER

**Emplacement** : §12 « Discipline de travail attendue », lignes 875 à 886
**Amorce cherchable** : `Écris les limites`

Tiret entier, de son ouverture à sa dernière ligne. Il est cité **sans
coupe** : c'est le passage que le §10 invoque pour justifier d'annoter une
limite non mesurée au même titre qu'un chiffre flatteur, et un article qui le
tronquerait perdrait précisément la distinction finale, qui est son intérêt.

```text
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
```

**La distinction à ne pas perdre en citant** : *une limite qu'on a cherché à
lever sans y parvenir se déclare ; une limite qu'on déclare sans avoir cherché
est un aveu d'ignorance présenté comme une précaution.* Et le cas réel qui
clôt le tiret est **contre l'auteur** — une limite déclarée non vérifiable
s'est vérifiée en dix lignes. Couper cet exemple rendrait le tiret plus
flatteur qu'il n'est.

---

# IV. Titre d'entrée de `journal/decisions.md`

**Fichier** : `journal/decisions.md`
**SHA-256** : `e6ee1fd367344839d467a4bb2542202e5b3a29f97bb45cb7bad7d708e6a76d29`
**Commit auquel l'empreinte et la ligne valent** : `2669497`,
2026-12-07 20:27:38 +0100
**Ligne, au commit `2669497`** : 1489

L'empreinte et le numéro de ligne ci-dessus valent **à ce commit nommé, et
non dans l'absolu**. Le numéro seul ne désigne rien de stable : il ne vaut
que rapporté au commit qui fixe le fichier, de la même façon que les sources
du gel sont épinglées par commit. Au commit d'extraction d'origine `2dd9791`,
l'empreinte était `c612785f…` et la ligne était déjà 1489 : les deux entrées
J20 du 2026-12-07, `89950c1` et `2669497`, sont des insertions pures aux
lignes 6807 et suivantes — 7441 lignes portées à 7457 — de sorte qu'elles ont
changé l'empreinte **sans déplacer cette citation**. La borne est vérifiée
retombée exactement sur le texte cité.

**L'entrée du 2026-09-30 sur la jambe de concentration du filtre**, son titre
tel qu'écrit :

```text
## 2026-09-30 — Correction d'une inférence inversée, et l'argument plus fort contre le régime A
```

**Pourquoi ce titre et pas un autre.** Le 2026-09-30 porte **dix** entrées dans
ce registre. Celle-ci est identifiée par le fait qu'elle est l'entrée qui
qualifie la jambe de concentration d'« argument plus fort » contre le régime A
— et c'est **cette qualification que l'examen du 2026-12-02 a trouvée
inversée**. La jambe arithmétique, elle, est vérifiable exactement à la main
contre la formule de `src/criblage/filtrage/artefact.py` ; la jambe de
concentration repose sur une simulation de Monte-Carlo **sans graine
consignée**, donc irreproductible par construction. Le titre du dépôt dit donc
l'inverse de l'ordre réel de solidité des deux arguments, et un article qui
citerait ce titre sans le dire reprendrait l'inversion.

---

# V. Ce que ce fichier ne fait pas

- **Il ne mesure rien et ne corrige rien.** Aucune clause, aucun chiffre,
  aucun fichier du dépôt n'a été modifié pour le produire. Le gel n'a pas
  bougé : son empreinte est celle déclarée plus haut.
- **Il ne certifie pas que les clauses citées sont justes**, seulement
  qu'elles sont **celles du dépôt**, à l'empreinte donnée. Deux d'entre elles
  portent d'ailleurs leur propre correction dans leur texte, et trois extraits
  de `REPRISE.md` sont annotés comme non mesurés.
- **Il n'est pas exhaustif.** Il couvre les clauses demandées pour cet
  article. D'autres existent, notamment `heritage.regle`,
  `sens_des_scores.ordre_de_la_verification` et les cinq limites du §0.2 de
  `REPRISE.md`, qui seraient à ajouter si l'article les citait.
- **Il ne remplace pas la vérification.** Chaque empreinte ci-dessus est
  reproductible par `sha256sum` sans aucun outil du dépôt, et chaque citation
  par `sed -n '<a>,<b>p'` sur le fichier nommé. C'est le seul usage pour
  lequel ce fichier a été écrit.

---

# VI. Empreintes de vérifiabilité

**Objet de cette annexe** : rendre chaque chiffre cité dans l'article
vérifiable **sans faire confiance à ce fichier**. Pour chaque artefact, son
chemin complet et son empreinte SHA-256 ; pour chaque commit, son empreinte
**et sa date**.

**Pourquoi la date de chaque commit.** Un article qui affirme qu'un protocole a
été gelé **avant** que les chiffres du tour décisif existent doit donner les
deux dates et laisser le lecteur vérifier l'ordre lui-même. Une empreinte de
commit sans sa date n'établit aucune antériorité : elle désigne un état, pas un
instant. Toutes les dates ci-dessous sont les **dates d'auteur** lues de
`git log --date=iso`, avec leur décalage horaire.

Extrait au commit `2dd9791`, le 2026-12-03 19:06:15 +0100.

## VI.1 Le gel, et les chiffres du tour décisif — L'ORDRE, VÉRIFIABLE

| | empreinte du commit | date d'auteur |
|---|---|---|
| **gel 08 passé à `gele`** | `52223f4f13074baae5e754a0ed8fe8ef46e7826e` | **2026-12-01 11:38:38 +0100** |
| **chiffres de R2 écrits** (verdict de référence) | `91f1253825086cda8ef20778bf6495becb5663d5` | **2026-12-01 22:03:42 +0100** |

Sujets de ces deux commits, tels que `git log` les rend :

```text
Passage du gel 08 à « gele ». Décision de Djamal Lasri, datée du 2026-12-01
Relance de R2 : les deux corrections, et rien d'autre. Le protocole est déterministe
```

**L'ordre est donc établi, et il faut le dire avec sa vraie amplitude : LE
MÊME JOUR, à dix heures vingt-cinq minutes d'intervalle.** Le gel à 11:38:38,
les chiffres de R2 à 22:03:42, le 2026-12-01. L'antériorité est réelle et
vérifiable par ces deux dates — **mais elle se compte en heures, pas en
semaines**, et un article qui laisserait croire le contraire serait démenti par
la première vérification d'un relecteur.

Ce qui rend l'antériorité opposable n'est d'ailleurs pas sa durée mais la
**garde d'immuabilité** citée en partie II : l'empreinte du gel est consignée
dans l'entrée de journal du gel, et tout écart est un refus. Dix heures
suffisent dès lors que le fichier ne peut plus changer.

Et une antériorité plus longue existe, sur ce qui compte le plus : le **régime
sans verdict de R1** est inscrit au gel en version 0.6.0, **datée du
2026-11-29** dans le bloc lui-même — soit deux jours avant le gel et avant tout
chiffre. C'est cette date-là, et non celle du gel, qu'un article devrait citer
pour établir qu'une décision de puissance a précédé les résultats.

## VI.2 Les quatre `verdict.json`, dont les deux de référence

Les quatre sont conservés : les deux premiers sont périmés **comme références**
et gardés **comme artefacts**. Aucun n'a été réédité.

| tour | rôle | chemin complet | SHA-256 | commit | date |
|---|---|---|---|---|---|
| **R1** | premier passage, **périmé** comme référence, conservé comme artefact | `resultats/validation_externe/adaptyv_egfr/R1/20261201T190455Z-bd313079/verdict.json` | `2d7c9b79bab2318860f7b91709ea15c7f0725435d0a6fd55eb72a26cc7403ef3` | `ca04984` | 2026-12-01 20:24:50 +0100 |
| **R2** | premier passage, **périmé** comme référence, conservé comme artefact | `resultats/validation_externe/adaptyv_egfr/R2/20261201T201653Z-bd313079/verdict.json` | `ec5dacdf263fa37fe76d821cba29db394924b73e92b1cd264ef6fa134212ec9d` | `0c3adb7` | 2026-12-01 21:19:14 +0100 |
| **R2** | **RÉFÉRENCE de R2** — étape J15 | `resultats/validation_externe/adaptyv_egfr/R2/20261201T210109Z-bd313079/verdict.json` | `3bf08854f36601bd94226761b88ed5b99a270adda70aeac9434ac9bc27c8d145` | `91f1253` | 2026-12-01 22:03:42 +0100 |
| **R1** | **RÉFÉRENCE de R1** — étape J16 | `resultats/validation_externe/adaptyv_egfr/R1/20261201T210935Z-bd313079/verdict.json` | `0bf3a99ddc2586b38b2c301384deee36ffcd9fbe6b473e7b3bf06d8a81be753f` | `99933f2` | 2026-12-01 22:12:05 +0100 |

Les quatre sortent en **code 5 `CONFORMITE` avec verdict écrit** : le couple
« code non nul + verdict présent » est le cas normal prévu par le gel, non un
résultat manquant.

## VI.3 Les quatre différences du §9 — le commit d'entrée

| | empreinte | date | sujet |
|---|---|---|---|
| entrée au dépôt | `21667bd5e8780d0d393fee90f7f36ac666b68ecb` | **2026-10-04 20:49:40 +0200** | Étape 5 : six constats, dont l'étape 6 sans objet démontré ; REPRISE.md |
| annotation « non mesuré » | `2dd97919a0f32e5fa39937782665a2256c2a92f7` | **2026-12-03 19:06:15 +0100** | §9 et §6 annotés comme non mesurés : décision du 2026-12-02, issue (ii), inscrite le 2026-12-03 |

Les quatre valeurs — `+0,00462`, `+0,00390`, `−0,01261`, `+0,00072` — sont
entrées **dans un seul commit**, vérifiable par `git log -S` sur chacune
d'elles : les quatre renvoient au même. **Elles sont restées soixante jours
sans réserve** — du 2026-10-04 au 2026-12-03, soit 60 jours, calculés et non
estimés.

## VI.4 Les quatre fichiers qui portent `0.786034` et `0.803301`

C'est le décompte qui fonde le mot **contredit** plutôt que *non soutenu* : le
document écrit `0,786087` et `0,803317`, et **tout ce que le dépôt porte à ce
sujet dit autre chose**.

**Quatre fichiers, mais ni quatre chemins d'écriture ni quatre exécutions, et
la distinction est l'essentiel** : quatre copies d'une même écriture ne valent
pas quatre sources.

| fichier | chemin d'écriture | exécution | suivi par git | SHA-256 |
|---|---|---|---|---|
| `data/rescoring/esr1/sous_echantillon_3_1/graine_20260929/MANIFESTE.json` | manifeste du dossier de travail | **1 — 2026-09-30** | oui, `21667bd` | `670dc0ec978139e30ee66d13522b51015e8f7b2b073efe8733a32968a8c2a10d` |
| `data/rescoring_execution.log` | journal d'exécution, sortie de terminal | **1 — 2026-09-30** | **NON — fichier non suivi** | `72eb7c5336effafcd7e29e32818d4b8558e87cc9aebe2cb51e95c986971f1215` |
| `resultats/rescoring/esr1/20260930T200825Z-4792e5d7/rapport.json` | compte rendu horodaté | **1 — 2026-09-30, 20:08:25 UTC** | oui, `21667bd` | `9ef7502faf29aaa144dc082a26a1a35f3c7f74fed1f6878c0ffeec057f691bd9` |
| `resultats/rescoring/esr1/20261001T070025Z-4792e5d7/rapport.json` | compte rendu horodaté | **2 — 2026-10-01, 07:00:25 UTC** | oui, `21667bd` | `a0cc27f1adc3c5459e43f32e60892fef48701f56922d1c38459c5af36a0e9131` |

**Trois chemins d'écriture** : le manifeste du dossier de travail, le journal
d'exécution, et le compte rendu horodaté. **Deux exécutions** : celle du
2026-09-30 (qui a produit trois des quatre fichiers) et celle du 2026-10-01
(qui a produit le quatrième). Les deux comptes rendus partagent l'empreinte de
code `4792e5d7`, lisible dans leur nom de dossier : **le même code, deux
passages**, ce qui est ce qu'une reproduction doit montrer.

> **RÉSERVE DE PROVENANCE, et elle est importante pour un article.**
> `data/rescoring_execution.log` **n'est pas suivi par git** — `.gitignore`
> exclut `/data/**` sauf une liste de manifestes et de rapports, dont les
> journaux d'exécution ne font pas partie. Ce fichier **n'a donc pas de
> commit**, et il n'existe que dans cette copie de travail. C'est pourtant le
> seul des quatre qui émette **littéralement** les deux différences
> `+0.004605` et `+0.003901`, là où les trois autres ne portent que les AUC. Un
> article qui s'appuie sur cette émission littérale doit dire que sa source
> n'est pas versionnée, et son empreinte ci-dessus est le seul rattachement
> qu'on puisse en donner.

**Et un fait que seul git établit, qui vaut mieux que le décompte** : les trois
fichiers suivis sont entrés au dépôt dans **le commit `21667bd`** — le
**même** qui a écrit les quatre différences du §9 et le tableau d'AUC qui les
contredit. La divergence n'est donc pas une dérive entre deux états du dépôt :
**elle était présente à l'instant unique de l'écriture**, document et artefacts
committés ensemble.

## VI.5 Les six `auc_reglage.json` du balayage de `m`

Ce sont les artefacts qui **soutiennent** le réglage que le pipeline applique —
le seul groupe des trois examinés qui se soit révélé reproductible. Chacun ne
porte qu'**une** clé d'AUC, et **aucune borne d'intervalle** : c'est ce qui
rend les deux commentaires secondaires du balayage irréproductibles.

| `m` (Å) | AUC portée | chemin complet | SHA-256 |
|---|---|---|---|
| **3.5** | `0.786852` | `data/balayage_marge/esr1/sous_echantillon_3_1/m_3.5/auc_reglage.json` | `afa5d729138b9d7ab31de9f0705c7a2dae1e3b1f59a271db0750461b7e42c3da` |
| **5** | `0.790672` | `data/balayage_marge/esr1/sous_echantillon_3_1/m_5/auc_reglage.json` | `7dc70a8b83caa13e58cc55e29fa8e3a18f82160c3bb9ab2fae6b0443306959c2` |
| **5.75** | `0.796993` | `data/balayage_marge/esr1/sous_echantillon_3_1/m_5.75/auc_reglage.json` | `8d0db3fee1877609fb4755ffecfcfeed529e1d98dda74432769a8a08c5819e6c` |
| **6.5** | `0.798352` | `data/balayage_marge/esr1/sous_echantillon_3_1/m_6.5/auc_reglage.json` | `7e6b6d0f421f58d9faba17ba7b48097e514537d8faa99773f2ccd5dd6d7ade00` |
| **7.25** | `0.793147` | `data/balayage_marge/esr1/sous_echantillon_3_1/m_7.25/auc_reglage.json` | `38e51ec4c73e10e9235825efb7f49809a66b748d0f4b7c6b9d366e88697f63ee` |
| **8** | `0.784118` | `data/balayage_marge/esr1/sous_echantillon_3_1/m_8/auc_reglage.json` | `597d9850fc4a361881e09fbd172f3588aaadbe98b9a3728d68451fbce162889b` |

Le maximum observé est à **`m` = 6,5**, AUC `0.798352` : c'est la décision
consignée, et les six valeurs concordent exactement, à la sixième décimale,
avec le tableau de `REPRISE.md`.

**Un piège d'étiquette à ne pas reproduire** : le journal annonce la table du
filtre « à A = 0,798 » alors que les douze cellules ne tombent juste qu'à
**A = 0,798352**. Défaut de libellé, pas de chiffre — mais un lecteur qui refait
la table sur l'étiquette croira avoir trouvé une erreur.

## VI.6 `src/criblage/filtrage/artefact.py` — les deux lignes de formule

**Fichier** : `src/criblage/filtrage/artefact.py`
**SHA-256** : `2facb0e401a0ab20cca89e2386c91bd37d112f4ac17ea14e2f5080dfe4e7fcfc`
**Commit d'ajout** : `00b7c61`,
2026-09-30 12:03:32 +0200

C'est le seul des trois groupes examinés dont **le code existe**. Les deux
lignes demandées, citées avec leur numéro et leur texte exact :

**`formule_generale`, ligne 64** — la formule telle que le module la déclare au
manifeste :

```python
        "formule_generale": "AUC = (1 - g)[(1 - f)A + f] + 0,5 g f",
```

**`bareme_du_gain`, ligne 93** — l'ouverture de la compréhension qui le
construit, avec les deux lignes qui la complètent, sans quoi la formule
effective ne serait pas lisible :

```python
        "bareme_du_gain": {
            f"{int(taux * 100)}%": round(taux * (1 - auc_base), 6)
            for taux in (0.05, 0.10, 0.20, 0.30, 0.50)
```

Et le calcul réellement appliqué, lignes 86 et 87 — car `formule_generale` est
une **chaîne de caractères** portée au manifeste, non le code qui calcule :

```python
    artefactuelle = ((1 - g_actifs) * ((1 - f_leurres) * auc_base + f_leurres)
                     + 0.5 * g_actifs * f_leurres)
```

**La distinction compte pour un article** : une formule écrite dans un manifeste
et le code qui calcule sont deux objets, et seul le second produit les chiffres.
Ici les deux concordent — c'est vérifié à la main, cellule par cellule, à
l'entrée J20 — mais c'est une vérification, pas une évidence.

## VI.7 Les commits des entrées J17 à J22 du journal

| entrée | empreinte du commit | date d'auteur | sujet |
|---|---|---|---|
| **J17 et J18** | `f60f25fdd77bacd020714d1359241c0157ce96f8` | **2026-12-02 11:33:02 +0100** | Journal J17 et J18 : clôture du protocole 08 sous réserve, et le sixième défaut isolé |
| **J19** | `22502df3fbad5a9fdfec854bb7662ed05389defd` | **2026-12-02 13:51:25 +0100** | Journal J19 : les chiffres du bootstrap apparié du §9 ne sont pas reproductibles |
| **J20** | `d570d6d2a8623381c57881a89d585adea6a88f73` | **2026-12-02 14:08:34 +0100** | Journal J20 : le balayage de m est reproductible, le filtre à moitié, et deux corrections au compte de J19 |
| **J21** | `6b59af1d0e7d0a99837857903b4b0aa7e49730d6` | **2026-12-02 19:02:58 +0100** | J21 : décision 1 prise et corrigée, décision 2 refusée contre la frontière du gel |
| **J22** | `2dd97919a0f32e5fa39937782665a2256c2a92f7` | **2026-12-03 19:06:15 +0100** | §9 et §6 annotés comme non mesurés : décision du 2026-12-02, issue (ii), inscrite le 2026-12-03 |

**Les cinq sont postérieures au gel**, et les dates permettent de le vérifier :
le gel est du 2026-12-01 11:38, la première de ces entrées du
2026-12-02 11:33.
Toutes relèvent donc de la frontière citée en partie I — bogue permis,
amendement interdit.

## VI.8 Le chiffre « 267 refus bloquants » — ce qui le porte et ce qui ne le reproduit pas

**C'est le seul chiffre de cette annexe qui ne soit pas vérifiable**, et il est
documenté ici pour cette raison.

**Où il est écrit** :

| fichier | ligne | texte |
|---|---|---|
| `REPRISE.md` | 461 | `267 refus bloquants dans le code. Les principaux :` |
| `scripts/eprouver_controles.py` | 7 | `jamais vu refuser n'est pas vérifié. Le dépôt compte 267 refus bloquants, dont` |
| `journal/decisions.md` | 5941 et 6739 | deux reprises, dans des entrées de commentaire |

**Quatre occurrences, mais une seule écriture** : les trois reprises citent le
chiffre de `REPRISE.md`, elles ne le mesurent pas. La règle de J20 s'applique —
*quatre copies d'une même écriture ne valent pas quatre sources*.

**Le commit qui l'a écrit** :

| | empreinte | date | sujet |
|---|---|---|---|
| dans `REPRISE.md` | `21667bd5e8780d0d393fee90f7f36ac666b68ecb` | **2026-10-04 20:49:40 +0200** | Étape 5 : six constats, dont l'étape 6 sans objet démontré ; REPRISE.md |

**Les quatre définitions essayées, recomptées par analyse syntaxique aux deux
dates.** Aucune ne donne 267 — ni au commit où le chiffre a été écrit, ni
aujourd'hui :

| définition essayée | au commit `21667bd` (2026-10-04) | au commit `2dd9791` (2026-12-03) |
|---|---|---|
| `raise` de toute nature, `src/criblage/**/*.py` | **246** | **283** |
| `raise Erreur*` seulement, `src/criblage/**/*.py` | **245** | **279** |
| `raise` de toute nature, `src/criblage/` + `scripts/` | **332** | **444** |
| `raise Erreur*` seulement, `src/criblage/` + `scripts/` | **304** | **398** |

**Le plus proche est 279**, et l'écart avec 267
n'est expliqué par aucune définition que j'aie su formuler. Aucun script du
dépôt ne produit ce compte ; aucun artefact sous `data/` ni `resultats/` ne le
porte. `scripts/eprouver_controles.py` compte **22** contrôles éprouvés, pas
267.

**Verdict de provenance, et il est à reprendre tel quel dans l'article** : ce
chiffre n'est **pas établi faux** — il compte peut-être quelque chose sous une
définition que je n'ai pas trouvée — mais il n'est **pas vérifiable**, et il ne
doit donc pas être présenté comme une mesure. C'est la classe de défaut
recensée à l'entrée **J19** : un nombre que le dépôt porte et qu'aucun fichier
non-document ne produit.

## VI.9 Ce que cette annexe ne fait pas

- **Elle ne vérifie pas les calculs**, seulement leur **rattachement**. Une
  empreinte dit qu'un fichier est celui-là ; elle ne dit pas que son contenu
  est juste.
- **Elle n'étend pas la portée de `sha256_code`.** La limite **(b)** du §0.2 de
  `REPRISE.md` reste entière : le champ `sha256_code` des verdicts n'empreinte
  que `src/criblage/**/*.py` et **est aveugle à `scripts/`**. Comparer deux
  `sha256_code` **ne prouve pas** que le code est identique. Les empreintes de
  **commit** données ci-dessus sont le seul rattachement complet, et elles ne
  valent que si l'arbre était propre au lancement.
- **Elle ne remplace pas la vérification.** Chaque SHA-256 se refait par
  `sha256sum <chemin>`, chaque date par
  `git log -1 --format=%ad --date=iso <empreinte>`, chaque compte de `raise` par
  une analyse syntaxique de dix lignes. Aucun outil du dépôt n'est nécessaire.
