# Start with a normal request

If Murch is already installed, open Claude Code in your project and ask for the change. You can skip the rest of this page.

## Load it for one session

Unpack Murch into `$HOME/murch` or substitute its actual path. Run this from the project you want to work on.

```sh
claude --plugin-dir "$HOME/murch"
```

Use a current Claude Code CLI, a shell with `cat` and Python 3 for the local hooks and helpers. Exit to stop loading this copy.

## Install once

To install the published plugin, run this once from your terminal.

```sh
claude plugin marketplace add robinsadeghpour/murch
claude plugin install murch@murch
```

Restart Claude Code normally. Claude Code lists it as `murch@murch`. Before 0.18 it was called `flow@claude-workflow`: uninstall that first. Use a single installation method. If you already have this marketplace, update it and the installed plugin instead.

## Optional project preferences

> Run types and focused tests as you work. Review the diff. Leave browser tests to CI. Ask before spending money. Show me where failures leave traces.

You can say this in plain language. For a guided review use `/murch:setup`. For a proposal without running project checks or making edits use `/murch:setup --inspect`.

Claude reviews scripts, CI, review rules and debugging evidence. A trace configured for the first retry, for example, leaves no local recording if retries are off. Choose local checks, CI jobs and actions that need approval. Approve any tooling changes separately.

Keep your choices for one session or ask Claude to save a short `.murch/checks.md` in the project. Review it before sharing. Future sessions need the file and plugin. The note guides Claude. Tool permissions, required checks and repository controls still apply.

## Optional shortcuts

| Plain language | Shortcut |
| --- | --- |
| “Why did this check fail?” | `/murch:check` |
| “Fix it and rerun the checks.” | `/murch:check fix` |
| “Can we verify that as a guest?” | `/murch:prove` |

[Explore the workflow](workflow.md) · [How one repair went](evidence.md)

## Remove the plugin

For an installed copy, use these commands inside Claude Code. The second removes the local marketplace registration. To undo project changes, revert just the preferences and edits you approved.

```text
/plugin uninstall murch@murch
/plugin marketplace remove murch
```

<details>
<summary>Hooks, optional tools and development checks</summary>

## What runs

- **Session start** prints [the working agreement](../taste.md) into Claude’s context. Skills and role agents provide additional instructions when used. Instructions guide behavior. Your tool permissions control access.
- **Before some Slack and Gmail actions**, [a Python hook](../hooks/claim-check.py) checks for language claiming a fix without an accompanying link or recognizable media reference. It runs locally. It cannot verify the link and may miss or misclassify messages. See the [tool matchers](../hooks/hooks.json).
- **On request**, some skills can edit code, start sessions or ship a release. Review commands and keep Claude’s permission checks enabled. A read-only prompt alone provides no sandbox. For inspection, limit the tools you allow.

## Optional local tools

None of these setup steps is needed for the plugin.

| Tool | What changes |
| --- | --- |
| [Short command names](../install.sh) | Links skills and agents into detected local Claude profiles. Can replace existing symlinks. Does not install plugin hooks. Remove only links pointing at this checkout to undo. |
| [Artifact mirror](../hooks/artifact-mirror.py) | A manually configured PostToolUse hook makes local copies under `~/artifacts/` with a shared index. Other profiles on the machine may see the copies. Remove the hook from your settings to stop mirroring. Existing copies remain. |
| [Handoff](../skills/handoff-to-new-session/SKILL.md) | The helper starts a separate background Claude session using the current profile unless an account is specified. It requires a trusted checkout. It can read optional Maxwell profile names. |
| [Nightly learning](../skills/learn-from-corrections/SKILL.md) | Separate macOS automation. Reads conversations across local accounts and sends material to Claude for classification. Masking is best effort. It writes a local history, can start sessions and can send Slack summaries. Its unattended classification runs with permission prompts bypassed. Review the [runner](../skills/learn-from-corrections/scripts/nightly.sh) before considering it. |

The nightly [installer](../skills/learn-from-corrections/scripts/install.sh) configures launchd and edits account settings. Its `--uninstall` flag removes the scheduled job. The profile, logs and extra SessionStart settings remain until removed separately. Keep histories from different organizations separate when their policies require it.

## Check a local change

```sh
python3 scripts/check.py
python3 -m unittest discover -s tests
python3 skills/learn-from-corrections/scripts/test_themes.py
python3 evals/claims/report.py --check
node evals/guide/replay.mjs
claude plugin validate . --strict
claude plugin validate .claude-plugin/plugin.json --strict
```

The automated checks use local data. The optional guide replay uses Node 24. Claude Code is needed for manifest validation. Directory submission has additional requirements.

</details>

[Back to Murch](../README.md)
