# Problem: one label's text can't mix sizes, fonts or weights

Card: COS-826 · Project: personal · Shape: feature · Domain: complicated

## Background
A request from Casey's wife, passed on by Casey on 21 Dec 2026: "text size - entered text should be able to have different elements / sizes / fonts used (so we extend the text editor)". Asked how she should pick a style, Casey chose **per word**: select any word or words and change its size, font and weight, as in a rich-text editor. The other options were per line and fixed roles (title, subtitle, body).

Her labels from 20 Dec 2026, reprinted on 21 Dec, show what she is after. "Keuken" sits small above a long list ("Bestek, plankjes, kruiden, weegschaal, messen, utensils"), "RESERVE" above "Keuken". She got that look by typing the heading as a short line. Its size came from the auto-fit, not from her choice.

## Current state
- The Text tab has one plain `<textarea id="text">` (`label_studio/templates/index.html`). One line is one paragraph.
- One font family, one weight (`bold` on or off) and one size (`text_size` in points, or automatic) apply to the whole label. See `render_label` and `render_request` in `label_studio/label_renderer.py`.
- The renderer can already scale paragraphs: `_set_text` takes `(text, scale)` pairs, and the date line uses `DATE_SCALE = 0.6`. Wrapping (`_wrap`), hyphenation (`_split_word`, pyphen) and auto-fit (`_largest_fit`) work per paragraph with one font.
- The plain `text` field feeds saved templates (`templates.json`), print buttons in Home Assistant over MQTT (`mqtt_bridge.py`), automations (`/api/print` with Home Assistant templates such as `{{ states(...) }}`) and list printing (`batch.py`, `{Column}` placeholders, filled line by line).
- The tagged layout (`render_tagged`) has its own fixed type and is not affected.

## Goal
She can give any word or words on a label their own size, font and weight, and the printed label looks the way she set it.

## Success criterion
- In the designer, on a phone and on a computer, she selects one or more words and changes size, font and bold. The preview shows the change at once.
- A label like "Keuken" (small, regular) above "Bestek, plankjes…" (large, bold) prints as designed, inside the printable area, at the sizes she chose relative to each other.
- With automatic size on, the whole text still grows or shrinks to fit the label, keeping her relative sizes. Wrapping and Dutch hyphenation keep working in mixed lines.
- Existing saved templates, MQTT print buttons, automations and list printing behave exactly as before. A plain `text` request renders byte-for-byte as it does today.
- A saved template keeps its styling, and list printing fills `{Column}` placeholders inside styled text.

## Appetite
8.

## Out of scope
- Colours, underline, italic, letter spacing and alignment per word. Alignment stays per label.
- Styling in the tagged layout.
- Styled text through the MQTT or automation API beyond what saved templates carry. A plain `text` stays plain.
- Fonts that aren't bundled now.

## Done artifact
A merged PR into casey/ios-redesign with green tests. cc1 rebuilt from it, and a printed label with mixed sizes and fonts checked against its preview.

## Verdict
build. The riskiest assumption is that selecting a word and styling it in a contenteditable field works well on a phone, inside the iOS-style sheet layout. The cheapest test is a throwaway page with the editor and its style bar, tried on an iPhone, before the renderer work starts. Second risk: auto-fit with mixed sizes. Sizes stored as steps relative to the auto size (for example S, M, L, XL), not as fixed points, keep auto-fit meaningful. Decide that in the design.
