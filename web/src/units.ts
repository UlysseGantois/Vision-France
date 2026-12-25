import type { References } from './types.ts'

export const labels = {
  native: 'Md€/an',
  households: '€/ménage/an',
  budget: '% du budget de l’État',
  gdp: '% du PIB',
}
export type Unit = keyof typeof labels
export type AmountValue = number | undefined | null
export const units = Object.keys(labels) as Unit[]

export function usable(unit: Unit, references?: References) {
  if (unit === 'native') return true
  const ref = references?.[unit]
  return !!ref && Number.isFinite(ref.value) && ref.value > 0 &&
    !!ref.unit && !!ref.source && !!ref.scope && !!ref.year && !!ref.url?.startsWith('https://')
}

export function convert(value: AmountValue, unit: Unit, references?: References) {
  if (value == null || !Number.isFinite(value)) return undefined
  if (unit === 'native' || !usable(unit, references)) return value
  return value * (unit === 'households' ? 1e9 : 100) / references![unit]!.value
}

const signed = (digits: number) => new Intl.NumberFormat('fr-FR', {
  minimumFractionDigits: 2, maximumFractionDigits: digits, signDisplay: 'exceptZero',
})
const precise = signed(9)
const standard = signed(2)

export function formatAmount(value: AmountValue, unit: Unit, references?: References, compact = false) {
  const effective = usable(unit, references) ? unit : 'native'
  const result = convert(value, effective, references)
  if (result === undefined) return 'Non chiffré'
  const tiny = result !== 0 && Math.abs(result) < .01
  const formatter = effective === 'native' || tiny ? precise : standard
  const suffix = compact ? '' : ' ' + labels[effective]
  if (tiny && Math.abs(result) < 1e-9) return (result < 0 ? '−' : '+') + 'moins de 0,01' + suffix
  return formatter.format(result).replace('-', '−') + suffix
}
