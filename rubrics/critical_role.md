<!-- criterion_key: critical_role | version: 1 -->
<!-- Source: 8 CFR 204.5(h)(3)(viii); USCIS Policy Manual Vol. 6, Part F, Chapter 2, §B.1 Criterion 8 -->

# Rubric: Leading or critical role for distinguished organizations

## What qualifies (step-1 parameters)

- Two-part test: (1) the person performed in a leading OR critical role for an organization, establishment, or a division/department thereof; (2) that organization or division has a distinguished reputation.
- Leading role: evidence the person is/was a leader, title with matching duties helps.
- Critical role: performance of significant importance to the organization's or division's outcomes. Title does not decide it; performance does. A supporting role qualifies when the performance was important enough.
- Division-level framing is allowed: a critical role for a distinguished division of a larger company can qualify even when the person is not senior company-wide.
- Distinguished reputation factors: size and longevity (contextual, not decisive), customer-base scale, media coverage; for academic units, national rankings and government research grants; for startups, significant funding from government, VC, or angels commensurate with stage and industry.
- Evidence of experience must include letters from employers (8 CFR 204.5(g)(1)); detailed first-hand letters are explicitly called out as particularly helpful here.

## What USCIS discounts

- Title-only claims with no evidence of what the person's performance changed.
- Letters with general praise and no specifics on why the role was leading or critical.
- Organization reputation asserted without evidence (no coverage, rankings, funding, or scale data).
- Routine senior-engineer/manager duties presented as critical without outcome linkage.

## Common RFE patterns

- Role documented but organization's distinguished reputation not established (or vice versa).
- Missing employer letters.
- Critical-role claim resting on the org chart rather than documented outcomes.

## Ghost signals

- org_reputation_evidence: funding raised, rankings, media coverage, customer scale.
- outcome_linkage: metrics tying the person's work to organizational results.

## Scoring anchors

```json
{
  "20": "Standard role at an organization with no reputation evidence; title-only documentation.",
  "40": "Clear role at a documented organization, but the leading/critical showing is thin (no outcome linkage or employer letters yet).",
  "60": "Employer letters plus outcome evidence documenting a leading or critical role for an organization or division with documented reputation.",
  "80": "Leading/critical roles at two or more distinguished organizations, or one deep engagement with strong outcome metrics, letters, and reputation documentation.",
  "95": "Executive or linchpin roles at organizations with national/international standing, documented outcomes of field-visible scale, comprehensive letters."
}
```
