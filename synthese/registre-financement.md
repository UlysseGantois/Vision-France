# Registre des assiettes, des dépenses et des conditions

Le [modèle](modele-macro.json) donne les entrées, les [quatre programmes](scenarios-globaux.json) les résultats. La [note budgétaire](coherence-budgetaire.md) documente le calcul et les abandons de financement. Une ligne comptable peut avoir plusieurs sources et un même impôt plusieurs effets. Les montants des mesures sont en milliards d’euros constants 2026.

## Contrôle d’entrée au commit 4caaa7a

Les 18 manifestes ont été rapprochés des 72 options sélectionnées. Pour chaque ligne, le solde central retraité est vérifié contre le budget du manifeste. Les sept corrections enlèvent le même montant de chaque côté au centre et conservent les bornes croisées. On distingue cette opération comptable de la réestimation des flux civils après examen des assiettes.

**[Estimation ordre de grandeur]** Le solde est signé. Le besoin de financement est positif en cas de déficit.

| Sélection · variante | D brute | R brute | Correction | ΔD = ΔR | D après | R après | Solde | Écart au manifeste |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| P1-01 · nucleaire-pilotable | 0,69 | 0,608 | — | 0 | 0,69 | 0,608 | −0,082 | 0 |
| P1-02 · planification-nationale | 4,75 | 1,25 | — | 0 | 4,75 | 1,25 | −3,5 | 0 |
| P1-03 · autonomie-nationale | 1,8 | 1,8 | — | 0 | 1,8 | 1,8 | 0 | 0 |
| P1-04 · rail-fiable | 1,47 | 0 | — | 0 | 1,47 | 0 | −1,47 | 0 |
| P1-05 · service_public_foncier | 3,982 | 0,493 | — | 0 | 3,982 | 0,493 | −3,489 | 0 |
| P1-06 · fin-carriere-amenagee | 0,332 | 0,435 | — | 0 | 0,332 | 0,435 | 0,103 | 0 |
| P1-07 · filieres-scientifiques-nationales | 1,1085 | 0 | — | 0 | 1,1085 | 0 | −1,1085 | 0 |
| P1-08 · disponibilite-nationale-soins | 2,39 | 2,441075 | — | 0 | 2,39 | 2,441075 | 0,051075 | 0 |
| P1-09 · execution-penale | 0,411 | 0 | — | 0 | 0,411 | 0 | −0,411 | 0 |
| P1-10 · enquetes-patrimoniales-nationales | 0,138 | 0 | — | 0 | 0,138 | 0 | −0,138 | 0 |
| P1-11 · dissuasion-patrimoniale-ciblee | 0,573 | −0,015 | — | 0 | 0,573 | −0,015 | −0,588 | 0 |
| P1-12 · renovation-par-redeploiement | 0 | 0 | — | 0 | 0 | 0 | 0 | 0 |
| P1-13 · transformation-proteines | 0,435 | −0,03 | — | 0 | 0,435 | −0,03 | −0,465 | 0 |
| P1-14 · calcul-strategique-public | 0,478 | 0 | — | 0 | 0,478 | 0 | −0,478 | 0 |
| P1-15 · garantie-nationale-acces | 0,2598 | 0,2582 | — | 0 | 0,2598 | 0,2582 | −0,0016 | 0 |
| P1-16 · garantie-nationale-de-service | 0,24625 | 0 | — | 0 | 0,24625 | 0 | −0,24625 | 0 |
| P1-17 · garantie-nationale-formation | 0,18 | −0,004 | — | 0 | 0,18 | −0,004 | −0,184 | 0 |
| P1-18 · reserve-civile-europeenne | 0,1024 | 0 | — | 0 | 0,1024 | 0 | −0,1024 | 0 |
| P2-01 · fiscalite-dividende | 2,10715 | 2,10715 | — | 0 | 2,10715 | 2,10715 | 0 | 0 |
| P2-02 · comp-horizontale | 6,1 | 2,17 | C001, C016, C017 | −6,97 | −0,87 | −4,8 | −3,93 | 0 |
| P2-03 · specialisation-alliee | 0,72 | 0,72 | — | 0 | 0,72 | 0,72 | 0 | 0 |
| P2-04 · route-tarifee | 0,5509 | 0,66 | — | 0 | 0,5509 | 0,66 | 0,1091 | 0 |
| P2-05 · choc_offre_georgiste | 0,94 | 0,8 | C004 | −0,8 | 0,14 | 0 | −0,14 | 0 |
| P2-06 · reconversion-assuree | 0,3376 | 0,3582 | — | 0 | 0,3376 | 0,3582 | 0,0206 | 0 |
| P2-07 · choix-regule-contrats-locaux | 0,42 | 0 | — | 0 | 0,42 | 0 | −0,42 | 0 |
| P2-08 · payeur-public-unique-essentiel | 2,375 | 2,414636 | — | 0 | 2,375 | 2,414636 | 0,039636 | 0 |
| P2-09 · stocks-anciens-acces-local | 0,054 | 0 | — | 0 | 0,054 | 0 | −0,054 | 0 |
| P2-10 · presence-nationale-ciblee | 0,228 | 0 | — | 0 | 0,228 | 0 | −0,228 | 0 |
| P2-11 · depenalisation-sanitaire-integrale | 1,446 | 1,549 | — | 0 | 1,446 | 1,549 | 0,103 | 0 |
| P2-12 · tva-hebergement-cfe | 0,65 | 0,65 | — | 0 | 0,65 | 0,65 | 0 | 0 |
| P2-13 · contrats-ecologiques-bassin | 0,585 | 0,012 | — | 0 | 0,585 | 0,012 | −0,573 | 0 |
| P2-14 · etat-acheteur-services-accessibles | 0,336 | 0,156 | — | 0 | 0,336 | 0,156 | −0,18 | 0 |
| P2-15 · creation-travail-diffusion | 0,0332 | 0,0332 | — | 0 | 0,0332 | 0,0332 | 0 | 0 |
| P2-16 · parlement-de-coalition | 0,049 | 0 | — | 0 | 0,049 | 0 | −0,049 | 0 |
| P2-17 · plafond-professionnel-national | 0,118 | −0,0014 | — | 0 | 0,118 | −0,0014 | −0,1194 | 0 |
| P2-18 · marche-europeen-des-services | 0,0562 | 0 | — | 0 | 0,0562 | 0 | −0,0562 | 0 |
| P3-01 · contrats-flexibilite | 0,275 | 0,306 | — | 0 | 0,275 | 0,306 | 0,031 | 0 |
| P3-02 · clusters-facteurs | 6,028 | 0,3 | C002 | −0,2 | 5,828 | 0,1 | −5,728 | 0 |
| P3-03 · reserve-territoriale | 0,225 | 0,225 | — | 0 | 0,225 | 0,225 | 0 | 0 |
| P3-04 · acces-garanti | 1,255 | 0 | — | 0 | 1,255 | 0 | −1,255 | 0 |
| P3-05 · subsidiarite_incitative | 1,491 | 0,8 | C015 | −0,126 | 1,365 | 0,674 | −0,691 | 0 |
| P3-06 · groupements-employeurs | 0,0042 | 0 | — | 0 | 0,0042 | 0 | −0,0042 | 0 |
| P3-07 · garantie-territoriale-parcours | 0,6744 | 0 | — | 0 | 0,6744 | 0 | −0,6744 | 0 |
| P3-08 · budget-territorial-soins | 2,04 | 2,045225 | — | 0 | 2,04 | 2,045225 | 0,005225 | 0 |
| P3-09 · continuite-educative-sortie | 0,084 | 0 | — | 0 | 0,084 | 0 | −0,084 | 0 |
| P3-10 · prevention-par-bassin | 0,126 | 0 | — | 0 | 0,126 | 0 | −0,126 | 0 |
| P3-11 · voie-associative-subsidiarite | 0,61 | 0,816 | — | 0 | 0,61 | 0,816 | 0,206 | 0 |
| P3-12 · plafond-depense-achats | −0,04 | 0 | — | 0 | −0,04 | 0 | 0,04 | 0 |
| P3-13 · service-territorial-repas | 0,9 | 0,35 | — | 0 | 0,9 | 0,35 | −0,55 | 0 |
| P3-14 · diffusion-ia-par-les-metiers | 0,307 | 0 | — | 0 | 0,307 | 0 | −0,307 | 0 |
| P3-15 · destinations-emploi-annuel | 0,055 | 0,045 | — | 0 | 0,055 | 0,045 | −0,01 | 0 |
| P3-16 · bassins-de-vie-responsables | 0,108 | 0 | — | 0 | 0,108 | 0 | −0,108 | 0 |
| P3-17 · recrutement-engagement-territorial | 0,0315 | 0 | — | 0 | 0,0315 | 0 | −0,0315 | 0 |
| P3-18 · partenariats-mediterraneens-de-services-publics | 0,23 | 0 | — | 0 | 0,23 | 0 | −0,23 | 0 |
| P4-01 · chaleur-eau-bassin | 0,59 | 0,615 | — | 0 | 0,59 | 0,615 | 0,025 | 0 |
| P4-02 · souverainete-ue | 3,645 | 0,15 | — | 0 | 3,645 | 0,15 | −3,495 | 0 |
| P4-03 · continuite-civile-militaire | 0,45 | 0,45 | — | 0 | 0,45 | 0,45 | 0 | 0 |
| P4-04 · kilometres-electrifies | 0,575 | −0,0549 | — | 0 | 0,575 | −0,0549 | −0,6299 | 0 |
| P4-05 · sobriete_reallocation | 1,84 | 0,365 | C013 | −0,18 | 1,66 | 0,185 | −1,475 | 0 |
| P4-06 · pacte-retraite-branche | 0,01 | 0 | — | 0 | 0,01 | 0 | −0,01 | 0 |
| P4-07 · socle-primaire-garanti | 1,0132 | 0 | — | 0 | 1,0132 | 0 | −1,0132 | 0 |
| P4-08 · droit-tirage-domicile | 1,63285 | 1,649375 | — | 0 | 1,63285 | 1,649375 | 0,016525 | 0 |
| P4-09 · courtes-peines-milieu-ouvert | 0,108 | 0 | — | 0 | 0,108 | 0 | −0,108 | 0 |
| P4-10 · recours-et-controle-independant | 0,0744 | 0 | — | 0 | 0,0744 | 0 | −0,0744 | 0 |
| P4-11 · monopole-public-cannabis-regule | 0,465 | 0,036 | — | 0 | 0,465 | 0,036 | −0,429 | 0 |
| P4-12 · contribution-transmissions-cumulees | 0,1 | 0,125 | — | 0 | 0,1 | 0,125 | 0,025 | 0 |
| P4-13 · fiscalite-dommages-agricoles | 0,84 | 0,08 | — | 0 | 0,84 | 0,08 | −0,76 | 0 |
| P4-14 · continuite-numerique-territoriale | 0,315 | 0 | — | 0 | 0,315 | 0 | −0,315 | 0 |
| P4-15 · priorite-usages-residents | 0,06 | 0,054 | — | 0 | 0,06 | 0,054 | −0,006 | 0 |
| P4-16 · pactes-territoriaux-soumis-au-vote | 0,0225 | 0 | — | 0 | 0,0225 | 0 | −0,0225 | 0 |
| P4-17 · formalisation-travail-resident | 0,054175 | 0,0212625 | — | 0 | 0,054175 | 0,0212625 | −0,0329125 | 0 |
| P4-18 · substitution-civile-avec-allies | 0,12 | 0 | — | 0 | 0,12 | 0 | −0,12 | 0 |

## Ordre de décision

| Programme | critique_an1 | structurelle_an2_3 | accompagnement | Total |
|---|---:|---:|---:|---:|
| P1 | 8 | 12 | 6 | 26 |
| P2 | 8 | 15 | 2 | 25 |
| P3 | 8 | 11 | 5 | 24 |
| P4 | 8 | 16 | 6 | 30 |
| Total | 32 | 54 | 19 | 105 |

Les verrous de 2028 engagent une assiette transversale, un droit ou une commande difficile à annuler. Les conditions structurelles bornent la montée en charge en 2029–2030. Les contrôles d’accompagnement valent pour chaque opérateur ou chaque dossier. La date de l’acte l’emporte dans tous les cas, y compris si un lot démarre plus tôt. Un échec suspend l’acte selon la [fiche de la dépendance](rapport-interdependances.md).

## De la cinquième annuité à l’exercice 2032

À prix de 2026, G est le besoin après reclassements, avant nouvelle expertise. La colonne Dates isole les échéances et le transfert des charges d’intérêts au compte national. Les colonnes suivantes mesurent l’effet sur le besoin du changement des économies, du dividende restitué et des recettes. Un signe positif accroît le besoin. La dernière colonne se réconcilie avec le compte primaire avant les trois votes nationaux. Les arrondis portent sur l’affichage.

| Choix | G | Dates | Économies | Dividende | Recettes | Besoin civil 2032 |
|---|---:|---:|---:|---:|---:|---:|
| P1-01 | 0,082000 | 0,000000 | 0,000000 | 0,000000 | 0,035735 | 0,117735 |
| P1-02 | 3,500000 | 0,000000 | 0,000000 | 0,000000 | 1,250000 | 4,750000 |
| P1-03 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,049752 | 0,049752 |
| P1-04 | 1,470000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 1,470000 |
| P1-05 | 3,489000 | −0,018000 | 0,000000 | 0,000000 | 0,493000 | 3,964000 |
| P1-06 | −0,103000 | 0,000000 | 0,000000 | 0,000000 | 0,480000 | 0,377000 |
| P1-07 | 1,108500 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 1,108500 |
| P1-08 | −0,051075 | 0,000000 | 0,000000 | 0,000000 | 0,058899 | 0,007824 |
| P1-09 | 0,411000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,411000 |
| P1-10 | 0,138000 | 0,002400 | 0,000000 | 0,000000 | 0,000000 | 0,140400 |
| P1-11 | 0,588000 | 0,000000 | 0,000000 | 0,000000 | 0,015000 | 0,603000 |
| P1-12 | 0,000000 | 0,000000 | 0,024000 | 0,000000 | 0,000000 | 0,024000 |
| P1-13 | 0,465000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,465000 |
| P1-14 | 0,478000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,478000 |
| P1-15 | 0,001600 | 0,000000 | 0,000000 | 0,000000 | 0,039421 | 0,041021 |
| P1-16 | 0,246250 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,246250 |
| P1-17 | 0,184000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,184000 |
| P1-18 | 0,102400 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,102400 |
| **P1** | 12,109675 | −0,015600 | 0,024000 | 0,000000 | 2,421807 | 14,539882 |
| P2-01 | 0,000000 | −0,015150 | 0,000000 | −0,005872 | −0,008183 | −0,029205 |
| P2-02 | 3,930000 | 0,000000 | 0,500000 | 0,000000 | 1,200000 | 5,630000 |
| P2-03 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,024537 | 0,024537 |
| P2-04 | −0,109100 | 0,000000 | 0,000000 | 0,000000 | 0,660000 | 0,550900 |
| P2-05 | 0,140000 | −0,300000 | 0,800000 | 0,000000 | 0,000000 | 0,640000 |
| P2-06 | −0,020600 | 0,000000 | 0,000000 | 0,000000 | 0,409400 | 0,388800 |
| P2-07 | 0,420000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,420000 |
| P2-08 | −0,039636 | 0,000000 | 0,000000 | 0,000000 | 0,061287 | 0,021651 |
| P2-09 | 0,054000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,054000 |
| P2-10 | 0,228000 | 0,001200 | 0,000000 | 0,000000 | 0,000000 | 0,229200 |
| P2-11 | −0,103000 | −0,200000 | 0,000000 | 0,000000 | 1,084347 | 0,781347 |
| P2-12 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 |
| P2-13 | 0,573000 | 0,000000 | 0,000000 | 0,000000 | 0,012000 | 0,585000 |
| P2-14 | 0,180000 | 0,000000 | 0,000000 | 0,000000 | 0,027651 | 0,207651 |
| P2-15 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,025509 | 0,025509 |
| P2-16 | 0,049000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,049000 |
| P2-17 | 0,119400 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,119400 |
| P2-18 | 0,056200 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,056200 |
| **P2** | 5,477264 | −0,513950 | 1,300000 | −0,005872 | 3,496549 | 9,753991 |
| P3-01 | −0,031000 | 0,000000 | 0,000000 | 0,000000 | 0,017712 | −0,013288 |
| P3-02 | 5,728000 | 0,000000 | 0,200000 | 0,000000 | 0,100000 | 6,028000 |
| P3-03 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,006523 | 0,006523 |
| P3-04 | 1,255000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 1,255000 |
| P3-05 | 0,691000 | 0,000000 | 0,000000 | 0,000000 | 1,000000 | 1,691000 |
| P3-06 | 0,004200 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,004200 |
| P3-07 | 0,674400 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,674400 |
| P3-08 | −0,005225 | 0,000000 | 0,000000 | 0,000000 | 0,049348 | 0,044123 |
| P3-09 | 0,084000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,084000 |
| P3-10 | 0,126000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,126000 |
| P3-11 | −0,206000 | −0,100000 | 0,000000 | 0,000000 | 0,562882 | 0,256882 |
| P3-12 | −0,040000 | 0,000000 | 0,190000 | 0,000000 | 0,000000 | 0,150000 |
| P3-13 | 0,550000 | 0,000000 | 0,000000 | 0,000000 | 0,288040 | 0,838040 |
| P3-14 | 0,307000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,307000 |
| P3-15 | 0,010000 | 0,000000 | 0,000000 | 0,000000 | 0,045000 | 0,055000 |
| P3-16 | 0,108000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,108000 |
| P3-17 | 0,031500 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,031500 |
| P3-18 | 0,230000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,230000 |
| **P3** | 9,516875 | −0,100000 | 0,390000 | 0,000000 | 2,069505 | 11,876380 |
| P4-01 | −0,025000 | 0,000000 | 0,000000 | 0,000000 | 0,162300 | 0,137300 |
| P4-02 | 3,495000 | 0,000000 | 0,000000 | 0,000000 | 0,150000 | 3,645000 |
| P4-03 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,012438 | 0,012438 |
| P4-04 | 0,629900 | 0,000000 | 0,000000 | 0,000000 | −0,000008 | 0,629892 |
| P4-05 | 1,475000 | 0,000000 | 0,000000 | 0,000000 | 0,185000 | 1,660000 |
| P4-06 | 0,010000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,010000 |
| P4-07 | 1,013200 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 1,013200 |
| P4-08 | −0,016525 | 0,000000 | 0,000000 | 0,000000 | 0,039797 | 0,023272 |
| P4-09 | 0,108000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,108000 |
| P4-10 | 0,074400 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,074400 |
| P4-11 | 0,429000 | 0,000000 | 0,000000 | 0,000000 | 0,002414 | 0,431414 |
| P4-12 | −0,025000 | 0,000000 | 0,000000 | 0,000000 | 0,175000 | 0,150000 |
| P4-13 | 0,760000 | 0,000000 | 0,000000 | 0,000000 | 0,090000 | 0,850000 |
| P4-14 | 0,315000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,315000 |
| P4-15 | 0,006000 | 0,000000 | 0,000000 | 0,000000 | 0,054000 | 0,060000 |
| P4-16 | 0,022500 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,022500 |
| P4-17 | 0,032913 | 0,000000 | 0,000000 | 0,000000 | 0,021263 | 0,054175 |
| P4-18 | 0,120000 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,120000 |
| **P4** | 8,424388 | 0,000000 | 0,000000 | 0,000000 | 0,892204 | 9,316591 |

Les deux charges de portage retirées correspondent aux intérêts déjà isolés dans la [ventilation](ventilation-programmes.json). Les écarts d’installation en sécurité et la fin des aides transitoires sont explicités sous chaque profil civil.

## P1 · La République des capacités essentielles

La production nationale et la santé passent avant le revenu disponible des actifs. L’État reprend la charge des garanties. Les foyers en emploi supportent l’essentiel du prélèvement, y compris les salariés modestes.

### Barèmes à voter

| Points | 2028 | 2029 | 2030 | 2031 | 2032 |
|---|---:|---:|---:|---:|---:|
| CSG d’activité supplémentaire | 1,25 | 2,25 | 3 | 3,5 | 3,75 |
| Hausse cumulée du taux normal de TVA | 0,5 | 1 | 1,5 | 2 | 2,5 |
| Minoration annuelle de la revalorisation des pensions | 0,5 | 0,5 | 0,5 | 0,5 | 0,5 |

### Passage aux flux civils

F, I et T désignent les montants primaires en 2032 avant économies, sans les intérêts comptés au niveau national. Les cinq colonnes datées donnent leur somme pour chaque exercice. Le dividende P2 est ensuite ajouté pour le montant collecté. La colonne précédente des dépenses brutes à cinq ans reste la référence pour comparer les dossiers.

| Choix | F 2032 | I 2032 | T 2032 | 2028 | 2029 | 2030 | 2031 | 2032 | Hypothèse civile |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1-01 | 0,24 | 0 | 0,45 | 0,09000 | 0,20400 | 0,34200 | 0,50400 | 0,69000 | F et lots par cinquièmes. Bonification à 3 % sur 0,4 / 1,6 / 3,6 / 6,4 / 10 d’encours moyen, sans demande directe. |
| P1-02 | 0,17 | 0,15 | 4,43 | 4,63000 | 4,69000 | 4,75000 | 4,75000 | 4,75000 | Dix opérations dès 2028. 2,50 d’apports non marchands, 0,20 de recapitalisations et 0,18 de perte CAPN sans impulsion. Soutien de 0,80 et carbone de 0,75 provisionnés à plein. Surprime de marché de 0,30 partagée entre F et I sur 60 / 80 / 100 %. |
| P1-03 | 1,05 | 0,75 | 0 | 0,63000 | 0,90000 | 1,35000 | 1,80000 | 1,80000 | 10 % préparatoires différés et 25 % de socle en 2028, puis 50 / 75 / 100 / 100 %. Aucune recette reportée de 2027. |
| P1-04 | 0,36 | 1,05 | 0,06 | 0,27000 | 0,56800 | 0,86600 | 1,16800 | 1,47000 | Tranches de travaux et ouvertures du rail, cumul 4,342. Ventilation intermédiaire au prorata F/I/T de l’annuité. |
| P1-05 | 0,24 | 1,5 | 2,224 | 0,79280 | 1,58560 | 2,37840 | 3,17120 | 3,96400 | Gestion et aides au prorata. Terrain 1,5 par cinquièmes hors impulsion. L’intérêt des offices est intégré à la charge de dette consolidée. |
| P1-06 | 0,09 | 0,05 | 0,192 | 0,09140 | 0,13280 | 0,19920 | 0,26560 | 0,33200 | Cinq tranches et amorçage de 0,025 imputé en 2028. |
| P1-07 | 0,2535 | 0,735 | 0,12 | 0,41865 | 0,63360 | 1,06350 | 1,08600 | 1,10850 | Crédits de préparation de 10 % regroupés avec la tranche de 30 %, puis 60 / 100 / 100 / 100 %. Entretien sur le stock d’ouverture de 0,1 / 0,4 / 1 / 2 / 3 tranches. |
| P1-08 | 2,09 | 0,3 | 0 | 0,46600 | 0,93800 | 1,41600 | 1,90000 | 2,39000 | F hors entretien à 2,00 et I par cinquièmes. Ajouter 0,2 M€ par site actif sur un stock de 30 / 90 / 180 / 300 / 450 sites. |
| P1-09 | 0,186 | 0,225 | 0 | 0,05670 | 0,15090 | 0,29760 | 0,42180 | 0,41100 | Travaux et ouvertures différenciés, 1,338 cumulés. Ventilation intermédiaire au prorata F/I/T de l’annuité. |
| P1-10 | 0,1364 | 0,004 | 0 | 0,03320 | 0,06000 | 0,08680 | 0,11360 | 0,14040 | Équipement annuel constant et cinq cohortes. Installation supplémentaire par cohorte de 0,0024. |
| P1-11 | 0,433 | 0,14 | 0 | 0,14300 | 0,24500 | 0,35800 | 0,47000 | 0,57300 | Cinq tranches décalées d’un an, aux totaux annuels du thème 11. I par cinquièmes et F par différence. Les fonds transitoires suivent leur extinction propre. |
| P1-12 | 0,004 | 0,02 | 0 | 0,00100 | 0,02100 | 0,02200 | 0,02300 | 0,02400 | Diagnostic différé de 0,001, puis quatre chantiers. Les extinctions de conventions sont isolées du brut. |
| P1-13 | 0,06 | 0,12 | 0,255 | 0,09700 | 0,17400 | 0,26100 | 0,34800 | 0,43500 | Cinq tranches, préparation différée de 0,010 en sus du fonctionnement. |
| P1-14 | 0,258 | 0,22 | 0 | 0,39100 | 0,08600 | 0,47200 | 0,55800 | 0,47800 | Deux sites à 150 M€ en 2028, 2030 et 2031. Deux renouvellements à 110 M€ en 2032. 43 M€ par site en service et préparation de 0,005. |
| P1-15 | 0,1248 | 0,105 | 0,03 | 0,05296 | 0,10392 | 0,15588 | 0,20784 | 0,25980 | Préparation de 0,001 différée et cinq tranches de dépenses. |
| P1-16 | 0,20625 | 0,04 | 0 | 0,05925 | 0,09850 | 0,14775 | 0,19700 | 0,24625 | Interfaces différées de 0,010 et cinq tranches sur les sites. |
| P1-17 | 0,16 | 0,01 | 0,01 | 0,03800 | 0,07200 | 0,10800 | 0,14400 | 0,18000 | Cinq tranches et préparation de 0,002 différée. |
| P1-18 | 0,02 | 0,05 | 0,0324 | 0,00500 | 0,04000 | 0,06120 | 0,10240 | 0,10240 | F sur 25 / 75 / 100 / 100 / 100 %, équipements à compter de 2029 et contributions européennes hors demande dès 2030. |

### Rendements et pertes par année

Chaque profil donne le rendement net direct 2028 à 2032, avant retour global de l’activité. Une perte reste négative. Une économie positive se retranche des dépenses une seule fois. Pour la TVA, le statique est déjà net des achats publics. Pour chaque sélection, la référence est le concours au compte des recettes après reclassements, ou l’économie déjà incluse dans la dépense. Les rendements nuls sont maintenus pour rendre les retraits visibles. Pour les deux dégrèvements conditionnels de P2, les bornes individuelles sont ordonnées par effet sur les recettes. Le compte agrégé recalcule chaque perte avec la recette correspondante de son état, sans sommer des extrêmes indépendants.

| Ligne | Nature | Référence | Statique 2032 | Net bas 2032 | Net central 2032 | Net haut 2032 | Net central par exercice |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1.01 · Contribution sur les revenus d’activité | Recette | hors secteur | 45,806570 | 31,698816 | 40,250239 | 45,117214 | 13,49869 / 24,23940 / 32,26008 / 37,59028 / 40,25024 |
| P1.02 · TVA au taux normal | Recette | hors secteur | 19,068750 | 17,161875 | 17,543250 | 17,924625 | 3,50865 / 7,01730 / 10,52595 / 14,03460 / 17,54325 |
| P1.03 · Revalorisation des pensions de base | Moindre dépense | hors secteur | 7,250000 | 3,552500 | 4,640000 | 5,872500 | 0,96000 / 1,92000 / 2,88000 / 3,78667 / 4,64000 |
| P1.04 · Accise au tarif normal sur le gaz | Recette | 0,608 | 0,616000 | 0,484428 | 0,572265 | 0,591008 | 0,57226 / 0,57226 / 0,57226 / 0,57226 / 0,57226 |
| P1.05 · Réduction de l’exonération salariale sur les heures majorées | Recette | 1,2 | 1,200000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P1.06 · Primes sur garanties des avances nucléaires | Recette | 0,05 | 0,050000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P1.07 · Majoration d’IR pour la défense | Recette | 1,8 | 1,812000 | 1,714770 | 1,750248 | 1,800947 | 0,43756 / 0,87512 / 1,31269 / 1,75025 / 1,75025 |
| P1.08 · Majoration d’IFI après plafonnement | Recette | 0,368 | 0,460000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P1.09 · Plus-values de reclassement foncier | Recette | 0,08 | 0,080000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P1.10 · Redevances de sol des offices consolidés | Recette | 0,045 | 0,045000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P1.11 · Contribution sur les pensions personnelles dépassant le seuil | Recette | 0,48 | 0,480000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P1.12 · Cotisations perdues lors des réductions d’activité | Moindre recette | −0,045 | −0,045000 | −0,045000 | −0,045000 | −0,045000 | −0,00900 / −0,01800 / −0,02700 / −0,03600 / −0,04500 |
| P1.13 · Contribution patronale de santé sur les salaires privés | Recette | 2,7898 | 2,781808 | 2,613230 | 2,730901 | 2,764561 | 0,54618 / 1,09236 / 1,63854 / 2,18472 / 2,73090 |
| P1.14 · IS perdu par déduction de la contribution patronale | Moindre recette | −0,348725 | −0,348725 | −0,348725 | −0,348725 | −0,348725 | −0,06975 / −0,13949 / −0,20924 / −0,27898 / −0,34873 |
| P1.15 · Confiscations définitives nettes supplémentaires | Recette | 0,01 | 0,010000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P1.16 · Paiements supplémentaires après procédure graduée | Recette | 0,005 | 0,005000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P1.17 · Abandon des amendes forfaitaires pour usage de stupéfiants | Moindre recette | −0,03 | −0,030000 | −0,030000 | −0,030000 | −0,030000 | −0,03000 / −0,03000 / −0,03000 / −0,03000 / −0,03000 |
| P1.18 · Extinctions de conventions pour rénover les bâtiments | Moindre dépense | 0,024 | 0,024000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P1.19 · Réduction d’impôt pour les équipements de transformation | Moindre recette | −0,03 | −0,030000 | −0,030000 | −0,030000 | −0,030000 | −0,00600 / −0,01200 / −0,01800 / −0,02400 / −0,03000 |
| P1.20 · Supplément d’IR au-delà de 10 000 € par foyer | Recette | 0,26 | 0,258090 | 0,191804 | 0,220579 | 0,245340 | 0,04412 / 0,08823 / 0,13235 / 0,17646 / 0,22058 |
| P1.21 · Billetterie publique évincée | Moindre recette | −0,0018 | −0,001800 | −0,001800 | −0,001800 | −0,001800 | −0,00036 / −0,00072 / −0,00108 / −0,00144 / −0,00180 |
| P1.22 · Dégrèvement individuel à la première délivrance | Moindre recette | −0,004 | −0,004000 | −0,004000 | −0,004000 | −0,004000 | −0,00080 / −0,00160 / −0,00240 / −0,00320 / −0,00400 |

### Hypothèses et preuve requise avant vote

Pour les lignes sectorielles, assiette × coefficient donne le statique à pleine charge en Md€ 2026. Appliquer le profil de chaque année puis la part conservée. Les coefficients intègrent les conversions d’unités. Les hypothèses de calcul sont des tests, y compris lorsqu’une étude publique en fournit le point de départ.

#### P1.01 · P1-CSG · Contribution sur les revenus d’activité

Point de CSG d’activité 2025 × déflateur 2026 × points votés. Supplément non déductible, hors pensions et capital.

L’assiette déclarée réagit à la baisse du revenu marginal conservé. On déduit aussi la perte sur les prélèvements antérieurs. La réponse de l’IR n’est qu’un repère.

**Décision.** PLFSS et coordination en loi de finances. Contrôle Urssaf des exonérations, du recouvrement et du cumul avec les contributions des employeurs.

Sources N02, N08, N17, N25.

#### P1.02 · P1-TVA · TVA au taux normal

Point 2025 net des achats publics × déflateur 2026 × hausse du taux normal. Les nouvelles bases de l’hébergement et des travaux ne rapportent ici aucun point additionnel.

Le gain consolidé retranche l’indexation des revenus et prestations après retour de cotisations. La contraction générale de la consommation passe ensuite par le PIB.

**Décision.** Loi de finances. Contrôler prix, mix de produits, dépenses publiques et droits indexés. Pas de hausse des taux réduits dans cette ligne.

Sources N07, N04, N22, S13.

#### P1.03 · P1-RET · Revalorisation des pensions de base

Branche vieillesse des régimes obligatoires de base. 3 Md€ par point l’année d’entrée, puis érosion par remplacement des cohortes. Hors complémentaires.

Dérogation comparable à celle de 2019. Le coût d’une protection des petites pensions et la perte d’IR et de contributions diminuent l’économie brute.

**Décision.** PLFSS et crédits des pensions de l’État. Garantie de non-baisse nominale, droits liquidés et complément compensateur à microsimuler avant chaque vote.

Sources N03, N18, N20, N21, N24, N25, N26.

#### P1.04 · P1-01 · Accise au tarif normal sur le gaz

[Estimation ordre de grandeur] 154 TWh × 4 €/MWh ÷ 1 000. Test normatif net de la perte sur la taxe existante, fraction = 1 − élasticité en valeur absolue × (4 + 3 457,4/212,3) / 100.

154 TWh PCS × 0,004. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,786409 / 0,929001 / 0,959429.

Les 154 TWh supposent 102 résidentiels, 42 tertiaires et 10 industriels, 27,5 % sous les déclarations normales 2025. Les exonérations, taux réduits et centrales sont déjà exclus. Prix de travail de 100 €/MWh hors TVA, entre les repères sectoriels. Tests de −0,60, −0,35 et −0,20 issus de la littérature sur les ménages, extrapolation fragile aux professionnels. En bas seulement, répéter le repli 2024–2025 pendant sept ans, soit 212,3 × (212,3/225,8)⁷ TWh au lieu de 154.

**Décision.** Vote en 2028 au taux plein. Contrôler les nouvelles exemptions et les changements de combustible. Ne pas ajouter de TVA induite ni de produit sur les centrales.

Sources A01, A03, A04.

#### P1.05 · P1-02 · Réduction de l’exonération salariale sur les heures majorées

[Estimation ordre de grandeur] 2,40 Md€ × 50 % au 1er janvier 2028. Le coût national estimé par le CPO pour 2025 excède cette référence de 0,08 Md€.

2,4 Md€ d’avantage salarial × 0,5. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

La dépense sociale agrégée ne donne pas les heures restant admissibles, nettes des exonérations concurrentes, ni la réponse des entreprises et des salariés à la perte de salaire net. Le passage à des primes ou au repos réduirait le rendement.

**Décision.** Exiger les heures, majorations et plafonds dans les déclarations sociales nominatives. Aucune reprise de la déduction patronale ni de l’exonération d’IR. Recouper avec le prélèvement commun sur les revenus d’activité.

Sources A12.

#### P1.06 · P1-02 · Primes sur garanties des avances nucléaires

[Estimation ordre de grandeur] Vingt avances hypothétiques de 250 M€ garantis × 1 % par an. Test de quatre nouvelles avances par an pendant cinq exercices.

5 Md€ d’avances garanties × 0,01. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Les 1 800 MW proposés par EDF renseignent les capacités offertes. Ils ne donnent ni le niveau des avances des acquéreurs ni les montants garantissables. La prime dépend de la sélection des industriels et de leur solvabilité.

**Décision.** Constater l’avance, sa durée, la couverture et le prix contractuel avant de compter une prime. Conserver les coûts de gestion et de sinistres. Vérifier tout avantage sélectif.

Sources A13.

#### P1.07 · P1-03 · Majoration d’IR pour la défense

[Estimation ordre de grandeur] 90,6 Md€ × 2 % de l’impôt initial après réductions et crédits, avant acomptes. Le dossier anticipait 90 Md€ après comportements. Taux de 2028 à 2032 à 25, 50, 75, 100 puis 100 % du plein taux.

90,6 Md€ de cotisation initiale × 0,02. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,946341 / 0,965921 / 0,993900.

Les 92,6 Md€ nets moins 1,4 de CEHR et 0,6 de CDHR donnent un plancher comptable de 90,6. Aucun ajout pour les crédits des non-imposés. Calculer sur la cotisation d’origine commune avec la culture.

**Décision.** Test normatif de recouvrement hors PAS à 98,55 %, avec un ou deux chocs de 1,8/90,6 inspirés du recul hors barème de 2025. En haut seulement, tester 99,39 % observés en PAS sans choc. Recalcul par foyer avant vote, sans majoration de majoration ni retour de TVA.

Sources A22, A23.

#### P1.08 · P1-05 · Majoration d’IFI après plafonnement

[Estimation ordre de grandeur] 2,30 × 20 % = 0,460 Md€ au barème statique. Le manifeste applique ensuite une fraction de 80 % sans mesure de la marge de plafonnement.

2,3 Md€ d’IFI acquitté × 0,2. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Les 493 Md€ de patrimoine ne sont pas la cotisation exigible. Les 2,3 Md€ d’IFI déjà acquittés ne disent pas quelle part d’un supplément serait écrêtée après l’IR, les dons, les dettes et les changements de détention.

**Décision.** Microsimuler par foyer avec les majorations d’IR et les plafonds. Vérifier les transferts de détention et la déductibilité des dettes avant de retenir un taux de collecte.

Sources A26, A22.

#### P1.09 · P1-05 · Plus-values de reclassement foncier

[Estimation ordre de grandeur] 8 000 cessions résiduelles × 100 000 € de gains taxables × 10 %. Démarrage supposé en 2028 sous condition d’identification des parcelles.

0,8 Md€ de gains nets de zonage × 0,1. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Le prix moyen d’un terrain destiné à une maison individuelle en 2025, 93 400 €, est inférieur au seul gain unitaire supposé de 100 000 €. Ce champ ne distingue pas les parcelles valorisées par reclassement. Une attente avant vente peut supprimer le fait générateur.

**Décision.** Apparier les actes à la date du changement de zonage. Retirer les acquisitions des offices et les prélèvements existants sur les plus-values et les terrains rendus constructibles.

Sources A27, A33.

#### P1.10 · P1-05 · Redevances de sol des offices consolidés

[Estimation ordre de grandeur] 3 Md€ × 1,5 %, sur 0,3 puis 0,9 puis 1,8 puis 3 Md€ de foncier en début d’exercice. À partir de 2032, plafond prudent de 3 Md€ tant que les nouveaux baux restent à vérifier.

3 Md€ de foncier loué en stock initial × 0,015. Profil annuel de 0,1000 / 0,3000 / 0,6000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

L’existence de 189 organismes agréés n’établit ni les stocks supplémentaires loués ni les loyers encaissés. L’assiette supposerait 60 000 droits à 50 000 € dès début 2031. Le coût foncier et les vacances modifient fortement la redevance.

**Décision.** Conditionner les recettes aux baux signés et aux loyers externes nets. Exclure les transferts internes. Si les offices sont hors APU, exclure aussi leurs loyers et réexaminer les subventions en capital.

Sources A28, A27.

#### P1.11 · P1-06 · Contribution sur les pensions personnelles dépassant le seuil

[Estimation ordre de grandeur] 2 millions de personnes × 12 000 € de droits excédant 36 000 € par an × 2 %. Taux de 0,4 à 2 % par pas de 0,4 point.

24 Md€ d’excédents individuels × 0,02. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Dans l’échantillon interrégimes 2020, 8 % dépassent 3 000 € bruts mensuels. À titre d’échelle, 8 % × 15,6 millions de pensionnés résidents de base ≈ 1,25 million, contre 2 millions projetés. Le seul centile supérieur reçoit 6 470 € en moyenne. Ces montants nominaux anciens ne donnent pas les excédents taxables en euros 2026 après exclusions.

**Décision.** Apparier fisc et régimes obligatoires, cumuler par personne les droits directs sur des mois distincts et retirer réversions, solidarité, non-résidents et exonérations. Écarter les doubles retenues et simuler l’IR après tout changement de déductibilité.

Sources A37.

#### P1.12 · P1-06 · Cotisations perdues lors des réductions d’activité

[Estimation ordre de grandeur] 15 000 réductions de salaire brut × −7 500 € × 40 % de prélèvements sociaux. Stocks de bénéficiaires de 8, 16, 24, 32 et 40 milliers. Part induite supposée stable à 15/40.

15000 réductions de quotité induites × −0,000003. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

L’hypothèse consiste à réduire de 20 % une rémunération annuelle de 37 500 €. Le brut moyen privé atteint 3 693 × 12 = 44 316 € en 2025. L’écart brut-net moyen de 1 − 2 797 / 3 693 = 24,3 % ne valide pas les taux marginaux de 20 % de retenues et de 20 % de cotisations patronales. Conserver le coût.

**Décision.** Suivre salaire et quotité avant et après entrée sur trois ans. Ne pas ajouter d’économies sur les pensions, ni réutiliser les rémunérations retirées dans le prélèvement commun sur l’activité.

Sources A38, A37.

#### P1.13 · P1-08 · Contribution patronale de santé sur les salaires privés

[Estimation ordre de grandeur] 7,4 ÷ 1 % × 1,016 = 751,84 Md€ de salaires privés en 2026, gelés en volume. Taux final de 0,370 %, ouvert par cinquièmes.

751,84 Md€ de rémunérations privées × 0,0037. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,939400 / 0,981700 / 0,993800.

La prévision révisée du PLFSS (+1,6 %) remplace celle de mai (+1,9 %) qui donnait 754 Md€ arrondis. Le point privé exclut les autres régimes. Test normatif fondé sur les restes à quinze mois observés dans les DOM, dans les très petites entreprises métropolitaines et dans le privé métropolitain. Le centre applique à tous la décote de 1,83 % des petits employeurs, pour couvrir aussi un risque de réduction de la paie taxable. Ces retards ne mesurent ni une perte définitive ni l’élasticité de l’emploi.

**Décision.** Contrôler la déclaration sociale nominative, les détachements et les exonérations. Écarter les salaires déjà pris en compte en formalisation et vérifier le cumul des prélèvements sur le coût du travail. Aucun retour de TVA ou de cotisations induites.

Sources B01, B02, B38.

#### P1.14 · P1-08 · IS perdu par déduction de la contribution patronale

[Estimation ordre de grandeur] 2,7898 Md€ × 50 % imputés sur un bénéfice × 25 % d’IS, avec signe négatif.

2,7898 Md€ de contribution patronale brute × −0,125. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le taux normal est documenté. La fraction de 50 % est un choix de simulation entre 25 % et 75 % de la charge, faute de croisement entre entreprises bénéficiaires, déficitaires ou exonérées. La perte centrale est conservée sur les 754 Md€ d’origine malgré la révision de l’assiette et la décote de la cotisation.

**Décision.** Vérifier la déductibilité et le taux effectif sur les liasses, notamment après les mesures industrielles. Suivre les déficits reportables sans compter une seconde perte au titre du même exercice.

Sources B01, B03.

#### P1.15 · P1-11 · Confiscations définitives nettes supplémentaires

[Estimation ordre de grandeur] 100 confiscations à 100 000 € nets. Les deux produits nouveaux suivent la même clé de montée, à partir de leur total de 1, 2, 5, 9 puis 15 M€.

100 dossiers supplémentaires × 0,0001. Profil annuel de 0,0667 / 0,1333 / 0,3333 / 0,6000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

La cible représente près de 7 % des versements 2025 de l’AGRASC au budget général. Ni les saisies ni les confiscations existantes ne prouvent ce supplément. Le délai entre saisie, jugement et réalisation reste inconnu.

**Décision.** Identifier les jugements exécutoires, les frais et les restitutions. Vérifier les doublons avec les enquêtes patrimoniales du thème 10 et les indemnisations des victimes.

Sources B09.

#### P1.16 · P1-11 · Paiements supplémentaires après procédure graduée

[Estimation ordre de grandeur] 25 000 paiements à 200 €. Même profil que les confiscations, faute de chronique distincte.

25000 paiements nouveaux × 0,0000002. Profil annuel de 0,0667 / 0,1333 / 0,3333 / 0,6000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Il faudrait encaisser sur un nombre de dossiers égal à 11,5 % des actes pour usage de 2025. Les paiements de l’ancien forfait ne prouvent pas le rendement de la procédure de remplacement. Aucune compensation de la perte des amendes.

**Décision.** Obtenir le suivi des dossiers sans double enregistrement des paiements existants. Ne pas valoriser les heures réaffectées.

Sources B06, B07.

#### P1.17 · P1-11 · Abandon des amendes forfaitaires pour usage de stupéfiants

[Estimation ordre de grandeur] 200 000 actes × 500 € × 30 % de recouvrement en valeur. Perte dès 2028.

200000 forfaits annuels retirés × −0,00000015. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

L’ANTAI compte 218 000 actes en 2025. La Cour mesure 34,6 % de paiements au stade forfaitaire avec l’ancien tarif. La conversion en valeur à 500 € reste incertaine, tout comme la fraction du cannabis. Le calcul conserve toute la perte centrale. Les échéances du dossier sont décalées d’un an.

**Décision.** Faire coïncider la perte et la bascule pénale. Réconcilier minorations, majorations, contestations et paiements au nouveau tarif. Les arriérés restent dans la référence.

Sources B06, B07, B08.

#### P1.18 · P1-12 · Extinctions de conventions pour rénover les bâtiments

[Estimation ordre de grandeur] 48 conventions à 0,5 M€ par an. Les stocks de 2, 42, 44, 46 puis 48 libéreraient 1, 21, 22, 23 puis 24 M€ de 2028 à 2032.

48 conventions éteintes en cumul × 0,0005. Profil annuel de 0,0417 / 0,8750 / 0,9167 / 0,9583 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Le versement moyen de l’État aux associations est de 83 000 € et la médiane de 4 900 €. Le budget vise des conventions six fois supérieures à la moyenne, sans désigner leurs bénéficiaires. L’économie, déjà déduite des transferts, est réintégrée en dépense.

**Décision.** Identifier les engagements externes arrivant à terme, la reconduction contrefactuelle et les indemnités. Exclure les transferts internes et les crédits annulés ailleurs. Ne compter une extinction qu’une fois dans le stock.

Sources B18.

#### P1.19 · P1-13 · Réduction d’impôt pour les équipements de transformation

[Estimation ordre de grandeur] 300 équipements à 0,5 M€ × 20 % imputables sur l’impôt dû.

0,15 Md€ d’équipements distincts des aides directes × −0,2. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

L’assiette cible vaut 1,4 % de tous les investissements corporels agroalimentaires de 2024 hors tabac. Ce périmètre est plus large que les équipements de transformation des protéines. L’enveloppe est intégralement provisionnée, même en cas d’imputation partielle.

**Décision.** Exclure les factures des travaux déjà subventionnés, contrôler les plafonds et l’impôt effectivement dû après les autres réductions. Aucune restitution en transfert.

Sources B24.

#### P1.20 · P1-15 · Supplément d’IR au-delà de 10 000 € par foyer

[Estimation ordre de grandeur] 4,2 millions de foyers × (16 145 − 10 000) € × 1 %. Le calcul sur la moyenne minore la somme des seules différences positives.

25,809 Md€ de fractions positives d’IR net × 0,01. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,743165 / 0,854661 / 0,950599.

La cible de 26 Md€ dépasse le montant retenu sur le seul dernier dixième des foyers classés par RFR par part. Effectif et IR net 2025 arrondis par défaut et gelés comme repères 2026. Test normatif de baisse de l’impôt moyen de 9,4 / 5,1 / 1,4 % (millième, centième et dixième supérieurs en 2025) avant seuil fixe, puis de 98,69 % de collecte, repère hors prélèvement à la source. Il s’agit de volatilité et non d’élasticités estimées.

**Décision.** Recalculer les fractions après crédits, restitutions, contributions sur les hauts revenus déjà comprises et autres mesures du programme. Aucun rendement sur les heures majorées. Vérifier les reports de revenus et la liquidation sur les foyers réellement imposés.

Sources B27, B11.

#### P1.21 · P1-15 · Billetterie publique évincée

[Estimation ordre de grandeur] Un million de participations × 15 % d’éviction × 12 € de recette perdue.

150000 entrées payantes remplacées × −0,000000012. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Les 38 % de poursuite d’activités après le pass Culture ne permettent pas d’inférer la part des achats qui auraient eu lieu sans aide. La perte de 1,8 M€ du dossier est maintenue malgré cette incertitude.

**Décision.** Comparer les entrées payantes des mêmes lieux avant et après intervention, à fréquentation comparable. Écarter les opérateurs privés de la perte directe de billetterie publique.

Sources B29.

#### P1.22 · P1-17 · Dégrèvement individuel à la première délivrance

[Estimation ordre de grandeur] 80 000 premiers titres × 50 % de bénéficiaires × 100 € de dégrèvement.

40000 premiers titres avec dégrèvement × −0,0000001. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Les 40 000 dégrèvements valent environ 11 % des premiers titres de 2025. Les exonérations, taux réduits et conditions de ressources empêchent de déduire le nombre éligible des seuls 377 000 titres. La perte proposée reste provisionnée.

**Décision.** Vérifier le montant de taxe dû après les exemptions. Exclure les titres déjà gratuits, les renouvellements et toute aide de remplacement comptabilisée séparément.

Sources B34, B35.

### Conditions par échéance

#### critique_an1 · 8

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D001 | Disposer d'une chaîne de fournisseurs qualifiés, d'un plan de charge industriel réaliste et de procédures de contrôle qualité adaptées à la construction en série. | Avant commande de série, le maître d'ouvrage et les industriels font contrôler indépendamment la qualification par lot, les capacités des sous-traitants et le plan de charge. | Différer les lots non qualifiés et les garanties correspondantes. Reprogrammer la série sur les capacités vérifiées. |
| D002 | Obtenir l'autorisation européenne du schéma de financement nucléaire et de son dispositif de soutien contractuel. | Avant garantie, bonification ou contrat de soutien, le Gouvernement obtient la décision européenne couvrant les conditions financières définitives. | Suspendre le soutien aux EPR2 et retirer de la trajectoire les engagements et capacités qui en dépendent. |
| D016 | Couvrir le solde attendu de −3,50 et le besoin de trésorerie de 6,00 actifs inclus, qualifier chaque apport, les garanties et le risque de recapitalisation. | Avant acquisition, le Trésor documente prix de marché, droit sur l’actif, rendement et liquidité. Voter la couverture de 3,50 et le financement de 2,50 d’achats financiers, puis tester le reclassement. | Suspendre les participations non financées. Si l’apport doit être transféré, diminuer les achats hors solde du même montant et soumettre le nouveau déficit au vote. |
| D017 | Établir les fondements européens des interventions capitalistiques et des aides, leur compatibilité avec le marché intérieur et les scénarios de résolution des contentieux. | Avant souscription ou commande réservée, Industrie et Trésor établissent les conditions de marché, les bases d'aide ou exceptions utilisables, les décisions requises et le scénario contentieux. | Retirer la préférence ou suspendre l'apport concerné et réviser la capacité nationale projetée. |
| D029 | Financer le besoin central consolidé de 3,489 Md€ par an avant couverture complémentaire et examiner les emprunts dans la trajectoire de dette. | Avant tout achat, Budget et Parlement financent le besoin, classent les offices et contrôlent les loyers, les apports et la dette. Identifier la charge d’intérêt déjà inscrite dans le secteur. | Limiter acquisitions et conventions aux crédits votés. Si un office sort du périmètre, recalculer ensemble loyers, subventions, investissements et service de dette. |
| D030 | Création législative des Offices Fonciers Métropolitains et transfert encadré du permis en carence SRU. | Avant acquisition ou signature d'un permis transféré, le Parlement crée les offices et encadre le constat de carence, le transfert, sa durée et les recours. | Suspendre les actes des offices et les permis fondés sur le transfert. Conserver l'autorité de signature existante. |
| D043 | Validation de l'assiette patronale par microsimulation Urssaf, de son interaction avec les allègements généraux et de la trajectoire de l'ONDAM. | Finances et Assurance maladie simulent la perte d’IS, les allègements et l’assiette par établissement. Affecter par site les charges récurrentes jusqu’en 2037 et prévoir le vote de la contribution avant extension. | Geler les ouvertures non financées et préserver les équipes en place. Ne pas ajouter un rendement hospitalier hypothétique au financement. |
| D077 | Garantir la puissance disponible localement, les raccordements dédiés et les conditions environnementales des implantations, avec prise en compte des besoins concurrents et des possibilités d'effacement. | Avant achat des équipements, exploitant, gestionnaires de réseau et autorités environnementales valident raccordements datés, refroidissement, pointe concurrente et effacement compatible avec le secours. | Déplacer ou différer la paire de sites et retirer les capacités de calcul sans alimentation garantie. |

#### structurelle_an2_3 · 12

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D018 | Valider l'assiette positive de l'IR, autoriser la majoration de 2 % et assurer le suivi des charges induites dans la trajectoire SEC 2010. | Avant commandes, la DGFiP simule la majoration cumulée avec les autres prélèvements. Le Parlement vote l'assiette et les crédits en coût complet. | Retirer la recette présumée et différer les recrutements ou ateliers au-delà des crédits acquis. |
| D035 | Consolider les pensions personnelles admissibles par individu à partir des données interrégimes appariées aux données fiscales, valider le rendement et vérifier le seuil de financement de 18,85 Md€ au scénario central. | Caisses et DGFiP apparient droits personnels et durée de liquidation par personne. Valider le seuil proratisé de 36 000 €, la baisse induite des prélèvements et le nombre de diagnostics et de remplacements effectivement finançables. | Si l’assiette est insuffisante, faire voter la couverture du solde restant ou restreindre les ouvertures de droits, en préservant les engagements pris. |
| D039 | Garantir les crédits annuels et suivre les autorisations d'engagement, les restes à payer postérieurs à 2032 et les coûts complets des plateformes. | Enseignement supérieur et Budget distinguent les 30 ouvertures des 90 sites exploités. Réserver 360 emplois et 90 GWh annuels, puis suivre séparément les paiements des consortiums jusqu’en 2036. | Différer les sites sans personnel ou sans alimentation, maintenir les contrats déjà acquis et ne pas réutiliser leurs crédits pour financer le nouveau programme. |
| D049 | Garantir une programmation pluriannuelle des investissements et des charges récurrentes, incluant la consolidation SEC 2010 et le financement après achèvement. | Avant marché de travaux, Justice et Budget font voter un échéancier consolidé distinguant investissement, mise en service et charges permanentes après achèvement. | Différer l'extension sans exploitation financée et exclure ses places des capacités utilisables. |
| D053 | Garantir la capacité des autorités judiciaires à diriger les enquêtes, traiter les recours, prononcer les décisions patrimoniales et permettre leur exécution. Financer séparément les besoins additionnels effectivement identifiés. | Avant montée en charge, Justice chiffre par juridiction les journées d'enquête dirigée, d'audience, de recours et d'exécution. Budget ouvre séparément les moyens additionnels. | Échelonner le déploiement du vivier d'enquêteurs et retirer toute recette anticipée de saisie. |
| D057 | Contrôle des capacités SPIP, TIG, PNACO et protection des témoins. | Avant extension du programme, Justice rapproche les flux attendus des capacités judiciaires spécialisées, places appropriées, tuteurs et rendez-vous d'injonction. | Limiter l'extension aux dossiers et sanctions que les services peuvent effectivement traiter, sous réserve des décisions des magistrats. |
| D059 | Voter la compensation entre administrations et, à défaut de redéploiements, un gage résiduel sur l’IS brut. Rendement à actualiser et non acquis. | Avant extension, Budget et Santé font voter la répartition des crédits par administration. Imputer les gages vérifiés au compte unique du programme et solder la différence entre les flux annuels avant engagement. | Écarter le rendement hypothétique et différer les tranches nouvelles hors socle de soins jusqu’à la couverture des paiements. |
| D070 | Sécuriser la compatibilité des régimes d'aide, les procédures de notification et leur fondement juridique au-delà de 2029. | Avant octroi, Agriculture et affaires européennes identifient le régime de chaque bénéficiaire, vérifient les cumuls et obtiennent les autorisations requises pour la durée engagée. | Suspendre les nouvelles attributions hors période couverte et recalculer les projets réalisables. |
| D071 | Vérifier l'imputabilité fiscale par groupe économique et financer le besoin public récurrent central de 0,465 Md€. | Avant sélection des plateformes, DGFiP simule l'impôt disponible par groupe. Budget finance le besoin net et l'entretien des actifs retenus. | Retrancher les réductions non imputables des plans d'entreprise et différer les plateformes dont le financement ne tient plus. |
| D078 | Inscrire les dépenses d'exploitation et les acquisitions par cohorte dans une programmation soutenable, après confirmation du classement SEC 2010. | Avant commande, Budget et opérateur documentent le classement SEC, l'échéancier par cohorte, l'énergie, la maintenance et les crédits de remplacement. | Décaler une cohorte complète et son exploitation plutôt que d'annoncer une capacité de secours incomplète. |
| D084 | Obtenir une microsimulation DGFiP des fractions excédentaires d'impôt net par foyer, sécuriser le supplément fiscal et ajuster les crédits aux recettes confirmées. | Avant attribution des créneaux, DGFiP microsimule les tranches et leur cumul avec les autres suppléments. Parlement et Culture alignent les crédits sur le produit sécurisé. | Retirer la recette non confirmée et réduire les nouvelles conventions d'accès à l'enveloppe disponible. |
| D091 | Ouvrir des crédits permanents et organiser la redistribution des concours à enveloppe constante, avec consolidation des flux internes aux administrations publiques. | Avant reprise des dossiers, Budget et ministères votent les crédits de personnel et publient par bénéficiaire les concours déplacés et les dépenses finales consolidées. | Retarder l'extension des garanties aux démarches sans capacité d'instruction permanente. |

#### accompagnement · 6

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D054 | Déployer des environnements documentaires sécurisés avec traçabilité des pièces, contrôle des habilitations et maîtrise des durées légales de conservation. | Avant dépôt des pièces, Justice et Intérieur réceptionnent un environnement testé pour intégrité, habilitations, journalisation, restitution et purge selon la catégorie de pièce. | Différer la migration des dossiers et conserver les circuits probatoires déjà autorisés. |
| D058 | Grille des 150 spécialistes, moyens douaniers et contrôle conjoint des sites. | Avant redéploiement, Intérieur et Budget valident postes protégés, tableaux de relève et rémunérations nécessaires au recrutement des spécialistes. | Réduire la montée en charge des enquêtes spécialisées et retirer les postes comptés simultanément en patrouille. |
| D067 | Identifier le propriétaire, le maître d'ouvrage compétent, les engagements contractuels et le financement de l'entretien sur la durée de vie de chaque projet. | Avant chaque tranche, propriétaire public et maître d'ouvrage produisent titre, engagements en cours, plan de maintenance et financement en coût complet. | Écarter l'actif sans titre ou entretien financé et limiter le redéploiement aux projets prêts. |
| D100 | Disposer de formateurs spécialisés, d'outils de diagnostic pédagogique et de capacités d'évaluation des niveaux linguistiques initiaux et finaux. | Avant garantie de place, opérateurs de formation et services d'intégration valident qualifications, disponibilités et tests adaptés aux niveaux et situations d'illettrisme. | Échelonner les inscriptions sur les places encadrées et exclure des résultats les progressions non mesurées. |
| D101 | Coordonner les locaux, les opérateurs territoriaux et l'offre effective de garde, sans évincer les familles déjà inscrites. | Avant convocation, préfecture, collectivités et opérateurs confirment salle, horaires et places de garde disponibles après prise en compte des familles inscrites. | Déplacer les sessions ou financer des places additionnelles avant d'exiger la présence du parent. |
| D104 | Définir les services énergétiques civils prioritaires, les durées maximales tolérables d'interruption, les caractéristiques des réseaux et les capacités d'interconnexion. | Avant réservation européenne, services énergie, opérateurs de réseaux et autorités civiles signent les priorités, délais maximaux et capacités de réception testées en crise simultanée. | Retirer les réservations inutilisables dans le délai requis et réévaluer la couverture civile sur les moyens disponibles. |

## P2 · Libérer l'offre et assurer les transitions

Le désarmement de la C3S transfère la charge des entreprises en cascade vers les consommateurs et les retraités. Le dividende carbone ne compense pas la TVA générale.

### Barèmes à voter

| Points | 2028 | 2029 | 2030 | 2031 | 2032 |
|---|---:|---:|---:|---:|---:|
| CSG d’activité supplémentaire | 0,75 | 1 | 1,5 | 1,75 | 2 |
| Hausse cumulée du taux normal de TVA | 1 | 2 | 3 | 4 | 4,5 |
| Minoration annuelle de la revalorisation des pensions | 0,8 | 0,8 | 0,8 | 0,8 | 0,8 |

### Passage aux flux civils

F, I et T désignent les montants primaires en 2032 avant économies, sans les intérêts comptés au niveau national. Les cinq colonnes datées donnent leur somme pour chaque exercice. Le dividende P2 est ensuite ajouté pour le montant collecté. La colonne précédente des dépenses brutes à cinq ans reste la référence pour comparer les dossiers.

| Choix | F 2032 | I 2032 | T 2032 | 2028 | 2029 | 2030 | 2031 | 2032 | Hypothèse civile |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P2-01 | 0,072 | 0 | 0 | 0,08400 | 0,07200 | 0,07200 | 0,07200 | 0,07200 | Pilote différé de 0,002 F et 0,010 I. Gestion de 0,072 chaque année. Transfert ajouté au centime de collecte carbone, avance hors solde. Intérêts dans la charge APU. |
| P2-02 | 0,1 | 0 | 0 | 1,80000 | 1,80000 | 1,80000 | 1,80000 | 0,10000 | Gestion de 0,10 dès le premier exercice. Robots, 4,5 × 20 % + 8 × 10 % par an jusqu’à fin 2031. CIR retranché en T au seul net documenté. PEA et C3S classés en pertes. |
| P2-03 | 0,36 | 0,36 | 0 | 0,43200 | 0,54000 | 0,72000 | 0,90000 | 0,72000 | 10 % préparatoires différés et 25 % de socle en 2028, puis 50 / 75 / 100 / 100 %. Aucune recette reportée de 2027. Transition supplémentaire 0,144 F et 0,036 I jusqu’en 2031. |
| P2-04 | 0,3409 | 0,01 | 0,2 | 0,13000 | 0,18400 | 0,42500 | 0,50000 | 0,55090 | Coûts avant ajustement des recettes. Aux besoins publiés s’ajoutent les perceptions de 0 / 0 / 0,33 / 0,528 / 0,660. Dernière annuité non arrondie. Ventilation intermédiaire au prorata F/I/T de l’annuité. |
| P2-05 | 0,34 | 0,3 | 0 | 0,39500 | 0,56000 | 0,77500 | 0,94000 | 0,64000 | Cadastre 0,25 et accompagnement jusqu’à 0,09, travaux jusqu’à 0,30 et filet locatif de 0,30 éteint en 2032. Avant imputation des seules économies APL et rénovation vérifiables. |
| P2-06 | 0,304 | 0 | 0,0336 | 0,08752 | 0,13504 | 0,20256 | 0,27008 | 0,33760 | Cinq tranches de crédits du budget général, programme 103 de la mission Travail, emploi et administration des ministères sociaux [S25, p. 315 et 386], abondées sur les barèmes nationaux avant D034. Amorçage distinct de 0,020 en 2028. Relais conditionnel de 2 100 € par stagiaire et plafonnement des admissions au coût vérifié. La perte d’IS est réservée à part. |
| P2-07 | 0,31 | 0,09 | 0,02 | 0,16800 | 0,25200 | 0,42000 | 0,42000 | 0,42000 | Crédits de préparation de 10 % regroupés avec la tranche de 30 %, puis 60 / 100 / 100 / 100 %. |
| P2-08 | 0,31 | 0,1 | 1,965 | 0,47500 | 0,95000 | 1,42500 | 1,90000 | 2,37500 | Cinquièmes du centre F/I/T. Aucun rendement de productivité ajouté. |
| P2-09 | 0,045 | 0,006 | 0,003 | 0,01560 | 0,02520 | 0,03480 | 0,04440 | 0,05400 | Quinze sites de 0,4 M€ chaque année et fonctionnement par cohortes. |
| P2-10 | 0,2132 | 0,016 | 0 | 0,05960 | 0,10200 | 0,14440 | 0,18680 | 0,22920 | Équipement annuel constant et cinq cohortes. Installation supplémentaire par cohorte de 0,0012. |
| P2-11 | 1,096 | 0,15 | 0 | 0,84900 | 1,09800 | 1,14800 | 1,19700 | 1,24600 | F et I par annuité du thème 11 décalée d’un an, I par cinquièmes et F par différence. Fonds viticole aux dates civiles, sans reprise de la tranche 2027 et sans prorogation en 2032. |
| P2-12 | 0,1 | 0,05 | 0,5 | 0,70000 | 0,65000 | 0,65000 | 0,65000 | 0,65000 | Application et versement dès 2028 à plein, avec 0,050 de préparation logicielle supplémentaire. La CFE ne baisse qu’à partir de 2029. |
| P2-13 | 0,06 | 0,075 | 0,45 | 0,12700 | 0,23400 | 0,35100 | 0,46800 | 0,58500 | Cinq tranches, préparation différée de 0,010 en sus du fonctionnement. Chaque cohorte agricole coûte 0,09 par an sur cinq ans, 0,90 restant à servir après 2032. |
| P2-14 | 0,3 | 0,036 | 0 | 0,10900 | 0,16200 | 0,22000 | 0,27800 | 0,33600 | Six chaînes par an, contrôle 0,010, accueil et exploitation à 0,290 par cinquièmes. Préparation de 0,005. |
| P2-15 | 0,003 | 0,004 | 0,0262 | 0,00764 | 0,01328 | 0,01992 | 0,02656 | 0,03320 | Préparation de 0,001 différée et cinq tranches de dépenses. |
| P2-16 | 0,045 | 0,004 | 0 | 0,01200 | 0,01800 | 0,01800 | 0,02400 | 0,04900 | Voie du Congrès. F et I à 50 / 75 / 75 / 100 / 100 %, surcoût électoral de 0,025 en 2032. |
| P2-17 | 0,096 | 0,02 | 0,002 | 0,02560 | 0,04720 | 0,07080 | 0,09440 | 0,11800 | Cinq tranches et préparation de 0,002 différée. |
| P2-18 | 0,03 | 0,01 | 0,0162 | 0,00750 | 0,02750 | 0,04310 | 0,05620 | 0,05620 | F sur 25 / 75 / 100 / 100 / 100 %, équipements à compter de 2029 et contributions européennes hors demande dès 2030. |

### Rendements et pertes par année

Chaque profil donne le rendement net direct 2028 à 2032, avant retour global de l’activité. Une perte reste négative. Une économie positive se retranche des dépenses une seule fois. Pour la TVA, le statique est déjà net des achats publics. Pour chaque sélection, la référence est le concours au compte des recettes après reclassements, ou l’économie déjà incluse dans la dépense. Les rendements nuls sont maintenus pour rendre les retraits visibles. Pour les deux dégrèvements conditionnels de P2, les bornes individuelles sont ordonnées par effet sur les recettes. Le compte agrégé recalcule chaque perte avec la recette correspondante de son état, sans sommer des extrêmes indépendants.

| Ligne | Nature | Référence | Statique 2032 | Net bas 2032 | Net central 2032 | Net haut 2032 | Net central par exercice |
|---|---:|---:|---:|---:|---:|---:|---:|
| P2.01 · Contribution sur les revenus d’activité | Recette | hors secteur | 24,430171 | 17,160018 | 21,559159 | 24,082436 | 8,10880 / 10,80536 / 16,18878 / 18,87561 / 21,55916 |
| P2.02 · TVA au taux normal | Recette | hors secteur | 34,323750 | 30,891375 | 31,577850 | 32,264325 | 7,01730 / 14,03460 / 21,05190 / 28,06920 / 31,57785 |
| P2.03 · Revalorisation des pensions de base | Moindre dépense | hors secteur | 11,600000 | 5,684000 | 7,424000 | 9,396000 | 1,53600 / 3,07200 / 4,60800 / 6,05867 / 7,42400 |
| P2.04 · Complément carbone sur la route | Recette | 1,3 | 1,320000 | 0,000000 | 1,303200 | 1,308800 | 0,32580 / 0,65160 / 0,97740 / 1,30320 / 1,30320 |
| P2.05 · Complément carbone sur les bâtiments et petits procédés | Recette | 0,72 | 0,720000 | 0,000000 | 0,710928 | 0,714816 | 0,17773 / 0,35546 / 0,53320 / 0,71093 / 0,71093 |
| P2.06 · Réduction du remboursement de gazole de fret | Recette | 0,36 | 0,360000 | 0,350880 | 0,353160 | 0,355440 | 0,08829 / 0,17658 / 0,26487 / 0,35316 / 0,35316 |
| P2.07 · Accise antérieure sur les carburants routiers évités | Moindre recette | 0 | −0,111780 | −0,111780 | −0,111780 | −0,111780 | −0,02795 / −0,05589 / −0,08384 / −0,11178 / −0,11178 |
| P2.08 · Accise antérieure sur le gazole de fret évité | Moindre recette | 0 | −0,068689 | −0,068689 | −0,068689 | −0,068689 | −0,01717 / −0,03434 / −0,05152 / −0,06869 / −0,06869 |
| P2.09 · Accise antérieure sur le chauffage évité | Moindre recette | 0 | −0,041039 | −0,041039 | −0,041039 | −0,041039 | −0,01026 / −0,02052 / −0,03078 / −0,04104 / −0,04104 |
| P2.10 · Restitution par baisse de l’accise électrique | Moindre recette | −0,27285 | −0,272850 | −0,057372 | −0,030447 | −0,030447 | 0,00000 / 0,00000 / −0,00484 / −0,03045 / −0,03045 |
| P2.11 · Réduction de l’exonération salariale sur les heures majorées | Recette | 1,2 | 1,200000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P2.12 · C001 · Suppression échelonnée de la C3S | Moindre recette | −5,4 | −5,400000 | −5,400000 | −5,400000 | −5,400000 | −1,35000 / −2,70000 / −4,05000 / −5,40000 / −5,40000 |
| P2.13 · C016 · Réduction d’impôt du PEA-Industrie | Moindre recette | −0,6 | −0,600000 | −0,600000 | −0,600000 | −0,600000 | −0,60000 / −0,60000 / −0,60000 / −0,60000 / −0,60000 |
| P2.14 · C017 · Plafond de CIR commun aux filiales | Moindre dépense | 0,57 | 0,569000 | 0,000000 | 0,470000 | 0,517273 | 0,47000 / 0,47000 / 0,47000 / 0,47000 / 0,47000 |
| P2.15 · C017 · Suppression du taux de CIR de 5 % | Moindre dépense | 0,4 | 0,400000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P2.16 · Majoration d’IR pour la défense | Recette | 0,72 | 0,720000 | 0,681366 | 0,695463 | 0,715608 | 0,17387 / 0,34773 / 0,52160 / 0,69546 / 0,69546 |
| P2.17 · Majoration transitoire d’IR pour la migration des capacités | Recette | 0 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,17387 / 0,17387 / 0,17387 / 0,17387 / 0,00000 |
| P2.18 · Tarification des kilomètres de poids lourds | Recette | 0,48 | 0,600000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P2.19 · Droit de congestion urbaine | Recette | 0,18 | 0,180000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P2.20 · Surtaxe temporaire des terrains nus constructibles | Recette | 0 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P2.21 · C004 · Frein à l’indexation des APL | Moindre dépense | 0,3 | 0,300000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P2.22 · C004 · Recentrage de MaPrimeRénov’ | Moindre dépense | 0,5 | 0,500000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P2.23 · Contribution employeur entre deux et quatre SMIC | Recette | 0,4094 | 0,409400 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P2.24 · Baisse potentielle d’impôt sur les sociétés liée à la contribution | Moindre recette | −0,0512 | −0,051200 | −0,051200 | −0,051200 | −0,051200 | −0,01024 / −0,02048 / −0,03072 / −0,04096 / −0,05120 |
| P2.25 · Contribution patronale de santé sur les salaires privés | Recette | 2,9029 | 2,894584 | 2,719172 | 2,841613 | 2,876638 | 0,56832 / 1,13665 / 1,70497 / 2,27329 / 2,84161 |
| P2.26 · IS perdu par déduction de la contribution patronale | Moindre recette | −0,3628625 | −0,362863 | −0,362863 | −0,362863 | −0,362863 | −0,07257 / −0,14515 / −0,21772 / −0,29029 / −0,36286 |
| P2.27 · Taxe de solidarité additionnelle sur la santé complémentaire | Moindre recette | −0,1254015 | −0,125402 | −0,125402 | −0,125402 | −0,125402 | −0,02508 / −0,05016 / −0,07524 / −0,10032 / −0,12540 |
| P2.28 · Contribution assise sur le produit brut des jeux | Recette | 0,14 | 0,140000 | 0,123398 | 0,135171 | 0,139118 | 0,13517 / 0,13517 / 0,13517 / 0,13517 / 0,13517 |
| P2.29 · Droit supplémentaire sur les vins tranquilles | Recette | 1,411 | 0,489832 | 0,409943 | 0,433481 | 0,456563 | 0,08670 / 0,17339 / 0,26009 / 0,34678 / 0,43348 |
| P2.30 · Accise sur la bière au tarif normal | Recette | 0,102 | 0,107500 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P2.31 · Abandon des amendes forfaitaires pour usage de stupéfiants | Moindre recette | −0,03 | −0,030000 | −0,030000 | −0,030000 | −0,030000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / −0,03000 |
| P2.32 · Érosion des prélèvements déjà assis sur les jeux | Moindre recette | −0,02 | −0,020000 | −0,020000 | −0,020000 | −0,020000 | −0,02000 / −0,02000 / −0,02000 / −0,02000 / −0,02000 |
| P2.33 · Variation nette des droits sur le tabac | Moindre recette | −0,054 | −0,054000 | −0,054000 | −0,054000 | −0,054000 | −0,01080 / −0,02160 / −0,03240 / −0,04320 / −0,05400 |
| P2.34 · TVA sur l’hébergement marchand au taux normal | Recette | 1,05 | 0,910000 | 0,563934 | 0,772737 | 0,818773 | 0,77274 / 0,77274 / 0,77274 / 0,77274 / 0,77274 |
| P2.35 · Dégrèvement de cotisation foncière des entreprises | Moindre recette | −0,4 | −0,400000 | −0,168773 | −0,122737 | 0,000000 | 0,00000 / −0,12274 / −0,12274 / −0,12274 / −0,12274 |
| P2.36 · Supplément saisonnier de redevance sur les prélèvements agricoles | Recette | 0,012 | 0,012000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P2.37 · Supplément d’IR au-delà de 5 000 € par foyer | Recette | 0,156 | 0,140427 | 0,119716 | 0,128349 | 0,135777 | 0,02567 / 0,05134 / 0,07701 / 0,10268 / 0,12835 |
| P2.38 · Surtaxe sur les ventes de billets de cinéma | Recette | 0,009 | 0,009000 | 0,000000 | 0,007691 | 0,008943 | 0,00154 / 0,00308 / 0,00461 / 0,00615 / 0,00769 |
| P2.39 · Contribution sur la vidéo payante | Recette | 0,0242 | 0,024200 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P2.40 · Taxe employeur perdue sur les admissions évitées | Moindre recette | −0,0011 | −0,001100 | −0,001100 | −0,001100 | −0,001100 | −0,00022 / −0,00044 / −0,00066 / −0,00088 / −0,00110 |
| P2.41 · Taxe individuelle perdue sur les admissions évitées | Moindre recette | −0,0003 | −0,000300 | −0,000300 | −0,000300 | −0,000300 | −0,00006 / −0,00012 / −0,00018 / −0,00024 / −0,00030 |

### Hypothèses et preuve requise avant vote

Pour les lignes sectorielles, assiette × coefficient donne le statique à pleine charge en Md€ 2026. Appliquer le profil de chaque année puis la part conservée. Les coefficients intègrent les conversions d’unités. Les hypothèses de calcul sont des tests, y compris lorsqu’une étude publique en fournit le point de départ.

#### P2.01 · P2-CSG · Contribution sur les revenus d’activité

Point de CSG d’activité 2025 × déflateur 2026 × points votés. Supplément non déductible, hors pensions et capital.

L’assiette déclarée réagit à la baisse du revenu marginal conservé. On déduit aussi la perte sur les prélèvements antérieurs. La réponse de l’IR n’est qu’un repère.

**Décision.** PLFSS et coordination en loi de finances. Contrôle Urssaf des exonérations, du recouvrement et du cumul avec les contributions des employeurs.

Sources N02, N08, N17, N25.

#### P2.02 · P2-TVA · TVA au taux normal

Point 2025 net des achats publics × déflateur 2026 × hausse du taux normal. Les nouvelles bases de l’hébergement et des travaux ne rapportent ici aucun point additionnel.

Le gain consolidé retranche l’indexation des revenus et prestations après retour de cotisations. La contraction générale de la consommation passe ensuite par le PIB.

**Décision.** Loi de finances. Contrôler prix, mix de produits, dépenses publiques et droits indexés. Pas de hausse des taux réduits dans cette ligne.

Sources N07, N04, N22, S13.

#### P2.03 · P2-RET · Revalorisation des pensions de base

Branche vieillesse des régimes obligatoires de base. 3 Md€ par point l’année d’entrée, puis érosion par remplacement des cohortes. Hors complémentaires.

Dérogation comparable à celle de 2019. Le coût d’une protection des petites pensions et la perte d’IR et de contributions diminuent l’économie brute.

**Décision.** PLFSS et crédits des pensions de l’État. Garantie de non-baisse nominale, droits liquidés et complément compensateur à microsimuler avant chaque vote.

Sources N03, N18, N20, N21, N24, N25, N26.

#### P2.04 · P2-01 · Complément carbone sur la route

[Estimation ordre de grandeur] 66 Mt × 20 €/t ÷ 1 000. Test normatif de baisse des tonnes de e × (66 × 0,05 + 8 × 0,045 × 2,5) / 1,50, avec e = 0,30 ou 0,20.

66 Mt de CO₂ fossile × 0,02. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,987273 / 0,991515.

Les émissions routières représentent environ 123 × 94 % = 115,6 Mt éq. CO₂ en 2025. Les 66 Mt avant substitution font l’hypothèse d’un champ fossile plus étroit et d’une électrification. Les 65 Mt du manifeste sont arrondies. Au prix conventionnel de 1,50 €/L hors TVA, tester 2,5 kg de CO₂/L et inclure la baisse supplémentaire des litres de fret sous moindre remboursement.

**Décision.** Retenir zéro si le prix ETS2 atteint ou dépasse la cible de 70 €/t à terme. Le test central suppose une référence de 50 €/t et des paliers de 5, 10, 15, 20 puis 20 €/t. Reverser la collecte nationale effective et elle seule. Exclure les enchères européennes et toute nouvelle imputation aux prélèvements de transport.

Sources A05, A06, A07, A08, A11.

#### P2.05 · P2-01 · Complément carbone sur les bâtiments et petits procédés

[Estimation ordre de grandeur] 36 Mt × 20 €/t ÷ 1 000. Test normatif de recul relatif de e × 3,60 / 100, avec e = 0,35 ou 0,20 et 0,18 t/MWh PCS.

36 Mt de CO₂ fossile × 0,02. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,987400 / 0,992800.

Les bâtiments émettent 45,4 Mt de CO₂ en 2025. La cible de 36 Mt avant réaction inclut aussi de petits procédés. Isoler les combustibles réellement livrés hors installations déjà soumises au premier marché. Le prix de travail de 100 €/MWh est extrapolé aux entreprises.

**Décision.** Retenir zéro si le prix ETS2 atteint ou dépasse la cible de 70 €/t à terme. Le test central suppose une référence de 50 €/t et des paliers de 5, 10, 15, 20 puis 20 €/t. Reverser la collecte nationale effective et elle seule. Exclure les enchères européennes et toute nouvelle imputation aux prélèvements de transport.

Sources A03, A04, A05, A11.

#### P2.06 · P2-01 · Réduction du remboursement de gazole de fret

[Estimation ordre de grandeur] 8 milliards de litres × 0,045 €/L. Test normatif de fraction maintenue 1 − e × (0,050 + 0,045) / 1,50, avec e = 0,40, 0,30 ou 0,20.

8 milliards de litres remboursables × 0,045. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,974667 / 0,981000 / 0,987333.

La prévision de niche 2027 donne 1,306 / 0,1556 ≈ 8,39 milliards de litres au tarif principal. La cible de 8 laisse 4,7 % pour électrification et ravitaillement transfrontalier. Sur ces litres, le signal carbone et la réduction du remboursement s’additionnent dans la réaction au prix. L’élasticité des ménages sert de test aux flottes professionnelles.

**Décision.** Contrôler les demandes de remboursement, le cas corse et les achats à l’étranger. Aucun prélèvement kilométrique dans cette simulation. Les taxis, autocars et véhicules agricoles restent hors champ.

Sources A07, A08, A09.

#### P2.07 · P2-01 · Accise antérieure sur les carburants routiers évités

[Estimation ordre de grandeur] Hors fret remboursé, (66 / 2,5 − 8) × 0,30 × 0,05 / 1,50 = 0,184 milliard de litres évités. Appliquer −60,75 €/MWh à 10 kWh/L.

0,184 milliard de litres hors fret aidé × −0,6075. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le test traite les autres carburants comme du gazole B7 et applique au stock initial le recul central de la demande. Les 8 milliards de litres ouvrant droit au remboursement sont traités à part.

**Décision.** Provision à demande centrale inchangée dans les stress, sans compter de TVA induite. À remplacer par les fractions essence, gazole et bioénergies constatées avant liquidation.

Sources A07, A08, A41.

#### P2.08 · P2-01 · Accise antérieure sur le gazole de fret évité

[Estimation ordre de grandeur] 8 × 0,30 × (0,05 + 0,045) / 1,50 = 0,152 milliard de litres évités. Appliquer −45,19 €/MWh à 10 kWh/L.

0,152 milliard de litres remboursables évités × −0,4519. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le prix cumule le carbone et la baisse du remboursement. La perte marginale sur le tarif existant est nette de la restitution antérieure. Le complément et les 4,5 centimes sont déjà corrigés de la réaction des transporteurs.

**Décision.** Isoler les litres par véhicule et par période. Provision conservée si le produit conditionnel diminue, à réviser conjointement avec les prix observés.

Sources A07, A08, A41.

#### P2.09 · P2-01 · Accise antérieure sur le chauffage évité

[Estimation ordre de grandeur] 36 / 0,18 × 0,35 × 3,60 / 100 = 2,52 TWh évités, valorisés à −3 457,4 / 212,3 €/MWh.

2,52 TWh PCS équivalent gaz × −0,016285445124823363. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le test central assimile les combustibles à du gaz au tarif normal et maintient cette perte dans les stress. Le tarif effectif des petits procédés dépend des exemptions et du mélange de combustibles.

**Décision.** Retirer les usages exonérés et recouper les livraisons physiques avec les droits. Ne compter ni TVA induite ni seconde érosion nationale.

Sources A01, A03, A04, A05.

#### P2.10 · P2-01 · Restitution par baisse de l’accise électrique

[Estimation ordre de grandeur] Plafond de référence à plein rythme de 250 TWh × 1,0914 €/MWh ÷ 1 000, soit 0,27285 Md€. Le montant statique avant écrêtement suit les paliers 25 / 50 / 75 / 100 / 100 %. Le droit est recalculé chaque année.

250 TWh au tarif normal × −0,0010914. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Liquidation conditionnelle selon les plafonds de P2.

L’assiette de 250 TWh est un choix de simulation. Le volume au tarif normal en 2025 atteignait 345 TWh. Appliquer le taux égal au montant liquidable en Md€ × 1 000 / TWh effectivement éligibles, avec régularisation des acomptes. Aucun gain au-delà du produit vérifié.

**Décision.** D003. Retirer du fret net les pertes de droits antérieurs, la gestion, le pilote et une réservation au taux marginal stressé appliqué à l’avance. Borner la baisse au solde positif et au plafond de référence. Vote préalable du manque éventuel sur le budget général ou report du palier.

Sources A02, A08, A09.

#### P2.11 · P2-02 · Réduction de l’exonération salariale sur les heures majorées

[Estimation ordre de grandeur] 2,40 Md€ × 50 % au 1er janvier 2028. Le coût national estimé par le CPO pour 2025 excède cette référence de 0,08 Md€.

2,4 Md€ d’avantage salarial × 0,5. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

La dépense sociale agrégée ne donne pas les heures restant admissibles, nettes des exonérations concurrentes, ni la réponse des entreprises et des salariés à la perte de salaire net. Le passage à des primes ou au repos réduirait le rendement.

**Décision.** Exiger les heures, majorations et plafonds dans les déclarations sociales nominatives. Aucune reprise de la déduction patronale ni de l’exonération d’IR. Recouper avec le prélèvement commun sur les revenus d’activité.

Sources A12.

#### P2.12 · P2-02 · C001 · Suppression échelonnée de la C3S

[Estimation ordre de grandeur] 3 375 Md€ × −0,16 %. Quatre retraits successifs de 0,04 point. La perte atteint 1,35 puis 2,70 puis 4,05 puis 5,40 Md€ et reste à 5,40 en 2032.

3375 Md€ de chiffre d’affaires après abattements × −0,0016. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le produit 2025 de 5,337 Md€ correspond à une base équivalente de 3 335,625 Md€. Le coût retenu dépasse de 0,036 Md€ la prévision 2026. La disparition des prélèvements en cascade peut déplacer les marges et l’organisation des achats.

**Décision.** Déduire 19 M€ par redevable avant calcul et vérifier les régimes particuliers. Aucun gain d’IS, de TVA ou d’emploi anticipé. La compensation à la CNAV est interne aux APU.

Sources A14, A40.

#### P2.13 · P2-02 · C016 · Réduction d’impôt du PEA-Industrie

[Estimation ordre de grandeur] 600 000 souscriptions équivalentes de 10 000 € × −10 %, chaque année à partir de 2028.

6 Md€ de versements éligibles × −0,1. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

La cible de 6 Md€ représente 60,2 % des versements 2025 sur PEA et 14,2 fois ceux des PEA-PME. Une réaffectation d’épargne déjà placée peut consommer le plafond sans financement industriel nouveau.

**Décision.** Provisionner le plafond sous réserve du vote. Imputer une seule fois sur l’impôt dû avant les majorations de défense et de numérique. Contrôler les retraits suivis de réinvestissement et les autres réductions.

Sources A15, A22.

#### P2.14 · P2-02 · C017 · Plafond de CIR commun aux filiales

[Estimation ordre de grandeur] Le CPO évalue le gain statique à 0,569 Md€, soit 0,569 / (30 % − 5 %) = 2,276 Md€ de base déplacée. Le dossier arrondit à 2,28 Md€. Test normatif central de 470/569, haut de 30/33, bas nul.

2,276 Md€ de dépenses de recherche déplacées × 0,25. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,826011 / 0,909091.

La simulation 2019 vaut 470 M€. Au centre, suspendre toute son actualisation à 569 M€ pour couvrir changements de périmètre et externalisations. En haut, retenir la proportion du nombre de grands bénéficiaires observés en 2022 par rapport à 2023, à poids uniforme. Les deux tests ne mesurent pas une élasticité causale.

**Décision.** Rapprocher les liasses au seuil de détention de 95 %, les sous-traitants et les changements de contrôle dès 2028. Réduire une seule fois le crédit restituable en dépense. Écarter tout autre gain d’IS ou de TVA.

Sources A12, A16.

#### P2.15 · P2-02 · C017 · Suppression du taux de CIR de 5 %

[Estimation ordre de grandeur] 8 Md€ × 5 % selon le chiffrage parlementaire. Le contrôle 2023 par groupes donne environ 25,153 × 27 % − 33 × 0,1 = 3,491 Md€ au-dessus du seuil après intégration.

8 Md€ supposés au-delà de 100 M€ × 0,05. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Le dépassement avant regroupement ne peut excéder le dépassement après regroupement à périmètre constant. Les 8 Md€ supposés dépassent même les 6,79 Md€ de dépenses totales des grands bénéficiaires observés en 2023. Les 400 M€ ne sont donc pas étayés par les déclarations disponibles.

**Décision.** Exiger les bases individuelles et l’évolution depuis 2023. Ne pas ajouter les 5 % sur la base déplacée de la ligne précédente. Ne réinscrire aucune recette fiscale pour ce crédit restituable.

Sources A16, A17.

#### P2.16 · P2-03 · Majoration d’IR pour la défense

[Estimation ordre de grandeur] 90 Md€ × 0,8 % de l’impôt initial après réductions et crédits, avant acomptes. Le dossier anticipait 90 Md€ après comportements. Taux de 2028 à 2032 à 25, 50, 75, 100 puis 100 % du plein taux.

90 Md€ de cotisation initiale × 0,008. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,946341 / 0,965921 / 0,993900.

Les 92,6 Md€ nets moins 1,4 de CEHR et 0,6 de CDHR donnent un plancher comptable de 90,6. Aucun ajout pour les crédits des non-imposés. Retirer par prudence la réduction PEA de 0,60 Md€ avant de calculer les deux contributions et le supplément numérique.

**Décision.** Test normatif de recouvrement hors PAS à 98,55 %, avec un ou deux chocs de 1,8/90,6 inspirés du recul hors barème de 2025. En haut seulement, tester 99,39 % observés en PAS sans choc. Recalcul par foyer avant vote, sans majoration de majoration ni retour de TVA.

Sources A22, A23, A15.

#### P2.17 · P2-03 · Majoration transitoire d’IR pour la migration des capacités

[Estimation ordre de grandeur] 90 Md€ × 0,20 % = 0,180 Md€ statique par an de 2028 à 2031, puis zéro en 2032. En central après prudence, 0,173866 Md€ annuels pour 0,180 de frais de migration.

90 Md€ de cotisation initiale × 0,002. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 0,0000. Part conservée basse, centrale et haute de 0,946341 / 0,965921 / 0,993900.

Les 92,6 Md€ nets moins 1,4 de CEHR et 0,6 de CDHR donnent un plancher comptable de 90,6. Aucun ajout pour les crédits des non-imposés. Retirer par prudence la réduction PEA de 0,60 Md€ avant de calculer les deux contributions et le supplément numérique.

**Décision.** La migration comprend 0,144 Md€ de fonctionnement et 0,036 d’investissement chaque année de 2028 à 2031, à inscrire côté dépenses. Test normatif de recouvrement hors PAS à 98,55 %, avec un ou deux chocs de 1,8/90,6 inspirés du recul hors barème de 2025. En haut seulement, tester 99,39 % observés en PAS sans choc. Recalcul par foyer avant vote, sans majoration de majoration ni retour de TVA.

Sources A22, A23, A15.

#### P2.18 · P2-04 · Tarification des kilomètres de poids lourds

[Estimation ordre de grandeur] 6 milliards de km × 0,10 €/km avant le facteur sectoriel de 80 %. Aucune perception en 2028 et 2029, puis 50 %, 80 % et 100 % du déploiement proposé.

6 milliards de véhicules-km potentiels × 0,1. Profil annuel de 0,0000 / 0,0000 / 0,5000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Le SDES donne 25,2 + 10,8 = 36 milliards de poids lourds-km en métropole. Le sixième supposé taxable n’est pas localisé. Ni le réseau non concédé résiduel, ni le produit des exemptions, détours et recouvrement ne sont mesurés.

**Décision.** Facturer à blanc par tronçon et catégorie. Déduire les concessions et redevances locales portant sur le même coût. Estimer les reports à la frontière et les litres déjà affectés par le carbone et par le remboursement réduit.

Sources A24, A08.

#### P2.19 · P2-04 · Droit de congestion urbaine

[Estimation ordre de grandeur] 60 millions × 3 € par franchissement, soit 240 000 passages facturés pour chacun de 250 jours. Même calendrier que la tarification du fret.

60 millions de franchissements visés × 0,003. Profil annuel de 0,0000 / 0,0000 / 0,5000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

À Paris, le trafic du périphérique a reculé de 4,3 % en 2025, sans mesure des entrées au cordon ni des heures payantes proposées. Les 60 millions supposent déjà retenues les exemptions, le changement de mode et le recouvrement.

**Décision.** Exiger habilitation, délibérations et comptages dans chaque sens à l’horaire de pointe. Éviter la double imputation des coûts aux poids lourds. Ne pas anticiper de TVA ou de versement mobilité additionnel.

Sources A25.

#### P2.20 · P2-05 · Surtaxe temporaire des terrains nus constructibles

[Estimation ordre de grandeur] 400 000 parcelles × 1 000 € au maximum. Produits de référence de 0,300 en 2028, 0,400 en 2029 et 2030, puis zéro dès 2031.

400000 parcelles en phase temporaire × 0,000001. Profil annuel de 0,7500 / 1,0000 / 1,0000 / 0,0000 / 0,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

L’enquête sur les terrains porte sur des achats, à 106 €/m² en moyenne, et ne recense pas le stock constructible desservi. La conversion de terrains ou la vente rétrécit la base. Les reports et exonérations ne sont pas chiffrés.

**Décision.** Exiger la liste cadastrale après exclusions. Éviter la superposition avec les taxes foncières existantes. Ne compter aucun rendement de la simulation de valeur foncière menée après extinction.

Sources A27.

#### P2.21 · P2-05 · C004 · Frein à l’indexation des APL

[Estimation ordre de grandeur] 1,2 million × 250 € de moindre aide annuelle contre référence. L’écart cumulé atteint deux tiers de la cible dès 2028 puis le plein montant en 2029.

1,2 million de ménages × 0,25. Profil annuel de 0,6667 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Les 1,2 million supposent de cibler 21,4 % des 5,6 millions de bénéficiaires de toutes les aides personnelles prévues en 2027. Le gel envisagé au PLF pourrait déjà produire 404 M€ en 2028. Le solde encore mobilisable en zone tendue hors grande précarité reste inconnu.

**Décision.** Identifier les foyers après la référence législative du programme 109. Simuler l’indexation par zone et le reste à vivre après la fin du filet en 2031. Aucun cumul avec le gel antérieur ou avec une revue nationale des prestations.

Sources A29.

#### P2.22 · P2-05 · C004 · Recentrage de MaPrimeRénov’

[Estimation ordre de grandeur] 50 000 × 10 000 € par prime. Aucune coupe en 2028–2029, puis 25 000, 50 000 et 50 000 nouvelles primes écartées.

50000 primes futures écartées × 0,00001. Profil annuel de 0,0000 / 0,0000 / 0,5000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Le nombre visé représente 16,2 % des 307 731 logements aidés pour leur rénovation énergétique en 2025. Une aide de 10 000 € dépasse de plus de trois fois la moyenne par geste de 3 203 € et reste sous les 40 429 € du parcours accompagné. Les dossiers futurs à la fois hors cible, non engagés et encore dotés ne sont pas identifiés.

**Décision.** Attendre la restitution du carbone, isoler les ménages modestes en logements F et G et les crédits restant à engager. Contrôler les prix des travaux et les pertes de TVA. Exclure les certificats d’économies d’énergie et les annulations déjà votées.

Sources A30, A31.

#### P2.23 · P2-06 · Contribution employeur entre deux et quatre SMIC

[Estimation ordre de grandeur] 17 millions d’EQTP × 22 214,62 € × [0,15 + 0,10 × 534/1 426 + 0,075 × 1 589/1 426] ≈ 102,35 Md€. Taux de 0,08 à 0,40 % en cinq pas.

102,35 Md€ de tranches salariales brutes supposées × 0,004. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Le projet interpole des seuils nets, D7 à P95. Le dépassement vaut 3 386 − 2 × 1 426 = 534 € à D8 et 1 589 € à D9. Les bornes de quantiles donnent 72,9 à 131,8 Md€ au lieu d’une observation de la tranche brute. Les 17 millions d’équivalents et le SMIC annuel du calcul restent des conventions.

**Décision.** Exiger les déclarations sociales par employeur, les temps partiels et le SMIC proratisé avant d’additionner les tranches brutes. Tester le déplacement vers les primes, les heures et les autres rémunérations. Aucun recouvrement supplémentaire supposé sur la base de l’activité commune.

Sources A38, A39.

#### P2.24 · P2-06 · Baisse potentielle d’impôt sur les sociétés liée à la contribution

[Estimation ordre de grandeur] 102,4 Md€ × 0,40 % × 50 % de bénéfices imputables × −25 % d’IS, soit −0,0512 Md€. Avec 102,35 au calcul initial, la perte de 0,051175 s’arrondit à 0,0512.

0,4096 Md€ de contribution arrondie × −0,125. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le taux de 25 % surestime l’économie marginale si le bénéfice relève du taux réduit de 15 %. La déduction n’est immédiatement utilisable que chez les entreprises bénéficiaires. L’hypothèse de 50 % est un test de coût et ne donne aucun renseignement sur la solvabilité des employeurs. La provision reste entière lorsque les recettes sont suspendues.

**Décision.** Vérifier l’IS exigible après C3S, les déficits reportables et l’articulation avec le CIR. Réviser cette provision et le produit ensemble si la contribution est abandonnée.

Sources A38, A39, A42.

#### P2.25 · P2-08 · Contribution patronale de santé sur les salaires privés

[Estimation ordre de grandeur] 7,4 ÷ 1 % × 1,016 = 751,84 Md€ de salaires privés en 2026, gelés en volume. Taux final de 0,385 %, ouvert par cinquièmes.

751,84 Md€ de rémunérations privées × 0,00385. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,939400 / 0,981700 / 0,993800.

La prévision révisée du PLFSS (+1,6 %) remplace celle de mai (+1,9 %) qui donnait 754 Md€ arrondis. Le point privé exclut les autres régimes. Test normatif fondé sur les restes à quinze mois observés dans les DOM, dans les très petites entreprises métropolitaines et dans le privé métropolitain. Le centre applique à tous la décote de 1,83 % des petits employeurs, pour couvrir aussi un risque de réduction de la paie taxable. Ces retards ne mesurent ni une perte définitive ni l’élasticité de l’emploi.

**Décision.** Contrôler la déclaration sociale nominative, les détachements et les exonérations. Écarter les salaires déjà pris en compte en formalisation et vérifier le cumul des prélèvements sur le coût du travail. Aucun retour de TVA ou de cotisations induites.

Sources B01, B02, B38.

#### P2.26 · P2-08 · IS perdu par déduction de la contribution patronale

[Estimation ordre de grandeur] 2,9029 Md€ × 50 % imputés sur un bénéfice × 25 % d’IS, avec signe négatif.

2,9029 Md€ de contribution patronale brute × −0,125. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le taux normal est documenté. La fraction de 50 % est un choix de simulation entre 25 % et 75 % de la charge, faute de croisement entre entreprises bénéficiaires, déficitaires ou exonérées. La perte centrale est conservée sur les 754 Md€ d’origine malgré la révision de l’assiette et la décote de la cotisation.

**Décision.** Vérifier la déductibilité et le taux effectif sur les liasses, notamment après les mesures industrielles. Suivre les déficits reportables sans compter une seconde perte au titre du même exercice.

Sources B01, B03.

#### P2.27 · P2-08 · Taxe de solidarité additionnelle sur la santé complémentaire

[Estimation ordre de grandeur] 105 millions d’actes × 9 € = 0,945 Md€ de primes en moins, au taux de 13,27 %.

0,945 Md€ de primes retirées × −0,1327. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le transfert supposé représente 53 % du financement complémentaire des soins de généralistes en 2025. Les primes peuvent réagir tardivement ou intégrer de nouvelles garanties. La perte prévue reste comptée dès la montée en charge du panier.

**Décision.** Rapprocher les actes transférés des cotisations réellement abaissées par type de contrat. Ne pas traiter une réduction des remboursements privés comme une économie publique.

Sources B04, B05.

#### P2.28 · P2-11 · Contribution assise sur le produit brut des jeux

[Estimation ordre de grandeur] 14 Md€ de mises nettes des gains × 1 % dès 2028. Aucune taxe publicitaire nouvelle.

14 Md€ de produit brut des jeux × 0,01. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,881412 / 0,965510 / 0,993700.

Le pivot est inférieur de 0,1 Md€ au marché agréé de 2025. Test normatif de retour au niveau relatif de 2024 (13,7 ÷ 14,1) et, en stress, du recul de 11,3 % constaté sur les droits exclusifs du PMU. Le taux de collecte professionnel de 99,37 % sert de plafond. Le recul du secteur ne mesure pas une élasticité fiscale.

**Décision.** Isoler le produit taxable par jeu. Suivre les changements de taux de retour aux joueurs, les opérateurs non agréés et le transfert entre réseaux. Conserver la provision distincte sur les taxes existantes.

Sources B10, B11.

#### P2.29 · P2-11 · Droit supplémentaire sur les vins tranquilles

[Estimation ordre de grandeur] 7,1 millions d’hl × 0,96⁷ ≈ 5,3353 en 2032. Tarif pondéré de 100 € × 92 % + 50 € × 8 % = 96 €/hl. Déduire 4,19 €/hl existants.

5,335277095 millions d’hl de vins tranquilles × 0,09181. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,836907 / 0,884959 / 0,932080.

Faute de ventilation fiscale des 18 millions d’hl projetés, retenir uniquement les ventes observées en grande distribution sur onze mois, sans les annualiser. Stress de tendance prolongeant le recul de 4 % de 2025. Test normatif sur 75 cl à 4,12 € (3,9 Md€ ÷ 7,1 millions d’hl) ou 3 € en stress. La contraction q vaut l’élasticité absolue (0,63 / 0,60 / 0,34) × hausse du tarif normal par bouteille ÷ prix. Rétention de 99,37 % × [1 − q × tarif pondéré ÷ hausse pondérée], avec perte du droit ancien sur les ventes disparues.

**Décision.** Vérifier sur déclarations les vins à tarif réduit, supposés à 8 %, et la part réellement taxée en France. Contrôler stockage anticipé, substitution et achats étrangers. Ni gain de TVA ni hausse de fiscalité sur les substituts. Barème et assiette additionnelle rephasés par cinquièmes de 2028 à 2032.

Sources B12, B13, B14, B15, B11.

#### P2.30 · P2-11 · Accise sur la bière au tarif normal

[Estimation ordre de grandeur] 25 millions d’hl × 5 degrés × (9,10 − 8,24) €/hl/degré. Le tarif de 8,10 utilisé pour le manifeste est celui de 2025.

125 millions d’hl-degrés au tarif normal × 0,00086. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

L’OFDT permet un contrôle de taille de 5,4 millions d’hl d’alcool pur × 25 % × 100 ≈ 135 millions d’hl-degrés. Les 125 millions projetés supposent donc 93 % au tarif normal. Aucune ventilation ne sépare petites brasseries et bières faiblement alcoolisées. L’élasticité moyenne de −0,3 ne donne pas cette fraction.

**Décision.** Obtenir les droits liquidés par tarif et le prix payé par degré. Déduire aussi le droit de 8,24 € perdu sur tout volume disparu. Aucun crédit pour la substitution au vin ou le prémix.

Sources B12, B13, B15.

#### P2.31 · P2-11 · Abandon des amendes forfaitaires pour usage de stupéfiants

[Estimation ordre de grandeur] 200 000 actes × 500 € × 30 % de recouvrement en valeur. Perte dès 2032.

200000 forfaits annuels retirés × −0,00000015. Profil annuel de 0,0000 / 0,0000 / 0,0000 / 0,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

L’ANTAI compte 218 000 actes en 2025. La Cour mesure 34,6 % de paiements au stade forfaitaire avec l’ancien tarif. La conversion en valeur à 500 € reste incertaine, tout comme la fraction du cannabis. Le calcul conserve toute la perte centrale. Les échéances du dossier sont décalées d’un an.

**Décision.** Faire coïncider la perte et la bascule pénale. Réconcilier minorations, majorations, contestations et paiements au nouveau tarif. Les arriérés restent dans la référence.

Sources B06, B07, B08.

#### P2.32 · P2-11 · Érosion des prélèvements déjà assis sur les jeux

[Estimation ordre de grandeur] 50 M€ de produit déplacé × 40 % de prélèvements moyens perdus dès 2028.

0,05 Md€ de produit brut déplacé × −0,4. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le transfert présumé représente 0,35 % du marché 2025. Le taux composite et les reports restent à reconstruire par jeu. On conserve ce coût du manifeste sur les prélèvements antérieurs, distinct du manque à gagner sur la seule surtaxe.

**Décision.** Liquider les prélèvements de référence par canal et neutraliser les reports entre jeux agréés. Si les reports excèdent cette réserve, réviser aussi la perte sur les prélèvements anciens.

Sources B10.

#### P2.33 · P2-11 · Variation nette des droits sur le tabac

[Estimation ordre de grandeur] 12 × (1,05⁵ × 0,78 − 1) ≈ −0,054 Md€, soit −0,45 % arrondis. Le tableau sectoriel répartit cette perte nette par cinquièmes avec les droits sur les boissons.

12 Md€ de fiscalité spécifique de référence × −0,0045. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le niveau de 12 Md€ est inférieur de 0,6 Md€ au produit observé en 2025. Les 22 % de baisse supplémentaire supposée dépassent le seuil de perte de 1 − 1 ÷ 1,05⁵ ≈ 21,65 %. L’élasticité historique de −0,75 porte sur le prix. Les 17,7 % d’achats déjà hors fiscalité nationale restent dans la référence.

**Décision.** Suivre séparément droits unitaires, répercussion sur les prix et volumes déclarés aux frontières. Aucune hausse brute ajoutée et aucun crédit de TVA. Un point de perte de volume supplémentaire dégrade le solde d’environ 0,153 Md€.

Sources B16, B17.

#### P2.34 · P2-12 · TVA sur l’hébergement marchand au taux normal

[Estimation ordre de grandeur] Le dossier retient 14 Md€ × 10 points × 75 %. Test plus restreint sur 0,910 Md€ de manque à gagner de l’État ÷ 10 points, hors majoration pour la quote-part des autres administrations.

9,1 Md€ HT équivalents de ventes finales × 0,1. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,619707 / 0,849162 / 0,899750.

Le résultat de 9,1 Md€ est un équivalent prudent du coût État documenté, sans prétention de reconstruire l’assiette nationale. Il exclut tout supplément au titre des autres administrations. Test normatif à prix HT stable, le prix TTC augmente de 10 ÷ 110. Les élasticités du tourisme entrant (−2,07 / −0,80 / −0,52) approchent la réaction de toutes les nuitées. Rétention de 99,37 % × (1 − 2 × contraction), la disparition d’une vente effaçant également les 10 points antérieurs.

**Décision.** Dès 2028, contrôler la correspondance avec la dépense 730601, y compris les campings classés, les droits à déduction, les forfaits restauration et les reports vers des locations hors champ. Le coefficient de 75 % du dossier est remplacé, sans cumul. Refaire le calcul si le périmètre voté se réduit.

Sources B20, B21, B11.

#### P2.35 · P2-12 · Dégrèvement de cotisation foncière des entreprises

[Estimation ordre de grandeur] Sur les rôles de 8,381 Md€ en 2025, plafond absolu de 0,400 Md€ à partir de 2029, soit 4,773 %. Liquidation au plus égale au supplément net d’hébergement de l’année diminué des dépenses exigibles, bornée à zéro et à la CFE due.

8,381 Md€ de CFE, référence 2025 × −0,04772700155112755. Profil annuel de 0,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Liquidation conditionnelle selon les plafonds de P2.

La hausse de 4,4 % du produit en 2025 donne un repère de variation. La fraction de 4,773 % est un plafond de projet. Dans le calcul central, la masse des cotisations dues est supposée suffisante. Le dégrèvement peut être moindre sur rôles réels. L’année 2028 ne crée aucun droit à rattrapage.

**Décision.** D066. Contrôler compensation des ménages, recours et rôles avant mise en œuvre. Neutraliser les flux entre administrations. Si la recette ne couvre pas les engagements, suspendre le dégrèvement et faire voter le complément pour les droits acquis.

Sources B22, B20.

#### P2.36 · P2-13 · Supplément saisonnier de redevance sur les prélèvements agricoles

[Estimation ordre de grandeur] 15 000 ouvrages × 40 000 m³ sur la saison × 0,02 €/m³.

600 millions de m³ après adaptation × 0,00002. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

La cible représente 21 % des prélèvements agricoles annuels métropolitains de 2023. La seule variation 2022–2023 de 700 millions de m³ dépasse toute l’assiette projetée. Ni le volume estival des ouvrages retenus, ni sa réaction au prix sous plafond ne sont identifiés.

**Décision.** Exiger les mesures par ouvrage après application du même plafond dans la référence. Déduire les anciennes redevances perdues si le supplément modifie les volumes. Aucune recette sur les prélèvements déjà facturés ailleurs.

Sources B25.

#### P2.37 · P2-14 · Supplément d’IR au-delà de 5 000 € par foyer

[Estimation ordre de grandeur] 4,2 millions de foyers × (16 145 − 5 000) € × 0,3 %. Le calcul sur la moyenne minore la somme des seules différences positives.

46,809 Md€ de fractions positives d’IR net × 0,003. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,852512 / 0,913988 / 0,966885.

La cible de 52 Md€ dépasse le montant retenu sur le seul dernier dixième des foyers classés par RFR par part. Effectif et IR net 2025 arrondis par défaut et gelés comme repères 2026. Test normatif de baisse de l’impôt moyen de 9,4 / 5,1 / 1,4 % (millième, centième et dixième supérieurs en 2025) avant seuil fixe, puis de 98,69 % de collecte, repère hors prélèvement à la source. Il s’agit de volatilité et non d’élasticités estimées.

**Décision.** Recalculer les fractions après crédits, restitutions, contributions sur les hauts revenus déjà comprises et autres mesures du programme. Aucun rendement sur les heures majorées. Vérifier les reports de revenus et la liquidation sur les foyers réellement imposés.

Sources B27, B11.

#### P2.38 · P2-15 · Surtaxe sur les ventes de billets de cinéma

[Estimation ordre de grandeur] 125 millions de billets × 7,20 € HT × 1 %. Comparaison d’échelle avec 123,6 M€ ÷ 10,72 % ≈ 1,15 Md€ de base équivalente de taxe cinéma.

0,9 Md€ HT de billetterie × 0,01. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,854582 / 0,993700.

Les billets ciblés représentent 80 % des entrées observées en 2025. Les exceptions au barème de taxe cinéma limitent la conversion en base HT. Test normatif de report du recul de fréquentation de 14 % au supplément seul, avec 99,37 % de recouvrement professionnel. La borne basse suspend la mesure si l’érosion des autres prélèvements absorbe la hausse.

**Décision.** Contrôler les billets, abonnements et réductions réellement taxés. Limiter le produit aux ventes additionnellement imposées hors ressources historiques du CNC. Mesurer séparément la réaction causale des ventes et ses pertes de TVA et de taxe cinéma avant engagement.

Sources B30, B31, B37, B11.

#### P2.39 · P2-15 · Contribution sur la vidéo payante

[Estimation ordre de grandeur] 22 millions d’équivalents annuels × 110 € HT × 1 %.

2,42 Md€ HT de vidéo payante supposés éligibles × 0,01. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Doubler le chiffre d’affaires semestriel de l’abonnement donnerait 2,777 Md€, avant correction des offres groupées et du champ fiscal. Les 213,4 M€ de taxe vidéo de 2025 comprennent d’autres services. Aucune des deux séries ne valide les 2,42 Md€ HT de recettes françaises éligibles.

**Décision.** Isoler les ventes payantes des recettes publicitaires et des abonnements multiactivités, établir les exclusions européennes et déduire les pertes sur l’ancienne taxe en cas de résiliation. Aucun transfert automatique d’une taxe du CNC.

Sources B31, B32.

#### P2.40 · P2-17 · Taxe employeur perdue sur les admissions évitées

[Estimation ordre de grandeur] 1 000 contrats d’au moins douze mois × 2 000 € mensuels × 55 %.

1000 contrats taxables évités × −0,0000011. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Les 1 000 admissions représentent environ 2 % des 50 848 premiers titres économiques de 2025. Le périmètre des contrats taxables après exceptions est plus étroit. Aucune économie de prestations n’est créditée.

**Décision.** Vérifier la durée des contrats, le plafond et les exonérations, ainsi que les reports sur d’autres filières. Ne conserver que les contrats effectivement supprimés lors du rapprochement.

Sources B34, B36.

#### P2.41 · P2-17 · Taxe individuelle perdue sur les admissions évitées

[Estimation ordre de grandeur] Les mêmes 1 000 admissions × 300 € de taxe individuelle.

1000 premières délivrances supprimées × −0,0000003. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le paiement du titulaire s’ajoute à celui de l’employeur. Le scénario suppose le tarif de droit commun à chaque première délivrance, avec une perte conservée en totalité.

**Décision.** Rapprocher le titre et la première admission taxable. Déduire les exceptions et le cas échéant les substitutions lors de la révision. Le timbre reste en sensibilité. Sa perte sur 1 000 titres ajouterait 0,05 M€ au coût.

Sources B34, B35.

### Contrôles de liquidation de P2

#### D003 · Recettes disponibles pour la baisse électrique

**[Estimation ordre de grandeur]** Md€ 2026. La dernière colonne teste six milliards de litres, les autres huit. Un besoin primaire négatif est une ressource réservée au portage.

| Année | Fret net | Gestion et pilote | Pertes antérieures | Encours | Portage réservé | Baisse liquidable | Besoin primaire | Manque avec portage | Manque à 6 Md L |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 0,088290 | 0,084000 | 0,055377 | 0,125883 | 0,007301 | 0,000000 | 0,051087 | 0,058388 | 0,080461 |
| 2029 | 0,176580 | 0,072000 | 0,110754 | 0,251766 | 0,014602 | 0,000000 | 0,006174 | 0,020776 | 0,064921 |
| 2030 | 0,264870 | 0,072000 | 0,166131 | 0,377649 | 0,021904 | 0,004835 | −0,021904 | 0,000000 | 0,061382 |
| 2031 | 0,353160 | 0,072000 | 0,221508 | 0,503532 | 0,029205 | 0,030447 | −0,029205 | 0,000000 | 0,057843 |
| 2032 | 0,353160 | 0,072000 | 0,221508 | 0,503532 | 0,029205 | 0,030447 | −0,029205 | 0,000000 | 0,057843 |

Le stock de clôture est le quart des droits. La variation de volume est en Md€ 2026. La dernière colonne donne le montant additionnel à emprunter aux prix de l’année. L’avance n’est ni une prestation supplémentaire ni une charge d’intérêts.

| Année | Encours, Md€ 2026 | Variation de volume | Indice des prix | Encours, Md€ courants | Flux, Md€ courants |
|---|---:|---:|---:|---:|---:|
| 2028 | 0,125883 | 0,125883 | 1,041420 | 0,131097 | 0,131097 |
| 2029 | 0,251766 | 0,125883 | 1,062248 | 0,267438 | 0,136341 |
| 2030 | 0,377649 | 0,125883 | 1,083493 | 0,409180 | 0,141742 |
| 2031 | 0,503532 | 0,125883 | 1,105163 | 0,556485 | 0,147305 |
| 2032 | 0,503532 | 0,000000 | 1,127267 | 0,567615 | 0,011130 |

#### D034 · Moyens nationaux et capacité de reconversion

**[Estimation ordre de grandeur]** Md€ 2026. Les trois derniers plafonds sont en entrées, sans arriéré. Le contrôle déduit les engagements antérieurs avant de calculer les places.

| Année | Amorçage | Crédits de parcours | Perte d’IS réservée | Besoin du budget général | 4 220 € | 4 600 € | 6 720 € |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 0,02000 | 0,06752 | 0,01024 | 0,09776 | 16 000 | 14 678 | 10 047 |
| 2029 | 0,00000 | 0,13504 | 0,02048 | 0,15552 | 32 000 | 29 356 | 20 095 |
| 2030 | 0,00000 | 0,20256 | 0,03072 | 0,23328 | 48 000 | 44 034 | 30 142 |
| 2031 | 0,00000 | 0,27008 | 0,04096 | 0,31104 | 64 000 | 58 713 | 40 190 |
| 2032 | 0,00000 | 0,33760 | 0,05120 | 0,38880 | 80 000 | 73 391 | 50 238 |

#### D066 · Droit à dégrèvement de CFE

**[Estimation ordre de grandeur]** Md€ 2026. Pour chaque base de TVA, le dégrèvement liquidable est indiqué en positif. Le solde retranche cet allègement et les dépenses de compensation et de mise en œuvre.

| Année | Dépenses | TVA basse | CFE | Solde | TVA centrale | CFE | Solde | TVA haute | CFE | Solde |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 0,700 | 0,563934 | 0,000000 | −0,136066 | 0,772737 | 0,000000 | 0,072737 | 0,818773 | 0,000000 | 0,118773 |
| 2029 | 0,650 | 0,563934 | 0,000000 | −0,086066 | 0,772737 | 0,122737 | 0,000000 | 0,818773 | 0,168773 | 0,000000 |
| 2030 | 0,650 | 0,563934 | 0,000000 | −0,086066 | 0,772737 | 0,122737 | 0,000000 | 0,818773 | 0,168773 | 0,000000 |
| 2031 | 0,650 | 0,563934 | 0,000000 | −0,086066 | 0,772737 | 0,122737 | 0,000000 | 0,818773 | 0,168773 | 0,000000 |
| 2032 | 0,650 | 0,563934 | 0,000000 | −0,086066 | 0,772737 | 0,122737 | 0,000000 | 0,818773 | 0,168773 | 0,000000 |

### Conditions par échéance

#### critique_an1 · 8

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D003 | Déployer les systèmes DGFiP/CAF, financer l’avance et publier chaque année le recalcul de l’accise électrique selon les recettes effectivement réalisées. | Avant perception, DGFiP et caisses simulent le prix de référence puis le versement, les paiements rejetés et les recours. Ouvrir la ligne de trésorerie et déterminer la baisse électrique maximale après coûts de gestion et intérêts. | Différer le relèvement et la distribution qui lui est associée. Suspendre la réduction électrique non couverte et conserver le recours des ménages. |
| D009 | Assurer le financement de la perte de recettes liée à la C3S et intégrer la compensation CNAV, les économies de CIR et le déficit additionnel quinquennal. | Avant chaque tranche, Budget et Sécurité sociale vérifient le rendement perdu, le vote de la compensation et les encaissements nets du CIR de groupe et des exonérations salariales. Documenter séparément le pic de crédit de 2031. | Décaler la tranche de suppression si le financement de la CNAV ou la couverture du solde total fait défaut. Conserver les engagements antérieurs. |
| D010 | Contrôler la conformité aux conditions du RGEC 2026/2814 et sécuriser les aides non exemptées avant leur entrée en vigueur. | Avant de créer un droit, Industrie et Budget instruisent l’éligibilité des PME, l’assiette admissible, le cumul, les intensités et le régime transitoire. Obtenir la décision requise pour tout dispositif non exempté. | Suspendre les nouvelles créances de crédit robotisation et retrancher les investissements induits correspondants. |
| D024 | Créer les bases légales des prélèvements, financer le déficit initial de déploiement et intégrer les microsimulations fiscales sans double compte. | Avant déploiement, Parlement et collectivités habilitées adoptent les bases, financent le démarrage et rapprochent les simulations de trafic, de compensation et de fiscalité des carburants. | Différer la perception et le déploiement non financé. Exclure des ressources générales les recettes locales affectées. |
| D034 | Obtenir une microsimulation DSN non publique de l'assiette brute admissible, évaluer l'interaction avec les exonérations générales et intégrer l'incidence indirecte sur l'IS avant le vote. | L’Urssaf et la DGFiP apparient déclarations, employeurs et exonérations. Vérifier la base marginale de 96,46 Md€ requise pour l’équilibre, l’incidence sur l’IS et les droits concurrents avec la santé. | Limiter les nouvelles admissions aux moyens disponibles, sans retrancher une seconde fois la perte d’IS déjà inscrite. |
| D044 | Microsimulation de la contribution patronale, des allègements généraux et de la perte de taxe de solidarité additionnelle associée aux garanties reprises. | Sécurité sociale et DGFiP vérifient primes, taxe de solidarité additionnelle, assiette de cotisation et incidences sur l’impôt sur les sociétés avant remplacement du payeur. Réserver le surcoût des cas psychiatriques lourds. | Maintenir les prises en charge existantes. Reporter le transfert et retrancher toutes les recettes qui supposent son entrée en vigueur. |
| D062 | Vote des droits et financement des premières annuités. | Avant extension, Budget et Santé font voter les tarifs au volume fini, les autres prélèvements et l’avance de trésorerie. Mesurer les pertes de droits et d’amendes, les reports de consommation et le produit effectivement encaissé. | Préserver les soins engagés, retrancher les produits indisponibles et différer l’extension jusqu’à l’ouverture des crédits de remplacement. |
| D066 | Disposer d'un système opérationnel d'identification, de paiement et de recours permettant la compensation effective des ménages avant la hausse de TVA. | Avant hausse de TVA, DGFiP et opérateur payeur testent sur dossiers réels autorisés l'éligibilité, le versement, le recours assisté et le rattrapage des échecs. | Reporter la hausse de TVA et le dégrèvement de CFE dépendant de son produit. |

#### structurelle_an2_3 · 15

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D019 | Négocier des accords intergouvernementaux opposables comportant accès en crise, responsabilité de chaque partenaire, mécanisme d'arbitrage et clause de sortie chiffrée. | Avant remplacement d'une fonction nationale, les gouvernements concernés ratifient ou approuvent un accord opposable précisant accès en crise, responsabilité, arbitrage et coût de sortie. | Maintenir la fonction nationale et retirer son économie de substitution ainsi que l'achat commun qui en dépend. |
| D020 | Autoriser la majoration à pleine charge de 0,8 % de l'IR positif et programmer l'extinction automatique de la surtaxe temporaire de 0,2 % fin 2031. | Avant engagement partagé, DGFiP et Parlement valident le rendement, votent la majoration permanente de 0,8 % et l'extinction de la tranche de 0,2 % fin 2031. | Différer l'engagement commun et retirer le produit temporaire après son échéance dans tous les scénarios. |
| D027 | Auditer séparément la valeur du sol et le calendrier des valeurs locatives. Couvrir les reports et assurer la péréquation avant substitution. | La DGFiP teste les terrains comparables, l’articulation avec les valeurs locatives, les reports et la péréquation. La collectivité vote les taux après simulation par quartier et par ménage. | Conserver la base antérieure et reporter la substitution dans les communes où la mesure et le traitement des recours ne sont pas opérationnels. |
| D028 | Limitation législative encadrée du veto communal sur le PLU dans les pôles d'upzoning. | Avant d'annoncer les droits à bâtir, le Parlement fixe les gares éligibles, les limites du veto communal, le signataire et les recours. Les collectivités transcrivent ce partage dans leurs plans. | Retirer de la prévision d'offre les logements supposant un droit nouveau et conserver les opérations déjà autorisables. |
| D042 | Disposer d'une plateforme d'affectation auditable, sécurisée et conforme au RGPD, prévoyant une intervention humaine effective et des possibilités de recours. | Assurer un accueil physique, une décision humaine motivée et une procédure de recours. Avant extension, publier l’indice de ségrégation par bassin et les capacités, avec et sans participation du privé. | Suspendre l’extension si les données manquent ou si l’indice de dissimilarité atteint la référence augmentée de 0,02 deux rentrées consécutives. Préserver les affectations acquises. |
| D045 | Vérifier dans chaque bassin le recrutement net de 11 373 ETP de répit au centre et des personnels de soins, sans dégrader les services voisins. | Avant extension, Santé, Travail et les départements vérifient les recrutements nets, les temps de trajet et les remplacements pour chaque bassin. Au centre, produire l’équivalent de 11 373 temps pleins pour le répit seul et préserver les autres soins. | Suspendre les admissions nouvelles à hauteur des heures non pourvues. Conserver les prestations engagées et réviser simultanément la dépense et le prélèvement. |
| D060 | Disponibilité médicale avant bascule nationale, supervision des IPA et contrôle des THA. | Avant la bascule nationale, les ARS attestent files, créneaux, effectifs réellement pourvus et délais inférieurs à 21 jours par bassin. À 309 800 signalements × 2,5 h, réserver au moins 646 ETP de production à 1 200 h, plus 20 de coordination. La borne à 600 exige un flux réduit ou des renforts. | Si un bassin reste en dehors des délais ou si 774 500 heures ne sont pas couvertes au flux central, suspendre la bascule nationale. Maintenir les soins et redéployer des professionnels qualifiés avant une nouvelle mesure. |
| D061 | Place de logement livrée et accompagnée avant la bascule. | Avant la bascule sanitaire, préfets et opérateurs vérifient les clés remises, le financement de l’accompagnement et l’absence de doublon avec Logement d’abord. Une simple autorisation de construire ne suffit pas. | Différer la bascule dans les bassins insuffisamment équipés. Retirer les places seulement promises et toute dépense déjà imputée à un autre programme. |
| D072 | Disposer de bilans hydrologiques saisonniers fiables, de scénarios climatiques et de méthodes communes d'évaluation des restitutions et consommations nettes. | Avant fixation du plafond, agences de l'eau et services climat valident les bilans saisonniers, scénarios secs et conventions de calcul des restitutions avec les usagers. | Reporter les contrats dépendant du plafond incertain et poursuivre les observations sans créditer de volumes économisés. |
| D073 | Garantir l'articulation des paiements avec la PAC, le droit de l'eau et les régimes d'aide applicables après 2029. | Avant contrat de cinq ans, Agriculture et agences établissent la référence réglementaire, les aides PAC déjà perçues, l'additionnalité et le fondement valable pour l'engagement. | Suspendre les contrats insuffisamment qualifiés et déduire les prestations déjà rémunérées. |
| D074 | Sécuriser légalement le supplément hydrique et financer le solde annuel ainsi que les engagements contractuels résiduels après 2032. | Avant signature, Parlement et agences valident l'assiette nette, le partage avec la fiscalité de l'eau et un échéancier incluant les 0,900 Md€ résiduels indiqués pour les cinq cohortes centrales. | Arrêter les nouvelles signatures au plafond financé et réserver les crédits nécessaires aux contrats déjà conclus. |
| D081 | Réaliser la microsimulation de la contribution sur l'IR, définir légalement l'assiette et intégrer une seule fois les recettes nouvelles dans la trajectoire fiscale consolidée. | Avant engagement informatique, DGFiP établit base, interactions et rendement. Le Parlement vote la recette et Budget l'impute une seule fois dans le compte consolidé. | Retirer la recette et phaser les modernisations selon les crédits de droit commun ouverts. |
| D085 | Reconstituer les ventes finales effectivement taxables hors taxes, décomposer les offres vidéo groupées et distinguer le nouveau point de taxe des recettes déjà prévues dans le tendanciel. | Avant vote des aides, DGFiP et organismes de collecte rapprochent ventes finales hors taxes, parts des bouquets et produit déjà prévu, puis isolent le point additionnel. | Retirer les ventes non ventilables du rendement prudent et limiter les engagements par œuvre. |
| D086 | Sécuriser la contribution audiovisuelle transfrontalière et son affectation, les nouveaux régimes d'aides d'État et les accords de circulation des œuvres. | Avant prélèvement et subvention, Culture et affaires européennes établissent territorialité et affectation licites, décisions d'aide et accords de diffusion par territoire. | Suspendre le volet transfrontière non sécurisé et limiter aides et diffusion aux ressources et droits acquis. |
| D092 | Définir une trajectoire financière commune, organiser le chiffrage des engagements et inscrire les dépenses de continuité dans un dispositif budgétaire constitutionnellement autorisé. | Avant application du nouveau régime, Gouvernement et Parlement établissent trajectoire commune, chiffrage contradictoire et base constitutionnelle des dépenses de continuité. | Suspendre le nouveau mécanisme provisoire et différer les engagements facultatifs dépourvus d'autorisation financière. |

#### accompagnement · 2

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D080 | Organiser les responsabilités entre administrations, opérateurs sociaux et collectivités, rendre les détenteurs de données sources responsables de leur correction et assurer une répartition claire des crédits et agents supplémentaires. | Avant mise en service, administrations sources, caisses et collectivités signent pour chaque démarche les délais de correction, le responsable usager, les crédits et les postes. | Reporter la chaîne sans responsable de correction et conserver une voie de dépôt et de traitement assistée. |
| D097 | Disposer de capacités juridictionnelles et de conseil suffisantes pour garantir des recours effectifs et traiter les dossiers complexes. | Avant application du contingent, Justice, juridictions compétentes et opérateurs d'accès au droit vérifient délais, permanences de conseil et charge additionnelle des dossiers complexes. | Différer la montée en charge administrative et financer les recours sur les décisions déjà prises. |

## P3 · Le travail et les services à l'échelle du bassin de vie

La solidarité nationale porte le financement des bassins. Les actifs et les acheteurs nationaux acquittent la contribution même si leur territoire ne reçoit aucun pôle. Les concours internes sont neutralisés.

### Barèmes à voter

| Points | 2028 | 2029 | 2030 | 2031 | 2032 |
|---|---:|---:|---:|---:|---:|
| CSG d’activité supplémentaire | 1 | 1,75 | 2,25 | 2,75 | 3,25 |
| Hausse cumulée du taux normal de TVA | 0,75 | 1,5 | 2 | 2,5 | 3 |
| Minoration annuelle de la revalorisation des pensions | 0,6 | 0,6 | 0,6 | 0,6 | 0,6 |

### Passage aux flux civils

F, I et T désignent les montants primaires en 2032 avant économies, sans les intérêts comptés au niveau national. Les cinq colonnes datées donnent leur somme pour chaque exercice. Le dividende P2 est ensuite ajouté pour le montant collecté. La colonne précédente des dépenses brutes à cinq ans reste la référence pour comparer les dossiers.

| Choix | F 2032 | I 2032 | T 2032 | 2028 | 2029 | 2030 | 2031 | 2032 | Hypothèse civile |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P3-01 | 0,075 | 0 | 0,2 | 0,09500 | 0,16000 | 0,21500 | 0,26000 | 0,27500 | Aides à 80 / 130 / 170 / 200 / 200 sites à 1 M€ l’unité. Instruction sur cinq tranches. |
| P3-02 | 0,8405 | 5,1875 | 0 | 1,30450 | 3,57800 | 4,89225 | 5,37000 | 6,02800 | Travaux 3,80 sur 25 / 75 / 100 / 100 / 100 %. Entretien 2 % des tranches livrées. 0,4725 de formation sur 7 / 14 / 17,5 / 28 / 35 milliers de places. Friches et R&D sur cinq tranches, 0,2275 d’ateliers en 2032. |
| P3-03 | 0,1625 | 0,0375 | 0,025 | 0,07875 | 0,11250 | 0,16875 | 0,22500 | 0,22500 | 10 % préparatoires différés et 25 % de socle en 2028, puis 50 / 75 / 100 / 100 %. Aucune recette reportée de 2027. |
| P3-04 | 0,975 | 0,12 | 0,16 | 0,27500 | 0,53000 | 0,78500 | 1,02000 | 1,25500 | Service de mobilité par bassin, cumul 3,865. Ventilation intermédiaire au prorata F/I/T de l’annuité. |
| P3-05 | 0,14 | 0,825 | 0,4 | 0,27300 | 0,54600 | 0,81900 | 1,09200 | 1,36500 | 0,126 de Jeanbrun sorti des transferts et suivi avec les pertes de recettes. Conserver les deux enveloppes de friches sous rapprochement des factures. |
| P3-06 | 0,003 | 0 | 0,0012 | 0,00684 | 0,00168 | 0,00252 | 0,00336 | 0,00420 | Cinq tranches et amorçage de 0,006 imputé en 2028. |
| P3-07 | 0,5744 | 0,1 | 0 | 0,26426 | 0,39764 | 0,66440 | 0,66940 | 0,67440 | Crédits de préparation de 10 % regroupés avec la tranche de 30 %, puis 60 / 100 / 100 / 100 %. Entretien sur le stock d’ouverture de 0,1 / 0,4 / 1 / 2 / 3 tranches. |
| P3-08 | 1,44 | 0,6 | 0 | 0,40560 | 0,81240 | 1,22040 | 1,62960 | 2,04000 | F hors entretien à 1,425 et I par cinquièmes. Entretien à 80 k€ par unité-année sur 7,5 / 30 / 67,5 / 120 / 187,5 unités. |
| P3-09 | 0,078 | 0 | 0,006 | 0,01680 | 0,03360 | 0,05040 | 0,06720 | 0,08400 | Cinquièmes du centre F/I/T. Aucun rendement de productivité ajouté. |
| P3-10 | 0,096 | 0,02 | 0,01 | 0,02470 | 0,04990 | 0,07510 | 0,10030 | 0,12600 | Cinq tranches de proximité avec correction d’entretien de −0,002 au cumul avant stabilisation des sites. |
| P3-11 | 0,45 | 0,06 | 0 | 0,40200 | 0,50400 | 0,50600 | 0,50800 | 0,51000 | F et I par annuité du thème 11 décalée d’un an, I par cinquièmes et F par différence. Fonds viticole aux dates civiles, sans reprise de la tranche 2027 et sans prorogation en 2032. |
| P3-12 | 0,1 | 0,05 | 0 | 0,18000 | 0,15000 | 0,15000 | 0,15000 | 0,15000 | Coûts bruts dès 2028 et préparation différée de 0,030. Achats et extinctions retranchés au seul niveau prouvé. |
| P3-13 | 0,8 | 0,1 | 0 | 0,19000 | 0,36000 | 0,54000 | 0,72000 | 0,90000 | Cinq tranches, préparation différée de 0,010 en sus du fonctionnement. |
| P3-14 | 0,12 | 0,012 | 0,175 | 0,07600 | 0,13000 | 0,18900 | 0,24800 | 0,30700 | Douze équipements par an et cinq tranches de conseil et de bons. Préparation de 0,005. |
| P3-15 | 0,02 | 0,02 | 0,015 | 0,01200 | 0,02200 | 0,03300 | 0,04400 | 0,05500 | Préparation de 0,001 différée et cinq tranches de dépenses. |
| P3-16 | 0,068 | 0,04 | 0 | 0,01980 | 0,03840 | 0,06150 | 0,08850 | 0,10800 | 20 / 60 / 100 / 150 / 200 bassins actifs. Préparation des cohortes à 0,15 M€ par entrant, y compris 0,003 reporté de 2027. |
| P3-17 | 0,009 | 0,02 | 0,0025 | 0,00830 | 0,01260 | 0,01890 | 0,02520 | 0,03150 | Cinq tranches et préparation de 0,002 différée. |
| P3-18 | 0,02 | 0,01 | 0,2 | 0,04400 | 0,09300 | 0,13700 | 0,18600 | 0,23000 | Conventions actives 2 / 4 / 6 / 8 / 10. Versements à l’étranger sans impulsion intérieure. Équipements à compter de 2029. |

### Rendements et pertes par année

Chaque profil donne le rendement net direct 2028 à 2032, avant retour global de l’activité. Une perte reste négative. Une économie positive se retranche des dépenses une seule fois. Pour la TVA, le statique est déjà net des achats publics. Pour chaque sélection, la référence est le concours au compte des recettes après reclassements, ou l’économie déjà incluse dans la dépense. Les rendements nuls sont maintenus pour rendre les retraits visibles. Pour les deux dégrèvements conditionnels de P2, les bornes individuelles sont ordonnées par effet sur les recettes. Le compte agrégé recalcule chaque perte avec la recette correspondante de son état, sans sommer des extrêmes indépendants.

| Ligne | Nature | Référence | Statique 2032 | Net bas 2032 | Net central 2032 | Net haut 2032 | Net central par exercice |
|---|---:|---:|---:|---:|---:|---:|---:|
| P3.01 · Contribution sur les revenus d’activité | Recette | hors secteur | 39,699027 | 27,591228 | 34,926888 | 39,110943 | 10,80536 / 18,87561 / 24,23940 / 29,58988 / 34,92689 |
| P3.02 · TVA au taux normal | Recette | hors secteur | 22,882500 | 20,594250 | 21,051900 | 21,509550 | 5,26298 / 10,52595 / 14,03460 / 17,54325 / 21,05190 |
| P3.03 · Revalorisation des pensions de base | Moindre dépense | hors secteur | 8,700000 | 4,263000 | 5,568000 | 7,047000 | 1,15200 / 2,30400 / 3,45600 / 4,54400 / 5,56800 |
| P3.04 · Accise au tarif normal sur le gaz | Recette | 0,306 | 0,308000 | 0,245523 | 0,288288 | 0,296736 | 0,28829 / 0,28829 / 0,28829 / 0,28829 / 0,28829 |
| P3.05 · C002 · Prise en charge des nouveaux contrats de niveau 7 | Moindre dépense | 0,2 | 0,200000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P3.06 · Loyers des parcelles industrielles | Recette | 0,1 | 0,100000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P3.07 · Majoration d’IR pour la défense | Recette | 0,225 | 0,226185 | 0,214048 | 0,218477 | 0,224805 | 0,05462 / 0,10924 / 0,16386 / 0,21848 / 0,21848 |
| P3.08 · TVA des travaux d’embellissement | Recette | 1 | 1,000000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P3.09 · Érosion de TVA et de prélèvements sur les travaux | Moindre recette | −0,2 | −0,200000 | −0,200000 | −0,200000 | −0,200000 | −0,20000 / −0,20000 / −0,20000 / −0,20000 / −0,20000 |
| P3.10 · C015 · Prolongation de l’amortissement Jeanbrun | Moindre recette | −0,126 | −0,126000 | −0,126000 | −0,126000 | −0,126000 | 0,00000 / −0,04200 / −0,08400 / −0,12600 / −0,12600 |
| P3.11 · Contribution patronale de santé sur les salaires privés | Recette | 2,3374 | 2,330704 | 2,189463 | 2,288052 | 2,316254 | 0,45761 / 0,91522 / 1,37283 / 1,83044 / 2,28805 |
| P3.12 · IS perdu par déduction de la contribution patronale | Moindre recette | −0,292175 | −0,292175 | −0,292175 | −0,292175 | −0,292175 | −0,05844 / −0,11687 / −0,17531 / −0,23374 / −0,29218 |
| P3.13 · Contribution assise sur le produit brut des jeux | Recette | 0,07 | 0,070000 | 0,061699 | 0,067586 | 0,069559 | 0,06759 / 0,06759 / 0,06759 / 0,06759 / 0,06759 |
| P3.14 · Droit supplémentaire sur les vins tranquilles | Recette | 0,728 | 0,233738 | 0,213905 | 0,219532 | 0,225050 | 0,04391 / 0,08781 / 0,13172 / 0,17563 / 0,21953 |
| P3.15 · Accise sur la bière au tarif normal | Recette | 0,052 | 0,045000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P3.16 · Abandon des amendes forfaitaires pour usage de cannabis | Moindre recette | −0,024 | −0,024000 | −0,024000 | −0,024000 | −0,024000 | 0,00000 / 0,00000 / −0,02400 / −0,02400 / −0,02400 |
| P3.17 · Érosion des prélèvements déjà assis sur les jeux | Moindre recette | −0,01 | −0,010000 | −0,010000 | −0,010000 | −0,010000 | −0,01000 / −0,01000 / −0,01000 / −0,01000 / −0,01000 |
| P3.18 · Achats renouvelés à moindre coût | Moindre dépense | 0,09 | 0,090000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P3.19 · Non-renouvellement de conventions externes | Moindre dépense | 0,1 | 0,100000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P3.20 · Ventes de repas du service territorial | Recette | 0,2 | 0,200000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P3.21 · Contribution sur les revenus fiscaux de référence élevés | Recette | 0,15 | 0,078191 | 0,044353 | 0,061960 | 0,077166 | 0,00000 / 0,06196 / 0,06196 / 0,06196 / 0,06196 |
| P3.22 · Contribution locale sur les nuitées | Recette | 0,045 | 0,048000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |

### Hypothèses et preuve requise avant vote

Pour les lignes sectorielles, assiette × coefficient donne le statique à pleine charge en Md€ 2026. Appliquer le profil de chaque année puis la part conservée. Les coefficients intègrent les conversions d’unités. Les hypothèses de calcul sont des tests, y compris lorsqu’une étude publique en fournit le point de départ.

#### P3.01 · P3-CSG · Contribution sur les revenus d’activité

Point de CSG d’activité 2025 × déflateur 2026 × points votés. Supplément non déductible, hors pensions et capital.

L’assiette déclarée réagit à la baisse du revenu marginal conservé. On déduit aussi la perte sur les prélèvements antérieurs. La réponse de l’IR n’est qu’un repère.

**Décision.** PLFSS et coordination en loi de finances. Contrôle Urssaf des exonérations, du recouvrement et du cumul avec les contributions des employeurs.

Sources N02, N08, N17, N25.

#### P3.02 · P3-TVA · TVA au taux normal

Point 2025 net des achats publics × déflateur 2026 × hausse du taux normal. Les nouvelles bases de l’hébergement et des travaux ne rapportent ici aucun point additionnel.

Le gain consolidé retranche l’indexation des revenus et prestations après retour de cotisations. La contraction générale de la consommation passe ensuite par le PIB.

**Décision.** Loi de finances. Contrôler prix, mix de produits, dépenses publiques et droits indexés. Pas de hausse des taux réduits dans cette ligne.

Sources N07, N04, N22, S13.

#### P3.03 · P3-RET · Revalorisation des pensions de base

Branche vieillesse des régimes obligatoires de base. 3 Md€ par point l’année d’entrée, puis érosion par remplacement des cohortes. Hors complémentaires.

Dérogation comparable à celle de 2019. Le coût d’une protection des petites pensions et la perte d’IR et de contributions diminuent l’économie brute.

**Décision.** PLFSS et crédits des pensions de l’État. Garantie de non-baisse nominale, droits liquidés et complément compensateur à microsimuler avant chaque vote.

Sources N03, N18, N20, N21, N24, N25, N26.

#### P3.04 · P3-01 · Accise au tarif normal sur le gaz

[Estimation ordre de grandeur] 154 TWh × 2 €/MWh ÷ 1 000. Test normatif net de la perte sur la taxe existante, fraction = 1 − élasticité en valeur absolue × (2 + 3 457,4/212,3) / 100.

154 TWh PCS × 0,002. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,797153 / 0,936001 / 0,963429.

Les 154 TWh supposent 102 résidentiels, 42 tertiaires et 10 industriels, 27,5 % sous les déclarations normales 2025. Les exonérations, taux réduits et centrales sont déjà exclus. Prix de travail de 100 €/MWh hors TVA, entre les repères sectoriels. Tests de −0,60, −0,35 et −0,20 issus de la littérature sur les ménages, extrapolation fragile aux professionnels. En bas seulement, répéter le repli 2024–2025 pendant sept ans, soit 212,3 × (212,3/225,8)⁷ TWh au lieu de 154.

**Décision.** Vote en 2028 au taux plein. Contrôler les nouvelles exemptions et les changements de combustible. Ne pas ajouter de TVA induite ni de produit sur les centrales.

Sources A01, A03, A04.

#### P3.05 · P3-02 · C002 · Prise en charge des nouveaux contrats de niveau 7

[Estimation ordre de grandeur] 80 000 nouveaux contrats × 2 500 € par contrat dès 2028, une fois par entrée.

80000 nouveaux contrats × 0,0000025. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

La DARES donne environ 889 400 × 21 % = 186 774 entrées de niveaux 7 et 8 réunis. En retenir 80 000 nécessite 42,8 % de cet ensemble. Les 2 500 € représentent 26,5 % du coût de revient moyen du niveau 7. Le coût pédagogique ne donne pas la subvention marginale encore supprimable.

**Décision.** Isoler le tertiaire hors tension et les barèmes publics après les baisses déjà acquises et la contribution des employeurs. Vérifier les renouvellements et ruptures, puis exclure tout cumul avec les réformes éducatives et les ajustements nationaux.

Sources A18, A19.

#### P3.06 · P3-02 · Loyers des parcelles industrielles

[Estimation ordre de grandeur] 500 hectares × 10 000 m² × 20 €/m² par an. Profil de test cumulé sur les quatre tranches équivalentes de travaux, soit 0,25, 1, 2, 3 et 4.

5 millions de m² loués supplémentaires × 0,02. Profil annuel de 0,0625 / 0,2500 / 0,5000 / 0,7500 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Le recensement de plus de 6 000 ha disponibles ne prouve ni maîtrise publique des 500 ha ni loyer net de 20 €/m². Le prix, les délais de desserte et les relocations de sites existants peuvent déplacer la recette entre collectivités.

**Décision.** Exiger des baux privés signés, des parcelles équipées et des loyers antérieurs déduits. Neutraliser les baux internes et les friches partagées avec le logement. Les travaux achevés ne valent pas occupation.

Sources A20.

#### P3.07 · P3-03 · Majoration d’IR pour la défense

[Estimation ordre de grandeur] 90,474 Md€ × 0,25 % de l’impôt initial après réductions et crédits, avant acomptes. Le dossier anticipait 90 Md€ après comportements. Taux de 2028 à 2032 à 25, 50, 75, 100 puis 100 % du plein taux.

90,474 Md€ de cotisation initiale × 0,0025. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,946341 / 0,965921 / 0,993900.

Les 92,6 Md€ nets moins 1,4 de CEHR et 0,6 de CDHR donnent un plancher comptable de 90,6. Aucun ajout pour les crédits des non-imposés. Retirer par prudence les 0,126 Md€ de Jeanbrun dès le premier exercice du test de base, en majorant ainsi la perte d’assiette des trois premières années.

**Décision.** Test normatif de recouvrement hors PAS à 98,55 %, avec un ou deux chocs de 1,8/90,6 inspirés du recul hors barème de 2025. En haut seulement, tester 99,39 % observés en PAS sans choc. Recalcul par foyer avant vote, sans majoration de majoration ni retour de TVA.

Sources A22, A23, A32.

#### P3.08 · P3-05 · TVA des travaux d’embellissement

[Estimation ordre de grandeur] 2,5 millions de factures × 4 000 € hors taxe × (20 % − 10 %). La perte sur d’autres prélèvements est ventilée séparément.

10 Md€ de travaux hors taxe × 0,1. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

La mesure 730502 coûte à l’État 2,25 Md€ en 2025 après transferts. Elle englobe des travaux exclus du projet. Diviser ce coût par dix points ne donne ni la base APU ni la part des seuls embellissements. La réduction du champ exclut les copropriétés fragiles, le handicap et les travaux déjà à 5,5 %.

**Décision.** Exiger les factures détaillées et les surfaces concernées. Déduire les annulations et requalifications. La base déplacée depuis le taux réduit ne peut aussi figurer dans l’assiette commune de TVA à taux normal.

Sources A31.

#### P3.09 · P3-05 · Érosion de TVA et de prélèvements sur les travaux

[Estimation ordre de grandeur] 10 Md€ × −[5 % × 20 % + 4 % × (20 % − 5,5 %) + 5 % × 8,4 %] = −0,200 Md€, dont 0,100 de TVA dissimulée, 0,058 de requalification et 0,042 de cotisations et bénéfices.

10 Md€ de travaux hors taxe × −0,02. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Les fractions de travail dissimulé et de reclassement abusif sont celles du scénario, sans estimation causale. Le risque du projet reste provisionné en totalité lorsque l’assiette de la recette n’est pas validée. Les 5 % de factures cachées affectent deux impôts distincts.

**Décision.** Recalculer conjointement perte et rendement en cas de retrait de la mesure. Déduire les factures mixtes sans superposer dissimulation et requalification. Ne pas ajouter la même perte à la réforme de TVA générale.

Sources A31.

#### P3.10 · P3-05 · C015 · Prolongation de l’amortissement Jeanbrun

[Estimation ordre de grandeur] Trois cohortes de 30 000 logements × 200 000 € × 80 % de bâti × 3,5 % × 25 % d’impôt économisé. Les droits de 2029, 2030 et 2031 persistent en 2032.

90000 logements en années pleines × −0,0000014. Profil annuel de 0,0000 / 0,3333 / 0,6667 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Les acquisitions à droit existant s’arrêtent fin 2028. Le prix, le volume, la fraction effectivement imputable et le taux de 25 % sont des tests de coût. Un engagement de neuf ans laisse subsister des droits après fermeture des entrées.

**Décision.** Imputer sur le revenu foncier avant la surtaxe de défense et distinguer l’année de droit de la régularisation en trésorerie. Exclure les cohortes acquises avant 2029 et les transferts de droit commun.

Sources A32, A22.

#### P3.11 · P3-08 · Contribution patronale de santé sur les salaires privés

[Estimation ordre de grandeur] 7,4 ÷ 1 % × 1,016 = 751,84 Md€ de salaires privés en 2026, gelés en volume. Taux final de 0,310 %, ouvert par cinquièmes.

751,84 Md€ de rémunérations privées × 0,0031. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,939400 / 0,981700 / 0,993800.

La prévision révisée du PLFSS (+1,6 %) remplace celle de mai (+1,9 %) qui donnait 754 Md€ arrondis. Le point privé exclut les autres régimes. Test normatif fondé sur les restes à quinze mois observés dans les DOM, dans les très petites entreprises métropolitaines et dans le privé métropolitain. Le centre applique à tous la décote de 1,83 % des petits employeurs, pour couvrir aussi un risque de réduction de la paie taxable. Ces retards ne mesurent ni une perte définitive ni l’élasticité de l’emploi.

**Décision.** Contrôler la déclaration sociale nominative, les détachements et les exonérations. Écarter les salaires déjà pris en compte en formalisation et vérifier le cumul des prélèvements sur le coût du travail. Aucun retour de TVA ou de cotisations induites.

Sources B01, B02, B38.

#### P3.12 · P3-08 · IS perdu par déduction de la contribution patronale

[Estimation ordre de grandeur] 2,3374 Md€ × 50 % imputés sur un bénéfice × 25 % d’IS, avec signe négatif.

2,3374 Md€ de contribution patronale brute × −0,125. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le taux normal est documenté. La fraction de 50 % est un choix de simulation entre 25 % et 75 % de la charge, faute de croisement entre entreprises bénéficiaires, déficitaires ou exonérées. La perte centrale est conservée sur les 754 Md€ d’origine malgré la révision de l’assiette et la décote de la cotisation.

**Décision.** Vérifier la déductibilité et le taux effectif sur les liasses, notamment après les mesures industrielles. Suivre les déficits reportables sans compter une seconde perte au titre du même exercice.

Sources B01, B03.

#### P3.13 · P3-11 · Contribution assise sur le produit brut des jeux

[Estimation ordre de grandeur] 14 Md€ de mises nettes des gains × 0,5 % dès 2028. Aucune taxe publicitaire nouvelle.

14 Md€ de produit brut des jeux × 0,005. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,881412 / 0,965510 / 0,993700.

Le pivot est inférieur de 0,1 Md€ au marché agréé de 2025. Test normatif de retour au niveau relatif de 2024 (13,7 ÷ 14,1) et, en stress, du recul de 11,3 % constaté sur les droits exclusifs du PMU. Le taux de collecte professionnel de 99,37 % sert de plafond. Le recul du secteur ne mesure pas une élasticité fiscale.

**Décision.** Isoler le produit taxable par jeu. Suivre les changements de taux de retour aux joueurs, les opérateurs non agréés et le transfert entre réseaux. Conserver la provision distincte sur les taxes existantes.

Sources B10, B11.

#### P3.14 · P3-11 · Droit supplémentaire sur les vins tranquilles

[Estimation ordre de grandeur] 7,1 millions d’hl × 0,96⁷ ≈ 5,3353 en 2032. Tarif pondéré de 50 € × 92 % + 25 € × 8 % = 48 €/hl. Déduire 4,19 €/hl existants.

5,335277095 millions d’hl de vins tranquilles × 0,04381. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,915147 / 0,939221 / 0,962829.

Faute de ventilation fiscale des 18 millions d’hl projetés, retenir uniquement les ventes observées en grande distribution sur onze mois, sans les annualiser. Stress de tendance prolongeant le recul de 4 % de 2025. Test normatif sur 75 cl à 4,12 € (3,9 Md€ ÷ 7,1 millions d’hl) ou 3 € en stress. La contraction q vaut l’élasticité absolue (0,63 / 0,60 / 0,34) × hausse du tarif normal par bouteille ÷ prix. Rétention de 99,37 % × [1 − q × tarif pondéré ÷ hausse pondérée], avec perte du droit ancien sur les ventes disparues.

**Décision.** Vérifier sur déclarations les vins à tarif réduit, supposés à 8 %, et la part réellement taxée en France. Contrôler stockage anticipé, substitution et achats étrangers. Ni gain de TVA ni hausse de fiscalité sur les substituts. Barème et assiette additionnelle rephasés par cinquièmes de 2028 à 2032.

Sources B12, B13, B14, B15, B11.

#### P3.15 · P3-11 · Accise sur la bière au tarif normal

[Estimation ordre de grandeur] 25 millions d’hl × 5 degrés × (8,60 − 8,24) €/hl/degré. Le tarif de 8,10 utilisé pour le manifeste est celui de 2025.

125 millions d’hl-degrés au tarif normal × 0,00036. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

L’OFDT permet un contrôle de taille de 5,4 millions d’hl d’alcool pur × 25 % × 100 ≈ 135 millions d’hl-degrés. Les 125 millions projetés supposent donc 93 % au tarif normal. Aucune ventilation ne sépare petites brasseries et bières faiblement alcoolisées. L’élasticité moyenne de −0,3 ne donne pas cette fraction.

**Décision.** Obtenir les droits liquidés par tarif et le prix payé par degré. Déduire aussi le droit de 8,24 € perdu sur tout volume disparu. Aucun crédit pour la substitution au vin ou le prémix.

Sources B12, B13, B15.

#### P3.16 · P3-11 · Abandon des amendes forfaitaires pour usage de cannabis

[Estimation ordre de grandeur] 200 000 actes × 80 % pour le cannabis × 500 € × 30 % de recouvrement en valeur. Perte dès 2030.

160000 forfaits annuels retirés × −0,00000015. Profil annuel de 0,0000 / 0,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

L’ANTAI compte 218 000 actes en 2025. La Cour mesure 34,6 % de paiements au stade forfaitaire avec l’ancien tarif. La conversion en valeur à 500 € reste incertaine, tout comme la fraction du cannabis. Le calcul conserve toute la perte centrale. Les échéances du dossier sont décalées d’un an.

**Décision.** Faire coïncider la perte et la bascule pénale. Réconcilier minorations, majorations, contestations et paiements au nouveau tarif. Les arriérés restent dans la référence.

Sources B06, B07, B08.

#### P3.17 · P3-11 · Érosion des prélèvements déjà assis sur les jeux

[Estimation ordre de grandeur] 25 M€ de produit déplacé × 40 % de prélèvements moyens perdus dès 2028.

0,025 Md€ de produit brut déplacé × −0,4. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le transfert présumé représente 0,18 % du marché 2025. Le taux composite et les reports restent à reconstruire par jeu. On conserve ce coût du manifeste sur les prélèvements antérieurs, distinct du manque à gagner sur la seule surtaxe.

**Décision.** Liquider les prélèvements de référence par canal et neutraliser les reports entre jeux agréés. Si les reports excèdent cette réserve, réviser aussi la perte sur les prélèvements anciens.

Sources B10.

#### P3.18 · P3-12 · Achats renouvelés à moindre coût

[Estimation ordre de grandeur] 3 Md€ de lots × 3 % sur les seuls achats réellement renouvelés. Économie imputée au fonctionnement.

3 Md€ de lots admissibles × 0,03. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Les 90 M€ revendiqués représentent plus de 10 % de l’objectif national 2026 de 850 M€ déjà dans la référence. Le cas documenté de 2,2 M€ inclut un reliquat. Aucun inventaire des lots ne démontre une économie supplémentaire à service égal.

**Décision.** Rapprocher marchés expirants, unités physiques et factures acquittées. Exclure reports, baisses de qualité et effets de prix déjà acquis. Restaurer les dépenses en attendant ce rapprochement.

Sources B19.

#### P3.19 · P3-12 · Non-renouvellement de conventions externes

[Estimation ordre de grandeur] 500 conventions de 1 M€ × 20 % abandonnées. Le gain figure déjà en baisse des transferts.

500 conventions examinées × 0,0002. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Les conventions visées seraient douze fois supérieures au versement moyen observé, tous flux associatifs confondus. La distribution publiée ne prouve ni l’échéance ni l’abandon de cent conventions. Aucun retrait supplémentaire des dépenses exécutées.

**Décision.** Publier les titulaires, les échéances et la réduction nette des coûts de reprise. Écarter les prestations déjà couvertes par les marchés et les extinctions du tendanciel.

Sources B18, B19.

#### P3.20 · P3-13 · Ventes de repas du service territorial

[Estimation ordre de grandeur] 100 millions de repas × 2 € encaissés. Sur 600 sites à terme et 200 jours, cela suppose 833 repas par site et par jour.

100 millions de repas payants × 0,002. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

La cible dépasse deux fois les volumes de l’ensemble du réseau des Crous, qui compte 966 points de vente et un public différent. Aucun relevé des sites et des usagers additionnels ne documente la demande à 2 €, ni le déplacement d’une restauration publique existante.

**Décision.** Suivre repas payés, impayés, reports entre services publics et tarification sociale. Les achats et le personnel restent provisionnés, sans revenu imputé au titre de l’avantage en nature.

Sources B26.

#### P3.21 · P3-13 · Contribution sur les revenus fiscaux de référence élevés

[Estimation ordre de grandeur] 420 000 foyers × (193 084 − 100 000) € × 0,2 %. Barème complet dès 2029, après un exercice à zéro.

39,09528 Md€ d’excédents de RFR retenus × 0,002. Profil annuel de 0,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,567239 / 0,792423 / 0,986900.

La projection de 75 Md€ mobilise plusieurs parts par foyer. On borne le dernier centième par une seule part et par la partie positive de la moyenne, avec effectif et moyenne 2025 arrondis par défaut. Test normatif en euros constants sans indexer le revenu historique. À seuil fixe, appliquer les replis du millième (20,5 %) et du centième (9,5 %) ou la stabilité au revenu avant franchise, puis 98,69 % de collecte comme repère hors prélèvement à la source.

**Décision.** Recalculer foyer par foyer sur les parts réelles et distinguer revenus exceptionnels, arbitrages de dividendes et impôts sur les hauts revenus. La baisse passée mesure une volatilité, pas une élasticité. Aucune majoration alternative de la contribution exceptionnelle.

Sources B27, B11.

#### P3.22 · P3-15 · Contribution locale sur les nuitées

[Estimation ordre de grandeur] 60 bassins × un million de nuitées annuelles × 80 % d’éligibilité × 1 €. Le manifeste applique ensuite 93,75 % de maintien et recouvrement.

48 millions de nuitées supposées éligibles × 0,001. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Le volume initial de 60 millions représente 12,9 % des nuitées collectives nationales de 2025. L’enquête ne mesure ni les exonérations ni les dates de saturation et couvre un champ distinct des locations sur plateforme. Les élasticités du tourisme entrant ne renseignent pas la substitution entre bassins.

**Décision.** Contrôler les délibérations et les nuitées imposables déclarées par plateforme et hébergeur. Simuler les reports hors saison ou hors bassin et déduire la moindre taxe de séjour existante et la TVA perdue sur les nuitées disparues.

Sources B33, B21.

### Conditions par échéance

#### critique_an1 · 8

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D004 | Disposer d'acheteurs industriels solvables capables de contractualiser sur dix à quinze ans et de projets techniquement adaptés à la flexibilité. | Avant attribution, acheteurs, financeurs et gestionnaire de réseau valident comptes, garanties, contrats longs signables et essais de modulation par site. | Exclure les volumes sans contrepartie solvable ou non modulables et redimensionner le stockage associé. |
| D011 | Fournir des logements supplémentaires autour des pôles, organiser la mobilisation foncière et articuler les implantations industrielles avec les objectifs de réduction de l'artificialisation. | Avant contrat de pôle, collectivités et opérateurs produisent inventaire, permis, calendrier de livraison, trajets et bilan d'artificialisation. Avec D, vérifier le potentiel du bâti et du neuf dense autorisé. | Différer, réduire ou relocaliser les implantations selon le nombre de logements accessibles effectivement livrables. |
| D012 | Garantir les effectifs d'enseignants techniques et de chercheurs nécessaires aux 35 000 places et à la transformation des instituts Carnot. | Avant ouverture des promotions, rectorats, branches et instituts arrêtent les postes pourvus, heures d'enseignement, tuteurs et disponibilités de recherche par site. | Réduire les places ouvertes au taux d'encadrement assuré et différer les transformations d'instituts sans équipe. |
| D013 | Couvrir le solde de 5,728 et vérifier l’économie de barème de 0,20 et les loyers de 0,10. Ne pas les déduire une seconde fois ailleurs. | Avant chaque contrat, rapprocher les 0,20 Md€ de baisse nouvelle du barème des crédits déjà annulés par Travail. Vérifier les baux de 0,10 et financer le reliquat sans réemployer le CIR. | Retirer les gages non disponibles et phaser les contrats sur les crédits réellement ouverts. |
| D025 | Désigner un responsable contractuel par bassin de vie et établir un cadre stable de financement et de coopération entre régions, AOM et communes. | Avant promesse de desserte, région, autorités organisatrices et communes désignent un responsable et signent le financement pluriannuel de l'exploitation et des retours. | Reporter les dessertes dépourvues d'exploitant ou de financement récurrent et réviser le périmètre garanti. |
| D046 | Assiette patronale validée, règles de péréquation entre bassins et neutralisation des flux internes aux administrations publiques selon SEC 2010. | Identifier par bénéficiaire la tâche de liaison, l’acte antérieur, le montant maintenu et le payeur. Tester l’incidence du prélèvement patronal sur l’IS. Réserver la péréquation et les engagements en cours avant chaque contrat. | Sans rapprochement, conserver le financeur antérieur et retirer l’acte de la dotation. Récupérer les doublons auprès de la structure. Suspendre les nouvelles conventions insuffisamment financées. |
| D093 | Définir précisément les compétences de planification, d'instruction et de signature, ainsi que le traitement des demandes en cours et les responsabilités de recours. | Avant transfert, État et collectivités dressent une table juridique des compétences de planification, instruction, signature et recours, avec inventaire daté des demandes pendantes. | Différer la délégation de signature et confier les dossiers en cours à l'autorité encore compétente. |
| D094 | Évaluer et compenser les charges transférées, financer les dépenses finales supplémentaires et vérifier les marges fiscales effectives des territoires candidats. | Avant transfert, Budget et assemblées candidates évaluent charges reprises, dépenses finales nouvelles et potentiel fiscal net après les réformes retenues, puis votent la compensation. | Reporter les transferts non compensés et retirer les économies nationales dépendant d'un transfert de charge. |

#### structurelle_an2_3 · 11

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D005 | Assurer la conformité des aides au stockage et des contrats privés aux règles européennes du marché électrique et des aides d'État. | Avant appel aidé, les ministères de l'énergie et des affaires européennes documentent le régime applicable à chaque soutien et obtiennent la décision requise le cas échéant. | Suspendre l'aide au stockage concernée. Conserver uniquement les contrats privés dont la conformité propre est établie. |
| D021 | Valider la majoration de 0,25 % de l'IR positif et vérifier l'additionnalité des dépenses par rapport au tendanciel de réserve reconstruit. | Avant contrat, Défense établit les journées déjà programmées par métier et en retranche les jours non remplaçables. Contrôler 375 000 journées nettes au centre et rapprocher la majoration de 0,25 % de l’impôt positif des autres contributions. | Limiter l’extension aux journées additionnelles prouvées et financées. Retirer les capacités déjà mobilisées par la sécurité civile ou les soins. |
| D031 | Vote d'un fonds pluriannuel MaPrimeRénov' et arbitrage TVA 20 % hors thermique conforme au droit UE. | Budget et Logement vérifient le champ des travaux hors thermique, les fuites d’assiette et les seules cohortes supplémentaires de Jeanbrun, puis font voter crédits et barème. | Limiter les aides aux crédits disponibles. Retrancher le produit de TVA non sécurisé et geler les nouveaux droits fiscaux non financés. |
| D036 | Identifier des entreprises dont les calendriers d'activité et les besoins en compétences sont suffisamment complémentaires, tout en vérifiant la diversification des risques économiques. | Avant chaque CDI partagé, le groupement et les employeurs produisent calendriers, engagements d'heures, réserve privée et test de perte simultanée de clients. | Écarter le groupement insuffisamment diversifié et retirer les emplois continus correspondants de la cible. |
| D040 | Identifier les droits et financements existants après rupture d'apprentissage et délimiter précisément les prestations complémentaires de C4. | Avant versement, rectorat, opérateur de compétences et France Travail établissent par situation les prestations existantes, le reste à couvrir et le payeur. | Suspendre les prestations C4 qui feraient doublon et maintenir l'orientation vers les droits déjà ouverts. |
| D041 | Avant toute ouverture, sécuriser la couverture annuelle de l’État (0,4650 Md€) et des collectivités (0,2094 Md€) au central. Éliminer des comptes consolidés les compensations éventuelles de l’État et les concours entre organismes publics. | Avant toute ouverture, les rectorats et les exécutifs locaux rapprochent les crédits votés, les contrats de transport et les moyens de suivi. Retrancher chaque financement croisé du budget consolidé. Vérifier la disponibilité des équipes sur deux rentrées. | Réserver les crédits aux droits déjà ouverts, suspendre les nouveaux circuits et publier le nombre de bassins qui restent sans desserte. |
| D065 | Compatibilité internationale de la culture et des remises en association. | Avant toute culture ou remise associative, Justice et Affaires étrangères attestent la compatibilité des actes internationaux et européens. Le législateur délimite les pouvoirs de contrôle, avec autorisation nationale expresse et traçabilité. | Suspendre la culture et les remises. Conserver les interventions sanitaires licites et recalculer leur coût sans aucune ressource des clubs. |
| D075 | Organiser la participation volontaire des collectivités, les conventions financières, les responsabilités de régie et la continuité des services retenus. | Avant adaptation des cuisines, les assemblées locales approuvent participation, régie, concours financiers, maintenance et continuité de la distribution. | Retirer les points de service sans convention et ajuster achats alimentaires et recrutements au périmètre confirmé. |
| D076 | Microsimuler l'assiette du RFR, sécuriser la contribution retenue et financer durablement le solde central de 0,550 Md€. | Avant lancement des régies, DGFiP simule la distribution du RFR, les interactions fiscales et le recouvrement. Le Parlement vote contribution et financement récurrent complémentaire. | Limiter les ouvertures au nombre de repas finançables et retirer la recette non établie. |
| D079 | Disposer pour les engagements postérieurs à 2030 d'un fondement juridique européen valide applicable aux aides et prestations économiques du programme. | Avant attribution engageant la période postérieure à 2030, Économie qualifie bénéficiaire et prestation, vérifie les cumuls et produit la base européenne ou la décision applicable. | Borner les bons et prestations à la période et aux bénéficiaires juridiquement couverts. |
| D090 | Sécuriser l'habilitation fiscale, l'assiette des nuitées recouvrables, le financement de la solidarité et le classement institutionnel du prêteur hors APU. | Avant prêt ou aide, Parlement et collectivités valident habilitation, nuitées recouvrables et solidarité financée. Budget documente le classement institutionnel du prêteur et ses risques. | Retirer les recettes non sécurisées, consolider le prêteur si nécessaire et reporter les opérations dont le coût révisé est sans couverture. |

#### accompagnement · 5

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D051 | Garantir une activité scolaire accessible durant les mesures éducatives, la disponibilité des enseignants et le retour effectif vers un établissement scolaire ou de formation. | Avant mesure et avant sortie, rectorat et référent éducatif nomment l'enseignant, confirment le lieu d'accueil et fixent la première journée de reprise. | Organiser une activité transitoire encadrée et retirer les réintégrations sans place confirmée des résultats attendus. |
| D052 | Définir les conventions de coopération, les responsabilités locales, les modalités de mutualisation et les critères de péréquation. | Avant recrutements, État et collectivités signent la convention désignant autorités, missions, moyens additionnels, clé de péréquation et évaluateur indépendant. | Reporter les recrutements et aménagements du bassin sans convention financée. |
| D089 | Établir des bilans annuels eau-énergie et des scénarios climatiques compatibles avec toute la durée d'exploitation des projets et des actifs. | Avant contrat de destination, exploitant, agence de l'eau et services énergie testent demande annuelle, pointes saisonnières et scénarios climatiques jusqu'à la fin d'exploitation. | Écarter l'actif non viable ou réduire sa capacité et réévaluer les emplois annuels promis. |
| D098 | Vérifier la faisabilité des trajets aux horaires effectivement travaillés et identifier le financement de toute desserte supplémentaire nécessaire. | Avant priorité de recrutement, employeur et autorité organisatrice vérifient trajet porte-à-porte, première et dernière vacation, coût et financeur de toute course nouvelle. | Retirer la priorité pour les offres inaccessibles ou modifier les horaires avec l'employeur avant réexamen. |
| D099 | Disposer d'un inventaire fiable des logements disponibles, de leur occupation, de leur rotation et des opérations immobilières déjà financées. | Avant labellisation du recrutement, intercommunalité et bailleurs vérifient par adresse disponibilité datée, travaux restant à payer, bénéficiaires antérieurs et absence de réservation concurrente. | Écarter les offres non logées et déduire les rénovations déjà financées de l'enveloppe de recrutement. |

## P4 · Habiter les territoires et préserver les ressources

Le produit environnemental décroît avec les consommations. La charge de remplacement est portée par les revenus d’activité et les achats au taux normal. Les ménages captifs restent exposés même après les aides ciblées.

### Barèmes à voter

| Points | 2028 | 2029 | 2030 | 2031 | 2032 |
|---|---:|---:|---:|---:|---:|
| CSG d’activité supplémentaire | 1 | 1,5 | 2 | 2,5 | 2,75 |
| Hausse cumulée du taux normal de TVA | 1 | 1,75 | 2,5 | 3 | 3,5 |
| Minoration annuelle de la revalorisation des pensions | 0,45 | 0,45 | 0,45 | 0,45 | 0,45 |

### Passage aux flux civils

F, I et T désignent les montants primaires en 2032 avant économies, sans les intérêts comptés au niveau national. Les cinq colonnes datées donnent leur somme pour chaque exercice. Le dividende P2 est ensuite ajouté pour le montant collecté. La colonne précédente des dépenses brutes à cinq ans reste la référence pour comparer les dossiers.

| Choix | F 2032 | I 2032 | T 2032 | 2028 | 2029 | 2030 | 2031 | 2032 | Hypothèse civile |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P4-01 | 0,03 | 0,06 | 0,5 | 0,11800 | 0,23600 | 0,45400 | 0,52200 | 0,59000 | Transferts à la commande des 10 / 20 / 40 / 45 / 50 lots de chaleur à 10 M€. Mise en service deux ans après. |
| P4-02 | 0,205 | 2,025 | 1,415 | 1,03300 | 1,75600 | 2,47900 | 3,06200 | 3,64500 | Marchés à 60 / 80 / 100 % de la surprime de 0,70 ventilée en 0,175 F et 0,525 I. Pilotes publics et C3IV par cinquièmes. Gestion 0,03, perte de garantie 0,315 à pleine exposition, hors demande. |
| P4-03 | 0,15 | 0,3 | 0 | 0,15750 | 0,22500 | 0,33750 | 0,45000 | 0,45000 | 10 % préparatoires différés et 25 % de socle en 2028, puis 50 / 75 / 100 / 100 %. Aucune recette reportée de 2027. |
| P4-04 | 0,035 | 0,1 | 0,44 | 0,19340 | 0,28880 | 0,38420 | 0,47960 | 0,57500 | 2 000 recharges publiques par an, subventions et dossiers par cinquièmes, coût par point-année sur stock moyen de 1 / 3 / 5 / 7 / 9 milliers. |
| P4-05 | 0,22 | 0 | 1,44 | 0,33200 | 0,66400 | 0,99600 | 1,32800 | 1,66000 | Retirer la compensation de DMTO de 0,18 des transferts. Seule la perte temporaire de droits réduit les recettes. |
| P4-06 | 0,01 | 0 | 0 | 0,02700 | 0,00400 | 0,00600 | 0,00800 | 0,01000 | Cinq tranches et amorçage de 0,025 imputé en 2028. |
| P4-07 | 0,7632 | 0,25 | 0 | 0,39703 | 0,59742 | 0,99820 | 1,00570 | 1,01320 | Crédits de préparation de 10 % regroupés avec la tranche de 30 %, puis 60 / 100 / 100 / 100 %. Entretien sur le stock d’ouverture de 0,1 / 0,4 / 1 / 2 / 3 tranches. |
| P4-08 | 0,24285 | 0,1 | 1,29 | 0,32657 | 0,65314 | 0,97971 | 1,30628 | 1,63285 | Cinquièmes du centre F/I/T. Aucun rendement de productivité ajouté. |
| P4-09 | 0,108 | 0 | 0 | 0,02160 | 0,04320 | 0,06480 | 0,08640 | 0,10800 | Cinquièmes du centre F/I/T. Aucun rendement de productivité ajouté. |
| P4-10 | 0,072 | 0,0024 | 0 | 0,01680 | 0,03120 | 0,04560 | 0,06000 | 0,07440 | Équipement annuel constant et cinq cohortes. Installation supplémentaire par cohorte de 0. |
| P4-11 | 0,405 | 0,06 | 0 | 0,09300 | 0,18600 | 0,27900 | 0,37200 | 0,46500 | Cinq tranches décalées d’un an, aux totaux annuels du thème 11. I par cinquièmes et F par différence. Les fonds transitoires suivent leur extinction propre. |
| P4-12 | 0,08 | 0,02 | 0 | 0,12000 | 0,10000 | 0,10000 | 0,10000 | 0,10000 | Coûts récurrents dès 2028 et préparation différée de 0,020. Droits différés dans le passage à la dette. |
| P4-13 | 0,075 | 0,075 | 0,69 | 0,17800 | 0,33600 | 0,50400 | 0,67200 | 0,84000 | Cinq tranches, préparation différée de 0,010 en sus du fonctionnement. |
| P4-14 | 0,225 | 0,06 | 0,03 | 0,00500 | 0,11100 | 0,16200 | 0,32400 | 0,31500 | 15 / 15 / 30 / 15 bassins entrants à compter de 2029, 4 M€ d’équipements à l’entrée et 3,4 M€ par an par bassin actif. Préparation de 0,005. |
| P4-15 | 0,03 | 0,024 | 0,006 | 0,01300 | 0,02400 | 0,03600 | 0,04800 | 0,06000 | Préparation de 0,001 différée et cinq tranches de dépenses. |
| P4-16 | 0,0135 | 0,004 | 0,005 | 0,00050 | 0,00613 | 0,01175 | 0,01738 | 0,02250 | Pactes actifs 0 / 5 / 10 / 15 / 20 et expertise anticipée à 0,1 M€ par entrant. |
| P4-17 | 0,036 | 0,004 | 0,014175 | 0,01068 | 0,01843 | 0,02927 | 0,04118 | 0,05418 | F et I par cinquièmes avec préparation de 0,002. Droits sur 600 / 2 160 / 4 680 / 8 160 / 12 600 personnes-années à 90 % × 1 250 €. |
| P4-18 | 0,06 | 0,06 | 0 | 0,01000 | 0,06000 | 0,08000 | 0,12000 | 0,12000 | F permanent sur quatre années équivalentes, trois années d’acquisition et deux ans et demi de campagnes. |

### Rendements et pertes par année

Chaque profil donne le rendement net direct 2028 à 2032, avant retour global de l’activité. Une perte reste négative. Une économie positive se retranche des dépenses une seule fois. Pour la TVA, le statique est déjà net des achats publics. Pour chaque sélection, la référence est le concours au compte des recettes après reclassements, ou l’économie déjà incluse dans la dépense. Les rendements nuls sont maintenus pour rendre les retraits visibles. Pour les deux dégrèvements conditionnels de P2, les bornes individuelles sont ordonnées par effet sur les recettes. Le compte agrégé recalcule chaque perte avec la recette correspondante de son état, sans sommer des extrêmes indépendants.

| Ligne | Nature | Référence | Statique 2032 | Net bas 2032 | Net central 2032 | Net haut 2032 | Net central par exercice |
|---|---:|---:|---:|---:|---:|---:|---:|
| P4.01 · Contribution sur les revenus d’activité | Recette | hors secteur | 33,591485 | 23,446367 | 29,589883 | 33,101719 | 10,80536 / 16,18878 / 21,55916 / 26,91632 / 29,58988 |
| P4.02 · TVA au taux normal | Recette | hors secteur | 26,696250 | 24,026625 | 24,560550 | 25,094475 | 7,01730 / 12,28028 / 17,54325 / 21,05190 / 24,56055 |
| P4.03 · Revalorisation des pensions de base | Moindre dépense | hors secteur | 6,525000 | 3,197250 | 4,176000 | 5,285250 | 0,86400 / 1,72800 / 2,59200 / 3,40800 / 4,17600 |
| P4.04 · Accise au tarif normal sur le gaz | Recette | 0,525 | 0,530229 | 0,418401 | 0,493511 | 0,509247 | 0,50167 / 0,50167 / 0,50051 / 0,49818 / 0,49351 |
| P4.05 · Accise antérieure sur le gaz remplacé par la chaleur collective | Moindre recette | 0 | −0,040811 | −0,040811 | −0,040811 | −0,040811 | 0,00000 / 0,00000 / −0,00583 / −0,01749 / −0,04081 |
| P4.06 · Redevance estivale sur l’eau nette, irrigation | Recette | 0,07 | 0,070000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P4.07 · Redevance estivale sur l’eau nette, industrie et refroidissement | Recette | 0,02 | 0,020000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P4.08 · Primes des garanties industrielles européennes | Recette | 0,15 | 0,150000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P4.09 · Majoration d’IR pour la défense | Recette | 0,45 | 0,453000 | 0,428693 | 0,437562 | 0,450237 | 0,10939 / 0,21878 / 0,32817 / 0,43756 / 0,43756 |
| P4.10 · Perte d’accises liée aux voitures électriques | Moindre recette | −0,033886 | −0,033886 | −0,033886 | −0,033886 | −0,033886 | −0,00136 / −0,00542 / −0,01220 / −0,02169 / −0,03389 |
| P4.11 · Perte d’accises liée aux utilitaires électriques | Moindre recette | −0,021014 | −0,021006 | −0,021006 | −0,021006 | −0,021006 | −0,00084 / −0,00336 / −0,00756 / −0,01344 / −0,02101 |
| P4.12 · Plus-values des résidences secondaires | Recette | 0,285 | 0,285000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P4.13 · Majoration communale de taxe d’habitation sur les résidences secondaires | Recette | 0,08 | 0,080000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P4.14 · C013 · Réduction des droits de mutation départementaux | Moindre recette | −0,18 | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P4.15 · Contribution patronale de santé sur les salaires privés | Recette | 1,885 | 1,879600 | 1,765696 | 1,845203 | 1,867946 | 0,36904 / 0,73808 / 1,10712 / 1,47616 / 1,84520 |
| P4.16 · IS perdu par déduction de la contribution patronale | Moindre recette | −0,235625 | −0,235625 | −0,235625 | −0,235625 | −0,235625 | −0,04713 / −0,09425 / −0,14138 / −0,18850 / −0,23563 |
| P4.17 · Contribution assise sur le produit brut des jeux | Recette | 0,07 | 0,070000 | 0,061699 | 0,067586 | 0,069559 | 0,06759 / 0,06759 / 0,06759 / 0,06759 / 0,06759 |
| P4.18 · Abandon des amendes forfaitaires pour usage de cannabis | Moindre recette | −0,024 | −0,024000 | −0,024000 | −0,024000 | −0,024000 | 0,00000 / 0,00000 / −0,02400 / −0,02400 / −0,02400 |
| P4.19 · Érosion des prélèvements déjà assis sur les jeux | Moindre recette | −0,01 | −0,010000 | −0,010000 | −0,010000 | −0,010000 | −0,01000 / −0,01000 / −0,01000 / −0,01000 / −0,01000 |
| P4.20 · Contribution sur les transmissions cumulées depuis 2028 | Recette | 0,175 | 0,250000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P4.21 · Érosion des droits de succession et de donation ordinaires | Moindre recette | −0,05 | −0,050000 | −0,050000 | −0,050000 | −0,050000 | −0,01000 / −0,02000 / −0,03000 / −0,04000 / −0,05000 |
| P4.22 · Redevance supplémentaire sur les produits phytosanitaires | Recette | 0,09 | 0,090000 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P4.23 · Perte de redevance pour pollutions diffuses existante | Moindre recette | −0,01 | −0,010000 | −0,010000 | −0,010000 | −0,010000 | −0,00200 / −0,00400 / −0,00600 / −0,00800 / −0,01000 |
| P4.24 · Contribution locale sur les nuitées de pointe | Recette | 0,054 | 0,057600 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |
| P4.25 · Prélèvements sur les rémunérations formalisées | Recette | 0,0212625 | 0,021263 | 0,000000 | 0,000000 | 0,000000 | 0,00000 / 0,00000 / 0,00000 / 0,00000 / 0,00000 |

### Hypothèses et preuve requise avant vote

Pour les lignes sectorielles, assiette × coefficient donne le statique à pleine charge en Md€ 2026. Appliquer le profil de chaque année puis la part conservée. Les coefficients intègrent les conversions d’unités. Les hypothèses de calcul sont des tests, y compris lorsqu’une étude publique en fournit le point de départ.

#### P4.01 · P4-CSG · Contribution sur les revenus d’activité

Point de CSG d’activité 2025 × déflateur 2026 × points votés. Supplément non déductible, hors pensions et capital.

L’assiette déclarée réagit à la baisse du revenu marginal conservé. On déduit aussi la perte sur les prélèvements antérieurs. La réponse de l’IR n’est qu’un repère.

**Décision.** PLFSS et coordination en loi de finances. Contrôle Urssaf des exonérations, du recouvrement et du cumul avec les contributions des employeurs.

Sources N02, N08, N17, N25.

#### P4.02 · P4-TVA · TVA au taux normal

Point 2025 net des achats publics × déflateur 2026 × hausse du taux normal. Les nouvelles bases de l’hébergement et des travaux ne rapportent ici aucun point additionnel.

Le gain consolidé retranche l’indexation des revenus et prestations après retour de cotisations. La contraction générale de la consommation passe ensuite par le PIB.

**Décision.** Loi de finances. Contrôler prix, mix de produits, dépenses publiques et droits indexés. Pas de hausse des taux réduits dans cette ligne.

Sources N07, N04, N22, S13.

#### P4.03 · P4-RET · Revalorisation des pensions de base

Branche vieillesse des régimes obligatoires de base. 3 Md€ par point l’année d’entrée, puis érosion par remplacement des cohortes. Hors complémentaires.

Dérogation comparable à celle de 2019. Le coût d’une protection des petites pensions et la perte d’IR et de contributions diminuent l’économie brute.

**Décision.** PLFSS et crédits des pensions de l’État. Garantie de non-baisse nominale, droits liquidés et complément compensateur à microsimuler avant chaque vote.

Sources N03, N18, N20, N21, N24, N25, N26.

#### P4.04 · P4-01 · Accise au tarif normal sur le gaz

[Estimation ordre de grandeur] 154 TWh × 3,5 €/MWh ÷ 1 000. Test normatif net de la perte sur la taxe existante, fraction = 1 − élasticité en valeur absolue × (3,5 + 3 457,4/212,3) / 100.

154 TWh PCS × 0,0035. Profil annuel de 1,0000 / 1,0000 / 0,9977 / 0,9930 / 0,9837. Part conservée basse, centrale et haute de 0,789095 / 0,930751 / 0,960429.

Les 154 TWh supposent 102 résidentiels, 42 tertiaires et 10 industriels, 27,5 % sous les déclarations normales 2025. Les exonérations, taux réduits et centrales sont déjà exclus. Prix de travail de 100 €/MWh hors TVA, entre les repères sectoriels. Tests de −0,60, −0,35 et −0,20 issus de la littérature sur les ménages, extrapolation fragile aux professionnels. En bas seulement, répéter le repli 2024–2025 pendant sept ans, soit 212,3 × (212,3/225,8)⁷ TWh au lieu de 154.

**Décision.** Vote en 2028 au taux plein. Contrôler les nouvelles exemptions et les changements de combustible. Ne pas ajouter de TVA induite ni de produit sur les centrales. Le profil retire 35,8 GWh par lot reçu, pour 0, 0, 10, 30 et 70 lots en service. Les 150 TWh du manifeste sont arrondis après comportement.

Sources A01, A03, A04.

#### P4.05 · P4-01 · Accise antérieure sur le gaz remplacé par la chaleur collective

[Estimation ordre de grandeur] 70 lots × 0,0358 TWh × (−3 457,4 / 212,3) €/MWh ÷ 1 000. Le manque à gagner porte sur le tarif existant seulement.

2,506 TWh PCS substitués × −0,016285445124823363. Profil annuel de 0,0000 / 0,0000 / 0,1429 / 0,4286 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le dossier retranche le gaz évité de la base de la hausse. À activité thermique donnée, le gaz non vendu retire aussi l’ancienne taxe. La valeur unitaire est celle des droits normaux déclarés en 2025, hors corrections globales.

**Décision.** Rapprocher compteurs, appoint et dates de réception. Ne plus compter cette érosion dans les finances publiques. Mesurer séparément la TVA et les changements d’accise des combustibles de substitution.

Sources A01, A04.

#### P4.06 · P4-01 · Redevance estivale sur l’eau nette, irrigation

[Estimation ordre de grandeur] 0,7 milliard de m³ × 0,10 €/m³. Deux étés à blanc en 2028–2029, éventuelle première perception en 2030.

0,7 milliard de m³ nets × 0,1. Profil annuel de 0,0000 / 0,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Les moyennes nationales 2010–2020 donnent 4,1 × 58 % = 2,378 milliards de m³ pour l’agriculture et 4,1 × 16 % = 0,656 pour l’industrie et les centrales. Elles ne mesurent ni les retours dans la fenêtre estivale ni les seuls sous-bassins éligibles.

**Décision.** Exclure les retours diffus non mesurés et les volumes déjà tarifés pour le même service. Les substitutions de cultures et le recyclage peuvent réduire la base. Exiger deux campagnes contradictoires avant tout crédit.

Sources A10.

#### P4.07 · P4-01 · Redevance estivale sur l’eau nette, industrie et refroidissement

[Estimation ordre de grandeur] 0,2 milliard de m³ × 0,10 €/m³. Deux étés à blanc en 2028–2029, éventuelle première perception en 2030.

0,2 milliard de m³ nets × 0,1. Profil annuel de 0,0000 / 0,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Les moyennes nationales 2010–2020 donnent 4,1 × 58 % = 2,378 milliards de m³ pour l’agriculture et 4,1 × 16 % = 0,656 pour l’industrie et les centrales. Elles ne mesurent ni les retours dans la fenêtre estivale ni les seuls sous-bassins éligibles.

**Décision.** Exclure les retours diffus non mesurés et les volumes déjà tarifés pour le même service. Les substitutions de cultures et le recyclage peuvent réduire la base. Exiger deux campagnes contradictoires avant tout crédit.

Sources A10.

#### P4.08 · P4-02 · Primes des garanties industrielles européennes

[Estimation ordre de grandeur] Cinq filières × 0,60 Md€ d’encours nouveau garanti par an pendant cinq ans × 1 % sur le stock. Aucun amortissement dans cette simulation avant 2033.

15 Md€ d’encours garanti tiré × 0,01. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Les 10 Md€ d’activité de garantie de Bpifrance en 2025 sont un flux tous secteurs. Ils ne vérifient ni les tirages de ces cinq filières ni la prime de 1 %. Une sélection par le risque modifie simultanément la solvabilité et les primes perçues.

**Décision.** Contrôler chaque contrat de six ans, la quote-part garantie, les autorisations et les cumuls. Aucun revenu avant émission et paiement. Maintenir les pertes probables et les frais séparés.

Sources A21.

#### P4.09 · P4-03 · Majoration d’IR pour la défense

[Estimation ordre de grandeur] 90,6 Md€ × 0,5 % de l’impôt initial après réductions et crédits, avant acomptes. Le dossier anticipait 90 Md€ après comportements. Taux de 2028 à 2032 à 25, 50, 75, 100 puis 100 % du plein taux.

90,6 Md€ de cotisation initiale × 0,005. Profil annuel de 0,2500 / 0,5000 / 0,7500 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,946341 / 0,965921 / 0,993900.

Les 92,6 Md€ nets moins 1,4 de CEHR et 0,6 de CDHR donnent un plancher comptable de 90,6. Aucun ajout pour les crédits des non-imposés. Exclure les plus-values immobilières réglées distinctement et ne pas taxer à nouveau une contribution sur les distributions.

**Décision.** Test normatif de recouvrement hors PAS à 98,55 %, avec un ou deux chocs de 1,8/90,6 inspirés du recul hors barème de 2025. En haut seulement, tester 99,39 % observés en PAS sans choc. Recalcul par foyer avant vote, sans majoration de majoration ni retour de TVA.

Sources A22, A23.

#### P4.10 · P4-04 · Perte d’accises liée aux voitures électriques

[Estimation ordre de grandeur] Flux cible de 100000 véhicules × 40 % d’additionnalité × 2,5 cohortes moyennes × −338,86 € par an. Les entrées à 20, 40, 60, 80 puis 100 % sont réparties uniformément sur l’année.

100000 véhicules supplémentaires en stock moyen × −0,00000033886. Profil annuel de 0,0400 / 0,1600 / 0,3600 / 0,6400 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Les parcours moyens nationaux du SDES, 11 623 km pour une voiture et 12 878 pour un utilitaire, ne mesurent pas ceux des bénéficiaires ciblés. La perte unitaire nette du dossier et l’additionnalité restent des hypothèses de coût, maintenues intégralement.

**Décision.** Contrôler les immatriculations par identifiant, l’usage évité, les bornes et les aides cumulées. Déduire l’accise électrique une seule fois dans le coût unitaire. Aucun malus de financement.

Sources A24, A02, A41.

#### P4.11 · P4-04 · Perte d’accises liée aux utilitaires électriques

[Estimation ordre de grandeur] Flux cible de 20000 véhicules × 50 % d’additionnalité × 2,5 cohortes moyennes × −840,25 € par an. Les entrées à 20, 40, 60, 80 puis 100 % sont réparties uniformément sur l’année.

25000 véhicules supplémentaires en stock moyen × −0,00000084025. Profil annuel de 0,0400 / 0,1600 / 0,3600 / 0,6400 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Les parcours moyens nationaux du SDES, 11 623 km pour une voiture et 12 878 pour un utilitaire, ne mesurent pas ceux des bénéficiaires ciblés. La perte unitaire nette du dossier et l’additionnalité restent des hypothèses de coût, maintenues intégralement. Le solde sectoriel de −0,05489225 est arrondi à −0,0549 Md€, écart de 7 750 € affecté à cette ligne du manifeste.

**Décision.** Contrôler les immatriculations par identifiant, l’usage évité, les bornes et les aides cumulées. Déduire l’accise électrique une seule fois dans le coût unitaire. Aucun malus de financement. Vérifier la base des nouvelles aides après 2030, les véhicules antérieurs restent en circulation.

Sources A24, A02, A41.

#### P4.12 · P4-05 · Plus-values des résidences secondaires

[Estimation ordre de grandeur] 100 000 cessions supposées × 60 % retenues × 25 000 € d’abattement retiré × 19 %. Ouverture théorique en 2028.

1,5 Md€ de gains nouvellement taxés × 0,19. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Le taux d’IR est documenté. Les actes disponibles dans ce chiffrage ne renseignent pas la durée de détention, l’usage, les exonérations et les abattements qui seraient réduits prospectivement. Le report des ventes dégrade aussi les droits de mutation.

**Décision.** Apparier les actes et les durées, sans reprise rétroactive ni normalisation des prélèvements sociaux. Vérifier le produit encaissé avant toute baisse de droits. Exclure la majoration de THRS de cette compensation.

Sources A33, A36.

#### P4.13 · P4-05 · Majoration communale de taxe d’habitation sur les résidences secondaires

[Estimation ordre de grandeur] 800 000 biens × 50 % de maintien supposé × 1 000 € de cotisation communale × 20 points.

0,4 Md€ de cotisations locales visées × 0,2. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Sur 3 690 communes, 1 628 avaient instauré une majoration moyenne de 41,4 % en 2025. Cette moyenne ne garantit ni vingt points de marge locale ni 400 000 rôles nets. Les corrections de taxation ont réduit les montants émis de 9,7 % en un an.

**Décision.** Exiger la délibération, le taux et le rôle de chaque commune. Recalculer après passages en résidence principale, ventes ou location et après dégrèvements. Ne pas utiliser cette ressource comme contrepartie des DMTO.

Sources A34, A35.

#### P4.14 · P4-05 · C013 · Réduction des droits de mutation départementaux

[Estimation ordre de grandeur] 12 Md€ de droits × 50 % de résidences principales × −3 %. Sans produit préalable des plus-values, zéro allègement central. De 2029 à 2031, risque maximal de 0,180 par an sur des droits déjà ouverts sous un régime antérieur, puis extinction sans reconduction.

6 Md€ de droits sur les résidences principales × −0,03. Profil annuel de 0,0000 / 1,0000 / 1,0000 / 1,0000 / 0,0000. Part conservée basse, centrale et haute de 1,000000 / 0,000000 / 0,000000.

Le constat départemental de 11,9 Md€ en 2025 porte sur tous les usages. La part de 50 % est un choix de simulation. Le scénario bas réserve la perte en cas de produit initialement certifié puis annulé après liquidation du droit. C’est un risque, sans présomption de créance acquise.

**Décision.** D033. Limite de 80 % des plus-values supplémentaires encaissées l’année précédente et de 3 % des droits éligibles. Sans produit constaté, ne pas ouvrir la baisse. Neutraliser la compensation interne et distinguer le test de risque du compte central.

Sources A36, A33.

#### P4.15 · P4-08 · Contribution patronale de santé sur les salaires privés

[Estimation ordre de grandeur] 7,4 ÷ 1 % × 1,016 = 751,84 Md€ de salaires privés en 2026, gelés en volume. Taux final de 0,250 %, ouvert par cinquièmes.

751,84 Md€ de rémunérations privées × 0,0025. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,939400 / 0,981700 / 0,993800.

La prévision révisée du PLFSS (+1,6 %) remplace celle de mai (+1,9 %) qui donnait 754 Md€ arrondis. Le point privé exclut les autres régimes. Test normatif fondé sur les restes à quinze mois observés dans les DOM, dans les très petites entreprises métropolitaines et dans le privé métropolitain. Le centre applique à tous la décote de 1,83 % des petits employeurs, pour couvrir aussi un risque de réduction de la paie taxable. Ces retards ne mesurent ni une perte définitive ni l’élasticité de l’emploi.

**Décision.** Contrôler la déclaration sociale nominative, les détachements et les exonérations. Écarter les salaires déjà pris en compte en formalisation et vérifier le cumul des prélèvements sur le coût du travail. Aucun retour de TVA ou de cotisations induites.

Sources B01, B02, B38.

#### P4.16 · P4-08 · IS perdu par déduction de la contribution patronale

[Estimation ordre de grandeur] 1,885 Md€ × 50 % imputés sur un bénéfice × 25 % d’IS, avec signe négatif.

1,885 Md€ de contribution patronale brute × −0,125. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le taux normal est documenté. La fraction de 50 % est un choix de simulation entre 25 % et 75 % de la charge, faute de croisement entre entreprises bénéficiaires, déficitaires ou exonérées. La perte centrale est conservée sur les 754 Md€ d’origine malgré la révision de l’assiette et la décote de la cotisation.

**Décision.** Vérifier la déductibilité et le taux effectif sur les liasses, notamment après les mesures industrielles. Suivre les déficits reportables sans compter une seconde perte au titre du même exercice.

Sources B01, B03.

#### P4.17 · P4-11 · Contribution assise sur le produit brut des jeux

[Estimation ordre de grandeur] 14 Md€ de mises nettes des gains × 0,5 % dès 2028. Aucune taxe publicitaire nouvelle.

14 Md€ de produit brut des jeux × 0,005. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 0,881412 / 0,965510 / 0,993700.

Le pivot est inférieur de 0,1 Md€ au marché agréé de 2025. Test normatif de retour au niveau relatif de 2024 (13,7 ÷ 14,1) et, en stress, du recul de 11,3 % constaté sur les droits exclusifs du PMU. Le taux de collecte professionnel de 99,37 % sert de plafond. Le recul du secteur ne mesure pas une élasticité fiscale.

**Décision.** Isoler le produit taxable par jeu. Suivre les changements de taux de retour aux joueurs, les opérateurs non agréés et le transfert entre réseaux. Conserver la provision distincte sur les taxes existantes.

Sources B10, B11.

#### P4.18 · P4-11 · Abandon des amendes forfaitaires pour usage de cannabis

[Estimation ordre de grandeur] 200 000 actes × 80 % pour le cannabis × 500 € × 30 % de recouvrement en valeur. Perte dès 2030.

160000 forfaits annuels retirés × −0,00000015. Profil annuel de 0,0000 / 0,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

L’ANTAI compte 218 000 actes en 2025. La Cour mesure 34,6 % de paiements au stade forfaitaire avec l’ancien tarif. La conversion en valeur à 500 € reste incertaine, tout comme la fraction du cannabis. Le calcul conserve toute la perte centrale. Les échéances du dossier sont décalées d’un an.

**Décision.** Faire coïncider la perte et la bascule pénale. Réconcilier minorations, majorations, contestations et paiements au nouveau tarif. Les arriérés restent dans la référence.

Sources B06, B07, B08.

#### P4.19 · P4-11 · Érosion des prélèvements déjà assis sur les jeux

[Estimation ordre de grandeur] 25 M€ de produit déplacé × 40 % de prélèvements moyens perdus dès 2028.

0,025 Md€ de produit brut déplacé × −0,4. Profil annuel de 1,0000 / 1,0000 / 1,0000 / 1,0000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le transfert présumé représente 0,18 % du marché 2025. Le taux composite et les reports restent à reconstruire par jeu. On conserve ce coût du manifeste sur les prélèvements antérieurs, distinct du manque à gagner sur la seule surtaxe.

**Décision.** Liquider les prélèvements de référence par canal et neutraliser les reports entre jeux agréés. Si les reports excèdent cette réserve, réviser aussi la perte sur les prélèvements anciens.

Sources B10.

#### P4.20 · P4-12 · Contribution sur les transmissions cumulées depuis 2028

[Estimation ordre de grandeur] 5 000 bénéficiaires × 1 M€ de fraction nouvelle au-delà de 1 M€ × 5 %. Les 70 % du dossier ramènent le produit de 250 à 175 M€.

5 Md€ de tranches nettes nouvelles × 0,05. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Les prélèvements existants de 20,8 Md€ ne renseignent pas la somme des excédents par bénéficiaire depuis 2028. Assiette, démembrements, donations anticipées, plafonnement et imputations étrangères restent indéterminés. Aucune créance différée ne peut être retenue en base.

**Décision.** Constituer le registre prospectif, soustraire la fraction déjà taxée et contrôler les actifs à l’étranger. Distinguer droits constatés, reports de paiement et irrécouvrables.

Sources B23.

#### P4.21 · P4-12 · Érosion des droits de succession et de donation ordinaires

[Estimation ordre de grandeur] 5 000 bénéficiaires × 10 000 € de droits ordinaires perdus sur les transmissions réorganisées.

5000 bénéficiaires hypothétiques × −0,00001. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

La perte représente environ 0,24 % du produit des droits existants en 2024. C’est une provision du programme, sans estimation causale. Elle reste déduite malgré la mise à zéro du rendement de la contribution nouvelle.

**Décision.** Mesurer le calendrier des donations, l’usage des abattements et les transferts entre actifs. Ne pas déduire une seconde fois les mêmes droits des encaissements futurs.

Sources B23.

#### P4.22 · P4-13 · Redevance supplémentaire sur les produits phytosanitaires

[Estimation ordre de grandeur] 30 millions de kg après adaptation × 3 € par kg de majoration pondérée.

30 millions de kg après adaptation × 0,003. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

La cible représente 43 % des 70 100 tonnes de substances vendues en 2024. Les seules substances CMR pèsent environ 11 216 tonnes. Le recul de 14 % de leurs ventes et les changements de composition rendent fragile un taux moyen unique. La distribution par tarif et exonération manque.

**Décision.** Rapprocher kilogrammes et danger de chaque substance avec les déclarations de redevance. Contrôler achats anticipés, substitution et achats étrangers. Ni produit du méthane ni avantage de TVA.

Sources B28.

#### P4.23 · P4-13 · Perte de redevance pour pollutions diffuses existante

[Estimation ordre de grandeur] 2 millions de kg retirés de la base existante × 5 €/kg de droits moyens supposés.

2 millions de kg déplacés × −0,005. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 1,000000 / 1,000000 / 1,000000.

Le report testé représente 2,85 % des ventes nationales de substances en 2024. Le montant de 5 €/kg reste une hypothèse du dossier. La perte est conservée malgré le rejet du rendement nouveau.

**Décision.** Suivre les kilogrammes transférés vers une autre classe de danger et déduire le seul différentiel de droit existant lors de la révision.

Sources B28.

#### P4.24 · P4-15 · Contribution locale sur les nuitées de pointe

[Estimation ordre de grandeur] 60 bassins × 600 000 nuitées en pointe × 80 % d’éligibilité × 2 €. Le manifeste applique ensuite 93,75 % de maintien et recouvrement.

28,8 millions de nuitées supposées éligibles × 0,002. Profil annuel de 0,2000 / 0,4000 / 0,6000 / 0,8000 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Le volume initial de 36 millions représente 7,7 % des nuitées collectives nationales de 2025. L’enquête ne mesure ni les exonérations ni les dates de saturation et couvre un champ distinct des locations sur plateforme. Les élasticités du tourisme entrant ne renseignent pas la substitution entre bassins.

**Décision.** Contrôler les délibérations et les nuitées imposables déclarées par plateforme et hébergeur. Simuler les reports hors saison ou hors bassin et déduire la moindre taxe de séjour existante et la TVA perdue sur les nuitées disparues.

Sources B33, B21.

#### P4.25 · P4-17 · Prélèvements sur les rémunérations formalisées

[Estimation ordre de grandeur] 20 000 demandes × 60 % d’accords × 50 % d’additionnalité. En 2032, 6 000 × (80 % × 2 + 50 %) = 12 600 personnes-années. Appliquer 50 % de travail auparavant caché × 75 % de quotité × 80 % après substitution × 22 500 € × 25 %.

3780 ETP supplémentaires déclarés × 0,000005625. Profil annuel de 0,0476 / 0,1714 / 0,3714 / 0,6476 / 1,0000. Part conservée basse, centrale et haute de 0,000000 / 0,000000 / 0,000000.

Les 6 000 admissions nettes visées représentent 66 % des admissions exceptionnelles salariées de 2025. Ce rapprochement ne démontre ni l’additionnalité ni le salaire antérieurement dissimulé. Les cohortes cumulées donnent 600, 2 160, 4 680, 8 160 et 12 600 personnes-années. Les droits sociaux ouverts restent en dépense.

**Décision.** Suivre les rémunérations déclarées avant et après admission sur un groupe comparable, après allègements et non-recouvrement. Écarter les substitutions et tout chevauchement avec l’assiette patronale du thème 08.

Sources B34, B02.

### Conditions par échéance

#### critique_an1 · 8

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D006 | Garantir une maîtrise d'ouvrage communale et intercommunale compétente, une gouvernance des SPIC et une coordination opérationnelle entre collectivités, agences de l'eau et préfets. | Avant chaque marché, communes, intercommunalités et exploitants chiffrent les coûts complets par lot, le calendrier des équipements certifiés, les souscriptions fermes et le seuil d’équilibre. Vérifier la concession et l’absence de garantie de déficit implicite. | Réduire le nombre de lots et réviser les livraisons. Sur un équipement déjà payé, ne pas déduire une seconde fois la subvention en cas de retard de réception. |
| D007 | Organiser le comptage contradictoire des volumes d'irrigation, des restitutions et des consommations nettes, avec deux campagnes estivales à blanc avant perception. | Avant perception, agence de l'eau et représentants des irrigants rapprochent prélèvements et restitutions pendant deux campagnes estivales et instruisent les contestations. | Prolonger la liquidation à blanc et retirer le produit hydrique des crédits distribuables. |
| D008 | Démontrer la conformité européenne des aides aux réseaux de chaleur ou obtenir une décision préalable de compatibilité. | Avant attribution, l'autorité énergétique établit pour chaque régime son fondement, ses bénéficiaires et son intensité ou obtient une décision de compatibilité. | Suspendre la subvention concernée et revoir le plan d'investissement avec les souscripteurs. |
| D014 | Former une coalition européenne sur les filières critiques, les critères NZIA, la défense commerciale, le MACF et le régime des aides d'État applicable après 2026. | Avant engagements dépendant du cadre commun, le Gouvernement documente les partenaires, le mandat par instrument et les bases applicables après 2026. | Reporter les critères ou aides sans fondement et retirer les gains commerciaux subordonnés à la coalition. |
| D015 | Financer le solde annuel, fixer les plafonds d'engagement des garanties, valider leur qualification comptable et provisionner les scénarios de défauts simultanés. | Avant émission, Trésor et Budget font voter plafonds et crédits, documentent le classement comptable et testent plusieurs défauts simultanés. | Réduire le volume garanti au plafond couvert et différer les co-investissements sans financement. |
| D048 | Validation de l'assiette de contribution, du financement de l'extension des droits et des modalités de concours financiers aux départements. | Budget, départements et caisses vérifient le coût des tournées, le nombre de bénéficiaires et les frais déjà pris en charge. Voter la couverture de chaque cohorte et des renouvellements informatiques. | Recalculer le tarif d’extension, limiter les admissions nouvelles et saisir le Parlement du besoin des droits ouverts. |
| D068 | Créer un historique individuel prospectif sécurisé, rectifiable et compatible avec l'appariement des données fiscales, notariales et patrimoniales. | Avant liquidation, DGFiP, notariat et délégué à la protection des données valident base légale, identifiants, date de départ, sécurité et rectification contradictoire. | Différer le cumul individuel et exclure les transmissions non vérifiables du rendement prévu. |
| D095 | Définir une péréquation financée, garantir les crédits nécessaires aux droits obligatoires et vérifier les bases foncières, exonérations, plafonds et marges légales de taux avant tout vote. | Avant référendum, DGFiP et collectivités certifient bases, exonérations et marges légales. Budget finance péréquation et socle obligatoire même en cas de rejet. | Retirer du scrutin les engagements facultatifs infaisables et maintenir le financement distinct des droits obligatoires. |

#### structurelle_an2_3 · 16

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D022 | Établir des conventions volontaires attribuant clairement la maîtrise d'ouvrage, la propriété, l'exploitation et le financement de l'entretien des infrastructures. | Avant travaux, propriétaires, collectivités et Défense signent une convention volontaire nommant maître d'ouvrage, exploitant, payeur de l'entretien et détenteur de l'actif. | Retirer le tronçon sans responsable ou financement du programme de travaux duals. |
| D023 | Autoriser la majoration d'IR positif de 0,5 %, consolider les dépenses des administrations publiques et exclure les économies immobilières non certifiées. | Avant première tranche, Parlement et Budget valident la majoration sur IR positif et consolident les dépenses finales. Avant extension, faire certifier les annulations immobilières. | Limiter les corridors aux crédits disponibles et supprimer les extensions gagées sur une économie non certifiée. |
| D026 | Sécuriser la compatibilité du ciblage environnemental et social avec le marché intérieur, ainsi que le régime d'aides applicable aux entreprises après 2030. | Avant publication du barème et avant toute prolongation, Transports et affaires européennes documentent la proportionnalité, la non-discrimination et le fondement applicable à la date d'octroi. | Corriger le ciblage ou suspendre l'aide aux entreprises pour les cohortes dépourvues de base. |
| D033 | Mesurer les plus-values additionnelles avant d’ouvrir les droits à la baisse temporaire des DMTO et fiabiliser les déclarations d’occupation. | La DGFiP rapproche mutations et occupation, identifie le surplus des plus-values et vérifie la compensation départementale. Subordonner la réduction, de 3 % au plus, aux recettes déjà observées. | Écarter les biens insuffisamment identifiés et suspendre les ouvertures de droits sans recette préalable. Conserver la compensation des droits déjà ouverts. |
| D037 | Adopter la dérogation expresse à l'article 83 du CGI, déterminer la fiscalité cohérente des rentes et vérifier par extraction DSN les assiettes et affiliations effectivement additionnelles. Obtenir avant consolidation l’avis de classement de l’Insee, avec Eurostat si nécessaire, sur l’autonomie de chaque véhicule et le partage des risques. | Avant affiliation, vérifier autonomie de gestion et portage des risques. Obtenir l’analyse statistique du régime et faire voter le traitement de l’entrée et de la rente. Tester les doubles affiliations sur les déclarations sociales. | En l’absence de dérogation, inscrire 0,0648 de moindre impôt au centre. Si le régime est public, reprendre les actifs, flux et engagements sans présenter les cotisations brutes comme un gage net. |
| D038 | Sécuriser le financement pluriannuel du tutorat, des primes triennales et de la maintenance instrumentale, en vérifiant le coût employeur complet. | Avant extension, rapprocher programmes budgétaires, primes déjà promises et investissements communaux. Tester à échéance commune les acquis et vérifier les heures libérées après maintien des remplacements et des activités pédagogiques complémentaires. | Préserver le groupe de comparaison et les droits en cours. Ramener le nombre de places au minimum des capacités réelles et financées. |
| D047 | Amélioration de l'attractivité des métiers du domicile, rémunération et organisation des déplacements, gestion des horaires fractionnés et recrutement progressif d'environ 27 300 ETP au scénario central. | Par bassin, départements et branches reconstituent tournées, heures de prestation, déplacements et remplacements. Les 27 300 ETP arrondis correspondent aux heures de paie. Avec 1 400 heures opérationnelles par an, éprouver un besoin de 40 672 postes au domicile, plus 450 en accueil institutionnel et 1 500 de conseil. Rapprocher les permanences voisines avant ouverture. | Réduire les cohortes nouvelles, réserver la continuité des droits servis et rouvrir le dialogue salarial avant de promettre des heures supplémentaires. |
| D050 | Disposer d'une offre d'hébergement temporaire compatible avec les obligations judiciaires, les distances professionnelles et la protection des victimes. | Avant proposition au juge, SPIP et opérateur confirment adresse disponible, dates, distances à l'emploi et respect des mesures de protection des victimes. | Retirer cette place de l'offre judiciaire et présenter au juge les seules modalités matériellement réalisables. |
| D063 | Accords internationaux indispensables à la mise en vente après 2031. | Avant toute phase commerciale, Affaires étrangères et Justice produisent les actes internationaux et européens applicables, le cadre national et un compte distinct. La préparation licite peut se poursuivre. | Maintenir seulement la phase de prévention et de contrôle. Interdire l’ouverture commerciale et n’affecter aucune recette hypothétique. |
| D064 | Voter la compensation entre administrations et, à défaut de redéploiements, un gage résiduel sur l’IS brut. Rendement à actualiser et non acquis. | Avant extension, Budget et Santé font voter la répartition des crédits par administration. Imputer les gages vérifiés au compte unique du programme et solder la différence entre les flux annuels avant engagement. | Écarter le rendement hypothétique et différer les tranches nouvelles hors socle de soins jusqu’à la couverture des paiements. |
| D069 | Sécuriser la liquidation des prélèvements, les données d'éligibilité et le financement récurrent du besoin central de 0,760 Md€. | Avant perception et remises alimentaires, Agriculture, Budget et organismes liquidateurs testent les données, les droits à remise et le financement récurrent du solde. | Maintenir les campagnes non validées à blanc et limiter les extensions aux crédits financés. |
| D082 | Autoriser et organiser des conventions entre adhérents publics, répartir clairement les compétences, les propriétés d'actifs, les responsabilités opérationnelles et les engagements financiers. | Avant achat partagé, les adhérents publics valident l'habilitation à contracter et signent propriété, engagements financiers, astreintes, responsabilités de reprise et conditions de sortie. | Exclure les adhérents ou actifs sans convention et redimensionner le marché de secours. |
| D083 | Organiser la péréquation de l'État et les participations des membres, garantir le financement du fonctionnement et neutraliser les flux internes aux administrations dans le compte consolidé. | Avant adhésion, Budget et membres votent contributions et clé de péréquation, distinguent achats finaux et concours internes, financent les permanences. | Reporter les extensions non financées et éliminer les participations internes du total de dépenses finales. |
| D088 | Voter l'habilitation fiscale et reconstituer les nuitées-personnes de pointe imposables par catégorie, régime, exemption et niveau de recouvrabilité. | Avant délibération tarifaire, Parlement, collectivités et collecteurs reconstituent les nuitées par catégorie, exemption et saison, vérifient le recouvrement et autorisent le prélèvement. | Reporter la contribution et les investissements de saturation gagés sur son produit. |
| D096 | Qualifier le statut européen des territoires, vérifier les exemptions applicables à la date d'octroi des aides et accomplir les notifications requises avant mise à exécution. | Avant octroi, collectivité et services de l'État vérifient statut du territoire, exemption à la date d'aide, cumuls et décision européenne lorsque requise. | Différer uniquement les aides dépourvues de fondement et recalculer le financement du pacte. |
| D102 | Assurer l'accès aux données de déclaration sociale, aux règles d'allègement, aux capacités d'inspection et à la mesure des droits à retraite acquis. | Avant généralisation, Urssaf, inspection du travail et caisses de retraite établissent accès autorisés, capacité de contrôle et suivi des cotisations nettes et droits futurs par cohorte. | Écarter les recettes sociales non vérifiées et limiter l'extension aux dossiers contrôlables avec financement brut assuré. |

#### accompagnement · 6

| ID | Condition à réunir | Contrôle avant décision | Repli |
|---|---|---|---|
| D032 | Stratégie d'attractivité des villes moyennes et gestion coordonnée des résidences secondaires littorales. | Avant objectifs de réallocation, collectivités et services logement-tourisme arrêtent les baux mobilisables sur le littoral et les emplois, services et dessertes des villes d'accueil. | Réduire les objectifs aux déménagements plausibles et suspendre les incitations sans destination résidentielle viable. |
| D055 | Définir les protocoles de transmission, d'articulation des enquêtes administratives et judiciaires, de préservation des preuves et de traitement des faits graves. | Avant ouverture des permanences, autorité indépendante et autorités judiciaires compétentes arrêtent le protocole de saisine, conservation, transmission urgente et suivi des suites. | Reporter le nouveau circuit commun et transmettre les cas graves par les voies juridiquement établies. |
| D056 | Garantir la traçabilité des demandes, l'intégrité des pièces, le contrôle des accès et le respect des durées légales de conservation pour chaque catégorie de données. | Avant collecte, autorité de contrôle et responsable de traitement valident le registre des accès, les délais de conservation, l'intégrité et les essais de restitution et d'effacement. | Suspendre la nouvelle collecte pour les catégories non validées et maintenir un dépôt recevable par le circuit existant. |
| D087 | Disposer de données légalement accessibles sur l'usage antérieur des biens, les logements vacants, les ventes, les baux annuels et la tension résidentielle réelle dans chaque zone. | Avant zonage, collectivités et DGFiP documentent les accès autorisés, rapprochent usage antérieur, vacance, ventes et baux, puis instruisent les erreurs de classement. | Retirer les zones ou catégories insuffisamment documentées et suspendre les restrictions correspondantes. |
| D103 | Mettre en place des rapprochements de données juridiquement autorisés avec habilitations distinctes pour le séjour, l'inspection et le recouvrement. | Avant appariement, responsables des trois traitements et délégués à la protection des données établissent bases légales, finalités, accès distincts, journalisation et recours. | Suspendre l'appariement et poursuivre uniquement les instructions individuelles réalisables par des échanges autorisés. |
| D105 | Identifier les utilisateurs, fournisseurs amont, composants critiques, installations d'essai existantes et possibilités de qualification industrielle indépendante. | Avant financement d'essais, Industrie, utilisateurs et évaluateur indépendant cartographient composants, fournisseurs de rang supérieur, installations disponibles, réservations et critères de substitution. | Écarter les sources partageant la dépendance critique, reporter les essais redondants et retirer la capacité de remplacement non démontrée. |

## Références primaires et repères de calcul

Les identifiants sont stables à l’intérieur du registre. Plusieurs repères du même document peuvent étayer des opérations différentes. L’audit HTTP regroupe leurs URL hors fragment.

- [S01 — Assemblée nationale, projet de loi de finances pour 2027, texte adopté en nouvelle lecture n° 410 du 16 décembre, article liminaire, pages 3 et 4, 2026](https://www.assemblee-nationale.fr/dyn/17/textes/l17t0410_texte-adopte-provisoire.pdf#page=3)
- [S02 — Haut Conseil des finances publiques, avis 2026-7 du 17 décembre sur les prévisions révisées, tableaux 6 et 7, annexes 1 et 2, 2026](https://www.hcfp.fr/sites/default/files/2026-12/Avis%20HCFP%202026-7%20-%20R%C3%A9v.%20PLF-PLFSS%202027_0.pdf#page=1)
- [S03 — Agence France Trésor, indice TEC 10 et historique quotidien de décembre, 2026](https://www.aft.gouv.fr/fr/tec-10-du-jour)
- [S04 — Deutsche Bundesbank, courbe quotidienne zéro coupon des emprunts fédéraux, observation du 21 décembre et contrôle au 22, page 1, 2026](https://www.bundesbank.de/resource/blob/650724/5eb3fb4ed6837c1461e9fb041d97a02b/472B63F073F071307366337C94F8C870/zsbwp-data.pdf#page=1)
- [S05 — Agence France Trésor, programme indicatif de financement 2027, rappel des émissions 2026, 2026](https://www.aft.gouv.fr/fr/programme-indicatif-financement-letat)
- [S06 — Agence France Trésor, budget de l’État, présentation initiale du financement 2027, 2026](https://www.aft.gouv.fr/fr/budget-etat?trk=article-ssr-frontend-pulse_little-text-block)
- [S07 — Conseil de l’Union européenne, recommandation du 21 janvier approuvant le plan français, annexe I, 2025](https://eur-lex.europa.eu/legal-content/FR/TXT/PDF/?uri=OJ%3AC_202500659#page=16)
- [S08 — Commission européenne, communication COM(2025) 951, suivi de la procédure de déficit excessif française, 2025](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX%3A52025DC0951)
- [S09 — Eurostat, National accounts — an overview, critères de déficit et de dette, consultation 2026, 2026](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=National_accounts_-_an_overview)
- [S10 — Eurostat, procédure concernant les déficits excessifs, définitions du B.9 et de la dette consolidée, notification d’octobre, 2026](https://ec.europa.eu/eurostat/web/government-finance-statistics/excessive-deficit-procedure)
- [S11 — Eurostat, Manual on Government Deficit and Debt, édition 2022, chapitre 3.2 sur les injections de capital, 2022](https://ec.europa.eu/eurostat/documents/3859598/16029761/KS-GQ-23-002-EN-N.pdf#page=167)
- [S12 — Eurostat, SEC 2010, chapitre 20, comptes des administrations publiques, notamment paragraphes 20.255 à 20.257, consultation 2026, 2026](https://ec.europa.eu/eurostat/esa2010/chapter/view/20/)
- [S13 — Direction générale du Trésor et Insee, modèle Mésange réestimé, document de travail 2017/04, variante investissement public, 2017](https://www.tresor.economie.gouv.fr/Articles/6a2dad15-9ce3-4cdd-986d-857cb6dfb75c/files/1905c60b-391d-4389-a1b5-ee103895cb73#page=104)
- [S14 — Direction générale du Trésor et Insee, modèle Mésange réestimé, document de travail 2017/04, variante composite de dépense publique, 2017](https://www.tresor.economie.gouv.fr/Articles/6a2dad15-9ce3-4cdd-986d-857cb6dfb75c/files/1905c60b-391d-4389-a1b5-ee103895cb73#page=107)
- [S15 — Direction générale du Trésor, présentation du module Mésange Vert, investissement générique et émissions induites, 2024](https://www.tresor.economie.gouv.fr/Articles/7b1004b8-1182-4ec9-b01d-3c386e6be026/files/a1ce02b3-f58e-470b-8506-e55ae6616647#page=27)
- [S16 — Insee, Insee Première n° 1756, contenu en valeur ajoutée française et importée de la consommation des ménages, figure 1, 2019](https://www.insee.fr/fr/statistiques/4166056?sommaire=4167500)
- [S17 — Insee, Note de conjoncture de juin, décomposition du contenu direct et indirect en importations, annexe méthodologique, 2018](https://www.insee.fr/fr/statistiques/fichier/3567845/062018_ndc.pdf#page=56)
- [S18 — Banque de France, Stat Info, balance des paiements française d’octobre, publication de décembre, 2026](https://www.banque-france.fr/system/files/webstats/Balance_des_paiements_202610_20261207/FR_Stat_Info_Balance_des_paiements_de_la_France_202610.pdf#page=1)
- [S19 — Banque de France, balance des paiements de la France, octobre, 2026](https://www.banque-france.fr/index.php/fr/statistiques/balance-des-paiements/balance-des-paiements-de-la-france-2026-10)
- [S20 — Légifrance, loi n° 2024-1039 du 19 novembre, article 7 sur les meublés de tourisme, 2024](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050613957/)
- [S21 — Légifrance, CGI, article 1406 bis créé par l’article 108 de la loi de finances pour 2026, taxe sur la vacance des locaux d’habitation, 2026](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000053536221/2026-03-08)
- [S22 — Légifrance, décret n° 2024-304 du 2 avril, notice sur la prorogation du prêt à taux zéro, 2024](https://www.legifrance.gouv.fr/eli/decret/2024/4/2/TREL2403702D/jo/texte)
- [S23 — Légifrance, décret n° 2025-299 du 29 mars, extension du prêt à taux zéro et échéance des conditions élargies, 2025](https://www.legifrance.gouv.fr/eli/decret/2025/3/29/ATDL2504489D/jo/texte)
- [S24 — Légifrance, code de la construction et de l’habitation, article L441-3, bénéficiaire du supplément de loyer de solidarité, version applicable depuis juillet 2024, 2024](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048853505)
- [S25 — Assemblée nationale, projet de loi de finances pour 2027, texte adopté en lecture définitive n° 413 du 18 décembre, article liminaire, p. 3–4, 2026](https://www.assemblee-nationale.fr/dyn/17/textes/l17t0413_texte-adopte-provisoire.pdf#page=3)
- [S26 — DGFiP Statistiques n° 53, impôt sur les revenus 2025, novembre, p. 1 et tableau 1 p. 3, 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/0_publications/dgfip_statistiques/2026/num53_11/dgfip_stat_53_ir_2025.pdf#page=3)
- [S27 — DGFiP, déclarations nationales 2042, millésime des revenus 2024, cases 2DC et 2TR, extraction du 23 décembre 2026, 2026](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/ir-declarations-2042-nat/records?where=nom%20in%20%28%272DC%27%2C%272TR%27%2C%272TS%27%2C%272FU%27%29%20AND%20annee%20%3E%3D%20%272024%27&limit=20)
- [S28 — Haut-commissariat à la stratégie et au plan, Les aides aux entreprises en France, note d’analyse 157, subventions 2023, p. 1 et 10, 2025](https://www.strategie-plan.gouv.fr/files/files/Publications/2025/2025-07-17%20-%20NA%20157%20-%20Aides%20aux%20entreprises/HCSP-2025-NA157-Aides-entreprises-18juillet12h.pdf#page=10)
- [S29 — DGCL, Chiffres clés des collectivités locales, p. 8, comptes de gestion DGFiP, budgets principaux 2025, 2026](https://www.collectivites-locales.gouv.fr/files/files/Etudes-et-statistiques/DESL/2026/Chiffres-cle%CC%81s%20des%20CL%202026.pdf#page=8)
- [S30 — Commission européenne, révision du règlement général d’exemption par catégorie et calendrier du règlement (UE) 2026/2814, 2026](https://competition-policy.ec.europa.eu/state-aid/gber-review_en)
- [S31 — Service des données et études statistiques, prix du gaz et de l’électricité au premier semestre 2026, prix des entreprises hors TVA par tranche, 2026](https://www.statistiques.developpement-durable.gouv.fr/prix-du-gaz-et-de-lelectricite-au-premier-semestre-2026)
- [S32 — Insee, comptes nationaux base 2020, fiche méthodologique n° 8, enregistrement des crédits d’impôt, p. 1–3, 2024](https://www.insee.fr/fr/metadonnees/source/fichier/fichemethodo8_B2020_credit_impots.pdf#page=2)
- [S33 — DGFiP, BOI-BIC-RICI-10-180-40 du 3 juillet, utilisation du crédit d’impôt au titre des investissements dans l’industrie verte, 2024](https://bofip.impots.gouv.fr/export/pdf/356943#page=4)
- [S34 — DREES, Les retraités et les retraites, fiche 05, tableau 3 et graphique 4a, échantillon interrégimes fin 2020, pages imprimées 59 et 63, 2026](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2026-10/Les%20retrait%C3%A9s%20et%20les%20retraites%20-%20%C3%89dition%202026.pdf#page=60)
- [S35 — France Travail, Statistiques et indicateurs n° 26.017, durée des formations selon le financement et l’obligation d’emploi, tableau 2, 2026](https://www.francetravail.org/files/live/sites/peorg/files/documents/Statistiques-et-analyses/S%26I/si_26.017_de_beneficiaires_reconnaissance_handicap_en_2025.pdf#page=7)
- [S36 — Unédic, allocation de retour à l’emploi pendant une formation, durée des droits et complément de fin de formation, actualisation du 5 octobre, 2026](https://factuel.unedic.org/la-reglementation/fiches-thematiques/allocation-daide-au-retour-lemploi-formation-are-f)
- [S37 — Ministère de l’Économie, données essentielles de la commande publique, ensemble de maintenance HM430, lots de travaux 2621364, 2617799, 2617789 et 2617784, 2024–2025](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2213000457500010%22+and+id+in+%28%222621364%22%2C%222617799%22%2C%222617789%22%2C%222617784%22%29)
- [S38 — Ministère de l’Économie, données essentielles de la commande publique, formation à la maintenance industrielle, lot 4, Auvergne-Rhône-Alpes, 2026](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2282422814200017%22+and+id%3D%2226-1152835-4%22)
- [S39 — Ministère de l’Économie, données essentielles de la commande publique, contrôle de conformité en laboratoire, équipements de recharge, marché 2853807, 2025](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2213000207400016%22+and+id%3D%222853807%22)
- [S40 — Ministère de l’Économie, données essentielles de la commande publique, migration de données de la branche recouvrement, marché 2856587, 2025](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2218003501600054%22+and+id%3D%222856587%22)
- [S41 — Ministère de l’Économie, données essentielles de la commande publique, banc d’essais mécaniques, installation, pilotage et formation, marché 2959658, 2025](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2213001342800011%22+and+id%3D%222959658%22)
- [S42 — Ministère de l’Économie, données essentielles de la commande publique, métrologie et cartographie des enceintes thermiques, marché 2024S03627, 2024](https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/decp-2022-marches-valides/records?select=id%2Cacheteur_id%2Cdatenotification%2Cobjet%2Cmontant%2Cdureemois%2Ctechniques&where=acheteur_id%3D%2213000501000033%22+and+id%3D%222024S03627%22)
- [N01 — Agence France Trésor, Bulletin mensuel 438, novembre, p. 3, 5 et 6. Fin octobre, 2 921 Md€ négociables dont 216 de court terme, durée de vie moyenne de 8 ans et 139 jours. Échéances 2028 à 2032 reprises au milliard près dans le texte et à l’euro dans le calcul., 2026](https://www.aft.gouv.fr/files/medias-aft/7_Publications/7.2_BM/438_Bulletin_mensuel_novembre_2026.pdf)
- [N02 — Direction de la Sécurité sociale, Rapport d’évaluation du financement, indicateur 1.4.1. Valeur du point de CSG en 2025 de 17,9 Md€, dont 67,1 % au titre de l’activité. Les exonérations sont rajoutées pour construire l’indicateur., 2026](https://evaluation.securite-sociale.fr/home/financement/1-4-1-valeur-du-point-de-csg-et.html)
- [N03 — Cour des comptes, Les retraites, 24 novembre, tableau 7 p. 31. Sous-indexer les pensions de base d’un point une année représente environ 3 Md€ 2026 à un et trois ans, 2,5 à six ans. Le tableau est une sensibilité du système de retraite., 2026](https://www.ccomptes.fr/sites/default/files/2026-11/20261124-note-thematique-Retraites.pdf)
- [N04 — Conseil des prélèvements obligatoires, La place de la TVA dans les finances publiques, rapport particulier 2, tableau 14 p. 25. Pour trois points au taux normal, simulation sur ménages avec transmission de 80 %. Surcoût fiscal direct de 11,7 Md€, gain des APU de 9,9 après interactions. Dépenses induites de 0,8 + 2,5 + 1,1 et rentrées de 1,9 + 0,7., 2023](https://www.ccomptes.fr/system/files/2023-02/20230209-TVA-rapport-particulier-2.pdf)
- [N07 — Direction générale du Trésor, Trésor-Éco 371, Analyse de la composition des recettes de TVA, tableaux 1 et 2 p. 4–5. Comptes 2022 actualisés à 2025. Un point au taux normal de 20 % apporte 8,9 Md€ bruts et 7,5 nets de la TVA supportée par les administrations, avant réaction des agents., 2025](https://www.tresor.economie.gouv.fr/Articles/c462ac7f-76db-4c33-9bb3-dcc6886ed898/files/f4d0d1ac-fc61-4cf3-ab3f-094385b218bd)
- [N08 — Insee, Cabannes, Houdré et Landais, Réaction du revenu imposable à la taxation, Économie et Statistique 467–468. Données françaises 1997–2004. Élasticité au taux marginal de rétention de 0,02 en moyenne, 0,31 pour le dernier décile. Pas d’identification propre à la CSG., 2014](https://www.insee.fr/fr/statistiques/2122577?sommaire=1377956)
- [N11 — Conseil de l’Union européenne, Recommandation du 21 janvier sur les déficits excessifs. Pour la France, correction attendue en 2029. Les plafonds annuels sont distincts du seuil de déficit., 2025](https://www.consilium.europa.eu/fr/press/press-releases/2025/01/21/stability-and-growth-pact-council-adopts-recommendations-to-countries-under-excessive-deficit-procedure/)
- [N12 — Commission européenne, Avis C(2026) 9506 sur le projet de budget français, § 21. Avant la lecture définitive, déficit prévu de 5,4 % et dette de 122,1 % du PIB en 2027. L’évaluation portait sur le projet et demeure entourée d’incertitudes., 2026](https://economy-finance.ec.europa.eu/document/download/d9859437-3474-40c0-a9a9-3c4924ee7601_en?filename=C_2026_9506_1_EN_France_v2.pdf)
- [N13 — Commission européenne, SWD(2026) 1050, statistiques budgétaires d’automne, France, tableau 10.5 p. 42. 2027, base primaire nationale avant recettes discrétionnaires de 1 698,9 Md€, variation des mesures de recettes de 13,3, progression nette de 1,1 % et compte cumulé projeté de −9,0 Md€., 2026](https://economy-finance.ec.europa.eu/document/download/4ede7294-2ec4-480b-86d6-66929aa55626_en?filename=SWD_2026_1050_1_EN_Fiscal-tables_v1.pdf)
- [N15 — Commission européenne, Prévisions économiques d’automne pour la France. Croissance en volume de 0,4 / 0,6 / 1,4 % pour 2026–2028. 2028 est une projection à politique inchangée., 2026](https://economy-finance.ec.europa.eu/economic-surveillance-eu-member-states/country-pages-including-country-reports/france/economic-forecast-france_en)
- [N16 — Union européenne, Règlement 2024/1263, art. 2, 14 et 15. La période ordinaire d’ajustement de quatre ans peut être prolongée de trois ans sous conditions. Un nouveau gouvernement peut présenter un plan révisé. Un nouveau plafond ne résulte pas de sa seule présentation., 2024](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX%3A32024R1263)
- [N17 — Légifrance, Code de la sécurité sociale, chapitre 6, article L. 136-8, version au 1er octobre. Taux de référence de 9,2 % pour la contribution d’activité visée au L. 136-1. Le supplément proposé exigerait un texte spécifique., 2026](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006073189/LEGISCTA000006156362/2026-10-01/)
- [N18 — Légifrance, Code de la sécurité sociale, article L. 161-23-1. Revalorisation au 1er janvier des pensions des régimes visés par renvoi à L. 161-25. Dérogation à voter, régime par régime., 2026](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006073189/LEGISCTA000006194417/2026-06-27)
- [N20 — Assemblée nationale, PLFSS 2027, texte adopté n° 412 du 18 décembre, p. 127. Hypothèses de progression moyenne des pensions de 1,8 % en 2027, 2,5 % en 2028 puis 1,8 % en 2029 et 2030. Ni exécution ni promesse de rendement., 2026](https://www.assemblee-nationale.fr/dyn/17/textes/l17t0412_texte-adopte-provisoire.pdf)
- [N21 — Commission des comptes de la Sécurité sociale, Comptes de juin, p. 25. Revalorisation de 0,3 % en 2019, puis différenciation en 2020 selon le montant perçu. Le précédent confirme l’instrument, sans prouver sa reconduction sur cinq ans., 2020](https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/CCSS/2020/RAPPORT%20CCSS%20JUIN%202020.pdf)
- [N22 — Insee, André et Biotteau, Effets de moyen terme d’une hausse de TVA, annexes méthodologiques, p. 3–4. Transmission centrale de 0,8 des hausses aux prix. Les transferts et les pensions de base suivent les mécanismes d’indexation modélisés., 2021](https://www.insee.fr/fr/statistiques/fichier/5347200/ES-522-523_Andre-Biotteau_Annexes_en_ligne.pdf)
- [N24 — Direction de la Sécurité sociale, Rapport d’évaluation des retraites, indicateur 1.3. Les régimes de base servent 297,8 Md€ en 2025. Point de comparaison pour la simulation de la Cour, hors retraites complémentaires., 2026](https://evaluation.securite-sociale.fr/home/retraite/1-2-depenses-de-retraite-par-reg.html)
- [N25 — DGFiP, Détermination du taux d’imposition au barème progressif. Exemple de tranches d’IR à 11 et 30 %. Il ne donne pas les taux marginaux moyens des retraités ou des actifs., 2025](https://www.impots.gouv.fr/particulier/questions/comment-calculer-mon-taux-dimposition-dapres-le-bareme-progressif-de-limpot)
- [N26 — Assurance retraite, Prélèvements sociaux sur les pensions, consultation de décembre. CSG de 3,8 à 8,3 % hors exonération, Casa de 0,3 % aux deux taux de CSG les plus élevés. Vérifier les changements de seuil et le décalage sur le revenu fiscal de référence., 2026](https://www.lassuranceretraite.fr/portail-info/portail-info/home/retraite/paiements-retraite/prelevements-sociaux-retraite.html)
- [A01 — DGFiP, Accise sur les gaz naturels, déclarations 2040-TIC. Onglets 2024 et 2025, cellule C12. Les volumes à tarif normal passent de 225,8 à 212,3 TWh. En 2025, D12 indique 3 457,4 M€ dus, G12 et K12 isolent 59,4 TWh à tarif réduit et 76,5 exonérés., 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/1_statistiques/2_impots_professionnels/tic_tgap/ticgn.xlsx)
- [A02 — DGFiP, Accise sur l’électricité, déclarations 2040-TIC. Onglet 2025, C12, J12 et N12. Les déclarations au 30 juin 2026 portent sur 345 TWh aux tarifs normaux, 53,1 à taux réduit et 36,2 exonérés., 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/1_statistiques/2_impots_professionnels/tic_tgap/ticfe.xlsx)
- [A03 — Direction générale du Trésor, Les enjeux économiques de la transition vers la neutralité carbone, rapport intermédiaire. Page 119, études citées en notes 111 et 112. La demande française d’énergie du logement présente une élasticité de −0,20 à −0,35 à court terme. La méta-analyse internationale donne −0,60 à long terme pour les ménages., 2023](https://www.vie-publique.fr/files/rapport/pdf/292561.pdf)
- [A04 — SDES, Prix du gaz naturel en France et dans l’Union européenne en 2025. Synthèse. En 2025, le gaz coûte 141,4 €/MWh PCS TTC aux ménages et 65,7 €/MWh PCS hors TVA aux entreprises., 2026](https://www.statistiques.developpement-durable.gouv.fr/prix-du-gaz-naturel-en-france-et-dans-lunion-europeenne-en-2025)
- [A05 — SDES et Citepa, Chiffres clés du climat, panorama français des gaz à effet de serre. Tableau par secteur et gaz. En 2025, les bâtiments résidentiels et tertiaires émettent 45,4 Mt de CO₂, tous gaz confondus 54,9 Mt éq. CO₂. Les transports représentent 123 Mt éq. CO₂., 2026](https://www.statistiques.developpement-durable.gouv.fr/edition-numerique/chiffres-cles-du-climat/fr/10-panorama-francais-des-gaz-a)
- [A06 — SDES et Citepa, Chiffres clés du climat, émissions de GES des transports. Répartition par mode. La route représente 94 % des émissions des transports intérieurs en 2025, avec un recul de 2,1 % sur un an., 2026](https://www.statistiques.developpement-durable.gouv.fr/edition-numerique/chiffres-cles-du-climat/fr/12-emissions-de-ges-des-transports)
- [A07 — Conseil des prélèvements obligatoires, Quel avenir pour la fiscalité de l’énergie ?. Développement précédant les notes 42 à 44. Élasticité française de la consommation de carburant au prix TTC de −0,2 à −0,4. Le CPO teste −0,3 sur un gazole à 1,62 €/L en 2025., 2026](https://www.ccomptes.fr/sites/default/files/2026-06/20260603-Quel-avenir-pour-la-fiscalite-de-l-energie.pdf)
- [A08 — DGFiP, Remboursements d’accise des taxis et transporteurs. Tableau du transport de marchandises, ligne du 1er janvier 2026. Le remboursement sur le gazole est de 15,56 €/hl dans le cas général et de 14,21 €/hl en Corse., 2026](https://www.impots.gouv.fr/accise-sur-les-produits-petroliers-ex-ticpe-remboursements-des-taxis-et-transporteurs)
- [A09 — Sénat, commission des finances, PLF 2027, conditions générales de l’équilibre financier, tome II. Tarif réduit des véhicules routiers de transport de marchandises, commentaire de l’article L. 312-53 du CIBS et note 863. Coût prévisionnel de 1 306 M€ en 2027, pour 33 271 entreprises., 2026](https://www.senat.fr/rap/l26-156-21/l26-156-21_mono.html)
- [A10 — SDES, L’eau en France, ressource et utilisation. Section « Eau prélevée et eau consommée ». De 2010 à 2020, moyenne annuelle nette de 4,1 milliards de m³ en métropole, dont 58 % en agriculture, 12 % pour le refroidissement et 4 % dans l’industrie., 2023](https://www.statistiques.developpement-durable.gouv.fr/leau-en-france-ressource-et-utilisation-synthese-des-connaissances-en-2023)
- [A11 — Ministère de la Transition écologique, Marchés du carbone, SEQE-UE 2. Présentation du périmètre. Démarrage en 2028 pour le CO₂ fossile de la route, du bâtiment, de la construction et de la petite industrie., 2026](https://www.ecologie.gouv.fr/politiques-publiques/marches-du-carbone-seqe-ue-2)
- [A12 — Conseil des prélèvements obligatoires, Tracer un cadre fiscal et social pluriannuel pour l’industrie française. Pages 89, 108 et 143 du PDF. Exonération salariale des heures supplémentaires estimée à 2,48 Md€ en 2025. CIR des filiales à 95 % ou plus, simulation de 470 M€ en 2019 actualisée à 569 M€ en 2025., 2025](https://www.ccomptes.fr/sites/default/files/2025-09/20250922-Tracer-cadre-fiscal-et-social-pluriannuel-pour-industrie-francaise.pdf)
- [A13 — EDF, Extension des contrats d’allocation de production nucléaire. Communiqué sur les livraisons à partir de 2027. Offre de 1 800 MW, correspondant à 10,6 TWh par an si le parc produit 360 TWh. Les contrats comportent une avance initiale., 2025](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/edf-elargit-le-perimetre-des-acteurs-eligibles-aux-contrats-d-allocation-de-production-nucleaire-capn)
- [A14 — Direction du Budget, PLF 2027, bilan des relations financières entre l’État et la protection sociale. Page 47 du PDF, ligne C3S affectée à la CNAV. Exécution de 5 337 M€ en 2025, puis prévisions nominales de 5 364 et 5 466 M€ pour 2026 et 2027., 2026](https://www.budget.gouv.fr/documentation/file-download/34477)
- [A15 — Banque de France, Plan d’épargne en actions en 2025. Tableau de composition au 31 décembre 2025. Versements annuels de 9 959 M€ sur les PEA et de 422 M€ sur les PEA-PME, dont le nombre atteint 298 916 en fin d’année., 2026](https://www.banque-france.fr/fr/statistiques/epargne/plan-depargne-en-actions-2025)
- [A16 — MESRE, DGRI, Le crédit d’impôt recherche en 2023, données provisoires. Pages 2 et 3. Recherche seule, 25 153 M€ de dépenses et 7 318 M€ de créances. Au-delà de 100 M€, 21 déclarants individuels. Après intégration fiscale, 33 bénéficiaires atteignent le seuil et représentent 27 % des dépenses., 2025](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2025-12/le-cr-dit-d-imp-t-recherche-en-2023---provisoire-38761.pdf)
- [A17 — Sénat, auteurs de l’amendement I-2014, PLF 2027, suppression de la tranche à 5 % du CIR. Exposé des motifs. Les auteurs avancent un coût annuel de 400 M€ au-dessus de 100 M€ pour une vingtaine de groupes. Ce chiffrage parlementaire est contesté dans le calcul., 2026](https://www.senat.fr/enseance/2026-2027/155/Amdt_I-2014.html)
- [A18 — DARES, L’apprentissage en 2024. Graphiques 1 et 3. Sur 889 400 contrats entrés en 2024, 21 % préparent une certification de niveau bac + 5 ou plus, niveaux 7 et 8 réunis., 2026](https://dares.travail-emploi.gouv.fr/sites/default/files/d724dea796477dfd0273350e9c9c0d64/DR_Apprentissage_2024.pdf)
- [A19 — France compétences, Rapport sur l’usage des fonds de la formation professionnelle, édition 2025. Figure 5 sur les coûts par niveau de formation. Le coût de revient d’un apprenti de niveau 7 en 2024 atteint 9 439 €, toutes spécialités confondues., 2026](https://www.francecompetences.fr/app/uploads/2026/02/RUF25_VF.pdf)
- [A20 — ANCT et Direction générale des entreprises, Territoires d’industrie, bilan à un an de la deuxième phase. Témoignage de la Banque des Territoires. Plus de 6 000 ha identifiés par France Foncier +. Les sites clés en main visent 3 000 nouveaux hectares., 2024](https://www.entreprises.gouv.fr/files/files/presse/2025/territoires-industrie-bilan-1-an-temps-2.pdf)
- [A21 — Bpifrance, Bilan d’activité 2025. Synthèse de l’activité de garantie. Environ 10 Md€ de prêts ou investissements garantis en 2025 pour plus de 71 000 entreprises, soit une progression de 9,5 %., 2026](https://presse.bpifrance.fr/bilan-dactivite-2025-activite-record-72-milliards-deuros-injectes-dans-leconomie-creation-de-valeur-13-milliard-deuros/?lang=fra)
- [A22 — DGFiP, DGFiP Statistiques n° 53, impôt sur le revenu de 2025. Page 1 et tableaux 3 et 4. Impôt net provisoire de 92,6 Md€, dont 1,4 de CEHR et 0,6 de CDHR. L’impôt hors barème baisse de 1,8 Md€ et les non-imposés bénéficient de 4,2 Md€ de crédits., 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/0_publications/dgfip_statistiques/2026/num53_11/dgfip_stat_53_ir_2025.pdf)
- [A23 — Direction du Budget et DGFiP, Rapport annuel de performances 2024, programme 156. Page 13 du PDF, indicateurs de recouvrement. En 2024, 99,39 % pour le prélèvement à la source, 98,55 % pour les impôts des particuliers hors PAS et 99,28 % pour les professionnels hors contrôle., 2025](https://www.budget.gouv.fr/documentation/file-download/29411)
- [A24 — SDES, Bilan annuel des transports en 2025. Section 7.1, parcours moyens et circulation routière. Les poids lourds français parcourent 25,2 milliards de km en métropole et les étrangers 10,8. Moyennes annuelles des voitures et utilitaires légers français de 11 623 et 12 878 km., 2026](https://www.statistiques.developpement-durable.gouv.fr/media/9883/download?inline=)
- [A25 — Ville de Paris, Comment se sont déplacés les Parisiens en 2025 ?. Rubrique « Boulevard périphérique ». La circulation diminue de 4,3 % en 2025 sur un an et de 20 % depuis 2002. Le comptage sur axe ne mesure pas les entrées payantes., 2026](https://www.paris.fr/pages/comment-se-sont-deplaces-les-parisiens-en-2025-35425)
- [A26 — DGFiP, DGFiP Statistiques n° 45, impôt sur la fortune immobilière en 2025. Page 1 et tableau 1. Les 193 600 foyers imposables en 2025 acquittent 2,3 Md€ sur un patrimoine net déclaré de 493 Md€, après règles propres à l’IFI., 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/0_publications/dgfip_statistiques/2026/num45_04/dgfip_stat_45_ifi_2025.pdf)
- [A27 — SDES, Enquête sur le prix des terrains à bâtir en 2025. Page 1, terrains achetés pour une maison individuelle. Le prix moyen atteint 93 400 €, soit 106 €/m², en recul de 2,7 % par terrain sur un an., 2026](https://www.statistiques.developpement-durable.gouv.fr/media/9952/download?inline=)
- [A28 — Ministère chargé du logement, Bail réel solidaire, foncier et bâti. Bilan au 1er janvier 2026. Les 219 agréments d’organismes fonciers solidaires concernent 189 structures. La redevance dépend des conditions d’acquisition et du montage économique., 2026](https://amenagement-durable.ecologie.gouv.fr/bail-reel-solidaire)
- [A29 — Sénat, commission des finances, PLF 2027, logement et ville, programme 109. Section C. Les aides personnelles couvriraient 5,6 millions de ménages en 2027. Le nouveau gel envisagé économiserait 101 M€ cette année-là puis 404 M€ en 2028. En 2024, 83,5 % des ménages locataires concernés ont un revenu imposable sous le SMIC., 2026](https://www.senat.fr/rap/l26-156-35-1/l26-156-35-112.html)
- [A30 — Anah, Les chiffres clés de 2025 au service des ménages. Tableaux de la section « Rénovation énergétique ». En 2025, 307 731 logements rénovés, 3,81 Md€ d’aides et 120 306 rénovations d’ampleur. Aides moyennes de 3 203 € par geste, 40 429 € en parcours accompagné et 12 001 € en copropriété., 2026](https://www.anah.gouv.fr/action/chiffres-cles-2025-menages)
- [A31 — Direction du Budget, PLF 2027, efficacité des dépenses fiscales en faveur du logement. Page 11, mesure 730502, ex-730213, et notes 2 et 3. Le taux de 10 % sur les travaux légers coûte à l’État 2 250 M€ en 2025 après transferts et 2 300 M€ prévus en 2026. Les travaux énergétiques à 5,5 % en sont exclus., 2026](https://www.budget.gouv.fr/documentation/file-download/34447)
- [A32 — Direction de l’information légale et administrative, Investissement locatif Relance logement, dispositif Jeanbrun. Rubriques « Conditions » et « Amortissement ». Investissement jusqu’au 31 décembre 2028 et engagement sur neuf ans. Pour le neuf intermédiaire, amortissement de 3,5 % hors les 20 % de terrain forfaitaires., 2026](https://www.service-public.gouv.fr/particuliers/vosdroits/F39735)
- [A33 — DGFiP, Fiscalité des plus-values immobilières en cas de vente. Fiche actualisée le 7 juillet 2026. Le taux d’impôt sur le revenu est de 19 % sur les plus-values imposables. Une résidence secondaire peut être exonérée sous conditions., 2026](https://www.impots.gouv.fr/particulier/questions/je-vends-mon-bien-immobilier-vais-je-payer-de-la-plus-value-immobiliere)
- [A34 — DGFiP, Délibérations communales de majoration de taxe d’habitation sur les résidences secondaires. Tableau de répartition des taux. Sur 3 690 communes éligibles, 1 628 appliquent la majoration en 2025, au taux moyen de 41,4 %., 2025](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/data_colloc/analyse_fdl/2025/dgfip_deliberations_2025_thrs_com.pdf)
- [A35 — DGFiP, DGFiP Statistiques n° 52, taxe d’habitation sur les résidences secondaires en 2025. Résultats au titre de 2025. Les montants avant dégrèvement reculent de 9,7 % et les dégrèvements passent de 0,7 à 0,3 Md€ grâce notamment à la fiabilisation des rôles., 2026](https://www.impots.gouv.fr/dgfip-statistiques-la-taxe-dhabitation-sur-les-residences-secondaires-en-2025-baisse-de-97-avant)
- [A36 — Observatoire des finances et de la gestion publique locales, Pré-rapport sur les finances des collectivités locales. Page 47 du PDF, recettes des départements. Les droits de mutation à titre onéreux atteignent 11,9 Md€ en 2025 sur l’ensemble des opérations., 2026](https://www.collectivites-locales.gouv.fr/files/files/Etudes-et-statistiques/OFGL/rapport%202026/Pr%C3%A9-Rapport%20OFGL%202026%20def.pdf)
- [A37 — DREES, Les retraités et les retraites, édition 2026. Fiches 05, graphique 4a, et 11, tableau 2, EIR fin 2020. Les régimes de base couvrent 15,6 millions de retraités de droit direct résidant en France. Pour les droits directs bruts des résidents, 8 % dépassent 3 000 € par mois. Le centile supérieur dépasse 5 150 € et reçoit en moyenne 6 470 €., 2026](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2026-10/Les%20retrait%C3%A9s%20et%20les%20retraites%20-%20%C3%89dition%202026.pdf)
- [A38 — Insee, Les salaires dans le secteur privé en 2025. Figure 4 et texte. Les seuils D7, D8, D9 et P95 nets mensuels en équivalent temps plein valent 2 850, 3 386, 4 441 et 5 730 €. Le SMIC net vaut 1 426 € et les salaires moyens brut et net 3 693 € et 2 797 €., 2026](https://www.insee.fr/fr/statistiques/9087193)
- [A39 — Insee, Salaire minimum interprofessionnel de croissance. Tableau des revalorisations de 2026. Le SMIC mensuel brut passe de 1 823,03 € en janvier à 1 897,35 € en décembre., 2026](https://www.insee.fr/fr/statistiques/1375188)
- [A40 — Direction de l’information légale et administrative, Contribution sociale de solidarité des sociétés. Formule de la C3S vérifiée le 1er janvier 2026. Le taux de 0,16 % s’applique après un abattement de 19 M€ sur le chiffre d’affaires hors taxe., 2026](https://entreprendre.service-public.gouv.fr/vosdroits/F22726)
- [A41 — Ministère de la Transition écologique, Guide de la fiscalité des énergies. Annexe des tarifs 2026, tableaux des carburants classiques et du transport. Gazole B7 à 60,75 €/MWh et transport routier de marchandises à 45,19 €/MWh en régime réduit., 2026](https://www.ecologie.gouv.fr/sites/default/files/documents/Guide%202026%20sur%20fiscalit%C3%A9%20des%20%C3%A9nergies%202026.pdf)
- [A42 — Direction de l’information légale et administrative, Impôt sur les sociétés, taux, déclaration et paiement. Rubrique sur le taux, mise à jour le 17 février 2026. Le taux normal atteint 25 %. Un taux réduit de 15 % peut s’appliquer sur les 42 500 premiers euros de bénéfice., 2026](https://entreprendre.service-public.gouv.fr/vosdroits/F23575)
- [B01 — Commission des comptes de la Sécurité sociale, Les comptes de la Sécurité sociale, mai 2026. Fiche 1.2, p. 48 et 50. Un point déplafonné vaut 7,4 Md€ pour les employeurs privés du régime général en 2025. Prévision de masse salariale privée à +1,9 % en 2026., 2026](https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/CCSS/2026/CCSS%20mai%202026_assembl%C3%A9_V2.pdf#page=48)
- [B02 — Direction de la Sécurité sociale et Urssaf, Rapport d’évaluation des politiques de sécurité sociale, financement. Indicateur 2.13, tableau 1 et commentaire. Restes à recouvrer du privé 2025 à quinze mois de 0,62 % en métropole, 1,83 % sous dix salariés et 6,06 % dans les DOM., 2026](https://evaluation.securite-sociale.fr/home/financement/213-reduire-le-reste-a-recouvrer.html)
- [B03 — Direction de l’information légale et administrative, Impôt sur les sociétés. Rubrique sur le taux normal, vérifiée le 17 février. L’IS au taux normal représente 25 % des bénéfices imposables., 2026](https://entreprendre.service-public.gouv.fr/vosdroits/F23575)
- [B04 — DREES, La situation financière des organismes complémentaires assurant une couverture santé. p. 9 et 42. Le taux de taxe de solidarité additionnelle appliqué aux cotisations des contrats responsables classiques vaut 13,27 %., 2025](https://drees.solidarites-sante.gouv.fr/sites/default/files/2025-12/Rapport_OC_2025.pdf)
- [B05 — DREES, Les dépenses de santé en 2025. Tableau 5, p. 95. Les organismes complémentaires financent 1 788 M€ de soins de généralistes, soit 14,8 %., 2026](https://drees.solidarites-sante.gouv.fr/sites/default/files/2026-09/Les%20d%C3%A9penses%20de%20sant%C3%A9%20en%202025_0.pdf)
- [B06 — ANTAI, Rapport d’activité 2025. p. 32. Quelque 218 000 délits d’usage de stupéfiants ont fait l’objet d’une forfaitisation, en hausse de 10,8 %., 2026](https://www.antai.gouv.fr/sites/default/files/2026-12/ANTAI-Rapport%20annuel%202025.pdf)
- [B07 — Cour des comptes, Bilan des amendes forfaitaires délictuelles. p. 41 et 54. Pour l’usage illicite, le forfait étudié de 200 € donne un taux de paiement de 34,6 % au stade forfaitaire., 2026](https://www.ccomptes.fr/sites/default/files/2026-04/20260415-Bilan-des-amendes-forfaitaires-delictuelles.pdf)
- [B08 — Direction de l’information légale et administrative, Que risque-t-on pour usage de drogues ?. Fiche vérifiée le 21 août, rubrique sur l’amende forfaitaire. Montant normal de 500 €, minoré à 400 € et majoré à 1 000 €., 2026](https://www.service-public.gouv.fr/particuliers/vosdroits/F33341)
- [B09 — Ministère de la Justice, Bilan 2025 de l’AGRASC. Chiffres clés du 29 janvier. En 2025, 1,44 Md€ saisis, 212 M€ confisqués et 145 M€ versés au budget général. Ces flux ne relèvent pas tous des mêmes affaires., 2026](https://www.justice.gouv.fr/actualites/espace-presse/saisies-confiscations-biens-criminels-gerald-darmanin-dresse-bilan-2025-lagrasc)
- [B10 — Autorité nationale des jeux, Bilan économique du marché français des jeux d’argent en 2025. p. 3 et graphique p. 4. Produit brut des jeux de 13,7 puis 14,1 Md€ en 2024 et 2025. L’activité du PMU sous droits exclusifs recule de 11,3 % en 2025., 2026](https://anj.fr/sites/default/files/2026-04/Bilan%20%C3%A9conomique%202025.pdf)
- [B11 — Direction du budget et DGFiP, Rapport annuel de performances 2025, Gestion des finances publiques. Programme 156, p. 13. Recouvrement brut hors contrôle de 99,37 % pour les professionnels et de 98,69 % pour les impôts des particuliers hors prélèvement à la source, essentiellement fonciers., 2026](https://www.budget.gouv.fr/documentation/file-download/32512)
- [B12 — Direction générale des douanes et droits indirects, Droits des alcools et boissons alcooliques. Tableaux 2026 et 2025. Vins tranquilles à 4,19 €/hl en 2026. Bière au taux normal de 8,24 €/hl/degré, contre 8,10 en 2025. Les petites brasseries ont un tarif distinct., 2026](https://www.douane.gouv.fr/fiche/droits-des-alcools-et-boissons-alcooliques)
- [B13 — Observatoire français des drogues et des tendances addictives, Alcool, bilan 2025. p. 3 et tableau 3 p. 4. Environ 5,4 millions d’hl d’alcool pur en vente, dont 51 % de vins et 25 % de bières. Par habitant de 15 ans ou plus, 4,81 et 2,46 litres respectivement., 2026](https://www.ofdt.fr/sites/ofdt/files/2026-11/note-bilan-alcool_2025_0.pdf)
- [B14 — FranceAgriMer, Conseil spécialisé vin du 14 janvier, ventes en grande distribution. p. 4. Du 6 janvier au 7 décembre 2025, 7,1 millions d’hl de vins tranquilles pour 3,9 Md€, en recul de 4 % en volume sur un an., 2026](https://www.franceagrimer.fr/sites/default/files/2026-01/NCO-VIN-CS-14012026_VF.pdf#page=4)
- [B15 — Guindon et al., Addiction, Prices, taxes and alcohol use, a systematic umbrella review. Résultats de la revue de synthèses. Élasticités-prix voisines de −0,6 pour le vin et de −0,3 pour la bière. Les spécifications de Nelson donnent −0,34 à −0,63 pour le vin., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9796894/)
- [B16 — Direction de la Sécurité sociale, Concilier financement de la sécurité sociale et objectifs de politique de santé publique. Indicateur 2.9, commentaire du graphique 2. Fiscalité propre au tabac de 12,6 Md€ en 2025. Sur 2018–2020, l’estimation citée associe 1 % de hausse du prix à 0,75 % de baisse des volumes., 2026](https://evaluation.securite-sociale.fr/home/financement/2-9-concilier-financement-de-la.html)
- [B17 — Direction générale des douanes et droits indirects, Étude TAFE 2025 sur la fiscalité nationale du tabac. Résultats pour 2023. Les circuits hors fiscalité nationale représentent 17,7 % du tabac consommé, soit environ 8 081 tonnes., 2025](https://www.douane.gouv.fr/actualites/etude-tafe-2025-177-du-tabac-echappe-la-fiscalite-nationale)
- [B18 — Direction du budget, Effort financier de l’État en faveur des associations, annexe au PLF 2026. p. 8. Plus de 114 700 versements pour 9,5 Md€, de 83 000 € en moyenne et 4 900 € en médiane, prestations de services comprises., 2025](https://www.budget.gouv.fr/documentation/file-download/31474)
- [B19 — Direction des achats de l’État, Rapport d’activité 2025. p. 12 et 74. Objectif de 800 M€ de gains achats en 2025 puis 850 M€ en 2026. Un cas de 2,2 M€ en base douze mois pour 3,5 M€ d’objectif inclut du reliquat de 2024., 2026](https://www.economie.gouv.fr/files/files/directions_services/dae/media-document/Rapport_activite_2025_en_telechargement.pdf)
- [B20 — Direction du budget, Voies et moyens du PLF 2027, tome II. p. 31 et 158. La dépense fiscale 730601 au taux de 10 % vaut 900 M€ en 2025 et 910 M€ en prévision 2026, part de l’État après transferts. Le champ inclut les campings classés., 2026](https://www.budget.gouv.fr/documentation/file-download/34342)
- [B21 — Gouvernement écossais, Elasticities relevant to tourism in Scotland, evidence review. Section 3.1.1, France. Pour le tourisme entrant, élasticités-prix estimées de −2,07 à −0,11, médiane −0,52 et moyenne −0,80., 2021](https://www.gov.scot/publications/elasticities-relevant-tourism-scotland-evidence-review/pages/4/)
- [B22 — DGCL, Analyse de l’évolution des produits 2025 de la fiscalité directe locale. p. 9. Produit de CFE au profit des collectivités de 8 381 M€ en 2025 contre 8 031 M€ en 2024., 2026](https://www.collectivites-locales.gouv.fr/files/files/Etudes-et-statistiques/Taux%20de%20fiscalit%C3%A9%20directe%20locale%20vot%C3%A9s%20par%20les%20collectivit%C3%A9s/2025/Note%20analyse%20REI_2025.pdf)
- [B23 — Conseil des prélèvements obligatoires, Imposition du patrimoine, rapport particulier nº 4. p. 66. Les prélèvements sur les transmissions atteignent 20,8 Md€ en 2024, dont 15,9 Md€ de successions et 4,9 Md€ de donations., 2025](https://www.ccomptes.fr/sites/default/files/2025-11/20251201-rapport-particulier-4-Corriger-les-principales-distorsions-de-l-imposition-du-patrimoine.pdf)
- [B24 — Insee, Caractéristiques de l’industrie agroalimentaire selon le secteur d’activité. Tableau annuel 2024. Investissements corporels bruts hors apports de 10 629 M€ hors tabac, dont 320 M€ pour le travail des grains et les produits amylacés., 2026](https://www.insee.fr/fr/statistiques/2015380)
- [B25 — Service des données et études statistiques, Les prélèvements d’eau douce par usage en France en 2023. Rubrique agriculture. La métropole prélève 2,8 milliards de m³ agricoles en 2023, soit 0,7 milliard de moins qu’en 2022., 2026](https://www.statistiques.developpement-durable.gouv.fr/les-prelevements-deau-douce-par-usage-en-france-en-2023?dossier=1028185&rubrique=)
- [B26 — Centre national des œuvres universitaires et scolaires, Restauration universitaire. Chiffres 2025. Près de 48 millions de repas servis dans 966 points de vente, dont plus de 23 millions à 1 €., 2026](https://www.lescrous.fr/le-reseau/restauration-universitaire/)
- [B27 — DGFiP, L’impôt sur les revenus 2025, Statistiques nº 53. p. 1, 4 et 6, tableaux 2 et 4. 42,1 millions de foyers. Le dernier dixième acquitte 16 146 € nets en moyenne, en baisse de 1,4 %. Dans le centième supérieur, le RFR par part moyen est de 193 085 € (−9,5 %) et l’IR net moyen diminue de 5,1 %. Dans le millième supérieur, les deux évolutions sont de −20,5 % et −9,4 %., 2026](https://www.impots.gouv.fr/sites/default/files/media/9_statistiques/0_etudes_et_stats/0_publications/dgfip_statistiques/2026/num53_11/dgfip_stat_53_ir_2025.pdf#page=6)
- [B28 — Service des données et études statistiques, Ventes de produits phytosanitaires en 2024. Infographie, ventilation des 70 100 tonnes de substances vendues en 2024. Les substances CMR pèsent 16 % et celles utilisables en agriculture biologique ou en biocontrôle 38 %. Les ventes de CMR ont baissé de 14 %., 2026](https://www.statistiques.developpement-durable.gouv.fr/ventes-de-produits-phytosanitaires-en-2024-un-rebond-du-fait-dun-recours-accru-aux-fongicides?list-actu=true)
- [B29 — Cour des comptes, Premier bilan du pass Culture. p. 65. Après consommation ou expiration du crédit, 38 % des jeunes interrogés poursuivent les activités découvertes. L’enquête ne mesure pas l’éviction de billetterie., 2024](https://www.ccomptes.fr/sites/default/files/2024-12/20241217-Premier-bilan-pass-Culture.pdf)
- [B30 — Centre national du cinéma et de l’image animée, Bilan 2025 du CNC. Rubrique cinéma. Fréquentation de 156,2 millions d’entrées en 2025, en recul de 14 % sur un an., 2026](https://www.cnc.fr/professionnels/etudes-et-rapports/bilans/bilan-2025-du-cnc_2589800)
- [B31 — Sénat, commission des finances, Projet de loi de finances pour 2027, ressources du CNC. Tableau des taxes affectées. En 2024 puis 2025, la taxe cinéma rapporte 141,7 puis 123,6 M€, celle sur la vidéo 175,5 puis 213,4 M€., 2026](https://www.senat.fr/rap/l26-156-319/l26-156-3197.html)
- [B32 — Centre national du cinéma et de l’image animée, Baromètre trimestriel de la vidéo. Premier semestre 2026. Le chiffre d’affaires de la vidéo sur abonnement atteint 1 388,4 M€, soit 89,3 % du marché vidéo., 2026](https://www.cnc.fr/professionnels/etudes-et-rapports/statistiques/barometre-trimestriel-de-la-video--annee-2026_2611492)
- [B33 — Insee, Parc et fréquentation des hébergements collectifs. Tableau 2025, total de 465,4 millions de nuitées dont 220,2 millions à l’hôtel., 2026](https://www.insee.fr/fr/statistiques/2015395)
- [B34 — Direction générale des étrangers en France, Les titres de séjour en 2025. Figures 1, 3 et 15, provisoires. Environ 377 000 premiers titres, dont 50 848 au titre de l’économie. L’admission exceptionnelle au séjour pour travail salarié concerne 9 144 personnes., 2026](https://www.immigration.interieur.gouv.fr/documentation/etudes-et-statistiques/titres-de-sejour-en-2025-protections-subsidiaires-ont-plus-que-double.html)
- [B35 — Direction de l’information légale et administrative, Travail d’un étranger en France, carte de séjour salarié ou travailleur temporaire. Coût de la première délivrance. Sur 350 € au tarif normal, la taxe représente 300 € et le droit de timbre 50 €., 2026](https://www.service-public.gouv.fr/particuliers/vosdroits/F15898)
- [B36 — DGFiP, Taxe due par les employeurs de main-d’œuvre étrangère, BOI-TPS-EMOE. Exemple 1 du barème des contrats d’au moins douze mois. Sur 2 000 € de salaire mensuel, la taxe de 55 % atteint 1 100 € sous plafond., 2023](https://bofip.impots.gouv.fr/bofip/13996-PGP.html/identifiant%3DBOI-TPS-EMOE-20230705)
- [B37 — Légifrance, Code des impositions sur les biens et services, spectacles cinématographiques. Article L. 452-5. Le taux de référence est de 10,72 % sous réserve des adaptations du barème., 2026](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051200730)
- [B38 — Gouvernement, projet déposé à l’Assemblée nationale, Projet de loi de financement de la Sécurité sociale pour 2027. Exposé des motifs p. 3 et tableau p. 127. La prévision de croissance de la masse salariale du secteur privé est de 1,6 % pour 2026 après 1,8 % en 2025., 2026](https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/PLFSS/2027/PLFSS-pour-2027_depot-AN.pdf#page=127)
