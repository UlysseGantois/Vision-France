import { useState } from 'react'
import { ActorName, Distribution, Matches, ModelBudget } from './Positions'
import { PoliticalStatus, usePolitics } from './PoliticsContext'
import { comparable, interpolation, overlap, weights, wholeSelection, type Actor, type Mix, type Position } from './political'
import { data, Modal, themesIn } from './shared'
import { documented } from './mix'
import type { Preset, Theme } from './types'

const optionOf = (theme: Theme, choice: Mix[string]) => theme.options.find(o => o.id === choice)
export const scenarioName = (preset: Preset) => 'P' + (data.programs.indexOf(preset) + 1) + ' · ' + preset.name
const percentage = (value: number) => value.toLocaleString('fr-FR', { maximumFractionDigits: 2 }) + ' %'

function Choice({ theme, choice }: { theme: Theme; choice: Mix[string] }) {
  if (!choice) return <>À compléter</>
  if (typeof choice === 'string') return <>{optionOf(theme, choice)?.name}</>
  return <Distribution position={choice} theme={theme}/>
}

export function Preview({ preset, actor, cancel, apply }: {
  preset?: Preset
  actor?: Actor
  cancel: () => void
  apply: (next: Mix) => void
}) {
  const { mix, data: politics } = usePolitics()
  const proposed = preset?.selection ?? (actor && politics?.positions[actor.id])
  if (!proposed) return null
  const positions = Object.values(proposed).filter((entry): entry is Position => typeof entry !== 'string')
  const existing = Object.keys(mix).length > 0
  const coverage = data.themes.filter(t => documented(proposed[t.id])).length
  const linked = data.themes.filter(t => Object.keys(weights(proposed[t.id])).length).length
  const mechByTheme = Object.fromEntries(data.themes.map(t => [
    t.id,
    Object.fromEntries(t.options.filter(o => o.mechanisms?.length).map(o => [o.id, o.mechanisms!])),
  ]))
  const full = wholeSelection(proposed, mechByTheme)
  const priced = data.themes.filter(t => {
    const choice = proposed[t.id]
    return Number.isFinite(optionOf(t, full[t.id])?.budget?.solde_net_central)
      || typeof choice === 'object' && interpolation(choice) !== null
  }).length
  const hybrids = positions.filter(p => p.rattachement_vision_france.mode === 'hybride_pondere').length
  const uncovered = positions.filter(p => p.rattachement_vision_france.mode === 'hors_spectre').length
  const outsideFull = positions.filter(p => p.rattachement_vision_france.mode === 'hors_spectre'
    && (p.rattachement_vision_france.hors_spectre_etabli_pct ?? 0) === 100).length
  const partial = positions.filter(p => {
    const share = p.rattachement_vision_france.hors_spectre_etabli_pct
    return share !== null && share > 0 && share < 100
  }).length
  const fallback = positions.filter(p => p.millesime_source === '2022_fallback').length
  return <Modal title={preset ? 'Aperçu du scénario' : 'Aperçu du programme'} close={cancel}>
    <h3>{actor ? <ActorName actor={actor}/> : preset && scenarioName(preset)}</h3>
    <p>Sur {data.themes.length} thèmes, {coverage} documentés, {linked} rattachés à au moins une option et {priced} chiffrables.</p>
    {actor && <p>{hybrids} hybrides · {uncovered} sans variante couverte ({outsideFull} entièrement hors spectre établi) · {partial} partiellement hors spectre établi
      {' · '}{data.themes.length - coverage} non documentés à compléter.
      {fallback > 0 && <> Source 2022 · non actualisé 2027 ({fallback}).</>}</p>}
    {existing && <p>Les choix précédents figurent avant les propositions de remplacement.</p>}
    <ol className="programme-preview">{data.themes.map(t => <li key={t.id}>
      <strong>{t.title}</strong>
      {mix[t.id] && <div>Choix actuel · <Choice theme={t} choice={mix[t.id]}/></div>}
      <div>{existing && 'Proposition · '}<Choice theme={t} choice={proposed[t.id]}/></div>
    </li>)}</ol>
    <div className="programme-actions">
      <button onClick={cancel}>Annuler</button>
      <button className="primary" onClick={() => apply(proposed)}>
        {existing ? 'Remplacer mes choix' : preset ? 'Charger ce scénario' : 'Charger ce programme'}
      </button>
    </div>
  </Modal>
}

export function MixRow({ theme, revealed, toggle }: { theme: Theme; revealed: boolean; toggle: () => void }) {
  const { data: politics, mix, update, openPosition, origins } = usePolitics()
  const choice = mix[theme.id]
  const chosen = optionOf(theme, choice)
  const position = typeof choice === 'object' ? choice : undefined
  const actor = position && politics?.actors.find(a => a.id === position.acteur_id)
  const origin = data.programs.find(p => p.id === origins[theme.id])
  const id = 'select-' + theme.id
  return <div id={'choix-' + theme.id} className="choice-row">
    <label htmlFor={id}><span className="folio">{theme.id.slice(0, 2)}</span>{theme.title}</label>
    <select id={id} aria-describedby={choice && 'option-' + theme.id}
      title={chosen?.name} value={position ? 'position' : chosen?.id ?? ''} onChange={event => {
        const next = { ...mix }
        if (event.target.value) next[theme.id] = event.target.value
        else delete next[theme.id]
        update(next)
      }}>
      <option value="">{choice ? 'Retirer ce choix' : 'Choisir une option'}</option>
      {position && <option value="position">Position retenue</option>}
      {theme.options.map(o => <option key={o.id} value={o.id}>{o.name}</option>)}
    </select>
    <div className="mix-row-actions">
      <a href={'#theme/' + theme.id} aria-label={'Comprendre les options de ' + theme.title}>Comprendre les options</a>
      {politics && <button className="plain" data-change aria-expanded={revealed}
        aria-controls={'positions-' + theme.id} onClick={toggle}>
        {revealed ? 'Masquer les partis' : 'Changer ce thème'}
      </button>}
    </div>
    {choice && <div id={'option-' + theme.id} className="choice-desc">
      {chosen && <><span>{origin ? scenarioName(origin) : 'Option d’analyse'} · </span>
        <strong>{chosen.name}</strong> · {chosen.axis}</>}
      {position && <>
        {revealed && actor && <ActorName actor={actor}/>}
        <Distribution position={position} theme={theme}/>
        {position.rattachement_vision_france.mode === 'non_documente' && <p>Thème à compléter.</p>}
        <details><summary>Chiffrage du modèle</summary><ModelBudget theme={theme} position={position}/></details>
      </>}
    </div>}
    {revealed && politics && <div className="mix-options" id={'positions-' + theme.id}>
      {chosen && <Matches theme={theme} optionId={chosen.id}/>}
      <h3>Positions des partis · {theme.title}</h3>
      {politics.actors.map(a => {
        const pos = politics.positions[a.id][theme.id]
        return <div key={a.id} className="mix-position">
          <button data-position={a.id} onClick={() => openPosition(pos)}>
            <ActorName actor={a}/>{position?.acteur_id === a.id && ' · En mémoire'}
          </button>
          <Distribution position={pos} theme={theme} compact withHelp/>
        </div>
      })}
    </div>}
  </div>
}

function parts(theme: Theme, choice: Mix[string]) {
  return theme.options.flatMap(o => weights(choice)[o.id] ? [o.name + ' · ' + weights(choice)[o.id] + ' %'] : []).join(', ')
}

function CompassResult({ themes, other, reference, actor, preset, isPole }: {
  themes: Theme[]; other: Mix; reference: string; actor?: Actor; preset?: Preset; isPole?: boolean
}) {
  const { mix } = usePolitics()
  const summary = comparable(mix, other, themes.map(t => t.id), !!isPole)
  const { count, score, chosen, missing, undocumented, outside, avgCovered, avgHs, avgIndetermineOther, avgReoriente, fragile, fragileReasons } = summary
  const entries = themes.flatMap(t => {
    const value = overlap(mix[t.id], other[t.id])
    return value == null ? [] : [{ theme: t, value }]
  }).sort((a, b) => b.value - a.value)
  return <details className="compass-result" data-reference={reference}>
    <summary><span>{actor ? <ActorName actor={actor}/> : preset && scenarioName(preset)}</span>
      <span>{score == null ? 'Aucun thème comparable' : <strong data-overlap={score}>{percentage(score)}</strong>}
        {' · '}{count} comparable{count === 1 ? '' : 's'} sur {chosen} choisi{chosen === 1 ? '' : 's'}
        {fragile && ` · Comparaison fragile (${fragileReasons.join(' ; ')})`}</span>
    </summary>
    <p>Exclusions · {missing} sans choix, {undocumented} sans documentation, {outside} sans variante couverte (hors spectre établi, indéterminé, réorienté ou F3).</p>
    {avgCovered !== null && <p className="meta">Masses moyennes de la référence sur thèmes comparables · Couvert {percentage(avgCovered)}
      {' · '}Hors spectre établi {percentage(avgHs ?? 0)}
      {' · '}Indéterminé {percentage(avgIndetermineOther ?? 0)}
      {' · '}Réorienté {percentage(avgReoriente ?? 0)}.</p>}
    {score == null ? <p>Complétez votre sélection avec une option ou une position rattachée.</p> : <>
      <p>Plus fort recouvrement · {entries[0].theme.title} ({percentage(entries[0].value)}).
        {' '}Plus faible · {entries.at(-1)!.theme.title} ({percentage(entries.at(-1)!.value)}).</p>
      {entries.map(({ theme, value }) => <div key={theme.id} className="compass-theme">
        <strong>{theme.title} · {percentage(value)}</strong>
        <div>Votre choix · <Choice theme={theme} choice={mix[theme.id]}/></div>
        <div>Référence · {actor ? <span>{parts(theme, other[theme.id])}
          {' · '}Hors spectre {(other[theme.id] as Position).rattachement_vision_france.hors_spectre_etabli_pct} %</span>
          : <Choice theme={theme} choice={other[theme.id]}/>}</div>
      </div>)}
    </>}
  </details>
}

export function Compass() {
  const { data: politics } = usePolitics()
  const [pole, setPole] = useState('')
  const themes = pole ? themesIn(pole) : data.themes
  return <div className="mix-compass">
    <label>Périmètre de la boussole
      <select id="compass-pole" value={pole} onChange={event => setPole(event.target.value)}>
        <option value="">Tous les thèmes</option>
        {data.poles.map(p => <option key={p}>{p}</option>)}
      </select>
    </label>
    <p>Chaque thème comparable compte autant. On additionne les plus petits poids de chaque option commune,
      puis on prend la moyenne entre thèmes. Les masses non couvertes (hors spectre établi, indéterminé, réorienté) restent à part sans renormalisation.
      Ce recouvrement décrit des choix communs, sans juger leur qualité ni mesurer votre adhésion.</p>
    <h3>Scénarios d’analyse</h3>
    {data.programs.map(p => <CompassResult key={p.id} themes={themes} other={p.selection} reference={p.id} preset={p} isPole={!!pole}/>)}
    {!data.programs.length && <p>Scénarios indisponibles</p>}
    <h3>Programmes des partis</h3>
    {politics ? politics.actors.map(a => <CompassResult key={a.id} themes={themes} other={politics.positions[a.id]}
      reference={a.id} actor={a} isPole={!!pole}/>) : <PoliticalStatus/>}
  </div>
}
