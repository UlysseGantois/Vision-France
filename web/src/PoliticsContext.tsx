import { createContext, useContext, useEffect, useState, type ReactNode } from 'react'
import { isPolitical, type Mix, type Political, type Position } from './political'
import { changeProgram, initialProgram, isShown, toggleVisible, undoProgram, visibility } from './programState'
import { data as catalog } from './shared'

function usePoliticalState(requested: boolean) {
  const [data, setData] = useState<Political | null>(null)
  const [failed, fail] = useState(false)
  const [attempt, retry] = useState(0)
  const [program, setProgram] = useState(initialProgram)
  const [position, openPosition] = useState<Position>()
  const [labels, setLabels] = useState(visibility(false))
  const [started, start] = useState(requested)

  useEffect(() => {
    // R2 : invalider d'éventuelles sauvegardes locales V2 issues d'interpolations obsolètes.
    try {
      for (const key of ['vf-program', 'vf-program-v2', 'vf-mix']) localStorage.removeItem(key)
    } catch { /* stockage indisponible */ }
  }, [])
  useEffect(() => { if (requested) start(true) }, [requested])
  useEffect(() => {
    if (!started) return
    const controller = new AbortController()
    fetch('./data/political.json', { signal: controller.signal }).then(async response => {
      if (!response.ok) throw new Error('Données indisponibles')
      const payload: unknown = await response.json()
      if (!isPolitical(payload) || !catalog.themes.every(theme =>
        theme.options.every(option => payload.variants[theme.id]?.includes(option.id))) ||
        !catalog.poles.every(pole => payload.frames[pole])) throw new Error('Édition politique invalide')
      if (!controller.signal.aborted) setData(payload)
    }).catch(() => { if (!controller.signal.aborted) fail(true) })
    return () => controller.abort()
  }, [started, attempt])
  useEffect(() => {
    const close = () => openPosition(undefined)
    window.addEventListener('hashchange', close)
    return () => window.removeEventListener('hashchange', close)
  }, [])

  return {
    data, failed, retry: () => { fail(false); retry(n => n + 1) },
    position, openPosition,
    mix: program.mix, origins: program.origins, canUndo: !!program.previous,
    update: (next: Mix, presetId?: string) => setProgram(old => changeProgram(old, next, presetId)),
    undo: () => setProgram(undoProgram),
    lastChange: (id: string) => {
      const before = program.previous
      if (!before || before.mix[id] === program.mix[id]) return false
      return catalog.themes.every(t => t.id === id || (before.mix[t.id] === program.mix[t.id]
        && before.origins[t.id] === program.origins[t.id]))
    },
    visible: (key: string) => isShown(labels, key),
    toggle: (key: string) => setLabels(old => toggleVisible(old, key)),
    revealAll: (all: boolean) => setLabels(visibility(all)),
  }
}

const Context = createContext<ReturnType<typeof usePoliticalState> | null>(null)
export function PoliticsProvider({ requested, children }: { requested: boolean; children: ReactNode }) {
  return <Context.Provider value={usePoliticalState(requested)}>{children}</Context.Provider>
}
export function usePolitics() {
  const state = useContext(Context)
  if (!state) throw new Error('Contexte politique absent')
  return state
}

export function PoliticalStatus() {
  const { data, failed, retry } = usePolitics()
  if (data) return null
  return failed ? <div role="alert" className="notice">
    Programmes des partis · Données indisponibles. <button onClick={retry}>Réessayer</button>
  </div> : <p role="status">Chargement…</p>
}
