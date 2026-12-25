import { useId, useLayoutEffect, useState, type CSSProperties } from 'react'
import { budgetOf, flowNames, levels } from './engine'
import { usePolitics } from './PoliticsContext'
import { isAllExcludedF3, isIntegralTransferable, transferablePartialBudget, VARIANT_LETTERS, weights, type Actor, type Position } from './political'
import { go, Modal, themeById } from './shared'
import type { Budget, Theme } from './types'
import './positions.css'

const vintages = {
  '2027': '2027', '2024_legislatives': 'Législatives 2024',
  '2022_fallback': 'Source 2022 · non actualisé 2027', votes_declaratif: 'Vote ou déclaration',
}
const pricing = {
  non_chiffre: 'Non chiffré', chiffre_par_le_parti: 'Chiffré par le parti',
  evalue_par_organisme_independant: 'Évalué par un organisme indépendant',
}
const proximity = {
  fort: 'Rattachement fort', partiel: 'Rattachement partiel', eloigne: 'Rattachement éloigné',
  hors_spectre: 'Hors spectre', non_documente: 'Non documenté',
}
const number = (n: number) => n.toLocaleString('fr-FR', { maximumFractionDigits: 9 })
const date = (iso: string) => new Date(iso + 'T12:00:00Z').toLocaleDateString('fr-FR', { dateStyle: 'long', timeZone: 'UTC' })

export function ActorName({ actor, compact }: { actor: Actor; compact?: boolean }) {
  const style = { '--actor-day': actor.couleurs.clair, '--actor-night': actor.couleurs.sombre } as CSSProperties
  return <span className="actor-name" style={style}><strong>{actor.repere_texte}</strong>
    <span className={compact ? 'sr-only' : undefined}> · {actor.nom}</span></span>
}

export function VintageHelp() {
  const id = useId()
  const [shown, show] = useState(false)
  const [pinned, pin] = useState(false)
  function close() { show(false); pin(false) }
  return <span className="vintage-wrap" onMouseEnter={() => show(true)} onMouseLeave={() => !pinned && show(false)}
    onBlur={close} onKeyDown={e => {
      if (e.key === 'Escape' && shown) { e.preventDefault(); e.stopPropagation(); close() }
    }}>
    <button className="plain vintage-help" aria-describedby={id} aria-expanded={shown} onFocus={() => show(true)}
      onClick={() => { if (pinned) close(); else { show(true); pin(true) } }}>Vote ou déclaration <span aria-hidden="true">ⓘ</span></button>
    <span role="tooltip" id={id} hidden={!shown}>Cette position repose sur un vote ou une déclaration publique. Elle ne vaut pas, à elle seule, engagement de campagne pour 2027.</span>
  </span>
}

type PositionProps = { position: Position; theme: Theme; compact?: boolean; withHelp?: boolean }

export function Distribution({ position, theme, compact, withHelp = !compact }: PositionProps) {
  const link = position.rattachement_vision_france
  const vintage = position.millesime_source
  const outside = link.hors_spectre_etabli_pct
  const undetermined = link.indetermine_pct ?? 0
  const redirected = link.reoriente_inter_themes_pct ?? 0
  const parts = link.ponderation_variantes.map(part => {
    const index = theme.options.findIndex(o => o.id === part.variante_id)
    return { ...part, letter: VARIANT_LETTERS[index], name: theme.options[index].name }
  })
  if (outside === null) return <span className="distribution">Non documenté · Part inconnue</span>
  const allF3 = isAllExcludedF3(position)
  return <span className={'distribution' + (compact ? ' is-compact' : '')}>
    <span className="share-track" aria-hidden="true">
      {parts.map(p => <span key={p.variante_id} data-part={p.letter} style={{ width: p.poids_pct + '%' }}/>)}
      {outside > 0 && <span className="outside" style={{ width: outside + '%' }}/>}
      {undetermined > 0 && <span className="indetermine" style={{ width: undetermined + '%' }}/>}
      {redirected > 0 && <span className="reoriente" style={{ width: redirected + '%' }}/>}
    </span>
    <span className="share-labels">
      {parts.map(p => <span key={p.variante_id}><b data-part={p.letter}>{p.letter}</b> {p.poids_pct} %{!compact && ' · ' + p.name}</span>)}
      {allF3 && <span className="share-indetermine">Exclu hors dénominateur (F3)</span>}
      {!allF3 && (outside > 0 || (!compact && undetermined === 0 && redirected === 0)) && <strong className="share-rest">Hors spectre {outside} %</strong>}
      {undetermined > 0 && <span className="share-indetermine">Indéterminé {undetermined} %</span>}
      {redirected > 0 && <span className="share-reoriente">Réorienté {redirected} %</span>}
    </span>
    {link.mode === 'hybride_pondere' && <span className="share-mode">Hybride</span>}
    {vintage && <span className="share-date">{vintage === 'votes_declaratif' && withHelp ? <VintageHelp/>
      : vintages[vintage]}</span>}
  </span>
}

export function ThemeVisibility() {
  const { revealAll } = usePolitics()
  return <div className="theme-visibility"><span>Partis proches des options</span>
    <button className="plain" onClick={() => revealAll(true)}>Tout afficher</button>
    <button className="plain" onClick={() => revealAll(false)}>Tout masquer</button>
  </div>
}

export function Matches({ theme, optionId }: { theme: Theme; optionId?: string }) {
  const { data, openPosition } = usePolitics()
  if (!data) return null
  const matches = data.actors.filter(a => {
    const parts = weights(data.positions[a.id][theme.id])
    return optionId ? !!parts[optionId] : !Object.keys(parts).length
  })
  if (!matches.length) return optionId ? <p className="meta">Aucun rattachement publié à cette option.</p> : null
  return <div className="position-matches">
    {!optionId && <h3>Positions sans option correspondante</h3>}
    {matches.map(actor => {
      const pos = data.positions[actor.id][theme.id]
      return <div key={actor.id}>
        <button onClick={() => openPosition(pos)} aria-haspopup="dialog">
          <ActorName actor={actor}/>
          <Distribution position={pos} theme={theme} compact/>
          <span className="meta">Mesures et divergences →</span>
        </button>
        {pos.millesime_source === 'votes_declaratif' && <VintageHelp/>}
      </div>
    })}
  </div>
}

const flows = Object.keys(flowNames) as (keyof Budget)[]
const bounds = { min: 'Basse', central: 'Centrale', max: 'Haute' }
const transferLabels = {
  integral_transferable: 'Transfert intégral démontré',
  partiel_identifie: 'Transfert partiel identifié',
  non_transferable: 'Non transférable',
  indetermine: 'Indéterminé (en attente de qualification V3)',
}
export function ModelBudget({ position, theme }: PositionProps) {
  const link = position.rattachement_vision_france
  const tb = link.transfert_budgetaire
  const parts = link.ponderation_variantes.map(p => ({
    weight: p.poids_pct,
    amounts: budgetOf(theme.options.find(o => o.id === p.variante_id)!.budget),
  }))
  const partialTable = transferablePartialBudget(position)
  const themeMechs = Object.fromEntries(
    theme.options.filter(o => o.mechanisms?.length).map(o => [o.id, o.mechanisms!]),
  )
  const isIntegral = isIntegralTransferable(position, themeMechs)
  const budget = isIntegral ? parts[0].amounts : partialTable
  if (!budget) return <div className="model-budget">
    <p><strong>Budget du modèle indisponible</strong> · {transferLabels[tb.statut]}.</p>
    <p className="meta">Les poids doctrinaux ne sont jamais convertis linéairement en montants budgétaires (règle R1). {tb.justification}</p>
  </div>
  return <div className="model-budget">
    <p>{transferLabels[tb.statut]} · {tb.justification}</p>
    <table>
      <caption>Visions France · Md€ constants 2026/an à 5 ans</caption>
      <thead><tr><th scope="col">Flux</th>{levels.map(l => <th key={l} scope="col">{bounds[l]}</th>)}</tr></thead>
      <tbody>{flows.map(f => <tr key={f}><th scope="row">{flowNames[f]}</th>
        {levels.map(l => <td key={l}>{number(budget[f][l])}</td>)}</tr>)}</tbody>
    </table>
    {tb.table_externe_reconciliee && <details><summary>Table externe réconciliée par mécanisme</summary>
      <p>{tb.table_externe_reconciliee.reference}</p>
      <ul>{tb.table_externe_reconciliee.lignes.map((ligne, idx) => <li key={idx}>
        <b>{ligne.mecanisme}</b> ({ligne.variante_id}) · Dépenses {number(ligne.depenses.central)} / Recettes {number(ligne.recettes.central)} Md€ — {ligne.justification}
      </li>)}</ul>
    </details>}
  </div>
}

export function PositionDrawer() {
  const { data, position, openPosition, mix, update } = usePolitics()
  useLayoutEffect(() => {
    if (!position || location.hash !== '#comparaison/partis') return
    // Au changement de largeur, le face-à-face peut avoir remplacé la grille
    // pendant que le dialogue était ouvert. Le déclencheur initial a alors disparu.
    return () => {
      requestAnimationFrame(() => {
        if (location.hash !== '#comparaison/partis' || document.querySelector('dialog[open]')) return
        const cell = document.querySelector<HTMLElement>(
          '[data-cell="' + position.acteur_id + '/' + position.theme_id + '"]')
        const target = cell ?? document.querySelector<HTMLElement>('.panorama .pano-cell')
        target?.focus({ preventScroll: true })
        target?.scrollIntoView({ block: 'nearest', inline: 'nearest' })
      })
    }
  }, [position])
  if (!position || !data) return null
  const theme = themeById[position.theme_id]
  const actor = data.actors.find(a => a.id === position.acteur_id)!
  const link = position.rattachement_vision_france
  const close = () => openPosition(undefined)
  return <Modal title={theme.title} close={close} className="position-drawer">
    <ActorName actor={actor}/>
    <p>{proximity[link.degre_proximite]}</p>
    <Distribution position={position} theme={theme}/>
    <p className="meta">Les poids indiquent la part doctrinale des propositions couverte par chaque option. Le reste se répartit entre hors spectre établi, indéterminé (F2) et réorienté inter-thèmes (F1).</p>
    {([
      ['Convergences', link.convergences], ['Divergences et hors spectre', link.divergences_et_hors_spectre],
      ['Angles morts', link.angles_morts],
    ] as const).map(([label, points]) => <section key={label}>
      <h3>{label}</h3>{points.length ? points.map(point => <p key={point}>{point}</p>) : <p>Aucun élément indiqué.</p>}
    </section>)}
    <h3>Mesures et chiffrage de l’acteur</h3>
    {position.mesures_phares.map((m, i) => <article key={i} className="position-measure">
      <strong>M{i + 1} · {m.intitule}</strong>
      <p><a href={m.url_primaire} target="_blank" rel="noreferrer">{m.source} ↗</a> · {date(m.date_source)}</p>
      {m.url_chiffrage ? <a href={m.url_chiffrage} target="_blank" rel="noreferrer">{pricing[m.statut_chiffrage]}{m.organisme_independant && ' · ' + m.organisme_independant} ↗</a>
        : pricing[m.statut_chiffrage]}
    </article>)}
    <p className="meta">Vérification des sources le {date(position.date_consultation)}.</p>
    <h3>Estimation du modèle</h3>
    <ModelBudget position={position} theme={theme}/>
    <div className="position-actions">
      <a href={'#theme/' + theme.id} onClick={close}>Comprendre le thème</a>
      {link.mode !== 'non_documente' && <button className="primary" onClick={() => {
        if (mix[theme.id] !== position) update({ ...mix, [theme.id]: position })
        close()
        go('programme/' + theme.id)
      }}>Choisir pour mon programme</button>}
    </div>
  </Modal>
}
