"""Tests for rubric loading and prompt building. No live API calls."""

import json

from eb1a_rubric_engine import CRITERIA, engine


def test_all_criteria_have_rubrics():
    for key in CRITERIA:
        body, anchors = engine.load_rubric(key)
        assert body.strip()
        parsed = json.loads(anchors)
        assert set(parsed.keys()) == {"20", "40", "60", "80", "95"}


def test_build_evidence_block_handles_empty_list():
    assert "no evidence" in engine.build_evidence_block([]).lower()


def test_build_evidence_block_formats_items():
    block = engine.build_evidence_block(
        [{"evidence_id": "ev-1", "title": "Sample", "evidence_type": "award", "date_of_event": "2025-01-01", "description": "desc"}]
    )
    assert "ev-1" in block
    assert "Sample" in block


def test_build_criterion_prompt_fills_all_slots():
    profile = {"field_of_endeavor": "test field"}
    evidence = []
    prompt = engine.build_criterion_prompt("judging", profile, evidence)
    assert "{rubric_body}" not in prompt
    assert "{scoring_anchors}" not in prompt
    assert "{profile_summary}" not in prompt
    assert "{evidence_block}" not in prompt
    assert "{output_schema}" not in prompt
    assert "{compliance_rules}" not in prompt
    assert "test field" in prompt


def test_build_final_merits_prompt_fills_all_slots():
    profile = {"field_of_endeavor": "test field"}
    results = [{"criterion_key": "judging", "strength_score": 50}]
    prompt = engine.build_final_merits_prompt(profile, results)
    assert "{ten_criterion_outputs}" not in prompt
    assert "{profile_summary}" not in prompt
    assert "test field" in prompt
