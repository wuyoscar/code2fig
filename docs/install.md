# Install or update code2fig

Use this page for both tasks. Work in the user's project unless they request a global install or already have one. The two skill names are `code2fig-reproduce` and `code2fig-create`. Either can be installed alone.

## Find the active copy

Inspect the agent's skill list and resolve the two skill directories, including symlinks. Look for the source `wuyoscar/code2fig` in the project’s `skills-lock.json` or the user’s `~/.agents/.skill-lock.json`. Only inspect the relevant entries.

- **No copy yet** — use the install command below.
- **Tracked copy** — use the check and update commands in the same scope. If only one skill is installed, add the other by name only if requested.
- **Manual copy or checkout** — compare both directories with the intended revision. Save custom files outside the skill directories. For links to a clean checkout, update the original checkout via its normal workflow. For a manual copy, stage the new folders separately and compare before replacing any files. A missing lock entry means the CLI cannot confirm freshness.
- **Several copies** — follow the path loaded by the agent. Preserve the others. A link and its target count as one copy.

## Install in this project

With Node.js and npx available, run this from the project root. Keep just the requested agents after `--agent`. For a global installation add `--global`.

```sh
npx --yes skills@latest add wuyoscar/code2fig --skill code2fig-reproduce code2fig-create --agent codex claude-code -y
```

For another client, omit `--agent codex claude-code -y` and use the interactive installer. The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) manages these files. There is no background updater.

## Check before updating

For a global copy, replace `--project` with `--global` in both commands. Keep the source filter.

```sh
npx --yes skills@latest check --project --source wuyoscar/code2fig
```

Read all output. An update or local edit can make this command return 1. A clean exit with no matching skills is inconclusive. Stop on a fetch error. If you see `has local changes`, preserve the changes outside the install path and agree on how to reconcile them first. An update can overwrite local files without prompting.

When a tracked skill has an update and the local copy is clean, run the following command. Recheck afterward.

```sh
npx --yes skills@latest update --project --source wuyoscar/code2fig
```

For a shared project, review the change to `skills-lock.json`. To restore a project's locked skills on a fresh checkout, use `npx --yes skills@latest install --frozen-lockfile`. This restores the **whole project**. It is a separate operation from updating code2fig.

## Verify in the installed location

For the project layout above, use the following checks. Substitute the actual skill root for other layouts. Run only checks for the requested skills.

```sh
python3 .agents/skills/code2fig-create/scripts/start.py --list
uv run .agents/skills/code2fig-reproduce/scripts/layers.py --help
```

The first command should list the templates, including `safepro-loops`. The second loads the PDF tool with its dependencies. The examples specify their own tools. [uv](https://docs.astral.sh/uv/) runs the Python scripts. JavaScript and TeX examples can run directly without Python. No image API key is required.

Open a fresh agent session if the skill list is cached. Confirm the requested names appear once. Report what changed, the active location, the tracked revision when available, and any skipped checks. Keep generated figures in a separate working directory so a skill update cannot replace them.

[English quick start](../README.md#install) · [Chinese quick start](../README.zh.md#install)
