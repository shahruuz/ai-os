# AI Development OS — 2.6 knowledge-reuse trial candidate

Stop starting over with AI. A portable instruction set and optional skill, not a model, background service or permission system. This candidate extends the recovered v2.5 shared core. Installation tests are not evidence of model performance. No stable release is approved yet.

## Try now
Paste the contents of CORE.md into an authorized chat. For substantial work, make skills/aios-checks/SKILL.md available in a supported skill or project environment. Without skill support, CORE.md still requires discovery and capture. Use your existing project record. Try one ordinary question and one substantial task, then recover from a saved checkpoint in a fresh session.

## Persistent adoption and updates
Download a specific approved release's AIOS.zip and checksum from GitHub Releases. Confirm the tag, release status, publisher and digest through a trusted approval record; a checksum from the same untrusted source alone does not authenticate a release. On Mac use `shasum -a 256 AIOS.zip` before extracting or running any code. Keep the verified old release and plan for rollback. Enable GitHub Watch > Custom > Releases to receive notices without automatic installation. Do not use latest as an approval signal.

### Local CLI (Python 3, standard library only)
Close active clients and other writers. Check actual paths and precedence before planning, including managed policy, project instructions and overrides such as CLAUDE_CONFIG_DIR and CODEX_HOME. Defaults:
- Claude Code: `~/.claude/CLAUDE.md`, `~/.claude/skills/aios-checks/SKILL.md`.
- Codex: `~/.codex/AGENTS.md`, `~/.agents/skills/aios-checks/SKILL.md`. Check AGENTS.override.md, skill discovery and any different home paths.
- Optional private profile: JSON with `core` and `skill` string fields. Keep it in a separate private repository or local folder. Never give public CI access to it. Place only always-needed preferences in core; place task-specific preferences in skill. Do not add credentials or confidential records to either.

After verifying the ZIP, extract to a temporary non-Git directory. Run its verified updater. Use an unused private plan directory outside all Git worktrees. Substitute the approved digest and private profile path; omit `--profile` for the public edition.

```sh
python3 update.py plan AIOS.zip --sha256 APPROVED_SHA256 --profile /private/path/profile.json --directory "$HOME/.aios/plan-2.6"
```

Review numbered old/new files and preserve any needed local rules. Existing unmarked core instructions are retained by default; existing unmarked skills block. For a reviewed migration from an old AI OS, `--adopt` replaces the four legacy files, so first move any needed custom rules to the private profile or merge manually. Do not use `--adopt` blindly. The plan stores full backups and generated files locally. It must never be committed, emailed or uploaded. For existing managed files, the updater refuses modified blocks; reconcile changes manually. Updated skill metadata may require manual review. Specify `--claude-home`, `--codex-home`, `--agents-home` if actual paths differ. This updater is deliberately not a scheduler or synchronization service.

```sh
python3 update.py apply "$HOME/.aios/plan-2.6" --plan-sha REVIEWED_PLAN_SHA256
```

The command refuses changed inputs and checks every saved file. It cannot guarantee atomic multi-file writes or protect against non-cooperating writers; keep clients closed. Restart apps and verify effective instructions, skill discovery and a representative task. File read-back alone is insufficient. To restore the exact prior contents (only if no later edits):

```sh
python3 update.py rollback "$HOME/.aios/plan-2.6" --plan-sha REVIEWED_PLAN_SHA256
```

Manual fallback: back up the four target files, merge public core with private core preferences and public skill with private skill preferences (preserve YAML front matter). Preserve unrelated settings and project rules. Save, compare, restart and test. Restore backups if needed.

## Online platforms
ChatGPT and Claude online: manually merge the approved core and personal preferences into supported custom/profile/project instructions, respecting actual field limits. Use the skill as a task attachment or supported native skill. Work and Codex Cloud: provide authorized project files and instructions in that environment; local config is not automatically synchronized. Do not mark a platform updated until saved content and a fresh session have been checked. GitHub is optional project storage, not an execution engine. Configure only authorized knowledge sources. Verify access and actual skill discovery in a fresh session. Do not promise automatic discovery or saving on clients that cannot access those resources.

Official references: [Claude Code memory](https://code.claude.com/docs/en/memory), [Claude skills](https://code.claude.com/docs/en/skills), [Codex instructions](https://developers.openai.com/codex/guides/agents-md), [Codex skills](https://developers.openai.com/codex/skills), [ChatGPT custom instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions), [Claude personalization](https://support.anthropic.com/en/articles/10185728-understanding-claude-s-personalization-features).

## Apply to an existing project
Paste: Recover the existing project record, rules, Git state and available evidence. Preserve working features and local changes. Establish acceptance criteria. Reuse existing documentation and proven procedures. Create a reusable skill only for a recurring, verified workflow. Prefer deterministic checks. Execute within approved scope, verify actual results, and save a concise checkpoint with revision, evidence, remaining work and next action. Do not publish, spend or change global settings without approval.

## Evaluate
Compare the same tasks with and without AI OS. Fix the model, permissions, inputs, criteria and starting state; use fresh sessions and varied order. Record correctness, accepted completions, recovery, rework, human interventions, elapsed time and available token/billed cost. Count failures too; divide total cost by accepted outcomes only if nonzero. Missing metrics remain unknown. Do not infer savings from instruction length.

## License

MIT. See [LICENSE](LICENSE).
