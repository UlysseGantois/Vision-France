import { Activity, useState, type ReactNode } from 'react'
import { calculate } from './engine'
import { data, Draft, Heading, Modal, Resource, themeById } from './shared'
import { Balance, BalanceRange, BudgetDetail, UnitSelector, AmountHelp, autoGlossary } from './Amounts'
import { Markdown } from './Markdown'
import { criteria, polarity } from './polarity'
import type { Comparison, Option, Relations, Scenario } from './types'
import { MacroComparison } from './MacroComparison'
import { PoliticalStatus, usePolitics } from './PoliticsContext'
import { Panorama } from './Panorama'
import './compare.css'

const trends = [
  ['fortement_negatif', 'Très négatif'], ['negatif', 'Négatif'], ['neutre', 'Neutre'],
  ['positif', 'Positif'], ['fortement_positif', 'Très positif'], ['incertain', 'Incertain'],
  ['absent', 'Indisponible'],
]
const labels = {
  favorable: 'Favorable', mixed: 'Mitigé ou incertain', unfavorable: 'Défavorable', unknown: 'Non classé',
}

function optionOf(choice: Scenario['choix'][number]) {
  return themeById[choice.theme_id]?.options.find(o => o.id === choice.variante_id)
}

function Profile({ program, criterion }: { program: Scenario; criterion: string }) {
  const values = program.choix.map(choice => {
    const option = optionOf(choice)
    const trend = option?.macro[criterion]
    const key = trends.some(([id]) => id === trend) ? trend : 'absent'
    return { choice, option, key, group: option && key !== 'absent' ? polarity(option, criterion) : 'unknown' }
  })
  const known = values.filter(v => v.key !== 'absent')
  const groups = Object.entries(labels).map(([id, label]) => ({
    id, label, count: known.filter(v => v.group === id).length,
  })).filter(group => group.id !== 'unknown' || group.count)
  return <>
    <div className="compare-bar" aria-hidden="true">
      {groups.filter(g => g.count).map(g => <span className={g.id} key={g.id} style={{ flexGrow: g.count }}/>)}
    </div>
    <dl className="compare-counts">
      {groups.map(g => <div key={g.id}><dt><i aria-hidden="true" className={g.id}/>{g.label}</dt><dd>{g.count}</dd></div>)}
    </dl>
    <p className="meta">{known.length} sur {data.themes.length} renseignées</p>
    <details><summary>Voir les sept catégories</summary>
      <dl className="compare-counts">
        {trends.map(([id, label]) => <div key={id}><dt>{label}</dt>
          <dd>{id === 'absent' ? data.themes.length - known.length : values.filter(v => v.key === id).length}</dd></div>)}
      </dl>
      <p className="meta">Les signes reprennent les fiches. Le sens retenu tient compte du mécanisme décrit.</p>
      {values.map(({ choice, key, option, group }) => <details key={choice.theme_id}>
        <summary>{themeById[choice.theme_id]?.title ?? choice.theme_id}</summary>
        <b>{trends.find(([k]) => k === key)?.[1]} · {labels[group]}</b>
        <p>{option?.macroReasons?.[criterion] || 'Explication indisponible.'}</p>
        <ChoiceLink choice={choice}/>
      </details>)}
    </details>
  </>
}

function ChoiceLink({ choice }: { choice: Scenario['choix'][number] }) {
  return <a href={'#theme/' + choice.theme_id + '/' + choice.variante_id}>Comprendre ce choix
    <span className="sr-only"> · {optionOf(choice)?.name ?? choice.variante_id}</span></a>
}

function Choices({ program }: { program: Scenario }) {
  return <div className="compare-options">
    {program.choix.map(c => <article key={c.theme_id}>
      <span className="meta">{c.theme_id.slice(0, 2)} · {themeById[c.theme_id]?.title}</span>
      <h3>{optionOf(c)?.name ?? c.variante_id}</h3>
      <p>{c.ajustement || 'Ajustement non précisé.'}</p>
      <ChoiceLink choice={c}/>
    </article>)}
  </div>
}

function BudgetAudit({ program }: { program: Scenario }) {
  const selection = Object.fromEntries(program.choix.map(c => [c.theme_id, c.variante_id]))
  return <Resource<Relations> file="relations">{relations => {
    if (!Array.isArray(relations.corrections)) return <p>Solde ajusté indisponible. Les corrections manquent.</p>
    const result = calculate(data.themes, selection, relations)
    return result.count === program.choix.length && result.count > 0
      ? <BudgetDetail result={result}/> : <p>Calcul incomplet. Vérifiez les choix par thème.</p>
  }}</Resource>
}

// Les quatre textes de cette édition utilisent les mêmes phrases de transition.
function society(program: Scenario) {
  const vision = program.vision?.replace(/^Couche 1 — Le choix de société\. /, '') ?? ''
  const [priority, rest] = vision.split(' Les gagnants sont ')
  const [winners, losses] = rest?.split(' Les perdants sont ') ?? []
  const boundary = priority.indexOf('. ')
  return {
    vision: boundary < 0 ? priority : priority.slice(0, boundary + 1),
    choices: boundary < 0 ? '' : priority.slice(boundary + 2),
    winners: winners && 'Les gagnants sont ' + winners,
    losses: losses && 'Les perdants sont ' + losses,
  }
}

function Confidence({ options }: { options: (Option | undefined)[] }) {
  const levels = [...new Set(options.map(o => o?.budget?.niveau_confiance))]
  const names: Record<string, string> = {
    eleve_source_officielle: 'Élevée · source officielle',
    moyen_extrapolation: 'Moyenne · extrapolation',
    faible_ordre_grandeur: 'Faible · ordre de grandeur',
  }
  const count = (level: string | undefined) => options.filter(o => o?.budget?.niveau_confiance === level).length
  const [common, ...exceptions] = levels.sort((a, b) => count(b) - count(a))
  return <div className="meta">
    <p>Confiance des estimations sectorielles · {autoGlossary(names[common ?? ''] || 'Non précisée')}</p>
    {exceptions.length > 0 && <details><summary>Voir les exceptions</summary>
      {Array.from(new Set(options)).filter(o => o?.budget?.niveau_confiance !== common).map(o =>
        <p key={o?.id}>{o?.name || 'Option non identifiée'} · {names[o?.budget?.niveau_confiance ?? ''] || 'Confiance non précisée'}</p>)}
    </details>}
  </div>
}

type DocumentName = 'book' | 'register' | 'note'
const titles = { book: 'Les scénarios en intégralité', register: 'Registre de financement', note: 'Note de cohérence budgétaire' }

function Society({ comparison, load, open }: {
  comparison: Comparison; load: (id: string) => void; open: (name: DocumentName) => void
}) {
  const [hidden, setHidden] = useState<string[]>([])
  const [selected, select] = useState<Scenario | null>(null)
  const programs = comparison.programs.filter(p => !hidden.includes(p.id))

  function row(title: string, render: (program: Scenario) => ReactNode) {
    return <section className="comparison-row" key={title}>
      <h3>{title}</h3>
      <div className="comparison-grid" style={{ gridTemplateColumns: 'repeat(' + programs.length + ', minmax(0, 1fr))' }}>
        {programs.map(p => <div className="comparison-cell" key={p.id}>
          <div className="kicker">{p.simulation?.code} · {p.nom}</div>
          {render(p) || 'Non précisé'}
        </div>)}
      </div>
    </section>
  }

  return <>
    <details className="compare-filter">
      <summary>Choisir les scénarios à confronter ({programs.length}/{comparison.programs.length})</summary>
      <fieldset><legend>Scénarios affichés</legend>
        {comparison.programs.map(p => <label key={p.id} className="check">
          <input type="checkbox" checked={!hidden.includes(p.id)} onChange={event => {
            const show = event.target.checked
            setHidden(ids => show ? ids.filter(id => id !== p.id) : [...ids, p.id])
          }}/>
          {p.simulation?.code} · {p.nom}
        </label>)}
      </fieldset>
    </details>
    <div role="status" className="sr-only">{programs.length} scénarios affichés</div>
    {!programs.length ? <p>Aucun scénario sélectionné. <button onClick={() => setHidden([])}>Tout afficher</button></p> : <>
      <h2 className="sr-only">Ce que chaque scénario privilégie et sacrifie</h2>
      <div className="comparison-grid compare-titles" style={{ gridTemplateColumns: 'repeat(' + programs.length + ', minmax(0, 1fr))' }}>
        {programs.map(p => <article key={p.id}>
          <div className="kicker">{p.simulation?.code ?? 'Scénario'}</div>
          <h2>{p.nom}</h2>
          <button className="plain compare-choices" onClick={() => select(p)}>Voir les choix par thème</button>
          <button className="primary compare-load" disabled={!data.programs.some(base => base.id === p.id)}
            onClick={() => load(p.id)}>Essayer ce scénario</button>
        </article>)}
      </div>
      {row('Vision', p => society(p).vision)}
      {row('Choix structurants', p => society(p).choices)}
      {row('Qui y gagne ?', p => society(p).winners)}
      {row('Qui paie ou renonce à quoi ?', p => society(p).losses)}
      {row('Talon d’Achille', p => p.talon_achille)}
      <h2>Financement et incertitude</h2>
      <p>Les simulations vont jusqu’en 2032 et dépendent du financement retenu.</p>
      {row('Qui finance ?', p => p.simulation?.arbitrage || p.financement?.replace(/^Couche 2 — /, '').split('. ')[0])}
      <UnitSelector/>
      <p className="meta">Effet annuel supplémentaire à cinq ans en euros constants 2026. Le solde ajusté intègre les corrections communes.</p>
      {row('Coût net des mesures ? Solde ajusté', p => {
        const range = p.budget?.solde_net
        if (!range) return <p>Non chiffré</p>
        return <>
          {p.choix.length !== data.themes.length && <p className="notice">Périmètre partiel</p>}
          <Balance value={range.central}/>
          <details><summary>Voir la fourchette ajustée</summary>
            <BalanceRange range={range}/>
            <AmountHelp value={range.central}/>
          </details>
        </>
      })}
      <Confidence options={programs.flatMap(p => p.choix.map(optionOf))}/>
      <p>Les bornes combinent des hypothèses extrêmes. Aucune probabilité ne leur est attribuée.</p>
      {row('Incertitude ?', p => {
        const bounds = p.budget?.solde_net
        return <>
          <p>{bounds?.min == null || bounds?.max == null ? 'Fourchette indisponible' :
            bounds.max < 0 ? 'Même dans le cas optimiste, un besoin de financement subsiste.' :
            bounds.min > 0 ? 'Même dans le cas prudent, le solde s’améliore.' :
            bounds.min === bounds.max ? 'Une seule estimation publiée.' :
            bounds.min === 0 || bounds.max === 0 ? 'Une des bornes correspond à l’équilibre.' :
            'Le solde peut passer d’un besoin de financement à une amélioration.'}</p>
          <a href={'#comparaison/stress-test/' + p.id}>Voir l’impact sur la dette et les impôts requis</a>
        </>
      })}
      <h2>Effets attendus par critère</h2>
      <p>Chaque option compte une fois, quelle que soit son ampleur. Les effets peuvent survenir à des dates différentes.
        {' '}<a href="#methode/profil">Comment lire ces tendances ?</a></p>
      {Object.entries(criteria).map(([criterion, title]) => row(title, p => <Profile program={p} criterion={criterion}/>))}
      <h2>Approfondir</h2>
      {row('Calendrier des mesures', p => <details><summary>Voir les étapes</summary>
        {p.calendrier?.length ? p.calendrier.map(step => <p key={step.an}>{step.mesures}</p>) : <p>Calendrier indisponible.</p>}
        <a href={'#comparaison/stress-test/' + p.id}>Consulter la simulation</a>
      </details>)}
      <details className="compare-review"><summary>Lire la critique globale, ses preuves et ses limites</summary>
        {comparison.review?.length ? comparison.review.map((item, index) => <article key={index}>
          <h3>{item.titre}</h3><p>{item.preuve}</p><p><strong>Limite</strong> · {item.limite}</p>
        </article>) : <p>Analyse indisponible.</p>}
      </details>
      <div className="compare-actions">
        {comparison.hasBook ? <button className="compare-book-link" onClick={() => open('book')}>Lire les scénarios en intégralité</button> : <p>Ouvrage indisponible.</p>}
        {comparison.coherence ? <button className="compare-note-link" onClick={() => open('note')}>Lire la note de cohérence budgétaire</button> : <p>Note de cohérence indisponible.</p>}
      </div>
      <a href="#comparaison/stress-test">Stress-test macro 2027–2032</a>
    </>}
    {selected && <Modal title={'Choix par thème · ' + selected.nom} close={() => select(null)}><Choices program={selected}/></Modal>}
  </>
}

export function Compare({ load, section, scenario }: {
  load: (id: string) => void; section?: string; scenario?: string
}) {
  const { data: political } = usePolitics()
  const parties = section === 'partis'
  const [visitedParties, setVisitedParties] = useState(parties)
  if (parties && !visitedParties) setVisitedParties(true)
  const [documentName, open] = useState<DocumentName | null>(null)
  const stress = section === 'stress-test'
  const [visitedStress, setVisitedStress] = useState(stress)
  if (stress && !visitedStress) setVisitedStress(true)
  return <section data-view="compare" className="compare-page">
    <Heading kicker="France 2027–2037">{parties ? 'Programmes des partis' : stress ? 'Stress-test macro 2027–2032' : 'Comparer les visions'}</Heading>
    {!parties && <Draft/>}
    <nav className="comparison-tabs" aria-label="Vues de comparaison" onKeyDown={event => {
      if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return
      event.preventDefault()
      const links = Array.from(event.currentTarget.querySelectorAll('a'))
      const current = links.indexOf(event.target as HTMLAnchorElement)
      links[(current + (event.key === 'ArrowRight' ? 1 : -1) + links.length) % links.length].focus()
    }}>
      <a href="#comparaison" aria-current={!section ? 'page' : undefined}>Choix de société</a>
      <a href="#comparaison/stress-test" aria-current={stress ? 'page' : undefined}>Stress-test macro 2027–2032</a>
      <a href="#comparaison/partis" aria-current={parties ? 'page' : undefined}>Programmes des partis</a>
    </nav>
    {visitedParties && <Activity mode={parties ? 'visible' : 'hidden'}>
      {political ? <Panorama/> : <PoliticalStatus/>}
    </Activity>}
    <Activity mode={parties ? 'hidden' : 'visible'}>
    <Resource<Comparison> file="comparison">{comparison => <>
    {!comparison.programs.length ? <p className="notice">Scénarios indisponibles. La comparaison nécessite la synthèse consolidée.</p> : <>
      <Activity mode={stress ? 'hidden' : 'visible'}><Society comparison={comparison} load={load} open={open}/></Activity>
      {visitedStress && <Activity mode={stress ? 'visible' : 'hidden'}><MacroComparison comparison={comparison} scenario={scenario}
        budget={p => <BudgetAudit program={p}/>} open={open}/></Activity>}
    </>}
    {documentName && <Modal title={titles[documentName]} close={() => open(null)}>
      {documentName === 'note' ? <Markdown text={comparison.coherence} prefix="compare-coherence"/> :
        <Resource<{ markdown: string }> file={documentName}>{piece => <Markdown text={piece.markdown} prefix={'compare-' + documentName}/>}</Resource>}
    </Modal>}
    </>}</Resource>
    </Activity>
  </section>
}
