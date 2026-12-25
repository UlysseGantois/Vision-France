import { useLayoutEffect, useRef, useState } from 'react'
import { ActorName } from './Positions'
import { usePolitics } from './PoliticsContext'
import { comparable, overlap, projection, weights, type Actor, type Mix, type Political } from './political'
import { data, Modal, num } from './shared'
import type { Theme } from './types'

type Entry = { id: string; label: string; code: string; choices: Mix; actor?: Actor }
type Points = ReturnType<typeof projection>

function coverage(entry: Entry, themes: Theme[], only2027: boolean, points: Points) {
  const choices = themes.map(t => entry.choices[t.id]).filter(Boolean)
  const total = entry.id === 'me' ? comparable(entry.choices, {}, themes.map(t => t.id)).chosen : themes.length
  if (points[entry.id]) return points[entry.id].count + ' / ' + total
  if (!choices.length) return 'Aucun choix'
  const positions = choices.filter(c => typeof c !== 'string')
  const visible = positions.filter(p => !entry.actor || !only2027 || p.millesime_source === '2027')
  if (!visible.length && positions.some(p => p.millesime_source)) return 'Hors filtre'
  if (visible.some(p => p.rattachement_vision_france.mode === 'hors_spectre')) return 'Hors spectre'
  return 'Non documenté'
}

function Name({ entry }: { entry: Entry }) {
  return entry.actor ? <ActorName actor={entry.actor}/> :
    <>{entry.id !== 'me' && <b>{entry.code} · </b>}{entry.label}</>
}

function Weights({ entry, theme, only2027 }: { entry: Entry; theme: Theme; only2027: boolean }) {
  const choice = entry.choices[theme.id]
  if (!choice) return <>Aucun choix</>
  if (typeof choice !== 'string') {
    if (!choice.millesime_source) return <>Non documenté</>
    if (entry.actor && only2027 && choice.millesime_source !== '2027') return <>Hors filtre</>
  }
  const shares = weights(choice)
  const outside = typeof choice === 'string' ? 0 : choice.rattachement_vision_france.hors_spectre_etabli_pct
  const undetermined = typeof choice === 'string' ? 0 : (choice.rattachement_vision_france.indetermine_pct ?? 0)
  const redirected = typeof choice === 'string' ? 0 : (choice.rattachement_vision_france.reoriente_inter_themes_pct ?? 0)
  return <>{theme.options.map((option, i) => shares[option.id] ?
    <div key={option.id}><b>{'ABCDEF'[i]} · {shares[option.id]} %</b> {option.name}</div> : null)}
    {!!outside && <div>Hors spectre établi · {outside} %</div>}
    {!!undetermined && <div>Indéterminé (F2) · {undetermined} %</div>}
    {!!redirected && <div>Réorienté (F1) · {redirected} %</div>}</>
}

function PointDetail({ entry, entries, themes, only2027, close }: {
  entry: Entry; entries: Entry[]; themes: Theme[]; only2027: boolean; close: () => void
}) {
  const other = entries.filter(e => e.id !== entry.id)
  const [target, setTarget] = useState(other.find(e => e.id === 'me')?.id ?? other[0]?.id)
  const partner = other.find(e => e.id === target)
  const rows = themes.map(theme => {
    const active = (e: Entry) => {
      const choice = e.choices[theme.id]
      return e.actor && only2027 && typeof choice !== 'string' && choice?.millesime_source !== '2027' ? undefined : choice
    }
    return { theme, score: partner ? overlap(active(entry), active(partner)) : null }
  })
  const scores = rows.flatMap(r => r.score === null ? [] : [r.score])
  const personal = [entry, partner].find(e => e?.id === 'me')
  const total = personal ? comparable(personal.choices, {}, themes.map(t => t.id)).chosen : rows.length
  return <Modal title={entry.label} close={close}>
    {entry.actor && <ActorName actor={entry.actor}/>}
    {partner && <label className="field">Comparer avec
      <select value={partner.id} onChange={event => setTarget(event.target.value)}>{other.map(e =>
        <option key={e.id} value={e.id}>{e.label}</option>)}</select>
    </label>}
    <p role="status">{scores.length ?
      <><strong>{num(scores.reduce((a, b) => a + b, 0) / scores.length, 1)} % en commun</strong>
        {' · '}{scores.length} {scores.length === 1 ? 'thème comparable' : 'thèmes comparables'} sur {total}
        {personal && (total === 1 ? ' choisi' : ' choisis')}</>
      : 'Aucun thème comparable'}</p>
    <small>Chaque thème comparable compte autant. Seuls les poids communs aux mêmes variantes sont additionnés,
      dans la limite de la plus petite part.</small>
    {rows.map(({ theme, score }) => <article className="pano-difference" key={theme.id}>
      <h3>{theme.id.slice(0, 2)} · {theme.title}</h3>
      <small>{score === null ? 'Comparaison indisponible' : num(score, 1) + ' % en commun'}</small>
      {[entry, ...(partner ? [partner] : [])].map(e => <div key={e.id}>
        <strong><Name entry={e}/></strong>
        <Weights entry={e} theme={theme} only2027={only2027}/>
      </div>)}
      <a href={'#theme/' + theme.id} onClick={close}>Comprendre le thème</a>
    </article>)}
  </Modal>
}

// Les étiquettes peuvent se décaler, chaque trait rejoint les coordonnées publiées.
function placeLabels(points: Points, width: number, height: number) {
  const labels: { id: string; x: number; y: number; left: number; top: number }[] = []
  const scale = (Math.min(width, height) - 36) / 100
  const anchors = Object.entries(points).map(([id, point]) => ({
    id, x: width / 2 + scale * (point.x - 50), y: height / 2 + scale * (point.y - 50),
  }))
  for (const { id, x, y } of anchors) {
    let best = Infinity, left = x, top = y
    for (let cx = 28; cx <= width - 28; cx += 8) {
      for (let cy = 26; cy <= height - 26; cy += 8) {
        const distance = (x - cx) ** 2 + (y - cy) ** 2
        if (distance >= best || labels.some(l => Math.abs(cx - l.left) < 52 && Math.abs(cy - l.top) < 46)) continue
        if (anchors.some(p => Math.abs(cx - p.x) < 30 && Math.abs(cy - p.y) < 30)) continue
        best = distance
        left = cx
        top = cy
      }
    }
    labels.push({ id, x, y, left, top })
  }
  return labels
}

function Plot({ entries, points, show }: { entries: Entry[]; points: Points; show: (entry: Entry) => void }) {
  const plot = useRef<HTMLDivElement>(null)
  const [active, highlight] = useState('')
  const [size, setSize] = useState({ width: 0, height: 0 })
  useLayoutEffect(() => {
    const observer = new ResizeObserver(([entry]) => setSize(entry.contentRect))
    observer.observe(plot.current!)
    return () => observer.disconnect()
  }, [])
  const labels = size.width >= 256 ? placeLabels(points, size.width, size.height) : []
  const visible = labels.filter(l => entries.some(e => e.id === l.id))
  return <div ref={plot} className="pano-plot" role="group" aria-label="Projection sur deux dimensions">
    <svg aria-hidden="true" width="100%" height="100%">
      {visible.map(l => <line key={l.id} x1={l.x} y1={l.y} x2={l.left} y2={l.top} stroke="var(--muted)"/>)}
      {visible.map(l => <circle key={l.id} cx={l.x} cy={l.y} r="3" fill="var(--ink)"/>)}
      {visible.filter(l => l.id === active).map(l => <g key={l.id}>
        <line x1={l.x} y1={l.y} x2={l.left} y2={l.top} stroke="var(--accent)" strokeWidth={3}/>
        <circle cx={l.x} cy={l.y} r="6" fill="var(--accent)" stroke="var(--surface)" strokeWidth={2}/>
      </g>)}
    </svg>
    {entries.map(e => {
      const pos = labels.find(l => l.id === e.id)
      if (!pos) return null
      return <button key={e.id} data-id={e.id} className={'pano-dot ' + (e.actor ? 'party' : e.id === 'me' ? 'self' : 'scenario')}
        style={{ left: pos.left, top: pos.top, color: e.actor ? 'var(--actor-ink)' : undefined,
          '--day': e.actor?.couleurs.clair, '--night': e.actor?.couleurs.sombre } as React.CSSProperties}
        onFocus={() => highlight(e.id)} onBlur={() => highlight('')}
        onPointerEnter={() => highlight(e.id)} onPointerLeave={() => highlight('')}
        aria-label={e.label} title={e.label} aria-haspopup="dialog" onClick={() => show(e)}>{e.code}</button>
    })}
  </div>
}

export function ProximityMap({ edition, pole, only2027, actors }: {
  edition: Political; pole: string; only2027: boolean; actors: Actor[]
}) {
  const { mix } = usePolitics()
  const [detail, show] = useState<Entry>()
  const [actorsOnly, setActorsOnly] = useState(false)
  const themes = data.themes.filter(t => !pole || t.pole === pole)
  const hasActorsOnly = !!edition.framesActorsOnly?.[pole]?.[only2027 ? '2027' : 'all']
  const effectiveActorsOnly = actorsOnly && hasActorsOnly
  const frameSource = effectiveActorsOnly ? edition.framesActorsOnly : edition.frames
  const frame = frameSource?.[pole]?.[only2027 ? '2027' : 'all']
  const diag = frame?.diagnostics
  const points = projection(edition, pole, only2027, mix, effectiveActorsOnly)
  const entries: Entry[] = [
    ...actors.map(actor => ({ id: actor.id, label: actor.nom, code: actor.repere_texte,
      actor, choices: edition.positions[actor.id] })),
    ...data.programs.map((program, i) => ({ id: 'P' + (i + 1), code: 'P' + (i + 1),
      label: program.name, choices: program.selection })),
    { id: 'me', code: 'Moi', label: 'Ma sélection', choices: mix },
  ]
  const available = entries.filter(e => points[e.id])
  return <section className="pano-map">
    <p>Les points rapprochés indiquent des choix similaires. La projection sur deux dimensions peut déformer
      les distances. Ouvrez un point ou son nom dans la liste pour vérifier les accords et les écarts thème par thème.</p>
    {edition.framesActorsOnly && <div className="pano-tools">
      <label className="check">
        <input type="checkbox" checked={effectiveActorsOnly} disabled={!hasActorsOnly}
          onChange={e => setActorsOnly(e.target.checked)}/>
        ACP sur acteurs seuls (P1–P4 projetés en individus supplémentaires)
      </label>
    </div>}
    <details><summary>Méthode de projection et diagnostics ACP (R7)</summary>
      <p>Une analyse en composantes principales (ACP) calculée en Python place les partis et les scénarios
        selon les distances euclidiennes entre leurs poids de variantes (4 à 6 dimensions par thème).
        Les poids restent exprimés sur 100, sans renormalisation et sans présumer qu’un hybride se situe au centre.</p>
      <p>Pour un thème absent, hors filtre ou sans variante couverte, la contribution centrée est nulle.
        La couverture compte les thèmes avec au moins une variante. Un point exige au moins un thème couvert.</p>
      {diag && <p>Diagnostics du repère actif ({diag.mode === 'acteurs_seuls_p_supp' ? 'acteurs seuls, P1–P4 supplémentaires' : 'conjoint P1–P4 + acteurs'}) · Variance expliquée 2D : <b>{num(diag.variance_expliquee_2d_pct, 1)} %</b>
        {' '}(axe 1 : {num(diag.variance_expliquee_pc1_pct, 1)} %, axe 2 : {num(diag.variance_expliquee_pc2_pct, 1)} %)
        {' · '}Inertie P1–P4 : <b>{num(diag.part_inertie_p1_p4_pct, 1)} %</b> vs acteurs : <b>{num(diag.part_inertie_acteurs_pct, 1)} %</b>
        {diag.ratio_sigma2_sigma3 != null && <> · σ₂/σ₃ = <b>{num(diag.ratio_sigma2_sigma3, 3)}</b></>}.</p>}
      <p>Les deux axes qui conservent le plus de variation sont orientés de manière déterministe.
        Le pôle et le millésime déterminent le repère. Masquer un parti conserve ses coordonnées.
        Votre sélection utilise les mêmes moyennes et les mêmes axes. La projection 2D reste strictement
        dissociée des calculs de recouvrement de la Boussole.</p>
    </details>
    {!Object.keys(points).length ? <p className="notice">Projection indisponible pour ce périmètre.</p> :
      <div className="pano-atlas">
        <div>
          <div className="pano-symbols"><span>○ Partis</span><span>□ Scénarios</span><span>◇ Ma sélection</span></div>
          <Plot entries={available} points={points} show={show}/>
          {!points.me && <p className="notice">Votre sélection ne couvre aucune variante de ce périmètre.
            {' '}<a href="#programme">Compléter mon programme et consulter la boussole</a></p>}
        </div>
        <div className="pano-list">
          <small>Thèmes couverts sur le périmètre ou sur vos choix</small>
          {entries.map(e => <button key={e.id} data-id={e.id} disabled={!points[e.id]}
            onClick={() => show(e)} aria-haspopup="dialog">
            <span><Name entry={e}/></span>
            <small>{coverage(e, themes, only2027, points)}</small>
          </button>)}
        </div>
      </div>}
    {detail && <PointDetail entry={detail} entries={available} themes={themes} only2027={only2027} close={() => show(undefined)}/>}
  </section>
}
