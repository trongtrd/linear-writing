<p align="center">
  <img src="assets/linear-writing-hero.png" alt="Linear Writing turns tangled ideas into a recoverable sequence from premise to conclusion" width="100%">
</p>

# Linear Writing

**Repair the reasoning path in prose—without changing what the writer means.**

Linear Writing is a Codex Agent Skill for short English and Vietnamese prose whose grammar may be acceptable but whose ideas are hard to follow. It diagnoses order, logical relations, connectors, reference, participant roles, support, and stance, then returns a meaning-preserving structural repair.

```bash
npx skills add trongtrd/linear-writing --skill linear-writing --global --yes
```

```text
Use $linear-writing to revise this passage in Structural Mode. Preserve all supplied meaning and report missing information instead of inventing it: [paste passage]
```

## See the difference

These realistic cases show the method working beyond a one-sentence connector fix:

| Case | Before | After |
| --- | --- | --- |
| **English incident narrative** | Opens with the wallet's return, then jumps backward across the train, café, distraction, and escalator. | Starts from the earliest anchored event, groups the distraction and discovery, and preserves the one timing relation the source actually establishes. |
| **Vietnamese economic brief** | Mixes headline growth, trade imbalance, quarterly performance, sector drivers, risks, and attribution in one dense progression. | Establishes the headline first, isolates the trade qualification, then moves through timing, drivers, the annual target, and risks. |

[Read the complete Before/After comparisons →](examples/real-world-before-after.md)

The examples also retain unresolved information instead of inventing it: the English source does not fully locate the escalator event relative to the train doors, while the Vietnamese source does not give `chuyển biến này` a unique referent.

[Explore the behavior-contract examples →](examples/README.md)

Version: `1.0.1` · Status: active · Maturity: governed · Review: quarterly<br>
License: [MIT](LICENSE) · Owner: Trương Đức Trọng

## Why use it?

Many writing tools polish sentences. Linear Writing works one level earlier: it checks whether a reader can recover the intended reasoning in the right order.

Use it when a passage has:

- a recommendation before its grounds;
- a connector that asserts the wrong relation;
- an unclear pronoun, actor, or affected party;
- a claim whose support or scope is difficult to recover;
- Vietnamese structure that must be transformed—not translated mechanically—into English;
- missing information that should be reported rather than guessed.

The method follows a fixed dependency sequence:

```text
FRAME -> ATOMIZE -> MAP -> LINEARIZE -> FLOW -> WRITE -> AUDIT
```

<p align="center">
  <img src="assets/linear-prose-workflow.png" alt="Linear Writing seven-step workflow: Frame, Atomize, Map, Linearize, Flow, Write, and Audit" width="100%">
</p>

## What you get

Every full review has the same four-part contract:

1. **Prioritized assessment** — the most important issue and earliest failed step.
2. **Rewritten version** — a conservative structural repair, or a clear stop decision.
3. **Material structural changes** — what moved, changed, or stayed untouched.
4. **Remaining gaps or uncertainties** — what cannot be safely resolved from the supplied text.

If the passage is already structurally fit, the skill may return **“No material rewrite recommended.”** If a safe rewrite would require invented information, it returns **“No complete rewrite recommended.”**

Assessments lead with a plain-language diagnosis. LP identifiers and workflow stages appear only when useful, and every technical label is paired with a short explanation of what it means for the supplied passage.

## Choose the right tool

| Your request | Use Linear Writing? | Why |
| --- | --- | --- |
| Repair idea order, relations, reference, roles, support, or stance | Yes | This is the core capability. |
| Transform Vietnamese prose into clear professional English while preserving roles and uncertainty | Yes | The skill supports structural transformation with an audit trail. |
| Add new evidence, examples, warrants, or qualifications | Only with explicit permission | This activates a separately labeled Developmental layer. |
| Fix spelling, punctuation, or grammar only | No | Use a proofreader or grammar checker. |
| Make prose sound less AI-generated | No | Use a humanization or style-editing tool. |
| Translate general content without structural diagnosis | No | Use a translation tool. |
| Research facts or retrieve citations | No | Use a research or citation tool. |

## Structural and Developmental modes

**Structural Mode is the default.** It may reorganize and clarify supplied meaning, but it may not invent premises, evidence, logical relations, identities, motives, or facts.

**Developmental Mode requires explicit authorization.** The skill preserves a Structural result first, then puts every proposed addition in a separate, clearly labeled, unverified layer.

## Installation

### Skills CLI

The one-line command above uses the third-party open-source [`skills`](https://github.com/vercel-labs/skills) CLI. The repository was successfully discovered as one installable skill, and a project-scoped copy installation was reproduced in a temporary directory with:

```bash
npx skills add trongtrd/linear-writing --list
npx skills add trongtrd/linear-writing --skill linear-writing --agent codex --yes --copy
```

### Manual installation

Clone directly into the user skill directory:

```bash
git clone https://github.com/trongtrd/linear-writing.git "$HOME/.agents/skills/linear-writing"
```

PowerShell:

```powershell
git clone https://github.com/trongtrd/linear-writing.git "$HOME\.agents\skills\linear-writing"
```

Codex normally detects skill changes automatically. Restart Codex if the skill does not appear.

## Trust by design

- **Meaning preservation:** supplied propositions, participant roles, modality, evidence status, register, and material ambiguity are protected by default.
- **No silent invention:** missing referents, authority, support, or timing trigger a stop-and-report response.
- **Privacy:** private context stays within the user-authorized task; external lookup is never implied by a writing request.
- **Minimal permissions:** the skill declares no network, subprocess, interactive, or runtime file-write capability.
- **Transparent evidence:** deterministic structure checks, recorded fixtures, model-executed evidence, and missing evidence are labeled separately.

## Validate

Run the same deterministic check used by the repository workflow:

```bash
python scripts/validate_fixtures.py
```

These checks prove package structure and fixture coverage, not universal model reliability. See [Validation](VALIDATION.md), [Evidence levels](reports/evidence_levels.md), and the [pre-publication audit](reports/pre-publication-audit.md) for the exact evidence boundary.

## Repository map

```text
SKILL.md                         Skill entrypoint and routing
references/                     Protocol, translation, and source boundaries
examples/                       Curated behavior demonstrations
tests/behavior-fixtures.json    Regression prompt contracts
evals/                          Trigger and output-evaluation fixtures
scripts/validate_fixtures.py    Deterministic validation
agents/                         Invocation and portable interface metadata
security/                       Zero-capability permission policy
reports/                        Release evidence and reviewer surfaces
reference/linear-prose-v1.0/    Canonical, read-only source snapshot (not runtime state)
```

## Limitations

- Linear means recoverable reasoning, not chronological or mechanically English-like writing.
- The method is not a numeric quality score or universal essay rubric.
- It does not claim experimental validation or guaranteed comprehension gains.
- It does not independently verify facts, citations, survey quality, or policy feasibility.
- Long documents may need to be reviewed section by section before a whole-document audit.

## Contributing and security

Behavior reports and focused improvements are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. For sensitive security issues, follow [SECURITY.md](SECURITY.md) instead of posting details in a public issue.

Copyright (c) 2026 Trương Đức Trọng. Released under the [MIT License](LICENSE). See [NOTICE.md](NOTICE.md) for attribution and [PROVENANCE.md](PROVENANCE.md) for source and evidence boundaries.
