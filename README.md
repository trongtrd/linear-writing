# Linear Writing

**Make prose easier to follow—without changing what the writer means.**

Linear Writing is a Codex Agent Skill that diagnoses and repairs the structure of short English and Vietnamese prose while preserving supplied meaning. It turns **Linear Prose v1.0** into an executable review workflow.

## Quick start

Install with one command:

```bash
git clone https://github.com/trongtrd/linear-writing.git "$HOME/.agents/skills/linear-writing"
```

Then try:

```text
Use $linear-writing to revise this passage in Structural Mode. Preserve all supplied meaning and report missing information instead of inventing it: [paste passage]
```

## Before/After

When the writer confirms that the intended relation is conflict rather than cause:

**Before**

> Many evening students need a quiet place to study. Therefore, the library closes at 6 p.m. The university should extend the library's hours.

**After**

> Many evening students need a quiet place to study, but the library closes at 6 p.m. The university should extend the library's hours.

The skill replaces the false causal connector, preserves every supplied proposition, and does not invent demand, staffing, cost, or survey evidence.

Version: `1.0.0` · Status: active · Maturity: governed · Review: quarterly

License: [MIT](LICENSE) · Owner: Trương Đức Trọng

## What it does

Use Linear Writing when grammar is not the main problem and a passage is difficult to follow because of idea order, logical relations, connectors, reference, participant roles, support, stance, or Vietnamese-to-English structure.

The skill:

- preserves supplied meaning by default;
- maps relations before changing connectors;
- separates structural repair from content development;
- keeps participant roles, modality, evidence status, register, and ambiguity visible;
- leaves good text alone;
- stops rather than inventing missing premises, facts, identities, motives, or referents;
- returns a consistent four-part review.

It is not a universal essay grader, fact generator, citation-retrieval tool, or grammar-only proofreader.

## Installation details

Codex loads user skills from `$HOME/.agents/skills`. Clone the repository into that location:

### PowerShell

```powershell
git clone https://github.com/trongtrd/linear-writing.git "$HOME\.agents\skills\linear-writing"
```

### macOS or Linux

```bash
git clone https://github.com/trongtrd/linear-writing.git "$HOME/.agents/skills/linear-writing"
```

Codex normally detects skill changes automatically. Restart Codex if the skill does not appear.

Implicit invocation is enabled, so Codex may also select the skill when a request matches its description.

## Operating method

The dependency sequence is:

```text
FRAME -> ATOMIZE -> MAP -> LINEARIZE -> FLOW -> WRITE -> AUDIT
```

- **Structural Mode** is the default. It may reorganize and clarify supplied meaning but may not invent content.
- **Developmental Mode** requires explicit authorization. The skill preserves a Structural result first, then labels every proposed addition separately.

Every full review returns:

1. Prioritized assessment
2. Rewritten version
3. Material structural changes
4. Remaining gaps or uncertainties

See [`SKILL.md`](SKILL.md) for routing and [`references/protocol.md`](references/protocol.md) for LP-01 through LP-12.

## Examples

### Good-text restraint

For a passage whose limitation, relation, and scope are already proportionate, the skill may return:

```text
No material rewrite recommended.
```

### Missing information

When referents, authority, evidence, or a temporal basis cannot be safely recovered, the skill stops WRITE and returns:

```text
No complete rewrite recommended.
```

It then names the information needed to continue.

## Validate

The repository includes deterministic checks for packaging, protocol markers, mode coverage, fixtures, personal-path leakage, and the four-part output contract:

```bash
python scripts/validate_fixtures.py
```

These checks are structural evidence. Behavioral confidence comes from separate prompt replay; see [Validation](VALIDATION.md) for the test record and [Provenance](PROVENANCE.md) for the evidence boundary.

The audit suite also records trigger, output-fixture, trust, conformance, package, and install evidence under [`reports/`](reports/). See the [`pre-publication audit`](reports/pre-publication-audit.md) for the release decision and [`reports/evidence_levels.md`](reports/evidence_levels.md) before interpreting any score.

## Repository map

```text
README.md                       Public overview, installation, and quick start
CHANGELOG.md                    Release history
VERSION                         Machine-readable release version
SKILL.md                         Skill entrypoint and routing
agents/openai.yaml              UI metadata and invocation policy
references/protocol.md          LP-01–LP-12 and seven-step protocol
references/translation.md       Vietnamese and Vietnamese-to-English operations
references/source-boundaries.md Evidence, scope, privacy, and no-invention limits
tests/behavior-fixtures.json     Regression prompt contracts
scripts/validate_fixtures.py    Deterministic validation
VALIDATION.md                    Curated validation evidence and limits
manifest.json                    Version, owner, lifecycle, and review cadence
agents/interface.yaml           Portable activation and trust metadata
evals/                           Trigger and output-evaluation fixtures
reports/                         Release evidence and reviewer surfaces
```

## Design boundaries

- Linear means recoverable reasoning, not chronological or mechanically English-like writing.
- Connectors, thematic progression, Appraisal, modality, Toulmin components, repetition, and marked Theme are diagnostic tools—not numeric quality scores.
- The skill does not claim experimental validation or guaranteed comprehension gains.
- External research and private supporting sources require separate user authorization.
- The package has no third-party Python dependency and its validation script performs no network, subprocess, interactive, or runtime file-write operation.

## License and provenance

Copyright (c) 2026 Trương Đức Trọng. Released under the [MIT License](LICENSE).

See [NOTICE.md](NOTICE.md) for attribution and [PROVENANCE.md](PROVENANCE.md) for source and evidence boundaries.
