# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Casey and Emma, one household. They use it as much on a phone (in the kitchen, at the caravan) as on the Mac at the desk. The job: put a clear label on a thing, a box or an envelope.

## Product Purpose

Design and print labels on the household DYMO LabelWriter 450 from any device, without DYMO's own software. The moment that matters most is the quick one-off: type a word, maybe add an icon, print, done in under a minute. Saved templates and printing a list (Christmas envelopes from a Contacts export) come after that.

## Positioning

The preview is drawn by the same renderer that prints, so what you see is exactly what comes out of the printer. It prints straight to the DYMO on cc1 from any phone or computer on the tailnet.

## Operating Context

- Runs on cc1 in Docker at http://cc1:8099 (Tailscale); `~/dev/label-studio` holds the compose file and `dymo_forward.py`, which passes print jobs to cc1's CUPS queue because Docker on macOS cannot see USB.
- Default roll: 99010 (89 × 28 mm); 11354 (57 × 32 mm) is the other favourite. The printer has a 56 mm head.
- Casey's fork CaseyRo/ha-label-studio of madeby0203/ha-label-studio, a Home Assistant add-on. The page must keep working inside Home Assistant (ingress, theme variables), even though Casey runs it standalone. The fork's main is the head of an open upstream PR (madeby0203/ha-label-studio#1), so fork-only work lives on branches until that PR is decided.

## Capabilities and Constraints

- Label content: text (wraps, hyphenates, sizes itself to fit), font, weight, alignment, an icon (Material Design Icons search or an emoji) or a QR code with position and size, a date (today when printed, or a fixed date) with a format, margins.
- Every LabelWriter 400/450 label size, favourites and per-label print corrections, copies.
- Templates: save, load, delete. Print a list: CSV or vCard, `{Column}` placeholders, up to 500 rows, preview of every label, nothing prints while a row cannot be drawn.
- Printer settings: direct USB or CUPS, favourites, default label, optional network sharing.
- One server-rendered Jinja page with vanilla JS, no build step. The preview is a 1-bit PNG at 300 dpi from `/api/preview`.

## Brand Commitments

- Name: Label Studio. Mark: the peel-label glyph (`mdi-peel-label`, inline SVG in the page).
- The renderer bundles Bricolage Grotesque and Figtree (label titles and tagged layout).

## Evidence on Hand

- Real labels printed so far: the caravan labels ("ADRIA ADORA" pill, "Romkes", phone number, plate box "MOL-KE 542"). Freezer, spice and Wi-Fi labels in the preview copy are made-up samples.
- No testimonials or usage numbers; do not invent any.

## Product Principles

1. The label is the hero: the preview is the truth, everything else serves it.
2. Quick one-off first: from opening the page to a printed label in under a minute, on a phone as well as on the Mac.
3. Show what is needed when it is needed; it must never feel like a settings screen.
4. Grown-up and warm: not corporate like DYMO's software, not cute or childish.
