import { useEffect, useRef, useState, type ReactNode } from 'react'
import catalog from './generated/catalog.json'
import type { Budget, Catalog, Coverage, Source, Theme, Verdict } from './types'
import { flowNames, levels } from './engine'

export const data = catalog as Catalog
export const themeById = Object.fromEntries(data.themes.map(t => [t.id, t]))
export const variantNames = Object.fromEntries(data.themes.flatMap(t => t.options.map(o => [o.id, o.name])))
export const themesIn = (pole: string) => data.themes.filter(t => t.pole === pole)
export const num = (x: number, precision = 2) => x.toLocaleString('fr-FR', { minimumFractionDigits: precision, maximumFractionDigits: precision })
export const amount = (x: number) => x.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 9, signDisplay: 'exceptZero' })
export const roundedAmount = (x: number) => x.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2, signDisplay: 'exceptZero' })
export const rate = (http: Coverage) => http.taux == null ? 'Non mesuré' : num(100 * http.taux, 1) + ' %'
export const clean = (key: string) => key.replaceAll('_', ' ')
export const verdicts = { SOLID: 'Solide', A_RENFORCER: 'À renforcer', A_REFAIRE: 'À refaire' }
export const go = (path: string) => { window.location.hash = path }
export function useNarrow(width = 720) {
  const query = `(max-width: ${width}px)`
  const [narrow, set] = useState(() => matchMedia(query).matches)
  useEffect(() => {
    const media = matchMedia(query)
    const update = () => set(media.matches)
    update()
    media.addEventListener('change', update)
    return () => media.removeEventListener('change', update)
  }, [query])
  return narrow
}
export function Badge({ value }: { value: Verdict }) {
  return <span className={'badge ' + value} title={value}>{verdicts[value]}</span>
}
export function PoleMark({ pole }: { pole: string }) {
  const paths = [
    'M3 19h18M5 15v-4h3v4M11 15V7h3v8m3 0V3h3v12',
    'M4 20 17 7M7 17C0 7 11 4 21 3c-1 12-4 18-14 14Z',
    'M2 9 12 3l10 6H2Zm2 11h16M6 12v5m6-5v5m6-5v5',
    'M3 5q6-1 9 2 3-3 9-2v14q-5-1-9 2-4-3-9-2V5Zm9 2v14',
  ]
  return <svg className="pole-mark" viewBox="0 0 24 24" aria-hidden="true"><path d={paths[data.poles.indexOf(pole)]}/></svg>
}

export function Heading({ kicker, children, description }: { kicker: string; children: ReactNode; description?: string }) {
  return <header className="heading"><div className="kicker">{kicker}</div><h1>{children}</h1>
    {description && <p>{description}</p>}</header>
}

export function Reference({ source }: { source: Source }) {
  return source.url && /^https?:\/\//i.test(source.url)
    ? <a href={source.url} target="_blank" rel="noreferrer">{source.source}&nbsp;↗</a>
    : <span>{source.source}</span>
}

export function BudgetTable({ value }: { value: Budget }) {
  const keys = Object.keys(flowNames) as (keyof Budget)[]
  const precise = keys.some(k => levels.some(l => amount(value[k][l]) !== roundedAmount(value[k][l])))
  return <div className="budget-table" role="region" aria-label="Budget en milliards d’euros">
    <table><thead><tr><th>Md€ / an</th><th>Min.</th><th>Central</th><th>Max.</th></tr></thead>
      <tbody>{keys.map(k =>
        <tr key={k}><th scope="row">{flowNames[k]}</th>{levels.map(l =>
          <td key={l} title={amount(value[k][l])} className={l === 'central' ? 'strong' : ''}>{roundedAmount(value[k][l])}</td>)}</tr>)}</tbody>
    </table>
    {precise && <details><summary>Montants sans arrondi</summary>
      {keys.map(k => <p key={k}><b>{flowNames[k]}</b><br/>
        Min. {amount(value[k].min)} · Central {amount(value[k].central)} · Max. {amount(value[k].max)}
      </p>)}
    </details>}
  </div>
}

export function Draft() {
  if (!data.ready) return <p className="notice">Synthèse indisponible. Les corrections et les scénarios requièrent les fichiers consolidés.</p>
  return data.draft ? <p className="notice">Synthèse de travail · Les scénarios et les arbitrages restent provisoires.</p> : null
}

export function Modal({ title, children, close }: { title: string; children: ReactNode; close: () => void }) {
  const ref = useRef<HTMLDialogElement>(null)
  useEffect(() => {
    const node = ref.current!
    node.showModal()
    return () => node.close()
  }, [])
  return <dialog ref={ref} aria-label={title} onCancel={close}
    onClick={e => { if (e.target === e.currentTarget) close() }}>
    <div className="drawer-inner"><div className="drawer-title"><h2>{title}</h2>
      <button className="plain" aria-label="Fermer" onClick={close}>Fermer ×</button></div>{children}</div>
  </dialog>
}

export function ThemeSelect({ value, onChange, global = false }: { value: string; onChange: (tid:string) => void; global?: boolean }) {
  return <select value={value} aria-label="Thème" onChange={e => onChange(e.target.value)}>
    {global && <option value="">Tous les thèmes</option>}
    {data.poles.map(pole => <optgroup label={pole} key={pole}>
      {themesIn(pole).map(t => <option key={t.id} value={t.id}>{t.id.slice(0, 2)} · {t.title}</option>)}
    </optgroup>)}
  </select>
}

const cache = new Map<string, unknown>()
export function Resource<T>({ file, children }: { file: string; children: (value: T) => ReactNode }) {
  const [version, retry] = useState(0)
  const [failed, setFailed] = useState('')
  const [ready, setReady] = useState('')
  useEffect(() => {
    if (cache.has(file)) return
    const controller = new AbortController()
    fetch('./data/' + file + '.json', { signal: controller.signal }).then(response => {
      if (!response.ok) throw new Error(String(response.status))
      return response.json()
    }).then(payload => {
      if (!controller.signal.aborted) {
        cache.set(file, payload)
        setReady(file)
      }
    }).catch(() => { if (!controller.signal.aborted) setFailed(file) })
    return () => controller.abort()
  }, [file, version])
  if (cache.has(file) || ready === file) return <>{children(cache.get(file) as T)}</>
  if (failed === file) return <div role="alert">Lecture impossible de {file}.json. <button onClick={() => {
    setFailed(''); retry(v => v + 1)
  }}>Réessayer</button></div>
  return <p role="status">Chargement…</p>
}

export function ThemeLink({ theme }: { theme: Theme }) {
  return <a href={'#theme/' + theme.id}>{theme.id.slice(0, 2)} · {theme.title}</a>
}
