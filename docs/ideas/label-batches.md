# Label batches: a list in, a stack of labels out

Status: graduated
Started: 2026-12-18
Card: COS-797

## Destination
One print run turns a list into finished labels: addresses for a stack of envelopes, or a set of
house labels (freezer, boxes, caravan). Casey and Emma both print it, without DYMO's own software.

## Problem and people
"We address every Christmas card by hand" and "ten freezer labels means ten prints". One household,
two people (niche, sharp need a few times a year). Before: a list of people or things; after: envelopes
to the post box, labels on boxes. Today: handwriting, or Label Studio one label at a time.

## Why now
Christmas cards this month (asked 18 Dec, so the batch has days, not weeks) and regular parcels.
Since 18 Dec Label Studio on cc1 gives a scriptable print path to the DYMO (`/api/print`).

## Open questions
1. Where does the address list live today (a Contacts group, a spreadsheet, Emma's phone)? No list
   means building an address book first, which is a different and bigger idea.

## Resolved
- One-off run from a list, a script, or built into the designer? - Built into the designer, no hacking (Casey, 18 Dec 2026)

## Fog
- Emma printing from her own phone or laptop: tailnet access, the designer on a small screen.
- Deutsche Post letter stamps (Internetmarke) print on DYMO labels; worth a look for the cards?

## Out of scope
- Parcels: with DHL out, a sender sticker is a saved template printed with copies, which the app already does.
- DHL parcel labels: they are 102 x 210 mm for DYMO's wide 4XL/5XL; the 450's head is 56 mm. DHL's
  Mobile Paketmarke prints at the Packstation from a QR code (Casey, 18 Dec 2026).

## Slices
- [x] 1. Batch print: load a CSV (one row per label) into a saved template's fields, preview every label, print them all in one run - blocked by nothing
- [ ] 2. Saved lists: keep named lists in the app (e.g. Christmas cards) to tick off and reprint next year - blocked by 1
- [ ] 3. Contacts as a source: pick a Contacts group instead of a CSV, if that is where the list lives - blocked by 1

## Verdict
Graduate (18 Dec 2026): Casey wants batches built into the designer; what is left (list source, fork or upstream, the UI) is about what to build. Slice 1 goes to openspec-explore.
