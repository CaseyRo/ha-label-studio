# Changelog

## 1.3.0

- New look, in the style of iOS: on a phone the label stays in view while you edit, with Print and a copies stepper at the bottom; the settings sit in tabs (Text, Image, Date, Layout); templates show as label thumbnails; dialogs open as sheets from the bottom; dark mode follows the system.
- Home Assistant hints (templates, MQTT buttons) only show inside Home Assistant; `/api/status` reports `home_assistant`.

## 1.2.0

- Print a list: one label per row of a CSV or vCard file (a Contacts group export), with `{Column}` placeholders, a preview of every label and one print run in row order. Nothing prints while a row cannot be drawn.

## 1.1.1

- The tagged layout's title is set in Bricolage Grotesque Bold, as in the design (was Figtree Black).

## 1.1.0

- The tagged layout (`"layout": "tagged"`): a tag, a large title, a line under it, a boxed code and a QR code, black on white or inverted. Used for inventory labels from Homebase.
- Figtree is included as the font for the tagged layout.

## 1.0.0

First public release.

- Label designer with live preview, fonts, automatic text fitting and hyphenation.
- One image per label: a Material Design icon, an emoji or a QR code, left, right, above or below the text.
- Dates filled in when printing, and Home Assistant templates in text and QR codes.
- Templates, each published as a print button in Home Assistant through MQTT discovery.
- All LabelWriter 400/450 label sizes, favourites and per-label print corrections.
- Optional network printer (CUPS with DYMO's driver, announced over Bonjour/AirPrint).
- Interface that follows your Home Assistant theme.
