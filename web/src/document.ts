import { marked, type Token } from 'marked'

export function documentHtml(text: string, dossier: boolean) {
  const tokens = marked.lexer(text, { gfm: true })
  if (!dossier) return marked.parser(tokens)

  // Les dossiers emploient des titres avec # et des séparateurs horizontaux.
  // Sans ligne blanche, Markdown interprète le paragraphe avant --- comme un titre.
  // Intervenir après l’analyse préserve les tableaux, les liens et les blocs de code.
  const blocks = tokens.flatMap((token): Token[] => {
    if (token.type !== 'heading' || token.depth !== 2 || !/\n {0,3}-{3,}[ \t]*\n*$/.test(token.raw))
      return [token]
    return [
      { type: 'paragraph', raw: token.text, text: token.text, tokens: token.tokens },
      { type: 'hr', raw: '---' },
    ]
  })
  return marked.parser(blocks)
}
