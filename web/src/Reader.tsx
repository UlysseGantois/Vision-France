import { useEffect, useRef, useState } from 'react'
import { Badge, BudgetTable, Modal, Reference, ThemeSelect, amount, clean, data, go, num, rate, themesIn } from './shared'
import { budgetOf } from './engine'
import type { Theme, Topic, Variant } from './types'
import { Markdown } from './Markdown'

const tabs = ['Comparateur de variantes', 'Dossier complet', 'Idées reçues & sources']
const shortTabs = ['Variantes', 'Dossier', 'Idées & sources']
function useNarrow() {
  const [narrow, set] = useState(() => matchMedia('(max-width: 720px)').matches)
  useEffect(() => {
    const media = matchMedia('(max-width: 720px)')
    const update = () => set(media.matches)
    media.addEventListener('change', update)
    return () => media.removeEventListener('change', update)
  }, [])
  return narrow
}
const axes: Record<string, string> = {
  rigueur_empirique: 'Rigueur empirique', differenciation_variantes: 'Différenciation des variantes',
  transposabilite_france: 'Transposition en France', integration_avocat_du_diable: 'Traitement des objections',
  credibilite_chiffrage: 'Crédibilité du chiffrage',
}
const confidence: Record<string, string> = { eleve_source_officielle: 'Élevée · source officielle',
  moyen_extrapolation: 'Moyenne · extrapolation', faible_ordre_grandeur: 'Faible · ordre de grandeur' }
const instrument: Record<string, string> = { fiscalite: 'Fiscalité', investissement_public: 'Investissement public',
  reglementation: 'Réglementation', organisation_etat: 'Organisation de l’État',
  diplomatie_ue: 'Diplomatie et UE', incitation_marche: 'Incitation de marché' }

function Options({ topic, choose, chosen }: { topic: Topic; choose: (vid: string) => void; chosen?: string }) {
  const [selected, select] = useState(() => Math.max(0, topic.variants.findIndex(o => o.id === chosen)))
  const narrow = useNarrow()
  const variants = topic.variants
  const v = variants[selected]
  const b = v.impact_budgetaire_annuel_mdeur
  const figures = (key: 'depenses' | 'recettes' | 'solde_net') =>
    (variant: Variant) => amount(budgetOf(variant.impact_budgetaire_annuel_mdeur)[key].central)
  const rows: [string, (v: Variant) => string][] = [
    ['Axe', o => o.axe_strategique], ['Dépenses', figures('depenses')], ['Recettes', figures('recettes')],
    ['Solde net', figures('solde_net')], ['Confiance', o => confidence[o.impact_budgetaire_annuel_mdeur.niveau_confiance]],
  ]
  return <>
    <p className="meta">Md€ constants 2026/an à cinq ans · Central · Un solde positif améliore les finances publiques.</p>
    {narrow ? <div className="mobile-options" role="group" aria-label="Comparaison des variantes">
      {variants.map((o, i) => <button key={o.id} aria-pressed={i === selected} onClick={() => select(i)}>
        <span className="mobile-option-name"><span className="folio">{String.fromCharCode(65 + i)} · </span>{o.nom}</span>
        {rows.slice(1, 4).map(([label, get]) => <span key={label}><small>{label}</small>{get(o)}</span>)}
      </button>)}
    </div> : <div className="table-scroll" tabIndex={0} role="region" aria-label="Matrice de comparaison des variantes">
      <table className="matrix"><thead><tr><th>Critère</th>{variants.map((o, i) =>
        <th key={o.id} className={selected === i ? 'selected' : ''}>
          <button className="plain" aria-pressed={i === selected} onClick={() => select(i)}>
            <span className="folio">{String.fromCharCode(65 + i)} · </span>{o.nom}</button>
        </th>)}</tr></thead><tbody>
        {rows.map(([title, get]) => <tr key={title}><th scope="row">{title}</th>
          {variants.map((o, i) => <td className={selected === i ? 'selected' : ''} key={o.id}>{get(o)}</td>)}</tr>)}
      </tbody></table>
    </div>}
    <div className="option-view">
      <label className="field">Variante détaillée<select value={selected} onChange={e => select(Number(e.target.value))}>
        {variants.map((o, i) => <option value={i} key={o.id}>{String.fromCharCode(65 + i)} · {o.nom}</option>)}
      </select></label>
      <button className="primary" onClick={() => choose(v.id)} disabled={chosen === v.id}>
        {chosen === v.id ? 'Retenue dans mon programme' : 'Retenir cette variante'}</button>
    </div>
    <div className="detail" key={v.id}>
      <h2>{v.nom}</h2>
      {narrow && <><p className="meta">{v.axe_strategique}</p><p>Confiance · {confidence[b.niveau_confiance]}</p></>}
      <p>{v.vision_directrice}</p>
      <details><summary>Mécanismes concrets ({v.mecanismes_concrets.length})</summary>
        {v.mecanismes_concrets.map(m => <section key={m.nom}><div className="kicker">{instrument[m.instrument] || clean(m.instrument)}</div>
          <h3>{m.nom}</h3><p>{m.description}</p></section>)}</details>
      <details><summary>Chiffrage et hypothèses comptables</summary>
        <BudgetTable value={budgetOf(b)}/><p className="meta">Bornes croisées hors corrélations · {clean(b.type_depense)} · {clean(b.horizon_effet)}</p>
        <p>{b.hypothese_chiffrage}</p></details>
      <details><summary>Arbitrages et perdants</summary><ul>{v.arbitrages_et_perdants.map(item => <li key={item}>{item}</li>)}</ul></details>
      <details><summary>Comparaisons internationales</summary>{v.benchmarks_references.map((x, i) => <section key={i}>
        <h3>{x.pays} · {x.politique}</h3><p>{x.resultat_observe}</p>
        <p><b>Transposition en France.</b> {x.condition_transposition_france}</p><Reference source={x}/></section>)}</details>
    </div>
  </>
}

const statuses: Record<string, string> = {
  '2xx': 'Accessible', '3xx': 'Redirection', acces_bloque: 'Accès bloqué', introuvable: 'Introuvable',
  erreur_http: 'Erreur HTTP', reseau_interdit: 'Réseau restreint', non_controle: 'Non contrôlé',
  dns: 'Erreur DNS', timeout: 'Délai dépassé', tls: 'Erreur TLS', connexion: 'Erreur de connexion', url_invalide: 'URL invalide',
}
function Sources({ topic, theme }: { topic: Topic; theme: Theme }) {
  const [filter, change] = useState('')
  const references = [...topic.diagnostic.chiffres_cles, ...topic.variants.flatMap(v => v.benchmarks_references)]
  const names = new Map(references.map(x => [x.url, x.source + ('annee' in x ? ' · ' + x.annee : '')]))
  const links = Object.entries(topic.sources)
  return <div className="detail">
    <h2>Idées reçues passées au crible</h2>
    {topic.diagnostic.idees_recues_debunkees.map(idea => <details key={idea.idee_recue}>
      <summary>{idea.idee_recue}</summary><p>{idea.realite_empirique}</p>
      <Markdown prefix="source" text={idea.source}/></details>)}
    <h2>Sources du dossier et du manifeste</h2>
    <p>{theme.audit.sources_uniques} ressources distinctes · Taux de liens vérifiés · {rate(theme.audit.http)}.</p>
    <label className="field">Statut HTTP<select value={filter} onChange={e => change(e.target.value)}><option value="">Tous les statuts</option>
      {[...new Set(links.map(([, v]) => v.statut))].map(s => <option key={s} value={s}>{statuses[s] ?? s}</option>)}</select></label>
    {links.filter(([, v]) => !filter || v.statut === filter).map(([url, v]) =>
      <div className="link-row" key={url}>
        <a href={url} target="_blank" rel="noreferrer">{names.get(url) || url} ↗</a>
        <span className="meta">{v.http} {statuses[v.statut] ?? v.statut}</span>
      </div>)}
    {references.filter(ref => !ref.url).map((ref, i) => <p key={i}>{ref.source} · URL non fournie</p>)}
  </div>
}

function Dossier({ topic, theme, openAudit }: { topic: Topic; theme: Theme; openAudit: boolean }) {
  const mobile = useNarrow()
  const [panel, setPanel] = useState<'audit' | 'critique' | null>(openAudit ? 'audit' : null)
  const bar = useRef<HTMLDivElement>(null)
  const close = () => {
    bar.current?.querySelectorAll('button')[panel === 'audit' ? 1 : 0]?.focus({ preventScroll: true })
    setPanel(null)
  }
  useEffect(() => {
    const escape = (e: KeyboardEvent) => { if (!mobile && panel && e.key === 'Escape') close() }
    document.addEventListener('keydown', escape)
    return () => document.removeEventListener('keydown', escape)
  }, [panel, mobile])
  const title = panel === 'audit' ? 'Audit qualité' : 'Avocat du diable'
  const content = panel === 'audit' ? <div>
    <Badge value={theme.audit.verdict}/><strong> · {num(theme.audit.moyenne, 1)}/5</strong>
    <h3>Trois défauts majeurs</h3><ol>{topic.defects.map(d => <li key={d}>{d}</li>)}</ol>
    {Object.entries(topic.axes).map(([k, a]) => <section key={k}><h3>{axes[k]} · {a.note}/5</h3><p>{a.justification}</p></section>)}
  </div> : <Markdown text={topic.critique} prefix="critique"/>
  return <>
    <div className="panel-tools" ref={bar}>
      <button aria-pressed={panel === 'critique'} onClick={() => setPanel(panel === 'critique' ? null : 'critique')}>Avocat du diable</button>
      <button aria-pressed={panel === 'audit'} onClick={() => setPanel(panel === 'audit' ? null : 'audit')}>Audit qualité</button>
    </div>
    <div className={panel && !mobile ? 'split' : ''}>
      <Markdown text={topic.dossier} prefix="dossier" toc={!panel || mobile}/>
      {panel && mobile && <Modal title={title} close={close}><div className="critique-content">{content}</div></Modal>}
      {panel && !mobile && <aside className="critique" aria-label="Critique et audit">
        <div className="drawer-title"><h2>{title}</h2>
          <button className="plain" onClick={close}>Fermer ×</button></div>
        {content}
      </aside>}
    </div>
  </>
}

export function Reader({ theme, topic, chosen, choose }: { theme: Theme; topic: Topic; chosen?: string; choose: (vid: string) => void }) {
  const [tab, select] = useState(0)
  const [audit, openAudit] = useState(0)
  const [all, expand] = useState(false)
  const mobile = useNarrow()
  const visible = mobile ? 1 : 3
  const facts = topic.diagnostic.chiffres_cles
  const active = (i: number) => { openAudit(0); select(i) }
  const cards = (start: number, end?: number) => <div className="fact-grid">
    {facts.slice(start, end).map((fact, i) =>
      <div key={i}><div className="meta">{fact.indicateur} · {fact.annee}</div>
        <strong className={fact.valeur.length > 50 ? 'long-fact' : ''}>{fact.valeur}</strong>
        <small><Reference source={fact}/></small></div>)}
  </div>
  return <div data-view="reader" className={'reader ' + (tab === 1 ? 'wide-reader' : '')}>
    <nav className="reader-nav" aria-label="Dossiers par pôle">
      {data.poles.map(p => <div key={p}><h3>{p}</h3>{themesIn(p).map(t =>
        <a key={t.id} href={'#theme/' + t.id} aria-current={theme.id === t.id ? 'page' : undefined}>
          <span>{t.id.slice(0, 2)}</span>{t.title}</a>)}</div>)}
    </nav>
    <div className="reader-main">
      <div className="reader-select"><ThemeSelect value={theme.id} onChange={id => go('theme/' + id)}/></div>
      <div className="kicker">{theme.pole} · Dossier {theme.id.slice(0, 2)}</div>
      <div className="reader-heading"><h1>{theme.title}</h1>
        <button className="plain audit-button" onClick={() => { openAudit(n => n + 1); select(1) }}>
          <Badge value={theme.audit.verdict}/>{num(theme.audit.moyenne, 1)}/5 ↗</button></div>
      {cards(0, visible)}
      <details className="diagnostic" onToggle={e => expand(e.currentTarget.open)}>
        <summary>{all ? 'Réduire le diagnostic' : 'Diagnostic et ' + (facts.length - visible) + ' autres indicateurs'}</summary>
        <p>{topic.diagnostic.constat_synthetique}</p>
        {all && cards(visible)}
      </details>
      <div role="tablist" aria-label="Lecture" className="tabs">
        {tabs.map((t, i) => <button key={t} id={'tab' + i} role="tab" aria-selected={tab === i} aria-controls="reading-panel"
          tabIndex={tab === i ? 0 : -1} onClick={() => active(i)} onKeyDown={e => {
            if (!['ArrowLeft', 'ArrowRight'].includes(e.key)) return
            e.preventDefault()
            const next = (i + (e.key === 'ArrowLeft' ? 2 : 1)) % 3
            active(next); document.getElementById('tab' + next)?.focus()
          }}>{mobile ? shortTabs[i] : t}</button>)}
      </div>
      <section id="reading-panel" role="tabpanel" aria-labelledby={'tab' + tab}>
        {tab === 0 && <Options topic={topic} choose={choose} chosen={chosen}/>}
        {tab === 1 && <Dossier key={audit} theme={theme} topic={topic} openAudit={audit > 0}/>}
        {tab === 2 && <Sources topic={topic} theme={theme}/>}
      </section>
    </div>
  </div>
}
