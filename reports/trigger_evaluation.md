# Trigger Evaluation

Yao's semantic trigger evaluator ran against `evals/trigger_cases.json` and `evals/semantic_config.json` on 2026-08-26.

- Threshold: `0.33`
- Positive cases: `8 / 8`
- Negative cases: `7 / 7`
- Near-neighbor cases: `6 / 6`
- False positives: `0`
- False negatives: `0`
- Precision: `1.0`
- Recall: `1.0`

The cases cover structural repair, connector/relations, Vietnamese repair, Vietnamese-to-English structural transformation, support mapping, mode routing, grammar-only proofreading, fact-checking, humanization, generic translation, summary, long-document architecture, numeric grading, and literary imitation.

This is deterministic performance on a public, finite case set. It is not a blind holdout, a provider-backed routing benchmark, or evidence of universal route accuracy.
