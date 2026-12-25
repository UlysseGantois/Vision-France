import { useId, useLayoutEffect, useState, type CSSProperties } from 'react'
import { budgetOf, flowNames, levels } from './engine'
import { usePolitics } from './PoliticsContext'
import { interpolation, weights, type Actor, type Position } from './political'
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
  const outside = link.hors_spectre_pct
  const parts = link.ponderation_variantes.map(part => {
    const index = theme.options.findIndex(o => o.id === part.variante_id)
    return { ...part, letter: 'ABCD'[index], name: theme.options[index].name }
  })
  if (outside === null) return <span className="distribution">Non documenté · Part inconnue</span>
  return <span className={'distribution' + (compact ? ' is-compact' : '')}>
    <span className="share-track" aria-hidden="true">
      {parts.map(p => <span key={p.variante_id} data-part={p.letter} style={{ width: p.poids_pct + '%' }}/>)}
      {outside > 0 && <span className="outside" style={{ width: outside + '%' }}/>}
    </span>
    <span className="share-labels">
      {parts.map(p => <span key={p.variante_id}><b data-part={p.letter}>{p.letter}</b> {p.poids_pct} %{!compact && ' · ' + p.name}</span>)}
      {(outside > 0 || !compact) && <strong className="share-rest">Hors spectre {outside} %</strong>}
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
export function ModelBudget({ position, theme }: PositionProps) {
  const link = position.rattachement_vision_france
  const parts = link.ponderation_variantes.map(p => ({
    weight: p.poids_pct,
    amounts: budgetOf(theme.options.find(o => o.id === p.variante_id)!.budget),
  }))
  const estimate = interpolation(position)
  const budget = link.mode === 'unique' && parts[0]?.weight === 100 ? parts[0].amounts : estimate
  if (!budget) return <p>Chiffrage du modèle indisponible. {link.mode === 'unique'
    ? 'Un rattachement partiel ne reprend pas le budget de l’option entière.'
    : link.mode === 'hybride_pondere' ? 'Il faut une couverture supérieure à 50 % et une estimation publiée.'
    : 'Aucune option chiffrable pour cette position.'}</p>
  return <div className="model-budget">
    {estimate && <p>{link.chiffrage_interpole?.mention.replace('Vision France', 'Visions France')}</p>}
    <table>
      <caption>Visions France · Md€ constants 2026/an à 5 ans</caption>
      <thead><tr><th scope="col">Flux</th>{levels.map(l => <th key={l} scope="col">{bounds[l]}</th>)}</tr></thead>
      <tbody>{flows.map(f => <tr key={f}><th scope="row">{flowNames[f]}</th>
        {levels.map(l => <td key={l}>{number(budget[f][l])}</td>)}</tr>)}</tbody>
    </table>
    {estimate && <details><summary>Vérifier les pondérations</summary>
      <p>Chaque poids porte sur le montant de l’option à cinq ans. Le solde bas associe les recettes basses et les dépenses hautes, et inversement pour le solde haut.</p>
      {flows.map(f => <div key={f}><b>{flowNames[f]}</b>
        {levels.map(l => <p key={l}>{bounds[l]} · ({parts.map(p => p.weight + ' × (' + number(p.amounts[f][l]) + ')').join(' + ')}) / 100 ≈ {number(budget[f][l])}</p>)}
      </div>)}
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
    <p className="meta">Les poids indiquent la part des propositions couverte par chaque option. Le reste est hors spectre.</p>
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
