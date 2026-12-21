# Proposal: rich text per word

## Why
One label's text has one size, one font and one weight; a small heading above a large list ("Keuken" above "Bestek, plankjes, ...") only comes out by luck of the auto-fit (problem.md).

## Solution form
Code in the designer and the renderer: the request came as "we extend the text editor", and the printed label is the proof.

## What changes
- `label_studio/templates/index.html`: the Text tab's textarea becomes a text editor with a style bar: size (S, M, L, XL), bold and font for the selected words, or for the word at the cursor.
- `label_studio/label_renderer.py`: a request may carry `rich`, the text as lines of styled runs; the renderer sets words of different fonts on one baseline, wraps, hyphenates and auto-fits them.
- `label_studio/batch.py`, `ha.py`, `app.py`: `{Column}` placeholders and Home Assistant templates are filled inside styled runs; a plain `text` sent with a template name replaces its styling.

## What does not change
Plain `text` requests (byte for byte), MQTT buttons, automations, the tagged layout, colours, italic, underline and alignment per word.

## Done artifact
A merged PR into casey/ios-redesign with green tests, cc1 rebuilt from it, and a printed mixed-style label checked against its preview.
