# Contributing

## Rubric changes

Each file under `rubrics/` cites a specific regulation subsection and USCIS Policy Manual section. When you propose a change:

1. Cite the specific source (Policy Manual section, AAO decision, or regulation text) backing the change.
2. Keep the four sections intact: what qualifies, what USCIS discounts, common RFE patterns, scoring anchors.
3. Do not add language that predicts approval odds, tells a reader they "qualify," or gives filing instructions. The compliance lint in `eb1a_rubric_engine/lint.py` runs in CI against rubric text too.

## Code changes

- Run `pytest` before opening a pull request.
- New model providers or output formats should not change the JSON Schemas in `schema/` without a version bump and a note in the pull request explaining what breaks for existing callers.

## Reporting a compliance gap

If you find an output that slips past the lint (a phrase that reads as legal advice, an approval prediction, anything in that family), open an issue with the exact output. That is treated as a priority bug, not a style nitpick.

## Code of conduct

Be direct, be specific, cite sources. Disagreement on rubric interpretation is normal; USCIS guidance itself is not always crisp. Bring the citation, not just the opinion.
