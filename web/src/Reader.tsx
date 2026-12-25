import { useEffect, useLayoutEffect, useRef, useState, type MouseEvent } from 'react'
import { Modal, Reference, Resource, ThemeSelect, clean, data, go, rate, themeById, useNarrow, variantNames } from './shared'
import { budgetOf } from './engine'
import { AmountHelp, Balance, BalanceRange, BudgetDetail, UnitSelector, autoGlossary } from './Amounts'
import type { Option, Relations, Theme, Topic, Variant } from './types'
import { criteria, polarity } from './polarity'
import { Markdown } from './Markdown'
import { PoliticalStatus, usePolitics } from './PoliticsContext'
import { Matches, ThemeVisibility } from './Positions'
import { wholeSelection } from './political'
import './reader.css'

const confidence: Record<string, string> = {
  eleve_source_officielle: 'Élevée · source officielle',
  moyen_extrapolation: 'Moyenne · extrapolation',
  faible_ordre_grandeur: 'Faible · ordre de grandeur',
}
const labels = {
  favorable: 'favorable', mixed: 'mitigé ou incertain', unfavorable: 'défavorable', unknown: 'non classé',
}
const impactNames: Record<string, string> = {
  synergie: 'Synergie', tension: 'Tension', incompatibilite_potentielle: 'Incompatibilité possible',
}

function Facts({ facts }: { facts: Topic['diagnostic']['chiffres_cles'] }) {
  return <div className="theme-facts">
    {facts.map((fact, i) => <div key={i}>
      <span>{fact.indicateur} · {fact.annee}</span>
      <strong className={fact.valeur.length > 50 ? 'long-fact' : ''}>{fact.valeur}</strong>
      <small><Reference source={fact}/></small>
    </div>)}
  </div>
}

// Extraits du constat publié, par numéro de thème et position de la phrase.
// Les repères datés et les réserves de production restent dans leurs rubriques.
const extracts: Record<string, number[]> = {
  '01': [1], '02': [1, 2], '03': [1], '04': [1, 2], '05': [0, 1], '06': [3],
  '07': [0], '08': [0, 1], '09': [0], '10': [0], '11': [3], '12': [0],
  '13': [1, 2], '14': [2], '15': [0, 1], '16': [0, 1], '17': [0, 1], '18': [0],
}

function Diagnosis({ topic, theme }: { topic: Topic; theme: Theme }) {
  const { constat_synthetique, chiffres_cles, idees_recues_debunkees } = topic.diagnostic
  const sentences = constat_synthetique.split(/(?<=\.)\s+/)
  const number = theme.id.slice(0, 2)
  const excerpt = extracts[number]?.map(index => sentences[index]).join(' ')
  const statement = number === '01' ? excerpt?.replace(/^Leur remplacement/, 'Le remplacement des combustibles fossiles') : excerpt
  return <>
    <h2>Constat</h2>
    <p className="theme-statement">{autoGlossary(statement || 'Non précisé')}</p>
    <h3>{chiffres_cles.length > 1 ? 'Faits établis' : 'Fait établi'}</h3>
    <Facts facts={chiffres_cles.slice(0, 3)}/>
    {chiffres_cles.length > 3 && <details>
      <summary>Voir les autres chiffres <small>Approfondir</small></summary>
      <Facts facts={chiffres_cles.slice(3)}/>
    </details>}
    {!!idees_recues_debunkees.length && <details>
      <summary>Vérifier les idées reçues <small>Approfondir</small></summary>
      {idees_recues_debunkees.map((idea, i) => <section key={i}>
        <h3>{idea.idee_recue}</h3>
        <p>{autoGlossary(idea.realite_empirique)}</p>
        <Markdown prefix={'source-' + topic.variants[0]?.id + '-' + i} text={idea.source}/>
      </section>)}
    </details>}
  </>
}

// Seuls les extraits explicitement documentés sont affichés, sans extrapolation par ménage.
// Dans quelques dossiers le deuxième passage décrit encore un avantage.
const secondBenefit = new Set(['autonomie-choisie', 'investissement-public-regle-or', 'sortie-du-travail-irregulier'])
// Indice de l'extrait consacré au risque lorsque celui-ci ne suit pas le premier coût.
const riskIndex: Record<string, number> = {
  'comp-horizontale': 3, 'clusters-facteurs': 3, 'planification-nationale': 3,
  'autonomie-haute-intensite': 3, 'specialisation-europeenne': 3,
  'projection-reserve-volontaire': 3, 'mobilisation-territoriale-obligatoire': 3,
  'vie-active-prolongee': 3, 'grande-securite-sociale': 3, 'continuite-educative-sortie': 3,
  'prevention-par-bassin': 4, 'recours-et-controle-independant': 5, 'monopole-public-cannabis-regule': 3,
  'consolidation-structurelle-depense': 3, 'bascule-production-consommation': 4,
  'investissement-public-regle-or': 4, 'justice-fiscale-capital-transmissions': 4,
  'service-public-territorial-des-repas': 3, 'maitrise-nationale-des-admissions-et-des-sejours': 3,
  'protection-europeenne-et-accueil-en-france': 3, 'priorite-aux-competences-des-residents': 3,
  'europe-puissance': 4, 'europe-des-nations': 4,
}
function Profiles({ variant }: { variant: Variant }) {
  const passages = variant.arbitrages_et_perdants
  const shared = variant.id === 'monopole-public-cannabis-regule'
  const payer = secondBenefit.has(variant.id) ? 2 : 1
  const benefits = passages.slice(0, shared ? 2 : payer)
  const costs = passages[payer]
  return <dl className="option-profiles">
    <dt>Qui gagne ?</dt>
    <dd>{benefits.length ? benefits.map((item, i) => <p key={i}>{autoGlossary(item)}</p>) : 'Non précisé'}</dd>
    <dt>Qui paie ou renonce à quoi ?</dt>
    <dd>{costs ? autoGlossary(costs) : 'Non précisé'}</dd>
    <dt>Risque assumé</dt>
    <dd>{autoGlossary(passages[riskIndex[variant.id] ?? payer + 1] ?? 'Non précisé')}</dd>
  </dl>
}

function LocalLinks({ optionId }: { optionId: string }) {
  return <Resource<Relations> file="relations">{relations => {
    const edges = relations.edges.filter(edge => edge.a === optionId || edge.b === optionId)
    if (!edges.length) return <p>Analyse indisponible</p>
    return <><p className="meta">{data.draft && 'Provisoire · '}Ces relations dépendent de la combinaison des options.</p>
      {edges.map((edge, index) => {
        const [tid, vid] = edge.a === optionId ? [edge.right, edge.b] : [edge.left, edge.a]
        return <section key={index}>
          <h4>{{ conflit: 'Conflit bloquant', tension: 'Tension', synergie: 'Synergie' }[edge.kind]} · <a
            href={'#theme/' + tid + (vid ? '/' + vid : '')}>{themeById[tid]?.title}{vid && ' · ' + variantNames[vid]}</a></h4>
          <p>{autoGlossary(edge.detail)}</p>
          <small>{edge.origin}</small>
        </section>
      })}
    </>
  }}</Resource>
}

function Evidence({ variant: v, option }: { variant: Variant; option: Option }) {
  const [relations, showRelations] = useState(false)
  const b = v.impact_budgetaire_annuel_mdeur
  return <div className="option-evidence">
    <h4>Approfondir</h4>
    <details>
      <summary>Voir les mécanismes</summary>
      {v.mecanismes_concrets.map(m => <section key={m.nom}>
        <h5>{m.nom}</h5>
        <small>{clean(m.instrument)}</small>
        <p>{autoGlossary(m.description)}</p>
      </section>)}
    </details>
    <details>
      <summary>Examiner les risques et les arbitrages</summary>
      <ul>{v.arbitrages_et_perdants.map(text => <li key={text}>{autoGlossary(text)}</li>)}</ul>
      <h5>Objections prises en compte</h5>
      {v.objections_critiques_integrees.map(text => <p key={text}>{autoGlossary(text)}</p>)}
      <h5>Obstacles juridiques</h5>
      {v.contraintes_juridiques.blocages_identifies.map(text => <p key={text}>{autoGlossary(text)}</p>)}
    </details>
    <details>
      <summary>Voir les expériences étrangères</summary>
      {v.benchmarks_references.map((ref, i) => <section key={i}>
        <h5>{ref.pays} · {ref.politique}</h5>
        <p>{autoGlossary(ref.resultat_observe)}</p>
        <p><b>Transposition en France.</b> {autoGlossary(ref.condition_transposition_france)}</p>
        <Reference source={ref}/>
      </section>)}
    </details>
    <details>
      <summary>Voir les effets attendus et les incertitudes</summary>
      {Object.entries(v.impacts_macro).map(([name, impact]) =>
        <section key={name}><h5>{criteria[name] ?? clean(name)} · {labels[polarity(option, name)]}</h5>
          <p>{autoGlossary(impact.explication)}</p>
        </section>)}
    </details>
    <details onToggle={event => { if (event.currentTarget.open) showRelations(true) }}>
      <summary>Voir les liens avec les autres thèmes</summary>
      <h5>Conditions à réunir</h5>
      {v.dependances_entrantes.map((need, index) => <p key={index}>
        <a href={'#theme/' + need.theme_cible}>{themeById[need.theme_cible]?.title}</a> · {need.criticite}. {autoGlossary(need.condition_requise)}
      </p>)}
      <h5>Effets sur les autres thèmes</h5>
      {v.effets_de_bord_sortants.map((effect, index) => <p key={index}>
        <a href={'#theme/' + effect.theme_affecte}>{themeById[effect.theme_affecte]?.title}</a> · {impactNames[effect.nature]}. {autoGlossary(effect.description)}
      </p>)}
      <h5>Options liées à « {v.nom} »</h5>
      {relations && <LocalLinks optionId={v.id}/>}
    </details>
    <details>
      <summary>Voir la fourchette de cette option</summary>
      <BalanceRange range={budgetOf(b).solde_net}/>
      <p>Incertitude · Confiance dans le chiffrage · {autoGlossary(confidence[b.niveau_confiance] ?? 'Non évalué')}</p>
      <AmountHelp value={b.solde_net_central}/>
    </details>
    <details>
      <summary>Vérifier le calcul et les hypothèses <small>Expert &amp; Audit</small></summary>
      <BudgetDetail option={option} allocation={option.allocation ?? undefined}/>
      <p>{autoGlossary(b.hypothese_chiffrage)}</p>
    </details>
  </div>
}

type ReaderProps = { theme: Theme; optionId?: string }

function themeMechanisms(theme: Theme) {
  return {
    [theme.id]: Object.fromEntries(
      theme.options.filter(o => o.mechanisms?.length).map(o => [o.id, o.mechanisms!]),
    ),
  }
}

function Options({ topic, theme, optionId }: ReaderProps & { topic: Topic }) {
  const { mix, update, undo, lastChange, visible, toggle, data: political } = usePolitics()
  const chosen = wholeSelection(mix, themeMechanisms(theme))[theme.id]
  const existing = theme.options.find(o => o.id === chosen)
  const confidences = theme.options.map(option => option.budget.niveau_confiance)
  const common = confidences.find(level => level && confidences.filter(item => item === level).length > confidences.length / 2)
  function read(id: string) {
    const target = document.getElementById('read-' + theme.id + '-' + id)
    target?.focus({ preventScroll: true })
    target?.scrollIntoView({ block: 'start' })
  }
  useEffect(() => {
    // Un retour depuis l’audit a déjà remis le focus au passage consulté.
    if (document.activeElement?.id === 'main' && optionId && theme.options.some(o => o.id === optionId)) read(optionId)
  }, [theme.id, optionId])
  return <section className="theme-options">
    <h2>Choix de société</h2>
    {political ? <ThemeVisibility/> : <PoliticalStatus/>}
    <div className="option-actions">
      <label className="field">Lire une option
        <select value="" onChange={event => read(event.target.value)}>
          <option value="" disabled>Aller à une option…</option>
          {topic.variants.map((v, index) => <option key={v.id} value={v.id}>{String.fromCharCode(index + 65)} · {v.nom}</option>)}
        </select>
      </label>
      <UnitSelector/>
    </div>
    <p className="meta">Effet annuel à cinq ans en euros constants 2026.
      {common && <> Incertitude · Confiance dans le chiffrage · {autoGlossary(confidence[common] || clean(common))}.</>}
    </p>
    <div className="option-grid" data-count={topic.variants.length}>
      {topic.variants.map((v, index) => {
        const option = theme.options.find(o => o.id === v.id)!
        const budget = v.impact_budgetaire_annuel_mdeur
        const obstacle = v.dependances_entrantes.find(dep => dep.criticite === 'bloquante')
        const risk = obstacle?.condition_requise ?? v.objections_critiques_integrees[0]
        const selected = chosen === v.id
        return <article key={v.id} data-option={v.id} id={'read-' + theme.id + '-' + v.id} tabIndex={-1} className={'reader-option' + (selected ? ' retained' : '')}>
          <div className="option-title">
            <div className="kicker">Option {String.fromCharCode(65 + index)}{selected && ' · Retenue dans mon programme'}</div>
            <h3>{v.nom}</h3>
            <button className="plain" aria-label={'Lire les détails de ' + v.nom}
              onClick={() => document.getElementById('evidence-' + theme.id + '-' + v.id)?.focus()}>Lire</button>
          </div>
          <div className="option-vision"><strong>{autoGlossary(v.axe_strategique)}</strong><p>{autoGlossary(v.vision_directrice)}</p></div>
          <Profiles variant={v}/>
          <div className="option-price">
            <b>Effet de cette option</b>
            <Balance value={budget.solde_net_central}/>
            {budget.niveau_confiance !== common && <p>Confiance · {autoGlossary(confidence[budget.niveau_confiance] ?? 'Non évalué')}</p>}
          </div>
          <div className="option-risk">
            <b>{obstacle ? 'Condition bloquante' : 'Point faible'}</b>
            <p>{risk ? autoGlossary(risk) : 'Non précisé'}</p>
          </div>
          <div className="option-choice">
            <p role="status">{selected ? 'Cette option figure dans mon programme.' : existing && 'Choix actuel · ' + existing.name}</p>
            <button className="primary" disabled={selected} onClick={() => update({ ...mix, [theme.id]: v.id })}>
              {selected ? 'Option retenue' : 'Retenir cette option'}</button>
            {selected && lastChange(theme.id) && <button className="plain" onClick={undo}>Annuler le changement</button>}
            {selected && <a href={'#programme/' + theme.id}>Voir mon programme</a>}
          </div>
          <div tabIndex={-1} id={'evidence-' + theme.id + '-' + v.id}>
            {political && <div className="option-positions">
              <button className="plain" aria-expanded={visible(v.id)} onClick={() => toggle(v.id)}>
                {visible(v.id) ? 'Masquer les partis' : 'Voir les partis proches'}
              </button>
              {visible(v.id) && <Matches theme={theme} optionId={v.id}/>}
            </div>}
            <Evidence variant={v} option={option}/>
          </div>
        </article>
      })}
    </div>
    {political && visible(theme.id) && <Matches theme={theme}/>}
  </section>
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
  const missing = references.filter(ref => !ref.url || !topic.sources[ref.url])
  return <section className="theme-sources">
    <h2>Sources du dossier et du manifeste</h2>
    <p>{theme.audit.sources_uniques} ressources distinctes · Taux de liens vérifiés · {rate(theme.audit.http)}.</p>
    <label className="field">Statut HTTP<select value={filter} onChange={e => change(e.target.value)}>
      <option value="">Tous les statuts</option>
      {[...new Set(links.map(([, v]) => v.statut))].map(s => <option key={s} value={s}>{statuses[s] ?? s}</option>)}
    </select></label>
    {links.filter(([, v]) => !filter || v.statut === filter).map(([url, v]) =>
      <div className="theme-source" key={url}>
        <Reference source={{ source: names.get(url) || url, url }}/>
        <span className="meta">{v.methode} {v.http} {statuses[v.statut] ?? 'Non contrôlé'}</span>
      </div>)}
    {!filter && missing.map((ref, i) => <p key={i}><Reference source={ref}/> · {ref.url ? 'Non contrôlé' : 'URL non fournie'}</p>)}
    <details><summary>Lire le constat publié et ses réserves</summary><p>{topic.diagnostic.constat_synthetique}</p></details>
  </section>
}

function Documents({ topic, theme }: { topic: Topic; theme: Theme }) {
  const [open, show] = useState(false)
  const [loaded, mount] = useState(false)
  const [sources, list] = useState(false)
  const dossier = useRef<HTMLDivElement>(null)
  function rememberPassage() {
    if (!dossier.current?.closest('details')?.open) return
    const passage = Array.from(dossier.current.querySelectorAll<HTMLElement>('.prose > *'))
      .find(node => node.getBoundingClientRect().bottom > 124)
    if (passage && passage.getBoundingClientRect().top < window.innerHeight)
      anchor.current = { node: passage, top: passage.getBoundingClientRect().top }
  }
  const narrow = useNarrow(1000)
  const trigger = useRef<HTMLButtonElement>(null)
  const panel = useRef<HTMLElement>(null)
  const anchor = useRef<{ node: HTMLElement; top: number } | null>(null)
  function openCritique(event: MouseEvent<HTMLButtonElement>) {
    trigger.current = event.currentTarget
    show(true)
  }
  function close() {
    rememberPassage()
    show(false)
  }
  useEffect(() => {
    // Au retrait d’un dialogue modal, attendre que le document soit de nouveau actif.
    if (!open && trigger.current) {
      trigger.current.focus({ preventScroll: true })
      trigger.current = null
    }
  }, [open])
  useLayoutEffect(() => {
    if (open) panel.current?.querySelector('button')?.focus({ preventScroll: true })
    if (anchor.current) {
      const { node, top } = anchor.current
      window.scrollBy(0, node.getBoundingClientRect().top - top)
      anchor.current = null
    }
  }, [open])
  function togglePanel(event: MouseEvent<HTMLButtonElement>) {
    if (open) close()
    else {
      rememberPassage()
      openCritique(event)
    }
  }
  const critique = topic.critique ? <Markdown text={topic.critique} prefix={'critique-' + theme.id}/> : <p>Analyse indisponible</p>
  return <div className="reader-documents" onKeyDown={event => {
    if (event.key === 'Escape' && open && !event.defaultPrevented && !narrow) {
      event.preventDefault()
      close()
    }
  }}>
    <div className="document-actions">
      <button onClick={open ? close : openCritique} aria-expanded={open}>
        {open ? 'Fermer la critique' : 'Ouvrir la critique de l’Avocat du diable'}
      </button>
      <button onClick={() => {
        mount(true)
        if (dossier.current) {
          const details = dossier.current.closest('details')
          if (details) details.open = true
          dossier.current.focus()
          dossier.current.scrollIntoView()
        }
      }}>Lire le dossier complet</button>
      <button onClick={event => {
        list(true)
        const summary = event.currentTarget.closest('.reader-documents')?.querySelector<HTMLElement>('.sources-toggle')
        if (summary?.parentElement instanceof HTMLDetailsElement) summary.parentElement.open = true
        summary?.focus()
        summary?.scrollIntoView()
      }}>Consulter les sources</button>
    </div>
    {open && narrow && <Modal title="Avocat du diable" close={close}>{critique}</Modal>}
    {open && !narrow && trigger.current?.closest('.document-actions') && <aside ref={panel} className="reader-critique critique">
      <header><h2>Avocat du diable</h2><button onClick={close}>Fermer la critique</button></header>{critique}
    </aside>}
    <details className="full-dossier" onToggle={event => {
      mount(event.currentTarget.open)
      if (!event.currentTarget.open && trigger.current?.closest('.dossier-tools')) close()
    }}>
      <summary>Dossier complet <small>Approfondir</small></summary>
      <div ref={dossier} tabIndex={-1}>
        <div className="dossier-tools">
          <button onClick={togglePanel} aria-expanded={open}>
            {open ? 'Fermer la critique' : 'Ouvrir la critique de l’Avocat du diable'}
          </button>
          <a href={'#methode/audit/' + theme.id}>Ouvrir l’audit du dossier</a>
        </div>
        <div className={open && !narrow ? 'document-split' : ''}>
          {loaded && (topic.dossier ? <Markdown text={topic.dossier} prefix={'dossier-' + theme.id} toc={!open || narrow}/> : <p>Analyse indisponible</p>)}
          {open && !narrow && !trigger.current?.closest('.document-actions') && <aside ref={panel} className="reader-critique critique" tabIndex={0} aria-label="Avocat du diable">
            <header><h2>Avocat du diable</h2><button onClick={close}>Fermer la critique</button></header>{critique}
          </aside>}
        </div>
      </div>
    </details>
    <details onToggle={event => list(event.currentTarget.open)}>
      <summary className="sources-toggle">Sources et contrôle des liens <small>Approfondir</small></summary>
      {sources && <Sources topic={topic} theme={theme}/>}
    </details>
    <a className="reader-audit" href={'#methode/audit/' + theme.id}>Ouvrir l’audit du dossier · Expert &amp; Audit</a>
  </div>
}

export function Reader(props: ReaderProps) {
  const { theme } = props
  const { mix } = usePolitics()
  const chosen = wholeSelection(mix, themeMechanisms(theme))[theme.id]
  return <div className="reader" data-view="reader">
    <div className="theme-tools">
      <a href="#themes">← Tous les thèmes</a>
      <label className="field">Changer de thème
        <ThemeSelect value={theme.id} onChange={id => go('theme/' + id)}/>
      </label>
    </div>
    <header>
      <div className="kicker">{theme.pole} · Thème {theme.id.slice(0, 2)}</div>
      <h1>{theme.title}</h1>
      {chosen && <p>Option retenue · <b>{variantNames[chosen]}</b> · <a href={'#programme/' + theme.id}>Voir mon programme</a></p>}
      {!chosen && mix[theme.id] && <p>Position conservée dans <a href={'#programme/' + theme.id}>mon programme</a> · Aucune option reprise intégralement.</p>}
    </header>
    <Resource<Topic> file={theme.id}>{topic => <div key={theme.id}>
      <Diagnosis topic={topic} theme={theme}/>
      <h2>Vérifier et contester</h2>
      <Documents topic={topic} theme={theme}/>
      <Options topic={topic} {...props}/>
    </div>}</Resource>
  </div>
}
