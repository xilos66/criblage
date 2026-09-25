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
