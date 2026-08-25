# Linear Prose Rules and Protocol

This is the executable rule catalog for the `linear-writing` skill. Treat the rules as decision aids bounded by task, audience, genre, language, authorization, and available information.

Canonical dependency order: `FRAME -> ATOMIZE -> MAP -> LINEARIZE -> FLOW -> WRITE -> AUDIT`.

## LP-01 through LP-12

### LP-01 — Frame the communicative situation

Establish genre, task, audience, purpose, intended meaning, language direction, register, constraints, available information, requested output, and mode before diagnosis. Mark unknowns instead of inferring them from language background.

### LP-02 — Keep evidence and cause status visible

Keep structure, cohesion, stance, support, provenance, reliability, and causal status distinct. Label evidence-dependent method claims as empirical finding, author interpretation, teaching heuristic, operational synthesis, or open question when that distinction matters.

### LP-03 — Decompose before editing

Separate idea units and their roles before reordering, linking, compressing, or rewriting. Maintain source spans and distinguish present content from missing content.

### LP-04 — Recover the relation before the link

Name the linked units, semantic relation, scope, explicitness, assumed schema, and any missing bridge before judging a connector. Surface marking cannot repair an unknown relation or absent warrant.

Do not infer a contrast merely because one fact is favorable and another is limiting. A connector such as `however`, `therefore`, or `because` requires a confirmed or source-recoverable relation; otherwise retain neutral adjacency and mark the relation unresolved.

### LP-05 — Select a recoverable information flow

Choose an order that makes intended reasoning recoverable for the target audience while preserving meaning. Linear means recoverable, not chronological or mechanically English-like. Record alternatives when several orders are defensible.

### LP-06 — Treat repetition and Theme as functional choices

Judge repetition, reference, Theme choice, markedness, and topic shifts by function and audience effect, not frequency. Preserve useful repetition or foregrounding.

### LP-07 — Use the smallest justified surface repair

Repair reference, conjunction, connector scope, distance, explicitness, and surface flow only after relation and order are known. A connector must represent an established relation and must not create false causality, contrast, sequence, or evidence.

### LP-08 — Make support and source status visible

Identify proposition type—such as fact, inference, attribution, illustration, assumption, or argument—plus claim, grounds, warrant, backing, source or assumed knowledge, scope, and example function. In Structural Mode, report missing support rather than supplying it.

### LP-09 — Calibrate stance and force

Match modality, qualification, Engagement, source, time, scope, and dialogic force to supplied support, audience, and purpose. Preserve the difference between possibility, ability, prediction, obligation, and certainty; keep qualification distinct from rebuttal.

### LP-10 — Test warrants, evidence, and rebuttal fit

Map claim, grounds, warrant, backing, qualifier, alternative, and rebuttal. Test relevance, scope, similarity, authority, generality, and task fit. Use fallacy labels only as prompts for explaining a reasoning failure.

### LP-11 — Preserve function in structural translation

For Vietnamese-to-English transformation, preserve communicative function, semantic relations, participant roles, scope, register, evidence status, modality, and audience effect rather than surface order alone.

### LP-12 — Match intervention strength to available information

Match the strength of diagnosis and rewrite to evidence, audience need, available information, and authorized mode. Preserve uncertainty and alternatives; produce no material rewrite when fit.

## Step Records

Each step produces a decision artifact. Work may be concise, but do not omit the decision.

### FRAME

- **Input:** request, prose, prompt, language direction, audience, constraints.
- **Operation:** record task, audience, purpose, intended meaning, register, mode, limits, information, and unknowns.
- **Output:** frame record and explicit mode decision.
- **Complete when:** task, audience, meaning, mode, and constraints distinguish a material problem from style preference.
- **Stop when:** text or intended position is absent; task and audience conflict; necessary development is unauthorized.

### ATOMIZE

- **Input:** framed text.
- **Operation:** assign unit IDs and source spans; label roles, referents, repetition, Theme/Rheme observations, and uncertainty without rewriting.
- **Output:** unit table separating supplied and missing content.
- **Complete when:** every material unit is represented.
- **Stop when:** segmentation itself would change meaning or require invented content.

Useful provisional roles include claim, point, ground, warrant, backing, example, qualification, rebuttal, background, transition, event, description, evaluation, and unresolved.

### MAP

- **Input:** frame and unit table.
- **Operation:** map relations, support, role attribution, reference, scope, distance, Theme/Rheme movement, repetition, schema, stance, evidence type, and missing bridges.
- **Output:** known relations, ambiguities, missing components, and candidate repair locations.
- **Complete when:** every material transition has a named relation or explicit uncertainty.
- **Stop when:** a connector hides an unknown relation or an evidence gap is being treated as a surface problem.

Common relation labels include causal, contrastive, sequential, concessive, elaborative, evidential, compensatory, conditional, temporal, and unresolved. Labels are provisional; do not force a relation into this list.

### LINEARIZE

- **Input:** frame, units, relation map, support map.
- **Operation:** compare candidate orders for role sequence, relation visibility, support timing, Theme continuity, audience access, and meaning preservation.
- **Output:** selected order or alternatives with rationale and preserved ambiguities.
- **Complete when:** transitions are explainable and no source idea is silently added or removed.
- **Stop when:** no order is defensible without invention or unresolved purpose/audience determines the choice.

### FLOW

- **Input:** ordered plan, map, frame, gaps.
- **Operation:** plan the smallest surface repairs to reference, conjunction, connector scope, sentence boundary, Theme, repetition, explicitness, stance, modality, schema, and register.
- **Output:** repair plan naming target, reason, LP rule, expected effect, and risk.
- **Complete when:** every change represents a known relation or access need and creates no new logical, evidential, stance, or translation problem.
- **Stop when:** repair requires an invented premise, source, position, referent, or translation choice.

### WRITE

- **Input:** source, frame, ordered plan, flow plan, mode, gaps.
- **Operation:** write only authorized material; preserve Structural and Developmental layers; record material changes.
- **Output:** source-preserving rewrite, explicit no-rewrite result, and separately labeled development when authorized.
- **Complete when:** every material change traces to a mapped issue and authorized mode.
- **Stop when:** a required change depends on absent information or changes the writer's position.

### AUDIT

- **Input:** source, frame, intermediate decisions, rewrite, change record, gaps.
- **Operation:** check meaning, roles, relations, structure, flow, support, stance, mode, restraint, provenance, privacy, and additions/omissions.
- **Output:** the four-part ReviewOutput and return target for any failed check.
- **Complete when:** output is traceable, bounded, mode-compliant, restrained, and explicit about uncertainty.
- **Stop when:** meaning changed, a relation remains unrecoverable, evidence is overstated, authorization or privacy was crossed, or addition status is unclear.

## Return Paths

Return to FRAME for task, audience, intent, genre, or authorization; ATOMIZE for unit boundaries; MAP for relation, support, schema, stance, or referents; LINEARIZE for order; FLOW for surface form; and WRITE for excessive or unauthorized wording. Repair the earliest failed dependency before continuing.

## Meaning-Preservation Audit

Mark each dimension `preserved`, `changed with authorization`, or `unresolved`:

- position, purpose, and content;
- agency, participant roles, attribution, relation, sequence, and support;
- order, reference, and surface links;
- evidence type, provenance, stance, modality, force, and qualification;
- audience access and register;
- schema, imagery, ambiguity, and alternatives;
- omissions, additions, and mode authorization.
