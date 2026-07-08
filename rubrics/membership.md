<!-- criterion_key: membership | version: 1 -->
<!-- Source: 8 CFR 204.5(h)(3)(ii); USCIS Policy Manual Vol. 6, Part F, Chapter 2, §B.1 Criterion 2 -->

# Rubric: Membership in associations requiring outstanding achievement

## What qualifies (step-1 parameters)

- Membership (current or past) in an association in the field that requires outstanding achievement of its members, judged by recognized national or international experts.
- The LEVEL of membership matters: general membership in a large professional body (e.g., standard IEEE/ACM membership) does not qualify; elevated grades can. The Policy Manual's worked example: IEEE-style fellow grade qualifies where nomination requires contributions that advanced the field and a council of experts plus a committee of current fellows judges nominations.
- Senior member grades sit between: they qualify only when the selection documentation shows achievement-based judging by recognized experts, not years-of-experience thresholds alone.
- AAAI-style fellows (significant sustained contributions judged by a panel of current fellows) is the Manual's second worked example.

## What USCIS discounts

- Membership based solely on: fee payment, subscription, years of experience, employment in the field, education level, or a simple recommendation letter, alone or in aggregate.
- Membership where the judging body is not shown to be recognized national/international experts.
- Honor societies with low selectivity bars.

## Common RFE patterns

- Bylaws or admission criteria for the SPECIFIC membership grade not provided.
- No evidence of who judges admissions and their standing as experts.
- Evidence shows requirements (dues, tenure) that undercut the outstanding-achievement claim.
- Stale membership with no recent evidence, raising sustained-acclaim questions at step 2.

## Ghost signals

- grade_selectivity: percentage of members holding the elevated grade (e.g., fellows as a fraction of total membership).
- judging_body_documentation: named expert panels in bylaws.

## Scoring anchors

```json
{
  "20": "General memberships only (dues- or tenure-based); no elevated grade.",
  "40": "An elevated grade (e.g., senior member) where selection criteria are partly achievement-based but expert judging is not clearly documented.",
  "60": "One membership grade with documented achievement-based admission judged by experts; bylaws or selection documentation in hand.",
  "80": "Fellow-level or equivalent membership in a major national/international association, with full documentation of expert judging and selectivity.",
  "95": "Multiple elite memberships (fellow-level or equivalent) across recognized associations, each with documented expert judging and very low selectivity ratios."
}
```
