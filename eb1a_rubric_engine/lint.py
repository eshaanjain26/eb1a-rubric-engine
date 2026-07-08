"""Compliance lint: flags language that reads as legal advice or an approval
prediction, per prompts/compliance_rules.md. Runs against every model output
before it's returned to a caller.
"""

from __future__ import annotations

import re

BANNED_PHRASES = [
    r"you meet the criterion",
    r"you satisfy the criterion",
    r"you qualify",
    r"you will be approved",
    r"you will be denied",
    r"will be approved",
    r"will be denied",
    r"we recommend filing",
    r"legal advice",
    r"guaranteed",
]

# Any digit sequence followed by "%" within ~40 characters of "approv" or "deni"
# catches phrasing like "a 70% chance of approval" without hard-coding every variant.
APPROVAL_PERCENTAGE_RE = re.compile(
    r"\d{1,3}\s?%[^.]{0,40}(approv|deni)|(?:approv|deni)[^.]{0,40}\d{1,3}\s?%",
    re.IGNORECASE,
)

_BANNED_RES = [re.compile(re.escape(p), re.IGNORECASE) for p in BANNED_PHRASES]

ALLOWED_MET_LIKELIHOOD = {"unlikely", "possible", "likely"}
ALLOWED_OVERALL_BAND = {"early", "developing", "competitive", "strong"}


def check(text: str) -> list[str]:
    """Return a list of violation descriptions found in `text`. Empty list means clean."""
    violations: list[str] = []
    for pattern, original in zip(_BANNED_RES, BANNED_PHRASES):
        if pattern.search(text):
            violations.append(f"banned phrase matched: {original!r}")
    if APPROVAL_PERCENTAGE_RE.search(text):
        violations.append("approval-probability percentage detected")
    return violations


def check_result_dict(result: dict) -> list[str]:
    """Walk a parsed JSON result dict and lint every string value, plus enum fields."""
    violations: list[str] = []

    def walk(value):
        if isinstance(value, str):
            violations.extend(check(value))
        elif isinstance(value, dict):
            for v in value.values():
                walk(v)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    walk(result)

    met = result.get("met_likelihood")
    if met is not None and met not in ALLOWED_MET_LIKELIHOOD:
        violations.append(f"met_likelihood {met!r} not in {sorted(ALLOWED_MET_LIKELIHOOD)}")

    band = result.get("overall_band")
    if band is not None and band not in ALLOWED_OVERALL_BAND:
        violations.append(f"overall_band {band!r} not in {sorted(ALLOWED_OVERALL_BAND)}")

    return violations
