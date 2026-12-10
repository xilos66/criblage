# Procédure de succession d'un protocole gelé

**Version 1.0.0.** Cette procédure ne porte pas de fichier d'empreinte
propre, à la différence d'un protocole gelé : son empreinte est
inscrite dans le gel de chaque successeur qui la suit, et c'est le
vérificateur de ce successeur qui la relit. Une empreinte que rien ne
relit ne vaudrait pas mieux qu'une règle non écrite.

Ce document est une règle générale. Il ne décrit pas une succession
particulière : il dit ce qu'une succession doit faire et à quelles
conditions elle a le droit de commencer. Il est tiré de la seule
succession que ce dépôt ait exécutée, celle du protocole 07 par le
protocole 08, dont il généralise les opérations.

## 0. Ce qui ouvre une succession

Une succession s'ouvre par une entrée de journal datée, écrite hors de
toute exécution. Rien du protocole parent n'est touché à cette
occasion ni à aucune autre. Un point renvoyé à un successeur ne
l'ouvre pas : il attend.

## 1. Ce que le successeur doit porter

Onze clauses, les dix premières nommées d'après ce que le gel 08 porte
déjà.

1. Le parent est nommé, fichier et version : `heritage.gel_source`,
   `heritage.gel_source_version`.
2. Le parent est épinglé par empreinte : `heritage.gel_source_sha256`.
   Un écart devient détectable au lieu d'être ajustable en silence.
3. La règle de recopie est écrite, et l'intouchabilité du parent avec
   elle : son `.md`, son `.gel.json`, son `.sha256`, sa couche de code.
4. Les blocs importés verbatim sont énumérés.
5. La manière de vérifier l'import est écrite : égalité d'objets, sans
   exception ni dépilement. Un bloc qui demande une note reçoit une
   clé sœur `_notes`, pour que l'égalité reste écrivable en une ligne.
6. La couche de code réutilisée est nommée et appelée telle quelle.
7. Ce qui est retiré est énuméré, et retiré plutôt que mis à zéro.
8. Ce que l'héritage n'entraîne pas est borné.
9. Les contraintes nées de la succession elle-même sont consignées
   dans le bloc d'héritage et non ailleurs.
10. Les disciplines du parent adoptées le sont explicitement. Celles
    qui ne le sont pas aussi.
11. L'empreinte de la présente procédure est inscrite dans le gel du
    successeur, et son vérificateur la contrôle au même titre que
    celle du gel parent. La version est inscrite à côté, pour le
    lecteur : elle nomme une empreinte, elle n'en tient pas lieu.

## 2. Le statut fait partie de ce qui est gelé

Un gel en cours de rédaction porte `statut: "redaction"` : la garde
d'immuabilité l'ignore. Le passage à `"gele"` n'est pas un drapeau
basculé après coup, il fait partie des octets gelés. Le gel atteint sa
forme finale, `statut: "gele"` compris, et son empreinte n'est calculée
qu'ensuite.

Basculer le statut après avoir calculé l'empreinte changerait les
octets du fichier, donc son empreinte, donc rendrait fausse chaque
inscription faite en aval, sans que rien ne le signale avant le refus
de la garde.

## 3. L'ordre du chaînage

Dans cet ordre, et en un seul commit :

1. le gel atteint sa forme finale, `statut: "gele"` ;
2. `sha256(gel.json)` est calculée ;
3. elle est inscrite dans le protocole en prose ;
4. `sha256(.md)` est calculée ;
5. elle est inscrite dans le fichier `.sha256` ;
6. une entrée de journal nouvelle porte les deux empreintes ;
7. les fichiers du protocole gelé sont ajoutés à la liste de refus de
   l'outil, pour que l'interdiction d'écriture soit portée par
   l'outil et pas seulement par la règle.

Un seul commit, pour qu'il n'existe aucun état intermédiaire où les
fichiers se contredisent.

## 4. Une empreinte remplacée est déplacée, jamais effacée

Le protocole en prose porte une ligne des empreintes remplacées, où
s'accumulent celles des versions antérieures avec leur version et leur
statut. Effacer une empreinte remplacée ferait perdre la trace qu'une
inscription antérieure était exacte à sa date.

## 5. L'entrée de journal du parent n'est jamais réécrite

L'empreinte du successeur s'inscrit dans une entrée nouvelle, qui
nomme celle du parent. Le journal s'ajoute, il ne se corrige pas.

## 6. L'héritage se vérifie par un programme

C'est la clause que le protocole 08 n'a pas. Sa règle de vérification
est écrite et aucun script ne l'exécute : ni son point d'entrée ni ses
vérificateurs ne lisent `gel_source_sha256` ni `blocs_importes_verbatim`.
Elle tient, mais parce qu'elle a été constatée à la main.

Un successeur porte un vérificateur qui lit ces deux clés, recalcule
l'empreinte du parent, compare les blocs importés, et sort en code non
nul au moindre écart. Un successeur qui hérite de la règle sans
l'exécutant hérite du défaut.

## 7. Ce qu'une succession n'autorise pas

Elle ne rouvre aucun verdict du parent. Elle n'amende pas le parent,
et elle ne transforme pas en bogue un amendement que le parent a
refusé. Un point renvoyé au successeur est repris par le successeur,
sur ses propres données, et ne change aucun chiffre déjà consigné sous
le parent.

Sans cette clause, la succession deviendrait la voie par laquelle un
amendement interdit se fait admettre en changeant de numéro, et le gel
ne voudrait plus rien dire.

## 8. Le doute

Si l'application d'une de ces clauses reste douteuse après examen, la
succession ne s'ouvre pas. Même refus par défaut que celui de
`frontiere_du_gel` : une décision au journal peut se prendre à la
légère, un refus par défaut oblige à écrire pourquoi on l'écarte.
