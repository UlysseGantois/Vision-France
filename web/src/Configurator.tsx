import { useState } from 'react'
import { calculate, expenseNames, kindNames, kinds } from './engine'
import { amount, BudgetTable, clean, data, Draft, Heading, Modal, num, PoleMark, roundedAmount, themeById, ThemeLink, themesIn, variantNames } from './shared'
import type { Kind, Relations, Selection } from './types'

type Props = {
  relations: Relations
  selection: Selection
  setSelection: (value: Selection) => void
}

export function Configurator({ relations, selection, setSelection }: Props) {
  const [dialog, open] = useState<Kind | 'budget' | null>(null)
  const [query, filter] = useState('')
  const result = calculate(data.themes, selection, relations)
  const preset = data.programs.find(p => data.themes.every(t => p.selection[t.id] === selection[t.id]))
  const net = result.adjusted.solde_net
  const breakdown = result.adjustedSpending
    ? { ...result.adjustedSpending, 'Dépenses ajustées': result.adjusted.depenses.central }
    : result.spending
  const subtitle = result.count < data.themes.length ? 'Solde partiel' : data.ready ? 'Solde ajusté' : 'Solde brut'
  const change = (tid: string, value: string) => {
    const next = { ...selection }
    if (value) next[tid] = value
    else delete next[tid]
    setSelection(next)
  }
  return <section data-view="program">
    <Heading kicker="Simulateur budgétaire" description="Partez d’un scénario ou sélectionnez vos variantes thème par thème.">Programme à la carte</Heading>
    <Draft/>
    <div className="presets">
      {data.programs.map((program, i) => <button key={program.id} className="preset" data-preset={program.id}
        aria-pressed={preset?.id === program.id} onClick={() => setSelection(program.selection)}>
        <span className="kicker">Scénario 0{i + 1}</span><b>{program.name}</b></button>)}
    </div>
    <div className="budget-strip">
      <div className="summary-bar">
        <div className="total" aria-live="polite">
          <small>{subtitle} · {result.count}/{data.themes.length} thèmes</small>
          <strong data-balance={net.central}>{num(net.central)} <span>Md€/an</span></strong>
          <small>Min. {num(net.min)} · Max. {num(net.max)}</small>
        </div>
        <div className="breakdown">
          {Object.entries(breakdown).map(([key, value]) => <div key={key}>
            <span>{expenseNames[key] || clean(key)}</span><b>{num(value)}</b>
          </div>)}
        </div>
        <div className="alert-counts">
          {kinds.map(k => <button key={k} className={k} data-kind={k} onClick={() => { filter(''); open(k) }}>
            <b>{result.alerts[k].size}</b> {k === 'conflit' ? 'Conflits' : kindNames[k]}</button>)}
        </div>
        <button className="plain more-budget" onClick={() => open('budget')}>Détail du budget ↗</button>
      </div>
      <div className="budget-foot">Dépenses brutes {num(result.raw.depenses.central)} · Recettes brutes {num(result.raw.recettes.central)} · Md€ constants 2026 à cinq ans · Bornes croisées hors corrélations</div>
    </div>
    <div className="configuration-actions">
      <span>{preset ? preset.name : 'Sélection personnalisée'} · {result.count} choix</span>
      <button className="plain" onClick={() => setSelection({})}>Réinitialiser</button>
    </div>
    {data.poles.map(pole => <section key={pole} className="choices-group">
      <div className="pole-title"><PoleMark pole={pole}/><h2>{pole}</h2></div>
      {themesIn(pole).map(t => {
        const chosen = t.options.find(v => v.id === selection[t.id])
        return <div key={t.id} id={'choix-' + t.id} className="choice-row">
          <label htmlFor={'select-' + t.id}><span className="folio">{t.id.slice(0, 2)}</span>{t.title}</label>
          <select id={'select-' + t.id} value={chosen?.id ?? ''} onChange={e => change(t.id, e.target.value)}>
            <option value="">Aucune variante retenue</option>
            {t.options.map(o => <option key={o.id} value={o.id}>{o.name}</option>)}
          </select>
          {chosen && <div className="choice-value"><b>{amount(chosen.budget.solde_net_central)} Md€</b>
            <small>{expenseNames[chosen.budget.type_depense] || clean(chosen.budget.type_depense)}</small></div>}
          {chosen && <div className="choice-desc">{chosen.axis}</div>}
        </div>
      })}
    </section>)}
    {dialog === 'budget' && <Modal title="Lecture du budget" close={() => open(null)}>
      <p>Md€ constants 2026 par an, à cinq ans. Les bornes croisent recettes minimales et dépenses maximales, puis recettes maximales et dépenses minimales, hors corrélations.</p>
      <h3>Budget brut</h3><BudgetTable value={result.raw}/>
      <h3>Dépenses brutes par type</h3>
      {Object.entries(result.spending).map(([k, v]) => <p key={k} title={amount(v)}>{expenseNames[k] || clean(k)} · {roundedAmount(v)}</p>)}
      <p className="meta">{result.adjustedSpending
        ? 'Chaque variante est ventilée selon les hypothèses de la note budgétaire. Les montants négatifs correspondent à des dépenses évitées.'
        : 'Les variantes mixtes sans ventilation comparable restent dans une catégorie séparée.'}</p>
      {data.ready && <><h3>Corrections actives · {result.corrections.length}</h3>
      {result.corrections.map(c => <details key={c.id}><summary>{c.id} · {clean(c.motif)} · Δ solde {num(c.delta_recettes.central - c.delta_depenses.central)}</summary>
        <p>{c.variantes_requises.map(v => variantNames[v]).join(' + ')}</p>
        <p>Δ dépenses {amount(c.delta_depenses.central)} · Δ recettes {amount(c.delta_recettes.central)}</p>
        <p>{c.justification}</p></details>)}
      <h3>Budget ajusté</h3><BudgetTable value={result.adjusted}/>
      {result.adjustedSpending && <>
        <h3>Dépenses ajustées par type</h3>
        {Object.entries(result.adjustedSpending).map(([k, v]) =>
          <p key={k} data-allocation={v}>{expenseNames[k]} · {amount(v)}</p>)}
      </>}</>}
      {!data.ready && <Draft/>}
      <p>Le solde SEC 2010 et le besoin de trésorerie ont des périmètres différents. Vérifiez les prêts, garanties et opérations financières dans chaque fiche avant toute conclusion sur le déficit.</p>
    </Modal>}
    {dialog && dialog !== 'budget' && <Modal title={kindNames[dialog]} close={() => open(null)}>
      <p>Les alertes sont regroupées par paire de thèmes et par catégorie, ou par ressource en concurrence. Un prérequis sans choix cible bloque le programme. Une condition suspensive reste à vérifier.</p>
      {result.alerts[dialog].size ? <label className="field">Filtrer les motifs<input type="search" value={query} onChange={e => filter(e.target.value)}/></label>
        : <p>Aucun signal de ce type pour votre sélection.</p>}
      {Array.from(result.alerts[dialog]).map(([key, edges]) => {
        const ids = [...new Set(edges.flatMap(e => [e.left, e.right]))]
        const title = edges[0].resource || ids.map(t => themeById[t].title).join(' ↔ ')
        if (!(title + JSON.stringify(edges)).toLowerCase().includes(query.toLowerCase())) return null
        return <details key={key} open={dialog === 'conflit'}><summary>{title}</summary>
          {ids.map(id => <div key={id}><ThemeLink theme={themeById[id]}/> · {variantNames[selection[id]] || 'Choix manquant'}</div>)}
          {(edges[0].resource ? edges.slice(0, 1) : edges).map((e, i) => <p key={i}><b>{e.origin}.</b> {e.detail}</p>)}
          {ids.map(id => <button key={id} className="plain" onClick={() => {
            open(null)
            requestAnimationFrame(() => { const el = document.getElementById('select-' + id); el?.scrollIntoView({ block: 'center' }); el?.focus() })
          }}>Modifier {id.slice(0, 2)} →</button>)}
        </details>
      })}
    </Modal>}
  </section>
}
