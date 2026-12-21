# Design: rich text per word

Repo: CaseyRo/ha-label-studio, branch from casey/ios-redesign (what cc1 runs).

## Data
`rich` sits next to `text` in a label request: a list of lines, each a list of runs `{"text", "size"?, "font"?, "bold"?}`. `size` is a step, `s` 0.6, `m` 1.0, `l` 1.4, `xl` 2.0 times the label's text size; a missing key means the label's own setting. The designer always sends `text` as the plain text too, and sends `rich` only when some word has a style of its own. `rich` wins when it parses; anything malformed is ignored and `text` is used.

## Renderer
- Steps, not points, so automatic size keeps her proportions: auto-fit searches one base size and every run scales from it.
- A paragraph whose runs all resolve to one font goes through the old one-font path; plain text is unchanged byte for byte (checked against the previous renderer on 60 requests).
- Mixed paragraphs are split into words of styled pieces, wrapped greedily (`_wrap_words`), and drawn per piece on a shared baseline. A space between two sizes takes the narrower one. A word in one style hyphenates as before; a word styled in parts is never split (shortcut).
- Line height is the largest ascent plus the largest descent.

## Editor
A contenteditable field. Its DOM is read as lines of styled characters (`readLines`), so whatever the browser inserts is tolerated; styling rewrites the field from that model and restores the selection by character offset. The selection is kept while a style-bar control has focus, so the font picker works on a phone. Paste is plain text. Cmd/Ctrl+B toggles bold.

## Decisions
- Size as four steps, M the default (riskiest assumption in problem.md).
- Tapping a word without selecting styles that word, so a phone needs no precise selection.
- No throwaway test page: the editor was built in place and tried in a phone viewport (390 × 844, touch) in Chrome; the iPhone check is part of the done artifact.

## Deferred
Native undo across a style change, styles inside half a placeholder, HA template help text about styling.
