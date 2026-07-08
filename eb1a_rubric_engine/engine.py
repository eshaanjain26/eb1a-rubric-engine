"""Core engine: load rubrics, build prompts, call the model, validate output.

The only function that talks to a model provider is `_call_model`. Swap
providers by replacing that one function and keeping its (prompt, system) ->
str contract.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

import jsonschema

from eb1a_rubric_engine import lint

ROOT = Path(__file__).resolve().parent.parent
RUBRICS_DIR = ROOT / "rubrics"
PROMPTS_DIR = ROOT / "prompts"
SCHEMA_DIR = ROOT / "schema"

DEFAULT_MODEL = os.environ.get("EB1A_ENGINE_MODEL", "claude-sonnet-4-5")


class ComplianceError(RuntimeError):
    """Raised when a model output fails the compliance lint or schema validation."""


def load_rubric(criterion_key: str) -> tuple[str, str]:
    """Return (rubric_body, scoring_anchors_json_text) for a criterion.

    rubric_body is everything before the "## Scoring anchors" heading.
    scoring_anchors is the fenced json block under that heading, as raw text.
    """
    path = RUBRICS_DIR / f"{criterion_key}.md"
    if not path.exists():
        raise FileNotFoundError(f"no rubric for criterion_key={criterion_key!r} at {path}")
    text = path.read_text(encoding="utf-8")

    marker = "## Scoring anchors"
    if marker not in text:
        raise ValueError(f"rubric {path} has no '{marker}' section")

    body, _, anchors_section = text.partition(marker)

    match = re.search(r"```json\s*(\{.*?\})\s*```", anchors_section, re.DOTALL)
    if not match:
        raise ValueError(f"rubric {path} has no fenced json scoring-anchors block")

    return body.strip(), match.group(1).strip()


def _read_template(name: str) -> str:
    return (PROMPTS_DIR / name).read_text(encoding="utf-8")


def _read_schema(name: str) -> dict:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def _render(template: str, **slots: str) -> str:
    out = template
    for key, value in slots.items():
        out = out.replace("{" + key + "}", value)
    return out


def build_profile_summary(profile: dict[str, Any]) -> str:
    lines = [f"{k}: {v}" for k, v in profile.items()]
    return "\n".join(lines)


def build_evidence_block(evidence: list[dict[str, Any]]) -> str:
    if not evidence:
        return "(no evidence supplied for this criterion)"
    blocks = []
    for i, item in enumerate(evidence, start=1):
        blocks.append(
            f"{i}. [{item.get('evidence_id', f'item-{i}')}] "
            f"{item.get('title', '(untitled)')} "
            f"({item.get('evidence_type', 'unknown type')}, {item.get('date_of_event', 'undated')})\n"
            f"   {item.get('description', '')}"
        )
    return "\n".join(blocks)


def build_criterion_prompt(criterion_key: str, profile: dict, evidence: list[dict]) -> str:
    rubric_body, scoring_anchors = load_rubric(criterion_key)
    compliance_rules = _read_template("compliance_rules.md")
    schema = _read_schema("criterion_result.schema.json")
    template = _read_template("criterion_eval.prompt.md")
    return _render(
        template,
        compliance_rules=compliance_rules,
        rubric_body=rubric_body,
        scoring_anchors=scoring_anchors,
        profile_summary=build_profile_summary(profile),
        evidence_block=build_evidence_block(evidence),
        output_schema=json.dumps(schema, indent=2),
    )


def build_final_merits_prompt(profile: dict, criterion_results: list[dict]) -> str:
    compliance_rules = _read_template("compliance_rules.md")
    schema = _read_schema("final_merits.schema.json")
    template = _read_template("final_merits.prompt.md")
    return _render(
        template,
        compliance_rules=compliance_rules,
        profile_summary=build_profile_summary(profile),
        ten_criterion_outputs=json.dumps(criterion_results, indent=2),
        output_schema=json.dumps(schema, indent=2),
    )


def _call_model(prompt: str, model: str = DEFAULT_MODEL, temperature: float = 0.3) -> str:
    """The one function that talks to a model provider. Requires ANTHROPIC_API_KEY."""
    import anthropic

    client = anthropic.Anthropic()
    response = client.messages.create(
        model=model,
        max_tokens=2000,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}],
    )
    return "".join(block.text for block in response.content if block.type == "text")


def _parse_json_response(raw: str) -> dict:
    raw = raw.strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(json)?", "", raw).rstrip("`").strip()
    return json.loads(raw)


def score_criterion(
    criterion_key: str,
    profile: dict,
    evidence: list[dict],
    model: str = DEFAULT_MODEL,
) -> dict:
    """Run the per-criterion pass end to end: prompt, model call, schema check, lint."""
    prompt = build_criterion_prompt(criterion_key, profile, evidence)
    raw = _call_model(prompt, model=model)
    result = _parse_json_response(raw)
    result.setdefault("criterion_key", criterion_key)

    schema = _read_schema("criterion_result.schema.json")
    jsonschema.validate(result, schema)

    violations = lint.check_result_dict(result)
    if violations:
        raise ComplianceError(f"criterion={criterion_key}: {violations}")

    return result


def score_final_merits(
    profile: dict,
    criterion_results: list[dict],
    model: str = DEFAULT_MODEL,
) -> dict:
    """Run the holistic final-merits pass over already-scored criteria."""
    prompt = build_final_merits_prompt(profile, criterion_results)
    raw = _call_model(prompt, model=model)
    result = _parse_json_response(raw)

    schema = _read_schema("final_merits.schema.json")
    jsonschema.validate(result, schema)

    violations = lint.check_result_dict(result)
    if violations:
        raise ComplianceError(f"final_merits: {violations}")

    return result
