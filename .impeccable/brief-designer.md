# Brief: Label Studio designer, "Dutch signage"

## Job and audience
Casey and Emma, one household, on a phone (kitchen, caravan) as much as on the Mac. They want a clear label on a thing, a box or an envelope. The quick one-off matters most: open, type a word, maybe an icon, print, in under a minute. Working screen (Operate): familiar controls first, the world shows in the details.

## Outcome and proof
- Success: from opening the page to a printed label in under a minute, on a phone and on the Mac.
- The preview is the truth: drawn by the same renderer that prints, black on white, whatever the world around it.
- Real content: the caravan label, Christmas envelopes, freezer and spice jars. No invented claims.

## Direction: Dutch signage
- **Idea:** a label is a sign for a thing. One word, big, with its pictogram, readable from across the kitchen. From NS station and Schiphol wayfinding (Wissing, Mijksenaar).
- **Colour:** NS blue `#003082` carries the nav band and selection; NS yellow `#FFC917` only on the one primary action (Print) and as the edge of the label's sign panel; white sign panels; ink `#141414`; light grey ground `#E6E9EF`. Yellow never fills whole regions.
- **Type:** Hanken Grotesk (bundled with the app, not loaded from Google), bold for signs, plain for controls.
- **Signature move:** an icon always sits in its own square pictogram tile next to its word, as on a station sign: in the template row, in the icon picker, next to the chosen icon.
- **Phone:** blue nav band (mark, title, Print a list, settings); the label on a white sign panel edged in yellow, with the roll named once and "Change"; templates as small sign panels with their pictogram tile, plus "Save current"; Text / Image / Date / Layout tabs; a print bar fixed at the bottom with the copies stepper and the yellow Print.
- **Desktop (900 px and up):** the sign panel and templates on the left (sticky), the tabs and their controls in a panel on the right, Print under the label.
- **Dark mode** follows the system: the ground goes to deep night blue, panels to a darker blue, the label stays white, yellow stays the action.

## Scope and boundaries
- In: the designer page and its four dialogs (printer settings, save template, print a list, confirm), phone and desktop, light and dark.
- Untouched: what the app does, its API, the renderer, the print path, every element id the script relies on, the 277 tests.
- Anti-goals: a settings screen; DYMO's corporate software; cute; transit-app costume (no departure boards, platform numbers or train imagery as decoration).

## States to design
Empty text (the label shows a prompt), preview loading and preview error; Printing… → Printed → failed; no templates / one / many (scrolls); icon search with results and with none; QR instead of icon; Print a list (file chosen, previews loading, a bad row blocks printing); inside Home Assistant (hints shown) and standalone (hidden); long roll names (30256 Shipping) and a narrow 375 px phone.

## Constraints
- One Jinja page, vanilla JS, no build step; keeps working inside Home Assistant (follows its dark mode, keeps this palette).
- Contrast at least 4.5:1, tap targets at least 44 px, focus visible, reduced motion respected.
- Built on branch `casey/ios-redesign` (renamed as fits); not merged to main while the upstream PR madeby0203/ha-label-studio#1 is open.
