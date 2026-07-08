<!-- criterion_key: awards | version: 1 -->
<!-- Source: 8 CFR 204.5(h)(3)(i); USCIS Policy Manual Vol. 6, Part F, Chapter 2, §B.1 Criterion 1 -->

# Rubric: Lesser nationally or internationally recognized prizes or awards

## What qualifies (step-1 parameters)

- The person received the prize or award. Team awards count when the person is a named recipient (trophy/medal/podium or named in the award announcement). Employer awards do not count for the individual.
- The award is nationally or internationally recognized and granted for excellence in the field of endeavor. Nobel-level prestige is NOT required at this step.
- Relevant recognition factors: national/international media coverage of the award, number of entrants or selectivity ratio, geographic scope of eligible competitors, reputation of the granting organization.
- Scholastic and early-career awards can qualify: awards open to members of a well-known national institution (R1/R2 doctoral university) or professional organization may be nationally recognized; "rookie of the year"-style awards limited to early-career professionals can qualify when they draw national coverage.
- Hackathon wins can qualify when the competition is national/international in scope with documented selectivity (e.g., major sponsored events); local or company-internal hackathons typically read as local recognition.

## What USCIS discounts

- Awards limited to a single locality, employer, or school with no external recognition.
- Employer-of-the-quarter style internal recognition.
- Participation certificates, honorable mentions with no documented selectivity.
- Awards where the person cannot document being a named recipient.
- Pay-to-enter awards with low or undisclosed selectivity.

## Common RFE patterns

- No evidence of the award's national/international recognition (media coverage, selectivity data, or granting-body reputation missing).
- Award criteria not shown to be excellence in the field (vs. service, participation, or membership tenure).
- Team award without documentation that the person is a named recipient.
- Undated or unverifiable award documentation.

## Ghost signals

- selectivity_ratio: entrants vs. winners where documented.
- award_media_coverage: independent coverage of the award itself.
- recurrence: multiple awards across years supports sustained acclaim (step 2).

## Scoring anchors

```json
{
  "20": "One or two local, school-only, or employer-internal awards; no documentation of external recognition or selectivity.",
  "40": "At least one award with plausible national scope but recognition evidence is thin: no selectivity data, no independent coverage of the award.",
  "60": "One or more awards with documented national recognition (selectivity ratio, granting-body reputation, or media coverage of the award), receipt clearly documented.",
  "80": "Multiple nationally or internationally recognized awards across different years, each with strong recognition documentation and clear excellence-in-field criteria.",
  "95": "A widely known international award (short of one-time-achievement level) plus additional recognized awards; recognition documentation is comprehensive and the awards span a sustained period."
}
```
