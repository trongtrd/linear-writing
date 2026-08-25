# Validation

This file records the evidence available for the local v0.1 release. It distinguishes deterministic packaging checks from runtime behavior evidence.

## Deterministic validation

The public package is checked for:

- required skill, metadata, reference, fixture, license, notice, and provenance files;
- all LP-01 through LP-12 markers and the seven-step protocol;
- both operating modes and the four-part `ReviewOutput` contract;
- required behavior-fixture categories;
- approved copyright and implicit-invocation metadata;
- unfinished markers and personal absolute paths in public text artifacts.

Run:

```bash
python scripts/validate_fixtures.py
```

This proves package and behavior-contract structure only. It does not execute a model.

## Independent forward test

An independent agent reviewed only the skill entrypoint and routed references, without seeing fixtures, prior reports, README examples, or expected answers. It replayed eight prompts covering English and Vietnamese structural repair, relation repair, Vietnamese-to-English transformation, good-text restraint, missing information, privacy, and the Structural/Developmental boundary.

The first run exposed one P1 behavior: an unsupported contrast was inserted between a favorable fact and a limiting fact. The release instructions and regression fixture were tightened to require neutral adjacency whenever a relation is not confirmed or source-recoverable.

A blind targeted retest then covered:

1. adjacent favorable and limiting facts with no confirmed relation; and
2. a writer-confirmed conflict that required replacing a false causal connector.

The retest passed with no P0, P1, or P2 findings. It preserved supplied propositions, used only confirmed or source-recoverable relations, and reported unresolved relations rather than inventing them.

## Evidence level and limits

The available evidence supports an independent-context forward test for the tested prompts and environment. It does not establish experimental comprehension gains, universal reliability across models or genres, or production readiness. The skill should continue to be evaluated with real use cases and regression prompts before broader release claims are made.

The pre-publication Yao audit adds deterministic trigger, context, governance, trust, conformance, archive, command-runner, and permission-probe evidence. See [`reports/evidence_levels.md`](reports/evidence_levels.md) for the classification; none of these additions upgrades the result to provider-backed reliability evidence.
