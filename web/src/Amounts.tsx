import { createContext, useContext, useId, useRef, useState, type ReactNode } from 'react'
import { budgetOf, calculate, expenseNames, flowNames, levels, correctionBudget } from './engine'
import { formatAmount, labels, units, usable, type AmountValue, type Unit } from './units'
import type { Allocation, Budget, Option, Range, References } from './types'
import './amounts.css'
import { data, variantNames } from './shared'

type Settings = { unit: Unit; select: (unit: Unit) => void; references?: References }
const UnitContext = createContext<Settings>({ unit: 'native', select: () => {} })

export function UnitProvider({ references, children }: { references?: References; children: ReactNode }) {
  const [selected, select] = useState<Unit>('native')
  const unit = usable(selected, references) ? selected : 'native'
  return <UnitContext.Provider value={{ unit, select, references }}>{children}</UnitContext.Provider>
}

export function useUnit() {
  const settings = useContext(UnitContext)
  const { unit, references } = settings
  const format = (value: AmountValue, compact = false) => formatAmount(value, unit, references, compact)
  return { ...settings, label: labels[unit], format }
}

export function UnitSelector() {
  const { unit, select, references } = useUnit()
  const invalid = units.filter(key => !usable(key, references))
  return <div className="annual-unit">
    <label>Unité des montants annuels
      <select aria-label="Unité des montants annuels" value={unit} onChange={event => select(event.target.value as Unit)}>
        {units.map(key => <option key={key} value={key} disabled={invalid.includes(key)}>
          {labels[key]}{invalid.includes(key) && ' · indisponible'}
        </option>)}
      </select>
    </label>
    {invalid.length > 0 && <small role="status">{invalid.map(key => labels[key]).join(', ')} indisponible.
      Référence absente ou invalide. Les Md€/an restent disponibles.</small>}
  </div>
}

type ValueProps = { value: AmountValue; compact?: boolean }
export function Amount({ value, compact }: ValueProps) {
  const { format } = useUnit()
  return <span className="annual-value">{format(value, compact)}</span>
}

export function Balance({ value, compact }: ValueProps) {
  return <span className="annual-balance"><Amount value={value} compact={compact}/>
    {value != null && Number.isFinite(value) && <span> {value < 0 ? 'besoin de financement'
      : value > 0 ? 'amélioration du solde' : 'solde inchangé'}</span>}
  </span>
}

export function AmountHelp({ value }: ValueProps) {
  const { unit, references, format } = useUnit()
  const ref = unit === 'native' ? undefined : references?.[unit]
  const original = formatAmount(value, 'native')
  return <details className="annual-help" onKeyDown={closeHelp}>
    <summary>Comment est calculé cet équivalent ?</summary>
    <p>Le montant de départ est <strong>{original}</strong> à cinq ans en euros constants 2026.
      Le solde correspond aux recettes supplémentaires moins les dépenses supplémentaires.</p>
    {ref && <>
      <p>Pour un montant x en Md€/an, le calcul donne x {unit === 'households' ? '× 1 000 000 000' : '× 100'} ÷ {ref.value.toLocaleString('fr-FR')}
        {' '}soit <strong>{format(value)}</strong>.</p>
      <p>{ref.scope} · {ref.value.toLocaleString('fr-FR')} {ref.unit} ({ref.year}).
        {' '}<a href={ref.url} target="_blank" rel="noreferrer">{ref.source}</a>. {ref.limit}
        {' '}Référence vérifiée le {ref.verified.split('-').reverse().join('/')}.</p>
    </>}
    {unit === 'native' && <p>Un milliard d’euros représente 1 000 millions d’euros. Le sélecteur permet de rapporter ce montant aux ménages, au budget général ou au PIB.</p>}
  </details>
}

export function BalanceRange({ range }: { range?: Partial<Range> }) {
  const { min, central, max } = range ?? {}
  if (min == null || max == null || !Number.isFinite(min) || !Number.isFinite(max) || max < min)
    return <div className="annual-range">Central <Amount value={central}/> · Fourchette indisponible</div>
  if (min === max) return <div className="annual-range">Valeur unique <Amount value={min}/></div>
  const position = central != null && Number.isFinite(central) && central >= min && central <= max
    ? 100 * (central - min) / (max - min) : undefined
  return <div className="annual-range">
    <div className="annual-scale" aria-hidden="true">
      {position != null && <span style={{ left: position + '%' }}/>}
    </div>
    <div className="annual-bounds">
      <span>Prudente <Amount value={min}/></span>
      <span>Central <Amount value={central}/></span>
      <span>Optimiste <Amount value={max}/></span>
    </div>
  </div>
}

function closeHelp(event: React.KeyboardEvent<HTMLDetailsElement>) {
  if (event.key !== 'Escape' || !event.currentTarget.open) return
  event.preventDefault()
  event.stopPropagation()
  event.currentTarget.open = false
  event.currentTarget.querySelector('summary')?.focus({ preventScroll: true })
}

function Flows({ budget, title, change = false }: { budget: Budget; title: string; change?: boolean }) {
  const { label, format, unit } = useUnit()
  const columns = change ? ['Variation de la borne basse', 'Variation du central', 'Variation de la borne haute']
    : ['Minimum', 'Central', 'Maximum']
  return <div className="annual-table" tabIndex={0} role="region" aria-label={title}>
    <table>
      <caption>{title} · {label}</caption>
      <thead><tr><th scope="col">Flux</th>{columns.map(col => <th key={col} scope="col">{col}</th>)}</tr></thead>
      <tbody>{(Object.keys(flowNames) as (keyof Budget)[]).map(flow =>
        <tr key={flow}><th scope="row">{flowNames[flow]}</th>
          {levels.map(level => <td key={level}>{format(budget[flow][level], true)}
            {unit !== 'native' && <small>{formatAmount(budget[flow][level], 'native')}</small>}
          </td>)}
        </tr>)}</tbody>
    </table>
  </div>
}

function Spending({ values }: { values?: Record<string, number> }) {
  if (!values) return <p>Ventilation indisponible.</p>
  return <dl className="annual-split">{Object.entries(values).map(([key, value]) =>
    <div data-allocation={key} key={key}><dt>{expenseNames[key] ?? key}</dt><dd><Amount value={value}/></dd></div>)}
  </dl>
}

type DetailProps = { result: ReturnType<typeof calculate>; option?: never; allocation?: never; onlyRaw?: boolean }
  | { option: Option; allocation?: Allocation; result?: never; onlyRaw?: never }

export function BudgetDetail({ result, option, allocation, onlyRaw }: DetailProps) {
  const budget = result ? result.adjusted : budgetOf(option.budget)
  const selected = result && data.themes.flatMap(theme => theme.options
    .filter(v => result.ids.has(v.id)).map(v => ({ option: v, theme })))
  return <div className="annual-detail">
    <p>Montants annuels supplémentaires à cinq ans, en euros constants 2026.
      Le calcul soustrait les dépenses maximales aux recettes minimales pour la borne prudente,
      et les dépenses minimales aux recettes maximales pour la borne optimiste.
      Les corrélations entre mesures sont ignorées. Aucune probabilité n’est associée à ces bornes.</p>
    {result && <>
      {result.pricedCount < result.count && <p>Chiffrage partiel. {result.pricedCount} choix chiffrés sur {result.count}.</p>}
      <Flows budget={result.raw} title="Avant corrections"/>
      <p>Ventilation des dépenses centrales avant corrections</p>
      <Spending values={result.rawSpending}/>
      <h4>Corrections {onlyRaw ? 'établies sur les options entières' : 'applicables'} ({result.corrections.length})</h4>
      {result.corrections.map(c => <details key={c.id} onKeyDown={closeHelp}>
        <summary>{c.id} · {c.motif.replaceAll('_', ' ')}</summary>
        <p>Variantes requises · {c.variantes_requises.map(id => variantNames[id] ?? id).join(', ')}</p>
        <Flows budget={correctionBudget(c)} title={'Variation · ' + c.id} change/>
        <p>Variation des dépenses centrales par nature</p>
        <Spending values={result.correctionSpending?.[c.id]}/>
        <p>{autoGlossary(c.justification)}</p>
      </details>)}
    </>}
    {!onlyRaw && <>
      <Flows budget={budget} title={result ? 'Après corrections' : 'Effet de cette option'}/>
      <p>Ventilation des dépenses centrales</p>
      <Spending values={result ? result.adjustedSpending : allocation ?? option.allocation ?? undefined}/>
    </>}
    {selected && selected.length > 0 && <details onKeyDown={closeHelp}>
      <summary>Vérifier les hypothèses et les sources des options</summary>
      <p>Chaque lien ouvre le dossier du thème. La rubrique « Vérifier le calcul et les hypothèses » présente la formule publiée.</p>
      <ul>{selected.map(({ theme, option }) => <li key={option.id}>
        <a href={'#theme/' + theme.id + '/' + option.id}>{option.name}</a> · {theme.title}
      </li>)}</ul>
    </details>}
    {!onlyRaw && <AmountHelp value={budget.solde_net.central}/>}
  </div>
}

const definitions = {
  'SEC 2010': 'Ce cadre européen fixe les règles communes pour enregistrer les opérations dans les comptes nationaux. Le moment de l’enregistrement peut différer de celui du paiement.',
  OAT: 'L’État français emprunte notamment en émettant des obligations assimilables du Trésor. Quand les taux montent, renouveler ses emprunts peut coûter plus cher.',
  CSG: 'La contribution sociale généralisée est un prélèvement sur plusieurs catégories de revenus qui participe au financement de la protection sociale.',
  'Condition suspensive': 'La mesure attend qu’une condition soit remplie. Le détail précise ce qui arrive si elle échoue.',
  'Ordre de grandeur': 'Cette estimation indique l’échelle d’un montant. Sa précision dépend des hypothèses affichées.',
  'Point de base': 'Cent points de base valent un point de pourcentage. Une hausse de 50 points de base ajoute donc un demi-point au taux.',
}
type Term = keyof typeof definitions

export function Glossary({ term, children }: { term: Term; children?: ReactNode }) {
  const [expanded, setExpanded] = useState(false)
  const id = useId()
  const trigger = useRef<HTMLButtonElement>(null)
  function close() {
    setExpanded(false)
    trigger.current?.focus({ preventScroll: true })
  }
  return <span className="inline-glossary">
    <button type="button" ref={trigger} aria-label={'Définition de ' + term} aria-expanded={expanded}
      aria-controls={id} onClick={() => expanded ? close() : setExpanded(true)}
      onKeyDown={event => {
        if (expanded && event.key === 'Escape') {
          event.preventDefault()
          event.stopPropagation()
          close()
        }
      }}>{children ?? term}</button>
    <span id={id} hidden={!expanded}>{definitions[term].replace(/\.$/, '')}</span>
  </span>
}

const terms: Record<string, Term> = {
  'sec 2010': 'SEC 2010', oat: 'OAT', csg: 'CSG', 'condition suspensive': 'Condition suspensive',
  'conditions suspensives': 'Condition suspensive', 'ordre de grandeur': 'Ordre de grandeur',
  'ordres de grandeur': 'Ordre de grandeur', 'point de base': 'Point de base', 'points de base': 'Point de base',
}
const matchTerms = /\b(SEC 2010|OAT|CSG|conditions? suspensives?|ordres? de grandeur|points? de base)\b/gi
export function autoGlossary(text: string) {
  return text.split(matchTerms).map((part, i) => i % 2
    ? <Glossary key={i} term={terms[part.toLowerCase()]}>{part}</Glossary> : part)
}
