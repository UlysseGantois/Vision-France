import { useState } from 'react'
import { Badge, data, Heading, num, PoleMark, rate, themesIn } from './shared'
import type { Theme } from './types'

function TopicRow({ theme }: { theme: Theme }) {
  const { audit } = theme
  return <a className="topic-row" href={'#theme/' + theme.id}>
    <span className="folio">{theme.id.slice(0, 2)}</span>
    <div><h3>{theme.title}</h3>
      <div className="meta">{theme.options.length} variantes <span>·</span> Liens vérifiés · {rate(audit.http)}</div>
    </div>
    <div className="topic-grade"><strong>{num(audit.moyenne, 1)}</strong><small> / 5</small></div>
    <Badge value={audit.verdict} /><span className="arrow" aria-hidden="true">→</span>
  </a>
}

export function Cockpit({ only, filter }: { only: boolean; filter: (v: boolean) => void }) {
  const [method, showMethod] = useState(false)
  const { themes, http } = data
  const toReview = themes.filter(t => t.audit.verdict !== 'SOLID')
  const count = only ? toReview.length : themes.length
  const avg = themes.reduce((s, t) => s + t.audit.moyenne, 0) / themes.length
  return <div data-view="cockpit">
    <Heading kicker="Observatoire du programme · 2027–2037" description="Évaluer les dossiers, comparer les choix et construire un programme.">
      Cockpit &amp; Qualité</Heading>
    <div className="stats">
      <div><span>Thèmes évalués</span><strong>{themes.length}</strong><small>sur {data.poles.length} pôles</small></div>
      <div><span>Note moyenne</span><strong>{num(avg, 1)}</strong><small>/ 5</small></div>
      <div><span>Liens sectoriels vérifiés</span><strong className={http.taux == null ? 'unavailable' : ''}>{rate(http)}</strong>
        <small>{http.total.toLocaleString('fr-FR')} ressources</small></div>
      <div><span>Variantes</span><strong>{themes.reduce((n, t) => n + t.options.length, 0)}</strong><small>à comparer</small></div>
    </div>
    <div className="index-tools flex flex-wrap items-center justify-between gap-3">
      <label className="check"><input type="checkbox" checked={only} onChange={e => filter(e.target.checked)}/>
        Voir uniquement les thèmes à retravailler <b>{toReview.length}</b></label>
      <button className="plain" aria-expanded={method} onClick={() => showMethod(!method)}>Méthode de notation {method ? '−' : '+'}</button>
    </div>
    {method && <section className="method">
      <h2>Comment lire ces résultats</h2>
      <p>Chaque dossier a reçu un avis distinct d’un agent IA, sans accès aux autres évaluations. La rigueur empirique, la distinction des variantes, la transposition en France, le traitement des objections et le chiffrage sont notés sur cinq et ont le même poids.</p>
      <p>Un thème est solide à partir de 4 de moyenne et 3 sur chaque axe. Il est à refaire sous 2,5 de moyenne ou dès qu’un axe est à 1 ou moins. Les autres sont à renforcer.</p>
      <p>Contrôle du {data.date.slice(0, 10)}. Le taux de liens vérifiés mesure la part des réponses HTTP 2xx ou 3xx sur les ressources distinctes hors fragments. Une restriction réseau rend le taux indisponible. {http.controles} réponses HTTP sur {http.total} ressources. La disponibilité ne valide pas le contenu d’une source.</p>
      {data.httpGlobal && <p>Ensemble des thèmes et de la synthèse · {rate(data.httpGlobal)} · {data.httpGlobal.accessibles} ressources accessibles sur {data.httpGlobal.total}.</p>}
    </section>}
    <span className="sr-only" aria-live="polite">{count} thèmes affichés</span>
    <div className="pole-grid">
      {data.poles.map(pole => {
        const list = themesIn(pole).filter(t => !only || t.audit.verdict !== 'SOLID')
        return list.length ? <section key={pole}>
          <div className="pole-title"><PoleMark pole={pole}/><h2>{pole}</h2><span>{list.length} thème{list.length > 1 ? 's' : ''}</span></div>
          {list.map(t => <TopicRow theme={t} key={t.id}/>)}
        </section> : null
      })}
    </div>
    {!count && <p>Aucun thème à retravailler. <button onClick={() => filter(false)}>Voir tous les thèmes</button></p>}
  </div>
}
