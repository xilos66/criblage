Provenance des donnees tierces
==============================

Source
------

Competition de conception de proteines EGFR, Adaptyv Bio. Depots
publics, epingles par commit et non par branche ni par etiquette.

Tour 1 : https://github.com/adaptyvbio/egfr_competition_1
         commit 71e0d5a0bb2760dba7d98d1dbd830288ba952b9d

Tour 2 : https://github.com/adaptyvbio/egfr_competition_2
         commit 7076113f1a68873ff9ebdbef5a7369b90f4d920f

Mention de provenance ODbL
--------------------------

Les verdicts, intervalles de confiance et tableaux d'effectifs de ce
depot, et en particulier les fichiers verdict.json sous
resultats/validation_externe/adaptyv_egfr/, sont des « Produced Works »
au sens de l'Open Database License. Leur contenu provient de la base
nommee ci-dessus, laquelle est disponible sous ODbL.

Contains information from the Adaptyv Bio EGFR protein design
competition database, which is made available under the Open Database
License (ODbL).

Ce que ce depot redistribue
---------------------------

Les quatre fichiers verdict.json sous
resultats/validation_externe/adaptyv_egfr/ portent, par tour, la colonne
complete des identifiants de designs de la base source : 202 lignes pour
le tour 1, 402 pour le tour 2, plus les identifiants repetes sous
designs_non_couverts. Les identifiants du tour 2 sont de la forme
auteur.SEQUENCE et contiennent donc la sequence proteique complete du
design ainsi que l'identifiant de son auteur, lequel est dans certains
cas le nom d'une personne reelle et non un pseudonyme.

Aucune valeur mesuree, ni constante de dissociation ni statut de
liaison, n'accompagne ces identifiants dans la colonne de jointure.

Ces identifiants et ces sequences sont publies par Adaptyv Bio dans les
depots nommes ci-dessus. Le compte rendu de la competition, ecrit avec
ses organisateurs, nomme plusieurs participants parmi ses auteurs, dont
Martin Pacesa et Lennart Nickel : Cotet T.-S. et al., Crowdsourced
Protein Design: Lessons From the Adaptyv EGFR Binder Competition,
doi:10.1101/2025.04.17.648362.

Ce depot ne publie donc aucun identifiant ni aucune sequence qui ne soit
deja publie a ces deux endroits.

Ce que ce depot ne redistribue pas
----------------------------------

Les clones de la base source ne sont pas suivis par git. Seuls leurs
manifestes le sont, qui ne portent que des empreintes SHA-256 et des
effectifs.
