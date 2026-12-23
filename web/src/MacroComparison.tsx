import { useRef, useState } from 'react'
import { axisTicks, macroYear, resourceAmount, shocks, sourceFor, years } from './macro'
import { num, Reference } from './shared'
import type { Comparison, MacroMetric, ResourceLine, Scenario, Shock } from './types'
import './macro.css'

const seriesColors = ['var(--accent)', 'var(--green)', 'var(--orange)', 'var(--red)']
const seriesDashes = ['', '8 4', '2 4', '11 4 2 4']
const metrics: { key: MacroMetric; label: string }[] = [
  { key: 'dette_pib_pct', label: 'Dette publique / PIB' },
  { key: 'deficit_pib_pct', label: 'Déficit public / PIB' },
]
const percent = (value?: number) => value == null ? 'Indisponible' : num(value, 2) + ' %'
const code = (p: Scenario) => p.simulation?.code ?? p.nom

function Swatch({ index }: { index: number }) {
  return <svg className="macro-swatch" viewBox="0 0 32 12" aria-hidden="true">
    <line x1="1" x2="31" y1="6" y2="6" strokeWidth="3" stroke={seriesColors[index]} strokeDasharray={seriesDashes[index]}/>
  </svg>
}

function Trajectory({ programs, metric, label, shock, year, selectYear, highlight }: {
  highlight: string | null
  programs: Scenario[]; metric: MacroMetric; label: string; shock: Shock; year: number; selectYear: (year: number) => void
}) {
  const ticks = axisTicks(programs, metric)
  const layers = programs.map((p, index) => ({ p, index }))
    .sort((a, b) => Number(a.p.id === highlight) - Number(b.p.id === highlight))
  const left = 53, right = 376, top = 14, bottom = 180
  const x = (n: number) => left + (n - years[0]) * (right - left) / (years.length - 1)
  const y = (value: number) => bottom - (value - ticks[0]) / (ticks[ticks.length - 1] - ticks[0]) * (bottom - top)
  return <figure className="macro-figure" data-metric={metric}>
    <figcaption><h3>{label}</h3><span className="meta">% du PIB</span></figcaption>
    {!ticks.length ? <p className="notice">Trajectoire indisponible.</p> :
      <svg className="macro-chart" viewBox="0 0 400 225" role="img"
        aria-label={label + ' de 2027 à 2032 · ' + shocks.find(s => s.key === shock)?.label}>
        {ticks.map(tick => <g key={tick}>
          <line className="macro-grid-line" x1={left} x2={right} y1={y(tick)} y2={y(tick)} />
          <text x={left - 7} y={y(tick)} textAnchor="end" dominantBaseline="middle">{num(tick, 1)}</text>
        </g>)}
        <line x1={x(year)} x2={x(year)} y1={top} y2={bottom} className="macro-year-line"/>
        {years.map(n => <text key={n} x={x(n)} y={bottom + 34} textAnchor="middle"
          className={n === year ? 'macro-active-year' : ''}>{n}</text>)}
        {layers.map(({ p, index }) => {
          const points = years.map(n => macroYear(p, shock, n)?.[metric])
          const path = points.map((value, i) => value == null ? '' :
            (i > 0 && points[i - 1] != null ? 'L' : 'M') + x(years[i]) + ',' + y(value)).join(' ')
          const current = macroYear(p, shock, year)?.[metric]
          return <g key={p.id} stroke={seriesColors[index]} opacity={!highlight || p.id === highlight ? 1 : .16}>
            {path && <path data-line={p.id} fill="none" strokeWidth={highlight === p.id ? 3.6 : 2.6} strokeDasharray={seriesDashes[index]} d={path}
              strokeLinecap="round" strokeLinejoin="round" />}
            {current != null && <circle cx={x(year)} cy={y(current)} r="4" className="macro-marker" strokeWidth="2.4"/>}
          </g>
        })}
        {years.map((n, i) => {
          const step = (right - left) / (years.length - 1)
          return <rect key={n} data-hover-year={n} x={i === 0 ? 0 : x(n) - step / 2}
            y={0} width={i === 0 ? x(n) + step / 2 : i === years.length - 1 ? 400 - x(n) + step / 2 : step}
            height={225} fill="transparent" onPointerEnter={event => {
              if (event.pointerType === 'mouse') selectYear(n)
            }} onClick={() => selectYear(n)}/>
        })}
      </svg>}
    <dl className="macro-point-values" aria-label={'Valeurs en ' + year}>
      {programs.map((p, index) => <div key={p.id}>
        <dt><Swatch index={index}/>{code(p)}</dt>
        <dd data-point={p.id}>{percent(macroYear(p, shock, year)?.[metric])}</dd>
      </div>)}
    </dl>
  </figure>
}

function TrajectoryTable({ programs, shock }: { programs: Scenario[]; shock: Shock }) {
  return <details className="macro-data">
    <summary>Consulter toutes les valeurs des courbes</summary>
    {metrics.map(({ key, label }) => <div key={key} className="table-scroll macro-data-scroll" role="region" tabIndex={0} aria-label={label}>
      <table>
        <caption>{label} · {shocks.find(s => s.key === shock)?.label} · %</caption>
        <thead><tr><th scope="col">Année</th>{programs.map(p => <th key={p.id} scope="col" title={p.nom}>{code(p)}</th>)}</tr></thead>
        <tbody>{years.map(year => <tr key={year}><th scope="row">{year}</th>
          {programs.map(p => <td key={p.id}>{percent(macroYear(p, shock, year)?.[key])}</td>)}
        </tr>)}</tbody>
      </table>
    </div>)}
  </details>
}

export function MacroTrajectories({ programs, shock, setShock }: {
  programs: Scenario[]; shock: Shock; setShock: (shock: Shock) => void
}) {
  const [year, setYear] = useState(2032)
  const [highlight, setHighlight] = useState<string | null>(null)
  if (!programs.some(p => p.simulation)) return <section className="macro-section">
    <h2>Trajectoires nationales 2027–2032</h2>
    <p className="notice">Simulation nationale indisponible.</p>
  </section>
  return <section className="macro-section" aria-labelledby="macro-heading">
    <div className="macro-title"><div><h2 id="macro-heading">Trajectoires nationales 2027–2032</h2>
      <p className="meta">Les déficits sont comptés positivement. Les quatre trajectoires dépassent 3 % en 2029 et supposent une négociation européenne.</p></div>
      <label className="field macro-year-select">Année de lecture
        <select value={year} onChange={event => setYear(Number(event.target.value))}>
          {years.map(n => <option key={n} value={n}>{n}</option>)}
        </select>
      </label>
    </div>
    <fieldset className="macro-shocks" aria-label="Choc de taux OAT">
      <legend>Choc de taux OAT</legend>
      {shocks.map(({key, label}) => <label key={key}>
        <input type="radio" name="macro-shock" value={key} checked={shock === key} onChange={() => setShock(key)}/>
        {label}
      </label>)}
    </fieldset>
    <ul className="macro-legend" aria-label="Mettre un scénario en évidence sur les deux courbes">
      {programs.map((p, index) => <li key={p.id}><button type="button" aria-pressed={p.id === highlight}
        onClick={() => setHighlight(current => current === p.id ? null : p.id)}>
        <Swatch index={index}/><span><b>{code(p)}</b> · {p.nom}</span>
      </button></li>)}
    </ul>
    <div className="macro-charts" aria-live="polite">
      {metrics.map(({key, label}) => <Trajectory key={key} programs={programs} metric={key} label={label}
        shock={shock} year={year} selectYear={setYear} highlight={highlight}/>)}
    </div>
    <p className="meta macro-note">Le choc augmente le taux des nouveaux emprunts et du stock refinancé à partir de 2028. L’échelle de chaque graphique reste stable entre les trois hypothèses. Sélectionnez un scénario dans la légende pour suivre son tracé, puis sélectionnez-le de nouveau pour comparer les quatre.</p>
    <TrajectoryTable programs={programs} shock={shock}/>
  </section>
}

const resourceNames = { recette: 'Recettes', perte: 'Pertes de recettes', economie: 'Économies' }

function ResourceRow({ line, index, sources }: { line: ResourceLine; index: number; sources: NonNullable<Comparison['sources']> }) {
  return <article className="macro-resource" data-nature={line.nature}>
    <div className="macro-resource-title"><span className="meta">{line.cle} · {resourceNames[line.nature]}</span><h3>{line.nom}</h3></div>
    <dl className="macro-resource-amounts">
      <div><dt>Statique</dt><dd>{resourceAmount(line.statique[index])}</dd></div>
      <div><dt>Net dynamique</dt><dd>{resourceAmount(line.net[index])}</dd></div>
      <div><dt>Fourchette min. / max.</dt><dd>{resourceAmount(line.min[index])} / {resourceAmount(line.max[index])}</dd></div>
    </dl>
    <details><summary>Assiette, conditions et sources</summary>
      <p><b>Calcul.</b> {line.calcul}</p>
      <p><b>Justification.</b> {line.justification}</p>
      <p><b>Condition.</b> {line.condition}</p>
      <ul>{line.sources.map(id => {
        const source = sourceFor(sources, id)
        return <li key={id}>{source
          ? <Reference source={{ source: source.institution + ' (' + source.annee + ')', url: source.url }} />
          : <span>{id} · Référence indisponible</span>}</li>
      })}</ul>
    </details>
  </article>
}

export function MacroResources({ comparison }: { comparison: Comparison }) {
  const [programIndex, selectProgram] = useState(0)
  const [year, selectYear] = useState(2032)
  const [nature, selectNature] = useState<ResourceLine['nature'] | ''>('')
  const resourcesHeading = useRef<HTMLHeadingElement>(null)
  const gateHeading = useRef<HTMLHeadingElement>(null)
  const program = comparison.programs[programIndex]
  const simulation = program?.simulation
  const lines = simulation?.ressources?.filter(l => !nature || l.nature === nature)
  const schedule = comparison.schedules?.[program?.id]
  const account = program && macroYear(program, 'central', year)
  const controls = simulation?.controles_p2?.net?.find(row => row.annee === year)
  const classified = program?.conditions_suspensives.some(g => g.criticite != null)
  const gates = program?.conditions_suspensives.filter(g => g.criticite === 'critique_an1') ?? []
  return <section className="macro-section macro-resources" aria-labelledby="resources-heading">
    <h2 id="resources-heading" tabIndex={-1}>Financement et conditions de réussite</h2>
    <p>Les montants sont en Md€ constants de 2026 par an. Le rendement net tient compte des réactions à chaque mesure, avant l’effet général de l’activité sur les prélèvements. Les pertes portent un signe négatif.</p>
    <div className="macro-resource-controls">
      <label className="field">Scénario
        <select value={programIndex} onChange={event => selectProgram(Number(event.target.value))}>
          {comparison.programs.map((p, index) => <option key={p.id} value={index}>{p.simulation?.code ? p.simulation.code + ' · ' : ''}{p.nom}</option>)}
        </select>
      </label>
      <label className="field">Année budgétaire
        <select value={year} onChange={event => selectYear(Number(event.target.value))}>
          {years.slice(1).map(n => <option key={n} value={n}>{n}</option>)}
        </select>
      </label>
      <label className="field">Nature du levier
        <select value={nature} onChange={event => selectNature(event.target.value as ResourceLine['nature'] | '')}>
          <option value="">Tous les leviers</option>
          {Object.entries(resourceNames).map(([key, name]) => <option key={key} value={key}>{name}</option>)}
        </select>
      </label>
    </div>
    {simulation?.arbitrage && <p className="macro-arbitrage">{simulation.arbitrage}</p>}
    {schedule && <p className="macro-rates"><strong>Barèmes proposés en {year}, en points</strong>
      <span>CSG d’activité +{num(schedule.activite_points[year - 2028])}</span>
      <span>TVA au taux normal +{num(schedule.tva_points[year - 2028])}</span>
      <span>Revalorisation annuelle des pensions de base −{num(schedule.sous_indexation_points[year - 2028])}</span>
    </p>}
    {account && <dl className="macro-summary" aria-label={'Financement de ' + code(program) + ' en ' + year}>
      <div><dt>Besoin sectoriel</dt><dd>{num(account.besoin_sectoriel, 2)}</dd></div>
      <div><dt>Financement national</dt><dd>{num(account.financement, 2)}</dd></div>
      <div><dt>Marge directe</dt><dd>{resourceAmount(account.marge_directe)}</dd></div>
      <div><dt>Effet de l’activité sur les recettes</dt><dd>{resourceAmount(account.retour_po)}</dd></div>
    </dl>}
    {account && <p className="meta">La marge directe retranche le besoin sectoriel du financement national. Elle précède le retour de l’activité et la charge d’intérêts.</p>}
    {controls && <details className="macro-liquidation">
      <summary>Trois plafonds de paiement pour P2 en {year}</summary>
      <p><b>D003 · Accise électrique.</b> Baisse limitée à {num(controls.baisse_electrique * 1000, 3)} M€. Le besoin de couverture préalable atteint {num(controls.manque * 1000, 3)} M€, portage réservé compris.</p>
      <p><b>D034 · Reconversions.</b> Le crédit de parcours de {num(controls.parcours * 1000, 2)} M€ permet au plus {num(controls.admissions.relais_haut.places, 0)} admissions à 4 600 € hors engagements antérieurs.</p>
      <p><b>D066 · Cotisation foncière des entreprises.</b> Dégrèvement limité à {num(controls.cfe * 1000, 3)} M€ sur le supplément net de TVA lié à l’hébergement.</p>
    </details>}
    {classified && <button className="plain macro-jump" onClick={() => gateHeading.current?.focus()}>Accéder aux {gates.length} verrous critiques ↓</button>}
    <div className="macro-financing-grid"><div>
      <h3 ref={resourcesHeading} tabIndex={-1}>Assiettes fiscales et économies · {year}</h3>
      <p className="meta" role="status">{lines ? lines.length + (lines.length === 1 ? ' mesure affichée' : ' mesures affichées') : 'Ventilation indisponible.'}</p>
      {lines?.length ? <div className="macro-resource-list">
        {lines.map(line => <ResourceRow key={line.cle + '/' + line.nom} line={line} index={year - 2028} sources={comparison.sources ?? []}/>)}
      </div> : lines && <p>Aucun levier pour ce filtre.</p>}
    </div><div className="macro-critical">
      <h3 ref={gateHeading} tabIndex={-1}>Verrous critiques en An 1 (2028)</h3>
      <button className="plain macro-jump" onClick={() => resourcesHeading.current?.focus()}>Revenir aux assiettes ↑</button>
      {!classified ? <p className="notice">Hiérarchisation des conditions indisponible.</p> :
        <p className="meta" role="status">{gates.length} verrous critiques · {program.nom}</p>}
      {gates.map(gate => <article key={gate.id} className="macro-gate" data-gate={gate.id}>
        <h4>{gate.id}{gate.intitule ? ' · ' + gate.intitule : ''}</h4>
        {gate.motif_priorite && <p>{gate.motif_priorite}</p>}
        <p><b>Repli.</b> {gate.si_echec}</p>
        <details><summary>Condition et contrôle avant engagement</summary>
          <p>{gate.condition}</p><p>{gate.avant_execution}</p>
        </details>
      </article>)}
    </div></div>
  </section>
}
