import { useEffect, useRef, useState } from 'react'
import { AmountHelp, BalanceRange, BudgetDetail, UnitSelector, useUnit } from './Amounts'
import { calculate, kindNames } from './engine'
import { data, Draft, Heading, Modal, PoleMark, themeById, themesIn } from './shared'
import type { Edge, Kind, Preset, Relations, Selection, Theme } from './types'
import './programme.css'

type Props = {
  relations: Relations
  selection: Selection
  setSelection: (value: Selection) => void
  previewId?: string
  onPreviewClose?: () => void
  themeId?: string
}

type Panel = 'budget' | 'calcul' | Kind
const selectedOption = (theme: Theme, selection: Selection) =>
  theme.options.find(option => option.id === selection[theme.id])

function focusChoice(id: string) {
  const field = document.getElementById('select-' + id)
  field?.scrollIntoView({ block: 'center' })
  field?.focus({ preventScroll: true })
}

function Preview({ preset, selection, cancel, apply }: {
  preset: Preset
  selection: Selection
  cancel: () => void
  apply: () => void
}) {
  const existing = data.themes.filter(theme => selectedOption(theme, selection))
  const changed = existing.filter(t => selection[t.id] !== preset.selection[t.id])
  const coverage = data.themes.filter(theme => selectedOption(theme, preset.selection)).length
  return <Modal title="Aperçu du scénario" close={cancel}>
    <h3>{preset.name}</h3>
    <p>Ce scénario couvre {coverage} thèmes sur {data.themes.length}.</p>
    {existing.length > 0 && <>
      <p>{changed.length ? 'Choix qui seront remplacés ou retirés' : 'Tous vos choix actuels seront conservés.'}</p>
      <ul className="programme-preview">{changed.map(t => <li key={t.id}>
        <strong>{t.title}</strong>
        <div>{selectedOption(t, selection)?.name} → {selectedOption(t, preset.selection)?.name ?? 'Choix retiré'}</div>
      </li>)}</ul>
    </>}
    <div className="programme-actions">
      <button onClick={cancel}>Annuler</button>
      <button className="primary" onClick={apply}>{existing.length ? 'Remplacer mes choix' : 'Charger ce scénario'}</button>
    </div>
  </Modal>
}

function RelationsList({ groups, selection, kind }: {
  groups: Map<string, Edge[]>
  selection: Selection
  kind: Kind
}) {
  const [query, setQuery] = useState('')
  const visible = Array.from(groups).filter(([, edges]) => edges.some(edge =>
    [edge.origin, edge.detail, edge.resource, themeById[edge.left].title, themeById[edge.right].title]
      .join(' ').toLocaleLowerCase('fr').includes(query.trim().toLocaleLowerCase('fr'))))
  if (!groups.size) return <p>{kind === 'conflit'
    ? 'Aucun conflit détecté parmi les choix et prérequis évalués.'
    : 'Aucun lien de ce type parmi les choix évalués.'}</p>
  return <>
    <p>Les relations sont regroupées par paire de thèmes ou par ressource en concurrence.
      {kind === 'conflit' && ' Un choix requis encore absent compte comme un conflit bloquant.'}</p>
    <div className="programme-actions">
      <label>Filtrer les motifs
        <input type="search" value={query} onChange={event => setQuery(event.target.value)}/>
      </label>
      <button className="plain" onClick={() => setQuery('')}>Réinitialiser</button>
    </div>
    <p role="status">{visible.length ? visible.length + (visible.length === 1 ? ' groupe' : ' groupes') : '0 résultat · Aucun lien pour ces filtres'}</p>
    {visible.map(([key, edges], index) => {
      const ids = [...new Set(edges.flatMap(edge => [edge.left, edge.right]))]
      const title = edges[0].resource || ids.map(id => themeById[id].title).join(' ↔ ')
      return <details key={key} open={index === 0} className="programme-relation">
        <summary>{title}</summary>
        {ids.map(id => <div key={id} className="programme-target">
          <div><strong>{themeById[id].title}</strong> · {selectedOption(themeById[id], selection)?.name ?? 'Choix manquant'}</div>
          <div className="programme-actions">
            <button onClick={() => focusChoice(id)}>Revoir {themeById[id].title}</button>
            <a href={'#theme/' + id}>Lire le dossier de {themeById[id].title}</a>
          </div>
        </div>)}
        {edges.map((edge, i) => <p key={i}>
          <strong>{edge.origin} · {themeById[edge.left].title} → {themeById[edge.right].title}</strong><br/>
          {edge.detail || 'Analyse indisponible'}
        </p>)}
      </details>
    })}
  </>
}

export function Configurator({ relations, selection, setSelection, previewId, onPreviewClose, themeId }: Props) {
  const [undo, setUndo] = useState<{ before: Selection; after: Selection }>()
  const [clearing, setClearing] = useState(false)
  const [showPresets, setShowPresets] = useState(false)
  const [preview, setPreview] = useState<Preset>()
  const [panel, setPanel] = useState<Panel>()
  const trigger = useRef<HTMLElement | null>(null)
  const panelTitle = useRef<HTMLHeadingElement>(null)
  const strip = useRef<HTMLDivElement>(null)
  const focusedTheme = useRef<string | undefined>(undefined)
  const previous = undo?.after === selection ? undo.before : undefined
  const { format, label } = useUnit()
  const canAdjust = data.ready && Array.isArray(relations.corrections)
  const result = calculate(data.themes, selection, canAdjust ? relations : { ...relations, corrections: [] })
  const preset = data.programs.find(p => data.themes.every(t => p.selection[t.id] === selection[t.id]))
  const isolated = result.count === 1
  const net = isolated ? result.raw.solde_net : result.adjusted.solde_net
  const unavailable = !isolated && !canAdjust
  const missingReason = 'Solde ajusté indisponible · Corrections entre thèmes indisponibles.'
  const conflicts = result.alerts.conflit.size
  const empty = !result.count
  const partial = result.pricedCount < data.themes.length
  const balanceLabel = isolated ? 'Effet de cette option' : 'Solde ajusté'
  const firstMissing = data.themes.find(t => !selectedOption(t, selection))
  const requirements = relations.required.filter(edge => selection[edge.left] === edge.a)
  const proposed = data.programs.find(p => p.id === previewId) ?? preview
  const evaluated = relations.edges.length > 0 || relations.required.length > 0
  const reported = !empty && evaluated

  useEffect(() => {
    if (themeId && focusedTheme.current !== themeId) focusChoice(themeId)
    focusedTheme.current = themeId
  }, [themeId])

  useEffect(() => {
    const node = strip.current
    if (!node) return
    const resize = new ResizeObserver(() => {
      node.parentElement?.style.setProperty('--programme-offset', (node.offsetHeight + 20) + 'px')
    })
    resize.observe(node)
    return () => resize.disconnect()
  }, [])

  function toggle(next?: Panel) {
    if (!next || panel === next) {
      setPanel(undefined)
      trigger.current?.focus()
      return
    }
    if (!panelTitle.current?.parentElement?.contains(document.activeElement)) {
      trigger.current = document.activeElement as HTMLElement
    }
    setPanel(next)
    requestAnimationFrame(() => {
      panelTitle.current?.scrollIntoView({ block: 'start' })
      panelTitle.current?.focus({ preventScroll: true })
    })
  }

  function update(next: Selection) {
    setUndo({ before: selection, after: next })
    setSelection(next)
    if (!Object.keys(next).length) setPanel(undefined)
  }

  function closePreview() {
    setPreview(undefined)
    onPreviewClose?.()
  }

  return <section className="programme" data-view="program">
    <Heading kicker="France 2027–2037" description="Vos choix restent en mémoire pendant la navigation. Recharger la page les efface.">Mon programme</Heading>
    <Draft/>
    <div className="programme-start">
      <h2>{empty ? 'Aucun thème choisi' : preset?.name ?? 'Sélection personnalisée'}</h2>
      <div className="programme-actions">
        {empty && <button className="primary" onClick={() => firstMissing && focusChoice(firstMissing.id)}>Commencer librement</button>}
        {data.programs.length ? <button aria-expanded={showPresets} aria-controls="programme-scenarios"
          onClick={() => setShowPresets(!showPresets)}>
          {empty ? 'Partir d’un scénario d’analyse' : 'Changer de scénario'}
        </button> : <span>Scénarios d’analyse indisponibles</span>}
        {previous && <button className="plain" onClick={() => {
          setSelection(previous)
          setUndo(undefined)
          if (!Object.keys(previous).length) setPanel(undefined)
        }}>Annuler la modification</button>}
        {!empty && <button className="plain" onClick={() => setClearing(true)}>Tout effacer</button>}
      </div>
    </div>
    <div id="programme-scenarios" hidden={!showPresets}>
      <div className="programme-scenarios">
        {data.programs.map(p => <button key={p.id} data-preset={p.id} aria-pressed={preset?.id === p.id}
          onClick={() => setPreview(p)}>{p.name}</button>)}
      </div>
    </div>
    <div className="programme-toolbar"><UnitSelector/>
      <span>Effet annuel à cinq ans en euros constants 2026</span>
    </div>
    <div className="programme-strip" ref={strip}>
      <button disabled={!data.themes.length} onClick={() => focusChoice((firstMissing ?? data.themes[0]).id)}>
        <span>Thèmes choisis</span>
        <strong>{result.count} sur {data.themes.length}</strong>
        <small>{firstMissing ? 'À compléter' : 'Revoir mes choix'}</small>
      </button>
      <button disabled={empty} aria-expanded={panel === 'budget'} onClick={() => toggle('budget')}>
        <span>{balanceLabel}{!empty && partial && (isolated ? ' · partiel' : ' partiel')}</span>
        <strong data-balance={empty || unavailable || !Number.isFinite(net.central) ? undefined : net.central}>
          {empty ? 'En attente' : unavailable ? 'Indisponible' : format(net.central, true)}
        </strong>
        {!empty && !unavailable && Number.isFinite(net.central) && <small>{label}</small>}
        {!empty && unavailable && <small>Corrections indisponibles</small>}
        {!empty && !unavailable && Number.isFinite(net.central) && <small>{net.central < 0 ? 'Besoin de financement' : net.central > 0 ? 'Amélioration du solde' : 'Solde nul'}</small>}
        {conflicts > 0 && <small className="programme-warning">Conflit à résoudre</small>}
      </button>
      <button disabled={!reported} data-kind="conflit" aria-expanded={panel === 'conflit'} onClick={() => toggle('conflit')}>
        <span>Conflits bloquants</span>
        <b>{empty ? 'En attente' : evaluated ? conflicts : 'Non évalué'}</b>
        {reported && <small>{conflicts ? 'Revoir les choix' : 'Sur les choix évalués'}</small>}
      </button>
    </div>
    <div role="status" className="programme-live">{empty ? 'Aucun thème choisi' : <>
      {result.count} thèmes choisis. {unavailable ? missingReason : balanceLabel + (partial ? ' partiel ' : ' ') + format(net.central)}.
      {reported ? conflicts + ' conflits bloquants.' : 'Relations non évaluées.'}
    </>}</div>
    {!empty && <p className="meta">
      {!isolated && canAdjust && (result.corrections.length
        ? 'Le calcul tient compte des reclassements comptables et des doubles comptes signalés pour vos choix. '
        : 'Aucune correction ne s’applique à cette combinaison. ')}
      {partial && 'Le montant est partiel car certains thèmes restent à choisir ou à chiffrer. '}
      {canAdjust && <button className="plain" onClick={() => toggle('budget')}>Comprendre le montant</button>}
    </p>}
    {!empty && <div className="programme-actions programme-links">
      <button className="plain more-budget" aria-expanded={panel === 'calcul'} onClick={() => toggle('calcul')}>Voir le calcul et les prérequis · Expert</button>
      {(['tension', 'synergie'] as const).map(kind => <button key={kind} className="plain" data-kind={kind}
        disabled={!reported} aria-expanded={panel === kind} onClick={() => toggle(kind)}>
        {kindNames[kind]} {panel === kind && <b>{result.alerts[kind].size}</b>}
      </button>)}
    </div>}
    {panel && !empty && <section className="programme-panel" onKeyDown={event => {
      if (event.key === 'Escape' && !event.defaultPrevented) toggle()
    }}>
      <h2 tabIndex={-1} ref={panelTitle}>
        {panel === 'budget' ? 'Fourchette du solde des mesures choisies'
          : panel === 'calcul' ? 'Calcul et prérequis' : kindNames[panel]}
      </h2>
      <button className="plain" onClick={() => toggle()}>Fermer ×</button>
      {conflicts > 0 && (panel === 'budget' || panel === 'calcul') && <p className="programme-warning">Conflit à résoudre</p>}
      {partial && <p>Couverture partielle · {result.pricedCount} thèmes chiffrés sur {data.themes.length}.
        {result.pricedCount < result.count && ' Des choix restent sans chiffrage.'}</p>}
      {(panel === 'budget' || panel === 'calcul') && unavailable && <p>{missingReason}</p>}
      {panel === 'budget' ? !unavailable && <>
        <BalanceRange range={net}/>
        <p>Les recettes et les dépenses peuvent varier selon les hypothèses retenues.
          Le solde correspond aux recettes moins les dépenses{!isolated && canAdjust && ', après les éventuelles corrections de périmètre et de double compte'}.</p>
        <AmountHelp value={net.central}/>
        <button className="plain" onClick={() => toggle('calcul')}>Voir le calcul et les prérequis · Expert</button>
      </> : panel === 'calcul' ? <>
        {canAdjust && <BudgetDetail result={result}/>}
        {!canAdjust && isolated && <p>Consultez la fiche de l’option pour connaître son calcul détaillé.</p>}
        <h3>Prérequis des options retenues</h3>
        <p>La présence d’un choix dans le thème demandé laisse ses conditions de mise en œuvre à vérifier.</p>
        {requirements.length ? requirements.map(edge => <details key={edge.origin}>
          <summary>{themeById[edge.left].title} → {themeById[edge.right].title} · {selection[edge.right] ? 'À vérifier' : 'Choix manquant'}</summary>
          <p>{edge.origin} · {edge.detail}</p>
          <div className="programme-actions">
            <a href={'#theme/' + edge.left}>Lire {themeById[edge.left].title}</a>
            <button onClick={() => focusChoice(edge.right)}>Revoir {themeById[edge.right].title}</button>
          </div>
        </details>) : <p>{relations.required.length ? 'Aucun prérequis recensé sur les choix actuels.' : 'Prérequis indisponibles.'}</p>}
        <div className="programme-actions">
          <a href="#methode/calcul">Méthode de calcul</a>
          <a href="#methode/interdependances">Toutes les relations</a>
          {data.ready && data.programs.length > 0 && <a href={'#comparaison/stress-test' + (preset ? '/' + preset.id : '')}>
            {preset ? 'Simulation publiée du scénario ' + preset.name : 'Simulations des seuls scénarios publiés'}
          </a>}
        </div>
      </> : <RelationsList key={panel} groups={result.alerts[panel]} selection={selection} kind={panel}/>}
    </section>}
    {data.poles.map(pole => <section key={pole} className="programme-group">
      <div className="pole-title"><PoleMark pole={pole}/><h2>{pole}</h2></div>
      {themesIn(pole).map(t => {
        const chosen = selectedOption(t, selection)
        return <div key={t.id} id={'choix-' + t.id} className="choice-row">
          <label htmlFor={'select-' + t.id}><span className="folio">{t.id.slice(0, 2)}</span>{t.title}</label>
          <select id={'select-' + t.id} aria-describedby={chosen && 'option-' + t.id}
            title={chosen?.name} value={chosen?.id ?? ''} onChange={event => {
            const next = { ...selection }
            if (event.target.value) next[t.id] = event.target.value
            else delete next[t.id]
            update(next)
          }}>
            <option value="">{chosen ? 'Retirer ce choix' : 'Choisir une option'}</option>
            {t.options.map(o => <option key={o.id} value={o.id}>{o.name}</option>)}
          </select>
          <a href={'#theme/' + t.id} aria-label={'Comprendre les options de ' + t.title}>Comprendre les options</a>
          {chosen && <div id={'option-' + t.id} className="choice-desc"><strong>{chosen.name}</strong> · {chosen.axis}</div>}
        </div>
      })}
    </section>)}
    {proposed && <Preview preset={proposed} selection={selection} cancel={closePreview} apply={() => {
      update(proposed.selection)
      closePreview()
      setShowPresets(false)
      setPanel(undefined)
      requestAnimationFrame(() => strip.current?.querySelector('button')?.focus())
    }}/>}
    {clearing && <Modal title="Effacer tous mes choix ?" close={() => setClearing(false)}>
      <p>Votre programme reviendra à une sélection vide.</p>
      <div className="programme-actions">
        <button onClick={() => setClearing(false)}>Annuler</button>
        <button className="primary" onClick={() => {
          update({})
          setClearing(false)
          requestAnimationFrame(() => strip.current?.querySelector('button')?.focus())
        }}>Confirmer la suppression</button>
      </div>
    </Modal>}
  </section>
}
