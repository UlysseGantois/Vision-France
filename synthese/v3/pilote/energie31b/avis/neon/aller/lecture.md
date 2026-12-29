```json
{
  "cartes": [
    {
      "code": "Orme",
      "regle": "Quand le législateur alloue une enveloppe carburant, alors il baisse la taxe par litre acheté (taux ajusté aux volumes prévus, écart régularisé), même si les gros acheteurs captent davantage, les non-acheteurs rien et le signal d'économie baisse. Décideur : législateur. Bénéficiaires : acheteurs selon leurs litres (si transmis). Risque : budget (erreur de volume) et consommateurs (répercussion partielle).",
      "mecanismes": "Priorité fiscale sectorielle (noyau : baisse par litre + régularisation sous enveloppe). Règle greffable (hypothèse : contrôle des volumes éligibles et suivi de transmission au prix, promesse à instruire). Faits : 20/80 L sur enveloppe 100 donne 20 et 80 ; 0 L donne 0. Valeur : proportionner l'aide au volume consommé.",
      "reconstruction": "Seul If agit sur le revenu des ménages via un dividende forfaitaire et une baisse d'accise électrique, sans mécanisme carburant.",
      "perte": "Impossible de choisir un soutien proportionnel aux litres de carburant achetés (0 au non-acheteur, 80 contre 20 dans le cas 2).",
      "contre_exemple": "Cas 2 : à 0 L contre 80 L, le premier reçoit 0 ; à 50/50 L, le montant égale If sans identité d'incitation. Refus de recette (cas 3) ou transmission nulle vide l'effet. Changement d'avis si un plafond individuel rendait l'aide quasi forfaitaire.",
      "avis": "Conserver distincte et scinder le noyau de l'hypothèse de contrôle des volumes/transmission (mécanisme greffable). Réfutation : répercussion garantie sans contrôle ou transformation en forfait indépendant des achats.",
      "preuves": ["Orme", "Contexte commun", "2", "3"],
      "inconnues": ["Couverture budgétaire pérenne", "Transmission effective au prix payé", "Coût du contrôle des volumes éligibles"]
    },
    {
      "code": "Hêtre",
      "regle": "Quand collectivités et autorité de bassin planifient chaleur et eau, alors elles conservent le parc apte, conditionnent la chaleur collective à densité, plafond fossile et aides aux livraisons, et protègent eau potable, débits écologiques et aval, même si les zones dispersées attendent et les préleveurs paient. Décideurs : intercommunalités, autorité de bassin, régulateur (aptitude). Bénéficiaires : abonnés denses, usagers d'aval. Risque : collectivités/opérateurs (abonnements, entretien), zones dispersées, préleveurs.",
      "mecanismes": "Priorité sectorielle eau/chaleur/parc apte (noyau : plans intercommunaux, bilans de bassin, plafond fossile, aides aux livraisons). Règle greffable (hypothèse : tarification saisonnière de la consommation nette avec usages essentiels protégés). Question de lecture : l'aptitude reste soumise à l'arrêt de sûreté. Faits : dispersion non desservie ; aval protégé. Valeur : sobriété spatiale et primauté hydrologique.",
      "reconstruction": "Saule vérifie l'eau avant commande nucléaire et If équipe les bâtiments publics ; aucune carte ne régit les réseaux de chaleur ni la priorité aval/eau potable.",
      "perte": "Disparition de la discipline de densité/livraisons en chaleur collective, de la sanctuarisation de l'eau potable/aval et du maintien neutre du parc apte.",
      "contre_exemple": "Cas 1 : à l'étiage, l'inversion des usages ne joue que dans la marge excédentaire. Cas 3 : eau indisponible bloque les prélèvements ; budget unique limite la chaleur aux zones denses. Changement d'avis si comptage net impossible ou si la contrainte eau était déjà intégralement fixée par le contexte.",
      "avis": "Conserver distincte, scinder la tarification saisonnière (greffable) et clarifier la portée de « conserver le parc apte » face aux fermetures programmées. Réfutation : protection eau déjà satisfaite par le contexte et absence de concurrence budgétaire chaleur.",
      "preuves": ["Hêtre", "Contexte commun", "1", "3"],
      "inconnues": ["Taux d'abonnements et coût d'entretien", "Seuils de densité et plafond fossile", "Définition des usages essentiels et mesure nette"]
    },
    {
      "code": "Pin",
      "regle": "Quand un titre hydraulique échoit sans défaillance grave du titulaire, alors l'État le lui attribue pour 70 ans (entretien, aléa, redevance) et ouvre ≥40 % des capacités aux enchères virtuelles, même si un meilleur tiers est évincé et la rente publique moindre. Décideur : État. Bénéficiaires : sortant (titre), tiers (accès virtuel sans exploiter), État (redevance). Risque : titulaire (entretien, aléa), entrant évincé, collectivité (moindre rente).",
      "mecanismes": "Priorité sectorielle (noyau : titre 70 ans au sortant + éviction du défaillant grave). Règle greffable (enchères virtuelles ≥40 %, dissociables dans le cas 1). Hypothèse à tester : reconduction perpétuelle même contre meilleur tiers. Promesse à instruire : traitement des invendus et défaut en étiage. Faits : entrant perd l'accès industriel. Valeur : continuité de l'exploitant en place.",
      "reconstruction": "Hêtre maintient le parc apte sans désigner d'exploitant ; Frêne impose des adjudications ouvertes. Aucune carte ne reconstitue titre long réservé ni droits virtuels.",
      "perte": "Impossible de choisir la continuité industrielle de 70 ans du sortant hydraulique ni la dissociation exploitation physique / accès virtuel ≥40 %.",
      "contre_exemple": "Cas 1 : seul candidat annule l'écart d'attribution avec le concours ouvert ; garder les 40 % virtuels tout en ouvrant le titre prouve leur dissociabilité ; sans enchérisseur, les invendus restent sans règle ; en étiage ou défaillance du vendeur/exploitant, l'allocation des contrats virtuels demeure lacunaire ; transposé à un stockage ou réseau de chaleur, cela devient une préférence transversale.",
      "avis": "Conserver distincte, scinder en préférence sortant (70 ans + hypothèse reconduction) et enchères virtuelles greffables, et clarifier invendus, étiage et périmètre d'actifs. Réfutation : impossibilité technique des droits virtuels sous titre ouvert ou rente identique au concours ouvert.",
      "preuves": ["Pin", "Contexte commun", "1"],
      "inconnues": ["Justification de 70 ans", "Traitement des invendus", "Risque étiage et défaillance vendeur/exploitant sur droits virtuels", "Extension hors hydraulique"]
    },
    {
      "code": "Saule",
      "regle": "Quand la revue préalable (plans, fournisseurs, eau, déchets, débouchés) est validée et la maintenance/sûreté indépendante préservée, alors l'État engage des nouvelles paires nucléaires en série financées (formation, essais, bonification) par un supplément gaz, même si coût et calendrier restent incertains et le risque résiduel pèse sur contribuables et consommateurs de gaz. Décideurs : législateur, État/acheteur, régulateur (sûreté), autorité de bassin (eau). Bénéficiaires : fournisseurs. Risque : contribuables, consommateurs de gaz.",
      "mecanismes": "Priorité sectorielle (noyau : nouvelles paires en série après revue + supplément gaz). Règles greffables : supplément gaz et hypothèse de partage négocié surcoûts/retards/prix sous contrôle des aides (à instruire). Question de lecture : l'indépendance de la sûreté reprend la contrainte commune. Faits : perspective industrielle mais coût/calendrier incertains. Valeur : investissement nucléaire neuf en série.",
      "reconstruction": "Hêtre se limite au parc apte existant ; Frêne exclut les nouvelles commandes ; aucune autre carte ne lance de construction nucléaire neuve.",
      "perte": "Impossible de choisir l'engagement en série de nouvelles paires nucléaires et le soutien dédié formation/essais/prêts bonifiés.",
      "contre_exemple": "Cas 3 : plans mûrs mais eau indisponible bloque l'engagement ; arrêt de sûreté suspend l'exploitation ; refus du supplément gaz ou du concours public prive le montage de sa bonification et du partage de risque. Changement d'avis si la revue n'a aucun pouvoir bloquant réel.",
      "avis": "Conserver distincte, scinder le supplément gaz et le partage contractuel surcoûts/prix (greffables) et clarifier qui prononce le feu vert de la revue. Réfutation : impossibilité structurelle de franchir la revue eau/déchets ou existence d'une autre option nucléaire neuve.",
      "preuves": ["Saule", "Contexte commun", "3"],
      "inconnues": ["Coût final et calendrier", "Autorité de veto de la revue préalable", "Taux du supplément gaz", "Admissibilité du partage de risque au contrôle des aides"]
    },
    {
      "code": "Frêne",
      "regle": "Quand le système arbitre les nouvelles capacités, alors il organise une sortie négociée des nouvelles commandes nucléaires et déploie une majorité renouvelable (adjudications ouvertes, lignes coordonnées, réserves courtes/longues, pénalités), sans fermeture programmée avant remplacement raccordé vérifié heure par heure, même si salariés des chantiers abandonnés et usagers flexibles portent la transition. Décideurs : État, législateur, acheteur/réseau, branches, régulateur. Bénéficiaires : producteurs entrants. Risque : salariés concernés, usagers flexibles, budget (indemnités, secours).",
      "mecanismes": "Priorité sectorielle (noyau : sortie nouvelles commandes nucléaires + majorité renouvelable + négociation de branche). Règles greffables : verrou horaire avant fermeture, coordination parcs/lignes, achats séparés réserves courtes/longues, mesure rebond, pénalités de défaut, et hypothèse majoration gaz/tarifs nets. Promesse à instruire : financement des indemnités et secours prolongé. Valeur : sortie du neuf nucléaire et ouverture concurrentielle.",
      "reconstruction": "If contrôle le rebond sur l'effacement et Hêtre maintient le parc apte, mais aucune carte ne combine sortie des commandes nucléaires, majorité renouvelable, lignes et réserves séparées.",
      "perte": "Impossible de choisir la sortie négociée du nouveau nucléaire, la majorité renouvelable par adjudications ouvertes, le verrou horaire et l'achat séparé de réserves.",
      "contre_exemple": "Cas 3 : remplacement raccordé mais réserve vide bloque la fermeture ; un arrêt de sûreté forcé (non programmé) échappe au verrou sans capacité supplémentaire disponible ; refus de majoration gaz ou d'aides compromet indemnités et déploiement. Changement d'avis si l'indemnisation des contrats signés est infaisable sans ressource externe.",
      "avis": "Conserver distincte et scinder la trajectoire renouvelable/sortie nucléaire des mécanismes système greffables (verrou horaire, lignes, réserves, pénalités, majoration gaz). Réfutation : blocage permanent du verrou horaire faute de réserves longues.",
      "preuves": ["Frêne", "Contexte commun", "3"],
      "inconnues": ["Montant et financement des indemnités des contrats signés", "Coût et disponibilité du secours prolongé", "Niveau de la majoration gaz", "Barème des pénalités de défaut"]
    },
    {
      "code": "If",
      "regle": "Quand le législateur institue un supplément carbone différencié après accises et quotas et baisse l'accise électrique, alors il avance un dividende individuel égal indépendant des achats futurs régularisé sur le produit national net, même si les gros consommateurs contraints perdent en net. Décideurs : législateur (fiscalité/dividende), collectivités/acheteur (hypothèse demande). Bénéficiaires : faibles émetteurs, usagers électriques. Risque : gros émetteurs contraints, non-recourants, budget (écart avance/produit net).",
      "mecanismes": "Priorité fiscale redistributive (noyau : supplément carbone sans doublon d'accises/quotas + baisse accise électrique + dividende forfaitaire régularisé). Règle greffable (hypothèse : équipement bâtiments publics + effacements volontaires mesurés avec contrôle rebond et offre prévisible pour usagers captifs). Faits : 50/50 sur enveloppe 100 même sans achat (cas 2). Valeur : signal-prix carbone couplé à une redistribution par tête.",
      "reconstruction": "Orme ne transfère qu'au prorata des litres achetés ; Frêne mesure le rebond sans dividende ni fiscalité carbone globale. Aucun équivalent ne préserve l'indépendance aux achats futurs.",
      "perte": "Impossible de choisir une tarification carbone nette des doublons associée à un dividende universel préservant l'incitation à consommer moins, plus la baisse d'accise électrique.",
      "contre_exemple": "Cas 2 : à 0 L et 80 L, les deux reçoivent 50 ; sans recette supplémentaire (refus du supplément carbone, cas 3), le dividende régularisé sur produit net tombe à zéro. Forte adaptation ou fort non-recours fragilise l'avance et l'équité. Changement d'avis si la régularisation s'avérait impraticable sans financement externe.",
      "avis": "Conserver distincte et scinder le noyau carbone/accise/dividende de l'hypothèse greffable bâtiments publics et effacements/captifs. Réfutation : incapacité à financer ou régulariser l'avance sur le seul produit net.",
      "preuves": ["If", "Contexte commun", "2", "3"],
      "inconnues": ["Rendement fiscal après adaptation", "Taux de non-recours", "Mécanisme de couverture si produit net inférieur à l'avance", "Définition des usagers captifs"]
    }
  ],
  "paires": [
    {
      "codes": ["Orme", "Hêtre"],
      "situation": "Compétences et publics distincts (législateur/carburants vs collectivités-bassin/chaleur-eau) ; comparaison possible sur une enveloppe budgétaire unique (cas 3). Séparation : budget unique arbitrant remise carburant contre chaleur dense. Rapprochement : budgets séparés et moyens suffisants.",
      "decisions": {
        "Orme": "Allège la taxe par litre de carburant ; muet sur chaleur et eau.",
        "Hêtre": "Finance la chaleur dense sous plafond fossile et protège eau/aval ; muet sur carburants."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Aucune exclusion de droit ; conflit de ressources sous budget unique. Un refus de financement impose un arbitrage. Pas de doublon direct, sauf si la baisse carburant stimulait un appoint fossile dépassant le plafond d'Hêtre.",
      "objection": "Si la même collectivité portait les deux dépenses sur un budget fermé, l'erreur de volume d'Orme évincerait l'entretien chaleur d'Hêtre.",
      "preuves": ["Orme", "Hêtre", "3"]
    },
    {
      "codes": ["Orme", "Pin"],
      "situation": "Actifs, publics et actes distincts (législateur fiscal carburant vs État concédant hydraulique). Comparaison limitée à l'équilibre budgétaire public global (cas 3). Séparation : baisse de rente hydraulique et écart de volume carburant en budget tendu. Rapprochement : enveloppes indépendantes.",
      "decisions": {
        "Orme": "Réduit la taxe par litre de carburant ; muet sur les barrages.",
        "Pin": "Attribue les barrages 70 ans au sortant avec ≥40 % virtuels ; muet sur les carburants."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Aucune exclusion de droit ni doublon de droit/coût. Simple tension budgétaire indirecte si une moindre redevance hydraulique (Pin) coïncide avec un écart de volume (Orme) et un refus de recette nouvelle.",
      "objection": "La comparaison directe hors contrainte budgétaire générale est sans objet faute de public et d'actif communs.",
      "preuves": ["Orme", "Pin", "1", "3"]
    },
    {
      "codes": ["Orme", "Saule"],
      "situation": "Même législateur fiscal/budgétaire mais actifs distincts (carburants vs nouvelles paires nucléaires financées par gaz). Séparation : budget unique ou refus de recette (cas 3) et signaux fossiles opposés. Rapprochement : recettes dédiées séparées et moyens suffisants.",
      "decisions": {
        "Orme": "Baisse la taxe carburant sous enveloppe commune ; muet sur le nucléaire.",
        "Saule": "Engage le nucléaire neuf après revue avec supplément gaz ; muet sur carburants."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ; conflit de ressources publiques si surcoûts nucléaires et erreur de volume carburant pèsent sur le même budget ou en cas de refus de recette. Aucun doublon d'assiette sauf gaz carburant.",
      "objection": "Divergence de cohérence énergétique (subventionner un carburant fossile tout en taxant le gaz pour décarboner), sans contradiction juridique.",
      "preuves": ["Orme", "Saule", "2", "3"]
    },
    {
      "codes": ["Orme", "Frêne"],
      "situation": "Actifs distincts mais même législateur budgétaire (cas 3). Séparation : financement unique entre remise carburant et lignes/réserves/indemnités, ou refus de concours public. Rapprochement : financements cloisonnés (majoration gaz dédiée à Frêne, enveloppe autonome pour Orme).",
      "decisions": {
        "Orme": "Réduit la taxe par litre de carburant ; muet sur le mix électrique.",
        "Frêne": "Sort des commandes nucléaires, déploie renouvelables/lignes/réserves avec majoration gaz ; muet sur carburants."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Aucune exclusion de droit ; conflit de ressources publiques si budget commun ou indemnités élevées en cas de refus de majoration gaz. Pas de doublon sauf carburant gazeux.",
      "objection": "L'affaiblissement du signal d'économie d'Orme peut contrecarrer la maîtrise de la demande, mais sur un vecteur énergétique distinct.",
      "preuves": ["Orme", "Frêne", "3"]
    },
    {
      "codes": ["Orme", "If"],
      "situation": "Même législateur, même jour, mêmes ménages et enveloppe fictive de 100 (cas 2). Comparaison pleine. Séparation : 20/80 L donne 20/80 (Orme) contre 50/50 (If) ; 0/80 L donne 0/100 contre 50/50. Rapprochement : à 50/50 L, transfert initial égal sans équivalence d'incitation.",
      "decisions": {
        "Orme": "Verse 20 et 80 (0 si non-acheteur) par baisse de taxe au litre, réduisant le signal d'économie.",
        "If": "Taxe le carbone après accises/quotas, baisse l'accise électrique et verse 50 et 50 indépendamment des achats futurs."
      },
      "relation": "priorité distincte",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit absolue, mais conflit de ressources direct sans recette supplémentaire (cas 2) et contradiction d'instrument sur le même litre : Orme neutralise le signal carbone d'If et réduit le produit net distribuable. Refus de recette vide le dividende d'If et bloque Orme.",
      "objection": "Sur le seul carburant routier sans recette nouvelle, le cumul est fonctionnellement auto-annulant et pourrait être jugé incompatible en pratique.",
      "preuves": ["Orme", "If", "2", "3"]
    },
    {
      "codes": ["Hêtre", "Pin"],
      "situation": "Autorité de bassin/collectivités contre État concédant ; comparaison directe sur un même barrage à l'étiage et sur un réseau de chaleur si l'on transpose la préférence sortant (cas 1). Séparation : étiage contraignant le turbinage ou préférence sortant en chaleur. Rapprochement : hydrologie abondante hors étiage.",
      "decisions": {
        "Hêtre": "Sanctuarise eau potable, débits écologiques et aval ; conditionne la chaleur à densité/plafond fossile ; muet sur le choix sortant/entrant.",
        "Pin": "Réserve le barrage 70 ans au sortant avec 40 % virtuels et laisse l'aléa au titulaire ; muet sur l'eau potable."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ; cumul conditionné à la primauté des débits écologiques d'Hêtre dans le titre et les contrats virtuels de Pin pour éviter un double engagement sur l'eau en étiage. Refus de la priorité aval menace l'eau potable ; son application expose Pin au défaut de livraison.",
      "objection": "Si la préférence sortant de Pin s'appliquait aux réseaux de chaleur face à un meilleur tiers (cas 1), un conflit de gouvernance apparaîtrait sur le coût des abonnements.",
      "preuves": ["Hêtre", "Pin", "1"]
    },
    {
      "codes": ["Hêtre", "Saule"],
      "situation": "Compétences distinctes réunies sur un même bassin hydrologique et sous budget unique (cas 3). Séparation : financement unique arbitrant chaleur dense contre capacité ferme nucléaire, ou tarification saisonnière de l'eau prélevée. Rapprochement : eau indisponible bloque le projet et les deux préservent la maintenance/parc apte.",
      "decisions": {
        "Hêtre": "Conserve le parc apte, finance la chaleur dense, protège eau potable/aval et teste un tarif saisonnier.",
        "Saule": "Engage le nucléaire neuf seulement après revue eau/plans et préserve la maintenance ; muet sur la chaleur collective."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Aucune exclusion de droit ; double condition de ressources : disponibilité réelle de l'eau en aval (éviter double allocation) et financements séparés (conflit sous budget unique). Refus de l'eau ou du budget bloque l'un ou les deux investissements.",
      "objection": "La convergence sur l'eau et la maintenance ne vaut pas équivalence : Hêtre reste muet sur les nouvelles commandes nucléaires.",
      "preuves": ["Hêtre", "Saule", "3"]
    },
    {
      "codes": ["Hêtre", "Frêne"],
      "situation": "Collectivités/bassin contre État/réseau, comparables sur le sort du parc existant et un financement unique (cas 3). Séparation : budget unique (chaleur dense contre ligne) et fermeture programmée d'unités encore aptes. Rapprochement : tant que la réserve manque ou qu'un arrêt de sûreté survient, même maintien ou arrêt.",
      "decisions": {
        "Hêtre": "Conserve le parc apte, finance chaleur dense et protège l'eau ; muet sur nouvelles commandes nucléaires et renouvelables.",
        "Frêne": "Sort des nouvelles commandes nucléaires, remplace progressivement par renouvelables avec verrou horaire et finance lignes/réserves."
      },
      "relation": "priorité distincte",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit si Frêne ne programme aucune fermeture d'unité apte contre Hêtre et si chaleur et lignes ont des budgets distincts (conflit de ressources sous budget unique). Un refus de recette gèle lignes ou extensions chaleur.",
      "objection": "Si « conserver le parc apte » ne vise que la période précédant le remplacement raccordé, la relation basculerait vers objets différents.",
      "preuves": ["Hêtre", "Frêne", "3"]
    },
    {
      "codes": ["Hêtre", "If"],
      "situation": "Collectivités/bassin contre législateur/acheteur, comparables sous financement unique local (cas 3) et sur les signaux tarifaires chaleur/électricité. Séparation : budget unique arbitrant chaleur collective contre bâtiments publics/effacements. Rapprochement : supplément carbone décourage l'appoint fossile et l'équipement public stabilise la demande en zone dense.",
      "decisions": {
        "Hêtre": "Finance chaleur dense sous plafond fossile avec aides aux livraisons et protège l'eau ; muet sur carbone et dividende.",
        "If": "Crée supplément carbone, baisse accise électrique, verse dividende et (hypothèse) équipe bâtiments publics et achète effacements."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Aucune exclusion de droit ; conflit de ressources sous budget unique entre chaleur et équipements/effacements. Risque de concurrence économique si la baisse d'accise électrique d'If réduit les abonnements chaleur d'Hêtre, et vigilance contre un double subventionnement d'un même bâtiment.",
      "objection": "Sur le seul budget local, l'hypothèse bâtiments/effacements d'If entre en concurrence directe avec l'extension de chaleur d'Hêtre.",
      "preuves": ["Hêtre", "If", "3"]
    },
    {
      "codes": ["Pin", "Saule"],
      "situation": "Actifs distincts (barrages existants contre nucléaire neuf) relevant du même État, comparables sur un bassin en étiage (cas 1 et 3) et les finances publiques. Séparation : étiage arbitrant turbinage contre eau de refroidissement, et cumul moindre rente/risque budgétaire. Rapprochement : eau abondante et financements séparés.",
      "decisions": {
        "Pin": "Réserve l'hydraulique 70 ans au sortant avec 40 % virtuels ; muet sur le nucléaire.",
        "Saule": "Engage nouvelles paires nucléaires après revue eau/plans avec supplément gaz ; muet sur les concessions hydrauliques."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ; conditionné à la coordination hydrologique (ne pas compter deux fois l'eau disponible à l'étiage) et à la soutenabilité budgétaire si moindre redevance (Pin) et surcoûts (Saule) se cumulent.",
      "objection": "Si la préférence sortant de Pin était généralisée hors hydraulique, elle créerait un enjeu de gouvernance industrielle non prévu par Saule.",
      "preuves": ["Pin", "Saule", "1", "3"]
    },
    {
      "codes": ["Pin", "Frêne"],
      "situation": "État concédant contre État/acheteur système électrique ; comparaison directe sur l'allocation concurrentielle des capacités et d'un stockage/barrage face à un meilleur tiers (cas 1). Séparation : meilleur tiers évincé (Pin) contre adjudication ouverte (Frêne). Rapprochement : seul candidat ou droits virtuels couplés à un titre ouvert.",
      "decisions": {
        "Pin": "Attribue 70 ans au sortant hydraulique avec ≥40 % virtuels et laisse l'aléa au titulaire.",
        "Frêne": "Ouvre les adjudications aux entrants, achète séparément réserves courtes/longues et pénalise le défaut ; muet sur les barrages existants."
      },
      "relation": "priorité distincte",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit si Pin reste limité aux concessions hydrauliques existantes et Frêne aux nouvelles capacités ; mais **risque de double comptage** si une même capacité hydraulique est vendue en droits virtuels (Pin) et contractée en réserve longue (Frêne) à l'étiage. Refus de séparation crée défaut de livraison ou éviction.",
      "objection": "Si Frêne étendait les adjudications ouvertes aux concessions hydrauliques ou si Pin étendait sa préférence aux stockages neufs (cas 1), le cumul deviendrait incompatible.",
      "preuves": ["Pin", "Frêne", "1", "3"]
    },
    {
      "codes": ["Pin", "If"],
      "situation": "Compétences et objets distincts (concessions hydrauliques contre fiscalité carbone/dividende et effacements). Séparation : captation d'une hausse de rente hydraulique si la redevance Pin reste fixe face au supplément carbone If. Rapprochement : électrification bas-carbone cohérente sans conflit d'usage.",
      "decisions": {
        "Pin": "Attribue 70 ans au sortant hydraulique avec 40 % virtuels et redevance ; muet sur fiscalité et demande.",
        "If": "Instaure supplément carbone, baisse accise électrique, dividende et (hypothèse) effacements mesurés et offre captifs ; muet sur concessions."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Aucune exclusion de droit ni conflit budgétaire direct ; conditionné à l'indexation de la redevance de Pin pour éviter une rente d'aubaine non captée issue du supplément carbone d'If, et à l'absence de chevauchement entre droits virtuels et offre captifs.",
      "objection": "Sans précision sur le calcul de la redevance dans Pin, l'interaction économique avec le prix carbone d'If reste partiellement indéterminée.",
      "preuves": ["Pin", "If", "1", "3"]
    },
    {
      "codes": ["Saule", "Frêne"],
      "situation": "Même État, même législateur, même décision de commande électrique et même assiette fiscale gaz (cas 3). Comparaison directe. Séparation : plans mûrs et eau disponible (commander en série contre sortie négociée). Rapprochement : eau indisponible ou réserve vide gèlent l'action, et l'arrêt de sûreté s'impose aux deux.",
      "decisions": {
        "Saule": "Engage les nouvelles paires nucléaires en série après revue, financées par supplément gaz.",
        "Frêne": "Organise la sortie négociée des nouvelles commandes nucléaires vers une majorité renouvelable, avec majoration gaz hypothétique."
      },
      "relation": "priorité distincte",
      "cumul": "incompatible",
      "condition": "Exclusion de droit sur les nouvelles commandes nucléaires (engagement en série contre sortie négociée), aggravée par un conflit de ressources et un double prélèvement potentiel sur la même assiette gaz (et budget unique cas 3). Refus de la recette gaz bloque le financement des deux.",
      "objection": "L'incompatibilité porte sur les noyaux ; après scission, des règles greffables de Frêne (lignes, réserves, pénalités) seraient combinables avec Saule.",
      "preuves": ["Saule", "Frêne", "3"]
    },
    {
      "codes": ["Saule", "If"],
      "situation": "Même législateur fiscal/budgétaire sur gaz/carbone et arbitrage capacité ferme contre effacements/bâtiments publics (cas 3). Séparation : budget unique et affectation concurrente de la recette gaz (nucléaire contre dividende). Rapprochement : baisse d'accise électrique et signal carbone d'If soutiennent les débouchés électriques exigés par Saule.",
      "decisions": {
        "Saule": "Engage nouvelles paires nucléaires et prélève un supplément gaz pour formation, essais et bonification.",
        "If": "Vote supplément carbone après accises/quotas, baisse accise électrique, verse dividende et (hypothèse) finance bâtiments publics et effacements."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Pas d'exclusion de droit ; double contrainte : (1) déduire le supplément gaz de Saule dans la règle « après accises et quotas » d'If pour éviter une double taxation du gaz ou une érosion du produit net dividende ; (2) budgets distincts hors financement unique (cas 3). Refus de recette bloque bonifications ou dividende.",
      "objection": "Si le supplément gaz de Saule absorbe la marge fiscale sur le gaz, la recette nationale nette distribuable en dividende par If diminue mécaniquement.",
      "preuves": ["Saule", "If", "3"]
    },
    {
      "codes": ["Frêne", "If"],
      "situation": "Législateur et acheteur public sur fiscalité gaz/carbone, mesure du rebond et budget unique ligne contre effacement (cas 3). Séparation : affectation de la recette gaz/carbone (transition/tarifs nets contre dividende) et budget unique. Rapprochement : contrôle du rebond et flexibilité soutenant l'équilibre horaire.",
      "decisions": {
        "Frêne": "Sort des nouvelles commandes nucléaires, déploie renouvelables/lignes/réserves, mesure rebond et teste une majoration gaz.",
        "If": "Crée supplément carbone après accises/quotas, baisse accise électrique, dividende et (hypothèse) bâtiments publics et effacements mesurés avec contrôle rebond."
      },
      "relation": "objets différents",
      "cumul": "compatible sous condition",
      "condition": "Aucune exclusion de droit ; trois conditions strictes : (1) éviter la double taxation du gaz entre majoration Frêne et supplément carbone If ; (2) empêcher un **double paiement** d'un même effacement rémunéré à la fois comme réserve courte (Frêne) et effacement volontaire (If) ; (3) séparer les budgets ligne et bâtiments/effacements.",
      "objection": "Les hypothèses d'effacement/rebond et de majoration gaz créent un recouvrement d'instruments qui exige un dédoublonnage explicite.",
      "preuves": ["Frêne", "If", "3"]
    }
  ],
  "alertes": [
    "Provenance probable : les passages sur les titres hydrauliques de 70 ans avec ≥40 % d'enchères virtuelles (Pin), les nouvelles paires nucléaires en série avec bonification sous contrôle des aides (Saule), la baisse par litre de carburant (Orme) et le supplément carbone avec dividende individuel (If) évoquent des débats énergétiques et fiscaux européens/français connus. Effet possible sur l'avis : risque d'importer des règles juridiques, coûts ou arbitrages externes absents du dossier ; biais neutralisé en limitant strictement l'analyse aux faits et conditions du paquet.",
    "Distinction structurelle : les 6 cartes portent chacune une priorité sectorielle ou fiscale irréductible, mais toutes mêlent noyau décisionnel et mécanismes greffables (contrôle de transmission d'Orme, tarification saisonnière d'Hêtre, enchères virtuelles 40 % de Pin, partage surcoûts/supplément gaz de Saule, verrou horaire/lignes/réserves/pénalités de Frêne, bâtiments publics/effacements d'If). L'arrêt de sûreté, les limites eau/réseau et le traitement des contrats signés relèvent du contexte commun (simples questions de lecture, non des priorités propres).",
    "Doublons et assiettes partagées : trois zones de double comptage potentiel exigent une règle d'articulation explicite en cas de cumul — assiette gaz/carbone (Saule, Frêne, If, et carburant Orme/If), capacité hydraulique à l'étiage (droits virtuels Pin vs réserve longue Frêne et eau potable Hêtre), et effacement rémunéré deux fois (réserve courte Frêne vs effacement volontaire If).",
    "Promesses à instruire sans mécanisme complet : traitement des capacités virtuelles invendues et défaut en étiage (Pin), financement des indemnités de chantiers abandonnés et du secours prolongé (Frêne), régularisation d'une avance de dividende supérieure au produit net (If), répercussion effective au prix (Orme), et autorité de veto de la revue préalable (Saule)."
  ],
  "questions": [
    "Pour Orme : le contrôle des volumes éligibles garantit-il la transmission intégrale au prix et inclut-il un plafond individuel ? Une réponse positive avec plafond inverserait son caractère irréductible face à If et la scission de son hypothèse.",
    "Pour Hêtre : « conserver le parc apte » interdit-il la fermeture programmée d'unités encore aptes après remplacement raccordé ? Une réponse négative ferait basculer la relation Hêtre/Frêne vers objets différents et lèverait la condition de cumul sur le parc.",
    "Pour Pin : la préférence de 70 ans au sortant est-elle cantonnée aux concessions hydrauliques existantes ou extensible aux stockages et réseaux de chaleur, et les enchères virtuelles ≥40 % restent-elles opérables sur titre ouvert ? Une extension rendrait Pin/Frêne incompatible et modifierait Pin/Hêtre.",
    "Pour Saule : quelle autorité détient un veto contraignant lors de la revue préalable (eau, déchets, plans) et le projet peut-il être engagé si le concours public ou le partage de risque est refusé ? Un échec ici remettrait en cause son maintien comme option exécutable sans ressource inventée.",
    "Pour Frêne : existe-t-il un financement défini des indemnités de contrats déjà signés et une disponibilité avérée de réserves longues ? Sans cela, le verrou horaire bloquerait la transition et inverserait l'avis sur la complétude de son noyau.",
    "Pour If (et cumuls avec Orme, Saule, Frêne) : la déduction « après accises et quotas » couvre-t-elle le supplément gaz de Saule/Frêne, et quelle règle s'applique si le produit net après adaptation ou refus de recette est inférieur au dividende avancé ? Cela conditionne directement la faisabilité du noyau d'If et ses cumuls fiscaux."
  ]
}
```
