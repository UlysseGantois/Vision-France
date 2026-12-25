import { useState, type ReactNode } from 'react'
import { axisTicks, macroYear, resourceAmount, shocks, sourceFor, years } from './macro'
import { num, Reference, variantNames, data } from './shared'
import { Glossary, UnitSelector } from './Amounts'
import { Markdown } from './Markdown'
import type { Comparison, MacroMetric, ResourceBase, ResourceLine, Scenario, Shock } from './types'
import './macro.css'

const metrics = {
  dette_pib_pct: 'Dette publique / PIB',
  deficit_pib_pct: 'Déficit public / PIB',
}
const percent = (value?: number) => value == null ? 'Indisponible' : num(value, 2) + ' %'
const shockLabels = { central: 'Central', plus50: '+50 points de base', plus100: '+100 points de base' }
const priorities = { critique_an1: 'Critique · an 1', structurelle_an2_3: 'Structurelle · ans 2 et 3', accompagnement: 'Accompagnement', unknown: 'Priorité non précisée' }

function Trajectory({ program, metric, shock, year, selectYear }: {
  program: Scenario; metric: MacroMetric; shock: Shock; year: number; selectYear: (year: number) => void
}) {
  const ticks = axisTicks([program], metric)
  const points = years.map(n => macroYear(program, shock, n)?.[metric])
  if (!ticks.length || !points.some(Number.isFinite)) return <p className="notice" role="status">Série indisponible pour cette hypothèse.</p>
  const left = 53, right = 376, top = 14, bottom = 180
  const x = (n: number) => left + (n - years[0]) * (right - left) / (years.length - 1)
  const y = (value: number) => bottom - (value - ticks[0]) / (ticks[ticks.length - 1] - ticks[0]) * (bottom - top)
  const path = points.map((value, i) => value == null ? '' :
    (i > 0 && points[i - 1] != null ? 'L' : 'M') + x(years[i]) + ',' + y(value)).join(' ')
  const label = metrics[metric] + ' · ' + program.nom + ' · ' + shockLabels[shock]
  return <div className="macro-trajectory">
    <figure data-metric={metric} className="macro-figure">
      <figcaption>{label} · en % du PIB</figcaption>
      <svg className="macro-chart" viewBox="0 0 400 225" role="img" aria-label={label + ' de 2027 à 2032. Voir le tableau associé.'}>
        {ticks.map(tick => <g key={tick}>
          <line className="macro-grid-line" x1={left} x2={right} y1={y(tick)} y2={y(tick)} />
          <text x={left - 7} y={y(tick)} textAnchor="end" dominantBaseline="middle">{num(tick, 1)}</text>
        </g>)}
        <line x1={x(year)} x2={x(year)} y1={top} y2={bottom} className="macro-year-line"/>
        <path data-line={program.id} fill="none" stroke="var(--accent)" strokeWidth="2.6" d={path} strokeLinejoin="round"/>
        {years.map((n, i) => <g key={n}>
          <text x={x(n)} y={bottom + 30} textAnchor="middle" className={n === year ? 'macro-active-year' : ''}>{n}</text>
          {points[i] != null && <circle cx={x(n)} cy={y(points[i]!)} r={n === year ? 5 : 3}
            className="macro-marker" fill={n === year ? 'var(--accent)' : 'var(--surface)'}/>}
          <rect x={x(n) - 24} y={0} width={48} height={225} fill="transparent" onClick={() => selectYear(n)}/>
        </g>)}
      </svg>
    </figure>
    <div className="macro-data">
      <table>
        <caption>{metrics[metric]} · {program.simulation?.code} · {shockLabels[shock]}</caption>
        <thead><tr><th scope="col">Année</th><th scope="col">En % du PIB</th></tr></thead>
        <tbody>{years.map((n, i) => <tr key={n} aria-current={n === year ? 'true' : undefined}>
          <th scope="row"><button className="plain" aria-pressed={year === n} onClick={() => selectYear(n)}>{n}</button></th>
          <td>{percent(points[i])}</td>
        </tr>)}</tbody>
      </table>
    </div>
  </div>
}

const resourceNames = { recette: 'Recettes', perte: 'Pertes de recettes', economie: 'Économies' }

function ResourceRow({ line, index, sources, base }: {
  line: ResourceLine; index: number; sources: NonNullable<Comparison['sources']>; base?: ResourceBase
}) {
  return <details className="macro-resource" data-nature={line.nature}>
    <summary>{line.cle} · {line.nom} · {resourceAmount(line.net[index])} Md€</summary>
    <dl className="macro-summary">
      <div><dt>Avant réaction à la mesure</dt><dd>{resourceAmount(line.statique[index])}</dd></div>
      <div><dt>Après réaction à la mesure</dt><dd>{resourceAmount(line.net[index])}</dd></div>
      <div><dt>Minimum</dt><dd>{resourceAmount(line.min[index])}</dd></div>
      <div><dt>Maximum</dt><dd>{resourceAmount(line.max[index])}</dd></div>
    </dl>
    {base && <p>Assiette publiée · {base.bornes.join(' / ')} {base.unite}. Profil annuel de 2028 à 2032 · {base.profil.join(' / ')}.</p>}
    <p><b>Calcul</b> · {line.calcul}</p>
    <p><b>Justification</b> · {line.justification}</p>
    <p><b>Condition</b> · {line.condition}</p>
    <ul>{line.sources.map(id => {
      const source = sourceFor(sources, id)
      return <li key={id}>{source
        ? <Reference source={{ source: source.institution + ' (' + source.annee + ')', url: source.url }} />
        : <span>{id} · Référence indisponible</span>}</li>
    })}</ul>
  </details>
}

function Resources({ comparison, program, year }: { comparison: Comparison; program: Scenario; year: number }) {
  const [nature, selectNature] = useState<ResourceLine['nature'] | ''>('')
  const simulation = program.simulation
  const lines = simulation?.ressources?.filter(l => !nature || l.nature === nature)
  const schedule = comparison.schedules?.[program.id]
  const controls = simulation?.controles_p2?.net?.find(row => row.annee === year)
  const index = year - 2028
  if (index < 0) return <p>2027 est l’année de référence. Les barèmes et les assiettes commencent en 2028.</p>
  return <>
    <p>Montants annuels en Md€ constants de 2026. Le rendement net tient compte des réactions à chaque mesure, avant l’effet général de l’activité sur les prélèvements. Les pertes portent un signe négatif.</p>
    {schedule ? <dl className="macro-summary">
      <div><dt><Glossary term="CSG"/> d’activité</dt><dd>{resourceAmount(schedule.activite_points[index])} points</dd></div>
      <div><dt>TVA au taux normal</dt><dd>{resourceAmount(schedule.tva_points[index])} points</dd></div>
      <div><dt>Sous-indexation des pensions de base</dt><dd>{resourceAmount(schedule.sous_indexation_points[index])} points</dd></div>
    </dl> : <p>Barèmes indisponibles.</p>}
    {controls && <details className="macro-liquidation">
      <summary>Trois plafonds de paiement pour P2 en {year}</summary>
      <p><b>D003 · Accise électrique.</b> Baisse limitée à {num(controls.baisse_electrique * 1000, 3)} M€. Le besoin de couverture préalable atteint {num(controls.manque * 1000, 3)} M€, portage réservé compris.</p>
      <p><b>D034 · Reconversions.</b> Le crédit de parcours de {num(controls.parcours * 1000, 2)} M€ permet au plus {num(controls.admissions.relais_haut.places, 0)} admissions hors engagements antérieurs.</p>
      <p><b>D066 · Cotisation foncière des entreprises.</b> Dégrèvement limité à {num(controls.cfe * 1000, 3)} M€ sur le supplément net de TVA lié à l’hébergement.</p>
    </details>}
    {program.simulation?.code === 'P2' && !controls && <p className="notice">Contrôles de paiement P2 indisponibles pour cette année.</p>}
    <label className="field">Nature du levier
      <select value={nature} onChange={event => selectNature(event.target.value as ResourceLine['nature'] | '')}>
        <option value="">Tous les leviers</option>
        {Object.entries(resourceNames).map(([key, name]) => <option key={key} value={key}>{name}</option>)}
      </select>
    </label>
    <p className="meta" role="status">{lines ? lines.length + (lines.length === 1 ? ' mesure affichée' : ' mesures affichées') : 'Ventilation indisponible.'}</p>
    {lines?.map(line => <ResourceRow key={line.cle + '/' + line.nom} line={line} index={index} sources={comparison.sources ?? []}
      base={comparison.bases?.find(base => base.cle === line.cle && base.nom === line.nom)}/>)}
    {lines?.length === 0 && <button onClick={() => selectNature('')}>Effacer le filtre</button>}
  </>
}

function VariantLink({ id }: { id: string }) {
  const theme = data.themes.find(t => t.options.some(o => o.id === id))
  return theme ? <a href={'#theme/' + theme.id + '/' + id}>{variantNames[id]}</a> : <span>{id || 'Option non précisée'}</span>
}

function Conditions({ program }: { program: Scenario }) {
  const [filter, setFilter] = useState('')
  const gates = program.conditions_suspensives?.filter(gate => !filter || (gate.criticite ?? 'unknown') === filter)
  return <section className="macro-section macro-gates">
    <h2>Conditions de mise en œuvre</h2>
    <p>Chaque <Glossary term="Condition suspensive">condition suspensive</Glossary> précise les contrôles à effectuer avant l’exécution.</p>
    <label className="field">Priorité
      <select value={filter} onChange={e => setFilter(e.target.value)}>
        <option value="">Toutes les conditions</option>
        {Object.entries(priorities).map(([value, name]) => <option key={value} value={value}>{name}</option>)}
      </select>
    </label>
    <p role="status" className="meta">{gates ? gates.length + ' conditions affichées · ' + program.nom : 'Conditions indisponibles.'}</p>
    {gates?.length === 0 && <button onClick={() => setFilter('')}>Afficher toutes les conditions</button>}
    {gates?.map(gate => <details className="macro-gate" key={gate.id} data-gate={gate.id}>
      <summary>{gate.id} · {priorities[gate.criticite ?? 'unknown']} · {gate.intitule || gate.condition}</summary>
      <p><b>Condition</b> · {gate.condition}</p>
      <p><b>Motif de la priorité</b> · {gate.motif_priorite || 'Non précisé'}</p>
      <p><b>Avant exécution</b> · {gate.avant_execution}</p>
      <p><b>En cas d’échec</b> · {gate.si_echec}</p>
      <VariantLink id={gate.variante}/> → <VariantLink id={gate.variante_cible}/>
    </details>)}
  </section>
}

type StressProps = {
  comparison: Comparison; scenario?: string; budget: (program: Scenario) => ReactNode
  open: (document: 'book' | 'register' | 'note') => void
}

export function MacroComparison({ comparison, scenario, budget, open }: StressProps) {
  const [lastScenario, remember] = useState(scenario)
  const [selected, select] = useState(scenario)
  if (scenario !== lastScenario) {
    remember(scenario)
    if (scenario) select(scenario)
  }
  const [metric, setMetric] = useState<MacroMetric>('dette_pib_pct')
  const [shock, setShock] = useState<Shock>('central')
  const [year, setYear] = useState(2032)
  const program = comparison.programs.find(p => p.id === selected) ?? comparison.programs[0]
  const account = macroYear(program, shock, year)
  const interest = comparison.schedules?.[program.id]?.interets_inclus_2032
  return <div className="macro-section">
    <h2>Dette et déficit publics</h2>
    <p>Les projections dépendent du financement voté et du coût des emprunts. Le déficit est compté positivement. Les taux s’appliquent aux nouveaux emprunts et aux titres refinancés dès 2028.</p>
    <div className="macro-controls">
      <label className="field">Scénario
        <select value={program.id} onChange={e => select(e.target.value)}>
          {comparison.programs.map(p => <option key={p.id} value={p.id}>{p.simulation?.code} · {p.nom}</option>)}
        </select>
      </label>
      <label className="field">Mesure
        <select value={metric} onChange={e => setMetric(e.target.value as MacroMetric)}>
          {Object.entries(metrics).map(([key, label]) => <option key={key} value={key}>{label}</option>)}
        </select>
      </label>
      <div className="field"><span>Taux <Glossary term="OAT"/></span>
        <select aria-label="Hypothèse de taux OAT" value={shock} onChange={e => setShock(e.target.value as Shock)}>
          {shocks.map(({key}) => <option key={key} value={key}>{shockLabels[key]}</option>)}
        </select>
      </div>
      <label className="field">Année de lecture
        <select value={year} onChange={e => setYear(Number(e.target.value))}>
          {years.map(n => <option key={n} value={n}>{n}</option>)}
        </select>
      </label>
    </div>
    <p className="meta">Un <Glossary term="Point de base">point de base</Glossary> vaut un centième de point de pourcentage.</p>
    <p role="status" className="sr-only">{program.nom} · {metrics[metric]} · {shockLabels[shock]} · {year}</p>
    {program.simulation ? <Trajectory program={program} metric={metric} shock={shock} year={year} selectYear={setYear}/> :
      <p className="notice">Simulation nationale indisponible pour ce scénario.</p>}
    <section className="macro-section">
      <h2>Comptes nationaux · {year}</h2>
      <p className="meta">Montants en Md€ courants pour l’ensemble des administrations publiques.</p>
      {account ? <dl className="macro-summary">
        <div><dt>Recettes</dt><dd>{resourceAmount(account.recettes)}</dd></div>
        <div><dt>Dépenses</dt><dd>{resourceAmount(account.depenses)}</dd></div>
        <div><dt>Dont intérêts</dt><dd>{resourceAmount(account.interets)}</dd></div>
        <div><dt>Besoin brut à long terme</dt><dd>{resourceAmount(account.besoin_brut_long)}</dd></div>
        <div><dt>PIB nominal</dt><dd>{resourceAmount(account.pib_nominal)}</dd></div>
        <div><dt>Taux marginal</dt><dd>{account.taux_marginal_pct == null ? 'Indisponible' : num(account.taux_marginal_pct, 3) + ' %'}</dd></div>
      </dl> : <p>Comptes indisponibles pour cette année.</p>}
      <details><summary>Voir les hypothèses de taux et les intérêts</summary>
        {comparison.oat ? <Markdown text={comparison.oat} prefix="compare-oat"/> : <p>Analyse OAT indisponible.</p>}
      </details>
      <details><summary>Comprendre le passage aux comptes nationaux et à la trésorerie</summary>
        <p>Le <Glossary term="SEC 2010"/> fixe les règles comptables communes.</p>
        {program.passage_sec_tresorerie ? <Markdown text={program.passage_sec_tresorerie} prefix={'accounts-' + program.id}/> : <p>Passage indisponible.</p>}
      </details>
    </section>
    <section className="macro-section">
      <h2>Besoin de financement et ressources · {year}</h2>
      <p>{program.simulation?.arbitrage}</p>
      {account && <dl className="macro-summary">
        <div><dt>Besoin sectoriel (+) ou marge (−)</dt><dd>{resourceAmount(account.besoin_sectoriel)}</dd></div>
        <div><dt>Financement national</dt><dd>{resourceAmount(account.financement)}</dd></div>
        <div><dt>Marge directe (− si le besoin reste à couvrir)</dt><dd>{resourceAmount(account.marge_directe)}</dd></div>
        <div><dt>Effet de l’activité sur les prélèvements obligatoires</dt><dd>{resourceAmount(account.retour_po)}</dd></div>
      </dl>}
      <p className="meta">Ces flux annuels sont en Md€ constants de 2026. La simulation adapte le calendrier et le périmètre des mesures. Elle retire les intérêts sectoriels déjà comptés dans la charge nationale. La marge directe retranche le besoin sectoriel du financement national avant les effets de l’activité et les intérêts.</p>
      {year === 2032 && interest != null && interest > 0 && <p>Pour {program.simulation?.code}, les intérêts déjà intégrés aux mesures atteignent {num(interest, 3)} Md€ constants de 2026. La simulation les retire du besoin primaire.</p>}
      <details><summary>Qui finance et à quelles conditions ?</summary>
        {program.financement ? <Markdown text={program.financement} prefix={'finance-' + program.id}/> : <p>Financement indisponible.</p>}
      </details>
      <details><summary>Lire les barèmes, les assiettes et leurs preuves</summary>
        <Resources comparison={comparison} program={program} year={year}/>
      </details>
      <div className="compare-actions">
        {comparison.hasRegister ? <button className="compare-register-link" onClick={() => open('register')}>Registre et preuves</button> : <p>Registre indisponible.</p>}
        {comparison.hasBook && <button className="compare-book-link" onClick={() => open('book')}>Consulter l’ouvrage</button>}
      </div>
    </section>
    <section className="macro-section">
      <h2>Calcul sectoriel à cinq ans</h2>
      <details><summary>Vérifier les dépenses, les recettes et les corrections</summary>
        <UnitSelector/>
        {budget(program)}
      </details>
      {comparison.coherence ? <button className="compare-note-link" onClick={() => open('note')}>Lire la note de cohérence budgétaire</button> : <p>Note de cohérence indisponible.</p>}
    </section>
    <Conditions program={program}/>
    <div className="compare-actions"><a href="#comparaison">Revenir aux choix de société</a>
      <a href="#methode/calcul">Vérifier la méthode de calcul</a></div>
  </div>
}
