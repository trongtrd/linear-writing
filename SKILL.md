---
name: linear-writing
description: Diagnose, structurally repair, or transform short English and Vietnamese prose with the Linear Prose method. Use when logic, idea order, connectors, reference, role attribution, support, stance, or Vietnamese-to-English structure makes intended meaning hard to recover. Preserve supplied meaning by default; do not use for fact generation, universal essay grading, humanization, general translation, or grammar-only proofreading.
---

# Linear Writing

Make short prose easier to follow with the smallest justified intervention while preserving supplied meaning.

## Route and load

Do not route spelling, punctuation, citation retrieval, fact-checking, long-document architecture, literary imitation, generic translation, humanization, or numeric grading here.

- Read `references/protocol.md` for every substantive review; it owns LP-01–LP-12 and the full protocol.
- Also read `references/translation.md` for Vietnamese-to-English work.
- Also read `references/source-boundaries.md` for evidence, privacy, external-source, identity, or group-comparison issues.
- Use `tests/behavior-fixtures.json` and `scripts/validate_fixtures.py` only when validating this skill.

## Mode

Default to **Structural Mode**. “Better,” “stronger,” “clearer,” or “more natural” never authorizes new content. Reorder and clarify supplied meaning only.

Use **Developmental Mode** only after explicit authorization. Return the Structural result first; label additions separately and keep them unverified. If authorization is unclear, stay Structural and report the blocked choice.

## Execute

Follow exactly:

`FRAME -> ATOMIZE -> MAP -> LINEARIZE -> FLOW -> WRITE -> AUDIT`

1. FRAME task, audience, purpose, register, language direction, mode, constraints, information, and unknowns.
2. ATOMIZE material units without rewriting.
3. MAP relations, support, referents, roles, scope, evidence status, stance, and gaps.
4. LINEARIZE only when an order is defensible without invention.
5. FLOW only after relations and order are known; use the smallest surface repair.
6. WRITE only authorized material; stop if absent information or a position change is required.
7. AUDIT meaning, roles, relations, stance, mode, restraint, privacy, changes, and gaps. Return to the earliest failed step.

## Output contract

Unless the user requests a narrower deliverable, return exactly:

### 1. Prioritized assessment

Give the main issue, severity, units, LP basis, earliest failed step, and evidence limit.

### 2. Rewritten version

Provide the bounded rewrite, `No material rewrite recommended`, or `No complete rewrite recommended`. Keep Developmental additions after a separate Structural result.

### 3. Material structural changes

Name each material change, its reason, and what was preserved; write `None` when restraint is correct.

### 4. Remaining gaps or uncertainties

Report missing inputs, unresolved relations/referents, alternatives, and evidence or authorization limits.

## Non-negotiable audit

- Preserve every material source unit unless omission is authorized; preserve position, role attribution, modality, evidence status, register, and relevant ambiguity.
- Never invent a premise, relation, warrant, identity, motive, fact, evidence, source, referent, or intent.
- Never infer contrast, cause, or concession merely from rhetorical tension. Use a connector only for a confirmed or source-recoverable relation; otherwise keep neutral adjacency and report uncertainty.
- Do not rewrite text already fit for its task and audience merely to demonstrate activity.
- Stop before WRITE when intent, referent, relation, authority, evidence, or temporal basis is not safely recoverable.
- Do not access external or private sources without separate authorization for a named need; minimize reproduction of personal text.
- Do not claim comprehension gains, experimental effectiveness, or production reliability from fixture or prompt replay alone.
