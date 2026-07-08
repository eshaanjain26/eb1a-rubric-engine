<!-- criterion_key: commercial_success | version: 1 -->
<!-- Source: 8 CFR 204.5(h)(3)(x); USCIS Policy Manual Vol. 6, Part F, Chapter 2, §B.1 Criterion 10 -->

# Rubric: Commercial success in the performing arts

## What qualifies (step-1 parameters)

- Commercial success in the PERFORMING ARTS, shown by box office receipts or record/media sales figures. This criterion is volume-of-sales driven.
- The evidence must show the person's commercial success RELATIVE to others in similar performing-arts pursuits.
- Streaming and digital sales metrics are the modern analog of the regulation's physical-media language; present them with comparative context.
- Applies to performers, and can extend to key creative roles whose draw is documented in the receipts (bill-topping credit, named-draw evidence).

## What USCIS discounts

- The mere fact of having recorded, released, or performed, the Manual states this is insufficient by itself.
- Sales or attendance figures without comparison to similar pursuits.
- Critical acclaim without commercial numbers (belongs under press or awards instead).
- Non-performing-arts commercial success claimed here directly (software revenue, book sales outside performance), route to comparable evidence or other criteria.

## Common RFE patterns

- No third-party verification of receipts or sales figures.
- Numbers presented without genre/market context.
- The person's individual draw not distinguishable from an ensemble's.

## Ghost signals

- sales_percentile: chart positions, verified streaming numbers vs. genre norms.
- venue_scale: capacity and sell-through of performances.

## Scoring anchors

```json
{
  "20": "Performances or releases exist; no sales or box-office documentation.",
  "40": "Some verified numbers (streams, ticket sales) but modest scale or no comparative context.",
  "60": "Verified sales/receipts with comparative context showing above-norm commercial performance in the genre or market.",
  "80": "Chart placements, strong verified sales, or consistent sell-out receipts across engagements, clearly attributable to the person.",
  "95": "Documented top-of-market commercial performance (major chart positions, large verified box office) sustained across releases or seasons."
}
```
