# Pre-publication Release Audit

- Audit date: 2026-08-26
- Operating mode: Governed
- Candidate: Linear Writing 1.0.0
- Owner: Trương Đức Trọng
- Audited root: source repository only

## Decision

**GO** for maintaining the public source repository and reviewing this public-readiness change set. No P0 or P1 issue remains in the locally auditable scope. This decision does not claim production reliability or authorize an unreviewed release.

## Target safety

- Durable audit writes were limited to the source repository.
- The installed copy and the Yao engine were read-only comparison inputs.
- The canonical `reference/linear-prose-v1.0/` snapshot was not modified; all 8 manifest hashes matched.
- `.dao/` is ignored local audit state. The canonical snapshot is also excluded from the distributable package.
- Temporary clean-clone directories were validation state, not package content.

## Remediation completed

- Reduced initial-load context to 1,230 / 1,300 estimated tokens while preserving reference routing.
- Added governed identity, lifecycle, interface, trust, and zero-capability permission metadata.
- Added finite positive, negative, and near-neighbor trigger cases.
- Added traceable recorded output fixtures and explicit evidence-level labels.
- Added trust, conformance, package, install, permission, and reviewer-facing reports.
- Kept the Linear Prose behavioral contract unchanged.
- Added a problem-first README, traceable behavior gallery, deterministic GitHub workflow, structured issue intake, contribution guidance, and a private security-reporting route.
- Reproduced public discovery and project-scoped copy installation through the third-party `skills` CLI.

## Gate results

| Gate | Result | Evidence boundary |
| --- | --- | --- |
| Yao structural validation | PASS | command-executed |
| Resource boundary | PASS | 1,230 / 1,300 estimated initial-load tokens; `SKILL.md` body 993 |
| Governance | PASS | 95 / 100 |
| Trigger evaluation | PASS | 21 / 21 finite public cases; not runtime routing telemetry |
| Output fixtures | PASS as recorded fixtures | 8 curated pairs; not provider-backed model execution or human review |
| Deterministic command variants | PASS | 16 command-executed variants; 0 model-executed |
| Trust review | PASS | 0 secrets, network calls, file writes, subprocesses, interactive actions, or required permissions |
| OpenAI conformance | PASS | static conformance |
| Agent Skills conformance | PASS with warning | provider-native transform not implemented |
| Package verification | PASS | 51 entries; safe paths; no nested skills |
| Runtime permission probe | PASS | zero declared capabilities; metadata-only residual |
| Clean-clone validation | PASS | local clone of committed candidate |

The current source-contract SHA-256 is `d0325101dbf5b0cb24c25373591c510f49879de4e9d55a224f6393b1a0b4c9c0`. The final Git-indexed clean checkout remains the release reference.

## Installed-copy comparison

The installed copy was not modified. Core references, behavior fixtures, and `agents/openai.yaml` match the source candidate. The source candidate additionally contains governance, evaluation, trust, and release evidence, and its `SKILL.md`, `README.md`, `VALIDATION.md`, and validator have changed. The installed copy is therefore stale and is not the audited release candidate.

## Tool limitations disclosed

- Yao's consolidated CLI and Review Studio renderer import the Unix-only `fcntl` module and cannot run on this Windows host. Standalone Yao checks ran; `review-studio.html` is an explicitly labeled manual fallback.
- Yao's install simulator treats an intentionally empty capability map as missing because it tests its truthiness. Archive extraction and all remaining install-surface checks pass. No fake permission was added to satisfy that implementation detail.

## Missing evidence

- Provider-backed model execution under Yao.
- Human blind A/B adjudication.
- Adoption telemetry, drift history, and registry evidence.

These gaps prevent a production-reliability claim but do not block owner-controlled publication of the source candidate.

## Rollback

The public-readiness baseline is commit `73c3249`. This change set is isolated on branch `codex/public-readiness` and can be reverted or closed without changing `main`.
