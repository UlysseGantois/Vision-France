import { useEffect, useRef, useState } from 'react'
import { AmountHelp, BalanceRange, BudgetDetail, UnitSelector, useUnit } from './Amounts'
import { kindNames } from './engine'
import { data, Draft, Heading, Modal, PoleMark, themeById, themesIn, variantNames } from './shared'
import type { Edge, Kind, Preset, Relations } from './types'
import { PoliticalStatus, usePolitics } from './PoliticsContext'
import { ActorName, ModelBudget } from './Positions'
import { Compass, MixRow, Preview, scenarioName } from './MixViews'
import { documented, evaluateMix } from './mix'
import { visibility, isShown, toggleVisible } from './programState'
import { weights, type Actor, type Position } from './political'
import './programme.css'

type Props = {
  relations: Relations
  previewId?: string
  onPreviewClose?: () => void
  themeId?: string
}

type Panel = 'budget' | 'calcul' | Kind
function focusChoice(id: string) {
  const field = document.getElementById('select-' + id)
  field?.scrollIntoView({ block: 'center' })
  field?.focus({ preventScroll: true })
}

function RelationsList({ groups, kind, potential = false }: {
  groups: Map<string, Edge[]>
  kind: Kind
  potential?: boolean
}) {
  const { mix } = usePolitics()
  function component(id: string, option: string) {
    const parts = weights(mix[id])
    if (!documented(mix[id])) return 'Choix manquant'
    if (!Object.keys(parts).length) return 'Hors spectre'
    return Object.entries(parts).filter(([key]) => !option || key === option)
      .map(([key, weight]) => variantNames[key] + ' · ' + weight + ' %').join(', ')
  }
  const [query, setQuery] = useState('')
  const visible = Array.from(groups).filter(([, edges]) => edges.some(edge =>
    [edge.origin, edge.detail, edge.resource, themeById[edge.left].title, themeById[edge.right].title]
      .join(' ').toLocaleLowerCase('fr').includes(query.trim().toLocaleLowerCase('fr'))))
  if (!groups.size) return <p>{kind === 'conflit'
    ? 'Aucun conflit détecté parmi les choix et prérequis évalués.'
    : 'Aucun lien de ce type parmi les choix évalués.'}</p>
  return <>
    <p>Les relations sont regroupées par paire de thèmes ou par ressource en concurrence.
      {kind === 'conflit' && !potential && ' Un choix requis encore absent compte comme un conflit bloquant.'}</p>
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
          <div><strong>{themeById[id].title}</strong> · {component(id, '')}</div>
          <div className="programme-actions">
            <button onClick={() => focusChoice(id)}>Revoir {themeById[id].title}</button>
            <a href={'#theme/' + id}>Lire le dossier de {themeById[id].title}</a>
          </div>
        </div>)}
        {edges.map((edge, i) => <p key={i}>
          <strong>{edge.origin} · {themeById[edge.left].title} → {themeById[edge.right].title}</strong><br/>
          {potential && <>{component(edge.left, edge.a)} → {component(edge.right, edge.b)}<br/></>}
          {edge.detail || 'Analyse indisponible'}
        </p>)}
      </details>
    })}
  </>
}

export function Configurator({ relations, previewId, onPreviewClose, themeId }: Props) {
  const { mix, origins, undo, update, canUndo, data: politics } = usePolitics()
  const [labels, setLabels] = useState(visibility(false))
  const [actorsOpen, setActorsOpen] = useState(false)
  const [compass, setCompass] = useState(false)
  const [actor, setActor] = useState<Actor>()
  const anyVisible = data.themes.some(t => isShown(labels, t.id))
  const allVisible = data.themes.every(t => isShown(labels, t.id))
  const [clearing, setClearing] = useState(false)
  const [showPresets, setShowPresets] = useState(false)
  const [preview, setPreview] = useState<Preset>()
  const [panel, setPanel] = useState<Panel>()
  const trigger = useRef<HTMLElement | null>(null)
  const panelTitle = useRef<HTMLHeadingElement>(null)
  const strip = useRef<HTMLDivElement>(null)
  const focusedTheme = useRef<string | undefined>(undefined)
  const { format, label } = useUnit()
  const { result, selection, partialRelations, potential, interpolated, unavailable, uncertain, exclusions }
    = evaluateMix(data.themes, mix, relations, data.ready)
  const preset = data.programs.find(p => data.themes.every(t => origins[t.id] === p.id && mix[t.id] === p.selection[t.id]))
  const isolated = result.pricedCount === 1
  const net = isolated ? result.raw.solde_net : result.adjusted.solde_net
  const missingReason = uncertain.length
    ? 'Solde ajusté indisponible · Une correction implique des composantes pondérées. Son montant applicable est inconnu.'
    : 'Solde ajusté indisponible · Corrections entre thèmes indisponibles.'
  const conflicts = result.alerts.conflit.size
  const empty = !Object.keys(mix).length
  const partial = exclusions.size > 0
  const balanceLabel = isolated ? 'Effet de ce choix' : 'Solde ajusté'
  const firstMissing = data.themes.find(t => !documented(mix[t.id]))
  const requirements = relations.required.filter(edge => weights(mix[edge.left])[edge.a])
  const noBudget = !result.pricedCount
  const proposed = data.programs.find(p => p.id === previewId) ?? preview
  const evaluated = relations.edges.length > 0 || relations.required.length > 0
  const reported = !!result.count && evaluated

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

  function closePreview() {
    setActor(undefined)
    setPreview(undefined)
    onPreviewClose?.()
  }

  return <section className="programme" data-view="program">
    <Heading kicker="France 2027–2037" description="Vos choix restent en mémoire pendant la navigation. Recharger la page les efface.">Mon programme</Heading>
    <Draft/>
    <div className="programme-start">
      <h2>{empty ? 'Aucun thème choisi' : preset ? scenarioName(preset) : 'Sélection personnalisée'}</h2>
      <div className="programme-actions">
        {empty && <button className="primary" onClick={() => firstMissing && focusChoice(firstMissing.id)}>Commencer librement</button>}
        {data.programs.length ? <button aria-expanded={showPresets} aria-controls="programme-scenarios"
          onClick={() => setShowPresets(!showPresets)}>
          {empty ? 'Partir d’un scénario d’analyse' : 'Changer de scénario'}
        </button> : <span>Scénarios d’analyse indisponibles</span>}
        {politics ? <button data-actor-bases aria-expanded={actorsOpen} aria-controls="programme-actors"
          onClick={() => setActorsOpen(!actorsOpen)}>Programmes des partis</button> : <PoliticalStatus/>}
        {canUndo && <button className="plain" onClick={() => { undo(); setPanel(undefined) }}>Annuler la modification</button>}
        {!empty && <button className="plain" onClick={() => setClearing(true)}>Tout effacer</button>}
      </div>
    </div>
    <div id="programme-scenarios" hidden={!showPresets}>
      <div className="programme-scenarios">
        {data.programs.map(p => <button key={p.id} data-preset={p.id} aria-pressed={preset?.id === p.id}
          onClick={() => setPreview(p)}>{scenarioName(p)}</button>)}
      </div>
    </div>
    {actorsOpen && politics && <div id="programme-actors">
      <h3>Programmes des partis</h3>
      <div className="programme-scenarios">
        {politics.actors.map(a => <button key={a.id} data-base={a.id} onClick={() => setActor(a)}>
          <ActorName actor={a}/>
        </button>)}
      </div>
    </div>}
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
        <strong data-balance={empty || noBudget || unavailable || !Number.isFinite(net.central) ? undefined : net.central}>
          {empty ? 'En attente' : noBudget ? 'Solde indisponible' : unavailable ? 'Indisponible' : format(net.central, true)}
        </strong>
        {!empty && !noBudget && !unavailable && Number.isFinite(net.central) && <small>{label}</small>}
        {!empty && unavailable && <small>Corrections indisponibles</small>}
        {!empty && !noBudget && !unavailable && Number.isFinite(net.central) && <small>{net.central < 0 ? 'Besoin de financement' : net.central > 0 ? 'Amélioration du solde' : 'Solde nul'}</small>}
        {conflicts > 0 && <small className="programme-warning">Conflit à résoudre</small>}
      </button>
      <button disabled={!reported} data-kind="conflit" aria-expanded={panel === 'conflit'} onClick={() => toggle('conflit')}>
        <span>Conflits bloquants</span>
        <b>{empty ? 'En attente' : !Object.keys(selection).length ? 'Non évalué' : evaluated ? conflicts : 'Non évalué'}</b>
        {reported && potential.conflit.size > 0 && <small>{potential.conflit.size} potentiels</small>}
        {reported && !!Object.keys(selection).length && <small>{conflicts ? 'Revoir les choix' : 'Sur les choix évalués'}</small>}
      </button>
    </div>
    <div role="status" className="programme-live">{empty ? 'Aucun thème choisi' : <>
      {result.count} thèmes choisis. {noBudget ? 'Solde indisponible' : unavailable ? missingReason : balanceLabel + (partial ? ' partiel ' : ' ') + format(net.central)}.
      {reported && Object.keys(selection).length ? conflicts + ' conflits bloquants sur les options entières.' : 'Relations non évaluées.'}
      {reported && potential.conflit.size > 0 && ' Incompatibilités potentielles · ' + potential.conflit.size + '.'}
    </>}</div>
    {!empty && <p className="meta">
      {result.pricedCount} thèmes chiffrés sur {result.count} choisis.{' '}
      {!isolated && !noBudget && !unavailable && (result.corrections.length
        ? 'Le calcul tient compte des reclassements comptables et des doubles comptes signalés pour vos choix. '
        : 'Aucune correction ne s’applique au périmètre chiffré. ')}
      {partial && 'Couverture partielle. '}
      {partialRelations && 'Les relations certaines et les corrections couvrent uniquement les options entières. '}
      {interpolated.size > 0 && 'Transfert budgétaire partiel réconcilié par mécanisme (hors mécanismes non transférés). '}
      <button className="plain" onClick={() => toggle('budget')}>{partial ? 'Voir le montant et les exclusions' : 'Comprendre le montant'}</button>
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
      {partial && <details className="mix-exclusions">
        <summary>Couverture partielle · {result.pricedCount} thèmes chiffrés sur {data.themes.length} · Voir les exclusions</summary>
        <ul>{Array.from(exclusions, ([id, reason]) => <li key={id}>{themeById[id].title} · {reason}</li>)}</ul>
      </details>}
      {partialRelations && <p>Le moteur vérifie les relations certaines et les corrections sur les options entières.
        Les composantes partielles peuvent créer des incompatibilités supplémentaires.</p>}
      {(panel === 'budget' || panel === 'calcul') && (noBudget ? <p>Solde indisponible · Aucun choix chiffrable.</p>
        : unavailable && <p>{missingReason} {uncertain.map(c => c.id).join(', ')}</p>)}
      {panel === 'budget' ? <>
        {!unavailable && !noBudget && <>
        <BalanceRange range={net}/>
        <p>Les recettes et les dépenses peuvent varier selon les hypothèses retenues.
          Le solde correspond aux recettes moins les dépenses{!isolated && !unavailable && ', après les éventuelles corrections de périmètre et de double compte'}.</p>
        <AmountHelp value={net.central}/>
        </>}
        <button className="plain" onClick={() => toggle('calcul')}>Voir le calcul et les prérequis · Expert</button>
      </> : panel === 'calcul' ? <>
        {!noBudget && <BudgetDetail result={result} onlyRaw={unavailable}/>}
        {Array.from(interpolated.keys(), id => <details key={id}>
          <summary>{themeById[id].title} · Transfert partiel réconcilié</summary>
          <ModelBudget position={mix[id] as Position} theme={themeById[id]}/>
        </details>)}
        <h3>Prérequis des options retenues</h3>
        <p>La présence d’un choix dans le thème demandé laisse ses conditions de mise en œuvre à vérifier.</p>
        {requirements.length ? requirements.map(edge => <details key={edge.origin}>
          <summary>{themeById[edge.left].title} → {themeById[edge.right].title} · {documented(mix[edge.right]) ? 'À vérifier' : 'Choix manquant'}</summary>
          <p>{edge.origin.split(' · ')[0]} · {variantNames[edge.a]} · {weights(mix[edge.left])[edge.a]} %</p>
          <p>{edge.detail}</p>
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
      </> : <>
        {partialRelations && <h3>Relations certaines sur les options entières</h3>}
        {Object.keys(selection).length > 0 && <RelationsList key={panel} groups={result.alerts[panel]} kind={panel}/>}
        {partialRelations && <div className="mix-potential">
          <h3>{panel === 'conflit' ? 'Incompatibilités potentielles' : kindNames[panel] + ' possibles'} · {potential[panel].size}</h3>
          <p>Ces relations concernent au moins une composante pondérée. Leur application à la position complète reste à vérifier.</p>
          {potential[panel].size > 0 && <RelationsList key={panel + '-potential'} groups={potential[panel]} potential kind={panel}/>}
        </div>}
      </>}
    </section>}
    <div className="programme-actions mix-tools">
      <button data-compass aria-expanded={compass} aria-controls="programme-compass"
        onClick={() => setCompass(!compass)}>Boussole · À qui ressemble votre sélection ?</button>
      {politics && <div className="programme-actions" data-toggle-actors>
        <span className="meta">Partis par thème</span>
        <button className="plain" disabled={allVisible} onClick={() => setLabels(visibility(true))}>Tout afficher</button>
        <button className="plain" disabled={!anyVisible && !compass && !actorsOpen} onClick={() => {
          setLabels(visibility(false))
          setCompass(false)
          setActorsOpen(false)
        }}>Tout masquer</button>
      </div>}
    </div>
    {compass && <section id="programme-compass" onKeyDown={event => {
      if (event.key === 'Escape' && !event.defaultPrevented) {
        setCompass(false)
        document.querySelector<HTMLElement>('[data-compass]')?.focus()
      }
    }}><Compass/></section>}
    {data.poles.map(pole => <section key={pole} className="programme-group">
      <div className="pole-title"><PoleMark pole={pole}/><h2>{pole}</h2></div>
      {themesIn(pole).map(t => <MixRow theme={t} key={t.id} revealed={isShown(labels, t.id)}
        toggle={() => setLabels(old => toggleVisible(old, t.id))}/>)}
    </section>)}
    {(proposed || actor) && <Preview preset={proposed} actor={actor} cancel={closePreview} apply={next => {
      update(next, proposed?.id)
      setActorsOpen(false)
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
          setPanel(undefined)
          setClearing(false)
          requestAnimationFrame(() => strip.current?.querySelector('button')?.focus())
        }}>Confirmer la suppression</button>
      </div>
    </Modal>}
  </section>
}
