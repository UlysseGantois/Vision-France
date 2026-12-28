import { Badge, data, Draft, Heading, num, PoleMark, rate, Resource, themeById, themesIn, verdicts } from './shared'
import { Graph } from './Graph'
import { Glossary } from './Amounts'
import type { Comparison, Coverage, Relations, Theme, Topic, Verdict } from './types'

type MethodProps = { section?: string; theme?: string; only: boolean; filter: (v: boolean) => void }
const sections: Record<string, string> = {
  audit: 'Qualité des dossiers', sources: 'Contrôle des sources', interdependances: 'Interdépendances',
  calcul: 'Calcul des soldes', profil: 'Lecture du profil économique et social',
}
const axes: Record<string, string> = {
  rigueur_empirique: 'Rigueur des preuves', differenciation_variantes: 'Différenciation des options',
  transposabilite_france: 'Transposition en France', integration_avocat_du_diable: 'Réponse aux objections',
  credibilite_chiffrage: 'Crédibilité du chiffrage',
}
function Score({ theme }: { theme: Theme }) {
  const { moyenne, verdict } = theme.audit
  return <>
    <div className="topic-grade">{Number.isFinite(moyenne) && <><strong>{num(moyenne, 1)}</strong><small> / 5</small></>}</div>
    {verdicts[verdict] ? <Badge value={verdict} /> : <span>Non évalué</span>}
  </>
}

function DossierAudit({ theme }: { theme: Theme }) {
  return <section className="audit-text">
    <Heading kicker="Expert & Audit · Qualité du dossier">{theme.title}</Heading>
    <div className="audit-links"><Score theme={theme} /><a href={'#theme/' + theme.id}>Lire le dossier</a>
      <a href="#methode/audit">Tous les dossiers</a></div>
    <Resource<Topic> file={theme.id}>{topic => <>
      {Object.entries(axes).map(([id, name]) => {
        const axis = topic.axes?.[id]
        return <section key={id}><h2>{name} · {Number.isFinite(axis?.note) ? num(axis.note, 1) + ' / 5' : 'Non évalué'}</h2>
          {axis?.justification && <p>{axis.justification}</p>}</section>
      })}
      <h2>Défauts relevés</h2>
      {topic.defects?.length ? <ul>{topic.defects.map((d,i) => <li key={i}>{d}</li>)}</ul> : <p>Aucun défaut renseigné.</p>}
      <h2>Ressources du dossier</h2><CoverageReport name={theme.title} http={theme.audit.http}/>
      <a href="#methode/sources">Comprendre le contrôle des sources</a>
    </>}</Resource>
  </section>
}

function Quality({ only, filter }: MethodProps) {
  const { themes } = data
  const toReview = themes.filter(t => ['A_RENFORCER', 'A_REFAIRE'].includes(t.audit.verdict))
  const graded = themes.filter(t => verdicts[t.audit.verdict] && Number.isFinite(t.audit.moyenne))
  const avg = graded.reduce((s, t) => s + t.audit.moyenne, 0) / graded.length
  const count = only ? toReview.length : themes.length
  return <div data-view="cockpit">
    <Heading kicker="Méthode · Expert & Audit" description="Les notes portent sur la qualité des dossiers. Chaque avis a été produit séparément par un agent IA.">Qualité des dossiers</Heading>
    <div className="stats">
      <div><span>Dossiers évalués</span><strong>{graded.length}</strong><small>sur {themes.length}</small></div>
      <div><span>Note moyenne</span><strong>{graded.length ? num(avg, 1) : 'Non évalué'}</strong>{!!graded.length && <small>/ 5</small>}</div>
      <div><span>Ressources sectorielles uniques</span><strong>{data.http.total.toLocaleString('fr-FR')}</strong>
        <small><a href="#methode/sources">Contrôle des sources</a></small></div>
      <div><span>Revue de la synthèse</span><Resource<Comparison> file="comparison">{c =>
        c.reviewVerdict ? <Badge value={c.reviewVerdict}/> : <span>Non évalué</span>}</Resource></div>
    </div>
    <p>{(Object.keys(verdicts) as Verdict[]).map(k => verdicts[k] + ' · ' + themes.filter(t => t.audit.verdict === k).length).join('　')}
      {'　'}Non évalué · {themes.filter(t => !verdicts[t.audit.verdict]).length}</p>
    <details><summary>Comment les dossiers sont-ils notés ?</summary>
      <p>Les cinq axes ont le même poids. Un dossier est solide à partir de 4 de moyenne et 3 sur chaque axe.
        Il est à refaire sous 2,5 de moyenne ou dès qu’un axe est à 1 ou moins. Les autres sont à renforcer.
        Le filtre conserve les totaux de l’édition entière.</p>
    </details>
    <div className="index-tools">
      <label className="check"><input type="checkbox" checked={only} onChange={e => filter(e.target.checked)}/>
        À retravailler <b>{toReview.length}</b></label>
      <span role="status">{count} dossier{count === 1 ? '' : 's'} sur {themes.length}</span>
      {only && <button className="plain" onClick={() => filter(false)}>Réinitialiser</button>}
    </div>
    {!count && <p role="status">Aucun dossier à retravailler</p>}
    <div className="pole-grid">{data.poles.map(pole => {
      const list = themesIn(pole).filter(t => !only || toReview.includes(t))
      return list.length ? <section key={pole}>
        <div className="pole-title"><PoleMark pole={pole}/><h2>{pole}</h2></div>
        {list.map(t => <a key={t.id} className="topic-row" href={'#methode/audit/' + t.id}>
          <span className="folio">{t.id.slice(0, 2)}</span>
          <div><h3>{t.title}</h3><div className="meta">Liens accessibles · {t.audit.http.accessibles} sur {t.audit.http.total}</div></div>
          <Score theme={t}/><span className="arrow" aria-hidden="true">→</span>
        </a>)}
      </section> : null
    })}</div>
  </div>
}

const statuses: Record<string,string> = {
  '2xx': 'Réponse 2xx', '3xx': 'Redirection 3xx', acces_bloque: 'Accès bloqué', introuvable: 'Introuvable',
  erreur_http: 'Autre erreur HTTP', dns: 'Nom de domaine introuvable', timeout: 'Délai dépassé',
  connexion: 'Échec de connexion', tls: 'Échec de connexion sécurisée', reseau_interdit: 'Réseau interdit',
  non_controle: 'Non contrôlé',
}
function CoverageReport({ name, http }: { name: string; http?: Coverage | null }) {
  if (!http) return <p>{name} · Non contrôlé</p>
  const n = (k: string) => http.statuts[k] ?? 0
  const unchecked = n('non_controle') + n('reseau_interdit')
  const errors = http.total - http.accessibles - n('acces_bloque') - unchecked
  return <section className="audit-coverage"><h3>{name}</h3>
    <p>{http.total} liens recensés · {http.controles} réponses HTTP · {http.accessibles} accessibles sur {http.total} ({rate(http)})</p>
    <p>Accès bloqué · {n('acces_bloque')}　 Erreur ou absence de réponse · {errors}　 Non contrôlé · {unchecked}</p>
    <details><summary>Détail des contrôles</summary>
      <ul>{Object.entries(http.statuts).map(([k,v]) => <li key={k}>{statuses[k] ?? k} · {v}</li>)}</ul>
    </details>
  </section>
}

function Guide() {
  return <div className="audit-text">
    <Heading kicker={'Essentiel · Édition du ' + new Date(data.date).toLocaleDateString('fr-FR', { timeZone: 'UTC' })}>Méthode &amp; Audit</Heading>
    <p>Chaque dossier confronte quatre à six réponses contrastées à un même problème. Les scénarios combinent des options pour explorer des choix de société. Ils ne représentent aucun programme électoral réel.</p>
    <Draft/>
    <p>Les financements, les calendriers et la répartition des dépenses restent à vérifier. Les hypothèses de mise en œuvre peuvent modifier le résultat.</p>
    <h2>Comment lire un dossier ?</h2>
    <p><b>Fait établi.</b> Chaque repère du diagnostic précise sa date et sa source. Un lien accessible permet de consulter la preuve, sans garantir sa qualité.</p>
    <p><b>Incertitude.</b> Les effets attendus dépendent des comportements et des moyens disponibles. La critique de l’Avocat du diable explique ce qui peut échouer.</p>
    <p><b>Choix de société.</b> Chaque option privilégie certains objectifs et fait supporter des coûts ou des risques à d’autres. Le lecteur décide du poids qu’il leur accorde.</p>
    <details><summary>Approfondir · Du diagnostic à la critique</summary>
      <p>Les dossiers confrontent évaluations d’impact, statistiques publiques et rapports. Regardez la population étudiée, les dates et les limites de chaque comparaison étrangère avant de transposer un résultat.</p>
      <p>Pour chaque vision, examinez les instruments proposés, les personnes concernées, puis la réponse aux objections. Chaque&nbsp;<Glossary term="Ordre de grandeur">ordre de grandeur</Glossary> dépend d’hypothèses que vous pouvez vérifier dans le dossier complet et ses sources.</p>
      <a href="#themes">Parcourir les dossiers</a>
    </details>
    <h2>Comment comparer une proposition politique aux variantes ?</h2>
    <p><b>Pilote V3 en cours d’évaluation.</b> Les fiches publiées restent inchangées. Le pilote donne plus de poids au choix politique qu’à l’instrument utilisé pour le mettre en œuvre. Un objectif général commun, comme « améliorer le logement », ne suffit pas.</p>
    <p>Pour une mesure simple, si les sources établissent que la cible, la priorité et l’arbitrage politique sont identiques et que seul l’instrument diffère, la proximité doctrinale vaut <b>75 % (trois quarts)</b>. Les 25 % restants correspondent à la différence de moyen. On les classe « hors spectre » uniquement s’il est établi qu’aucune variante ne couvre cet instrument.</p>
    <p><b>Exemple fictif.</b> Une variante et une proposition réservent l’aide à la rénovation aux ménages modestes et donnent la priorité aux logements les plus énergivores. Seul le moyen change, de la prime au crédit d’impôt.</p>
    <p>Plusieurs variantes peuvent se combiner. Si les sources ne précisent pas le moyen, cette part reste indéterminée. La proximité doctrinale n’entraîne aucun transfert budgétaire automatique. Deux chiffrages indépendants peuvent aussi être proches malgré des choix politiques opposés.</p>
  </div>
}

function Rules({ section }: { section: string }) {
  return <div className="audit-text">
    <Heading kicker="Méthode · Expert & Audit">{sections[section]}</Heading>
    {section === 'calcul' && <>
      <p>Le solde mesure l’effet annuel supplémentaire des réformes à cinq ans en euros constants 2026. Un résultat négatif indique un besoin de financement. Un résultat positif améliore le solde.</p>
      <p>On additionne les recettes, puis on déduit les dépenses. Les corrections prévues par l’édition ne s’appliquent que si toutes les options requises sont retenues. Elles modifient les recettes ou les dépenses avant le calcul du solde ajusté.</p>
      <p>La borne prudente combine les recettes minimales et les dépenses maximales. La borne optimiste fait l’inverse. Ces extrêmes ignorent les corrélations entre hypothèses. Aucune probabilité ne leur est associée.</p>
      <p>L’équivalent par ménage répartit la somme à parts égales. La charge réelle dépend des mesures et du ménage. Le pourcentage du PIB sert uniquement à apprécier la taille du montant.</p>
      <Resource<Relations> file="relations">{r => data.ready && <details>
        <summary>Examiner les corrections de l’édition ({r.corrections.length})</summary>
        {r.corrections.map(c => <section key={c.id}><h3>{c.motif}</h3><p>{c.justification}</p>
          <ul>{data.themes.flatMap(t => t.options.filter(o => c.variantes_requises.includes(o.id))
            .map(o => <li key={o.id}><a href={'#theme/' + t.id}>{t.title} · {o.name}</a></li>))}</ul>
        </section>)}
      </details>}</Resource>
      <h2>Passage aux comptes nationaux</h2>
      <p>Seuls les scénarios publiés comportent une simulation du déficit national, avec leurs hypothèses de financement, de calendrier et de comptabilisation en <Glossary term="SEC 2010"/>.</p>
      <a href="#comparaison/stress-test">Consulter le stress-test macro 2027–2032</a>
    </>}
    {section === 'profil' && <>
      <p>Chaque option compte une fois, quel que soit son montant. Les catégories décrivent une direction possible. Elles ne mesurent ni l’ampleur de l’effet ni sa probabilité.</p>
      <p>Par convention, une hausse de la croissance du PIB ou de l’emploi est classée favorable. Pour l’inflation, les émissions de gaz à effet de serre et les inégalités, c’est une baisse qui est classée favorable. La direction opposée est défavorable.</p>
      <p>Les deux intensités de même sens sont regroupées. La catégorie centrale réunit les effets neutres et incertains. Les absences sont exclues du calcul. Les effets renseignés dont le sens reste ambigu apparaissent à part, sous « Non classé ».</p>
      <p>Le sens décrit dans la justification prime sur le signe brut. Par exemple, la fabrication d’équipements numériques augmente les émissions incorporées. Cet effet est défavorable même si la source le qualifie de « négatif ».</p>
      <a href="#comparaison">Comparer les profils et leurs hypothèses</a>
    </>}
    {section === 'sources' && <>
      <p>Chaque adresse est comptée une fois par périmètre, sans le fragment qui vise une section. Un même lien peut figurer dans les dossiers et dans la synthèse. Le total global le compte une seule fois.</p>
      <p>Le taux rapporte les réponses 2xx et 3xx à toutes les ressources recensées. Une réponse 403 peut signaler un blocage des contrôles automatisés. La disponibilité du lien ne démontre pas la qualité de la preuve.</p>
      <CoverageReport name="Dossiers thématiques" http={data.http}/>
      <Resource<Comparison> file="comparison">{c => <CoverageReport name="Synthèse" http={c.httpSynthesis}/>}</Resource>
      <CoverageReport name="Total global" http={data.httpGlobal}/>
    </>}
  </div>
}

export function Method(props: MethodProps) {
  const { section, theme } = props
  if (section && (!Object.hasOwn(sections, section) || (theme && (section !== 'audit' || !Object.hasOwn(themeById, theme))))) {
    return <><h1>Adresse inconnue</h1><a href="#accueil">Accueil</a> · <a href="#themes">Tous les thèmes</a></>
  }
  return <div className="method-page">
    {!section ? <Guide/> : section === 'audit'
      ? theme ? <DossierAudit theme={themeById[theme]}/> : <Quality {...props}/>
      : section === 'interdependances' ? <>
        <Heading kicker="Méthode · Expert & Audit">Interdépendances</Heading>
        <Resource<Relations> file="relations">{relations => <Graph relations={relations}/>}</Resource>
      </> : <Rules section={section}/>}
    <nav className="method-links" aria-label="Outils d’audit">
      <h2>Expert &amp; Audit</h2>
      {Object.entries(sections).map(([id,title]) => <a key={id} href={'#methode/' + id}
        aria-current={section === id && !theme ? 'page' : undefined}>{title} <span aria-hidden="true">→</span></a>)}
    </nav>
  </div>
}
