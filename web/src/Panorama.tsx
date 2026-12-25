import { useLayoutEffect, useState, type KeyboardEvent } from 'react'
import { ActorName, Distribution, VintageHelp } from './Positions'
import { usePolitics } from './PoliticsContext'
import { pairScore, type Actor, type Political, type Position } from './political'
import { data, num, themesIn, useNarrow } from './shared'
import type { Theme } from './types'
import { ProximityMap } from './ProximityMap'
import './panorama.css'

type Row = { theme: Theme; score: number | null; count: number; fragile: boolean; fragileReason: string | null }
type Filter = { pole: string; only2027: boolean; actors: Actor[] }

function excluded(pos: Position, only2027: boolean) {
  return only2027 && pos.millesime_source !== null && pos.millesime_source !== '2027'
}

function rowsFor(edition: Political, { actors, pole, only2027 }: Filter, order: string) {
  return data.poles.filter(p => !pole || pole === p).flatMap(p => {
    const rows = themesIn(p).map(theme => {
      const positions = actors.map(a => edition.positions[a.id][theme.id]).filter(pos => !excluded(pos, only2027))
      return { theme, ...pairScore(positions) }
    })
    return rows.sort((a, b) => {
      if (order !== 'number' && a.score !== b.score) {
        if (a.score === null) return 1
        if (b.score === null) return -1
        return order === 'low' ? a.score - b.score : b.score - a.score
      }
      return a.theme.id.localeCompare(b.theme.id)
    })
  })
}

function Score({ row }: { row: Row }) {
  return <small>{row.score == null ? 'Aucune paire comparable' :
    <>{num(row.score, 1)} % en commun · {row.count} paire{row.count > 1 ? 's' : ''}
      {row.fragile && row.fragileReason && <> · Comparaison fragile ({row.fragileReason})</>}</>}</small>
}

function Legend({ theme }: { theme: Theme }) {
  return <ul className="pano-legend">{theme.options.map((option, i) =>
    <li key={option.id}><b>{'ABCDEF'[i]}</b> {option.name}</li>)}</ul>
}

function Cell({ pos, theme, actor, only2027, ...props }: {
  pos: Position; theme: Theme; actor: Actor; only2027: boolean
  tabIndex?: number; onFocus?: () => void
}) {
  const { openPosition } = usePolitics()
  if (excluded(pos, only2027)) return <button {...props} className="pano-cell" aria-disabled="true">
    <span className="sr-only">{actor.nom} · {theme.title} · </span>Hors filtre</button>
  return <button {...props} className="pano-cell" data-cell={actor.id + '/' + theme.id}
    onClick={() => openPosition(pos)} aria-haspopup="dialog">
    <span className="sr-only">{actor.nom} · {theme.title} · </span>
    <Distribution position={pos} theme={theme} compact/>
  </button>
}

function Grid({ edition, rows, actors, only2027 }: Filter & { edition: Political; rows: Row[] }) {
  const [cursor, setCursor] = useState('')
  const [legend, setLegend] = useState(false)
  const coords = rows.flatMap(r => actors.map(a => r.theme.id + '/' + a.id))
  const current = coords.includes(cursor) ? cursor : coords[0]
  function navigate(event: KeyboardEvent<HTMLTableElement>) {
    if (event.altKey || event.metaKey || event.ctrlKey) return
    const buttons = Array.from(event.currentTarget.querySelectorAll<HTMLButtonElement>('.pano-cell'))
    const index = buttons.indexOf(event.target as HTMLButtonElement)
    if (index < 0) return
    const width = actors.length
    const start = index - index % width
    const end = start + width - 1
    const moves: Record<string, number> = {
      ArrowDown: index + width, ArrowUp: index - width,
      ArrowLeft: Math.max(start, index - 1), ArrowRight: Math.min(end, index + 1),
      Home: start, End: end,
    }
    if (!Object.hasOwn(moves, event.key)) return
    event.preventDefault()
    buttons[moves[event.key]]?.focus()
  }
  return <>
    <div className="pano-help">
      <small id="pano-keys">Faites défiler le tableau en hauteur et en largeur pour voir les {rows.length} thèmes et les {actors.length} partis.
        <br/>Au clavier, utilisez les flèches, Début et Fin pour naviguer, puis Entrée ou Espace pour ouvrir une fiche.</small>
      <button className="plain" aria-pressed={legend} onClick={() => setLegend(!legend)}>
        {legend ? 'Masquer les variantes' : 'Afficher les noms des variantes'}</button>
    </div>
    <div className="pano-scroll" role="region" aria-label="Positions par thème et par parti" tabIndex={-1}>
      <table className="pano-grid" style={{ minWidth: 206 + 156 * actors.length }}
        aria-describedby="pano-keys" onKeyDown={navigate}>
        <caption className="sr-only">Panorama des programmes des partis</caption>
        <thead><tr><th scope="col">Thème et recouvrement</th>
          {actors.map(a => <th scope="col" key={a.id}><ActorName actor={a}/></th>)}</tr></thead>
        {data.poles.map(pole => {
          const group = rows.filter(r => r.theme.pole === pole)
          if (!group.length) return null
          return <tbody key={pole}>
            <tr className="pano-group"><th scope="rowgroup" colSpan={actors.length + 1}><span>{pole}</span></th></tr>
            {group.map(row => <tr key={row.theme.id}>
              <th scope="row"><span className="folio">{row.theme.id.slice(0, 2)}</span> {row.theme.title}
                <Score row={row}/>{legend && <Legend theme={row.theme}/>}</th>
              {actors.map(actor => {
                const id = row.theme.id + '/' + actor.id
                return <td key={actor.id}><Cell actor={actor} pos={edition.positions[actor.id][row.theme.id]}
                  theme={row.theme} only2027={only2027} tabIndex={id === current ? 0 : -1}
                  onFocus={() => setCursor(id)}/></td>
              })}
            </tr>)}
          </tbody>
        })}
      </table>
    </div>
  </>
}

function EvidencePair({ actors, edition, theme, only2027 }: Pick<Filter, 'actors' | 'only2027'> & {
  edition: Political; theme: Theme
}) {
  const criteria = ['Mesures phares', 'Convergences', 'Divergences et hors spectre', 'Angles morts']
  return <>{criteria.map((criterion, index) => <details key={criterion}>
    <summary>{criterion}</summary>
    <div className="pano-pair">
      {actors.map(actor => {
        const position = edition.positions[actor.id][theme.id]
        const link = position.rattachement_vision_france
        const notes = [link.convergences, link.divergences_et_hors_spectre, link.angles_morts][index - 1]
        return <div key={actor.id}>
          <ActorName actor={actor}/>
          {excluded(position, only2027) ? <p>Hors filtre</p> :
            link.mode === 'non_documente' ? <p>Non documenté</p> :
            index === 0 ? position.mesures_phares.map((m, i) => <p key={i}>
              <strong>{m.intitule}</strong><br/>
              <a href={m.url_primaire} target="_blank" rel="noreferrer">{m.source} ↗</a>
              {' · '}<time dateTime={m.date_source}>{m.date_source.split('-').reverse().join('/')}</time>
            </p>) :
            notes.length ? notes.map(point => <p key={point}>{point}</p>) : <p>Aucun élément indiqué.</p>}
        </div>
      })}
    </div>
  </details>)}</>
}

function Face({ edition, rows, actors, only2027, change, topic, setTopic }: Filter & {
  edition: Political; rows: Row[]; change: (index: number, id: string) => void
  topic: string; setTopic: (id: string) => void
}) {
  const index = Math.max(0, rows.findIndex(r => r.theme.id === topic))
  const row = rows[index]
  const { theme } = row
  return <div className="pano-face">
    <div className="pano-pair">
      {actors.map((actor, i) => <label key={i} className="field">{i ? 'Second parti' : 'Premier parti'}
        <select aria-label={i ? 'Second parti' : 'Premier parti'} value={actor.id}
          onChange={event => change(i, event.target.value)}>
          {edition.actors.filter(a => a.id !== actors[1 - i]?.id).map(a =>
            <option value={a.id} key={a.id}>{a.nom}</option>)}
        </select>
      </label>)}
    </div>
    <label className="field">Thème à comparer
      <select value={theme.id} onChange={e => setTopic(e.target.value)}>
        {rows.map(r => <option key={r.theme.id} value={r.theme.id}>{r.theme.id.slice(0, 2)} · {r.theme.title}</option>)}
      </select>
    </label>
    <div className="pano-step">
      <button disabled={!index} onClick={() => setTopic(rows[index - 1].theme.id)}>← Précédent</button>
      <small>{index + 1} / {rows.length}</small>
      <button disabled={index === rows.length - 1} onClick={() => setTopic(rows[index + 1].theme.id)}>Suivant →</button>
    </div>
    <div aria-live="polite">
      <div className="kicker">{theme.pole}</div>
      <h3>{theme.id.slice(0, 2)} · {theme.title}</h3>
      <Score row={row}/>
    </div>
    <div className="pano-pair">
      {actors.map(actor => <div key={actor.id}><ActorName actor={actor}/></div>)}
      {actors.map(actor => <Cell key={actor.id + theme.id} actor={actor} theme={theme}
        pos={edition.positions[actor.id][theme.id]} only2027={only2027}/>)}
    </div>
    <Legend theme={theme}/>
    <EvidencePair actors={actors} edition={edition} theme={theme} only2027={only2027}/>
  </div>
}

export function Panorama() {
  const { data: edition, position } = usePolitics()
  const narrow = useNarrow(760)
  const [pole, setPole] = useState('')
  const [order, setOrder] = useState('number')
  const [only2027, setOnly2027] = useState(false)
  const [map, setMap] = useState(false)
  const [hidden, setHidden] = useState<string[]>([])
  const [pair, setPair] = useState<string[]>([])
  const [topic, setTopic] = useState('')
  useLayoutEffect(() => {
    if (!narrow || !position || map) return
    setTopic(position.theme_id)
    if (edition && !pair.includes(position.acteur_id)) {
      const visible = edition.actors.filter(a => !hidden.includes(a.id)).map(a => a.id)
      const current = pair.length ? pair : visible.slice(0, 2)
      if (visible.includes(position.acteur_id) && !current.includes(position.acteur_id)) {
        setPair([current[0], position.acteur_id])
      }
    }
  }, [edition, hidden, map, narrow, pair, position])
  if (!edition) return <p className="notice">Données indisponibles</p>
  const selected = edition.actors.filter(a => !hidden.includes(a.id))
  const actors = narrow && !map ? (pair.length ? pair.map(id => edition.actors.find(a => a.id === id)!) :
    selected.slice(0, 2)) : selected
  const filter = { pole, only2027, actors }
  const rows = rowsFor(edition, filter, order)
  const eligible = actors.filter(a => rows.some(r => {
    const pos = edition.positions[a.id][r.theme.id]
    return pos.millesime_source && !excluded(pos, only2027)
  }))
  function reset() {
    setPole('')
    setOrder('number')
    setOnly2027(false)
    setHidden([])
    setPair([])
    setTopic('')
  }
  return <section className="panorama" aria-label="Programmes des partis">
    <div className="pano-nav">
      <button aria-pressed={!map} onClick={() => setMap(false)}>Panorama</button>
      <button aria-pressed={map} onClick={() => setMap(true)}>Carte de proximité 2D</button>
    </div>
    <div className="pano-tools">
      <label className="field">Pôle<select value={pole} onChange={e => setPole(e.target.value)}>
        <option value="">Tous les pôles</option>
        {data.poles.map(p => <option key={p}>{p}</option>)}
      </select></label>
      {!map && <label className="field">Trier dans chaque pôle<select value={order} onChange={e => setOrder(e.target.value)}>
        <option value="number">Ordre des thèmes</option>
        <option value="low">Recouvrement faible</option>
        <option value="high">Recouvrement élevé</option>
      </select></label>}
      <label className="check"><input type="checkbox" checked={only2027}
        onChange={e => setOnly2027(e.target.checked)}/>Programmes 2027 uniquement</label>
      <button className="plain" onClick={reset}>Réinitialiser</button>
    </div>
    {(!narrow || map) && <details className="pano-parties">
      <summary>Partis visibles · {actors.length} sur {edition.actors.length}</summary>
      <fieldset><legend className="meta">Gardez au moins deux partis.</legend>
        {edition.actors.map(actor => {
          const checked = !hidden.includes(actor.id)
          return <label key={actor.id} className="check">
            <input type="checkbox" checked={checked} disabled={checked && actors.length <= 2}
              onChange={() => {
                setHidden(checked ? [...hidden, actor.id] : hidden.filter(id => id !== actor.id))
                setPair([])
              }}/><ActorName actor={actor}/>
          </label>
        })}
      </fieldset>
    </details>}
    <div role="status" className="meta">
      {rows.length} thèmes · {actors.length} partis{only2027 && <> · {eligible.length} avec une fiche 2027</>}
    </div>
    {eligible.length < 2 && <div className="notice">
      {eligible.length === 0 ? 'Aucune position pour ces filtres. ' : 'Un seul parti dispose de fiches pour ces filtres. '}
      <button className="plain" onClick={reset}>Effacer les filtres</button>
    </div>}
    {map ? <ProximityMap edition={edition} {...filter}/> : <>
      <details className="pano-guide"><summary>Lire les poids, les 4 masses et le recouvrement</summary>
        <p>Les lettres (A à F) suivent l’ordre des variantes de chaque thème. Les pourcentages indiquent la part doctrinale
          des propositions rattachée à chaque variante (jamais une fraction de budget). La conservation distingue 4 masses :
          variantes couvertes, hors spectre établi, indéterminé (F2) et réorienté inter-thèmes (F1).</p>
        <p>Pour chaque paire comparable, on additionne les plus petits poids de chaque variante commune.
          La moyenne des paires donne le recouvrement du thème. Les parts non couvertes restent à part.
          Les thèmes sans paire comparable apparaissent en fin de pôle lors du tri par recouvrement.</p>
        <p>« Hors filtre » signale un autre millésime. « Non documenté » signale une absence de pièce.</p>
        {edition.actors.some(a => rows.some(r => edition.positions[a.id][r.theme.id].millesime_source === '2022_fallback')) &&
          <p>Source 2022 · non actualisé 2027</p>}
      </details>
      {!only2027 && actors.some(a => rows.some(r => edition.positions[a.id][r.theme.id].millesime_source === 'votes_declaratif')) &&
        <VintageHelp/>}
      {narrow ? <Face {...filter} rows={rows} edition={edition} topic={topic} setTopic={setTopic} change={(index, id) =>
        setPair(actors.map((actor, i) => i === index ? id : actor.id))}/> :
        <Grid {...filter} rows={rows} edition={edition}/>}
    </>}
  </section>
}
