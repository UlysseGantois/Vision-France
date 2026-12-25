import type { Mix } from './political.ts'

type Snapshot = { mix: Mix; origins: Record<string, string> }
export type ProgramState = Snapshot & { previous?: Snapshot }
export const initialProgram: ProgramState = { mix: {}, origins: {} }

// Les choix analytiques gardent le scénario d’origine jusqu’à leur remplacement.
// Une position de parti porte elle-même sa source, son millésime et tous ses poids.
export function changeProgram({ mix, origins }: ProgramState, next: Mix, presetId?: string): ProgramState {
  const sources: Record<string, string> = {}
  for (const [theme, choice] of Object.entries(next)) {
    if (presetId) sources[theme] = presetId
    else if (choice === mix[theme] && origins[theme]) sources[theme] = origins[theme]
  }
  return { mix: next, origins: sources, previous: { mix, origins } }
}

export function undoProgram(state: ProgramState): ProgramState {
  return state.previous ?? state
}

export type Visibility = { all: boolean; exceptions: string[] }
export const visibility = (all = false): Visibility => ({ all, exceptions: [] })
export const isShown = (state: Visibility, key: string) => state.all !== state.exceptions.includes(key)
export function toggleVisible(state: Visibility, key: string): Visibility {
  const exceptions = state.exceptions.includes(key)
    ? state.exceptions.filter(id => id !== key) : [...state.exceptions, key]
  return { ...state, exceptions }
}
