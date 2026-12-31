# Lisibilité · Bilan du pilote du 30 décembre 2026

**Arbitrage proposé — déléguer le tri des alertes.** Après vérification du rendu et des sources, ne vous soumettre que les désaccords persistants et les changements de bénéficiaire, de sacrifice, de priorité ou de garantie. **Aucun choix politique à rouvrir sur les douze variantes.** La fiabilité sur 72 reste à démontrer.

## Deux propositions fidèles, une en réserve, aucune appliquée

**05 · Service public foncier, site.** Ajouter au risque déjà affiché cet [extrait](../../../themes/05-logement-urbanisme/manifest.json#L318). « Les contraintes de coût peuvent concentrer les constructions en périphérie et éloigner les attributaires des services. » Un loyer accessible peut ainsi coûter du temps de trajet si [les sites trop chers sont écartés](../../../themes/05-logement-urbanisme/dossier.md#L195).

**08 · Autonomie choisie, site.** Le relecteur signale à tort une omission. « [Les établissements peuvent perdre des salariés et des résidents tout en conservant leurs coûts fixes.](../../../themes/08-sante-autonomie/manifest.json#L615) » Déplacer cette phrase de « Qui gagne ? » vers « Qui paie ou renonce à quoi ? ». Le gain des professionnels à domicile reste conditionné à la rémunération des trajets et horaires difficiles.

**12 · Centre de soins, prototype, en réserve.** Le [récit](../consolidation2a/selection.md#L231) dit « La bascule fiscale prévoit de compenser les ménages modestes dès le premier mois. » Proposition — « Si la réforme démarre, la bascule fiscale prévoit un acompte avant la hausse de TVA pour protéger les ménages modestes dès le premier mois. » Le [mécanisme](../../../themes/12-fiscalite-finances-publiques/manifest.json#L336) prévoit l’avance sans garantir la date de réception. Un versement [le mois précédent](../situations/12-fiscalite-finances-publiques/releve.json#L96) reste illustratif.

## Ce que le contrôle a repéré

Diagnostic Codex `gpt-6.2-sol`, contrôle en aveugle `gpt-6.3-astra` sur six extraits mélangés, clé séparée. Gemini Neon indisponible après échec d’authentification et refus de relance externe. Contextes séparés, même famille de modèles.

- **Deux altérations détectées sur deux.** Le contrôleur retrouve les [familles exposées à des trajets plus longs](../../../themes/08-sante-autonomie/manifest.json#L172) et refuse de garantir un [veto communal conditionnel](../situations/05-logement-urbanisme/releve.json#L46). Il accepte les deux propositions du site.
- **Témoin intact, une alerte levée.** « [Seule la fille remplit ici les conditions du supplément](../situations/12-fiscalite-finances-publiques/releve.json#L330) » est jugé indécidable. J’avais omis du paquet [la phrase établissant que seule la fille a dépassé le seuil](../situations/12-fiscalite-finances-publiques/citoyen.md#L27). La formule seule ne l’établit pas.
- **Réserve sur le contexte du 12.** Acompte fidèle. L’écart préexistant entre « sans voiture » dans le [cas initial](../situations/12-fiscalite-finances-publiques/releve.json#L6) et « à pied » dans le résumé subsiste. Un trajet en bus les distingue. Le [récit complet](../situations/12-fiscalite-finances-publiques/citoyen.md#L7) justifie « entreprises » et conserve la consultation de remplacement, absente du résumé.

## Vérifications reproductibles sur `62ea595`

**Rendu local dans Edge, contrôlé avec Playwright.** [Profiles](../../../web/src/Reader.tsx#L85) reprend **38 des 46 passages** de `arbitrages_et_perdants`. Les 46 figurent sous « Examiner les risques et les arbitrages » et directement dans les [fiches du prototype](../prototype2c/visions.py#L58), avant les situations. Comparaison avec l’axe, la vision et l’alerte visibles, cartes A à D.

| Thème | Repris / total par carte | Ce que précisent les huit passages en détail |
|---|---|---|
| [05](../../../themes/05-logement-urbanisme/manifest.json#L318) | 3/3 · 3/4 · 3/3 · 3/3 | B, risque d’éloignement. |
| [08](../../../themes/08-sante-autonomie/manifest.json#L324) | 3/3 · 3/4 · 3/3 · 4/4 | B, recentrage annoncé, mais reconversion des salariés et perte possible de revenus des praticiens en détail. |
| [12](../../../themes/12-fiscalite-finances-publiques/manifest.json#L228) | 3/4 · 3/5 · 4/5 · 3/5 | A, trajets faute de services de remplacement. B, loyers déjà évoqués et perte de maîtrise fiscale locale. C, ingénierie citée, risque de payer sans travaux comparables. D, niches déjà évoquées et charge possible sur salariés ou consommateurs. |

Les loyers et les niches ont déjà un repère dans le résumé. En revanche, la reconversion et le report possible de l’impôt sur les salariés désignent d’autres perdants. Le plafond d’une proposition par thème les laisse hors essai.

**D’après le code**, [Essentiel](../../../web/DESIGN_SPEC.md#L64) expose le principe et le solde avant le choix. Approfondir donne mécanismes et fourchettes, Expert le calcul. Les [aides](../../../web/src/Amounts.tsx#L53) expliquent unités, équivalents et termes techniques. Les douze soldes centraux correspondent aux recettes moins dépenses sans arrondi.

**Six questions, 24 motifs et liens vérifiés** dans le [prototype](../prototype2c/situations.py#L145). Les motifs suffisent à distinguer les moyens sans classer les demandes. Chaque ligne rapproche un choix ouvert dans les quatre visions et un engagement explicite.

- [Logement](../consolidation2a/selection.md#05-familles) · La grille du service public foncier écarte l’ancienneté locale sans départager garde et hôtel. [Près de la gare](../consolidation2a/selection.md#05-gare), le droit sous conditions écarte le seul refus esthétique. En subsidiarité, le veto se déduit seulement si la commune maîtrise aussi la densité privée.
- [Santé](../consolidation2a/selection.md#08-rappel) · La responsabilité territoriale réserve des créneaux aux jeunes à l’ouverture d’un centre, sans leur garantir cette demi-journée. [Pour les courses](../consolidation2a/selection.md#08-courses), la vision Autonomie choisie exige l’accord séparé de la fille. Le rang des visites reste ouvert.
- [Fiscalité](../consolidation2a/selection.md#12-centre) · Protéger le premier mois conditionne la hausse. La règle d’or classe les projets sans réserver les fonds au centre. [Pour les legs](../consolidation2a/selection.md#12-legs), si les droits ordinaires épuisent la marge, seul le supplément tombe à zéro.

**À observer.** Les lecteurs savent-ils expliquer le principe avant l’exemple, nommer qui attend et distinguer suivi et priorité ? Les [retours du 06](../prototype2c/bilan-essais.md) ne le démontrent pas. [Périmètre inchangé](../ARBITRAGES_V3-2d.md).
