<!-- criterion_key: high_salary | version: 1 -->
<!-- Source: 8 CFR 204.5(h)(3)(ix); USCIS Policy Manual Vol. 6, Part F, Chapter 2, §B.1 Criterion 9 -->

# Rubric: High salary or significantly high remuneration

## What qualifies (step-1 parameters)

- Salary or other remuneration high RELATIVE to others working in the field. The comparison is the whole test.
- "Has commanded" includes prospective compensation: a credible contract or job offer counts. For founders, significant funding (government, VC, angel, commensurate with stage and industry) supports the credibility of prospective compensation evidence.
- Evidence: tax returns, W-2s, pay statements, contracts, offer letters, paired with comparative data.
- Comparison sources the Manual points to: geographical or position-appropriate compensation surveys (BLS, DOL wage data, credible industry surveys) plus any organizational justification for paying above survey levels.
- Comparison validity factors: same field/occupation, same geographic area, comparable role level, same currency basis and year.
- Equity: highly valued equity holdings can enter via comparable evidence when high salary does not readily apply to an entrepreneur (flag as comparable-evidence path, not this criterion directly).

## What USCIS discounts

- Absolute income with no field-relative comparison, a large number alone does not carry the criterion.
- Comparisons to national averages when the field norm is the right baseline (or wrong geography/level).
- Unvested or speculative equity presented as remuneration under this criterion.
- Undocumented bonus or total-comp claims.

## Common RFE patterns

- No comparative survey data, or survey mismatched on geography, occupation, or seniority.
- Prospective offer without credibility evidence.
- Currency conversion or year mismatches in comparisons.

## Ghost signals

- percentile_estimate: user compensation vs. survey percentiles where data permits.
- comp_trajectory: multi-year documentation showing sustained high remuneration.

## Scoring anchors

```json
{
  "20": "Compensation documented but no comparative data; or compensation near field median.",
  "40": "Some comparison present but mismatched (wrong geography, level, or field) or the documented comp sits modestly above the median.",
  "60": "Documented compensation with a properly matched survey showing clear placement above field norms (e.g., top-decile territory).",
  "80": "Multi-year documented compensation at the top few percent for field and geography, matched surveys, employer justification letters.",
  "95": "Sustained compensation at the extreme top of the field with multiple independent comparative sources, plus corroborating market evidence (competing offers, funding-backed contracts)."
}
```
