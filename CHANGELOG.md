# Changelog

All notable changes to Linear Writing are documented in this file.

The project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Added a Claude plugin marketplace manifest and installation steps, so the skill can be installed from this repository on claude.ai and in Claude Code.

### Changed

- Updated the review contract to lead with a plain-language diagnosis instead of bare LP identifiers or workflow-stage chains.
- Required every optional method trace to name the reader-facing rule and explain its application to the supplied passage.
- Added a regression fixture for realistic incident chronology while preserving the four-part `ReviewOutput`, meaning, role attribution, and unresolved timing.

## [1.0.0] - 2026-08-26

### Added

- First public release of the Linear Writing Agent Skill.
- Executable LP-01 through LP-12 behavior and the FRAME → ATOMIZE → MAP → LINEARIZE → FLOW → WRITE → AUDIT protocol.
- Structural Mode by default and an explicitly authorized Developmental Mode.
- Four-part `ReviewOutput` contract, meaning-preservation boundaries, no-invention behavior, good-text restraint, and stop-and-report handling.
- English, Vietnamese, and Vietnamese-to-English fixtures covering structural repair, relation repair, restraint, missing information, and mode boundaries.
- Deterministic validation, trigger evaluation, trust metadata, package verification, and governed release evidence.
- A public-facing behavior example gallery with seven boundary-focused cases.
- GitHub Actions validation for Python 3.11 and 3.13.
- Structured issue forms, contribution guidance, and a private security-reporting path.

### Changed

- Reworked the README around the problem, one-line installation, output contract, tool boundary, trust model, and evidence limits.
- Added a verified third-party Skills CLI discovery route while retaining direct Git installation.

### Security

- No required runtime permissions, network access, subprocess execution, interactive input, or third-party Python dependencies.

[Unreleased]: https://github.com/trongtrd/linear-writing/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/trongtrd/linear-writing/releases/tag/v1.0.0
