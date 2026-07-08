<!-- criterion_key: exhibitions | version: 1 -->
<!-- Source: 8 CFR 204.5(h)(3)(vii); USCIS Policy Manual Vol. 6, Part F, Chapter 2, §B.1 Criterion 7 -->

# Rubric: Display of work at artistic exhibitions or showcases

## What qualifies (step-1 parameters)

- Two-part test: (1) the displayed work is the person's own work product; (2) the venue, virtual or physical, is an ARTISTIC exhibition or showcase. The Manual reads the "artistic" modifier strictly.
- Virtual exhibitions qualify.
- Step 1 is met by display alone regardless of caliber (the Manual says so explicitly); venue prestige, curation selectivity, and attendance are step-2 factors.
- Non-artistic showcases (trade shows, demo days) do NOT qualify here, they belong in a comparable-evidence argument, which should surface as a gap note for non-artist users.

## What USCIS discounts

- Display of work the person did not create.
- Non-artistic venues claimed under this criterion directly.
- Sales listings (galleries' commercial inventory pages) without exhibition context, when unaccompanied by curation evidence.

## Common RFE patterns

- Venue's artistic nature undocumented.
- Person's authorship of the displayed work not established.
- Group-show listings without the person's name in the program or catalog.

## Ghost signals

- venue_curation: juried vs. open-call selection, curator standing.
- exhibition_recurrence: solo shows vs. group shows, frequency across years.

## Scoring anchors

```json
{
  "20": "No artistic exhibitions; or displays where authorship or the venue's artistic nature is undocumented.",
  "40": "One or two group exhibitions with basic documentation (program listing, venue description).",
  "60": "Multiple exhibitions including juried or curated selections, with catalogs or programs naming the person.",
  "80": "A sustained exhibition record: solo shows, recognized venues, curation documentation, across multiple years.",
  "95": "Solo exhibitions at nationally or internationally recognized institutions with critical coverage, sustained over years."
}
```
