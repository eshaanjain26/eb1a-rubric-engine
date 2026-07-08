<!-- criterion_key: original_contribution | version: 1 -->
<!-- Source: 8 CFR 204.5(h)(3)(v); USCIS Policy Manual Vol. 6, Part F, Chapter 2, §B.1 Criterion 5 -->

# Rubric: Original contributions of major significance

## What qualifies (step-1 parameters)

- Two-part test: (1) the contribution is original, scientific, scholarly, artistic, athletic, or business-related; (2) it is of MAJOR SIGNIFICANCE to the field, not just to one employer or product.
- Major-significance evidence the Manual names: published research that provoked widespread commentary from others in the field; citation records high relative to others in the field; patented technology that attracted significant attention or commercialization; expert letters that specifically describe the contribution and its significance, corroborated by documentation.
- OSS adoption, standards adoption, or technology deployed widely across the industry can carry this when usage is documented (adoption metrics are the classic ghost signal here).
- Pending patents generally need additional support (detailed reference letters) to show originality.

## What USCIS discounts

- Funded, patented, or published work presented as sufficient on its own, the Manual states these show originality, not major significance.
- Contributions significant only to the employer (internal impact, revenue to one company) without field-level effect.
- Expert letters that recite definitions or make general praise without specifics and corroboration, letters "should not form the cornerstone" of the claim.
- Novelty claims without evidence anyone in the field responded, adopted, or built on the work.

## Common RFE patterns

- No causal chain from the person's specific contribution to a documented field-level effect.
- Citation counts presented without field-relative context.
- Letters from close collaborators only; recognition does not extend beyond personal acquaintances.
- Patent filed but no evidence of attention or commercialization.

## Ghost signals

- citation_trajectory: total and per-year citations, field-normalized where possible.
- adoption_metrics: OSS stars/downloads/dependents, deployments, standard inclusion.
- independent_commentary: others discussing the work without collaboration ties.

## Scoring anchors

```json
{
  "20": "Original work exists (papers, patents, products) but no evidence of field response; impact confined to the employer.",
  "40": "Some independent uptake: modest citations, small OSS adoption, or one corroborated expert letter; field-relative context missing.",
  "60": "Documented field response: citation record with comparative context, or adoption by multiple independent organizations, plus specific corroborated letters.",
  "80": "Widely cited or widely adopted work with clear field-relative evidence (high h-index for the field, commercialized patents, standards influence) and independent commentary.",
  "95": "A contribution the field visibly reorganized around: heavily cited relative to the field, broad commercialization or adoption, sustained independent commentary from non-collaborators."
}
```
