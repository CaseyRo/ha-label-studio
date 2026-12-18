---
name: Label Studio
description: Design and print DYMO labels from any device; the designer reads like Dutch station signage.
colors:
  sign-blue: "#003082"
  signal-yellow: "#ffc917"
  enamel-white: "#ffffff"
  platform-grey: "#e6e9ef"
  ink: "#141414"
  ink-muted: "#4a5163"
  placeholder: "#5f6778"
  line: "#c3c9d4"
  line-soft: "#dde1e8"
  hover-wash: "#eef1f6"
  tile-wash: "#cfdaf1"
  danger-red: "#c8102e"
  night-ground: "#00112e"
  night-panel: "#0b2552"
  night-band: "#001a45"
  night-ink-muted: "#b8c3d9"
  night-line: "#2a4373"
  night-line-soft: "#1c3563"
  night-hover: "#13306a"
  night-accent-ink: "#9cb9ff"
  night-placeholder: "#9aa8c4"
typography:
  display:
    fontFamily: "Hanken Grotesk, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif"
    fontSize: "25px"
    fontWeight: 800
    lineHeight: 1.2
  headline:
    fontFamily: "Hanken Grotesk, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif"
    fontSize: "20px"
    fontWeight: 800
    letterSpacing: "-0.01em"
  title:
    fontFamily: "Hanken Grotesk, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif"
    fontSize: "19px"
    fontWeight: 800
    letterSpacing: "-0.01em"
  action:
    fontFamily: "Hanken Grotesk, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif"
    fontSize: "18px"
    fontWeight: 800
  body:
    fontFamily: "Hanken Grotesk, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.45
  body-small:
    fontFamily: "Hanken Grotesk, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif"
    fontSize: "15px"
    fontWeight: 500
  label:
    fontFamily: "Hanken Grotesk, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif"
    fontSize: "13px"
    fontWeight: 700
  mono:
    fontFamily: "ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "13px"
    fontWeight: 400
  icon-small:
    fontFamily: "mdi"
    fontSize: "16px"
  icon:
    fontFamily: "mdi"
    fontSize: "20px"
  icon-large:
    fontFamily: "mdi"
    fontSize: "24px"
rounded:
  label: "4px"
  tile: "8px"
  control: "10px"
  surface: "12px"
  sign: "14px"
  sheet: "16px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "12px"
  lg: "16px"
  xl: "24px"
  xxl: "32px"
components:
  button-print:
    backgroundColor: "{colors.signal-yellow}"
    textColor: "{colors.sign-blue}"
    typography: "{typography.action}"
    rounded: "{rounded.surface}"
    height: "52px"
  button-print-done:
    backgroundColor: "{colors.sign-blue}"
    textColor: "{colors.enamel-white}"
  button-filled:
    backgroundColor: "{colors.sign-blue}"
    textColor: "{colors.enamel-white}"
    rounded: "{rounded.surface}"
    padding: "0 20px"
    height: "48px"
  button-plain:
    backgroundColor: "{colors.enamel-white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.surface}"
    padding: "0 20px"
    height: "48px"
  button-danger:
    backgroundColor: "{colors.danger-red}"
    textColor: "{colors.enamel-white}"
    rounded: "{rounded.surface}"
    height: "48px"
  band:
    backgroundColor: "{colors.sign-blue}"
    textColor: "{colors.enamel-white}"
    typography: "{typography.title}"
    height: "56px"
  template-chip:
    backgroundColor: "{colors.enamel-white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.surface}"
    padding: "0 16px 0 8px"
    height: "56px"
  pictogram-tile:
    backgroundColor: "{colors.sign-blue}"
    textColor: "{colors.enamel-white}"
    rounded: "{rounded.tile}"
    size: "40px"
  icon-tile:
    backgroundColor: "{colors.tile-wash}"
    textColor: "{colors.sign-blue}"
    rounded: "{rounded.tile}"
    size: "48px"
  segment-active:
    backgroundColor: "{colors.sign-blue}"
    textColor: "{colors.enamel-white}"
    height: "44px"
  field:
    backgroundColor: "{colors.enamel-white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    height: "44px"
  text-field:
    backgroundColor: "{colors.enamel-white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.surface}"
    padding: "14px 16px"
  toast:
    backgroundColor: "{colors.sign-blue}"
    textColor: "{colors.enamel-white}"
    rounded: "{rounded.surface}"
    padding: "12px 18px"
---

# Design System: Label Studio

## Overview

**Creative North Star: "The Station Sign"**

A label is a sign for a thing, so the designer is built like Dutch station signage: a blue band overhead, the label itself mounted on a white enamel sign panel edged in yellow, the word set big and bold, its pictogram in a square tile beside it. Everything else (templates, tabs, rows of settings) sits quietly on a cool platform-grey ground so the sign stays the loudest object on the page.

The palette is three voices with fixed jobs. Blue is wayfinding: the band, selection, filled controls, the pictogram tiles. Yellow is the one thing to do: Print, and the sign panel's edge that points at what will be printed. White is the surface information is mounted on. At night the ground turns night-blue, the panels a deeper blue, and the label preview stays white, so the sign still reads as the brightest thing on screen.

Density is phone-first and tap-sized: 44px minimum targets, 56px rows and chips, a sticky sign at the top and a fixed print bar at the bottom. It rejects the grey settings-form editor and toolbar-heavy label software; nothing is decorative, and there is no gradient, glass or ornament.

**Key Characteristics:**
- Blue band, white sign panel with a 3px yellow edge, platform-grey ground.
- One yellow action per screen: Print.
- Hanken Grotesk at 800 for every sign-like word; 600 for controls; 400 for body.
- Square pictogram tiles (blue, 8px corners) pair an icon with a word.
- Light and dark sets share structure; only surfaces and ink swap.
- The palette holds inside Home Assistant; only light or dark follows HA's theme.

## Colors

A signage palette: one deep wayfinding blue, one signal yellow, white enamel, and cool blue-greys between them.

### Primary
- **Sign Blue** (`sign-blue`): the band, selection (active segment, selected tab underline in light), filled buttons, the copies counter, pictogram tiles on template chips, the toast, and the text colour on yellow. In light it is also the accent ink for links and chevrons and the focus ring.

### Secondary
- **Signal Yellow** (`signal-yellow`): only the Print action (print bar and the print button in dialogs) and the sign panel's 3px edge. Also the focus ring on blue surfaces (band buttons, copies counter), where blue focus would vanish.

### Neutral
- **Enamel White** (`enamel-white`): panels, chips, fields and dialogs' surfaces in light; always the label preview's paper.
- **Platform Grey** (`platform-grey`): the page ground in light; dialogs also sit on it. In dark it becomes the active-segment fill.
- **Ink** (`ink`): text in light.
- **Ink Muted** (`ink-muted`): secondary text, roll subtitle, stepper label, inactive tabs.
- **Placeholder** (`placeholder`): input placeholders (light).
- **Line** (`line`) / **Line Soft** (`line-soft`): control borders, and the dividers inside panels and lists.
- **Hover Wash** (`hover-wash`): hover fill on rows, plain buttons, segments, inline code.
- **Tile Wash** (`tile-wash`): unselected icon-picker tiles in light.
- **Danger Red** (`danger-red`): delete, preview errors, failed list rows, error toast.

### Dark set
Applied by `:root.dark` (Home Assistant dark theme) and by `prefers-color-scheme: dark` when standalone. **Night Ground** (`night-ground`) is the page, **Night Panel** (`night-panel`) the sign panel, chips and fields, **Night Band** (`night-band`) the band; dialog headers stay Sign Blue in both modes, so they stand clear of the night sheet. Ink becomes white, muted ink `night-ink-muted`, lines `night-line` / `night-line-soft`, hover and icon tiles `night-hover`. Accent ink (links, Change, chevrons, tab underline, slider) becomes **Night Accent Ink** (`night-accent-ink`), the focus ring becomes white, and selection inverts to Platform Grey with Sign Blue text. Sign Blue, Signal Yellow and Danger Red do not change.

### Named Rules
**The One Yellow Rule.** Signal Yellow marks Print and the sign's edge, nothing else. A second yellow element tells the eye there are two things to do.

**The White Label Rule.** The label preview is a server-rendered black-on-white image and always sits on white, in dark mode too. It is the printout, not part of the palette; never tint, invert or theme it.

**The Palette Stays Rule.** Inside Home Assistant the signage palette holds; only light or dark follows the HA theme. HA's primary or accent colour never replaces Sign Blue.

## Typography

**Interface Font:** Hanken Grotesk (variable, 400 to 800, bundled as two woff2 subsets served at `webfont/hanken-latin` and `webfont/hanken-latin-ext`), falling back to the system UI stack.
**Mono:** `ui-monospace, SFMono-Regular, Menlo` at 13px, only for template placeholders in the Home Assistant help.
**Icons:** Material Design Icons, the webfont the app serves as `mdi`, in three sizes: 16px in the template delete badge, 20px beside text (segments, chevrons, links, dialog buttons, the copies stepper), 24px standing alone (band buttons, Print, pictogram tiles).

**Character:** A plain, slightly warm grotesque that goes from quiet body text to heavy sign lettering on one axis. Weight, not size, carries the hierarchy: sizes stay between 13 and 25px.

### Hierarchy
- **Display** (800, 25px, 1.2): dialog titles, set on the blue dialog header.
- **Headline** (800, 20px, -0.01em): section headings such as Templates.
- **Title** (800, 19px, -0.01em): the app name in the band.
- **Action** (800, 18px): the Print button. The label text area is 18px at 600 so typing feels like setting the sign.
- **Body** (400 to 700, 16px, 1.45): everything else. Controls, tabs and segments at 600; row keys, chip names and links at 700; active tab and segment at 800. 16px is also the floor for inputs so iOS does not zoom.
- **Body Small** (500, 15px): notes, hints, roll subtitle, help panels, list sizes, batch captions and preview errors.
- **Label** (700, 13px): the caption inside stacked dialog fields.

### Named Rules
**The Sign Weight Rule.** Anything that names a thing (app name, headings, chip names, the roll name, Print) is 700 or 800. Controls are 600. Body is 400. Never use weight below 400 or above 800.

**The Tabular Count Rule.** Counts and measurements (copies, slider outputs) use tabular figures.

## Layout

Phone first, one column. The band is sticky at the top (56px plus the safe area). Directly under it the sign panel is sticky too, on a ground-coloured strip, so the label stays in view while the controls scroll beneath. The print bar is fixed at the bottom: a Copies label, a stepper and a yellow Print that takes the rest of the width. The page carries 96px of bottom padding to clear it. Content gutters are 16px; the template strip scrolls sideways edge to edge with scroll-snap.

Order on a phone: sign, templates, then the Text / Image / Date / Layout tabs and their rows. Rows are 56px high with a 100px key column and the control filling the rest.

From 900px the page becomes a grid (max 1200px, 32px padding and gap): the sign, print bar and templates on the left in a sticky column, the 420px controls panel on the right. The label frame grows (40px padding, up to 320px tall), templates wrap, Print stops at 320px wide and aligns right, and band buttons show their text labels. On phones shorter than 720px the preview shrinks to 13vh so the text field stays visible above the print bar. Inside the Home Assistant frame under 870px the band hides its own name and mark, since HA already shows them.

Spacing steps are 4, 8, 12, 16, 24 and 32px; 10px and 14px appear as inner gaps and paddings.

## Elevation & Depth

Mostly flat, with depth reserved for the things that float. The sign panel is the only resting surface with a shadow; chips, fields and panels are separated by 1px lines on the ground. The print bar casts a faint upward shadow on a phone, and dialogs and the toast lift clearly above everything.

### Shadow Vocabulary
- **Sign lift** (`0 1px 2px rgba(0,22,64,.08), 0 8px 24px rgba(0,22,64,.1)`; dark `0 8px 24px rgba(0,0,0,.45)`): the sign panel only.
- **Label edge** (`0 0 0 1px` line colour plus `0 2px 6px rgba(0,22,64,.12)`): the white label preview inside the sign, so paper reads as paper.
- **Print bar** (`0 -4px 16px rgba(0,22,64,.06)`): phone print bar.
- **Sheet** (`0 24px 64px rgba(0,0,0,.35)`) over a `rgba(0,16,48,.45)` backdrop: dialogs.
- **Toast** (`0 8px 24px rgba(0,0,0,.28)`).

### Named Rules
**The One Raised Sign Rule.** Only the sign panel has a resting shadow. Templates, fields and lists stay flat and use lines.

## Shapes

Softly squared corners, stepping up with the size of the surface: 4px on the label preview, 8px on tiles, 10px on controls, 12px on chips, buttons and fields, 14px on the sign panel, 16px on dialogs (top corners only when a dialog is a bottom sheet). The delete badge on a template chip is the only circle. Tiles are exact squares. Borders are 1px lines; the 3px yellow sign edge and the 3px tab underline are the only heavy strokes.

## Components

### Buttons
- **Print:** Signal Yellow with Sign Blue text, Action type, 52px high, 12px corners, printer icon. Hover brightens slightly, press scales to .98. After a print it turns Sign Blue with white text for a moment.
- **Filled:** Sign Blue, white text, 48px, 12px corners; the confirming action in dialogs.
- **Plain:** panel surface with a 1px line, ink text, 48px; hover wash.
- **Danger:** Danger Red with white text, for confirming a delete.
- **Link:** no box, accent ink at 700, often with a leading or trailing icon (Save current, Change).
- **Band buttons:** 44px square on the band, white icon, 12% white wash on hover, yellow focus ring; the text label appears from 900px.
- **Focus:** a 3px solid ring in the focus colour (Sign Blue in light, white in dark) with 1 to 2px offset.

### Stepper
Two 44px plain square buttons around a 44px Sign Blue count with white 19px/800 tabular figures. The count's focus ring is yellow.

### Template chips
Small sign panels: 56px high, white with a 1px line and 12px corners, a 40px Sign Blue pictogram tile on the left and the template name at 700. Hover turns the border accent ink. A 28px round delete badge sits on the top-right corner, shown on hover or always on touch screens.

### Inputs / Fields
- **Row controls** (select, date): 44px, 1px line, 10px corners, panel surface, 600 text, an accent-ink chevron at the right. Hover darkens the border to muted ink.
- **Label text area:** 112px minimum, 12px corners, 18px/600, padding 14px 16px.
- **Dialog fields:** stacked, a 13px/700 caption inside a 12px-cornered box with the value below; focus rings the whole box.
- **Checkboxes and sliders** use the native control tinted with the accent.

### Segmented controls
A bordered strip with 10px corners and 1px dividers, 44px segments at 600. The active segment is filled with the selection colour (Sign Blue, white text in light; Platform Grey, Sign Blue text in dark) at 800.

### Navigation
- **Band:** Sign Blue (Night Band in dark), 56px, the peel-label mark at 26px, the name at Title type, then icon buttons for Print a list and settings.
- **Tabs:** four equal columns, 48px, muted text at 600; the selected tab is ink at 800 with a 3px accent-ink underline.

### The Sign (signature component)
The label preview on a white (or night) panel with a 3px Signal Yellow edge, 14px corners and the sign lift. The preview image is centred on white with the label edge shadow. Below a soft divider, the roll row names the roll once (number and size at 800, its name in Body Small muted) with a Change link; the whole row opens a native select. While a preview loads the image fades to 55%.

### Pictogram tiles
Square icon tiles: on template chips 40px Sign Blue with a white icon; in the icon picker 48px or more in Tile Wash with a Sign Blue icon, a 2px accent inset on hover, and the selected tile filled with the selection colour and ringed.

### Dialogs
Bottom sheets on a phone (full width, 16px top corners, up to 92vh), centred 560px cards from 900px (760px for Print a list). The title sits on a blue header band at Display type. The body is on the platform ground; actions stick to the bottom on a ground-coloured strip with a top line, and fill the width equally on a phone. Opening slides up 28px and fades in over 260ms (`cubic-bezier(.16,1,.3,1)`).

### Toast
Sign Blue (Danger Red for errors), white 16px/700, 12px corners, centred above the print bar; slides up 12px and fades in over 200ms.

## Do's and Don'ts

### Do:
- **Do** keep Signal Yellow to Print and the sign panel's edge (The One Yellow Rule).
- **Do** show the label preview on white in both light and dark.
- **Do** pair a pictogram with a word in a square Sign Blue tile when a thing has an icon.
- **Do** set names, headings and Print at 700 to 800 in Hanken Grotesk.
- **Do** keep tap targets at 44px or more and inputs at 16px or more.
- **Do** define every new colour in both the light and the dark set, and use the custom properties rather than literal values.
- **Do** honour reduced motion: every transition and animation switches off.

### Don't:
- **Don't** add a second yellow element, a yellow heading or a yellow badge.
- **Don't** take Home Assistant's primary or accent colour for the band or selection; the palette holds inside HA.
- **Don't** tint, invert or recolour the label preview.
- **Don't** give chips, fields or panels a resting shadow; only the sign is raised.
- **Don't** build a toolbar of small icon buttons or a grey settings form around the label.
- **Don't** add gradients, glass or decorative illustration.
