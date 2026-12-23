import { useState, useSyncExternalStore } from 'react'
import { calculate, flowNames } from './engine'
import { amount, Badge, data, Draft, Heading, Modal, num, rate, Resource, themeById, variantNames } from './shared'
import { Markdown } from './Markdown'
import type { Budget, Comparison, Scenario, Shock } from './types'
import { MacroResources, MacroTrajectories } from './MacroComparison'
import { macroYear, shocks } from './macro'
import './compare.css'

const priorities = { critique_an1: 'Critique · an 1', structurelle_an2_3: 'Structurelle · ans 2 et 3', accompagnement: 'Accompagnement' }

function focusSection(id: string) {
  const section = document.getElementById(id)
  section?.focus({ preventScroll: true })
  section?.scrollIntoView({ block: 'start' })
}

const macroCriteria = {
  croissance_pib: 'Croissance du PIB',
  emploi: 'Emploi',
  inflation: 'Inflation',
  emissions_ges: 'Émissions de GES',
  inegalites: 'Inégalités',
}
const trends = [
  ['fortement_negatif', 'Très négatif'],
  ['negatif', 'Négatif'],
  ['neutre', 'Neutre'],
  ['positif', 'Positif'],
  ['fortement_positif', 'Très positif'],
  ['incertain', 'Incertain'],
  ['absent', 'Indisponible'],
]
const flows = Object.keys(flowNames) as (keyof Budget)[]

function profile(program: Scenario, criterion: string) {
  const values = program.choix.map(choice =>
    themeById[choice.theme_id]?.options.find(o => o.id === choice.variante_id)?.macro[criterion] ?? 'absent'
  )
  return trends.map(([key, label]) => ({
    key, label, count: values.filter(value => value === key).length,
  })).filter(item => item.count > 0)
}

function MacroCell({ program, criterion }: { program: Scenario; criterion: string }) {
  const parts = profile(program, criterion)
  return <>
    <div className="compare-macro-bar" aria-hidden="true">
      {parts.map(p => <span key={p.key} className={'trend-' + p.key}
        style={{ flexGrow: p.count }} />)}
    </div>
    <ul className="compare-macro-counts">
      {parts.map(p => <li key={p.key}><i aria-hidden="true" className={'trend-' + p.key} />{p.label} <b>{p.count}</b></li>)}
      {!parts.length && <li>Indisponible</li>}
    </ul>
  </>
}

function BudgetValue({ value, flow, note }: { value?: Budget; flow: keyof Budget; note?: () => void }) {
  if (!value) return <span>Indisponible</span>
  const range = value[flow]
  return <div className="compare-budget-value">
    {note
      ? <button className="plain compare-budget-note" onClick={note} title="Ouvrir la note de cohérence budgétaire">{amount(range.central)} <span aria-hidden="true">↗</span></button>
      : <strong>{amount(range.central)}</strong>}
    <span className="meta">Min. {amount(range.min)} · Max. {amount(range.max)}</span>
  </div>
}

const mobileQuery = '(max-width: 899px)'
const subscribeMobile = (change: () => void) => {
  const media = window.matchMedia(mobileQuery)
  media.addEventListener('change', change)
  return () => media.removeEventListener('change', change)
}
const mobileSnapshot = () => window.matchMedia(mobileQuery).matches

function Vision({ vision }: { vision: string }) {
  if (!vision) return <>Indisponible</>
  const boundary = vision.indexOf('. ')
  if (boundary < 0) return <>{vision}</>
  return <>{vision.slice(0, boundary + 1)}
    <details className="compare-vision-detail"><summary>Lire la vision complète</summary><p>{vision.slice(boundary + 2)}</p></details>
  </>
}

export function Compare({ comparison, load }: { comparison: Comparison; load: (id: string) => void }) {
  const [hidden, setHidden] = useState<string[]>([])
  const [noteOpen, setNoteOpen] = useState(false)
  const [bookOpen, setBookOpen] = useState(false)
  const [registerOpen, setRegisterOpen] = useState(false)
  const [shock, setShock] = useState<Shock>('central')
  const shockLabel = shocks.find(item => item.key === shock)?.label
  const mobile = useSyncExternalStore(subscribeMobile, mobileSnapshot, () => false)
  const [mobileIndex, setMobileIndex] = useState(0)
  const programs = mobile
    ? comparison.programs.slice(mobileIndex, mobileIndex + 1)
    : comparison.programs.filter(p => !hidden.includes(p.id))
  const rawBudgets = new Map(programs.map(p => {
    const selection = Object.fromEntries(p.choix.map(c => [c.theme_id, c.variante_id]))
    const result = calculate(data.themes, selection, { edges: [], required: [], corrections: [] })
    return [p.id, result.count === p.choix.length && result.count > 0 ? result.raw : undefined]
  }))

  return <section data-view="compare" className="compare-page">
    <Heading kicker="France 2027–2037" description="Quatre méta-programmes confrontés aux mêmes critères de lecture.">Comparaison des scénarios</Heading>
    <Draft />
    <div className="compare-publication">
      <div><span className="meta">Statut de la synthèse</span><strong>{!data.ready ? 'Indisponible' : data.draft ? 'Provisoire' : 'Publiée'}</strong></div>
      <div><span className="meta">Revue globale</span>{comparison.reviewVerdict ? <Badge value={comparison.reviewVerdict}/> : <strong>Non évaluée</strong>}</div>
      <div><span className="meta">Liens HTTP, thèmes et synthèse</span><strong data-http-global>{comparison.httpGlobal ? rate(comparison.httpGlobal) : 'Non mesuré'}</strong>
        {comparison.httpGlobal && <small>{comparison.httpGlobal.accessibles}/{comparison.httpGlobal.total} ressources accessibles · {comparison.httpGlobal.controles} réponses HTTP</small>}
        {comparison.httpSynthesis && <small>Synthèse seule · {rate(comparison.httpSynthesis)} sur {comparison.httpSynthesis.total} ressources</small>}</div>
    </div>
    {!comparison.programs.length ? <p className="notice">Scénarios indisponibles. La comparaison nécessite le fichier des méta-programmes consolidés.</p> : <>
      <nav className="macro-shortcuts" aria-label="Accès directs du comparateur">
        <button className="plain" onClick={() => focusSection('resources-heading')}>Financement et conditions ↓</button>
        <button className="plain" onClick={() => focusSection('sectoral-heading')}>Budgets sectoriels ↓</button>
        {comparison.hasRegister && <button className="plain compare-register-link" onClick={() => setRegisterOpen(true)}>Registre et preuves ↗</button>}
      </nav>
      <MacroTrajectories programs={comparison.programs} shock={shock} setShock={setShock}/>
      <MacroResources comparison={comparison}/>
      <h2 id="sectoral-heading" tabIndex={-1}>Vision et budgets sectoriels à cinq ans</h2>
      <p className="meta">Les montants sectoriels sont issus des variantes et des corrections de cohérence initiales. Les trajectoires nationales et leurs ressources figurent dans les simulations ci-dessus.</p>
      {mobile ? <div className="compare-mobile-picker">
        <label htmlFor="compare-mobile-program">Scénario à lire</label>
        <select id="compare-mobile-program" value={mobileIndex} onChange={event => setMobileIndex(Number(event.target.value))}>
          {comparison.programs.map((p, index) => <option key={p.id} value={index}>{p.nom}</option>)}
        </select>
        <div className="compare-mobile-nav">
          <button className="plain" disabled={mobileIndex === 0} onClick={() => setMobileIndex(i => i - 1)}>‹ Précédent</button>
          <span className="meta" aria-live="polite">{mobileIndex + 1} / {comparison.programs.length}</span>
          <button className="plain" disabled={mobileIndex === comparison.programs.length - 1} onClick={() => setMobileIndex(i => i + 1)}>Suivant ›</button>
        </div>
      </div> : <details className="compare-filter-details">
        <summary>Choisir les scénarios affichés ({programs.length}/{comparison.programs.length})</summary>
        <fieldset className="compare-filter">
        <legend>Scénarios affichés</legend>
        {comparison.programs.map(p => <label key={p.id}>
          <input type="checkbox" checked={!hidden.includes(p.id)}
            onChange={event => {
              const show = event.target.checked
              setHidden(current => show ? current.filter(id => id !== p.id) : [...current, p.id])
            }} />{p.nom}
        </label>)}
      </fieldset></details>}
      {!programs.length ? <p role="status">Aucun scénario sélectionné. <button className="plain" onClick={() => setHidden([])}>Afficher les quatre scénarios</button></p> : <>

        <div className="table-scroll compare-table" role="region" aria-label="Comparaison des scénarios et des budgets" tabIndex={0}>
          <table>
            {mobile && <colgroup><col style={{ width: "32%" }} /><col /></colgroup>}
            <thead><tr>{!mobile && <th scope="col">Scénario</th>}{programs.map(p => <th className="compare-program-heading" scope="col" colSpan={mobile ? 2 : 1} key={p.id}>
              <h2>{p.nom}</h2>
              <div className="compare-summary">
                <span className="meta">Solde sectoriel ajusté</span>
                <strong title={amount(p.budget.solde_net.central) + ' Md€'}>{num(p.budget.solde_net.central)} Md€</strong>
                <span className="meta">par an à cinq ans</span>
                <span className="meta">Dette / PIB 2032 · {shockLabel}</span>
                <strong>{macroYear(p, shock, 2032)?.dette_pib_pct != null ? num(macroYear(p, shock, 2032)!.dette_pib_pct, 2) + ' %' : 'Indisponible'}</strong>
              </div>
              <button className="primary compare-load" disabled={!data.programs.some(program => program.id === p.id)}
                onClick={() => load(p.id)}>Charger le programme</button>
              {!data.programs.some(program => program.id === p.id) && <p className="meta">Préréglage indisponible</p>}
            </th>)}</tr></thead>
            <tbody>
              <tr><th scope="row">Vision directrice</th>{programs.map(p => <td key={p.id} className="compare-vision"><Vision vision={p.vision} /></td>)}</tr>
              <tr className="compare-section-row"><th colSpan={programs.length + 1} scope="colgroup">Budget sectoriel brut · Md€ constants 2026/an, régime de croisière à cinq ans</th></tr>
              {flows.map(flow => <tr key={'raw-' + flow}><th scope="row">{flowNames[flow]}</th>
                {programs.map(p => <td key={p.id}><BudgetValue value={rawBudgets.get(p.id)} flow={flow} note={comparison.coherence ? () => setNoteOpen(true) : undefined} /></td>)}</tr>)}
              <tr className="compare-section-row"><th colSpan={programs.length + 1} scope="colgroup">Budget sectoriel ajusté · Md€ constants 2026/an, régime de croisière à cinq ans</th></tr>
              {flows.map(flow => <tr key={'adjusted-' + flow}><th scope="row">{flowNames[flow]}</th>
                {programs.map(p => <td key={p.id}><BudgetValue value={p.budget} flow={flow} note={comparison.coherence ? () => setNoteOpen(true) : undefined} /></td>)}</tr>)}
              <tr><th scope="row">Corrections appliquées</th>{programs.map(p => <td key={p.id}>
                {p.corrections_appliquees?.join(' · ') || (p.corrections_appliquees ? 'Aucune' : 'Indisponible')}
              </td>)}</tr>
              <tr><th scope="row">Conditions avant engagement</th>{programs.map(p => <td key={p.id}>
                <details><summary>{p.conditions_suspensives.length} conditions suspensives</summary>
                  {p.conditions_suspensives.map(gate => <details key={gate.id}>
                    <summary>{gate.id} · {gate.intitule ?? ((variantNames[gate.variante] ?? gate.variante) + ' → ' + (variantNames[gate.variante_cible] ?? gate.variante_cible))}</summary>
                    {gate.criticite && <p className="meta">{priorities[gate.criticite]}</p>}
                    <p>{gate.condition}</p>
                    <p><b>Avant exécution.</b> {gate.avant_execution}</p>
                    <p><b>En cas d’échec.</b> {gate.si_echec}</p>
                  </details>)}
                </details>
              </td>)}</tr>
              <tr><th scope="row">Financement et passage SEC 2010</th>{programs.map(p => <td key={p.id}>
                <details><summary>Hypothèses de financement</summary>{p.financement ? <Markdown text={p.financement} prefix={p.id + '-financement'} /> : 'Indisponible'}</details>
                <details><summary>Trésorerie et déficit</summary>{p.passage_sec_tresorerie ? <Markdown text={p.passage_sec_tresorerie} prefix={p.id + '-sec'} /> : 'Indisponible'}</details>
              </td>)}</tr>
            </tbody>
          </table>
        </div>
        <p className="meta">Solde = recettes − dépenses. Le brut additionne les variantes sélectionnées et l’ajusté intègre les corrections de cohérence. Les bornes croisées n’intègrent pas les corrélations. Le solde sectoriel ne représente pas à lui seul le déficit public au sens du SEC 2010.</p>
        <button className="primary compare-note-link" disabled={!comparison.coherence}
          onClick={() => setNoteOpen(true)}>Lire la note de cohérence budgétaire ↗</button>
        {comparison.hasBook && <button className="plain compare-book-link" onClick={() => setBookOpen(true)}>
          Lire les méta-programmes en intégralité ↗
        </button>}
        {!comparison.coherence && <p className="meta">Note de cohérence budgétaire indisponible.</p>}

        <details className="compare-review">
          <summary>Réserves du jury sur la cohérence globale</summary>
          {comparison.review?.length ? comparison.review.map((finding, i) => <article key={i}>
            <h3>{finding.titre}</h3>
            <p>{finding.preuve}</p>
            <p><strong>Limite</strong> · {finding.limite}</p>
          </article>) : <p>Revue globale indisponible.</p>}
        </details>

        <h2>Profil macroéconomique</h2>
        <p>Nombre de variantes par tendance qualitative, selon les catégories du corpus. Les tendances sont comptées sans pondération et peuvent recouvrir des temporalités différentes.</p>
        <div className="table-scroll compare-table" tabIndex={0} role="region" aria-label="Profil macroéconomique par scénario">
          <table>{mobile && <colgroup><col style={{ width: "32%" }} /><col /></colgroup>}<thead><tr><th scope="col">Critère</th>{programs.map(p => <th key={p.id} scope="col">{p.nom}</th>)}</tr></thead>
            <tbody>{Object.entries(macroCriteria).map(([key, label]) => <tr key={key}><th scope="row">{label}</th>
              {programs.map(p => <td key={p.id}><MacroCell program={p} criterion={key} /></td>)}</tr>)}</tbody>
          </table>
        </div>

        <h2>Dette publique et calendrier</h2>
        <p>Dette en % du PIB selon les simulations conditionnelles des scénarios après bouclage financier · {shockLabel}. Préparation en 2027, mise en œuvre à partir de 2028.</p>
        <div className="table-scroll compare-table compare-calendar" tabIndex={0} role="region" aria-label="Frise de mise en œuvre et dette publique">
          <table>{mobile && <colgroup><col style={{ width: "32%" }} /><col /></colgroup>}<thead><tr><th scope="col">Horizon</th>{programs.map(p => <th key={p.id} scope="col">{p.nom}</th>)}</tr></thead>
            <tbody>{[1, 2, 3, 4, 5].map(year => <tr key={year}><th scope="row"><strong>An {year}</strong><small>{2027 + year}</small></th>
              {programs.map(p => {
                const step = p.calendrier?.find(c => c.an === year)
                const point = macroYear(p, shock, 2027 + year)
                return <td key={p.id}>
                  <div className="compare-debt">{point?.dette_pib_pct != null ? num(point.dette_pib_pct, 2) + ' %' : 'Indisponible'}</div>
                  <span className="meta">Dette / PIB</span>
                  <p>{step?.mesures.split(' [Estimation ordre de grandeur] Déficit de ')[0] || 'Calendrier indisponible'}</p>
                  {point && <p className="meta">Déficit · {num(point.deficit_pib_pct, 2)} % du PIB</p>}
                </td>
              })}</tr>)}
            </tbody>
          </table>
        </div>

        <h2>Le talon d’Achille</h2>
        <div className="compare-risks" style={{ gridTemplateColumns: 'repeat(' + programs.length + ', minmax(0, 1fr))' }}>
          {programs.map(p => <article key={p.id}><h3>{p.nom}</h3><p>{p.talon_achille || 'Indisponible'}</p></article>)}
        </div>
      </>}
    </>}
    <section className="compare-oat">
      <h2>Charge d’intérêts et risque OAT</h2>
      {comparison.oat ? <Markdown text={comparison.oat} prefix="compare-oat" /> : <p>Analyse OAT indisponible.</p>}
    </section>
    {noteOpen && comparison.coherence && <Modal title="Note de cohérence budgétaire" close={() => setNoteOpen(false)}>
      <Markdown text={comparison.coherence} prefix="compare-coherence" />
    </Modal>}
    {registerOpen && <Modal title="Registre de financement" close={() => setRegisterOpen(false)}>
      <Resource<{ markdown: string }> file="register">{value => <Markdown text={value.markdown} prefix="compare-register"/>}</Resource>
    </Modal>}
    {bookOpen && <Modal title="Les quatre méta-programmes" close={() => setBookOpen(false)}>
      <Resource<{ markdown: string }> file="book">{book => <Markdown text={book.markdown} prefix="compare-book"/>}</Resource>
    </Modal>}
  </section>
}
