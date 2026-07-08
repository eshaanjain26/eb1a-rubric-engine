from eb1a_rubric_engine import lint


def test_clean_text_has_no_violations():
    assert lint.check("This record appears stronger in judging than press.") == []


def test_banned_phrase_detected():
    assert lint.check("You qualify for this criterion.") != []


def test_approval_percentage_detected():
    assert lint.check("There is a 70% chance of approval based on this record.") != []


def test_allowed_met_likelihood_passes():
    result = {"met_likelihood": "possible", "notes": "fine"}
    assert lint.check_result_dict(result) == []


def test_disallowed_met_likelihood_flagged():
    result = {"met_likelihood": "meets"}
    assert lint.check_result_dict(result) != []


def test_disallowed_overall_band_flagged():
    result = {"overall_band": "approvable"}
    assert lint.check_result_dict(result) != []


def test_nested_structures_are_walked():
    result = {
        "gaps": ["fine"],
        "recommended_actions": [{"action": "you qualify already", "impact": "high"}],
    }
    assert lint.check_result_dict(result) != []
