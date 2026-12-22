import { createRoot } from 'react-dom/client'
import { useEffect, useLayoutEffect, useRef, useState } from 'react'
import './styles.css'
import { Cockpit } from './Cockpit'
import { Reader } from './Reader'
import { Configurator } from './Configurator'
import { Compare } from './Compare'
import { Graph } from './Graph'
import type { Comparison, Relations, Selection, Topic } from './types'
import { data, go, Resource, themeById } from './shared'

const pages = [
  ['cockpit', 'Cockpit & Qualité'], ['theme', 'Lecteur'], ['programme', 'Programme à la carte'],
  ['comparaison', 'Comparaison'], ['carte', 'Interdépendances'],
]
function readRoute() {
  const [key, theme] = location.hash.slice(1).split('/')
  return { page: pages.some(([k]) => k === key) ? key : 'cockpit', theme }
}

function App() {
  const [route, setRoute] = useState(readRoute)
  const [last, remember] = useState(data.themes[0].id)
  const [selection, select] = useState<Selection>({})
  const [filter, setFilter] = useState(false)
  const [menu, showMenu] = useState(false)
  const [dark, setDark] = useState(() => localStorage.getItem('vf-mode') === 'sombre')
  const lastScroll = useRef(0)
  const button = useRef<HTMLButtonElement>(null)
  const theme = themeById[route.theme] ?? themeById[last] ?? data.themes[0]
  const current = pages.find(([id]) => id === route.page)![1]
  useLayoutEffect(() => {
    document.documentElement.dataset.mode = dark ? 'dark' : 'light'
    localStorage.setItem('vf-mode', dark ? 'sombre' : 'clair')
  }, [dark])
  useEffect(() => {
    history.scrollRestoration = 'manual'
    function navigate() {
      if (route.page === 'cockpit') lastScroll.current = scrollY
      setRoute(readRoute())
      showMenu(false)
    }
    const escape = (e: KeyboardEvent) => { if (menu && e.key === 'Escape') { showMenu(false); button.current?.focus() } }
    window.addEventListener('hashchange', navigate)
    document.addEventListener('keydown', escape)
    return () => {
      window.removeEventListener('hashchange', navigate)
      document.removeEventListener('keydown', escape)
    }
  }, [route, menu])
  useLayoutEffect(() => {
    if (route.page === 'theme') remember(theme.id)
    document.title = (route.page === 'theme' ? theme.title : current) + ' · Vision France'
    document.getElementById('main')?.focus({ preventScroll: true })
    window.scrollTo(0, route.page === 'cockpit' ? lastScroll.current : 0)
  }, [route, current, theme])
  return <>
    <a className="skip" href="#main" onClick={e => { e.preventDefault(); document.getElementById('main')?.focus() }}>Aller au contenu</a>
    <header className="masthead">
      <div className="mast-inner">
        <a className="brand" href="#cockpit" onClick={() => showMenu(false)}><i aria-hidden="true"/>Vision France</a>
        <button ref={button} className="menu plain" aria-controls="navigation" aria-expanded={menu} onClick={() => showMenu(!menu)}>
          {menu ? 'Fermer ×' : 'Menu ☰'}</button>
        <nav id="navigation" className={menu ? 'opened' : ''} aria-label="Navigation principale">
          {pages.map(([id, name]) => <a key={id} href={id === 'theme' ? '#theme/' + last : '#' + id}
            onClick={() => showMenu(false)} aria-current={route.page === id ? 'page' : undefined}>{name}</a>)}
        </nav>
        <button className="mode" title={dark ? 'Mode clair' : 'Mode sombre'} aria-label={dark ? 'Mode clair' : 'Mode sombre'}
          onClick={() => setDark(!dark)}>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" aria-hidden="true">
            {dark ? <><circle cx="12" cy="12" r="4"/><path d="M12 1v4m0 14v4M1 12h4m14 0h4M4 4l3 3m10 10 3 3M4 20l3-3M17 7l3-3"/></>
              : <path d="M20.5 14.8A9 9 0 0 1 9.2 3.5a9 9 0 1 0 11.3 11.3Z"/>}
          </svg>
        </button>
      </div>
    </header>
    <main id="main" tabIndex={-1}>
      {route.page === 'cockpit' && <Cockpit only={filter} filter={setFilter}/>}
      {route.page === 'theme' && <Resource<Topic> file={theme.id} key={theme.id}>{topic =>
        <Reader topic={topic} theme={theme} chosen={selection[theme.id]} choose={vid => select({ ...selection, [theme.id]: vid })}/>
      }</Resource>}
      {route.page === 'programme' && <Resource<Relations> file="relations">{relations =>
        <Configurator selection={selection} setSelection={select} relations={relations}/>
      }</Resource>}
      {route.page === 'comparaison' && <Resource<Comparison> file="comparison">{comparison =>
        <Compare comparison={comparison} load={id => {
          const p = data.programs.find(p => p.id === id)
          if (p) { select(p.selection); go('programme') }
        }}/>
      }</Resource>}
      {route.page === 'carte' && <Resource<Relations> file="relations">{relations => <Graph relations={relations}/>}</Resource>}
    </main>
    <footer><span>Vision France · 2027–2037</span><button className="plain" onClick={() => window.scrollTo(0, 0)}>Haut de page ↑</button></footer>
  </>
}

createRoot(document.getElementById('root')!).render(<App/>)
