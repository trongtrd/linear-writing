# Contributing

Thanks for helping improve Linear Writing. Contributions should make the existing Linear Prose method more reliable, installable, or understandable without silently expanding it into a universal writing system.

## Before opening an issue

- Use a synthetic, public, or properly redacted example.
- Choose the behavior-bug form for contract violations and the routing form for activation problems.
- For sensitive security issues, follow [`SECURITY.md`](SECURITY.md).
- Check whether the request belongs to a grammar checker, translator, humanizer, research tool, or citation tool instead.

## Pull requests

1. Keep changes focused and explain the problem they solve.
2. Do not edit, rename, or move `reference/linear-prose-v1.0/`; it is the canonical source snapshot.
3. Preserve the locked behavioral boundaries: Structural Mode by default, explicit authorization for Developmental Mode, four-part `ReviewOutput`, meaning and role preservation, restraint, stop-and-report, and no silent invention.
4. Add or update a fixture when behavior changes. Do not label a hand-written fixture as runtime evidence.
5. Run:

   ```bash
   python scripts/validate_fixtures.py
   ```

6. Update `CHANGELOG.md` for user-visible changes. Version changes require owner approval.

## Evidence labels

Keep these categories distinct in reports and pull requests:

- recorded fixture;
- deterministic or command-executed evidence;
- model-executed evidence;
- human or blind-review evidence;
- missing evidence.

Structural checks do not establish production reliability. Claims should not exceed the strongest evidence actually recorded.

## Scope and licensing

By submitting a contribution, you agree that it may be distributed under this repository's [MIT License](LICENSE). Do not submit private material or content that you do not have permission to redistribute.
