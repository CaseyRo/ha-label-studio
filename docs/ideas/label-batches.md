# Label batches: a list in, a stack of labels out

Status: open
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
1. Is there still a batch of Christmas cards to address before Christmas, and how many? No: the trigger
   is gone until next season. Yes: a one-off print run from the list, with nothing built, tests the idea for real.
2. Where does the address list live today (a Contacts group, a spreadsheet, Emma's phone)? No list
   means building an address book first, which is a different and bigger idea.
3. How often is there a batch: one Christmas run plus a few house-label sessions a year (a script is
   enough), or often enough that both of you want it in the designer itself?
4. With DHL out, does anything stay for parcels (a sender sticker), or do parcels leave this idea?

## Resolved

## Fog
- Emma printing from her own phone or laptop: tailnet access, the designer on a small screen.
- Batch printing upstream in madeby0203/ha-label-studio, or local only next to it.
- Deutsche Post letter stamps (Internetmarke) print on DYMO labels; worth a look for the cards?

## Out of scope
- DHL parcel labels: they are 102 x 210 mm for DYMO's wide 4XL/5XL; the 450's head is 56 mm. DHL's
  Mobile Paketmarke prints at the Packstation from a QR code (Casey, 18 Dec 2026).

## Verdict
