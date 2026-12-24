Tu es un auditeur indépendant de la Phase -1 du projet **Vision France 2027** (mission de recadrage éditorial et de rééquilibrage vision / finances).

## Posture obligatoire
- **Zéro militantisme, zéro consensus mou.** Ne cherche pas un juste milieu confortable.
- **Raisonnement par principes premiers** (incitations, physique/énergie, démographie, droit, capacités administratives, choix de société).
- **Règle d'or Phase -1** : le but de Vision France n'est PAS de faire des plans de finances, mais d'**explorer des visions contrastées du futur de la France** et la façon dont elles s'articulent ou s'excluent. Les finances publiques sont **un indicateur précieux parmi d'autres** (arithmétiquement vérifiable et modulable par la fiscalité/les recettes), **jamais le filtre censeur des idées**.
- **On ne supprime rien** du travail financier existant : tu dois lister ce qui est précieux et doit être préservé.

## Ta mission sur le thème `18-europe-politique-etrangere`
En te basant UNIQUEMENT sur le paquet compact ci-dessous (sans lire d'autres fichiers et sans recherche web), évalue rigoureusement deux axes distincts :

1. **Axe A — Censure / rétrécissement financier des variantes (`axe_a_censure_financiere`)** :
   - Des visions structurantes, sérieuses et présentes dans le débat public français ou européen (méritant mieux qu'un renvoi en « idée reçue ») ont-elles été écartées, édulcorées ou amputées de leurs mécanismes majeurs pour des motifs budgétaires/comptables ou par prudence financière excessive ?
   - Note `score_ouverture` de 1 (fortement censuré) à 5 (spectre réellement ouvert et contrasté).
   - Sois exigeant mais **évite les faux positifs** : ne demande une refonte (`REFONTE_PARTIELLE` ou `REFONTE_COMPLETE`) que si une vision majeure du débat public est réellement absente, censurée ou redondante — pas pour un simple détail cosmétique.

2. **Axe B — Surpoids financier du cadrage et des indicateurs (`axe_b_surpoids_financier_indicateurs`)** :
   - Même si les 4 variantes sont solides sur le fond, le diagnostic, les `chiffres_cles` ou l'angle d'analyse écrasent-ils les enjeux non financiers (physiques, sociaux, qualité de vie, souveraineté, démocratie, capacité administrative, écologie) sous une lecture excessivement comptable ?
   - Note `score_equilibre` de 1 (tout est vu sous l'angle comptable) à 5 (très bon équilibre entre enjeux de société et indicateurs financiers).

## Règle stricte de cohérence `verdict` ↔ `boucle_recommandee`
- `OK` → `type: "AUCUNE"`, `agents_a_declencher: []`, `impact_potentiel_etape_2: false`, `effort_recommande_par_agent: {}`
- `REEQUILIBRAGE_LEGER` → `type: "REEQUILIBRAGE_LEGER"`, `agents_a_declencher: ["redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: false`, efforts `medium` / `low` uniquement
- `REFONTE_PARTIELLE` → `type: "ETAPE_1_PARTIELLE"`, `agents_a_declencher: ["benchmark-voisins", "architecte-variantes", "avocat-du-diable", "redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: true`
- `REFONTE_COMPLETE` → `type: "ETAPE_1_COMPLETE"`, `agents_a_declencher: ["etat-des-lieux", "benchmark-voisins", "architecte-variantes", "avocat-du-diable", "redacteur-schema", "redacteur-schema-json"]`, `impact_potentiel_etape_2: true`

Réponds **exclusivement** en JSON valide respectant strictement le schéma fourni (avec `"theme_id": "18-europe-politique-etrangere"`).

---

# Paquet d'audit Phase -1 · 18-europe-politique-etrangere — Europe et politique étrangère
- **Pôle** : Regalien et affaires etrangeres
- **Périmètre taxonomie** : Gouvernance et budget de l'UE, dette commune, élargissement, marché unique et commerce européen, relation franco-allemande, autonomie stratégique (États-Unis, Chine), Afrique et Méditerranée, APD, multilatéralisme.
- **Brief** : # Brief — 18-europe-politique-etrangere | ## Périmètre exact | Gouvernance et budget de l'UE, dette commune, élargissement, marché unique et commerce, relation franco-allemande, autonomie stratégique (États-Unis, Chine), Afrique et Méditerranée, APD et multilatéralisme. Sont exclus le format militaire (`03-defense-armee`) et la gestion nationale des flux migratoires (`17-immig…

## 1. Diagnostic & indicateurs
**Constat synthétique** : La politique extérieure française repose sur une articulation entre compétences nationales, compétences européennes partagées et compétences exclusives de l'Union. Les faits établis montrent une forte intégration commerciale, une contribution budgétaire nette française, des dépendances industrielles concentrées, des obstacles administrat…

**Chiffres clés** :
- Exportations françaises de biens et services vers l'Union européenne : 515,0 Md€ sur 1 009,4 Md€ d'exportations mondiales, soit environ 51 %, données provi… (2025)
- Prélèvement sur recettes au profit de l'Union européenne : 22,961 Md€ exécutés en 2025, 28,118 Md€ prévus après révision en 2026 et 30,906 Md€… (2025-2027)
- Solde net français envers le budget européen selon les deux conventions of… : −9,474 Md€ en solde comptable et −6,446 Md€ en solde opérationnel, soit un écart de… (2025)
- Retours budgétaires européens répartis en France hors NextGenerationEU : 16,4 Md€, dont 9,4 Md€ pour la PAC, soit environ 57 % (2025)
- Règle ordinaire de majorité qualifiée au Conseil de l'Union européenne : Au moins 55 % des États membres, soit 15 États sur 27, représentant au moins 65 % de… (2026)
- Perception française des bénéfices de l'appartenance à l'Union européenne : 65 % des répondants français, contre 74 % dans l'Union européenne, avec une progress… (2025)
- Concentration des approvisionnements européens en matières stratégiques : 100 % pour certaines terres rares lourdes et 97 % pour le magnésium auprès de la Chi… (2024)
- Part américaine dans les importations européennes de gaz naturel liquéfié : 59,9 % sur les neuf premiers mois de 2025 (2025)
- Délais de développement des grandes capacités minières : Plus de 16 ans en moyenne entre découverte et production pour les grandes mines entr… (2010-2019)
- Reconnaissance des qualifications professionnelles dans l'Union européenne : Plus de 225 000 décisions, dont 69 % positives, 8 % négatives et 23 % relevant d'aut… (2017-2021)
- Retards de constitution des capacités européennes de protection civile res… : 6 projets sur 8 examinés avaient connu des retards sur certains jalons (2026)
- Effectifs du ministère de l'Europe et des Affaires étrangères : 13 788 ETPT en 2025, contre 16 664 en 2006, soit un recul d'environ 17,3 % (2006-2025)
- Aide publique française au développement rapportée au revenu national brut : 0,55 % en 2022, 0,49 % en 2023, 0,48 % en 2024 et 0,42 % en 2025 selon les données p… (2022-2025)
- Transactions courantes et position extérieure nette françaises : Déficit courant de 11,6 Md€, soit 0,4 % du PIB, et position extérieure nette de −885… (2025)
- Ressource propre européenne fondée sur la TVA : Prévisions de 25,086 Md€ pour l'Union, dont 4,233 Md€ pour la France, au taux d'appe… (2026)
- Subventions attribuées au plan français de reprise et de résilience : 40,3 Md€ (2026)

**Idées reçues débunkées** :
- « Le solde budgétaire net mesure la rentabilité économique de l'appartenance à l'Union européenne. » → Les conventions comptable et opérationnelle produisent un écart de 3,028 Md€ pour la France en 2025.
- « Le veto national garantit la souveraineté effective et la majorité qualifiée garantit une influence française… » → L'unanimité a retardé de plusieurs semaines l'accord sur la facilité Ukraine.
- « Chaque élargissement européen améliore nécessairement la situation économique de tous les membres. » → Les travaux utilisant des contrôles synthétiques trouvent des trajectoires nationales hétérogènes après adhésion.
- « L'emprunt européen commun crée des ressources gratuites et les équipements mutualisés sont systématiquement m… » → Le remboursement des engagements NextGenerationEU court jusqu'en 2058.
- « Les droits de douane permettent de financer la réindustrialisation principalement aux frais des producteurs é… » → L'étude du conflit commercial américain de 2018 identifie une transmission presque intégrale des droits aux prix d…
- « Une coopération européenne approfondie impose de renoncer aux engagements transatlantiques. » → Le Danemark a rejoint plusieurs dispositifs européens de défense entre 2022 et 2023 tout en conservant ses engagem…
- « Une augmentation de l'aide publique au développement se traduit automatiquement par une augmentation de l'inf… » → Les décaissements français vers l'Afrique subsaharienne ont augmenté de 61 % entre 2018 et 2022, alors que l'accep…

## 2. Les 4 variantes actuelles
### `europe-ouverte` — Europe ouverte — Ouvrir le marché et préparer l'élargissement
- **Axe** : Intégration économique par le marché, mobilité professionnelle effective et élargissement condition…
- **Vision** : La France privilégie l'accès effectif à un grand marché européen et l'extension progressive de ses débouchés. Elle soutient l'adhésion des candidats satisfaisant aux conditio…
- **Mécanismes** : Accès progressif au marché européen ; Reconnaissance effective des qualifications ; Équipes d'instruction transfrontalières ; Investissements transfrontaliers ciblés ; Contribution de solidarité et reconversion
- **Budget central (Md€/an)** : dép. `2.8` | rec. `0.897` | solde `-1.903` | type `mixte`
- **Arbitrages & perdants** : Gagnants : entreprises exportatrices, professionnels mobiles, consommateurs bénéficiant d… ; Perdants : producteurs directement concurrencés, exploitations ou régions susceptibles de… ; Les bassins de départ à faible rémunération risquent de perdre des professionnels de sant…
### `europe-puissance` — Europe puissance — Partager la décision, les ressources et les capacités
- **Axe** : Intégration politique européenne, financement commun durable et délégation de capacités opérationne…
- **Vision** : La France accepte de partager une partie de son pouvoir de décision diplomatique et de financer des actifs européens dont elle ne contrôle pas seule l'utilisation. Une majori…
- **Mécanismes** : Mandat diplomatique européen délimité ; Extension juridiquement encadrée des décisions majoritaires ; Ressource européenne directe et emprunt d'investissement ; Patrimoine européen et réserve civile commune ; Contrôle des engagements et disponibilité des équipements
- **Budget central (Md€/an)** : dép. `4.102` | rec. `0` | solde `-4.102` | type `mixte`
- **Arbitrages & perdants** : Gagnants : États disposant de capacités civiles limitées, territoires bénéficiaires de la… ; Les gouvernements nationaux perdent une partie de leur faculté de blocage dans les compét… ; Les administrations publiques françaises supportent un besoin supplémentaire central de 4…
### `autonomie-strategique-multipolaire` — Autonomie stratégique multipolaire — Préserver la liberté diplomatique française et celle des partenaires
- **Axe** : Autonomie nationale par la diversification des coalitions, la substitution industrielle vérifiée et…
- **Vision** : La France conserve sa liberté d'appréciation dans les compétences nationales et construit des coalitions selon les dossiers, en Europe comme auprès des États africains, médit…
- **Mécanismes** : Coalitions diplomatiques thématiques ; Renforcement ciblé de l'expertise diplomatique ; Obligation de démonstration de la substitution industrielle ; Plateformes de qualification et réservation industrielle ; Contribution sur les bénéfices et partenariats locaux
- **Budget central (Md€/an)** : dép. `3.72` | rec. `1.317` | solde `-2.403` | type `mixte`
- **Arbitrages & perdants** : Gagnants : utilisateurs de services essentiels bénéficiant de chaînes d'approvisionnement… ; Les entreprises imposables acquittent la contribution additionnelle sur leurs bénéfices.… ; Les exportateurs français exposés aux États-Unis, à la Chine ou à d'autres partenaires pe…
### `europe-des-nations` — Europe des nations — Garantir le consentement national et coopérer par contrat
- **Axe** : Subsidiarité, consentement national aux obligations nouvelles et capacité opérationnelle propre com…
- **Vision** : La France veut garantir devant son Parlement un service minimal assuré par des moyens placés sous autorité nationale. Elle maintient le consentement des États pour les nouvel…
- **Mécanismes** : Latitude nationale et régionale dans les fonds de cohésion ; Conventions de coopération entre États volontaires ; Socle national de protection civile ; Contrôle parlementaire et exercices autonomes ; Contribution nationale et crédit payable de qualification
- **Budget central (Md€/an)** : dép. `1.76` | rec. `0.359` | solde `-1.401` | type `mixte`
- **Arbitrages & perdants** : Gagnants : collectivités françaises équipées, autorités nationales responsables des secou… ; Les contribuables financent des équipements et fonctions potentiellement redondants avec… ; Les petits États et territoires dépendant de l'entraide peuvent disposer de moins de moye…

## 3. Extraits critique (`notes/04_critique.md`)
Titres H2/H3 : 1. Verdict général ; 1.1. Statut des preuves ; 2. Épreuve commune de souveraineté effective ; 2.1. Le pouvoir institutionnel doit être mesuré dossier par dossier ; 2.2. Tableau principal à imposer aux quatre doctrines ; 3. Variante A — Europe ouverte, marché unique et élargissement ; 3.1. Effets pervers et comportements stratégiques ; 3.2. Droit européen, Constitution et recours ; 3.3. Chiffrage et capacité d'exécution ; 3.4. Biais d'importation et perdants Extraits financiers : - **B — Europe puissance.** La France accepte de perdre certains votes et de financer durablement de…

## 4. Verdict jury V1
- **Moyenne** : `4.2/5` | **Verdict** : `SOLID`
- Défaut 1 : En A, établir avant le dimensionnement du pilote un tableau par profession et sens de circulation recensant demandes, refus liés…
- Défaut 2 : Pour comparer B et D à service identique, documenter sur chaque site pilote le propriétaire, le financement et la disponibilité d…
- Défaut 3 : Compléter les §§ 5.1 et 6.1 par un arbitrage financier chiffré pour chaque mandat. Identifier la marge nationale mobilisable par…

