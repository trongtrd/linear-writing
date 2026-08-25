# Provenance

## Ownership

Linear Prose v1.0 and the Linear Writing Agent Skill are created and owned by Trương Đức Trọng. The owner has authorized this implementation, its derivative artifacts, MIT licensing, and public distribution.

## Canonical method source

The skill is distilled from an immutable local snapshot identified as **Linear Prose v1.0**, dated 2026-08-25. Its canonical guide is `linear-prose.md`; the controlled source set also includes a source manifest, implementation plan, evidence matrix, gap register, decision log, validation cases, and validation report.

The local snapshot is excluded from the public Git payload. It is not required at runtime and is not silently refreshed or copied into installed skill packages.

## Transformation into an Agent Skill

The human-readable guide was converted into executable behavior through:

- LP-01 through LP-12 as decision rules;
- the dependency protocol `FRAME -> ATOMIZE -> MAP -> LINEARIZE -> FLOW -> WRITE -> AUDIT`;
- Structural Mode as the default;
- a separately authorized Developmental Mode;
- the four-part `ReviewOutput` contract;
- stop-and-report behavior for missing information;
- meaning-preservation, role-attribution, privacy, evidence, and external-source boundaries;
- deterministic fixture contracts and independent forward-test prompts.

The public skill does not reproduce the complete canonical guide. It packages the smallest maintained instruction and reference set needed for reliable execution.

## Scholarly provenance

Linear Prose v1.0 is informed by Ho Le Vu's dissertation and relevant materials from Modules 1-3 of the *Thieu Nang* course. This is an acknowledgment of intellectual provenance, distinct from copyright ownership of this implementation.

## Evidence boundary

Deterministic validation proves packaging and contract structure only. Prompt replay demonstrates behavior only for the tested prompts, agent, and environment. Neither establishes experimental improvement in reader comprehension, universal transfer across genres or languages, or error-free production use.

Validation artifacts generated during development remain outside the public package unless deliberately curated for release.
