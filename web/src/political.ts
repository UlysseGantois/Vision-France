import type { Budget, Selection } from './types.ts'

export const VARIANT_LETTERS = 'ABCDEF' as const
export const PROJECTION_TOLERANCE = { atol: 1e-9, rtol: 1e-9 } as const
export const FRAGILE_THRESHOLDS = {
  minThemesGlobal: 6,
  minThemesPole: 2,
  maxAvgIndeterminePct: 30,
  minPairsPanorama: 10,
} as const

export type Actor = {
  id: string
  nom: string
  repere_texte: string
  couleurs: { clair: string; sombre: string }
}

export type Measure = {
  intitule: string
  source: string
  date_source: string
  url_primaire: string
  statut_chiffrage: 'non_chiffre' | 'chiffre_par_le_parti' | 'evalue_par_organisme_independant'
  url_chiffrage?: string
  organisme_independant?: string
}

export type ReconciledLine = {
  variante_id: string
  mecanisme: string
  depenses: { min: number; central: number; max: number }
  recettes: { min: number; central: number; max: number }
  justification: string
}

export type ExternalBudgetTable = Budget & {
  reference: string
  lignes: ReconciledLine[]
}

export type TransfertBudgetaire = {
  statut: 'integral_transferable' | 'partiel_identifie' | 'non_transferable' | 'indetermine'
  mecanismes_couverts: string[]
  perimetre_identique: boolean | null
  financements_documentes: boolean | null
  calibrage_comparable: boolean | null
  table_externe_reconciliee?: ExternalBudgetTable | null
  justification: string
}

export type ReorientationF1 = {
  mesure_index: number
  theme_cible: string
  proprietaire_comptable: string
  poids_pct: number
  motif: string
}

export type ExclusionF3 = {
  mesure_index: number
  code: 'F3-L' | 'F3-P'
  identite_ou_contrainte: string
  preuve: string
}

export type Position = {
  acteur_id: string
  theme_id: string
  date_consultation: string
  millesime_source: '2027' | '2024_legislatives' | '2022_fallback' | 'votes_declaratif' | null
  statut_qualification: 'indeterminee' | 'qualifiee_v3'
  mention_fallback?: string
  mesures_phares: Measure[]
  rattachement_vision_france: {
    mode: 'unique' | 'hybride_pondere' | 'hors_spectre' | 'non_documente'
    ponderation_variantes: { variante_id: string; poids_pct: number }[]
    hors_spectre_pct: number | null
    hors_spectre_etabli_pct: number | null
    indetermine_pct: number | null
    reoriente_inter_themes_pct: number | null
    degre_proximite: 'fort' | 'partiel' | 'eloigne' | 'hors_spectre' | 'non_documente'
    transfert_budgetaire: TransfertBudgetaire
    chiffrage_interpole: null
    reorientations_f1?: ReorientationF1[]
    exclusions_f3?: ExclusionF3[]
    convergences: string[]
    divergences_et_hors_spectre: string[]
    angles_morts: string[]
  }
}

export type Mix = Record<string, string | Position>
type Choice = string | Position | undefined
type Point = { x: number; y: number; count: number }
export type FrameDiagnostics = {
  mode: string
  rang_effectif: number
  n_themes: number
  n_colonnes: number
  variance_expliquee_pc1_pct: number
  variance_expliquee_pc2_pct: number
  variance_expliquee_2d_pct: number
  ratio_sigma2_sigma3: number | null
  inertie_totale: number
  inertie_p1_p4: number
  inertie_acteurs: number
  part_inertie_p1_p4_pct: number
  part_inertie_acteurs_pct: number
  inertie_par_theme: Record<string, number>
  tolerance_python_ts: { atol: number; rtol: number }
}
export type Frame = {
  points: Record<string, Point>
  axes: Record<string, Record<string, [number, number]>>
  centers: Record<string, [number, number]>
  origin: [number, number]
  diagnostics?: FrameDiagnostics
}
export type Political = {
  actors: Actor[]
  positions: Record<string, Record<string, Position>>
  variants: Record<string, string[]>
  mechanisms: Record<string, Record<string, string[]>>
  frames: Record<string, Record<'all' | '2027', Frame | null>>
  framesActorsOnly?: Record<string, Record<'all' | '2027', Frame | null>>
}

function isPair(value: unknown) {
  return Array.isArray(value) && value.length === 2 && value.every(Number.isFinite)
}

function isRange(range: unknown) {
  const r = range as { min?: unknown; central?: unknown; max?: unknown } | null | undefined
  return !!r && [r.min, r.central, r.max].every(Number.isFinite)
    && (r.min as number) <= (r.central as number) && (r.central as number) <= (r.max as number)
}

function validDate(value: string) {
  return /^\d{4}-\d{2}-\d{2}$/.test(value) && Number.isFinite(Date.parse(value))
    && new Date(value).toISOString().slice(0, 10) === value
}

function sameStringSet(a: string[], b: string[]) {
  const sa = new Set(a), sb = new Set(b)
  return sa.size === sb.size && [...sa].every(item => sb.has(item))
}

/**
 * Décision unique centralisée R1 pour le transfert intégral (utilisée par validTransfert,
 * wholeSelection et ModelBudget) : exige statut qualifiee_v3, mode unique à 100 %,
 * 3 critères de transférabilité vrais ET égalité exhaustive des mécanismes avec le manifeste
 * dès que le référentiel des mécanismes est fourni.
 */
export function isIntegralTransferable(
  pos: Position,
  variantMechanisms?: Record<string, string[]>,
): boolean {
  if (pos.statut_qualification !== 'qualifiee_v3') return false
  const link = pos.rattachement_vision_france
  const tb = link.transfert_budgetaire
  if (!tb || tb.statut !== 'integral_transferable') return false
  if (link.mode !== 'unique' || link.ponderation_variantes.length !== 1
    || link.ponderation_variantes[0].poids_pct !== 100) return false
  if (link.hors_spectre_etabli_pct !== 0 || link.indetermine_pct !== 0
    || link.reoriente_inter_themes_pct !== 0) return false
  if (tb.perimetre_identique !== true || tb.financements_documentes !== true
    || tb.calibrage_comparable !== true) return false
  if (!Array.isArray(tb.mecanismes_couverts) || tb.mecanismes_couverts.length < 1) return false
  if ((tb.table_externe_reconciliee ?? null) !== null) return false
  // Fail-closed (R1/B1) : sans référentiel explicite et non vide de la variante, aucun transfert intégral n'est admis.
  if (!variantMechanisms) return false
  const vid = link.ponderation_variantes[0].variante_id
  const expected = variantMechanisms[vid]
  if (!Array.isArray(expected) || expected.length < 1) return false
  return sameStringSet(tb.mecanismes_couverts, expected)
}

function validTransfert(
  pos: Position,
  variantMechanisms?: Record<string, string[]>,
) {
  const link = pos.rattachement_vision_france
  const tb = link.transfert_budgetaire
  const statutQualif = pos.statut_qualification
  if (!tb || typeof tb.justification !== 'string' || !tb.justification.trim()) return false
  if (!['integral_transferable', 'partiel_identifie', 'non_transferable', 'indetermine'].includes(tb.statut)) return false
  if (!Array.isArray(tb.mecanismes_couverts) || !tb.mecanismes_couverts.every(s => typeof s === 'string' && s.trim())) return false
  const table = tb.table_externe_reconciliee ?? null
  if (statutQualif === 'indeterminee' || link.mode === 'non_documente' || link.mode === 'hors_spectre') {
    return (tb.statut === 'non_transferable' || tb.statut === 'indetermine') && table === null
  }
  if (tb.statut === 'integral_transferable') {
    return isIntegralTransferable(pos, variantMechanisms)
  }
  if (tb.statut === 'partiel_identifie') {
    if (tb.mecanismes_couverts.length < 1) return false
    const coveredVars = new Set(link.ponderation_variantes.map(p => p.variante_id))
    const coveredMechs = new Set(tb.mecanismes_couverts)
    if (variantMechanisms) {
      const allowedMechs = new Set([...coveredVars].flatMap(vid => variantMechanisms[vid] ?? []))
      if (![...coveredMechs].every(m => allowedMechs.has(m))) return false
    }
    if (table === null) return true
    const seenPairs = new Set<string>()
    const linesOk = typeof table.reference === 'string' && !!table.reference.trim()
      && Array.isArray(table.lignes) && table.lignes.length >= 1
      && table.lignes.every(l => {
        const key = `${l.variante_id}::${l.mecanisme}`
        if (seenPairs.has(key)) return false
        seenPairs.add(key)
        const mechInManifest = !variantMechanisms
          || (variantMechanisms[l.variante_id] ?? []).includes(l.mecanisme)
        return coveredVars.has(l.variante_id) && coveredMechs.has(l.mecanisme) && mechInManifest
          && isRange(l.depenses) && isRange(l.recettes)
      })
      && isRange(table.depenses) && isRange(table.recettes) && isRange(table.solde_net)
    if (!linesOk) return false
    const near = (a: number, b: number) => Math.abs(a - b) <= 1e-9
    const lvls = ['min', 'central', 'max'] as const
    const opp = ['max', 'central', 'min'] as const
    return lvls.every((lvl, idx) => {
      const depSum = table.lignes.reduce((s, l) => s + l.depenses[lvl], 0)
      const recSum = table.lignes.reduce((s, l) => s + l.recettes[lvl], 0)
      const depOpp = table.lignes.reduce((s, l) => s + l.depenses[opp[idx]], 0)
      return near(table.depenses[lvl], depSum)
        && near(table.recettes[lvl], recSum)
        && near(table.solde_net[lvl], recSum - depOpp)
    })
  }
  return table === null
}

function validPosition(
  pos: Position,
  actor: string,
  theme: string,
  options: string[],
  variantMechanisms?: Record<string, string[]>,
) {
  if (pos?.acteur_id !== actor || pos.theme_id !== theme || !validDate(pos.date_consultation)) return false
  if (!['indeterminee', 'qualifiee_v3'].includes(pos.statut_qualification)) return false
  const link = pos.rattachement_vision_france
  if (!link || !Array.isArray(link.ponderation_variantes) || !Array.isArray(pos.mesures_phares)) return false
  if (link.chiffrage_interpole !== null) return false
  if (![link.convergences, link.divergences_et_hors_spectre, link.angles_morts].every(
    list => Array.isArray(list) && list.every(s => typeof s === 'string'))) return false
  const parts = link.ponderation_variantes
  if (parts.length > 6 || !parts.every(p => options.includes(p?.variante_id) && Number.isInteger(p.poids_pct) && p.poids_pct > 0)
    || new Set(parts.map(p => p.variante_id)).size !== parts.length) return false
  if (!validTransfert(pos, variantMechanisms)) return false
  if (link.mode === 'non_documente') {
    return pos.millesime_source === null && !pos.mesures_phares.length && !parts.length
      && link.hors_spectre_pct === null && link.hors_spectre_etabli_pct === null
      && link.indetermine_pct === null && link.reoriente_inter_themes_pct === null
      && link.degre_proximite === 'non_documente'
  }
  const fallback = pos.millesime_source === '2022_fallback'
  if (fallback && pos.mention_fallback !== 'Source 2022 · non actualisé 2027') return false
  if (link.mode === 'hors_spectre' ? link.degre_proximite !== 'hors_spectre'
    : !['fort', 'partiel', 'eloigne'].includes(link.degre_proximite)) return false
  if (!['2027', '2024_legislatives', '2022_fallback', 'votes_declaratif'].includes(pos.millesime_source ?? '')
    || pos.mesures_phares.length < 2 || pos.mesures_phares.length > 4
    || !pos.mesures_phares.every(m => typeof m?.intitule === 'string' && typeof m.source === 'string'
      && validDate(m.date_source) && /^https?:\/\//.test(m.url_primaire)
      && (fallback ? m.date_source.startsWith('2022-') : /^202[4-7]-/.test(m.date_source))
      && (pos.millesime_source !== '2024_legislatives' || m.date_source.startsWith('2024-'))
      && (m.statut_chiffrage !== 'evalue_par_organisme_independant' || typeof m.organisme_independant === 'string')
      && ['non_chiffre', 'chiffre_par_le_parti', 'evalue_par_organisme_independant'].includes(m.statut_chiffrage)
      && (m.statut_chiffrage === 'non_chiffre' || /^https?:\/\//.test(m.url_chiffrage ?? '')))) return false
  const hs = link.hors_spectre_etabli_pct
  const u = link.indetermine_pct
  const t = link.reoriente_inter_themes_pct
  if (![hs, u, t].every(v => v !== null && Number.isInteger(v) && (v as number) >= 0 && (v as number) <= 100)) return false
  if (link.hors_spectre_pct !== hs) return false
  const nMeasures = pos.mesures_phares.length
  const f3Indices = new Set<number>()
  for (const excl of link.exclusions_f3 ?? []) {
    if (!Number.isInteger(excl.mesure_index) || excl.mesure_index < 1 || excl.mesure_index > nMeasures
      || f3Indices.has(excl.mesure_index)) return false
    f3Indices.add(excl.mesure_index)
  }
  const nEvaluable = nMeasures - f3Indices.size
  const maxPerMeasure = nEvaluable > 0 ? Math.ceil(100 / nEvaluable) : 0
  const f1Indices = new Set<number>()
  let f1Sum = 0
  for (const item of link.reorientations_f1 ?? []) {
    if (!Number.isInteger(item.mesure_index) || item.mesure_index < 1 || item.mesure_index > nMeasures
      || !Number.isInteger(item.poids_pct) || item.poids_pct < 1 || item.poids_pct > maxPerMeasure
      || f1Indices.has(item.mesure_index) || f3Indices.has(item.mesure_index)
      || item.theme_cible === theme || item.proprietaire_comptable !== item.theme_cible) return false
    f1Indices.add(item.mesure_index)
    f1Sum += item.poids_pct
  }
  if (f1Sum !== (t as number)) return false
  const allF3 = f3Indices.size === nMeasures
  const totalMass = parts.reduce((sum, p) => sum + p.poids_pct, 0) + (hs as number) + (u as number) + (t as number)
  if (allF3 ? (totalMass !== 0 || link.mode !== 'hors_spectre') : totalMass !== 100) return false
  if (link.mode === 'unique' && parts.length !== 1 || link.mode === 'hybride_pondere' && parts.length < 2
    || link.mode === 'hors_spectre' && parts.length || !['unique', 'hybride_pondere', 'hors_spectre'].includes(link.mode)) return false
  return true
}

function validFrame(frame: Frame | null | undefined, variants: Record<string, string[]>) {
  if (frame === null) return true
  if (!frame || !isPair(frame.origin) || !frame.points || !frame.axes) return false
  if (!Object.values(frame.points).every(p => p && Number.isFinite(p.x) && Number.isFinite(p.y) && p.count > 0)) return false
  return Object.entries(frame.axes).every(([id, axes]) => {
    const expected = variants[id]
    return !!expected && isPair(frame.centers?.[id]) && !!axes
      && Object.keys(axes).length === expected.length && expected.every(option => isPair(axes[option]))
  })
}

export function isPolitical(value: unknown): value is Political {
  const data = value as Political
  if (!Array.isArray(data?.actors) || data.actors.length !== 10 || !data.positions || !data.frames?.[''] || !data.variants || !data.mechanisms) return false
  const themes = Object.keys(data.variants)
  if (themes.length !== 18 || new Set(data.actors.map(actor => actor?.id)).size !== 10) return false
  if (!Object.entries(data.variants).every(([tid, ids]) =>
    Array.isArray(ids) && ids.length >= 4 && ids.length <= 6 && new Set(ids).size === ids.length
    && !!data.mechanisms[tid] && ids.every(vid =>
      Array.isArray(data.mechanisms[tid][vid]) && data.mechanisms[tid][vid].length >= 1
      && data.mechanisms[tid][vid].every(m => typeof m === 'string' && !!m.trim())))) return false
  for (const actor of data.actors) {
    if (!actor?.id || !actor.nom || !actor.repere_texte || !actor.couleurs?.clair || !actor.couleurs.sombre) return false
    const cards = data.positions[actor.id]
    if (!cards || Object.keys(cards).length !== themes.length
      || !themes.every(id => validPosition(cards[id], actor.id, id, data.variants[id], data.mechanisms[id]))) return false
  }
  const framesOk = Object.keys(data.frames).length === 5 && Object.values(data.frames).every(scope =>
    [scope?.all, scope?.['2027']].every(frame => validFrame(frame, data.variants)))
  const actorsFramesOk = data.framesActorsOnly === undefined
    || (Object.keys(data.framesActorsOnly).length === 5 && Object.values(data.framesActorsOnly).every(scope =>
      [scope?.all, scope?.['2027']].every(frame => validFrame(frame, data.variants))))
  return framesOk && actorsFramesOk
}

export function weights(choice: Choice): Record<string, number> {
  if (!choice) return {}
  if (typeof choice === 'string') return { [choice]: 100 }
  return Object.fromEntries(choice.rattachement_vision_france.ponderation_variantes
    .map(part => [part.variante_id, part.poids_pct]))
}

export function masses(choice: Choice): { covered: number; hs: number; indetermine: number; reoriente: number } | null {
  if (!choice) return null
  if (typeof choice === 'string') return { covered: 100, hs: 0, indetermine: 0, reoriente: 0 }
  const link = choice.rattachement_vision_france
  if (link.mode === 'non_documente' || link.hors_spectre_etabli_pct === null) return null
  const covered = link.ponderation_variantes.reduce((sum, p) => sum + p.poids_pct, 0)
  return {
    covered,
    hs: link.hors_spectre_etabli_pct,
    indetermine: link.indetermine_pct ?? 0,
    reoriente: link.reoriente_inter_themes_pct ?? 0,
  }
}

export function overlap(a: Choice, b: Choice): number | null {
  const left = Object.entries(weights(a))
  const right = weights(b)
  if (!left.length || !Object.keys(right).length) return null
  return left.reduce((total, [id, weight]) => total + Math.min(weight, right[id] ?? 0), 0)
}

function average(total: number, count: number) {
  return { score: count ? total / count : null, count }
}

export function isAllExcludedF3(pos: Position): boolean {
  const link = pos.rattachement_vision_france
  const n = pos.mesures_phares.length
  return n > 0 && (link.exclusions_f3?.length ?? 0) === n
}

export function describeUncoveredPosition(pos: Position): string {
  const link = pos.rattachement_vision_france
  if (link.mode === 'non_documente') return 'Non documenté · à compléter'
  if (isAllExcludedF3(pos)) return 'Exclu hors dénominateur (F3) · aucune mesure évaluable'
  const hs = link.hors_spectre_etabli_pct ?? 0
  const u = link.indetermine_pct ?? 0
  const t = link.reoriente_inter_themes_pct ?? 0
  if (hs > 0 && u === 0 && t === 0) return 'Hors spectre établi · aucun équivalent chiffrable'
  if (hs === 0 && u > 0 && t === 0) return 'Indéterminé (F2) · documentation insuffisante'
  if (hs === 0 && u === 0 && t > 0) return 'Réorienté inter-thèmes (F1) · rattaché à un autre thème'
  return 'Sans variante couverte · hors spectre établi, indéterminé (F2) ou réorienté (F1)'
}

export function isFragilePairCount(count: number): boolean {
  return count > 0 && count < FRAGILE_THRESHOLDS.minPairsPanorama
}

export function comparable(mix: Mix, other: Mix, themeIds: string[], isPole = false) {
  let total = 0, count = 0, missing = 0, undocumented = 0, outside = 0
  let sumCovered = 0, sumHs = 0, sumU_a = 0, sumU_b = 0, sumT = 0
  for (const id of themeIds) {
    const a = mix[id], b = other[id]
    if (!a || !b) {
      missing++
    } else if ([a, b].some(choice => typeof choice !== 'string'
      && choice.rattachement_vision_france.mode === 'non_documente')) {
      undocumented++
    } else {
      const score = overlap(a, b)
      if (score === null) outside++
      else {
        count++
        total += score
        // Dénominateur R4 : masses calculées strictement sur les thèmes comparables du périmètre,
        // avec symétrie exacte A/B sur l'indétermination (B4).
        const ma = masses(a)
        const mb = masses(b)
        if (ma) sumU_a += ma.indetermine
        if (mb) {
          sumCovered += mb.covered
          sumHs += mb.hs
          sumU_b += mb.indetermine
          sumT += mb.reoriente
        }
      }
    }
  }
  const chosen = themeIds.filter(id => typeof mix[id] === 'string'
    || mix[id] && mix[id].rattachement_vision_france.mode !== 'non_documente').length
  const avgCovered = count ? sumCovered / count : null
  const avgHs = count ? sumHs / count : null
  const avgIndetermineSelf = count ? sumU_a / count : null
  const avgIndetermineOther = count ? sumU_b / count : null
  const avgIndetermine = count ? Math.max(sumU_a, sumU_b) / count : null
  const avgReoriente = count ? sumT / count : null
  const minCount = isPole ? FRAGILE_THRESHOLDS.minThemesPole : FRAGILE_THRESHOLDS.minThemesGlobal
  const fragileReasons: string[] = []
  if (count > 0 && count < minCount) {
    fragileReasons.push(`${count} thème${count > 1 ? 's' : ''} comparable${count > 1 ? 's' : ''} < seuil ${minCount}`)
  }
  if (count > 0 && (avgIndetermine ?? 0) > FRAGILE_THRESHOLDS.maxAvgIndeterminePct) {
    fragileReasons.push(`indétermination moyenne ${avgIndetermine!.toFixed(1)} % > seuil ${FRAGILE_THRESHOLDS.maxAvgIndeterminePct} %`)
  }
  const fragile = fragileReasons.length > 0
  return {
    ...average(total, count),
    chosen, missing, undocumented, outside,
    avgCovered, avgHs, avgIndetermine, avgIndetermineSelf, avgIndetermineOther, avgReoriente,
    fragile, fragileReasons,
  }
}

export function pairScore(positions: Position[]) {
  let total = 0, count = 0
  const comparablePos = new Set<Position>()
  for (const [i, first] of positions.entries()) {
    for (const second of positions.slice(i + 1)) {
      const score = overlap(first, second)
      if (score !== null) {
        count++
        total += score
        comparablePos.add(first)
        comparablePos.add(second)
      }
    }
  }
  let sumU = 0
  for (const pos of comparablePos) {
    sumU += masses(pos)?.indetermine ?? 0
  }
  const avgIndetermine = comparablePos.size ? sumU / comparablePos.size : null
  const reasons: string[] = []
  if (isFragilePairCount(count)) {
    reasons.push(`${count} paire${count > 1 ? 's' : ''} comparable${count > 1 ? 's' : ''} < seuil ${FRAGILE_THRESHOLDS.minPairsPanorama}`)
  }
  if (count > 0 && (avgIndetermine ?? 0) > FRAGILE_THRESHOLDS.maxAvgIndeterminePct) {
    reasons.push(`indétermination moyenne ${avgIndetermine!.toFixed(1)} % > seuil ${FRAGILE_THRESHOLDS.maxAvgIndeterminePct} %`)
  }
  const fragile = reasons.length > 0
  const fragileReason = fragile ? reasons.join(' ; ') : null
  return { ...average(total, count), avgIndetermine, fragile, fragileReason }
}

/**
 * Contrat R1 : une position partisane n'est chargée dans wholeSelection() (et donc
 * dans le moteur budgétaire) QUE si elle est qualifiée V3, unique à 100 % ET explicitement
 * démontrée `integral_transferable` (périmètre, financements et calibrage vérifiés).
 */
export function wholeSelection(
  mix: Mix,
  mechanismsByTheme?: Record<string, Record<string, string[]>>,
): Selection {
  const result: Selection = {}
  for (const [theme, choice] of Object.entries(mix)) {
    if (typeof choice === 'string') {
      result[theme] = choice
    } else if (isIntegralTransferable(choice, mechanismsByTheme?.[theme])) {
      result[theme] = choice.rattachement_vision_france.ponderation_variantes[0].variante_id
    }
  }
  return result
}

/**
 * Contrat R1 : aucune interpolation linéaire par poids_pct.
 * Retourne un budget partiel UNIQUEMENT si la fiche est qualifiée V3, possède au moins une
 * variante couverte, transfert_budgetaire.statut === 'partiel_identifie' ET qu'une table
 * externe réconciliée par mécanisme est publiée ; sinon null (jamais 0).
 */
export function transferablePartialBudget(pos: Position): Budget | null {
  if (pos.statut_qualification !== 'qualifiee_v3') return null
  const link = pos.rattachement_vision_france
  if (link.mode === 'hors_spectre' || link.mode === 'non_documente' || !link.ponderation_variantes.length) return null
  const tb = link.transfert_budgetaire
  if (!tb || tb.statut !== 'partiel_identifie' || !tb.table_externe_reconciliee) return null
  const table = tb.table_externe_reconciliee
  return { depenses: table.depenses, recettes: table.recettes, solde_net: table.solde_net }
}

export function interpolation(pos: Position): Budget | null {
  return transferablePartialBudget(pos)
}

export function projection(data: Political, pole: string, only2027: boolean, mix: Mix, actorsOnly = false): Record<string, Point> {
  const source = actorsOnly ? data.framesActorsOnly : data.frames
  const frame = source?.[pole]?.[only2027 ? '2027' : 'all']
  if (!frame) return {}
  const [x0, y0] = frame.origin
  let x = x0, y = y0, count = 0
  for (const [theme, axes] of Object.entries(frame.axes)) {
    const parts = weights(mix[theme])
    if (!Object.keys(parts).length) continue
    count++
    const [cx, cy] = frame.centers[theme]
    x -= cx
    y -= cy
    for (const [id, [dx, dy]] of Object.entries(axes)) {
      x += dx * (parts[id] ?? 0)
      y += dy * (parts[id] ?? 0)
    }
  }
  return count ? { ...frame.points, me: { x, y, count } } : { ...frame.points }
}
