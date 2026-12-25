import { budgetOf, calculate, kinds, levels } from './engine.ts'
import { interpolation, weights, wholeSelection, type Mix, type Position } from './political.ts'
import type { Budget, Edge, Relations, Theme } from './types.ts'

export function documented(choice: string | Position | undefined) {
  return typeof choice === 'string' || !!choice && choice.rattachement_vision_france.mode !== 'non_documente'
}

const rounded = (x: number) => Math.round(x * 1e9) / 1e9

function add(target: Budget, extra: Budget) {
  for (const flow of ['depenses', 'recettes', 'solde_net'] as const) {
    for (const level of levels) target[flow][level] = rounded(target[flow][level] + extra[flow][level])
  }
}

export function evaluateMix(themes: Theme[], mix: Mix, relations: Relations, ready = true) {
  const selection = wholeSelection(mix)
  const priced = { ...selection }
  const chosen = themes.filter(t => documented(mix[t.id]))
  const exclusions = new Map<string, string>()
  const interpolated = new Map<string, Budget>()
  const components = new Set<string>()
  const hasCorrections = ready && Array.isArray(relations.corrections)
  for (const theme of themes) {
    const choice = mix[theme.id]
    const option = theme.options.find(o => o.id === selection[theme.id])
    if (option) {
      if (!Number.isFinite(budgetOf(option.budget).solde_net.central)) {
        delete priced[theme.id]
        exclusions.set(theme.id, 'Option non chiffrée')
      }
      continue
    }
    if (!choice || typeof choice === 'string') {
      exclusions.set(theme.id, 'Thème à compléter')
      continue
    }
    const link = choice.rattachement_vision_france
    const estimate = interpolation(choice)
    if (estimate) {
      interpolated.set(theme.id, estimate)
      for (const id of Object.keys(weights(choice))) components.add(id)
    }
    if (link.mode === 'non_documente') exclusions.set(theme.id, 'Non documenté · à compléter')
    else if (link.mode === 'hors_spectre') exclusions.set(theme.id, 'Hors spectre · aucun équivalent chiffrable')
    else if (link.mode === 'unique') exclusions.set(theme.id, 'Rattachement partiel · option entière exclue')
    else if (!estimate) exclusions.set(theme.id, 'Hybride sans estimation admissible')
    else if (link.hors_spectre_pct) exclusions.set(theme.id, link.hors_spectre_pct + ' % hors spectre exclus')
  }

  // Ne pas déclarer un prérequis absent si la position cible existe mais échappe au moteur.
  const required = relations.required.filter(edge => !documented(mix[edge.right]) || selection[edge.right])
  const result = calculate(themes, priced, {
    ...relations, required, corrections: hasCorrections ? relations.corrections : [],
  })
  const { alerts } = calculate(themes, selection, { ...relations, required, corrections: [] })
  result.alerts = alerts
  for (const [id, estimate] of interpolated) {
    add(result.raw, estimate)
    add(result.adjusted, estimate)
    for (const [variant, weight] of Object.entries(weights(mix[id]))) {
      const amounts = relations.allocations?.variants[variant]
      for (const spending of [result.rawSpending, result.adjustedSpending]) {
        if (!amounts || !spending) continue
        for (const [kind, value] of Object.entries(amounts))
          spending[kind] = rounded((spending[kind] ?? 0) + value * weight / 100)
      }
      if (!amounts) result.rawSpending = result.adjustedSpending = undefined
    }
  }
  result.pricedCount += interpolated.size
  result.count = chosen.length
  const uncertain = hasCorrections ? relations.corrections.filter(c =>
    c.variantes_requises.some(id => components.has(id)) &&
    c.variantes_requises.every(id => components.has(id) || result.ids.has(id))) : []
  const unavailable = result.pricedCount > 1 && (!hasCorrections || uncertain.length > 0)
  const potential = Object.fromEntries(kinds.map(kind => [kind, new Map<string, Edge[]>()])) as typeof alerts
  const partialRelations = chosen.some(t => !selection[t.id])
  if (partialRelations) {
    const unmet = relations.required.filter(edge => !documented(mix[edge.right]) && !selection[edge.left])
    for (const edge of [...relations.edges, ...unmet]) {
      if (!weights(mix[edge.left])[edge.a] || selection[edge.left] && selection[edge.right]) continue
      const matches = edge.b ? weights(mix[edge.right])[edge.b] : Object.keys(weights(mix[edge.right])).length
      if (!matches && !unmet.includes(edge)) continue
      const key = edge.resource || [edge.left, edge.right].sort().join('|')
      const groups = potential[edge.kind]
      groups.set(key, [...(groups.get(key) ?? []), edge])
    }
  }
  return { result, selection, interpolated, exclusions, potential, uncertain, unavailable, partialRelations }
}
