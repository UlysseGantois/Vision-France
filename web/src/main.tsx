import { createRoot } from 'react-dom/client'
import { Activity, useEffect, useLayoutEffect, useRef, useState } from 'react'
import './styles.css'
import './home.css'
import { Method } from './Cockpit'
import { Themes } from './Themes'
import { Reader } from './Reader'
import { Configurator } from './Configurator'
import { Compare } from './Compare'
import { UnitProvider } from './Amounts'
import type { Comparison, Relations, Selection } from './types'
import { data, go, Resource, themeById } from './shared'

const pages = {
  accueil: 'Accueil', themes: 'Thèmes', comparaison: 'Comparer',
  programme: 'Mon programme', methode: 'Méthode & Audit',
}
type Page = keyof typeof pages | 'theme' | 'introuvable'
type Route = { page: Page; section?: string; target?: string }
type Visit = {
  route: Route; previous?: Visit; trigger?: HTMLElement; position: number
}

function parse(path: string): Route {
  const [page, section, target, extra] = path.split('/')
  const missing: Route = { page: 'introuvable' }
  if (extra !== undefined || section === '' || target === '') return missing
  if (!section && Object.hasOwn(pages, page)) return { page: page as Page }
  if (page === 'theme' && Object.hasOwn(themeById, section) &&
      (!target || themeById[section].options.some(option => option.id === target))) {
    return { page, section, target }
  }
  if (page === 'programme' && !target && Object.hasOwn(themeById, section)) return { page, section }
  if (page === 'comparaison' && section === 'stress-test' &&
      (!target || data.programs.some(program => program.id === target))) return { page, section, target }
  if (page === 'methode' && ['audit', 'interdependances', 'calcul', 'profil', 'sources'].includes(section) &&
      (!target || section === 'audit' && Object.hasOwn(themeById, target))) return { page, section, target }
  return missing
}

function readRoute(last?: string) {
  const path = location.hash.slice(1)
  let canonical = path || 'accueil'
  if (path === 'theme') canonical = last ? 'theme/' + last : 'themes'
  if (path === 'cockpit') canonical = 'methode/audit'
  if (path === 'carte') canonical = 'methode/interdependances'
  if (canonical !== path) history.replaceState(history.state, '', '#' + canonical)
  return parse(canonical)
}

function title(route: Route) {
  if (route.page === 'introuvable') return 'Page introuvable'
  if (route.page === 'theme') return themeById[route.section!].title
  if (route.section === 'stress-test') return 'Stress-test macro 2027–2032'
  return pages[route.page]
}

// Keep DOM state (open sections, filters and active controls) for visited views only.
function viewKey(route: Route) {
  if (route.page === 'theme') return route.page + '/' + route.section
  if (route.page === 'methode') return [route.page, route.section, route.target].join('/')
  return route.page
}

function useNavigation() {
  const [visit, setVisit] = useState<Visit>(() => ({ route: readRoute(), position: 0 }))
  const [views, setViews] = useState(() => new Map([[viewKey(visit.route), visit.route]]))
  const main = useRef<HTMLElement>(null)
  const last = useRef<string | undefined>(visit.route.page === 'theme' ? visit.route.section : undefined)
  useLayoutEffect(() => {
    history.scrollRestoration = 'manual'
    // Distinguer les entrées précédant un rechargement, sans enregistrer les choix.
    const session = performance.timeOrigin
    const entries = [visit]
    let active = visit
    history.replaceState({ session, visit: 0 }, '')
    function navigate() {
      active.position = window.scrollY
      if (document.activeElement instanceof HTMLElement) active.trigger = document.activeElement
      const route = readRoute(last.current)
      if (route.page === 'theme') last.current = route.section
      const stored = history.state?.session === session && entries[history.state.visit]
      if (stored) active = stored
      else {
        active = { route, previous: active, position: 0 }
        history.replaceState({ session, visit: entries.push(active) - 1 }, '')
      }
      const next = active.route
      setViews(previous => new Map(previous).set(viewKey(next), next))
      setVisit(active)
    }
    window.addEventListener('hashchange', navigate)
    return () => window.removeEventListener('hashchange', navigate)
  }, [])
  useLayoutEffect(() => {
    document.title = title(visit.route) + ' · Vision France'
    if (visit.trigger?.getClientRects().length) visit.trigger.focus({ preventScroll: true })
    else main.current?.focus({ preventScroll: true })
    window.scrollTo(0, visit.position)
  }, [visit])
  return { visit, views, main }
}

function Header({ page }: { page: Page }) {
  const [menu, showMenu] = useState(false)
  const button = useRef<HTMLButtonElement>(null)
  const [dark, setDark] = useState(() => localStorage.getItem('vf-mode') === 'sombre')
  const active = page === 'theme' ? 'themes' : page
  const mode = dark ? 'Mode clair' : 'Mode sombre'
  useLayoutEffect(() => {
    document.documentElement.dataset.mode = dark ? 'dark' : 'light'
    localStorage.setItem('vf-mode', dark ? 'sombre' : 'clair')
  }, [dark])
  useEffect(() => {
    const close = () => showMenu(false)
    const escape = (e: KeyboardEvent) => {
      if (menu && e.key === 'Escape') { close(); button.current?.focus() }
    }
    window.addEventListener('hashchange', close)
    document.addEventListener('keydown', escape)
    return () => {
      window.removeEventListener('hashchange', close)
      document.removeEventListener('keydown', escape)
    }
  }, [menu])
  return <header className="masthead" onBlur={e => {
    if (!e.currentTarget.contains(e.relatedTarget)) showMenu(false)
  }}>
    <div className="mast-inner">
      <a className="brand" href="#accueil" onClick={() => showMenu(false)}><i aria-hidden="true"/>Vision France</a>
      <button ref={button} className="menu plain" aria-controls="navigation" aria-expanded={menu}
        aria-label={(menu ? 'Fermer le menu' : 'Menu') + ' · ' + (active === 'introuvable' ? 'Page introuvable' : pages[active])}
        onClick={() => showMenu(!menu)}>
        <span className="menu-icon" aria-hidden="true">{menu ? '×' : '☰'}</span>
        <span className="current-view">{active === 'introuvable' ? 'Menu' : pages[active]}</span>
      </button>
      <nav id="navigation" className={menu ? 'opened' : ''} aria-label="Navigation principale">
        {Object.entries(pages).map(([id, name]) =>
          <a key={id} href={'#' + id} className={id === 'methode' ? 'method-link' : undefined}
            onClick={() => showMenu(false)} aria-current={active === id ? 'page' : undefined}>{name}</a>)}
      </nav>
      <button className="mode" title={mode} aria-label={mode} onClick={() => setDark(!dark)}>
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.7" aria-hidden="true">
          {dark ? <><circle cx="12" cy="12" r="4"/><path d="M12 1v4m0 14v4M1 12h4m14 0h4M4 4l3 3m10 10 3 3M4 20l3-3M17 7l3-3"/></>
            : <path d="M20.5 14.8A9 9 0 0 1 9.2 3.5a9 9 0 1 0 11.3 11.3Z"/>}
        </svg>
      </button>
    </div>
  </header>
}

function Home() {
  const themes = data.themes
  const complete = themes.length && themes.every(t => t.options?.length)
  const count = complete && themes.reduce((total, theme) => total + theme.options.length, 0)
  const shortcuts = [
    ['05-logement-urbanisme', 'Logement'], ['08-sante-autonomie', 'santé'],
    ['01-energie-climat', 'énergie'], ['06-travail-retraites', 'retraites'],
  ].filter(([id]) => Object.hasOwn(themeById, id))
  return <div className="cover" data-view="home">
    <header className="promise">
      <h1>Explorez les choix pour la France de 2027 à 2037.</h1>
      <p><span>Découvrez qui y gagne, qui paie et ce qui peut échouer.</span>
        <span>Combinez des mesures et voyez lesquelles se contredisent.</span></p>
    </header>
    <nav className="doors" aria-label="Parcours">
      <div className="subject-door">
        <a href="#themes"><strong>Comprendre un sujet</strong><span className="direction" aria-hidden="true">→</span></a>
        <span className="help">{shortcuts.map(([id, label], index) =>
          <span key={id}>{index > 0 && ', '}<a href={'#theme/' + id}>{label}</a></span>)}…</span>
      </div>
      <a href="#comparaison"><strong>Comparer les visions</strong><span className="direction" aria-hidden="true">→</span>
        <span className="help">Découvrez ce que chaque scénario privilégie et ce qu’il sacrifie.</span></a>
      <a href="#programme"><strong>Composer ou mixer mon programme</strong><span className="direction" aria-hidden="true">→</span>
        <span className="help">Partez de zéro ou adaptez un scénario.</span></a>
    </nav>
    <div className="trust">
      <p>{themes.length ? themes.length + ' thèmes' : 'Nombre de thèmes indisponible'} · {' '}
        {count ? count + ' options contrastées' : 'Nombre d’options indisponible'} · Sources publiques vérifiables</p>
      <a href="#methode">Comment travaillons-nous sans parti pris&nbsp;?</a>
    </div>
  </div>
}

function ReturnPath({ visit }: { visit: Visit }) {
  const route = visit.route
  const from = visit.previous?.route
  if (from && (route.page === 'methode' || route.page === 'theme' && from.page !== 'themes' ||
      route.page === 'programme' && from.page === 'comparaison')) {
    const label = from.page === 'programme' ? 'Revenir à mon programme' :
      from.page === 'accueil' ? 'Retour à l’accueil' : 'Retour à ' + title(from)
    return <div className="return-path"><button className="plain" onClick={() => history.back()}>← {label}</button></div>
  }
  if (route.page === 'methode' && route.section)
    return <div className="return-path"><a href="#methode">← Méthode &amp; Audit</a></div>
  return null
}

function App() {
  const { visit, views, main } = useNavigation()
  const [selection, select] = useState<Selection>({})
  const [query, setQuery] = useState('')
  const [filter, setFilter] = useState(false)
  const [preview, setPreview] = useState<string>()

  function content(route: Route) {
    switch (route.page) {
      case 'accueil': return <Home/>
      case 'themes': return <Themes query={query} setQuery={setQuery}/>
      case 'theme': {
        const theme = themeById[route.section!]
        return <Reader theme={theme} chosen={selection[theme.id]} optionId={route.target}
          choose={id => select(previous => {
            const next = { ...previous }
            if (id) next[theme.id] = id
            else delete next[theme.id]
            return next
          })}/>
      }
      case 'programme': return <Resource<Relations> file="relations" fallbackTitle="Mon programme">{relations =>
        <Configurator selection={selection} setSelection={select} relations={relations}
          previewId={preview} onPreviewClose={() => setPreview(undefined)} themeId={route.section}/>
      }</Resource>
      case 'comparaison': return <Resource<Comparison> file="comparison" fallbackTitle="Comparer">{comparison =>
        <Compare comparison={comparison} section={route.section} scenario={route.target}
          load={id => { setPreview(id); go('programme') }}/>
      }</Resource>
      case 'methode': return <Method section={route.section} theme={route.target} only={filter} filter={setFilter}/>
      case 'introuvable': return <section data-view="missing"><h1>Page introuvable</h1>
        <p>Cette adresse ne correspond à aucune page de cette édition.</p>
        <a href="#accueil">Accueil</a> · <a href="#themes">Tous les thèmes</a>
      </section>
    }
  }
  return <>
    <a className="skip" href="#main" onClick={e => { e.preventDefault(); main.current?.focus() }}>Aller au contenu</a>
    <Header page={visit.route.page}/>
    <main id="main" ref={main} tabIndex={-1} aria-label={title(visit.route)}>
      <ReturnPath visit={visit}/>
      {Array.from(views, ([key, route]) => <Activity key={key} mode={key === viewKey(visit.route) ? 'visible' : 'hidden'}>
        <div className="destination" data-active={key === viewKey(visit.route)}>{content(route)}</div>
      </Activity>)}
    </main>
    <footer><span>Vision France · 2027–2037</span>
      <a href="#methode">Méthode &amp; Audit</a>
      <button className="plain" onClick={() => { main.current?.focus(); window.scrollTo(0, 0) }}>Haut de page ↑</button>
    </footer>
  </>
}

createRoot(document.getElementById('root')!).render(<UnitProvider references={data.references}><App/></UnitProvider>)
