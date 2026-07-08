<!-- criterion_key: press | version: 1 -->
<!-- Source: 8 CFR 204.5(h)(3)(iii); USCIS Policy Manual Vol. 6, Part F, Chapter 2, §B.1 Criterion 3 -->

# Rubric: Published material about the person

## What qualifies (step-1 parameters)

- Published material ABOUT the person, relating to the person's work in the field. Must include title, date, and author; translations where needed.
- The person need not be the sole subject: material on a broader topic qualifies when it contains substantial discussion of the person's work and names the person in connection with it. Team coverage qualifies when the person is named or the record documents the person's significant role.
- Qualifying outlets: professional publications, major trade publications, or other major media (print, online, audio, video with transcript). Factors: intended audience (professional/trade) and relative circulation, readership, or viewership (major media).
- Podcast or video coverage counts with a transcript.

## What USCIS discounts

- Material about the employer or the employer's product that never discusses the person's work, the Manual draws this line explicitly.
- Marketing or paid content, including seemingly objective paid placements in major outlets.
- Brief mentions or quotes where the person is a source, not a subject.
- Outlets with no documented reach relative to the field.
- Self-published pieces, press releases, or content on the person's own platform.

## Common RFE patterns

- Missing title, date, or author on submitted material.
- No circulation/readership data establishing the outlet as major.
- Coverage is about the company; the person appears only in passing.
- Suspected pay-for-coverage without disclosure of editorial independence.

## Ghost signals

- outlet_reach: circulation or traffic figures for each outlet.
- coverage_depth: substantial-discussion vs. mention classification per item.
- independence: editorial vs. contributed/paid content.

## Scoring anchors

```json
{
  "20": "Mentions or quotes only, company-focused coverage, or self-published material.",
  "40": "One or two pieces with real discussion of the person's work, but in niche outlets with no documented reach, or missing title/date/author metadata.",
  "60": "Multiple pieces about the person's work in documented professional or trade outlets; metadata complete; at least one with substantial discussion.",
  "80": "Sustained coverage across several major trade or major media outlets over time, each substantially about the person's work, with reach documentation.",
  "95": "Profile-level coverage in internationally recognized major media plus recurring trade coverage; the body of material spans years and outlets."
}
```
