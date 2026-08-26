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

## Workflow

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

Write for the reader before exposing the method trace. The diagnosis must remain understandable if every LP identifier and workflow-stage label is removed.

- Start with the concrete problem, its effect on recoverability, and severity in plain language. Do not lead with codes or stage names.
- Never output bare LP identifiers such as `(LP-03, LP-05, LP-07)` or an unexplained stage chain such as `ATOMIZE–LINEARIZE–FLOW`.
- When method trace helps, cite at most three directly relevant rules and format each as `Plain-language rule name (LP-XX): application to this passage`. Explain the primary rule in one or two sentences; use up to three short sentences only when the application or uncertainty needs it. Keep secondary rules to one concise sentence each.
- Treat workflow stages the same way: pair the label with its reader-facing action, such as `Separate the events first (ATOMIZE)`. Put detailed trace in section 3 by default; include it in section 1 only when it materially clarifies the diagnosis.
- Omit technical trace when the user explicitly requests only a clean rewrite or another narrower deliverable.

### 1. Prioritized assessment

Give the main issue, severity, affected material, reader impact, and evidence limit in plain language. Name the earliest failed dependency by its practical action; add its stage label only as a secondary aid.

### 2. Rewritten version

Provide the bounded rewrite, `No material rewrite recommended`, or `No complete rewrite recommended`. Keep Developmental additions after a separate Structural result.

### 3. Material structural changes

Name each material change, its reason, and what was preserved; write `None` when restraint is correct. When an audit trace is useful, expand every cited rule or stage here rather than listing bare identifiers.

### 4. Remaining gaps or uncertainties

Report missing inputs, unresolved relations/referents, alternatives, and evidence or authorization limits.

## Boundaries

- Preserve every material source unit unless omission is authorized; preserve position, role attribution, modality, evidence status, register, and relevant ambiguity.
- Never invent a premise, relation, warrant, identity, motive, fact, evidence, source, referent, or intent.
- Never infer contrast, cause, or concession merely from rhetorical tension. Use a connector only for a confirmed or source-recoverable relation; otherwise keep neutral adjacency and report uncertainty.
- Do not rewrite text already fit for its task and audience merely to demonstrate activity.
- Stop before WRITE when intent, referent, relation, authority, evidence, or temporal basis is not safely recoverable.
- Do not access external or private sources without separate authorization for a named need; minimize reproduction of personal text.
- Do not claim comprehension gains, experimental effectiveness, or production reliability from fixture or prompt replay alone.

## Quality Standard

Before returning, verify meaning preservation, role attribution, relation support, mode compliance, restraint, privacy, and unresolved gaps. Expand or remove every LP identifier and workflow-stage label that an ordinary reader could not understand from the surrounding sentence.
