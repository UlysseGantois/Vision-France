import type { Option } from './types.ts'

export const criteria: Record<string, string> = {
  croissance_pib: 'Croissance du PIB', emploi: 'Emploi', inflation: 'Inflation',
  emissions_ges: 'Émissions de gaz à effet de serre', inegalites: 'Inégalités',
}

type Polarity = 'favorable' | 'mixed' | 'unfavorable' | 'unknown'

// Ces deux axes mêlent sens de la variation et appréciation du résultat.
// Sens relu dans l'explication de chaque option. Tout nouveau cas reste à examiner.
const reviewed: Record<string, { up: string[]; down: string[] }> = {
  emissions_ges: {
    up: ['autonomie-haute-intensite', 'mobilisation-territoriale-obligatoire',
      'souverainete-industrielle-numerique'],
    down: ['renouvellement-nucleaire-en-serie', 'dividende-climatique', 'chaleur-collective-et-eau',
      'kilometres-electrifies', 'sobriete-reallocation', 'fiscalite-environnementale-agricole'],
  },
  inegalites: {
    up: ['comp-horizontale', 'mobilisation-territoriale-obligatoire', 'route-tarifee',
      'vie-active-prolongee', 'consolidation-structurelle-depense'],
    down: ['acces-garanti', 'service-public-foncier', 'continuite-emploi-salaire', 'socle-primaire-garanti',
      'garantie-territoriale-parcours', 'grande-securite-sociale', 'responsabilite-territoriale',
      'autonomie-choisie', 'courtes-peines-milieu-ouvert', 'stocks-anciens-acces-local',
      'presence-nationale-ciblee', 'prevention-par-bassin', 'recours-et-controle-independant',
      'justice-fiscale-capital-transmissions', 'service-public-territorial-des-repas',
      'souverainete-industrielle-numerique', 'acces-effectif-aux-droits', 'garantie-nationale-acces',
      'priorite-usages-residents', 'garantie-nationale-de-service', 'sortie-du-travail-irregulier',
      'priorite-aux-competences-des-residents'],
    // continuite-educative-sortie décrit le public ciblé sans préciser le sens de l'écart.
  },
}

export function polarity(option: Option, criterion: string): Polarity {
  const tendency = option.macro[criterion]
  if (tendency === 'neutre' || tendency === 'incertain') return 'mixed'
  if (!option.macroReasons?.[criterion]?.trim() || !Object.hasOwn(criteria, criterion)) return 'unknown'
  if (!/^(fortement_)?(positif|negatif)$/.test(tendency)) return 'unknown'
  const reading = reviewed[criterion]
  if (reading) {
    if (reading.up.includes(option.id)) return 'unfavorable'
    if (reading.down.includes(option.id)) return 'favorable'
    return 'unknown'
  }
  const up = tendency.endsWith('positif')
  return up === (criterion === 'inflation') ? 'unfavorable' : 'favorable'
}
