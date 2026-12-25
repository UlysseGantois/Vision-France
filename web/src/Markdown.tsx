import { createElement, useEffect, useMemo, useState, type ReactNode } from 'react'
import { documentHtml } from './document'
import { autoGlossary } from './Amounts'

function jumpTo(id: string) {
  const target = document.getElementById(id)
  target?.focus({ preventScroll: true })
  target?.scrollIntoView()
}

// Les pièces restent du texte. Seule cette liste de balises et d'attributs atteint React.
const allowed = new Set('article p h1 h2 h3 h4 h5 h6 strong em del sup sub kbd code pre ul ol li table thead tbody tr th td blockquote br hr a'.split(' '))
function parse(text: string, prefix: string) {
  const notes = new Map<string, string>()
  const body = text.replace(/^\[\^([^\]]+)\]:\s*(.+)$/gm, (_, id, value) => {
    notes.set(id, value)
    return ''
  })
  const template = document.createElement('template')
  template.innerHTML = documentHtml(body, prefix === 'dossier' || prefix.startsWith('dossier-'))
  const contents: { id: string; title: string; depth: number }[] = []
  let index = 0
  function render(node: Node, key: number): ReactNode {
    if (node.nodeType === Node.TEXT_NODE) {
      const value = node.textContent ?? ''
      if (node.parentElement?.closest('a, code, pre, h1, h2, h3, h4, h5, h6')) return value
      if (!notes.size || !value.includes('[^')) return autoGlossary(value)
      return value.split(/(\[\^[^\]]+\])/).map((part, i) => {
        const id = part.slice(2, -1)
        return part.startsWith('[^') && notes.has(id)
          ? <sup key={i}><button className="plain" aria-label={'Lire la note ' + id} onClick={() => jumpTo(prefix + '-note-' + id)}>{id}</button></sup>
          : autoGlossary(part)
      })
    }
    if (!(node instanceof HTMLElement)) return null
    let tag = node.tagName.toLowerCase()
    if (!allowed.has(tag)) return node.textContent
    const props: Record<string, string | number> = { key }
    if (tag === 'a') {
      const url = node.getAttribute('href') || ''
      if (!/^https?:\/\//i.test(url)) return node.textContent
      Object.assign(props, { href: url, target: '_blank', rel: 'noreferrer' })
    }
    if (tag === 'h2' || tag === 'h3') {
      const id = prefix + '-' + index++
      props.id = id
      props.tabIndex = -1
      contents.push({ id, title: node.textContent || '', depth: Number(tag[1]) })
    }
    if (tag === 'h1') tag = 'h2'
    if (tag === 'hr' || tag === 'br') return createElement(tag, props)
    const element = createElement(tag, props, Array.from(node.childNodes, render))
    if (prefix.startsWith('critique') && tag === 'blockquote' && index === 0 && /^\s*statut\b/i.test(node.textContent || '')) {
      return <details key={key} className="critique-status">
        <summary>Contexte de rédaction de la critique</summary>{element}
      </details>
    }
    return tag === 'table'
      ? <div key={key} className="table-scroll" tabIndex={0} role="region" aria-label="Tableau du document">{element}</div>
      : element
  }
  const html = Array.from(template.content.childNodes, render)
  return { html, contents, notes }
}

export function Markdown({ text, prefix, toc = false }: { text: string; prefix: string; toc?: boolean }) {
  const { html, contents, notes } = useMemo(() => parse(text, prefix), [text, prefix])
  const [active, setActive] = useState('')
  useEffect(() => {
    if (!toc) return
    const nodes = contents.map(c => document.getElementById(c.id))
    const update = () => {
      let id = ''
      for (const n of nodes) {
        if (!n || n.getBoundingClientRect().top > 130) break
        id = n.id
      }
      setActive(id)
    }
    update()
    window.addEventListener('scroll', update, { passive: true })
    return () => window.removeEventListener('scroll', update)
  }, [contents, toc])
  return <div className={toc ? 'reading' : ''}>
    <article className="prose">{html}
      {!!notes.size && <section><h3>Notes</h3>{[...notes].map(([id, value]) =>
        <p key={id} tabIndex={-1} id={prefix + '-note-' + id}><b>{id}</b> {value}</p>)}</section>}
    </article>
    {toc && <nav aria-label="Sommaire" className="toc">
      <div className="kicker">Sommaire</div>
      <select aria-label="Aller à la section" value={active} onChange={e => jumpTo(e.target.value)}>
        <option value="" disabled>Aller à une section…</option>
        {contents.map(c => <option key={c.id} value={c.id}>{c.title}</option>)}
      </select>
      <div>{contents.map(c => <button key={c.id} className={'plain depth-' + c.depth} aria-current={c.id === active ? 'location' : undefined}
        onClick={() => jumpTo(c.id)}>{c.title}</button>)}</div>
    </nav>}
  </div>
}
