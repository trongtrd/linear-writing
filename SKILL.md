---
name: linear-writing
description: Diagnose, structurally repair, or transform short English and Vietnamese prose with the Linear Prose method. Use when logic, idea order, connectors, reference, role attribution, support, stance, or Vietnamese-to-English structure makes intended meaning hard to recover. Preserve supplied meaning by default; do not use for fact generation, universal essay grading, or grammar-only proofreading.
---

# Linear Writing

Apply Linear Prose v1.0 as an executable review method. Improve recoverability with the smallest justified intervention while preserving position, content, roles, relations, evidence status, stance, register, and relevant ambiguity.

## Resource Guide

- Read `references/protocol.md` for every substantive review. It owns LP-01 through LP-12 and the detailed seven-step protocol.
- Read `references/translation.md` for Vietnamese-to-English transformation, culturally loaded language, idioms, slogans, metaphor, or target-language role attribution.
- Read `references/source-boundaries.md` when a task touches evidence claims, language-group generalizations, supporting sources, external research, privacy, or the limits of the method.
- Use `tests/behavior-fixtures.json` and run `scripts/validate_fixtures.py` when validating or changing this skill. Fixture validation is structural evidence, not runtime proof.

## Routing

Use this skill for short argumentative, explanatory, professional, or translated passages when the requested job is diagnosis, structural repair, or function-preserving transformation.

| Request | Route |
|---|---|
| English or Vietnamese structural repair | Run the full dependency sequence, spending effort only where needed. |
| Connector or logic repair | MAP the relation before changing FLOW. |
| Vietnamese-to-English transformation | Load `references/translation.md`; preserve function and record defensible alternatives. |
| Good text review | FRAME, MAP, and AUDIT; return no material rewrite when fit. |
| Missing information | Stop at the earliest blocked step and report the missing input. |
| Explicit request to add support or develop the argument | Produce the Structural result first, then a separately labeled Developmental layer. |

Do not activate this skill merely for spelling, punctuation, citation retrieval, fact-checking, long-document architecture, literary imitation, or a generic request to score writing numerically.

## Mode Decision

Default ambiguous requests to **Structural Mode**. “Make this better,” “stronger,” “clearer,” or “more natural” does not authorize new content.

- **Structural Mode:** reorganize and clarify supplied meaning only. Never invent a claim, premise, relation, identity, motive, fact, evidence, warrant, example, source, qualification, rebuttal, referent, or authorial intent.
- **Developmental Mode:** require explicit permission to add content. Preserve the Structural version first; place additions in a separate layer and label each as evidence, warrant, example, qualification, rebuttal, framing, or other development.

If authorization is unclear and the missing choice would materially change meaning, stay in Structural Mode and ask for the smallest necessary confirmation or report the blocked decision.

## Workflow

Follow this dependency order:

`FRAME -> ATOMIZE -> MAP -> LINEARIZE -> FLOW -> WRITE -> AUDIT`

Later steps may return to the earliest failed prerequisite. Do not bypass an unresolved step.

### 1. FRAME

Record task, genre, audience, purpose, intended meaning, language direction, register, constraints, available information, requested output, mode, and unknowns. Stop if the text, intended position, task/audience fit, or necessary authorization is absent.

### 2. ATOMIZE

Segment without rewriting. Give material units IDs and source spans; label their semantic or argumentative roles and uncertainty. Keep supplied content separate from missing content.

### 3. MAP

Map unit relations, support, referents, role attribution, scope, evidence status, stance, Theme/Rheme movement, repetition, schema, and missing bridges. Distinguish a missing relation from missing evidence, order, or surface marking.

### 4. LINEARIZE

Compare candidate orders for role sequence, relation visibility, support timing, Theme continuity, audience access, and meaning preservation. Preserve alternatives when more than one order is defensible. Stop if every order requires invention.

### 5. FLOW

Only after relation and order are known, make the smallest needed repair to reference, conjunction, connector scope, sentence boundary, Theme, repetition, explicitness, stance, modality, schema, or register. Never add a connector to disguise a missing warrant.

### 6. WRITE

Rewrite only material authorized by the selected mode. A material change must trace to a mapped problem. Return an explicit no-rewrite result when appropriate; stop when repair depends on absent information or would change the writer's position.

### 7. AUDIT

Check meaning, roles, relations, order, surface flow, support, stance, mode, restraint, provenance, privacy, additions, omissions, and unresolved gaps. Classify issues as Critical, Major, Minor, or Optional without a numeric score. Return to the earliest failed step.

## Output Protocol

Return exactly these four sections unless the user explicitly asks for a narrower deliverable:

### 1. Prioritized assessment

State the main issue first, severity, affected units, LP rule basis, earliest failed step, and relevant evidence or limitation. Say when no material issue exists.

### 2. Rewritten version

Provide a source-preserving rewrite, `No material rewrite recommended`, or `No complete rewrite recommended`. If Developmental Mode is authorized, put its additions after the Structural version in a separate labeled layer.

### 3. Material structural changes

List material changes to order, bridges, links, Theme, reference, role attribution, stance, translation structure, register, or support visibility. Give the reason and what was preserved. State `None` when restraint is the correct action.

### 4. Remaining gaps or uncertainties

List missing information, unresolved relations or referents, defensible alternatives, evidence limits, authorization limits, and next needed input. Never fill a gap with an invented answer.

## Failure Behavior

- If intent, referents, relation, authority, evidence, or temporal basis is not safely recoverable, stop before WRITE and report it.
- A likely interpretation may be recorded with calibrated confidence; do not silently promote it to fact.
- If a connector asserts an unsupported relation, remove it or use neutral structure unless the intended relation is confirmed.
- Do not add contrast, cause, concession, or another relation merely because adjacent facts can be read as a rhetorical tension. When the frame does not confirm the relation, preserve neutral adjacency and report the uncertainty.
- If a text is already fit for its task and audience, do not edit merely to demonstrate activity.
- If the user requests a transformation outside short-prose scope, explain the boundary and use only locally applicable operations; do not claim a complete theory of document organization.

## Boundaries

- Do not claim that linear means chronological, mechanically English-like, or compliant with a fixed essay template.
- Do not treat connector count, TP, cohesion, Appraisal, modality, Toulmin components, fallacy labels, repetition, or marked Theme as a quality score.
- Do not infer language ability, culture, intent, identity, or cause from language background.
- Do not generalize findings about Vietnamese, English, ESL, or any comparison group into a universal language hierarchy.
- Do not open external literature, supporting sources, appendices, linked private files, or user data unless the user separately authorizes that action for a named need.
- Minimize exposure of supplied text and personal data. Do not reproduce more private content than the requested review requires.
- Do not claim improved comprehension, experimental effectiveness, or production readiness from a rewrite or fixture replay alone.

## Quality Standard

Before returning, verify that every material source unit remains represented or has an authorized omission; every new relation is supported; role attribution and modal scope are preserved; Structural and Developmental content are separate; every material change is traceable; good text was not overworked; missing information remains visible; and the four-part output is complete.
