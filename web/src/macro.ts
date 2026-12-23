import type { MacroMetric, MacroSource, Scenario, Shock } from './types.ts'

export const years = [2027, 2028, 2029, 2030, 2031, 2032]
export const shocks: { key: Shock; label: string }[] = [
  { key: 'central', label: 'Central' },
  { key: 'plus50', label: '+50 bps' },
  { key: 'plus100', label: '+100 bps' },
]

export function macroYear(program: Scenario, shock: Shock, year: number) {
  return program.simulation?.chemins[shock]?.find(point => point.annee === year)
}

// Conserver la même échelle pour tous les chocs d'une même variable.
export function axisTicks(programs: Scenario[], metric: MacroMetric) {
  const values = programs.flatMap(p => shocks.flatMap(({key}) =>
    (p.simulation?.chemins[key] ?? []).map(point => point[metric]))).filter(Number.isFinite)
  if (!values.length) return []
  const low = Math.min(...values)
  const high = Math.max(...values)
  const unit = 10 ** Math.floor(Math.log10(Math.max(high - low, 1) / 4))
  const step = [1, 2, 5, 10].map(n => n * unit)
    .find(n => n >= Math.max(high - low, 1) / 4)!
  const first = Math.floor(low / step) * step
  const last = Math.max(Math.ceil(high / step) * step, first + step)
  return Array.from({ length: Math.round((last - first) / step) + 1 },
    (_, i) => Number((first + step * i).toPrecision(12)))
}

export function sourceFor(sources: MacroSource[], id: string) {
  return sources.find(source => source.institution.split(' — ')[0] === id)
}

export function resourceAmount(value?: number) {
  if (value == null) return 'Indisponible'
  return value.toLocaleString('fr-FR', {
    minimumFractionDigits: 2,
    maximumFractionDigits: Math.abs(value) < .01 ? 9 : 2,
    signDisplay: 'exceptZero',
  })
}
