# Vérification complémentaire des sources · 23 décembre 2026

Le [rapport d’audit](rapport-audit.md) conserve les taux obtenus à la première réponse. Les vérifications suivantes documentent cette mesure fixe. Les réponses peuvent changer selon l’heure, la méthode HTTP et la disponibilité des serveurs. Le résultat ne préjuge pas du contenu scientifique des pages.

## Distinguer les changements du corpus des variations du réseau

Comparaison de l’audit réseau du commit `82928c8` et de la mesure du `2026-12-23T12:23:26+00:00`. Les URL sont rapprochées sans leur fragment, avec leur chaîne de requête. Une publication déplacée change donc de groupe.

| Ensemble et date de mesure | Ressources | 2xx/3xx | Part | Accès limité | 404/410/DNS | Autres |
|---|---:|---:|---:|---:|---:|---:|
| Commun au 22 décembre | 1 093 | 785 | 71,8 % | 232 | 0 | 76 |
| Commun au 23 décembre | 1 093 | 850 | 77,8 % | 192 | 0 | 51 |
| Liens retirés, au 22 décembre | 198 | 125 | 63,1 % | 30 | 29 | 14 |
| Liens ajoutés, au 23 décembre | 286 | 228 | 79,7 % | 53 | 0 | 5 |

Les 29 adresses cassées du [diagnostic V1](instantane-audit/liens-v1.md) ont quitté le corpus actif. Sur les 1 093 adresses communes, 65 de plus ont renvoyé un code 2xx ou 3xx. La progression du taux global ne peut donc pas être attribuée aux seules corrections éditoriales.

## Second passage par GET

Chaque adresse signalée en redirection ou en incident hors refus d’accès a été retestée en GET, sans modifier le premier relevé. Les requêtes se limitaient aux serveurs publics HTTP ou HTTPS, avec deux accès simultanés maximum par hôte, un délai de neuf secondes et sept requêtes au plus par chaîne. Les refus 403 du relevé initial ont été respectés. Une adresse peut réagir différemment en HEAD et en GET.

- **52 redirections initiales.** À 12:23:54 UTC, le GET a terminé sur 40 réponses 200, dix 403, une 400 et une 405. Aucune destination en 404, 410 ou échec DNS.
- **56 autres incidents.** À 12:26:47 UTC, 19 adresses ont répondu 200. Pour les 37 restantes, 29 délais ont été dépassés, quatre connexions interrompues, trois erreurs TLS et un code 500 observés. Parmi elles figurent 26 adresses de la Cour des comptes.

Le rapport annuel 2025 de la Cour des comptes, cité dans le thème 14, a été récupéré intégralement lors de la recherche de la nouvelle adresse puis a dépassé le délai lors de l’audit. Le PDF examiné contient 5 249 342 octets, empreinte SHA-256 `fa5841d6ab590bdbf6170cca300c8918e55da85af114d0478fdc63b4e3ec825b`. Le délai reste inscrit au relevé.

### Les douze redirections sans confirmation finale en 200

| Thèmes | Premier passage | GET complémentaire | Ressource |
|---|---|---|---|
| 01 | 301 | 301 → 403 | [www.tresor.economie.gouv.fr · c5d56f29-e0a3-4a33-8bf3-a1770d96e25f](https://www.tresor.economie.gouv.fr/Articles/ff6787fc-4f79-4b98-b3d4-e6ea0d6c8205/files/c5d56f29-e0a3-4a33-8bf3-a1770d96e25f) |
| 07 | 302 | 302 → 403 | [doi.org · 0002831220905580](https://doi.org/10.3102/0002831220905580) |
| 07 | 302 | 302 → 301 → 403 | [doi.org · 00028312231208687](https://doi.org/10.3102/00028312231208687) |
| 07 | 302 | 403 | [onlinelibrary.wiley.com · csr.2018.10](https://onlinelibrary.wiley.com/doi/10.4073/csr.2018.10) |
| 10 | 302 | 302 → 403 | [doi.org · pnas.2118780119](https://doi.org/10.1073/pnas.2118780119) |
| 10 | 302 | 302 → 403 | [doi.org · pat007](https://doi.org/10.1093/police/pat007) |
| 10 | 302 | 302 → 403 | [doi.org · 1745-9133.12419](https://doi.org/10.1111/1745-9133.12419) |
| 12 | 302 | 302 → 403 | [doi.org · aer.20130570](https://doi.org/10.1257/aer.20130570) |
| 12 | 302 | 302 → 403 | [doi.org · 236001777843](https://doi.org/10.1787/236001777843) |
| 13 | 302 | 302 → 403 | [www.legifrance.gouv.fr · UnTexteDeJorf.do](https://www.legifrance.gouv.fr/UnTexteDeJorf.do?numjo=AGRX2119054L) |
| 14 | 301 | 301 → 405 | [www.hbs.edu · download.aspx](https://www.hbs.edu/ris/download.aspx?name=24-013.pdf) |
| 18 | 303 | 303 → 400 | [www.auswaertiges-amt.de · china-228916](https://www.auswaertiges-amt.de/en/aussenpolitik/laenderinformationen/china-node/china-228916) |

### Les 37 autres incidents persistants

| Thèmes | Premier passage | GET complémentaire | Ressource |
|---|---|---|---|
| 02 | connexion | délai | [www.ccomptes.fr · le-plan-dinvestissement-france-2030](https://www.ccomptes.fr/fr/publications/le-plan-dinvestissement-france-2030) |
| 03 | timeout | délai | [api.sejm.gov.pl · body](https://api.sejm.gov.pl/sejm/term10/writtenQuestions/2728/body) |
| 03 | timeout | délai | [www.ccomptes.fr · NEB-2026-Defense.pdf](https://www.ccomptes.fr/sites/default/files/2026-07/NEB-2026-Defense.pdf) |
| 03 | timeout | délai | [www.ccomptes.fr · 20261201-note-thematique-Moyens-politique-](https://www.ccomptes.fr/sites/default/files/2026-11/20261201-note-thematique-Moyens-politique-de-Defense.pdf) |
| 04 | tls | certificat TLS | [autoroutes.fr · ASFA_Chiffres_cles_2026.pdf](https://autoroutes.fr/FCKeditor/UserFiles/File/ASFA_Chiffres_cles_2026.pdf) |
| 04 | connexion | délai | [www.ccomptes.fr · les-transports-express-regionaux-lheure-de](https://www.ccomptes.fr/fr/publications/les-transports-express-regionaux-lheure-de-louverture-la-concurrence-0) |
| 04 | timeout | délai | [www.ccomptes.fr · 05-ecotaxe-poids-lourds-Tome-1.pdf](https://www.ccomptes.fr/sites/default/files/EzPublish/05-ecotaxe-poids-lourds-Tome-1.pdf) |
| 04 | timeout | délai | [www.ccomptes.fr · 20141023_rapport_grande_vitesse_ferroviair](https://www.ccomptes.fr/sites/default/files/EzPublish/20141023_rapport_grande_vitesse_ferroviaire.pdf) |
| 04 | connexion | connexion coupée | [www.urssaf.fr · versement-mobilite.html](https://www.urssaf.fr/accueil/employeur/cotisations/liste-cotisations/versement-mobilite.html) |
| 05 | timeout | délai | [www.stadt-zuerich.ch · anstieg-der-mietpreise-seit-2022.html](https://www.stadt-zuerich.ch/de/aktuell/medienmitteilungen/2024/11/anstieg-der-mietpreise-seit-2022.html) |
| 07 | timeout | délai | [www.ccomptes.fr · 20261008-S2026-0962-Unites-mixtes-de-reche](https://www.ccomptes.fr/sites/default/files/2026-10/20261008-S2026-0962-Unites-mixtes-de-recherche-UMR_0.pdf) |
| 08 | tls | échec TLS | [evaluation.securite-sociale.fr · 2107-penuries-et-ruptures-de-sto.html](https://evaluation.securite-sociale.fr/home/maladie/2107-penuries-et-ruptures-de-sto.html) |
| 08 | connexion | délai | [www.ccomptes.fr · organisation-territoriale-des-soins-de-pre](https://www.ccomptes.fr/fr/publications/organisation-territoriale-des-soins-de-premier-recours) |
| 08 | timeout | délai | [www.ccomptes.fr · 20260527-RALFSS-2026_0.pdf](https://www.ccomptes.fr/sites/default/files/2026-05/20260527-RALFSS-2026_0.pdf) |
| 08 | tls | échec TLS | [www.securite-sociale.fr · CCSS%20mai%202026_assembl%C3%A9_V2.pdf](https://www.securite-sociale.fr/files/live/sites/SSFR/files/medias/CCSS/2026/CCSS%20mai%202026_assembl%C3%A9_V2.pdf) |
| 09 | connexion | délai | [www.ccomptes.fr · une-surpopulation-carcerale-persistante-un](https://www.ccomptes.fr/fr/publications/une-surpopulation-carcerale-persistante-une-politique-dexecution-des-peines-en) |
| 09 | timeout | délai | [www.ccomptes.fr · NEB-2026-Justice.pdf](https://www.ccomptes.fr/sites/default/files/2026-04/NEB-2026-Justice.pdf) |
| 09 | timeout | délai | [www.ccomptes.fr · 20261201-reponses-note-thematique-Executio](https://www.ccomptes.fr/sites/default/files/2026-12/20261201-reponses-note-thematique-Execution-des-sanctions-penales.pdf) |
| 10 | connexion | déconnexion | [www.campbellcollaboration.org · publication](https://www.campbellcollaboration.org/review/impacts-of-body-worn-cameras-in-policing/) |
| 10 | connexion | délai | [www.ccomptes.fr · le-modele-territorial-de-la-gendarmerie-na](https://www.ccomptes.fr/fr/publications/le-modele-territorial-de-la-gendarmerie-nationale-lurgence-dune-adaptation) |
| 10 | connexion | délai | [www.ccomptes.fr · lorganisation-du-temps-de-travail-et-les-h](https://www.ccomptes.fr/fr/publications/lorganisation-du-temps-de-travail-et-les-heures-supplementaires-dans-la-police) |
| 10 | timeout | délai | [www.ccomptes.fr · 20260325-RPA-2026-II-5-Adapter-l-organisat](https://www.ccomptes.fr/sites/default/files/2026-03/20260325-RPA-2026-II-5-Adapter-l-organisation-de-la-securite_0.pdf) |
| 11 | timeout | délai | [www.ccomptes.fr · 20260415-Bilan-des-amendes-forfaitaires-de](https://www.ccomptes.fr/sites/default/files/2026-04/20260415-Bilan-des-amendes-forfaitaires-delictuelles.pdf) |
| 12 | connexion | délai | [www.ccomptes.fr · note-thematique-les-depenses-fiscales](https://www.ccomptes.fr/fr/publications/note-thematique-les-depenses-fiscales) |
| 12 | timeout | délai | [www.ccomptes.fr · 20251216-Lutte-contre-la-fraude-fiscale.pd](https://www.ccomptes.fr/sites/default/files/2025-12/20251216-Lutte-contre-la-fraude-fiscale.pdf) |
| 12 | timeout | délai | [www.ccomptes.fr · 20260625_RSPFP-2026.pdf](https://www.ccomptes.fr/sites/default/files/2026-07/20260625_RSPFP-2026.pdf) |
| 12 | timeout | délai | [www.ccomptes.fr · 20261117-rapport-particulier-4-Fiscalite-l](https://www.ccomptes.fr/sites/default/files/2026-11/20261117-rapport-particulier-4-Fiscalite-locale.pdf) |
| 12 | timeout | délai | [www.ccomptes.fr · 20230707-note-thematique-Depenses-fiscales](https://www.ccomptes.fr/system/files/2023-07/20230707-note-thematique-Depenses-fiscales.pdf) |
| 12 | 500 | 500 | [www.insee.fr · insee_debat2027_20261207.pdf](https://www.insee.fr/fr/statistiques/fichier/8996963/insee_debat2027_20261207.pdf) |
| 13 | timeout | délai | [eng.mst.dk · pesticide-tax](https://eng.mst.dk/chemicals/pesticides/pesticide-tax) |
| 13 | timeout | délai | [www.ccomptes.fr · 20260903-Mise-en-oeuvre-PAC-par-la-France_](https://www.ccomptes.fr/sites/default/files/2026-09/20260903-Mise-en-oeuvre-PAC-par-la-France_0.pdf) |
| 14 | timeout | délai | [www.ccomptes.fr · 202606_RA2025_WEB.pdf](https://www.ccomptes.fr/sites/default/files/2026-06/202606_RA2025_WEB.pdf) |
| 15 | connexion | délai | [www.ccomptes.fr · le-programme-action-coeur-de-ville](https://www.ccomptes.fr/fr/publications/le-programme-action-coeur-de-ville) |
| 15, 16 | connexion | délai | [www.ccomptes.fr · programme-france-services-2020-2023](https://www.ccomptes.fr/fr/publications/programme-france-services-2020-2023) |
| 16 | timeout | délai | [www.ccomptes.fr · 20230310-RPA-2023-decentralisation-40-ans-](https://www.ccomptes.fr/system/files/2023-03/20230310-RPA-2023-decentralisation-40-ans-apres.pdf) |
| 17 | connexion | connexion coupée | [www.urssaf.fr · reduction-generale-cotisation.html](https://www.urssaf.fr/accueil/employeur/beneficier-exonerations/reduction-generale-cotisation.html) |
| 18 | connexion | connexion coupée | [www.bundesverfassungsgericht.de · bvg23-101.html](https://www.bundesverfassungsgericht.de/SharedDocs/Pressemitteilungen/EN/2023/bvg23-101.html) |

### Adresses revenues en 200

| Thèmes | Premier passage | GET complémentaire | Ressource |
|---|---|---|---|
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · la-negociation-collective-dentreprise](https://dares.travail-emploi.gouv.fr/donnees/la-negociation-collective-dentreprise) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · la-syndicalisation](https://dares.travail-emploi.gouv.fr/donnees/la-syndicalisation) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · serie-longue-sur-la-depense-nationale-pour](https://dares.travail-emploi.gouv.fr/donnees/serie-longue-sur-la-depense-nationale-pour-la-formation-et-lapprentissage-depuis-2017) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · depenses-en-faveur-de-lemploi-et-du-marche](https://dares.travail-emploi.gouv.fr/publication/depenses-en-faveur-de-lemploi-et-du-marche-du-travail-en-2024) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · lepargne-salariale-en-2024](https://dares.travail-emploi.gouv.fr/publication/lepargne-salariale-en-2024) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · les-seniors-sur-le-marche-du-travail-en-20](https://dares.travail-emploi.gouv.fr/publication/les-seniors-sur-le-marche-du-travail-en-2024) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · les-seniors-sur-le-marche-du-travail-en-20](https://dares.travail-emploi.gouv.fr/publication/les-seniors-sur-le-marche-du-travail-en-2025) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · les-textes-et-accords-collectifs-dentrepri](https://dares.travail-emploi.gouv.fr/publication/les-textes-et-accords-collectifs-dentreprise-en-2023) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · DF_Groupements%20employeurs.pdf](https://dares.travail-emploi.gouv.fr/sites/default/files/1cb53087a081846a90c881a80d45622c/DF_Groupements%20employeurs.pdf) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · Jaune2026_Formation_Professionnelle.pdf](https://dares.travail-emploi.gouv.fr/sites/default/files/46a194b135dcca11d81dd0ea29938c00/Jaune2026_Formation_Professionnelle.pdf) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · Dares_DR_IRP_2024.pdf](https://dares.travail-emploi.gouv.fr/sites/default/files/9fde26ad748d72bdf856f865b834b0ca/Dares_DR_IRP_2024.pdf) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · RF_%20%C3%A9valuation_RAC.pdf](https://dares.travail-emploi.gouv.fr/sites/default/files/acde87a70c0a51b2ddd98635b6009cfd/RF_%20%C3%A9valuation_RAC.pdf) |
| 06 | connexion | 200 | [dares.travail-emploi.gouv.fr · Dares_DA_FLV.pdf](https://dares.travail-emploi.gouv.fr/sites/default/files/c2b1fdca24d949ba12c91842d0331c78/Dares_DA_FLV.pdf) |
| 06 | connexion | 200 | [travail-emploi.gouv.fr · SMIC-RAPPORT-2025-25novembre-VF.pdf](https://travail-emploi.gouv.fr/sites/travail-emploi/files/2025-12/SMIC-RAPPORT-2025-25novembre-VF.pdf) |
| 10 | timeout | 200 | [www.cnil.fr · jop-2024-les-questions-reponses-de-la-cnil](https://www.cnil.fr/fr/jop-2024-les-questions-reponses-de-la-cnil) |
| 17 | connexion | 200 | [dares.travail-emploi.gouv.fr · mesure-des-discriminations-lembauche-selon](https://dares.travail-emploi.gouv.fr/enquete-source/mesure-des-discriminations-lembauche-selon-le-sexe-et-lorigine) |
| 17 | connexion | 200 | [dares.travail-emploi.gouv.fr · les-metiers-des-immigres](https://dares.travail-emploi.gouv.fr/publication/les-metiers-des-immigres) |
| 17 | connexion | 200 | [dares.travail-emploi.gouv.fr · Les%20m%C3%A9tiers%20en%202030%20quelles%2](https://dares.travail-emploi.gouv.fr/sites/default/files/5f8c3051f69759a0a71c9c9db99fba2d/Les%20m%C3%A9tiers%20en%202030%20quelles%20perspectives%20de%20recrutement%20en%20r%C3%A9gion%20-%20Le%20rapport.pdf) |
| 17 | timeout | 200 | [www.oecd.org · component-8.html](https://www.oecd.org/en/publications/international-migration-outlook-2021_29f23e9d-en/full-report/component-8.html) |

## Sources propres à la synthèse

Les sept fichiers de synthèse et la ventilation contiennent 42 adresses distinctes, dont sept déjà contrôlées dans les thèmes. Les 35 autres ont fait l’objet d’un contrôle séparé. Sur ces 42 adresses, 32 ont répondu 2xx, quatre 3xx, cinq 403 et une a dépassé le délai. Aucun échec DNS, 404 ou 410. Ces résultats ne modifient pas le dénominateur de 1 379 ressources sectorielles.

Les 42 entrées bibliographiques du modèle correspondent à 41 adresses hors fragments. Une adresse supplémentaire figure dans le relevé des requêtes. Les cinq 403 concernent Légifrance et le délai touche le Haut Conseil des finances publiques. Les quatre redirections retestées par GET ont abouti à deux réponses 200 et deux refus 403.
