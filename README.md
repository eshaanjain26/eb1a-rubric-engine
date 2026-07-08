# EB-1A Rubric Engine

An open source scoring engine for the USCIS EB-1A extraordinary-ability criteria. Give it a profile and a list of evidence, and it runs an analytical, criterion-by-criterion assessment grounded in the regulation, in versioned rubrics, and in the USCIS Policy Manual, then outputs strict JSON: a strength score, gaps, likely adjudicator concerns, and concrete next actions.

This is not a form-filler or a static checklist. It is the same rubric-plus-LLM evaluation approach built for Greenprint, a full EB-1A case-management platform, released here as a standalone, self-hostable engine so other builders, attorneys, and applicants can use or extend it.

## Disclaimer

This is an informational self-assessment tool. It is not a law firm, does not give legal advice, and using it creates no attorney-client relationship. Outputs are analytical observations based on public USCIS policy, not predictions or legal opinions. Consult a licensed immigration attorney before making filing decisions.

## The 10 criteria

The engine scores the 10 EB-1A criteria at 8 CFR § 204.5(h)(3):

| Key | Criterion |
|---|---|
| `awards` | Lesser nationally/internationally recognized prizes or awards |
| `membership` | Membership in associations requiring outstanding achievement, judged by experts |
| `press` | Published material about the person in professional or major media |
| `judging` | Participation as a judge of the work of others |
| `original_contribution` | Original contributions of major significance |
| `scholarly_articles` | Authorship of scholarly articles |
| `exhibitions` | Display of work at artistic exhibitions or showcases |
| `critical_role` | Leading or critical role for a distinguished organization |
| `high_salary` | High salary or remuneration relative to the field |
| `commercial_success` | Commercial success in the performing arts |

Each criterion has a versioned rubric under `rubrics/`: what qualifies at step 1, what USCIS discounts, common RFE patterns, the "ghost signals" that strengthen a case beyond the bare regulatory text, and 5 scoring anchors (20/40/60/80/95).

## How it scores

1. **Per-criterion pass.** For each of the 10 criteria, the engine sends the rubric, the applicant's profile, and the evidence mapped to that criterion to Claude. The model returns strict JSON: `strength_score` (0-100), `met_likelihood` (`unlikely` / `possible` / `likely`, never a percentage), gaps, adjudicator concerns, and recommended actions with effort and impact.
2. **Final-merits pass.** The 10 criterion outputs feed a holistic read modeled on the USCIS Kazarian two-step analysis: an `overall_band` (`early` / `developing` / `competitive` / `strong`), a narrative summary, and top priorities.
3. **Compliance lint.** Every output is checked against a banned-language list before it's returned. No output may say "you meet the criterion," "you qualify," predict approval, or use a percentage of approval likelihood. See `prompts/compliance_rules.md`.

## Quickstart

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...

# Score one criterion
python -m eb1a_rubric_engine.cli score \
  --criterion judging \
  --profile examples/sample_profile.json \
  --evidence examples/sample_evidence.json

# Run the holistic final-merits read over all 10 scored criteria
python -m eb1a_rubric_engine.cli merits \
  --profile examples/sample_profile.json \
  --results examples/sample_criterion_results.json
```

Both commands print validated JSON to stdout and exit non-zero if the compliance lint flags anything in the model's output.

## Repository layout

```
rubrics/            10 versioned criterion rubrics (markdown, source-cited to 8 CFR + USCIS Policy Manual)
prompts/             Prompt templates: compliance rules, per-criterion eval, final-merits eval
schema/              JSON Schema for both output shapes
eb1a_rubric_engine/  The engine: rubric loader, prompt builder, Claude call, schema validation, lint
examples/            Synthetic sample profile/evidence, not a real case
tests/               Unit tests for the lint and prompt-building logic (no live API calls)
```

## Extending it

- **New or revised rubrics**: rubrics are plain markdown with a JSON scoring-anchors block. A pull request that cites the specific Policy Manual section or an AAO decision is the fastest way to get a rubric change reviewed.
- **A different model provider**: `eb1a_rubric_engine/engine.py` isolates the API call in one function. Swapping providers means replacing that function and keeping the prompt/schema contract the same.
- **A different visa category**: the rubric format generalizes to O-1 and EB-1B with different source citations. Contributions adding a second criteria set are welcome as a new top-level `rubrics/o1/` directory rather than a rewrite.

## Why this exists

Every open clause-extraction or document-analysis tool we found targets litigation or generic legal review. Static EB-1A/O-1 checklists exist, but none run an actual rubric-grounded evaluation the way an attorney reads a case. This repo is that missing piece, open, so the self-assessment step doesn't have to be a $300-500 opinion that goes stale in a few weeks.

## License

MIT. See `LICENSE`.
