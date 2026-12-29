{
  "cartes": [
    {
      "code": "Orme",
      "regle": "Quand une personne atteint 65 ans après liquidation à taux plein avec durée validée complète et P < 1 200 €, alors le législateur lui verse l'écart positif (1 200 - P), même hors résidence, neutralisé dans le minimum existant, et sert cette cible avant toute nouvelle bonification ou baisse de cotisations, même si une personne plus pauvre à carrière incomplète reste dehors. Décideur : législateur (5 ans). Bénéficiaire : retraité 65+ à taux plein et durée complète (max(0, 1 200 - P) exportable). Porteurs de risque : contribuables à l'IR (actifs inclus), carrières incomplètes exclues au trimestre près (S1), bénéficiaires potentiels de bonifications ou baisses de cotisations primés en S3. Repères : Orme · Objet et choix, Orme · Moyens, Orme · Charge, Orme · Limite, S1, S3.",
      "mecanismes": [
        "Fait — Complément différentiel exportable max(0, 1 200 - P) à 65 ans, conditionné à liquidation à taux plein et durée validée complète.",
        "Fait — Neutralisation dans le minimum vieillesse existant (évite l'absorption différentielle ; cumul en résidence jusqu'à 1 343,59 € en S1 pour P = 900 €).",
        "Fait — Règle de rang externe sur la marge libre : priorité avant nouvelles bonifications ou baisse de cotisations.",
        "Fait — Financement par supplément d'impôt sur le revenu, y compris sur les actifs.",
        "Hypothèse — Capacité contributive suffisante de l'IR sans amputation des droits déjà servis ; frontière de durée administrativement nette.",
        "Choix de valeur — Privilégier la récompense d'une carrière complète et son rang budgétaire sur la pauvreté des carrières incomplètes et d'autres extensions."
      ],
      "reconstruction": "Meilleur équivalent compatible (simple guide) : Saule seul, qui reproduit à l'identique l'instrument monétaire (max(0, 1 200 - P) à 65 ans, taux plein, durée complète, exportable, neutralisé, financé par IR). Aucun assemblage avec Hêtre ou Pinson ne restitue le montant exportable ni l'effet de seuil de carrière complète.",
      "perte": "Si l'on retire Orme pour garder Saule, l'instrument monétaire survit mais son rang externe disparaît : Saule laisse le rang externe ouvert et ne bloque plus les trimestres de soins ni la baisse de cotisations en S3. Le lecteur perd aussi la possibilité de choisir la récompense de carrière seule sans financer le volet foyer de Saule (même si une personne plus pauvre reste dehors).",
      "contre_exemple": "Cas limite S1 : à 67 ans, P = 900 €, taux plein, A (durée complète) touche +300 € (1 343,59 € en résidence, 1 200 € hors résidence) mais B (manque 1 trimestre de soin) touche 0 € (1 043,59 € en résidence, 900 € hors résidence). Variation : +1 trimestre validé (crédit suffisant) fait sauter B de 0 à +300 € ; hors résidence, l'écart de 300 € demeure. Inversion d'avis : preuve que le rang externe d'Orme n'est pas opposable en S3 et que le volet foyer de Saule est facultatif/séparable sans surcoût contraint.",
      "avis": "Conserver comme option distincte (en clarifiant son articulation de cumul avec le minimum et avec Hêtre/Saule). Condition de réfutation : alignement démontré du rang externe de Saule sur celui d'Orme assorti de la séparabilité du volet foyer de Saule.",
      "preuves": [
        "Orme · Objet et choix",
        "Orme · Moyens",
        "Orme · Charge",
        "Orme · Limite",
        "S1",
        "S2",
        "S3"
      ],
      "inconnues": [
        "Périmètre exact de la durée validée complète (trimestres assimilés ou réputés cotisés).",
        "Barème, assiette et progressivité du supplément d'IR.",
        "Règle d'inclusion ou d'exclusion du versement d'Orme dans R en cas de cumul avec Hêtre.",
        "Traitement des aides existantes autres que le minimum vieillesse.",
        "Coût budgétaire total sur 5 ans."
      ]
    },
    {
      "code": "Hêtre",
      "regle": "Quand une personne atteint 65 ans, réside dans le pays, a liquidé ses droits exigibles (ou n'en a pas) et dispose de R < 1 200 €, alors le législateur lui verse personnellement 75 % de l'écart positif (1 200 - R), sans test de durée et neutralisé dans les aides existantes, avant de nouvelles bonifications ou une baisse des cotisations, même si elle vit dans un couple aisé. Décideur : législateur (5 ans). Bénéficiaire : résident de 65+ (0,75 × max(0, 1 200 - R) personnel). Porteurs de risque : contribuables à l'IR (actifs inclus), non-résidents exclus, ménages pauvres restant sous 1 200 € (taux 75 %), bénéficiaires de bonifications ou baisses de cotisations primés en S3. Repères : Hêtre · Objet et choix, Hêtre · Moyens, Hêtre · Charge, Hêtre · Limite, S1, S2, S3.",
      "mecanismes": [
        "Fait — Versement personnel de 75 % de max(0, 1 200 - R) dès 65 ans en résidence, après liquidation des droits exigibles (ou inexistants), sans condition de durée.",
        "Fait — Neutralisation dans les aides existantes.",
        "Fait — Priorité explicite sur la marge libre avant nouvelles bonifications ou baisse de cotisations.",
        "Fait — Financement par supplément d'impôt sur le revenu, y compris sur les actifs.",
        "Hypothèse — Le versement nominatif améliore l'autonomie personnelle (bien que la Limite rappelle que l'accès effectif à l'argent reste distinct).",
        "Choix de valeur — Garantir des ressources propres individuelles aux 65+ résidents indépendamment de la carrière et des revenus du conjoint, en priorité externe."
      ],
      "reconstruction": "Meilleur assemblage compatible : Orme (individualisation hors foyer des carrières complètes + rang externe) combiné à Saule (volet 2 pour les ménages modestes résidents). Aucun simple guide ni assemblage du paquet ne reproduit un droit individuel sans test de durée ni condition de revenus du foyer.",
      "perte": "Sans Hêtre, en S2b (conjoint à 2 000 €, personne B à carrière incomplète, P = 900 €, transfert privé nul), ni Orme (0 €) ni Saule (0 €, car H = 2 900 > 1 850) ne versent de ressource propre, alors qu'Hêtre verse +225 € personnels. En S2a (A durée complète + conjoint à 500 € incomplet), Saule absorbe le volet foyer (0 € au conjoint) alors qu'Hêtre verse +442,43 € au conjoint. Si l'instrument survivait sans son rang externe, il pourrait être évincé en S3 par des soins ou une baisse de cotisations.",
      "contre_exemple": "Cas limite S2b : personne B (P = 900 €, R = 900 €, carrière incomplète) avec conjoint à 2 000 €. Si transfert privé = 0, Hêtre corrige la dépendance (+225 € -> 1 125 €). Variation transfert privé = 300 € : Hêtre verse toujours +225 € (1 425 € effectifs) malgré un couple aisé qui partage déjà. Variation résidence (S1) : hors résidence, Hêtre tombe à 0 €. Inversion d'avis : preuve que le versement nominatif n'assure pas d'accès effectif à l'argent ou qu'une autre carte ouvre un droit personnel sans test de durée ni de foyer.",
      "avis": "Conserver comme option distincte (clarifier l'articulation de R en cas de cumul avec Orme/Saule et l'exigibilité si l'âge légal dépasse 65 ans). Condition de réfutation : preuve d'ineffectivité de l'autonomie individuelle par versement nominatif ou création d'un substitut sans test de carrière ni de foyer.",
      "preuves": [
        "Hêtre · Objet et choix",
        "Hêtre · Moyens",
        "Hêtre · Charge",
        "Hêtre · Limite",
        "S1",
        "S2",
        "S3"
      ],
      "inconnues": [
        "Liste exacte des aides existantes neutralisées.",
        "Ordre de calcul de R en cas de cumul avec Orme ou Saule.",
        "Portée de la condition « droits exigibles liquidés » si l'âge légal dépasse 65 ans (interaction avec If).",
        "Barème du supplément d'IR et coût total sur 5 ans.",
        "Dispositifs éventuels garantissant l'accès effectif du titulaire aux sommes versées."
      ]
    },
    {
      "code": "Pin",
      "regle": "Quand un salarié subit une rupture ou engage une reconversion admise, alors le législateur lui garantit un complément différentiel de revenu jusqu'à cinq mois sur douze selon salaire et revenus effectivement servis, des formations et une mutualisation de contrats, financés par la paie, une refonte d'allègements et une modulation selon ruptures, même si certains employeurs paient davantage avec un risque de sélection. Décideur : législateur (5 ans). Bénéficiaire : actif en rupture ou reconversion admise (complément ≤ 5 mois/12 + formations + mutualisation). Porteurs de risque : employeurs à fortes ruptures (modulation), assiette salariale, candidats exposés à la sélection, salariés en transition longue (> 5 mois/12) ou à la retraite (aucune garantie). Repères : Pin · Objet et choix, Pin · Moyens, Pin · Charge, Pin · Limite, S4.",
      "mecanismes": [
        "Fait — Complément différentiel plafonné à 5 mois sur 12, calculé selon salaire antérieur et revenus effectivement servis, après rupture ou reconversion admise.",
        "Fait — Formations et mutualisation de contrats.",
        "Fait — Financement par la paie, refonte d'allègements et modulation des contributions selon les ruptures.",
        "À instruire — Taux de remplacement du complément, définition de « reconversion admise », règles de mutualisation et contenu de la refonte d'allègements.",
        "Hypothèse — La modulation responsabilise sans provoquer une sélection détruisant l'emploi des profils fragiles.",
        "Choix de valeur — Sécuriser le revenu durant une transition professionnelle courte en imputant davantage le coût aux employeurs générateurs de ruptures."
      ],
      "reconstruction": "Meilleur assemblage compatible : If (épargne professionnelle portable + instruction d'adaptation/reclassement) + Pinson (sortie vers 62 ans seulement). Aucune carte du paquet ne sert de simple guide pour un complément différentiel collectif après rupture.",
      "perte": "Sans Pin, en S4 (étape rupture, puis poste incompatible sans offre de remplacement avant 62 ans), aucun droit ne garantit un revenu différentiel lié au salaire antérieur ni un financement dédié aux formations de reconversion et à la mutualisation de contrats. Le rang externe de Pin étant déjà silencieux, son absence de priorité en S3 est native.",
      "contre_exemple": "Cas limite S4 (étape 4) : salarié sur poste incompatible sans offre de remplacement licencié à 55 ans. Pin verse le complément et forme jusqu'à 5 mois sur 12, puis le droit s'éteint au 6e mois sans continuité ni protection de la pension finale. Variation : si la transition dure 4 mois, Pin couvre intégralement l'épisode ; si elle dure 14 mois, 9 mois restent découverts. Inversion d'avis : preuve que le taux du complément (inconnu) n'améliore pas le droit de départ ou que la sélection à l'embauche exclut la cible même de Pin.",
      "avis": "Conserver comme option distincte et clarifier (préciser taux/plafond du complément, critères de reconversion admise et nature de la refonte d'allègements ; présentable aussi comme mécanisme combinable avec Frêne, If ou Pinson). Condition de réfutation : existence d'un autre mécanisme de revenu différentiel post-rupture dans le paquet (absent) ou démonstration d'un effet net nul après paramétrage.",
      "preuves": [
        "Pin · Objet et choix",
        "Pin · Moyens",
        "Pin · Charge",
        "Pin · Limite",
        "S3",
        "S4"
      ],
      "inconnues": [
        "Taux de remplacement, plancher et plafond du complément différentiel.",
        "Critères et autorité qualifiant une « reconversion admise ».",
        "Barème de modulation selon ruptures et modalités de la refonte d'allègements (hausse ou baisse nette de cotisations ?).",
        "Statut juridique et financement de la mutualisation de contrats.",
        "Couverture ou exclusion des non-salariés et coût total sur 5 ans."
      ]
    },
    {
      "code": "Saule",
      "regle": "Quand une personne atteint 65 ans après liquidation, alors le législateur verse d'abord l'écart positif (1 200 - P) si elle a taux plein et durée validée complète (exportable), puis complète en résidence H augmenté de ce versement à 1 200 € seul ou 1 850 € à deux (à parts égales si deux éligibles, même sans carrière), les deux étant neutralisés dans le minimum existant, à rang budgétaire externe ouvert, même si le conjoint dépend du partage privé. Décideur : législateur (5 ans). Bénéficiaires : Volet 1 = 65+ taux plein durée complète (max(0, 1 200 - P) exportable) ; Volet 2 = foyer résident 65+ (max(0, 1 200 ou 1 850 - (H + V1))). Porteurs de risque : contribuables à l'IR (actifs inclus), conjoints sans carrière dont le Volet 2 est absorbé par le Volet 1 ou par les revenus du conjoint (S2), non-résidents à carrière incomplète, bénéficiaires potentiels exposés à l'arbitrage externe en S3. Repères : Saule · Objet et choix, Saule · Moyens, Saule · Charge, Saule · Limite, S1, S2, S3.",
      "mecanismes": [
        "Fait — Volet 1 (exportable) : max(0, 1 200 - P) à 65 ans après liquidation, taux plein et durée validée complète (identique à l'instrument d'Orme).",
        "Fait — Volet 2 (en résidence) : complément de foyer portant H + V1 à 1 200 € seul ou 1 850 € à deux, réparti à parts égales si deux éligibles, même sans carrière.",
        "Fait — Neutralisation des deux volets dans le minimum existant.",
        "Fait — Ordre interne impératif (V1 puis V2 avec absorption) et rang externe ouvert.",
        "Fait — Financement par supplément d'impôt sur le revenu, y compris sur les actifs.",
        "Hypothèse — Le partage au sein du foyer protège effectivement le conjoint lorsque V2 est absorbé.",
        "Choix de valeur — Articuler en interne récompense de carrière hors foyer puis plancher familial, sans verrouiller la priorité externe face à d'autres extensions."
      ],
      "reconstruction": "Meilleur assemblage compatible : Orme (reconstruit V1 mais ajoute un rang externe contraignant) + Hêtre (soutient les carrières incomplètes résidentes mais sur R individuel à 75 % et non sur H à 100 % jusqu'à 1 200 / 1 850 €). Aucun simple guide ne reconstruit le plancher familial de Volet 2.",
      "perte": "Sans Saule, on perd le plancher de foyer à 100 % sur H (en S1 résidence, B atteint 1 200 € sous Saule contre 1 043,59 € sous Orme et 1 160,90 € sous Hêtre), la capacité de cibler les foyers modestes en excluant les couples aisés (0 € en S2b pour B vs +225 € sous Hêtre), ainsi que la combinaison d'une récompense de carrière avec un rang externe ouvert (en S3, Saule laisse la marge arbitrable face aux soins ou baisses de cotisations).",
      "contre_exemple": "Cas limite S2a : couple résident, A (durée complète, P = 900 €) et conjoint (incomplet, P = 500 €), H initial = 1 620,18 € (R1 = 1 010,09 €, R2 = 610,09 €). Saule V1 verse +300 € à A -> H + V1 = 1 920,18 € > 1 850 € -> V2 = 0 € par absorption : le conjoint reste à 610,09 € si le transfert privé est nul. Variation : si A perd 1 trimestre (devient B), V1 = 0 € et V2 verse +229,82 € (+114,91 € chacun -> conjoint à 725,00 €) : la carrière complète de A prive le conjoint du V2. Inversion d'avis : démonstration que V1 et V2 sont juridiquement indivisibles (empêchant la scission) ou que le partage privé n'existe pas dans les couples ciblés.",
      "avis": "Scinder en deux composantes combinables (Volet 1 carrière = instrument d'Orme ; Volet 2 plancher familial 1 200 / 1 850 €) tout en préservant l'option de séquence interne avec absorption et en clarifiant le rang externe. Condition de réfutation : preuve que le choix politique de Saule est strictement indivisible entre ses deux volets et que sa séparation dénature le compromis.",
      "preuves": [
        "Saule · Objet et choix",
        "Saule · Moyens",
        "Saule · Charge",
        "Saule · Limite",
        "S1",
        "S2",
        "S3"
      ],
      "inconnues": [
        "Rang externe face aux bonifications, baisses de cotisations, Orme et Hêtre en S3.",
        "Éligibilité et plafond du Volet 2 lorsqu'un seul membre du couple a 65 ans ou a liquidé.",
        "Modalités d'ouverture « après liquidation, même sans carrière » pour le Volet 2.",
        "Barème du supplément d'IR et coût total sur 5 ans."
      ]
    },
    {
      "code": "Frêne",
      "regle": "Quand un salarié est en poste, alors le législateur abaisse la référence hebdomadaire à 34, puis 33, puis 32 heures, préserve le salaire mensuel au minimum salarial, impose la prévenance des plannings et octroie équipements et aides contre preuve du temps libéré, financés par la paie privée et les distributions, même si la relève coûte cher et expose à la fermeture si le recrutement est impossible. Décideur : législateur (5 ans). Bénéficiaires : salariés en poste (temps libéré, minimum salarial préservé, prévenance, équipements) et employeurs prouvant le temps libéré (aides). Porteurs de risque : employeurs privés et bénéficiaires de distributions, entreprises/salariés exposés à la fermeture faute de recrutement, salariés au-dessus du minimum salarial et futurs retraités (effets non fixés). Repères : Frêne · Objet et choix, Frêne · Moyens, Frêne · Charge, Frêne · Limite, S4.",
      "mecanismes": [
        "Fait — Référence hebdomadaire dégressive : 34 puis 33 puis 32 heures.",
        "Fait — Préservation du salaire mensuel au niveau du minimum salarial.",
        "Fait — Prévenance des plannings, équipements et aides publiques/mutualisées conditionnées à la preuve du temps libéré.",
        "Fait — Charge sur la paie privée et les distributions.",
        "À instruire — Règles de rotation/relève précise, maintien salarial au-dessus du minimum salarial et incidence sur le revenu après liquidation.",
        "Hypothèse — Le recrutement de relève et les équipements permettent d'absorber la baisse d'horaire sans fermetures généralisées.",
        "Choix de valeur — Privilégier le gain de temps libre hebdomadaire durant la vie active malgré le coût de la relève."
      ],
      "reconstruction": "Aucun simple guide ni assemblage des autres cartes compatibles ne réduit la durée hebdomadaire de travail. If partage seulement l'équipement des postes ; Pinson libère du temps en fin de vie (~62 ans), pas chaque semaine en poste.",
      "perte": "Sans Frêne, en S4 (étape salarié en poste), le lecteur perd totalement le choix d'une réduction collective du temps de travail hebdomadaire, la prévenance des plannings et la garantie mensuelle au minimum salarial sur horaire réduit. Le rang externe de Frêne est déjà ouvert.",
      "contre_exemple": "Cas limite S4 (salarié en poste dans un métier en tension) : recrutement de relève impossible -> risque de fermeture d'établissement, basculant le salarié en rupture sans filet de Frêne. Variation : salarié rémunéré au-dessus du minimum salarial -> maintien du salaire mensuel et des droits à retraite non garantis. Inversion d'avis : démonstration que la baisse d'horaire sans règle de rotation ni garantie de droits à retraite ampute les pensions et rend la cible 32h inapplicable sur 5 ans.",
      "avis": "Conserver comme option distincte et clarifier (instruire la rotation, le sort des salaires au-dessus du minimum salarial et l'effet sur la pension après liquidation). Condition de réfutation : preuve que l'absence de mécanisme de rotation et de neutralité retraite bloque toute mise en œuvre sur 5 ans ou apparition d'une autre carte offrant du temps hebdomadaire.",
      "preuves": [
        "Frêne · Objet et choix",
        "Frêne · Moyens",
        "Frêne · Charge",
        "Frêne · Limite",
        "S3",
        "S4"
      ],
      "inconnues": [
        "Maintien ou ajustement du salaire mensuel au-dessus du minimum salarial.",
        "Calendrier précis des paliers 34, 33 et 32 heures sur 5 ans.",
        "Organisation de la rotation dans les secteurs en tension et critères de la « preuve du temps libéré ».",
        "Effet sur la validation des trimestres et le revenu après liquidation.",
        "Inclusion ou non du secteur public (charge indiquée : paie privée et distributions)."
      ]
    },
    {
      "code": "If",
      "regle": "Quand la longévité évolue et qu'un actif poursuit sa carrière, alors le législateur lie l'âge de départ à la longévité avec préavis, prévoit l'instruction de l'adaptation et du reclassement avec équipement des postes, et établit une épargne professionnelle partagée portable avec crédit pour bas salaires et frais plafonnés, financée par les cotisants et le budget public, même si le départ est retardé pour certains et que l'épargne comporte un risque de rendement. Décideur : législateur (5 ans) et instances d'instruction non précisées. Bénéficiaires : actifs (épargne portable avec crédit bas salaires et frais plafonnés, équipement, instruction adaptation/reclassement). Porteurs de risque : travailleurs subissant un départ retardé ou un échec de reclassement sans issue fixée (S4), épargnants exposés au risque de rendement et au faible délai d'accumulation près de la retraite, cotisants et budget public. Repères : If · Objet et choix, If · Moyens, If · Charge, If · Limite, S4.",
      "mecanismes": [
        "Fait — Indexation de l'âge de départ sur la longévité avec préavis.",
        "Fait — Instruction de l'adaptation et du reclassement + équipement des postes.",
        "Fait — Épargne professionnelle partagée, portable, avec crédit pour bas salaires et plafonnement des frais.",
        "Fait — Financement par les cotisants et le budget public.",
        "À instruire — Issue juridique et financière d'un échec d'adaptation/reclassement (poste incompatible sans offre de remplacement en S4) et protection des générations proches de la retraite.",
        "Hypothèse — L'adaptation permet de prolonger l'emploi ; le rendement net de l'épargne reste favorable à long terme.",
        "Choix de valeur — Privilégier le maintien en activité lié à la longévité et l'accumulation de droits capitalisés portables malgré le risque de rendement."
      ],
      "reconstruction": "Meilleur assemblage compatible : Frêne (équipement des postes seulement) + Pin (formation/reconversion courte post-rupture). Aucune carte ne fournit de simple guide pour l'indexation de l'âge sur la longévité ni pour l'épargne professionnelle portable avec crédit bas salaires.",
      "perte": "Sans If, le lecteur perd l'indexation démographique de l'âge de départ, l'obligation d'instruction de l'adaptation/reclassement en poste et la constitution de droits d'épargne professionnelle portables à frais plafonnés. Son rang externe étant ouvert, aucune priorité S3 n'est perdue.",
      "contre_exemple": "Cas limite S4 (étape 4) : salarié proche de la retraite sur un poste incompatible sans offre de remplacement. L'âge de départ est retardé, le temps d'accumulation de l'épargne est trop court et l'issue d'un échec de reclassement n'est pas fixée -> vide de protection complet. Variation : actif jeune mobile -> la portabilité, le crédit bas salaires et les frais plafonnés produisent leur plein effet (sous réserve de rendement positif). Inversion d'avis : démonstration que le recul d'âge est techniquement indispensable pour financer le crédit bas salaires (interdisant la scission).",
      "avis": "Scinder et clarifier : séparer (1) l'axe « âge lié à la longévité + adaptation/reclassement » (dont l'issue d'échec doit impérativement être instruite) de (2) l'« épargne professionnelle portable avec crédit bas salaires et frais plafonnés », mécanisme combinable avec d'autres règles d'âge. Condition de réfutation : preuve d'indivisibilité financière ou juridique entre le recul de l'âge et l'épargne portable.",
      "preuves": [
        "If · Objet et choix",
        "If · Moyens",
        "If · Charge",
        "If · Limite",
        "S3",
        "S4"
      ],
      "inconnues": [
        "Issue garantie (retraite anticipée, indemnisation ou rupture) en cas d'échec d'adaptation/reclassement sans offre de remplacement (S4).",
        "Formule exacte d'indexation sur la longévité et durée du préavis.",
        "Caractère obligatoire ou facultatif de l'épargne, taux de cotisation, montant du crédit bas salaires et niveau du plafond de frais.",
        "Mode de liquidation de l'épargne (capital ou rente) et son inclusion éventuelle dans P ou R.",
        "Coût public sur 5 ans."
      ]
    },
    {
      "code": "Pinson",
      "regle": "Quand un actif atteint l'ouverture vers 62 ans ou justifie de périodes de soins résiduelles, alors le législateur permet de quitter le travail plus tôt avec quatre trimestres requis en moins, crédite jusqu'à huit trimestres de soins résiduels après rapprochement des périodes et coordonne les caisses, financés par la paie partagée et un prélèvement sur les fractions élevées des pensions et du capital, même si les prélèvements montent et exposent à perdre des compétences. Décideur : législateur (5 ans), mise en œuvre par les caisses coordonnées. Bénéficiaires : actifs proches de 62 ans (-4 trimestres requis) et assurés ayant des périodes de soins non superposées (≤ 8 trimestres). Porteurs de risque : employeurs/salariés (paie partagée), détenteurs de hautes pensions et de capital, employeurs perdant des compétences, carrières courtes restant proratisées sans montant garanti. Repères : Pinson · Objet et choix, Pinson · Moyens, Pinson · Charge, Pinson · Limite, S1, S3, S4.",
      "mecanismes": [
        "Fait — Ouverture de la retraite vers 62 ans.",
        "Fait — Réduction de 4 trimestres de la durée requise.",
        "Fait — Crédit jusqu'à 8 trimestres de soins résiduels après rapprochement des périodes (évite le double comptage avec des périodes déjà validées).",
        "Fait — Coordination des caisses.",
        "Fait — Financement par paie partagée et prélèvement sur fractions élevées des pensions et du capital.",
        "Hypothèse — Les prélèvements élargis équilibrent la charge ; la coordination des caisses réduit les pertes de droits.",
        "Choix de valeur — Privilégier la liberté de départ précoce et la reconnaissance des soins malgré la hausse des prélèvements et le risque de perte de compétences."
      ],
      "reconstruction": "Aucun simple guide ni assemblage des autres cartes compatibles ne permet de quitter le travail plus tôt vers 62 ans ni de créditer des trimestres de soins. Frêne libère du temps hebdomadaire sans départ anticipé ; Pin indemnise 5 mois post-rupture ; Orme/Hêtre/Saule n'agissent qu'à 65 ans sur le revenu.",
      "perte": "Sans Pinson, en S4 (retraite vers 62 ans ou poste incompatible à 62 ans) et en S1 (validation possible du trimestre de soin manquant de B avant liquidation ou par révision), le droit au départ anticipé et la reconnaissance de trimestres de soins disparaissent totalement. Son rang externe étant ouvert, Pinson reste subordonné à Orme et Hêtre en S3 lorsque la marge est limitée.",
      "contre_exemple": "Cas limite S1 : personne B à 67 ans, manque 1 trimestre de soin. Si Pinson s'applique (avant liquidation ou par révision) et le trimestre est résiduel (crédit suffisant), B complète sa durée ; variation : si la période de soin chevauche un trimestre déjà validé (crédit insuffisant après rapprochement) ou si le stock déjà liquidé est exclu, B ne reçoit rien. De même en S4, avant ~62 ans sur un poste incompatible, Pinson n'ouvre aucun droit ; et une carrière courte reste proratisée sans montant garanti. Inversion d'avis : existence d'une autre carte ouvrant la sortie vers 62 ans (absente) ou preuve d'impossibilité de financer l'ouverture sur 5 ans sans amputer des acquis.",
      "avis": "Conserver comme option distincte et clarifier (préciser l'application au stock vs flux, les seuils de prélèvement sur pensions/capital, et signaler que les trimestres de soins résiduels et la coordination des caisses sont des mécanismes combinables distincts de l'âge d'ouverture). Condition de réfutation : démonstration d'un substitut offrant le départ vers 62 ans ou d'une impossibilité de financement sur 5 ans.",
      "preuves": [
        "Pinson · Objet et choix",
        "Pinson · Moyens",
        "Pinson · Charge",
        "Pinson · Limite",
        "S1",
        "S3",
        "S4"
      ],
      "inconnues": [
        "Âge exact (« vers 62 ans ») et calendrier d'application sur 5 ans.",
        "Rétroactivité ou non pour les pensions déjà liquidées (ex. S1 à 67 ans).",
        "Définition juridique des périodes de « soins » et règles détaillées du rapprochement des périodes.",
        "Seuils et taux des prélèvements sur fractions élevées des pensions et du capital.",
        "Effet exact sur la décote/proratisation et coût total sur 5 ans."
      ]
    }
  ],
  "paires": [
    {
      "codes": [
        "Orme",
        "Hêtre"
      ],
      "situation": "Public, date (65+, 5 ans), financement (IR actifs inclus) et autorité identiques : comparaison directe. Séparation en S1 (A touche +300 € sous Orme vs +117,31 € sous Hêtre ; B touche 0 € vs +117,31 € ; hors résidence A garde +300 € sous Orme vs 0 € sous Hêtre) et S2b (B carrière incomplète, conjoint à 2 000 € : 0 € Orme vs +225 € Hêtre). Rapprochement en S3 (toutes deux priment avant bonifications et baisse de cotisations) et S2b pour A (toutes deux versent personnellement malgré le couple aisé).",
      "decisions": {
        "Orme": "Verse max(0, 1 200 - P) exportable si 65+, taux plein et durée complète (+300 € pour A, 0 € pour B en S1/S2) ; prime avant soins/baisse cotisations en S3.",
        "Hêtre": "Verse personnellement 0,75 × max(0, 1 200 - R) en résidence sans test de durée (+117,31 € pour A et B en S1 résidence ; +225 € pour B en S2b ; 0 € hors résidence) ; prime avant soins/baisse cotisations en S3."
      },
      "relation": "priorité distincte",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit, mais double contrainte : (1) conflit de ressources en S3 si la marge ne finance qu'une extension (rangs externes égaux non hiérarchisés entre eux) ; (2) ordre de calcul impératif pour éviter un double comptage de l'écart à 1 200 € sur A en résidence (sans inclusion d'Orme dans R, A cumulerait +300 € et +117,31 € = +417,31 € ; avec inclusion dans R, R = 1 343,59 € et Hêtre = 0 €). Refuser Orme sacrifie la prime carrière complète et l'exportabilité ; refuser Hêtre prive d'autonomie les carrières incomplètes en résidence.",
      "objection": "Le rapprochement sur S2b pour A ou sur le rang S3 ne prouve aucune équivalence : S1 (B et hors résidence) et S2b (B) montrent deux principes irréductibles. La conclusion sur le cumul basculerait en « incompatible » seulement sous contrainte de marge stricte à 1 extension (S3).",
      "preuves": [
        "Orme · Objet et choix",
        "Orme · Moyens",
        "Hêtre · Objet et choix",
        "Hêtre · Moyens",
        "S1",
        "S2",
        "S3"
      ]
    },
    {
      "codes": [
        "Orme",
        "Pin"
      ],
      "situation": "Même législateur (5 ans), mais publics et moments distincts en S4 (retraités 65+ vs actifs en rupture/reconversion ≤ 5 mois/12) : comparaison possible sur la chronologie S4 et la marge budgétaire S3. Séparation en S1 (Orme agit sur A, Pin = 0) et S4 étape 2 (Pin indemnise la rupture, Orme = 0). Rapprochement en S4 (succession possible transition active puis retraite) et S3 (concurrence sur marge libre interchangeable).",
      "decisions": {
        "Orme": "Verse +300 € à A (65+, carrière complète) et bloque soins/baisse de cotisations en S3 ; n'agit pas sur la rupture en S4.",
        "Pin": "Verse un complément différentiel ≤ 5 mois/12 + formation après rupture/reconversion en S4 ; n'agit pas à la retraite (S1)."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Aucune exclusion de droit ni double comptage de prestation (moments distincts). Conflit de ressources en S3 si la marge libre interchangeable ne couvre qu'une extension : le rang mutuel est ouvert, sauf si la « refonte d'allègements » de Pin équivaut à une baisse nette de cotisations, auquel cas Orme prime. Refuser l'une laisse découvert soit les ruptures actives, soit les carrières complètes à petite pension.",
      "objection": "Leurs assiettes de financement d'origine diffèrent (IR vs paie/allègements), mais S3 impose une marge interchangeable : si l'assiette de Pin est isolée et auto-équilibrée, le cumul devient directement compatible.",
      "preuves": [
        "Orme · Moyens",
        "Orme · Charge",
        "Pin · Moyens",
        "Pin · Charge",
        "Pin · Limite",
        "S1",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Orme",
        "Saule"
      ],
      "situation": "Public, date (65+), financement (IR) et autorité identiques : comparaison directe décisive. Séparation en S1 résidence pour B (Orme = 0 € vs Saule V2 = +156,41 € -> 1 200 €), en S2a pour couple incomplet (Orme = 0 € vs Saule V2 = +229,82 €) et en S3 (Orme prime avant soins/baisse de cotisations alors que Saule laisse le rang externe ouvert). Rapprochement total en S1 hors résidence (A : +300 €, B : 0 €) et pour A en S1 résidence et S2b (+300 € chacun).",
      "decisions": {
        "Orme": "Verse max(0, 1 200 - P) exportable si carrière complète uniquement (+300 € à A, 0 € à B) et impose son rang prioritaire avant bonifications et baisse de cotisations (S3).",
        "Saule": "Verse le même Volet 1 (+300 € à A), ajoute en résidence un Volet 2 portant H + V1 à 1 200 / 1 850 € (+156,41 € à B en S1), mais laisse son rang externe ouvert (S3)."
      },
      "relation": "priorité distincte",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit explicite, mais double comptage intégral du Volet 1 en cas de cumul brut : A en S1 toucherait deux fois +300 € (+600 €) pour le même écart de 300 € à 1 200 €, doublant droit et coût. Le cumul exige de dédupliquer Volet 1 et de trancher la contradiction de rang externe en S3 (verrouillé vs ouvert). Refuser Orme fait perdre le rang externe prioritaire et le ciblage carrière seule ; refuser Saule supprime le plancher foyer des carrières incomplètes.",
      "objection": "L'identité exacte des résultats sur A et hors résidence ne suffit pas à démontrer l'équivalence : l'épreuve du rang disparu (S3) et le sort de B en S1 prouvent que Saule ne préserve ni le rang prioritaire ni le ciblage exclusif d'Orme.",
      "preuves": [
        "Orme · Objet et choix",
        "Orme · Moyens",
        "Saule · Objet et choix",
        "Saule · Moyens",
        "Saule · Limite",
        "S1",
        "S2",
        "S3"
      ]
    },
    {
      "codes": [
        "Orme",
        "Frêne"
      ],
      "situation": "Même législateur, publics et moments distincts en S4 (salariés en poste vs retraités 65+) : comparaison possible sur le cycle de vie S4 et la marge S3. Séparation en S4 étape 1 (Frêne réduit à 34/33/32h, Orme = 0) et étape 3 / S1 (Orme garantit 1 200 € sur carrière complète, Frêne ne fixe pas le revenu après liquidation). Rapprochement sur un parcours complet S4 (temps libéré actif puis garantie carrière complète).",
      "decisions": {
        "Orme": "Garantit 1 200 - P à 65 ans après carrière complète (+300 € pour A en S1) ; n'agit pas sur l'horaire en poste.",
        "Frêne": "Réduit l'horaire hebdomadaire (34 -> 33 -> 32h) avec minimum salarial préservé en poste ; ne fixe aucun revenu de retraite."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ni double comptage de prestation. Deux conditions : (1) conflit de ressources en S3 si la marge interchangeable ne finance qu'une extension (rang mutuel ouvert, financements d'origine distincts : IR vs paie privée/distributions) ; (2) risque d'interaction technique non fixé dans Frêne : si la baisse d'horaire réduisait la validation des trimestres, elle ferait perdre l'accès au seuil de durée complète d'Orme. Refuser l'une prive soit de temps hebdomadaire actif, soit de récompense de carrière à 65 ans.",
      "objection": "Si Frêne préserve intégralement la validation de durée complète (inconnu), l'interaction technique négative disparaît.",
      "preuves": [
        "Orme · Moyens",
        "Orme · Limite",
        "Frêne · Moyens",
        "Frêne · Charge",
        "Frêne · Limite",
        "S1",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Orme",
        "If"
      ],
      "situation": "Même législateur ; publics partiellement distincts mais articulés au passage à la retraite (S4). Séparation en S1 (67 ans déjà liquidés : Orme verse +300 € à A, If = 0) et S4 étapes 1-2 (If organise adaptation, épargne portable et âge lié à la longévité ; Orme = 0 avant 65 ans liquidés). Rapprochement en S4 : le maintien en emploi d'If peut aider à atteindre la durée complète d'Orme, mais l'âge indexé d'If peut retarder la liquidation requise par Orme.",
      "decisions": {
        "Orme": "Verse max(0, 1 200 - P) dès 65 ans après liquidation taux plein + durée complète, sans risque de rendement.",
        "If": "Lie l'âge de départ à la longévité, instruit adaptation/reclassement et crée une épargne portable (risque de rendement) sans garantir de montant plancher."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit, mais trois conditions : (1) si l'indexation longévité d'If repousse la liquidation après 65 ans, le bénéfice d'Orme est mécaniquement différé ; (2) si la rente d'épargne d'If entre dans P (tous régimes), elle réduit euro pour euro le complément d'Orme (éviction marginale, sans double comptage si comptabilisée) ; (3) conflit de ressources en S3 si marge = 1 extension (budget public/cotisants vs IR). Refuser Orme laisse le retraité sans plancher garanti ; refuser If supprime l'épargne portable et l'ajustement longévité.",
      "objection": "Si l'épargne d'If sort en capital hors P, Orme et If s'additionnent sans éviction ; si elle sort en rente incluse dans P, Orme absorbe le gain d'épargne des bas salaires sous 1 200 €.",
      "preuves": [
        "Orme · Moyens",
        "Orme · Charge",
        "If · Moyens",
        "If · Charge",
        "If · Limite",
        "S1",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Orme",
        "Pinson"
      ],
      "situation": "Même législateur, champ retraite commun, âges et mécanismes différents : comparaison directe en S1, S3 et S4. Séparation nette en S3 (marge pour 1 extension : Orme bloque les nouvelles bonifications de soins de Pinson), en S4 (Pinson ouvre vers 62 ans sans montant garanti ; Orme garantit 1 200 € à 65 ans sur carrière complète) et en S1 (A touche +300 € sous Orme vs 0 € sous Pinson ; B touche 0 € sous Orme vs gain possible d'un trimestre de soin sous Pinson). Rapprochement en cumul S1/S4 : les -4 trimestres et trimestres de soins de Pinson peuvent faire franchir à B le seuil de durée complète d'Orme.",
      "decisions": {
        "Orme": "Prime avant nouvelles bonifications (S3) ; verse +300 € à A et 0 € à B en S1 ; n'ouvre rien avant 65 ans en S4.",
        "Pinson": "Ouvre le départ vers 62 ans (-4 trimestres requis, ≤ 8 trimestres de soins résiduels) sans garantir de montant ; peut qualifier B en S1 si rétroactif et crédit résiduel suffisant."
      },
      "relation": "priorité distincte",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit sur les prestations, MAIS exclusion de rang en S3 si la marge ne finance qu'une extension (Orme prime explicitement avant les nouvelles bonifications de soins de Pinson). Avec marge pour 2 extensions, le cumul est compatible mais génère un coût en cascade : l'assouplissement de durée de Pinson élargit le nombre d'éligibles à Orme (pas de double comptage de prestation, mais élargissement d'assiette), et un départ à 62 ans sous Pinson attend 65 ans pour toucher Orme. Refuser Pinson laisse B exclu au trimestre près et ferme le départ précoce ; refuser Orme laisse les pensions sans plancher 1 200 €.",
      "objection": "Si Pinson ne s'applique pas au stock déjà liquidé (S1 à 67 ans) ou si le trimestre de soin de B est absorbé par le rapprochement des périodes, la synergie sur S1 disparaît.",
      "preuves": [
        "Orme · Objet et choix",
        "Orme · Moyens",
        "Orme · Limite",
        "Pinson · Objet et choix",
        "Pinson · Moyens",
        "Pinson · Limite",
        "S1",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Hêtre",
        "Pin"
      ],
      "situation": "Même législateur, publics et moments différents en S4 (actifs en rupture ≤ 5 mois/12 vs résidents 65+) : comparaison via S4 et S3. Séparation en S4 étape 2 (Pin indemnise la rupture, Hêtre = 0) et étape 3 / S1-S2 (Hêtre verse des ressources propres à 65+ en résidence, Pin = 0). Rapprochement sur le cycle de vie S4 : les deux sécurisent les parcours heurtés sans exiger de carrière complète à 65 ans.",
      "decisions": {
        "Hêtre": "Verse personnellement 75 % de (1 200 - R) dès 65 ans en résidence sans test de durée ; prime avant bonifications/baisse de cotisations en S3.",
        "Pin": "Verse un complément différentiel ≤ 5 mois/12 + formation après rupture/reconversion ; aucun montant à la retraite."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ni double comptage de prestation. Conflit de ressources en S3 si la marge interchangeable se limite à 1 extension (rang mutuel ouvert, sauf si la refonte d'allègements de Pin constitue une baisse de cotisations, auquel cas Hêtre prime). Refuser Pin expose aux ruptures actives ; refuser Hêtre laisse sans autonomie propre à 65 ans les carrières hachées.",
      "objection": "Hors contrainte budgétaire S3 et hors requalification de la refonte d'allègements en baisse de cotisations, le cumul est pleinement compatible.",
      "preuves": [
        "Hêtre · Moyens",
        "Hêtre · Charge",
        "Pin · Moyens",
        "Pin · Charge",
        "Pin · Limite",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Hêtre",
        "Saule"
      ],
      "situation": "Public, date (65+), financement (IR) et autorité identiques : comparaison directe centrale. Séparation majeure en S2b (conjoint à 2 000 €, B incomplète, transfert privé nul : Hêtre = +225 € personnels vs Saule = 0 €), S2a (A complète + conjoint à 500 € : Hêtre verse +442,43 € au conjoint vs Saule = 0 € par absorption), S1 hors résidence (Saule V1 exporte +300 € pour A vs Hêtre = 0 €) et S3 (Hêtre prime avant soins/baisse cotisations vs Saule rang externe ouvert). Rapprochement en S1 résidence pour B (les deux améliorent le revenu sans durée complète et neutralisent dans le minimum : +117,31 € vs +156,41 €).",
      "decisions": {
        "Hêtre": "Verse 75 % de (1 200 - R) à chaque résident de 65+ (+117,31 € à A et B en S1 ; +225 € à B en S2b ; +442,43 € au conjoint en S2a) ; priorité externe explicite en S3.",
        "Saule": "Verse V1 (+300 € à A, exportable) puis V2 sur H en résidence (+156,41 € à B en S1 ; 0 € au conjoint en S2a par absorption ; 0 € à B en S2b) ; rang externe ouvert en S3."
      },
      "relation": "priorité distincte",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit, mais deux contraintes fortes : (1) double comptage de la couverture de l'écart à 1 200 € si cumulés sans ordre de calcul (en S1 résidence, B cumulerait +156,41 € de Saule et +117,31 € d'Hêtre = 1 317,31 € ; si Saule est inclus dans R avant Hêtre, Hêtre tombe à 0 € pour A et B en S1 tout en restant actif pour le conjoint en S2a et B en S2b) ; (2) conflit de ressources en S3 si la marge ne permet qu'une extension (rang mutuel non fixé). Refuser Hêtre maintient la dépendance financière du conjoint ; refuser Saule supprime la prime carrière exportable et le seuil intégral à 1 200 € seul.",
      "objection": "En combinant Saule d'abord puis Hêtre sur R augmenté de Saule, le cumul élimine le double comptage tout en corrigeant l'absorption du conjoint en S2a, mais au prix d'un budget cumulé plus élevé.",
      "preuves": [
        "Hêtre · Objet et choix",
        "Hêtre · Moyens",
        "Hêtre · Limite",
        "Saule · Objet et choix",
        "Saule · Moyens",
        "Saule · Limite",
        "S1",
        "S2",
        "S3"
      ]
    },
    {
      "codes": [
        "Hêtre",
        "Frêne"
      ],
      "situation": "Même législateur, publics et moments distincts en S4 (actifs en poste vs résidents 65+) : comparaison via S4 et S3. Séparation en S4 étape 1 (Frêne réduit à 34/33/32h, Hêtre = 0) et étape 3 / S1-S2 (Hêtre verse des ressources propres à 65+ en résidence, Frêne ne fixe pas le revenu après liquidation). Rapprochement sur le parcours S4 : Hêtre n'exige aucune durée complète et amortirait à 65 ans un éventuel manque à gagner de pension non fixé par Frêne.",
      "decisions": {
        "Hêtre": "Garantit 75 % de l'écart de R à 1 200 € dès 65 ans en résidence, sans test de durée ; n'agit pas sur le temps de travail actif.",
        "Frêne": "Réduit la durée hebdomadaire (34 -> 33 -> 32h) avec minimum salarial préservé ; ne fixe pas le revenu après liquidation."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ni double comptage de prestation. Conflit de ressources uniquement en S3 si la marge interchangeable se limite à 1 extension (rang mutuel ouvert, financements d'origine distincts : IR vs paie privée/distributions). Refuser l'une prive soit de temps libre hebdomadaire actif, soit d'autonomie financière après 65 ans.",
      "objection": "Si Frêne venait à réduire les pensions futures (point non fixé), le coût marginal d'Hêtre augmenterait mécaniquement de 75 % de la baisse de R sous 1 200 €.",
      "preuves": [
        "Hêtre · Moyens",
        "Hêtre · Charge",
        "Frêne · Moyens",
        "Frêne · Charge",
        "Frêne · Limite",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Hêtre",
        "If"
      ],
      "situation": "Même législateur ; publics distincts mais articulés à 65 ans (S4). Séparation en S1/S2 (67 ans : Hêtre agit sur R < 1 200 € sans condition de carrière, If = 0) et S4 étapes 1-2 (If gère adaptation, épargne portable et âge lié à la longévité ; Hêtre = 0 avant 65 ans). Rapprochement en S4 : Hêtre amortit à 75 % en résidence le risque de rendement ou de faible accumulation de l'épargne d'If.",
      "decisions": {
        "Hêtre": "Verse 75 % de (1 200 - R) dès 65 ans en résidence après liquidation des droits exigibles (ou inexistants), sans risque de rendement.",
        "If": "Lie l'âge légal à la longévité, équipe/adapte les postes et crée une épargne portable soumise au risque de rendement."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit, mais trois interactions : (1) si l'âge légal d'If dépasse 65 ans, l'application de la clause « droits exigibles liquidés ou inexistants » d'Hêtre à 65 ans devient ambiguë ; (2) les revenus tirés de l'épargne d'If entrent dans R et réduisent Hêtre de 75 % par euro (forte éviction marginale pour les bas revenus, sans double comptage si comptabilisés) ; (3) conflit de ressources en S3 si marge = 1 extension. Refuser Hêtre laisse sans filet individuel l'échec d'accumulation d'If ; refuser If supprime l'épargne portable et l'ajustement longévité.",
      "objection": "La taxation implicite de 75 % exercée par Hêtre sur les revenus de l'épargne d'If sous 1 200 € affaiblit l'incitation du crédit bas salaires d'If, sauf neutralisation explicite absente du texte.",
      "preuves": [
        "Hêtre · Moyens",
        "Hêtre · Charge",
        "If · Moyens",
        "If · Charge",
        "If · Limite",
        "S1",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Hêtre",
        "Pinson"
      ],
      "situation": "Même législateur, champ retraite commun, âges et cibles distincts : comparaison directe en S1, S2, S3 et S4. Séparation en S3 (marge pour 1 extension : Hêtre prime explicitement avant les nouvelles bonifications de soins de Pinson), en S4 (Pinson ouvre vers 62 ans sans montant garanti ; Hêtre n'agit qu'à 65 ans en résidence) et en S2b (Hêtre verse +225 € à B ; Pinson ne garantit rien). Rapprochement en cumul S4 (marge ≥ 2) : Hêtre complète à 65 ans en résidence les carrières courtes proratisées de Pinson.",
      "decisions": {
        "Hêtre": "Prime avant nouvelles bonifications (S3) ; verse 75 % de (1 200 - R) à 65+ en résidence sans test de carrière (+117,31 € en S1, +225 € en S2b).",
        "Pinson": "Ouvre la retraite vers 62 ans (-4 trimestres requis, ≤ 8 trimestres de soins résiduels) sans garantir le montant des carrières courtes proratisées."
      },
      "relation": "priorité distincte",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit sur les prestations, MAIS blocage de rang en S3 si marge = 1 extension (Hêtre prime avant les nouvelles bonifications de soins). En cumul (marge ≥ 2), toute hausse de pension obtenue via Pinson entre dans R et réduit l'allocation Hêtre à hauteur de 75 % (absorption partielle, sans double comptage), et le retraité parti à 62 ans sous Pinson attend 65 ans pour Hêtre. Refuser Pinson supprime le départ précoce ; refuser Hêtre laisse sans filet individuel les carrières courtes proratisées de Pinson.",
      "objection": "Dans la zone R < 1 200 € en résidence, l'effet d'absorption à 75 % par Hêtre réduit à 25 % le gain net des trimestres de soins de Pinson.",
      "preuves": [
        "Hêtre · Objet et choix",
        "Hêtre · Moyens",
        "Pinson · Objet et choix",
        "Pinson · Moyens",
        "Pinson · Limite",
        "S1",
        "S2",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Pin",
        "Saule"
      ],
      "situation": "Même législateur, publics et moments différents en S4 (actifs en rupture ≤ 5 mois/12 vs retraités 65+) : comparaison via S4 et S3. Séparation en S4 étape 2 (Pin indemnise la rupture, Saule = 0) et S1/S2/S4 étape 3 (Saule garantit V1 puis V2 à 65+, Pin = 0). Rapprochement sur le parcours S4 : sécurité courte des transitions actives puis filet carrière/foyer après 65 ans.",
      "decisions": {
        "Pin": "Verse un complément différentiel ≤ 5 mois/12 + formations après rupture/reconversion ; aucun droit à la retraite.",
        "Saule": "Verse V1 (carrière complète exportable) puis V2 (plancher foyer 1 200 / 1 850 € en résidence) dès 65 ans ; rang externe ouvert."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ni double comptage de prestation. Conflit de ressources uniquement en S3 si la marge interchangeable ne permet qu'une extension (rangs externes ouverts pour les deux, financements d'origine distincts : paie/allègements vs IR). Refuser l'une laisse découvert soit les ruptures actives, soit le revenu après 65 ans.",
      "objection": "Hors contrainte budgétaire S3, les deux mécanismes ne se chevauchent pas et se cumulent sans friction.",
      "preuves": [
        "Pin · Moyens",
        "Pin · Charge",
        "Pin · Limite",
        "Saule · Moyens",
        "Saule · Charge",
        "Saule · Limite",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Pin",
        "Frêne"
      ],
      "situation": "Même législateur et même public salarié actif (S4), mais deux situations distinctes (en poste vs post-rupture) et une assiette salariale commune (`paie`). Séparation en S4 étape 1 (Frêne réduit à 34/33/32h, Pin ne verse rien) et étape 2 (Pin indemnise ≤ 5 mois/12 après rupture, Frêne cesse). Rapprochement en S4 : si une relève impossible sous Frêne entraîne une fermeture, Pin amortit temporairement la rupture induite.",
      "decisions": {
        "Pin": "Indemnise et forme jusqu'à 5 mois/12 après rupture ou reconversion admise ; charge sur paie, refonte d'allègements et modulation ruptures.",
        "Frêne": "Réduit l'horaire hebdomadaire (34 -> 33 -> 32h) en poste avec minimum salarial préservé ; charge sur paie privée et distributions."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ni double comptage de prestation. MAIS double tension économique : (1) cumul des charges sur la paie (coût de relève de Frêne + paie/allègements/modulation de Pin), risquant d'aggraver simultanément le risque de fermeture (Frêne) et le risque de sélection (Pin) ; (2) conflit de ressources en S3 si la marge ne finance qu'une extension (rangs ouverts). Refuser Pin laisse sans filet les fermetures liées à Frêne ; refuser Frêne prive de temps libre hebdomadaire.",
      "objection": "La modulation selon ruptures de Pin peut pénaliser doublement une entreprise déjà fragilisée par l'impossibilité de recruter la relève sous Frêne.",
      "preuves": [
        "Pin · Moyens",
        "Pin · Charge",
        "Frêne · Moyens",
        "Frêne · Charge",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Pin",
        "If"
      ],
      "situation": "Même législateur, actifs en carrière et en transition (S4). Séparation en S4 étape 2 (Pin verse un complément différentiel collectif ≤ 5 mois/12 + formation ; If ne verse aucun revenu de transition), étape 3 (If fixe l'âge lié à la longévité et capitalise une épargne retraite ; Pin = 0 à la retraite) et étape 4 (If laisse l'échec de reclassement sans issue fixée ; Pin couvre 5 mois/12 en cas de rupture). Rapprochement en S4 sur la sécurisation des mobilités (formations/mutualisation de Pin et portabilité/reclassement d'If).",
      "decisions": {
        "Pin": "Complément différentiel ≤ 5 mois/12, formations et mutualisation après rupture/reconversion ; aucun montant à la retraite.",
        "If": "Âge indexé sur la longévité, instruction d'adaptation/reclassement, équipement et épargne professionnelle portable ; issue d'échec non fixée."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ni double comptage de prestation. Conditions : (1) en S4 étape 4, si l'échec du reclassement d'If mène à une rupture, Pin comble 5 mois/12 mais laisse un vide au-delà jusqu'à l'âge relevé par If ; (2) cumul de prélèvements sur la paie/cotisants et concurrence en S3 si marge = 1 extension (rangs ouverts). Refuser Pin aggrave le vide en cas de rupture ; refuser If supprime la portabilité d'épargne et l'ajustement longévité.",
      "objection": "Même cumulés, Pin et If ne comblent pas totalement S4 étape 4 lorsqu'un salarié reste inemployable plus de 5 mois avant l'âge relevé par la longévité.",
      "preuves": [
        "Pin · Moyens",
        "Pin · Charge",
        "Pin · Limite",
        "If · Moyens",
        "If · Charge",
        "If · Limite",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Pin",
        "Pinson"
      ],
      "situation": "Même législateur ; actifs en transition vs sortie vers la retraite ~62 ans (S4), assiette salariale partiellement partagée (`paie`). Séparation en S4 étape 2 avant 62 ans (Pin verse ≤ 5 mois/12, Pinson = 0), étape 3 à ~62 ans (Pinson ouvre la retraite, Pin = 0) et étape 4 à ~62 ans (Pinson offre une sortie définitive, Pin seulement 5 mois/12). Rapprochement en fin de carrière S4 : Pin peut couvrir une rupture courte précédant l'ouverture à 62 ans sous Pinson.",
      "decisions": {
        "Pin": "Complément différentiel ≤ 5 mois/12 + formation après rupture/reconversion ; aucun droit à la retraite.",
        "Pinson": "Ouverture de la retraite vers 62 ans (-4 trimestres requis, ≤ 8 trimestres de soins résiduels) ; pas d'indemnisation des ruptures avant 62 ans."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ni double comptage de prestation. Conditions : cumul de charge sur la paie (paie + refonte d'allègements pour Pin ; paie partagée pour Pinson) et conflit de ressources en S3 si marge = 1 extension (rangs ouverts). Refuser Pin laisse sans filet les ruptures avant 62 ans ; refuser Pinson ferme la sortie anticipée à 62 ans.",
      "objection": "Un salarié en poste incompatible à 58 ans reste découvert entre le 6e mois après rupture (fin de Pin) et 62 ans (ouverture de Pinson).",
      "preuves": [
        "Pin · Moyens",
        "Pin · Charge",
        "Pin · Limite",
        "Pinson · Moyens",
        "Pinson · Charge",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Saule",
        "Frêne"
      ],
      "situation": "Même législateur, publics et moments différents en S4 (salariés en poste vs retraités 65+) : comparaison via S4 et S3. Séparation en S4 étape 1 (Frêne baisse l'horaire 34/33/32h, Saule = 0) et S1/S2/S4 étape 3 (Saule assure V1 puis V2 à 65+, Frêne ne fixe pas le revenu après liquidation). Rapprochement sur S4 : si Frêne fragilisait l'atteinte de la durée complète, le Volet 2 de Saule amortirait le revenu du foyer en résidence à 65 ans.",
      "decisions": {
        "Saule": "Verse V1 (carrière complète exportable) puis V2 (plancher foyer 1 200 / 1 850 € en résidence) dès 65 ans ; rang externe ouvert.",
        "Frêne": "Réduit la durée hebdomadaire (34 -> 33 -> 32h) avec minimum salarial préservé ; revenu après liquidation non fixé."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ni double comptage de prestation. Conditions : (1) conflit de ressources en S3 si la marge interchangeable se limite à 1 extension (rangs externes ouverts pour les deux) ; (2) incertitude sur l'impact de Frêne sur la validation de la durée complète conditionnant le Volet 1 de Saule. Refuser l'une prive soit de temps hebdomadaire actif, soit du double filet carrière/foyer à 65 ans.",
      "objection": "Si Frêne venait à réduire les pensions individuelles sans préserver la durée complète, des assurés basculeraient du Volet 1 vers le Volet 2 de Saule (perte de l'exportabilité et de la prime de carrière).",
      "preuves": [
        "Saule · Moyens",
        "Saule · Limite",
        "Frêne · Moyens",
        "Frêne · Limite",
        "S1",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Saule",
        "If"
      ],
      "situation": "Même législateur ; actifs/âge légal/épargne portable vs retraités 65+ après liquidation (S4). Séparation en S1/S2 (67 ans liquidés : Saule agit, If = 0) et S4 étapes 1-2 (If gère adaptation, épargne portable et âge indexé sur la longévité ; Saule = 0 avant 65 ans liquidés). Rapprochement en S4 : l'adaptation d'If peut favoriser l'accès au Volet 1 de Saule, et le Volet 2 de Saule couvre un mauvais rendement de l'épargne d'If au niveau du foyer résident.",
      "decisions": {
        "Saule": "Garantit V1 (1 200 - P exportable si carrière complète) puis V2 (H à 1 200 / 1 850 € en résidence) dès 65 ans après liquidation.",
        "If": "Lie l'âge de départ à la longévité, instruit adaptation/reclassement et crée une épargne portable (risque de rendement)."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit, mais trois conditions : (1) si l'âge indexé d'If dépasse 65 ans, la liquidation requise par Saule est retardée ; (2) les revenus de l'épargne d'If entrant dans P ou H réduisent à 100 % Saule V1 et/ou V2 (éviction marginale pour les bas revenus, sans double comptage si comptabilisés) ; (3) conflit de ressources en S3 si marge = 1 extension (rangs externes ouverts). Refuser Saule laisse sans plancher garanti l'échec de rendement d'If ; refuser If supprime l'épargne portable et l'ajustement longévité.",
      "objection": "Pour un foyer modeste sous 1 200 / 1 850 €, Saule V2 absorbe intégralement le rendement marginal de l'épargne portable d'If tant que H reste sous le seuil.",
      "preuves": [
        "Saule · Moyens",
        "Saule · Charge",
        "If · Moyens",
        "If · Charge",
        "If · Limite",
        "S1",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Saule",
        "Pinson"
      ],
      "situation": "Même législateur, champ retraite commun, âges et mécanismes différents : comparaison directe en S1, S3 et S4. Séparation en S4 (Pinson ouvre vers 62 ans sans montant garanti ; Saule garantit V1/V2 dès 65 ans) et S1 résidence (pour B, Saule V2 assure immédiatement 1 200 € sans condition de carrière alors que Pinson agit via un trimestre de soin soumis à rétroactivité et rapprochement des périodes). Rapprochement en S3 et S4 : Saule ayant un rang externe ouvert, il ne bloque pas de droit les trimestres de soins de Pinson, et en cumul les deux s'articulent (sortie vers 62 ans puis plancher à 65 ans).",
      "decisions": {
        "Saule": "Laisse le rang externe ouvert (S3) ; verse +300 € à A (V1) et +156,41 € à B (V2) en S1 résidence ; n'agit pas avant 65 ans en S4.",
        "Pinson": "Ouvre le départ vers 62 ans (-4 trimestres requis, ≤ 8 trimestres de soins résiduels) sans montant garanti ; peut qualifier B à la durée complète en S1."
      },
      "relation": "priorité distincte",
      "cumul": "compatible sous condition",
      "condition": "Aucune exclusion de droit ni blocage de rang externe (contrairement à Orme/Hêtre face à Pinson). Conditions : (1) conflit de ressources en S3 si la marge ne permet qu'une extension (arbitrage ouvert entre eux) ; (2) effet de coût en cascade en cumul : les trimestres de Pinson peuvent faire passer des assurés comme B du Volet 2 (1 200 € résident) au Volet 1 (1 343,59 € en S1, exportable), augmentant la dépense de Saule ; (3) délai entre départ à 62 ans (Pinson) et déclenchement à 65 ans (Saule). Refuser Pinson ferme le départ précoce ; refuser Saule laisse les carrières courtes sans plancher à 65 ans.",
      "objection": "Si Pinson ne s'applique pas au stock déjà liquidé, la bascule V2 -> V1 ne concerne que les nouveaux flux et non S1 à 67 ans.",
      "preuves": [
        "Saule · Moyens",
        "Saule · Limite",
        "Pinson · Moyens",
        "Pinson · Limite",
        "S1",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Frêne",
        "If"
      ],
      "situation": "Même législateur et même public salarié en poste (S4) : comparaison directe. Séparation en S4 étape 1 (Frêne baisse l'horaire hebdomadaire 34 -> 33 -> 32h ; If ne baisse pas l'horaire mais prolonge la carrière au rythme de la longévité et crée une épargne portable) et étape 3 (If retarde l'âge de départ ; Frêne ne fixe ni âge ni pension). Rapprochement en S4 étape 1 : les deux financent l'équipement des postes, et un horaire réduit peut faciliter le maintien en emploi plus tardif.",
      "decisions": {
        "Frêne": "Réduit le temps hebdomadaire (34/33/32h) avec minimum salarial préservé, prévenance et équipements ; charge sur paie privée et distributions.",
        "If": "Lie l'âge de départ à la longévité, instruit adaptation/reclassement, équipe les postes et instaure une épargne portable ; charge sur cotisants et budget public."
      },
      "relation": "priorité distincte",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit entre horaire hebdomadaire réduit et âge de départ relevé. Conditions : (1) risque de double comptage du coût/dispositif sur l'« équipement des postes » présent dans les deux cartes ; (2) tension de main-d'œuvre et de financement (coût de relève de Frêne + cotisations d'If ; concurrence en S3 si marge = 1) ; (3) effet non fixé de Frêne sur l'assiette salariale alimentant l'épargne d'If. Refuser Frêne prive de temps libre hebdomadaire ; refuser If supprime l'épargne portable et l'indexation longévité.",
      "objection": "Le cumul est techniquement possible (travailler 32h plus longtemps), mais l'issue non fixée d'un échec de reclassement (If) combinée au risque de fermeture faute de relève (Frêne) cumule deux fragilités en S4.",
      "preuves": [
        "Frêne · Objet et choix",
        "Frêne · Moyens",
        "Frêne · Charge",
        "If · Objet et choix",
        "If · Moyens",
        "If · Charge",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "Frêne",
        "Pinson"
      ],
      "situation": "Même législateur, actifs en vie professionnelle puis fin de carrière (S4) : comparaison directe sur l'arbitrage du temps hors travail. Séparation en S4 étape 1 avant 62 ans (Frêne libère du temps chaque semaine, Pinson = 0) et étapes 3-4 vers 62 ans (Pinson ouvre la sortie définitive, Frêne maintient en emploi à horaire réduit sans pension fixée). Rapprochement : les deux réduisent le volume de travail au prix d'une charge sur la paie et d'un risque de tension sur les compétences/relèves.",
      "decisions": {
        "Frêne": "Libère du temps hebdomadaire (34 -> 33 -> 32h) en poste ; expose à un risque de fermeture si recrutement de relève impossible.",
        "Pinson": "Libère la fin de vie active (ouverture vers 62 ans, -4 trimestres requis, soins) ; hausse des prélèvements et risque de perte de compétences."
      },
      "relation": "priorité distincte",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ni double comptage de prestation. MAIS fort conflit de ressources et d'offre de travail : (1) cumul de charges sur la paie (paie privée + paie partagée) et concurrence budgétaire en S3 si marge = 1 ; (2) amplification croisée des pénuries : les départs anticipés et pertes de compétences de Pinson aggravent l'impossibilité de recruter la relève sous Frêne ; (3) effet non fixé de Frêne sur la validation de trimestres requise par Pinson. Refuser Frêne prive de temps hebdomadaire ; refuser Pinson ferme la sortie anticipée à 62 ans.",
      "objection": "Bien que toutes deux libèrent du temps de travail, leurs publics temporels et effets en S4 étape 4 (incompatibilité définitive du poste à 62 ans) montrent deux priorités distinctes plutôt qu'un même principe à deux instruments.",
      "preuves": [
        "Frêne · Objet et choix",
        "Frêne · Moyens",
        "Frêne · Charge",
        "Pinson · Objet et choix",
        "Pinson · Moyens",
        "Pinson · Charge",
        "S3",
        "S4"
      ]
    },
    {
      "codes": [
        "If",
        "Pinson"
      ],
      "situation": "Public, date (actifs approchant la retraite sur 5 ans), levier juridique central (âge légal de départ) et autorité identiques : opposition frontale en S4. Séparation totale en S4 étapes 3 et 4 : Pinson ouvre la sortie vers 62 ans (-4 trimestres requis, soins) même sur poste incompatible, alors qu'If indexe l'âge à la hausse sur la longévité et laisse l'échec de reclassement sans issue fixée. Rapprochement limité aux seuls sous-mécanismes périphériques (épargne portable/équipement d'If et coordination des caisses/soins résiduels de Pinson) si les cartes étaient scindées.",
      "decisions": {
        "If": "Retarde/indexe l'âge de départ sur la longévité avec préavis, instruit adaptation/reclassement et développe l'épargne portable (risque de rendement).",
        "Pinson": "Ouvre le départ plus tôt vers 62 ans avec -4 trimestres requis et ≤ 8 trimestres de soins résiduels, financés par paie partagée et prélèvements sur hautes pensions et capital."
      },
      "relation": "priorité distincte",
      "cumul": "incompatible",
      "condition": "Exclusion de droit sur le noyau juridique : le législateur ne peut pas simultanément fixer une ouverture vers 62 ans (-4 trimestres requis) et indexer l'âge légal sur la longévité à la hausse sur la même période de 5 ans pour le même public. En outre, conflit de ressources et d'équilibre (la sortie anticipée de Pinson annule la recette de maintien en activité d'If, et faire payer les prélèvements de Pinson tout en retardant le départ par If créerait une charge sans contrepartie). Refuser Pinson supprime la sortie précoce (vide en S4 étape 4) ; refuser If supprime l'ajustement démographique et l'épargne portable.",
      "objection": "Le jugement « incompatible » porte sur les cartes intégrales ; si If et Pinson étaient scindées, les sous-mécanismes « épargne professionnelle portable + équipement » (If) et « trimestres de soins résiduels + coordination des caisses » (Pinson) deviendraient compatibles sous condition budgétaire.",
      "preuves": [
        "If · Objet et choix",
        "If · Moyens",
        "If · Charge",
        "If · Limite",
        "Pinson · Objet et choix",
        "Pinson · Moyens",
        "Pinson · Charge",
        "S3",
        "S4"
      ]
    }
  ],
  "alertes": [
    "Provenance probable détectée sans identification d'auteurs : plusieurs paramètres évoquent des débats français de protection sociale — notamment les montants exacts de référence du minimum vieillesse (1 043,59 € seul / 1 620,18 € à deux), le seuil de 1 200 € pour carrière complète (Orme, Saule), l'âge de 62 ans (Pinson), la trajectoire 34/33/32 heures (Frêne) et l'indexation sur la longévité (If). Effet possible sur l'avis : risque d'importer des règles institutionnelles externes (modalités réelles d'ASPA, minimum contributif, assurance chômage ou rétroactivité) absentes du paquet. Mesure de neutralisation appliquée : raisonnement strictement borné aux règles et lacunes explicitement écrites dans le dossier.",
    "Épreuve du rang disparu (Orme vs Saule) : l'instrument monétaire d'Orme survit intégralement dans le Volet 1 de Saule, mais sa disparition comme carte distincte supprime son rang budgétaire externe prioritaire (S3) et son ciblage exclusif (carrière complète seule sans financement du volet foyer).",
    "Conflit de rang non tranché (Orme vs Hêtre en S3) : les deux cartes revendiquent une priorité explicite avant nouvelles bonifications et baisse de cotisations, sans hiérarchie définie entre elles lorsque la marge libre ne finance qu'une seule extension.",
    "Double comptage latent en cas de cumul non ordonné : Orme + Saule doublent le Volet 1 (+300 € comptés deux fois sur A en S1) ; Orme + Hêtre et Saule + Hêtre doublent la couverture de l'écart à 1 200 € si le premier versement n'est pas inclus dans R avant calcul d'Hêtre ; Frêne + If dupliquent le volet « équipement des postes ».",
    "Promesses insuffisamment instruites : Frêne (rotation précise, salaires au-dessus du minimum salarial et revenu après liquidation non fixés), If (issue d'un échec d'adaptation/reclassement non fixée en S4 étape 4), Pin (barème du complément et critères de reconversion admise non fixés), Pinson (rétroactivité sur le stock de retraités et seuils des prélèvements non fixés).",
    "Non-équivalence budgétaire : le paquet précise qu'aucune équivalence des budgets totaux n'est présumée et ne donne aucun chiffrage global, ce qui empêche de trancher les arbitrages de charge nette hors hypothèse conventionnelle de S3."
  ],
  "questions": [
    "En S3, les priorités explicites d'Orme et d'Hêtre sont-elles juridiquement opposables au budget (empêchant soins et baisses de cotisations), et laquelle prime si la marge libre ne couvre qu'une seule des deux ? (Susceptible d'inverser l'avis de maintien distinct d'Orme face à Saule et le cumul Orme/Hêtre.)",
    "Dans Saule, le Volet 1 (carrière) et le Volet 2 (foyer) sont-ils légalement indivisibles, ou peuvent-ils être proposés séparément tout en conservant la règle de séquence interne ? (Susceptible d'inverser l'avis de scission de Saule.)",
    "En cas de cumul avec Hêtre, les versements d'Orme, de Saule et les rentes de l'épargne d'If entrent-ils dans R (ou dans P pour Orme/Saule) avant calcul du complément ? (Susceptible d'inverser les conditions de cumul et l'analyse du double comptage.)",
    "Dans If, quelle issue financière et juridique s'applique lorsqu'un poste est incompatible sans offre de remplacement (S4 étape 4), et l'épargne portable dépend-elle financièrement du recul de l'âge ? (Susceptible d'inverser l'avis de scission d'If et sa compatibilité partielle avec Pinson.)",
    "Dans Pinson, les 4 trimestres requis en moins et les 8 trimestres de soins résiduels s'appliquent-ils au stock de pensions déjà liquidées (comme B à 67 ans en S1) ou uniquement aux nouvelles liquidations ? (Susceptible d'inverser les décisions en S1 et le coût en cascade avec Orme/Saule.)",
    "Dans Frêne, le salaire mensuel au-dessus du minimum salarial et la validation complète des droits à retraite sont-ils garantis lors du passage à 32 heures ? (Susceptible d'inverser l'avis sur Frêne et sa compatibilité technique avec Orme, Saule et Pinson.)",
    "Dans Pin, la « refonte d'allègements » implique-t-elle une baisse nette de cotisations (auquel cas Orme et Hêtre la subordonnent en S3) et quel est le taux de remplacement minimal du complément différentiel ? (Susceptible d'inverser le cumul S3 avec Orme/Hêtre et l'avis sur Pin.)"
  ]
}
