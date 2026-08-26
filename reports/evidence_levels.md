# Evidence Levels

## Recorded fixtures

- `tests/behavior-fixtures.json` contains nine behavior contracts, including a reader-facing method-trace regression.
- `evals/output/cases.jsonl` contains eight curated baseline/with-skill pairs used for assertion grading; the new diagnostic regression has not yet been added to or graded by that historical scorecard.
- These are reproducible fixtures, not fresh model executions.

## Deterministic or command-executed evidence

- Package, context, governance, trigger, fixture, trust, conformance, archive, permission-probe, and install-simulation commands write their results under `reports/`.
- `reports/output_quality_scorecard.md` is static assertion grading over recorded fixtures.
- Yao's deterministic runner executed `16` variants across `8` cases: `16` command-executed, `0` model-executed, with observed timing and estimated—not observed—token counts. The run passed its command/grade contract and remains local audit state rather than provider evidence.

## Independent agent evidence

- An independent-context forward test covered eight prompts while blind to fixtures and expected answers.
- It exposed one P1 unsupported-contrast failure. Instructions and fixtures were tightened.
- A blind targeted retest of the failed relation class and a confirmed-conflict case passed with no P0, P1, or P2 findings.
- These development reports were generated outside the public package. `VALIDATION.md` preserves the curated result and limitations.

## Human or blind-review evidence

- The A/B pack is generated, but no human reviewer adjudication has been recorded.
- Therefore human preference, agreement, and inter-rater reliability are **missing evidence**.

## Model-executed evidence under Yao

- No provider runner with provider/model metadata was executed.
- The current Yao scorecard must not be counted as model-executed evidence.

## Operating evidence

- No public-repository installation, adoption telemetry, drift history, or production usage benchmark exists yet. These are **missing evidence**, not release successes.
