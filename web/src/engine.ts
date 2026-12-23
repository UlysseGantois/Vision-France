import type { Budget, Edge, Impact, Kind, Range, Relations, Selection, Theme } from './types.ts'

export const levels = ['min', 'central', 'max'] as const
export const kinds: Kind[] = ['conflit', 'tension', 'synergie']
export const flowNames = { depenses: 'Dépenses', recettes: 'Recettes', solde_net: 'Solde net' }
export const kindNames = { conflit: 'Conflits bloquants', tension: 'Tensions', synergie: 'Synergies' }
export const expenseNames: Record<string, string> = {
  fonctionnement: 'Fonctionnement', investissement_productif: 'Investissement',
  transfert: 'Transferts', mixte: 'Mixte', neutre: 'Neutre',
}

// Le corpus exprime jusqu’à sept décimales de Md€. Arrondir à l’euro après chaque opération.
const rounded = (x: number) => Math.round(x * 1e9) / 1e9
const zero = (): Range => ({ min: 0, central: 0, max: 0 })

function crossed(depenses: Range, recettes: Range): Budget {
  return { depenses, recettes, solde_net: {
    min: rounded(recettes.min - depenses.max),
    central: rounded(recettes.central - depenses.central),
    max: rounded(recettes.max - depenses.min),
  } }
}

export function budgetOf(impact: Impact) {
  const d = zero(), r = zero()
  for (const l of levels) {
    d[l] = impact[`depenses_${l}`]
    r[l] = impact[`recettes_${l}`]
  }
  return crossed(d, r)
}

export function active(edge: Edge, choices: Selection) {
  return choices[edge.left] === edge.a && !!choices[edge.right] && (!edge.b || choices[edge.right] === edge.b)
}

export function calculate(themes: Theme[], choices: Selection, relations: Relations) {
  const d = zero(), r = zero()
  const { allocations } = relations
  const spending: Record<string, number> = { fonctionnement: 0, investissement_productif: 0, transfert: 0 }
  if (!allocations) spending.mixte = 0
  const ids = new Set<string>()
  for (const theme of themes) {
    const option = theme.options.find(o => o.id === choices[theme.id])
    if (!option) continue
    ids.add(option.id)
    const b = option.budget
    for (const l of levels) {
      d[l] = rounded(d[l] + b[`depenses_${l}`])
      r[l] = rounded(r[l] + b[`recettes_${l}`])
    }
    const amounts = allocations ? allocations.variants[option.id] : { [b.type_depense]: b.depenses_central }
    for (const [kind, value] of Object.entries(amounts))
      spending[kind] = rounded((spending[kind] ?? 0) + value)
  }
  const raw = crossed({ ...d }, { ...r })
  const corrections = relations.corrections.filter(c => c.variantes_requises.every(v => ids.has(v)))
  const adjustedSpending = allocations && { ...spending }
  for (const correction of corrections) {
    if (allocations && adjustedSpending) {
      for (const [kind, value] of Object.entries(allocations.corrections[correction.id]))
        adjustedSpending[kind] = rounded(adjustedSpending[kind] + value)
    }
    for (const l of levels) {
      d[l] = rounded(d[l] + correction.delta_depenses[l])
      r[l] = rounded(r[l] + correction.delta_recettes[l])
    }
  }

  const links = relations.edges.filter(e => active(e, choices))
  links.push(...relations.required.filter(e => choices[e.left] === e.a && !choices[e.right]))
  const alerts: Record<Kind, Map<string, Edge[]>> = { conflit: new Map(), tension: new Map(), synergie: new Map() }
  for (const e of links) {
    const key = e.resource || [e.left, e.right].sort().join('|')
    const group = alerts[e.kind].get(key) ?? []
    group.push(e)
    alerts[e.kind].set(key, group)
  }
  return { raw, adjusted: crossed(d, r), corrections, alerts, spending, adjustedSpending, count: ids.size }
}
