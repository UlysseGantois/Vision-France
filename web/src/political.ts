import type { Budget, Selection } from './types.ts'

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

export type Position = {
  acteur_id: string
  theme_id: string
  date_consultation: string
  millesime_source: '2027' | '2024_legislatives' | '2022_fallback' | 'votes_declaratif' | null
  mention_fallback?: string
  mesures_phares: Measure[]
  rattachement_vision_france: {
    mode: 'unique' | 'hybride_pondere' | 'hors_spectre' | 'non_documente'
    ponderation_variantes: { variante_id: string; poids_pct: number }[]
    hors_spectre_pct: number | null
    degre_proximite: 'fort' | 'partiel' | 'eloigne' | 'hors_spectre' | 'non_documente'
    chiffrage_interpole: (Budget & { mention: string; unite: string }) | null
    convergences: string[]
    divergences_et_hors_spectre: string[]
    angles_morts: string[]
  }
}

export type Mix = Record<string, string | Position>
type Choice = string | Position | undefined
type Point = { x: number; y: number; count: number }
type Frame = {
  points: Record<string, Point>
  axes: Record<string, Record<string, [number, number]>>
  centers: Record<string, [number, number]>
  origin: [number, number]
}
export type Political = {
  actors: Actor[]
  positions: Record<string, Record<string, Position>>
  variants: Record<string, string[]>
  frames: Record<string, Record<'all' | '2027', Frame | null>>
}

function isPair(value: unknown) {
  return Array.isArray(value) && value.length === 2 && value.every(Number.isFinite)
}

function validDate(value: string) {
  return /^\d{4}-\d{2}-\d{2}$/.test(value) && Number.isFinite(Date.parse(value))
    && new Date(value).toISOString().slice(0, 10) === value
}

function validPosition(pos: Position, actor: string, theme: string, options: string[]) {
  if (pos?.acteur_id !== actor || pos.theme_id !== theme || !validDate(pos.date_consultation)) return false
  const link = pos.rattachement_vision_france
  if (!link || !Array.isArray(link.ponderation_variantes) || !Array.isArray(pos.mesures_phares)) return false
  if (![link.convergences, link.divergences_et_hors_spectre, link.angles_morts].every(
    list => Array.isArray(list) && list.every(s => typeof s === 'string'))) return false
  const parts = link.ponderation_variantes
  if (!parts.every(p => options.includes(p?.variante_id) && Number.isInteger(p.poids_pct) && p.poids_pct > 0)
    || new Set(parts.map(p => p.variante_id)).size !== parts.length) return false
  if (link.mode === 'non_documente') {
    return pos.millesime_source === null && !pos.mesures_phares.length && !parts.length
      && link.hors_spectre_pct === null && link.chiffrage_interpole === null && link.degre_proximite === 'non_documente'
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
  const rest = link.hors_spectre_pct
  if (rest === null || !Number.isInteger(rest) || rest < 0
    || parts.reduce((sum, p) => sum + p.poids_pct, rest) !== 100) return false
  if (link.mode === 'unique' && parts.length !== 1 || link.mode === 'hybride_pondere' && parts.length < 2
    || link.mode === 'hors_spectre' && parts.length || !['unique', 'hybride_pondere', 'hors_spectre'].includes(link.mode)) return false
  const estimate = link.chiffrage_interpole
  if (link.mode !== 'hybride_pondere' || rest >= 50) return estimate === null
  return estimate?.mention === 'Estimation pondérée à partir des variantes Vision France, hors mesures non couvertes'
    && estimate.unite === 'Md€ constants 2026/an à 5 ans' && [estimate.depenses, estimate.recettes, estimate.solde_net].every(range =>
    range && [range.min, range.central, range.max].every(Number.isFinite))
}

// Le schéma complet et les recalculs sont appliqués en Python. Contrôler aussi les
// jointures et les champs consommés par le lecteur avant de publier un téléchargement.
export function isPolitical(value: unknown): value is Political {
  const data = value as Political
  if (!Array.isArray(data?.actors) || data.actors.length !== 10 || !data.positions || !data.frames?.[''] || !data.variants) return false
  const themes = Object.keys(data.variants)
  if (themes.length !== 18 || new Set(data.actors.map(actor => actor?.id)).size !== 10) return false
  if (!Object.values(data.variants).every(ids => Array.isArray(ids) && ids.length === 4 && new Set(ids).size === 4)) return false
  for (const actor of data.actors) {
    if (!actor?.id || !actor.nom || !actor.repere_texte || !actor.couleurs?.clair || !actor.couleurs.sombre) return false
    const cards = data.positions[actor.id]
    if (!cards || Object.keys(cards).length !== themes.length
      || !themes.every(id => validPosition(cards[id], actor.id, id, data.variants[id]))) return false
  }
  return Object.keys(data.frames).length === 5 && Object.values(data.frames).every(scope =>
    [scope?.all, scope?.['2027']].every(frame => frame === null || frame && isPair(frame.origin) && frame.points
      && Object.values(frame.points).every(p => p && Number.isFinite(p.x) && Number.isFinite(p.y) && p.count > 0)
      && frame.axes && Object.entries(frame.axes).every(([id, axes]) => isPair(frame.centers?.[id])
        && axes && Object.keys(axes).length === 4 && data.variants[id]?.every(option => isPair(axes[option])))))
}

export function weights(choice: Choice): Record<string, number> {
  if (!choice) return {}
  if (typeof choice === 'string') return { [choice]: 100 }
  return Object.fromEntries(choice.rattachement_vision_france.ponderation_variantes
    .map(part => [part.variante_id, part.poids_pct]))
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

export function comparable(mix: Mix, other: Mix, themeIds: string[]) {
  let total = 0, count = 0, missing = 0, undocumented = 0, outside = 0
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
      }
    }
  }
  const chosen = themeIds.filter(id => typeof mix[id] === 'string'
    || mix[id] && mix[id].rattachement_vision_france.mode !== 'non_documente').length
  return { ...average(total, count), chosen, missing, undocumented, outside }
}

export function pairScore(positions: Position[]) {
  let total = 0, count = 0
  for (const [i, first] of positions.entries()) {
    for (const second of positions.slice(i + 1)) {
      const score = overlap(first, second)
      if (score !== null) {
        count++
        total += score
      }
    }
  }
  return average(total, count)
}

export function wholeSelection(mix: Mix): Selection {
  const result: Selection = {}
  for (const [theme, choice] of Object.entries(mix)) {
    if (typeof choice === 'string') result[theme] = choice
    else {
      const link = choice.rattachement_vision_france
      if (link.mode === 'unique' && link.ponderation_variantes[0].poids_pct === 100) {
        result[theme] = link.ponderation_variantes[0].variante_id
      }
    }
  }
  return result
}

export function interpolation(pos: Position): Budget | null {
  const link = pos.rattachement_vision_france
  if (link.mode !== 'hybride_pondere' || link.hors_spectre_pct === null || link.hors_spectre_pct >= 50) return null
  return link.chiffrage_interpole
}

export function projection(data: Political, pole: string, only2027: boolean, mix: Mix): Record<string, Point> {
  const frame = data.frames[pole]?.[only2027 ? '2027' : 'all']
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
