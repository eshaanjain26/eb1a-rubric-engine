<!-- criterion_key: scholarly_articles | version: 1 -->
<!-- Source: 8 CFR 204.5(h)(3)(vi); USCIS Policy Manual Vol. 6, Part F, Chapter 2, §B.1 Criterion 6 -->

# Rubric: Authorship of scholarly articles

## What qualifies (step-1 parameters)

- Authorship of scholarly articles in the field, in professional or major trade publications or other major media.
- A scholarly article reports original research, experimentation, or philosophical discourse; written by a researcher/expert; generally peer reviewed; typically has footnotes/endnotes/bibliography.
- Peer-reviewed conference proceedings count, the Manual notes conferences that peer review and publish accepted presentations qualify.
- For non-academic fields, an article qualifies when written for learned persons in that field.
- Outlet test: intended audience (professional journals) or relative circulation/readership (major media).
- Step 1 is met by qualifying authorship regardless of caliber; caliber (venue rank, authorship position, citations) is weighed at step 2, the Manual names journal impact factor and first/senior/sole authorship as step-2 quality factors.

## What USCIS discounts

- Blog posts, white papers, and marketing content without scholarly apparatus.
- Predatory-journal publications (undermine rather than help).
- Non-peer-reviewed preprints alone (can support the record; weaker as the sole basis).
- Articles outside the claimed field of endeavor.

## Common RFE patterns

- Venue legitimacy questioned (no impact factor, suspect editorial process).
- Middle-author papers only, with no evidence of the person's specific contribution.
- Publications clustered years ago, sustained-acclaim question at step 2.
- Trade-press bylines presented as scholarly without the learned-audience showing.

## Ghost signals

- citation_trajectory: citations per publication and per year.
- venue_rank: impact factor or field ranking per venue.
- authorship_position: first/senior/sole vs. middle across the record.

## Scoring anchors

```json
{
  "20": "No peer-reviewed publications; blog or trade bylines only.",
  "40": "One or two peer-reviewed papers, middle authorship or low-visibility venues.",
  "60": "Several peer-reviewed publications including first- or senior-author work in recognized field venues.",
  "80": "A steady publication record in strong venues (documented impact factor or ranking), mostly first/senior/sole authorship, with an active recent trajectory.",
  "95": "Publications in the field's top venues over a sustained period, predominantly first/senior/sole authorship, with citation evidence placing the record high relative to the field."
}
```
