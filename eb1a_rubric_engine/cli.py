"""Command-line entry point.

    python -m eb1a_rubric_engine.cli score --criterion judging --profile p.json --evidence e.json
    python -m eb1a_rubric_engine.cli merits --profile p.json --results results.json
"""

from __future__ import annotations

import argparse
import json
import sys

from eb1a_rubric_engine import engine


def _load(path: str):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def cmd_score(args: argparse.Namespace) -> int:
    profile = _load(args.profile)
    evidence = _load(args.evidence)
    try:
        result = engine.score_criterion(args.criterion, profile, evidence, model=args.model)
    except engine.ComplianceError as e:
        print(f"COMPLIANCE LINT FAILED: {e}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


def cmd_merits(args: argparse.Namespace) -> int:
    profile = _load(args.profile)
    criterion_results = _load(args.results)
    try:
        result = engine.score_final_merits(profile, criterion_results, model=args.model)
    except engine.ComplianceError as e:
        print(f"COMPLIANCE LINT FAILED: {e}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="eb1a-rubric-engine")
    parser.add_argument("--model", default=engine.DEFAULT_MODEL)
    sub = parser.add_subparsers(dest="command", required=True)

    p_score = sub.add_parser("score", help="score a single criterion")
    p_score.add_argument("--criterion", required=True, choices=sorted(__import__("eb1a_rubric_engine").CRITERIA))
    p_score.add_argument("--profile", required=True)
    p_score.add_argument("--evidence", required=True)
    p_score.set_defaults(func=cmd_score)

    p_merits = sub.add_parser("merits", help="run the holistic final-merits pass")
    p_merits.add_argument("--profile", required=True)
    p_merits.add_argument("--results", required=True, help="JSON array of already-scored criterion results")
    p_merits.set_defaults(func=cmd_merits)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
