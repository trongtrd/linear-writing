# Output Quality Scorecard

This v0 scorecard compares static without-skill and with-skill outputs using assertion grading.

**Evidence label:** recorded fixture grading. The pairs are curated from existing test evidence; this command did not execute a provider model and no human blind adjudication has been recorded.

- Cases: `8`
- Baseline pass rate: `0.0`
- With-skill pass rate: `100.0`
- Delta: `100.0`
- Regressions: `0`
- Blind A/B pairs: `8`
- Gate pass: `True`

Blind review artifacts are generated separately so reviewers can inspect A/B outputs without seeing the answer key.
Run output review adjudication after reviewer decisions are recorded; pending cases should stay pending rather than being counted as human agreement.

## Case Results

| Case | Baseline | With Skill | Delta | Winner | Failed With-Skill Assertions |
| --- | ---: | ---: | ---: | --- | --- |
| english-structural-repair | 0.0 | 100.0 | 100.0 | with_skill | None |
| connector-relation-repair | 0.0 | 100.0 | 100.0 | with_skill | None |
| vietnamese-structural-repair | 0.0 | 100.0 | 100.0 | with_skill | None |
| vietnamese-to-english-transformation | 0.0 | 100.0 | 100.0 | with_skill | None |
| good-text-restraint | 0.0 | 100.0 | 100.0 | with_skill | None |
| missing-information-no-invention | 0.0 | 100.0 | 100.0 | with_skill | None |
| ambiguous-mode-default | 0.0 | 100.0 | 100.0 | with_skill | None |
| authorized-developmental-layer | 0.0 | 100.0 | 100.0 | with_skill | None |

## Failure Taxonomy

- No with-skill assertion failures.

## Next Fixes

- Add holdout cases before using this as a release gate.
- Promote repeated failed assertions into the output-risk profile.
- Keep assertions tied to material deliverables, not phrasing trivia.
