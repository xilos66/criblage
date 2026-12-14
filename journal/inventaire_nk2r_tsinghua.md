Provenance : Peptide Design Competition 2025 (NK2R), Tsinghua FBS
=================================================================

Statut
------

Source tierce CITEE, NON REDISTRIBUEE et NON UTILISEE COMME JEU DE
VALIDATION. Elle figure dans ce depot au titre de cas documente : un jeu
public presente comme un banc d'essai, sur lequel l'analyse evidente est
invalide pour une raison inscrite dans le reglement de la competition.

Source
------

Frontiers in Biological Structures (FBS), Tsinghua University.
Peptide Design Competition 2025, cible NK2R.

Tour 1 : https://www.fbs.frcbs.tsinghua.edu.cn/competition/2025Peptide
Tour 2 : https://www.fbs.frcbs.tsinghua.edu.cn/competition/2025Peptide-Round2

Extraction
----------

Date : 2026-12-14, 12h27 heure locale (11h27 UTC).
Methode : curl, suivi de redirections, sans execution de JavaScript.

Empreintes SHA-256 des instantanes locaux :

  9d72b039c4f5d52b7ce50bfb4dc563ff03c6dda8e972a8ae1a3cb18236b6abc1
    round1_2026-12-14.html  (95 735 octets)

  b21e4610743b38b268854153d718b9283f7d755eedf3ad36ca529d5952748d44
    round2_2026-12-14.html  (107 239 octets)

Les instantanes eux-memes ne sont pas versionnes : donnees tierces,
conformement a la regle generale du .gitignore et a la mention de partage
de la source, qui n'est pas une licence normalisee.

Archives publiques independantes
--------------------------------

Capturees le meme jour, a une minute d'ecart de l'extraction locale, de
sorte que les deux attestent le meme etat de la page.

Tour 1 :
  https://web.archive.org/web/20261214112855/https://www.fbs.frcbs.tsinghua.edu.cn/competition/2025Peptide

Tour 2 :
  https://web.archive.org/web/20261214114402/https://www.fbs.frcbs.tsinghua.edu.cn/competition/2025Peptide-Round2

Ce sont ces adresses qui font foi, et non les adresses d'origine : elles
sont horodatees par un tiers et survivent a une modification de la page.

Constat qui motive l'inscription de cette source
------------------------------------------------

1. Biais de selection inscrit au reglement. Seules sont synthetisees et
   testees les « top 100 sequences in terms of predicted parameters
   (ipTM, ipAE, etc.) ». Les donnees experimentales publiees ne couvrent
   donc pas un espace de design non filtre : il n'existe aucun negatif
   mesure en dehors du haut de la distribution des metriques de
   co-repliement. Evaluer le pouvoir discriminant de ces memes metriques
   sur cet echantillon serait circulaire.

2. Grandeur mesuree distincte de la grandeur predite. Le tableau publie
   porte des EC50 d'activation fonctionnelle d'un recepteur couple aux
   proteines G, et non des constantes d'affinite de liaison. Un liant non
   agoniste y est compte comme negatif.

3. Absence d'appareil de provenance. Ni DOI, ni archive perenne propre,
   ni article de methode decrivant le protocole experimental. La mention
   de partage est « open for sharing and can be used by others free of
   charge », qui n'est pas une licence normalisee CC0 ou CC-BY.

4. Donnees non recuperables en bloc. Le HTML statique porte le reglement,
   les en-tetes de colonnes et environ dix lignes de classement ; le
   reste est charge par JavaScript a la pagination. Un tiers ne peut donc
   pas obtenir le tableau complet par un telechargement simple.

Consequence
-----------

Cette source n'entre pas dans l'etalonnage. L'etalonnage reste etabli sur
l'acetylcholinesterase et la caspase-3 (DUD-E, LIT-PCBA), et la validation
externe sur les donnees de la competition EGFR d'Adaptyv Bio, dont la
provenance est consignee separement.

Interrogation prealable de la revue
-----------------------------------

2026-12-14, 13h08 : courrier adresse a openscience@royalsociety.org, objet
« Pre-submission queries: data availability model, repository licensing, APC
waiver ». Son point 3 expose le traitement retenu pour cette source — citation
par URL, date et heure d'extraction, archive web independante, empreintes
SHA-256, aucune redistribution — et en demande confirmation.

La politique de la Royal Society sur le partage des donnees prevoit une
exception pour les donnees tierces soumises a restriction de reutilisation,
a condition que l'auteur interroge l'equipe editoriale avant soumission.
Cette date l'atteste. Reponse en attente a la date du present commit.
