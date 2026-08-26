# Install Verification

## Public repository installation

On 2026-08-26, the public repository was discovered successfully as exactly one installable skill by the third-party `skills` CLI:

```text
npx skills add trongtrd/linear-writing --list
Found 1 skill: linear-writing
```

A project-scoped copy installation was then reproduced in an isolated ignored directory with:

```text
npx skills add trongtrd/linear-writing --skill linear-writing --agent codex --yes --copy
Installed 1 skill: linear-writing
```

This confirms public discovery and copy installation through that CLI on this Windows host. It does not make the third-party installer part of Linear Writing's runtime or prove behavior in every supported client.

## Yao package installation

Yao extracted the temporary OpenAI archive into an isolated temporary skill root and successfully loaded:

- the single root `SKILL.md` and its frontmatter;
- matching package and source manifests at version `1.0.0`;
- `agents/interface.yaml`;
- the OpenAI adapter;
- the overview and release-review surfaces.

Yao's install simulation reported one engine-level false blocker for `security/permission_policy.json`: the file is valid and readable, but the checker uses `bool(capabilities)` and therefore rejects an intentionally empty capability map. The generated adapter correctly declares zero required capabilities, and the subsequent runtime permission probe passed.

The audit does not add a fake capability to satisfy that truthiness check. Clean-clone validation and the public repository installation above are independent installability checks for this release.
