import { useMemo, useRef, useState, type KeyboardEvent } from 'react'
import { Modal, PoleMark, ThemeLink, ThemeSelect, data, themeById, themesIn, useNarrow, variantNames } from './shared'
import { kinds, kindNames } from './engine'
import type { Edge, Kind, Relations } from './types'
import './graph.css'

const labels: Record<Kind, string> = { conflit: 'Conflit bloquant', tension: 'Tension', synergie: 'Synergie' }
const pageSize = 20
const number = (value: number) => value.toLocaleString('fr-FR')
const themeTitle = (id: string) => themeById[id]?.title ?? id

type Link = { id: string; edge: Edge; prerequisite: boolean }
type Bundle = { id: string; left: string; right: string; kind: Kind; links: Link[] }
type Point = { x: number; y: number }
type Chosen = { links: Link[]; index: number }

const center = { x: 352, y: 257 }
const radius = { x: 281, y: 209 }
const nodeRadius = 22
const polar = (angle: number): Point => ({
  x: center.x + radius.x * Math.cos(angle),
  y: center.y + radius.y * Math.sin(angle),
})
const positions = new Map<string, Point>()
const sectors = data.poles.map((pole, i) => {
  const themes = themesIn(pole)
  const start = -Math.PI + i * Math.PI / 2
  const end = start + Math.PI / 2
  themes.forEach((theme, j) => {
    positions.set(theme.id, polar(start + (j + .5) / themes.length * (end - start)))
  })
  return { pole, start: polar(start + .045), end: polar(end - .045) }
})

function advance(from: Point, toward: Point, distance: number): Point {
  const length = Math.hypot(toward.x - from.x, toward.y - from.y) || 1
  return { x: from.x + (toward.x - from.x) * distance / length,
    y: from.y + (toward.y - from.y) * distance / length }
}

function edgePath(bundle: Bundle) {
  const from = positions.get(bundle.left)!
  const to = positions.get(bundle.right)!
  if (bundle.left === bundle.right) {
    return {
      path: `M ${from.x - 12} ${from.y + 16} c -48 44 48 44 24 0`,
      midpoint: { x: from.x, y: from.y + 49 },
    }
  }
  const length = Math.hypot(to.x - from.x, to.y - from.y)
  const bend = 12 + length * .09 + kinds.indexOf(bundle.kind) * 17
  const curve = (offset: number) => {
    const control = {
      x: (from.x + to.x) / 2 - (to.y - from.y) / length * offset,
      y: (from.y + to.y) / 2 + (to.x - from.x) / length * offset,
    }
    const start = advance(from, control, nodeRadius + 2)
    const end = advance(to, control, nodeRadius + 5)
    const midpoint = { x: (start.x + 2 * control.x + end.x) / 4, y: (start.y + 2 * control.y + end.y) / 4 }
    const path = `M ${start.x} ${start.y} Q ${control.x} ${control.y} ${end.x} ${end.y}`
    return { path, midpoint }
  }
  // Garder le bouton central hors des nœuds, y compris pour deux thèmes voisins.
  for (const offset of [bend, -bend, 70, -70, 110, -110]) {
    const candidate = curve(offset)
    const { x, y } = candidate.midpoint
    if (x > 34 && x < 670 && y > 14 && y < 500 &&
        [...positions.values()].every(p => Math.hypot(p.x - x, p.y - y) > 39)) return candidate
  }
  return curve(bend)
}

function activate(event: KeyboardEvent<SVGElement>, action: () => void) {
  if (event.key === 'Enter' || event.key === ' ') {
    event.preventDefault()
    action()
  }
}

function VariantLabel({ id, empty }: { id: string; empty: string }) {
  return id ? <>{variantNames[id] ?? 'Variante indisponible'}</> : <>{empty}</>
}

function DossierLink({ id }: { id: string }) {
  return themeById[id] ? <ThemeLink theme={themeById[id]} /> : <span>{id}</span>
}

function Nature({ kind, prerequisite = false }: { kind: Kind; prerequisite?: boolean }) {
  return <span className={`graph-nature ${prerequisite ? 'prerequisite' : kind}`}>
    <span aria-hidden="true" className="graph-symbol" />
    {prerequisite ? 'Choix requis' : labels[kind]}
  </span>
}

function LinkList({ links, page, setPage, open, name }: {
  links: Link[]; page: number; setPage: (page: number) => void; open: (links: Link[], origin: HTMLElement | SVGElement) => void
  name: string
}) {
  const pages = Math.ceil(links.length / pageSize)
  const current = Math.min(page, Math.max(0, pages - 1))
  const start = current * pageSize
  const heading = useRef<HTMLDivElement>(null)
  const move = (next: number) => {
    setPage(next)
    heading.current?.focus()
  }
  return <>
    <div className="graph-list-meta" ref={heading} tabIndex={-1} aria-live="polite">
      {links.length ? `${number(start + 1)}–${number(Math.min(start + pageSize, links.length))} sur ${number(links.length)}` : 'Aucun lien pour ces filtres'}
    </div>
    <ul className="graph-link-list" aria-label={name}>
      {links.slice(start, start + pageSize).map(link => {
        const { edge } = link
        return <li key={link.id}>
          <button type="button" className="graph-link-row" data-edge={link.id}
            aria-haspopup="dialog" onClick={event => open([link], event.currentTarget)}>
            <span className="graph-row-pair">
              <span>{edge.left.slice(0, 2)} · {themeTitle(edge.left)}</span>
              <span className="graph-arrow" aria-label="vers">→</span>
              <span>{edge.right.slice(0, 2)} · {themeTitle(edge.right)}</span>
            </span>
            <span className="graph-row-variants">
              {variantNames[edge.a] ?? edge.a} → {edge.b ? variantNames[edge.b] ?? edge.b : link.prerequisite ? 'Choix du thème requis' : 'Thème entier'}
            </span>
            <span className="graph-row-meta">
              <Nature kind={edge.kind} prerequisite={link.prerequisite} />
              <span>{edge.origin}{edge.resource ? ` · ${edge.resource}` : ''}</span>
              <span className="graph-row-open" aria-hidden="true">Lire ↗</span>
            </span>
          </button>
        </li>
      })}
    </ul>
    {pages > 1 && <div className="graph-pagination" aria-label={`Pagination — ${name}`}>
      <button type="button" disabled={current === 0} onClick={() => move(current - 1)}>← Précédent</button>
      <span>Page {current + 1} / {pages}</span>
      <button type="button" disabled={current + 1 >= pages} onClick={() => move(current + 1)}>Suivant →</button>
    </div>}
  </>
}

export function Graph({ relations }: { relations: Relations }) {
  const mobile = useNarrow(700)
  const initialLimit = mobile ? 6 : 12
  const [pole, setPole] = useState('')
  const [theme, setTheme] = useState('')
  const [kind, setKind] = useState<Kind | ''>('')
  const [allBundles, setAllBundles] = useState(false)
  const [zoom, setZoom] = useState(false)
  const [showIndex, setShowIndex] = useState(false)
  const [page, setPage] = useState(0)
  const [requiredPage, setRequiredPage] = useState(0)
  const [chosen, setChosen] = useState<Chosen | null>(null)
  const opener = useRef<HTMLElement | SVGElement | null>(null)
  const links = useMemo(() => relations.edges.map((edge, index): Link =>
    ({ edge, id: `relation-${index}`, prerequisite: false })), [relations])
  const prerequisites = useMemo(() => relations.required.map((edge, index): Link =>
    ({ edge, id: `prerequisite-${index}`, prerequisite: true })), [relations])
  const matches = (link: Link) => {
    const { edge } = link
    return (!kind || edge.kind === kind)
      && (!theme || edge.left === theme || edge.right === theme)
      && (!pole || themeById[edge.left]?.pole === pole || themeById[edge.right]?.pole === pole)
  }
  const filtered = links.filter(matches)
  const filteredRequired = prerequisites.filter(matches)
  const bundled = new Map<string, Bundle>()
  for (const link of filtered) {
    const { left, right, kind } = link.edge
    if (!positions.has(left) || !positions.has(right)) continue
    const id = `${left}:${right}:${kind}`
    if (!bundled.has(id)) bundled.set(id, { id, left, right, kind, links: [] })
    bundled.get(id)!.links.push(link)
  }
  const bundles = [...bundled.values()].sort((a, b) => b.links.length - a.links.length || a.id.localeCompare(b.id))
  const activeKinds = kinds.filter(nature => bundles.some(bundle => bundle.kind === nature))
  const initialBundles = activeKinds.flatMap(nature => bundles.filter(bundle => bundle.kind === nature)
    .slice(0, Math.floor(initialLimit / activeKinds.length)))
  const remaining = bundles.filter(bundle => !initialBundles.includes(bundle)).slice(0, initialLimit - initialBundles.length)
  const visible = allBundles ? bundles : [...initialBundles, ...remaining]
  const drawn = [...visible].reverse().map(bundle => ({
    bundle, ...edgePath(bundle),
    description: `${themeTitle(bundle.left)} vers ${themeTitle(bundle.right)} · ${labels[bundle.kind]} · ${bundle.links.length} relation(s)`,
  }))
  const activeThemes = new Set(filtered.flatMap(({ edge }) => [edge.left, edge.right]))
  const hasFilters = !!(pole || theme || kind)
  const available = !!(links.length || prerequisites.length || data.ready)

  const changeFilter = (update: () => void) => {
    update()
    setPage(0)
    setRequiredPage(0)
  }
  const reset = () => {
    changeFilter(() => {
      setPole('')
      setTheme('')
      setKind('')
    })
    setAllBundles(false)
    setZoom(false)
  }
  const toggleTheme = (id: string) => changeFilter(() => setTheme(previous => previous === id ? '' : id))
  const open = (items: Link[], origin: HTMLElement | SVGElement) => {
    opener.current = origin
    setChosen({ links: items, index: 0 })
  }
  const close = () => {
    setChosen(null)
    requestAnimationFrame(() => opener.current?.focus())
  }
  const selected = chosen?.links[chosen.index]
  const list = <>
    {available && filtered.length > 0 && <section className="graph-relation-list" aria-labelledby="graph-list-title">
      <h2 id="graph-list-title">Liste des relations</h2>
      <LinkList links={filtered} page={page} setPage={setPage} open={open} name="Relations entre thèmes" />
    </section>}
    {filteredRequired.length > 0 && <details className="graph-prerequisites">
      <summary>Prérequis de sélection ({number(filteredRequired.length)})</summary>
      <p>Ces conditions se déclenchent si le thème cible n’a pas de variante retenue. Elles sont distinctes des conflits entre variantes.</p>
      <LinkList links={filteredRequired} page={requiredPage} setPage={setRequiredPage} open={open} name="Prérequis de sélection" />
    </details>}
  </>
  return <section data-view="graph" className="vf-graph">
    {data.ready ? data.draft && <p className="notice">Provisoire · Les relations peuvent évoluer.</p>
      : <p className="notice">Matrice consolidée indisponible. Les liens extraits des manifestes restent consultables lorsqu’ils sont disponibles.</p>}
    <div className="graph-overview" aria-label="Relations disponibles du corpus">
      <div className="graph-overview-total">
        <strong>{available ? number(links.length) : '—'}</strong>
        <span>Relations</span>
      </div>
      {kinds.map(nature => <div key={nature} className={`graph-overview-count ${nature}`}>
        <strong>{available ? number(links.filter(({ edge }) => edge.kind === nature).length) : '—'}</strong>
        <span><span className="graph-symbol" aria-hidden="true" />{kindNames[nature]}</span>
      </div>)}
    </div>
    <section className="graph-filters" aria-label="Filtres des relations">
      <div className="graph-filter-grid">
        <label>Pôle
          <select aria-label="Pôle" value={pole} onChange={event => changeFilter(() => setPole(event.target.value))}>
            <option value="">Tous les pôles</option>
            {data.poles.map(value => <option key={value} value={value}>{value}</option>)}
          </select>
        </label>
        <label>Thème
          <ThemeSelect global value={theme} onChange={value => changeFilter(() => setTheme(value))} />
        </label>
        <label>Nature de relation
          <select aria-label="Nature" value={kind} onChange={event => changeFilter(() => setKind(event.target.value as Kind | ''))}>
            <option value="">Toutes les natures</option>
            {kinds.map(value => <option key={value} value={value}>{kindNames[value]}</option>)}
          </select>
        </label>
        <button type="button" className="plain graph-reset" onClick={reset} disabled={!hasFilters && !allBundles}>Réinitialiser</button>
      </div>
    </section>
    <div className="graph-result-line" role="status">
      <strong>{available ? `${number(filtered.length)} relation${filtered.length === 1 ? '' : 's'}` : 'Analyse indisponible'}</strong>
      {available && <span> · {number(activeThemes.size)} thème{activeThemes.size === 1 ? '' : 's'} concerné{activeThemes.size === 1 ? '' : 's'} · {filteredRequired.length} prérequis</span>}
    </div>
    {!available && <p className="notice">Les données relationnelles du corpus sont indisponibles.</p>}
    {available && filtered.length === 0 && filteredRequired.length === 0 && <p className="graph-empty">Aucun lien pour ces filtres. {hasFilters && <button className="plain" onClick={reset}>Voir toutes les relations</button>}</p>}
    {mobile && list}
    {available && filtered.length > 0 && <div className={`graph-map ${allBundles && bundles.length > 30 ? 'is-dense' : ''}`}>
      <div className="graph-map-heading">
        <div>
          <h2>Réseau sectoriel</h2>
          <p>{number(visible.length)} sur {number(bundles.length)} faisceaux{!allBundles && bundles.length > initialLimit ? ' · Principaux par nature' : ''}</p>
        </div>
        <div className="graph-map-tools">
          {bundles.length > initialLimit && <button type="button" className="plain graph-show-all"
            onClick={() => setAllBundles(value => !value)}>
            {allBundles ? `Limiter à ${initialLimit}` : 'Tout afficher'}
          </button>}
          <button type="button" className="plain graph-zoom" aria-pressed={zoom} onClick={() => setZoom(value => !value)}>
            {zoom ? 'Réduire −' : 'Zoom +'}
          </button>
        </div>
      </div>
      <div className="graph-map-inner">
        <div className="graph-drawing">
          <div className={`graph-svg-scroll ${zoom ? 'zoomed' : ''}`}
            role={zoom ? 'region' : undefined} aria-label={zoom ? 'Carte agrandie, défilement horizontal' : undefined} tabIndex={zoom ? 0 : undefined}>
          <svg className="graph-svg" viewBox={mobile ? '20 0 664 514' : '0 0 704 514'} role="group" aria-labelledby="graph-svg-title graph-svg-description">
            <title id="graph-svg-title">Réseau des thèmes politiques</title>
            <desc id="graph-svg-description">Les cercles représentent les thèmes. Les flèches regroupent les relations de même origine, cible et nature. Sélectionnez une flèche pour en lire les détails.</desc>
            <defs>{kinds.map(value => <marker key={value} id={`graph-head-${value}`}
              viewBox="0 0 7 7" markerWidth={mobile ? 12 : 7} markerHeight={mobile ? 12 : 7} refX="6" refY="3.5" orient="auto" markerUnits="userSpaceOnUse">
              <path className={`graph-head ${value}`} d="M0,0 L7,3.5 L0,7 Z" />
            </marker>)}</defs>
            {sectors.map(({ pole: sector, start, end }) =>
              <path key={sector} className="graph-sector"
                d={`M ${start.x} ${start.y} A ${radius.x} ${radius.y} 0 0 1 ${end.x} ${end.y}`} />)}
            {drawn.map(({ bundle, path, description }) =>
              <g key={bundle.id} className={`graph-bundle ${bundle.kind}`} aria-hidden="true"
                onClick={() => {
                  const target = document.getElementById(`graph-bundle-${bundle.id}`)
                  if (target instanceof SVGElement) open(bundle.links, target)
                }}>
                <title>{description}</title>
                <path d={path} className="graph-edge-target" />
                <path d={path} className="graph-edge-line"
                  style={{ strokeWidth: Math.min(4.5, 1 + .5 * Math.sqrt(bundle.links.length)) }}
                  markerEnd={`url(#graph-head-${bundle.kind})`} />
              </g>)}
            {drawn.map(({ bundle, midpoint, description }) =>
              <circle key={bundle.id} className={`graph-edge-control ${bundle.kind}`}
                id={`graph-bundle-${bundle.id}`} cx={midpoint.x} cy={midpoint.y} r={8}
                data-edge={bundle.id} role="button" tabIndex={0} aria-label={description} aria-haspopup="dialog"
                onClick={event => open(bundle.links, event.currentTarget)}
                onKeyDown={event => activate(event, () => open(bundle.links, event.currentTarget))}>
                <title>{description}</title>
              </circle>)}
            {data.themes.map(item => {
              const position = positions.get(item.id)!
              const active = activeThemes.has(item.id)
              return <g key={item.id} className={`graph-node ${active ? '' : 'inactive'} ${theme === item.id ? 'selected' : ''}`}
                transform={`translate(${position.x},${position.y})`} role="button" tabIndex={0}
                aria-label={`Filtrer par ${item.title}`} aria-pressed={theme === item.id}
                onClick={() => toggleTheme(item.id)} onKeyDown={event => activate(event, () => toggleTheme(item.id))}>
                <title>{item.title}</title>
                <circle r={nodeRadius} />
                <text dy=".35em" textAnchor="middle">{item.id.slice(0, 2)}</text>
              </g>
            })}
          </svg>
          </div>
          <div className="graph-legend">
            {kinds.map(value => <span key={value}><i className={`graph-legend-line ${value}`} aria-hidden="true" />{labels[value]}</span>)}
          </div>
          <p className="graph-caption">Chaque faisceau réunit les relations de même sens et de même nature. Sélectionnez une flèche pour les lire. Les filtres de pôle et de thème sélectionnent les liens en origine ou en cible.</p>
        </div>
        <button type="button" className="plain graph-index-toggle" aria-expanded={showIndex} aria-controls="graph-index"
          onClick={() => setShowIndex(value => !value)}>{showIndex ? 'Replier l’index des thèmes' : 'Afficher l’index des thèmes'}</button>
        <aside id="graph-index" className={`graph-index ${showIndex ? 'expanded' : ''}`} aria-label="Index des nœuds par pôle">
          {data.poles.map(item => <section key={item}>
            <h3><PoleMark pole={item} />{item}</h3>
            <ul>{themesIn(item).map(entry => <li key={entry.id}>
              <button type="button" className={`plain graph-index-theme ${theme === entry.id ? 'selected' : ''}`}
                aria-pressed={theme === entry.id} onClick={() => toggleTheme(entry.id)}>
                <span>{entry.id.slice(0, 2)}</span><span>{entry.title}</span>
              </button>
            </li>)}</ul>
          </section>)}
        </aside>
      </div>
    </div>}
    {!mobile && list}
    {selected && <Modal title="Détail de la relation" close={close}>
        <Nature kind={selected.edge.kind} prerequisite={selected.prerequisite} />
        <div className="graph-detail-pair">
          <section><div className="kicker">Origine</div>
            <h3><DossierLink id={selected.edge.left} /></h3>
            <p><VariantLabel id={selected.edge.a} empty="Thème entier" /></p>
          </section>
          <span aria-hidden="true" className="graph-detail-arrow">→</span>
          <section><div className="kicker">Cible</div>
            <h3><DossierLink id={selected.edge.right} /></h3>
            <p><VariantLabel id={selected.edge.b} empty={selected.prerequisite ? 'Choix du thème requis' : 'Thème entier'} /></p>
          </section>
        </div>
        <h3>Explication</h3>
        <p className="graph-detail-text">{selected.edge.detail || 'Explication indisponible'}</p>
        <dl className="graph-detail-source">
          <div><dt>Origine dans le corpus</dt><dd>{selected.edge.origin || 'Indisponible'}</dd></div>
          {selected.edge.resource && <div><dt>Ressource commune</dt><dd>{selected.edge.resource}</dd></div>}
        </dl>
        {chosen && chosen.links.length > 1 && <div className="graph-pagination">
          <button disabled={chosen.index === 0} onClick={() => setChosen({ ...chosen, index: chosen.index - 1 })}>← Précédente</button>
          <span aria-live="polite">Relation {chosen.index + 1} / {chosen.links.length}</span>
          <button disabled={chosen.index + 1 >= chosen.links.length} onClick={() => setChosen({ ...chosen, index: chosen.index + 1 })}>Suivante →</button>
        </div>}
    </Modal>}
  </section>
}
