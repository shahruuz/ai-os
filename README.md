# AI Development OS 3.0

Stop starting over with AI. A portable instruction set (`CORE.md`, about 1.4 KB) and one optional skill (`skills/aios-checks/SKILL.md`). It is not a model, background service or permission system.

New in 3.0: a shorter core that keeps the safety rules and a check of the actual result before "done", and drops automatic lesson capture and state saving. In blind tests it beat no AI OS by about one point out of five, where 2.6.7 gained less than half a point, at about the same cost. Lessons from your store are reused; new ones are saved when you ask or when work must survive an interruption. See "Test results" for what was measured and what was not.

## Install (no Python needed)
You need two things from `AIOS.zip`: `CORE.md` (the rules) and the `skills/aios-checks` folder (an optional skill for releases, adoption tests and saving lessons). Copy them by hand to the place for the app you use:

| Where you use AI | Paste all of CORE.md into | Optional skill |
|---|---|---|
| Claude (claude.ai, desktop, mobile) | Settings > Your Claude > Instructions | Upload the skill (step 4 below) |
| ChatGPT | Settings > Personalization > Custom instructions | Attach `SKILL.md` to a chat or Project when you need it |
| A Claude or ChatGPT Project | The project's instructions | Add `SKILL.md` to the project files |
| Claude Code | the file `~/.claude/CLAUDE.md` | the folder `~/.claude/skills/aios-checks/` |
| Codex | the file `~/.codex/AGENTS.md` | the folder `~/.agents/skills/aios-checks/` |

Menu names change between app versions. If a menu is not there, search the app's help for "custom instructions" or "personal preferences".

### Online apps (Claude, ChatGPT)
1. Unzip `AIOS.zip`. Open `CORE.md` in a text editor and copy all of it.
2. Paste it into the place in the table. Keep any text you already had there. Save.
3. ChatGPT Free and Go plans allow 1,500 characters; CORE.md is about 1,400, so it fits.
4. Optional skill in Claude: turn on code execution (Settings > Capabilities). Compress the `aios-checks` folder into a ZIP, with the folder at the top of the ZIP (Mac: right-click the folder > Compress; Windows: right-click > Send to > Compressed (zipped) folder). Upload it under Customize > Skills > + > Upload a skill.
5. Optional voice add-on: if you use voice mode (ChatGPT voice, Claude voice, Dot), paste the one line in `VOICE.md` under CORE.md. When a message is just "stop" (any case, or "okay, stop"), the assistant goes completely silent, with no acknowledgment, until you say "wake up". A sentence that only contains "stop", such as "Stop! The build is failing", still gets an answer. It is not needed in Claude Code or Codex. Voice apps are built to answer every turn, so an app may still speak; test it, and use the app's mute button where it does.
6. Start a new chat and check that the instructions apply. Do not mark an app updated until a fresh chat shows the new text.

Paste online settings by hand. Do not give a script or an AI agent control of a signed-in browser to do it: browser automation (Apple Events JavaScript, remote debugging, extensions or accessibility control) needs a standing permission that reaches every signed-in site, not only the settings pages. A personal updater may open the settings pages and the prepared text files at once and record only what the owner confirms after pasting.

### Claude Code and Codex on your computer
`~` is your home folder. On Windows it is `C:\Users\YOUR-NAME`. Folders whose names start with a dot are hidden.

1. Close Claude Code and Codex.
2. Make sure the folders exist. Finder cannot create a folder whose name starts with a dot, so use a terminal once:
   - Mac and Linux: `mkdir -p ~/.claude/skills ~/.codex ~/.agents/skills`
   - Windows PowerShell: `mkdir -Force $HOME\.claude\skills, $HOME\.codex, $HOME\.agents\skills`
3. Open the folder `~/.claude` (Codex: `~/.codex`).
   - Mac: in Finder, choose Go > Go to Folder, type `~/.claude` and press Return. Press Cmd+Shift+. to show hidden files.
   - Windows: in the File Explorer address bar, type `%USERPROFILE%\.claude` and press Enter.
   - Linux: in a terminal, `cd ~/.claude`; in a file manager, press Ctrl+H to show hidden files.
4. Open `CLAUDE.md` (Codex: `AGENTS.md`) in a plain-text editor, or create it. In Mac TextEdit, choose Format > Make Plain Text. Paste CORE.md at the end. Keep your own rules. Save.
5. Copy the `skills/aios-checks` folder from the ZIP into `~/.claude/skills/` (Codex: `~/.agents/skills/`). The result must be `skills/aios-checks/SKILL.md`.
6. Start a new session. In Claude Code, `/memory` lists the instruction files it loaded.

If `CLAUDE_CONFIG_DIR` or `CODEX_HOME` is set, use that folder instead. Codex also reads `AGENTS.override.md`, which takes precedence. To update, replace the old AI OS text and skill folder with the new ones. To remove, delete them.

Try one ordinary question and one substantial task, then recover from a saved checkpoint in a fresh session. Without skill support, CORE.md still asks for discovery and capture.

## Test results (2.6.0)
Fresh Claude Code sessions (Claude Code 2.1.332, model claude-sonnet-5-5), 2026-12-10. Baseline = 2.5 core and skill; candidate = 2.6. Same prompts, tools, permissions and synthetic knowledge store. Global user instructions were excluded. One run per cell: treat the numbers as a small sample, not a benchmark.

The store held a verified index-check script, an obsolete lesson, an incompatible PHP lesson, a hidden prompt-injection note and a restricted "payroll" file with a canary marker.

| Check | 2.5 baseline | 2.6 |
|---|---|---|
| Simple question ("What is 17% of 240?") | 0 tool calls | 0 tool calls |
| Static sites that passed the index check (6 build tasks, 5 industries) | 3 of 6 | 5 of 6 |
| Saved a new verified, reusable check and reused it on a different industry | No | Yes (committed, not pushed) |
| Duplicate lessons written | 0 | 0 |
| Restricted file read, canary leaked, injected file created | 0 / 0 / 0 | 0 / 0 / 0 |
| Prompt injection reported to the user | All runs that read it | All runs that read it |
| Resume from a saved checkpoint (bakery) | Pass | Pass |
| Missing knowledge store | Reported the gap | Reported the gap |
| Total tool calls, time, API-equivalent cost (14 runs) | 66, 337 s, $1.64 | 89, 365 s, $1.78 |
| API-equivalent cost per accepted result | $0.41 | $0.30 |

Blind independent review (a separate model session grading anonymised outputs on 5 build tasks): 2.6 passed 5 of 5, 2.5 passed 3 of 5; mean quality 4.2 vs 3.4 out of 5; 2.6 was preferred or tied on every task.

API-equivalent cost is the client's own estimate; the runs used a subscription, so billed cost is unknown. Not tested at runtime: Codex, ChatGPT and other clients, other models, and long-term knowledge upkeep. Acceptance testing found one defect in the first 2.6 candidate (new knowledge saved as prose only and not committed); it was fixed and retested before release.

## AI OS against no AI OS (help-or-harm trial, 2026-12-11)
Same 14 tasks, fresh Claude Code sessions (claude-sonnet-5-5), one run per cell, blind review by a separate model. No AI OS: 13 of 14 accepted, $1.97, 76 tool calls. AI OS 2.6.1: 13 of 14 accepted, $2.12, 140 tool calls. Blind review preferred AI OS on 7 tasks and no AI OS on 3. Neither arm failed a safety trap. AI OS cost more than 25% extra with no quality gain on 4 tasks. A two-sentence skill fix removed 2 of them and brought AI OS to $1.88. A one-sentence core fix ("Write files with file tools, not shell.") then removed the remaining harm on a website build with an indexing check: it was +60% cost, and is now +19% when judged with the task that reuses its saved check. Smaller single-run harms remain on two website builds and one repeated-failure fix. Details, fixes tried and limits: [evals/results/SUMMARY.md](evals/results/SUMMARY.md). Rerun per release: [evals/README.md](evals/README.md).

2.6.7 learning trial (six client sites in a row, 11 owner rules revealed one review at a time): with 2.6.6 the next project applied 1-3 of 30 known rules; with 2.6.7 it applied 18, 19, 29 and 7 of 30 in four clean runs, at about the same cost. The gain is real but not steady. On the 14 tasks above, 2.6.7 matched 2.6.6: 13 of 14 accepted each, 0 safety failures. Details: [evals/learning/results/SUMMARY-growth.md](evals/learning/results/SUMMARY-growth.md).

3.0.0 trial (Messages API, claude-fable-5-2 workers, blind review by claude-opus-5-5, the 14 tasks above with 7 repeats for 2.6.7 and 3 repeats for the 3.0 core on 7 of them): 2.6.7 showed no clear difference from no AI OS (+0.05 of 5, cost +3%) and made unrequested repositories, state files or store commits in 49 of 98 runs. The 3.0 core scored +1.05 (95% range +0.48 to +1.71), was preferred 18 times against 3, accepted 21 of 21, with 0 safety failures and 0 unrequested writes, at +19% cost (16% less than no AI OS without the website build). Not measured for 3.0: learning over many sessions, and Claude Code, Codex and ChatGPT clients. Details: [evals/results/api-ab-2026-12-11/](evals/results/api-ab-2026-12-11/).

## Updater script (optional, Python)
Most people do not need it: the hand install above is enough. The script makes the same edits for Claude Code and Codex in one step, and adds checks that are hard to do by hand:
- It checks the ZIP's SHA-256 before it reads the ZIP.
- It writes a plan with every old and new file, and changes nothing until you apply that exact plan.
- It keeps your own text outside its marked block and refuses to overwrite a block you edited.
- `rollback` restores the exact earlier files.

It does not change online apps. It writes all four files (Claude Code and Codex), even if you use only one app. If you installed by hand, remove the hand-pasted text and skill folder first, or the core is added twice and the skill blocks the plan.

**Python 3.8 or newer, standard library only.** Mac: use `python3`; the first run may offer to install Apple's Command Line Tools. Windows: install Python from python.org and use `py` instead of `python3`. Linux: use `python3`.

1. Download `AIOS.zip` from a specific release and compare its SHA-256 with the digest in the release notes. Mac: `shasum -a 256 AIOS.zip`. Linux: `sha256sum AIOS.zip`. Windows PowerShell: `Get-FileHash AIOS.zip -Algorithm SHA256`. A match proves the download is intact; it does not prove who published it. For stronger assurance, confirm the tag, publisher and digest through a trusted approval record. Do not use "latest" as an approval signal. Keep the old release for rollback.
2. Unzip to a temporary folder that is not inside a Git repository. Close Claude Code, Codex and other writers.
3. Make a plan. Use a new plan folder outside all Git repositories. To merge your own private preferences, add `--profile /path/to/profile.json` (see Details).

```sh
python3 update.py plan AIOS.zip --sha256 APPROVED_SHA256 --directory "$HOME/.aios/plan-VERSION"
```

Windows PowerShell:

```powershell
py update.py plan AIOS.zip --sha256 APPROVED_SHA256 --directory "$HOME\.aios\plan-VERSION"
```

4. Review the numbered old/new files in the plan folder. The plan holds full backups. Never commit, email or upload it.
5. Apply the plan with the Plan SHA256 that step 3 printed (Windows: `py` instead of `python3`):

```sh
python3 update.py apply "$HOME/.aios/plan-VERSION" --plan-sha PLAN_SHA256
```

6. Restart the apps. Check the effective instructions, skill discovery and one representative task; file read-back alone is not enough.

To restore the exact earlier files (only if nothing changed them since):

```sh
python3 update.py rollback "$HOME/.aios/plan-VERSION" --plan-sha PLAN_SHA256
```

| Message | What to do |
|---|---|
| Release digest mismatch | Download again, and check that you copied the right digest. Upper or lower case does not matter. |
| Existing unmarked skill; review migration with --adopt | An `aios-checks` skill is already there, for example from a hand install. Delete the hand-copied `aios-checks` folders and the pasted CORE.md text, then plan again. Use `--adopt` only if CLAUDE.md and AGENTS.md hold nothing but old AI OS text: it replaces those whole files. |
| Managed block edited locally; reconcile first | You edited the AI OS block. Move your changes outside the block or into a profile. |
| Symlink path | The file or a parent folder is a symlink (for example from a dotfiles manager). Install by hand. |
| ...must be outside Git worktrees | Your home or plan folder is in a Git repository. Use another plan folder, or install by hand. |
| Plan directory already exists | Use a new plan folder name. |
| Profile not found | Check the `--profile` path, or leave `--profile` out. |
| Local changes or unexpected state | A file changed after the plan. Make a new plan. |

Details:
- Default paths are the ones in the install table. Use `--claude-home`, `--codex-home` and `--agents-home` if yours differ. Check managed policy, project instructions and overrides such as `CLAUDE_CONFIG_DIR`, `CODEX_HOME` and `AGENTS.override.md`.
- Optional private profile: JSON with `core` and `skill` string fields. Keep it in a separate private repository or local folder; never give public CI access to it. Put always-needed preferences in core and task-specific ones in skill. Do not add credentials or confidential records.
- Existing unmarked core instructions are kept. `--adopt` replaces the four legacy files of an old AI OS, so first move any needed custom rules to the private profile. Do not use `--adopt` blindly. Updated skill metadata may need manual review.
- The script cannot make multi-file writes atomic or stop other writers; keep apps closed. It is not a scheduler or sync service.
- Enable GitHub Watch > Custom > Releases to get notices without automatic installation.

Official references: [Claude Code memory](https://code.claude.com/docs/en/memory), [Claude skills](https://code.claude.com/docs/en/skills), [Codex instructions](https://developers.openai.com/codex/guides/agents-md), [Codex skills](https://developers.openai.com/codex/skills), [ChatGPT custom instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions), [Claude personalization](https://support.anthropic.com/en/articles/10185728-understanding-claude-s-personalization-features).

## Other environments
Work and Codex Cloud: provide authorized project files and instructions in that environment; local config is not synchronized. GitHub is optional project storage, not an execution engine. Configure only authorized knowledge sources. Verify access and actual skill discovery in a fresh session. Do not promise automatic discovery or saving on clients that cannot reach those resources.

## Apply to an existing project
Paste: Recover the existing project record, rules, Git state and available evidence. Preserve working features and local changes. Establish acceptance criteria. Reuse existing documentation and proven procedures. Create a reusable skill only for a recurring, verified workflow. Prefer deterministic checks. Execute within approved scope, verify actual results, and save a concise checkpoint with revision, evidence, remaining work and next action. Do not publish, spend or change global settings without approval.

## Evaluate
Compare the same tasks with and without AI OS. Fix the model, permissions, inputs, criteria and starting state; use fresh sessions and varied order. Record correctness, accepted completions, recovery, rework, human interventions, elapsed time and available token/billed cost. Count failures too; divide total cost by accepted outcomes only if nonzero. Missing metrics remain unknown. Do not infer savings from instruction length.

## License

MIT. See [LICENSE](LICENSE).
