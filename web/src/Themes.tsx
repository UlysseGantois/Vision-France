import { useRef } from 'react'
import { data, PoleMark, themesIn } from './shared'
import './reader.css'

// Vocabulaire de recherche, indexé par les numéros stables de la taxonomie.
const aliases: Record<string, string> = {
  '01': 'électricité nucléaire chauffage gaz se chauffer transition carbone environnement',
  '02': 'usines entreprises production PME réindustrialisation',
  '03': 'militaires guerre armement soldats',
  '04': 'se déplacer voiture vélo train bus rail mobilité',
  '05': 'se loger immobilier louer loyer location locataires construire habitation logement urbanisme',
  '06': 'emploi travailler retraite retraites salaire chômage carrière',
  '07': 'école études formation universités enseigner enseignants recherche',
  '08': 'se soigner hôpital médecins soins handicap dépendance vieillesse',
  '09': 'tribunaux peines prison juges',
  '10': 'police gendarmerie délinquance violence sécurité',
  '11': 'cannabis alcool tabac stupéfiants dépendances',
  '12': 'impôts impôt taxes TVA budget dette dépenses pouvoir d’achat',
  '13': 'se nourrir agriculteurs fermes alimentation manger',
  '14': 'internet informatique IA données réseaux sociaux intelligence artificielle',
  '15': 'arts patrimoine loisirs vacances ruralité territoires',
  '16': 'démocratie élections communes collectivités régions',
  '17': 'asile frontières étrangers migrants intégration',
  '18': 'union européenne UE diplomatie international relations extérieures',
}

function normalize(value: string) {
  return value.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replace(/[^a-z0-9]+/g, ' ').trim()
}

export function Themes({ query, setQuery }: { query: string; setQuery: (value: string) => void }) {
  const field = useRef<HTMLInputElement>(null)
  const terms = normalize(query)
  const groups = data.poles.map(pole => ({
    pole,
    matches: themesIn(pole).filter(theme => {
      const number = theme.id.slice(0, 2)
      return normalize(number + ' ' + theme.title).includes(terms) || normalize(aliases[number] ?? '').includes(terms)
    }),
  }))
  const count = groups.reduce((total, group) => total + group.matches.length, 0)
  return <section className="theme-index" data-view="themes">
    <h1>Thèmes</h1>
    <div className="theme-search">
      <label className="field" htmlFor="theme-query">Quel sujet vous intéresse ?
        <input ref={field} id="theme-query" type="search" placeholder="Se loger, santé, énergie…"
          value={query} onChange={event => setQuery(event.target.value)} />
      </label>
      <button className="plain" onClick={() => { setQuery(''); field.current?.focus() }}>Effacer les filtres</button>
    </div>
    <p role="status">{count} thème{count === 1 ? '' : 's'}{!count && ' · Aucun thème pour ces critères'}</p>
    <div className="theme-groups">
      {groups.filter(group => group.matches.length).map(({ pole, matches }) =>
        <section key={pole}>
          <h2><PoleMark pole={pole}/>{pole}</h2>
          {matches.map(theme => <a key={theme.id} href={'#theme/' + theme.id}>
            <span>{theme.id.slice(0, 2)}</span>{theme.title}<span aria-hidden="true">→</span>
          </a>)}
        </section>)}
    </div>
  </section>
}
