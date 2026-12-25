import { budgetOf, calculate, kinds, levels } from './engine.ts'
import { describeUncoveredPosition, transferablePartialBudget, weights, wholeSelection, type Mix, type Position } from './political.ts'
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
  const mechByTheme = Object.fromEntries(themes.map(t => [
    t.id,
    Object.fromEntries(t.options.filter(o => o.mechanisms?.length).map(o => [o.id, o.mechanisms!])),
  ]))
  const selection = wholeSelection(mix, mechByTheme)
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
    const tb = link.transfert_budgetaire
    const partialBudget = transferablePartialBudget(choice)
    if (partialBudget) {
      interpolated.set(theme.id, partialBudget)
      for (const id of Object.keys(weights(choice))) components.add(id)
    }
    if (link.mode === 'non_documente' || link.mode === 'hors_spectre') exclusions.set(theme.id, describeUncoveredPosition(choice))
    else if (partialBudget) exclusions.set(theme.id, 'Transfert partiel réconcilié · hors mécanismes non transférés')
    else if (tb?.statut === 'partiel_identifie') exclusions.set(theme.id, 'Transfert partiel sans table externe réconciliée · budget indisponible')
    else if (tb?.statut === 'non_transferable') exclusions.set(theme.id, 'Budget non transférable depuis les variantes du modèle')
    else exclusions.set(theme.id, 'Transfert budgétaire indéterminé · budget indisponible (R1)')
  }

  // Ne pas déclarer un prérequis absent si la position cible existe mais échappe au moteur.
  const required = relations.required.filter(edge => !documented(mix[edge.right]) || selection[edge.right])
  const result = calculate(themes, priced, {
    ...relations, required, corrections: hasCorrections ? relations.corrections : [],
  })
  const { alerts } = calculate(themes, selection, { ...relations, required, corrections: [] })
  result.alerts = alerts
  // Contrat R1 : seule une table externe réconciliée (partiel_identifie) s'ajoute au solde.
  // Aucune pondération des ventilations F/I/T par poids_pct.
  for (const [, estimate] of interpolated) {
    add(result.raw, estimate)
    add(result.adjusted, estimate)
    result.rawSpending = result.adjustedSpending = undefined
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
