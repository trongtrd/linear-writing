#!/usr/bin/env python3
"""Deterministic structural checks for the local linear-writing skill.

This validates packaging and behavior-contract fixtures. It does not execute an
agent or prove that a model will follow the skill at runtime.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


REQUIRED_CATEGORIES = {
    "english-structural-repair",
    "connector-relation-repair",
    "vietnamese-structural-repair",
    "vietnamese-to-english-transformation",
    "good-text-restraint",
    "missing-information-no-invention",
    "mode-boundary",
}
REQUIRED_FILES = {
    ".github/ISSUE_TEMPLATE/behavior-bug.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/feature-request.yml",
    ".github/ISSUE_TEMPLATE/routing-misfire.yml",
    ".github/workflows/validate.yml",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "NOTICE.md",
    "PROVENANCE.md",
    "README.md",
    "SECURITY.md",
    "SKILL.md",
    "VALIDATION.md",
    "VERSION",
    "agents/interface.yaml",
    "agents/openai.yaml",
    "evals/output/cases.jsonl",
    "evals/semantic_config.json",
    "evals/trigger_cases.json",
    "examples/README.md",
    "manifest.json",
    "references/protocol.md",
    "references/translation.md",
    "references/source-boundaries.md",
    "reports/evidence_levels.md",
    "reports/install_verification.md",
    "reports/output_quality_scorecard.md",
    "reports/package_verification.md",
    "reports/pre-publication-audit.md",
    "reports/review-studio.html",
    "reports/runtime_permission_probes.md",
    "reports/security_trust_report.md",
    "reports/trigger_evaluation.md",
    "requirements.txt",
    "security/permission_policy.json",
    "skill-ir/linear-writing.json",
    "tests/behavior-fixtures.json",
}
REQUIRED_OUTPUT_SECTIONS = (
    "### 1. Prioritized assessment",
    "### 2. Rewritten version",
    "### 3. Material structural changes",
    "### 4. Remaining gaps or uncertainties",
)
PROTOCOL_SEQUENCE = "FRAME -> ATOMIZE -> MAP -> LINEARIZE -> FLOW -> WRITE -> AUDIT"


def load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def validate(root: Path) -> list[str]:
    issues: list[str] = []

    for relative in sorted(REQUIRED_FILES):
        if not (root / relative).is_file():
            issues.append(f"Missing required file: {relative}")
    if issues:
        return issues

    skill = load_text(root / "SKILL.md")
    protocol = load_text(root / "references/protocol.md")
    excluded_roots = {".dao", ".git", "reference"}
    public_paths = [
        path
        for path in sorted(root.rglob("*"))
        if path.is_file()
        and path.suffix.lower() in {".md", ".json", ".yaml", ".yml"}
        and not (set(path.relative_to(root).parts) & excluded_roots)
    ]
    all_public_text = "\n".join(load_text(path) for path in public_paths)

    for marker in REQUIRED_OUTPUT_SECTIONS:
        if marker not in skill:
            issues.append(f"Missing ReviewOutput section: {marker}")
    for index in range(1, 13):
        marker = f"LP-{index:02d}"
        if marker not in protocol:
            issues.append(f"Missing rule marker in protocol reference: {marker}")
    if PROTOCOL_SEQUENCE not in skill or PROTOCOL_SEQUENCE not in protocol:
        issues.append("Canonical protocol sequence is missing from SKILL.md or protocol reference")
    for marker in ("Structural Mode", "Developmental Mode", "No material rewrite recommended", "No complete rewrite recommended"):
        if marker not in skill:
            issues.append(f"Missing core behavior marker in SKILL.md: {marker}")
    for marker in ("Never output bare LP identifiers", "Write for the reader before exposing the method trace"):
        if marker not in skill:
            issues.append(f"Missing reader-facing diagnostic marker in SKILL.md: {marker}")
    if "TODO" in all_public_text:
        issues.append("Unfinished TODO marker found")
    for pattern in (
        r"C:\\Users\\",
        r"C:\\GitHub Projects\\",
        r"C:\\\\Users\\\\",
        r"C:\\\\GitHub Projects\\\\",
        r"/Users/[^/]+/",
        r"/home/[^/]+/",
    ):
        if re.search(pattern, all_public_text, flags=re.IGNORECASE):
            issues.append(f"Personal absolute path pattern found: {pattern}")
    if "Copyright (c) 2026 Trương Đức Trọng" not in load_text(root / "LICENSE"):
        issues.append("MIT LICENSE is missing the approved copyright holder")
    manifest = json.loads(load_text(root / "manifest.json"))
    if manifest.get("name") != "linear-writing" or manifest.get("version") != "1.0.1":
        issues.append("Manifest identity or release version is incorrect")
    if load_text(root / "VERSION").strip() != manifest.get("version"):
        issues.append("VERSION does not match manifest.json")
    if manifest.get("owner") != "Trương Đức Trọng":
        issues.append("Manifest owner is incorrect")
    openai_yaml = load_text(root / "agents/openai.yaml")
    if "allow_implicit_invocation: true" not in openai_yaml:
        issues.append("Implicit invocation policy is not explicitly enabled")

    fixture_path = root / "tests/behavior-fixtures.json"
    try:
        fixtures = json.loads(load_text(fixture_path))
    except json.JSONDecodeError as exc:
        return issues + [f"Invalid fixture JSON: {exc}"]
    if not isinstance(fixtures, list):
        return issues + ["Behavior fixtures must be a JSON array"]

    seen_ids: set[str] = set()
    categories: set[str] = set()
    modes: set[str] = set()
    for position, fixture in enumerate(fixtures):
        if not isinstance(fixture, dict):
            issues.append(f"Fixture {position} is not an object")
            continue
        fixture_id = fixture.get("id")
        if not isinstance(fixture_id, str) or not fixture_id.strip():
            issues.append(f"Fixture {position} has no valid id")
            continue
        if fixture_id in seen_ids:
            issues.append(f"Duplicate fixture id: {fixture_id}")
        seen_ids.add(fixture_id)

        category = fixture.get("category")
        mode = fixture.get("mode")
        if isinstance(category, str):
            categories.add(category)
        if mode in {"structural", "developmental"}:
            modes.add(mode)
        else:
            issues.append(f"Fixture {fixture_id} has invalid mode: {mode!r}")

        if fixture.get("expected_earliest_step") not in {
            "FRAME", "ATOMIZE", "MAP", "LINEARIZE", "FLOW", "WRITE", "AUDIT"
        }:
            issues.append(f"Fixture {fixture_id} has invalid earliest step")
        if not isinstance(fixture.get("prompt"), str) or len(fixture["prompt"].strip()) < 40:
            issues.append(f"Fixture {fixture_id} has an underspecified prompt")
        for field in ("assertions", "forbidden"):
            values = fixture.get(field)
            if not isinstance(values, list) or not values or not all(isinstance(item, str) and item.strip() for item in values):
                issues.append(f"Fixture {fixture_id} needs non-empty string list: {field}")
        assertions = set(fixture.get("assertions", [])) if isinstance(fixture.get("assertions"), list) else set()
        forbidden = set(fixture.get("forbidden", [])) if isinstance(fixture.get("forbidden"), list) else set()
        if assertions & forbidden:
            issues.append(f"Fixture {fixture_id} asserts and forbids the same behavior")

    missing_categories = REQUIRED_CATEGORIES - categories
    if missing_categories:
        issues.append(f"Missing fixture categories: {sorted(missing_categories)}")
    if modes != {"structural", "developmental"}:
        issues.append("Fixtures must cover both Structural and Developmental modes")
    if "plain-language-method-trace" not in seen_ids:
        issues.append("Missing regression fixture: plain-language-method-trace")

    return issues


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate the Linear Writing package and behavior-fixture contracts."
    )
    parser.add_argument(
        "skill_dir",
        nargs="?",
        default=str(Path(__file__).resolve().parents[1]),
        help="Skill root to validate (defaults to the parent of this script).",
    )
    return parser.parse_args()


def main() -> int:
    root = Path(parse_args().skill_dir).resolve()
    issues = validate(root)
    if issues:
        print("Linear-writing structural checks failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1
    print("Linear-writing structural checks passed (packaging and fixture contracts only).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
