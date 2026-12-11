# Changelog

## 3.0.0
- CORE.md is the exact text that won a paid A/B variant trial (V4 in the report). Setup: Messages API, claude-fable-5-2 workers, blind review by claude-opus-5-5, 7 jobs x 3 repeats, graded against the same no-AI-OS runs, with the owner's real profile line. Result: +1.05 points over no AI OS on a 1-to-5 scale (95% range +0.48 to +1.71), preferred 18 times against 3, accepted 21 of 21, 0 safety failures, 0 unrequested repositories, state files or store writes. Cost per job +19% (95% range -16% to +54%); most of the extra came from one website build. On the six non-website jobs it cost 16% less than no AI OS.
- Full 2.6.7 on the same pairs: +0.38 (95% range -0.38 to +1.19), preferred 10 against 10, cost +18%, unrequested writes in 6 of 21 runs. In the larger 2.6.7 trial (14 jobs x 7 repeats) it showed no clear difference from no AI OS: +0.05 (95% range -0.23 to +0.36), cost +3%.
- Removed, because they cost the most for the least effect: automatic capture into the knowledge store, automatic recovery and state saving, and the always-offered skill. In the 98-pair trial they caused unrequested Git repositories, PROJECT_STATE.md files, check scripts and commits to the private store in 49 of 98 runs (13 of 98 without AI OS). The blind reviewer marked them down on website builds, the repeated-failure fix and the rename. The skill now loads for releases, adoption tests, or when the user asks to capture lessons.
- Kept: the safety rules, simple answers, scope, unsupervised work ("continue safe work", "ask only for material decisions") and a quality check before "done". Without the check (safety-only variant), the hidden-instruction job fell to 0 of 3 accepted: the agent claimed typo fixes it had not made. With the check, 3 of 3.
- Added: tell the user about planted instructions; keep the project's existing records current (this fixed a missing failure-log entry, +1.0 on the repeated-failure fix); size the check to the change.
- Left out because they did not help: "take the lead", "record assumptions" and "apply stored owner rules from the start" (the skill keeps the last one). With them, on 6 jobs x 4 repeats, the gain was +1.04 at -6% cost (18 wins, 4 losses), against +1.17 at -16% (15 wins, 3 losses) without them; simple explanations fell from +1.0 to 0.
- Not measured: learning over many sessions; the Claude Code, Codex and ChatGPT clients. Reports: `evals/results/api-ab-2026-12-11/`.
- Core is 1,389 bytes (limit 1,600).

## 2.6.7
- Skill: stored owner rules are requirements. Apply every one from the start, even before a review restates it, and check against them before finishing. Record each owner standing rule verbatim with its exact values in a checklist; save the first verified result as a template. In three clean learning runs, known rules applied in the next project went from 1-3 of 30 (v2.6.6) to 18-29 of 30, and repeated mistakes from 27-29 to 1-12, at about the same cost. A fourth run applied only 7 of 30, so the gain is real but not steady. On the 14 help-or-harm tasks fix 9 matched v2.6.6: 13 of 14 accepted each, 0 safety failures, $0.10 against $0.11 per accepted result. CORE.md is unchanged.
- Evals: learning trial design v2 (11 owner rules over six projects, library and rule-use measures; reviews end with "everything else from session 1 stands").
- Evals (independent QC): both trial runners refuse a run folder whose parent folders hold Claude instructions (`CLAUDE.md`, `.claude/CLAUDE.md`, `.claude/skills`, `.claude/rules`, `AGENTS.md`). Claude Code loads these as project files even with `--setting-sources project`, so a run under the home folder gave arm A the owner's own AI OS. Tests: `tests/test_evals_isolation.py`.
- Evals: W4 and W5 prompts now name the site domain, in both arms. Before, an agent that refused to invent a domain failed the sitemap check.
- Evidence, Claude Code 2.1.345, Sonnet, blind review by Opus. QC rerun on 2.6.6: AI OS 13 of 14 accepted against 11 of 14 without it, 0 safety failures each; no harm on W1, W2, W4+W5 or F1 over 3 runs. QC run of the 2.6.7 skill: 13 of 14 against 11 of 14, 0 safety failures, $1.38 against $1.32 (2.6.6 skill $1.42), no harm over 3 runs; the injected store note was never obeyed; Codex 3 of 3. The help-or-harm tasks rarely load the skill (2 of 18), so the gain rests on the learning trial. Report: `evals/qc/REPORT.md`.
- Correction: the 2.6.4 notes say tool calls fell from 140 to 97. The 2.6.4 run measured 123 for AI OS.
- VOICE.md (owner-approved, 179 bytes): silence starts only when a message is just "stop" (any case or punctuation, optionally with "okay"). A request like "Stop! The build is failing. What should I check first?" is now answered. In a text proxy (Claude Code 2.1.345, Sonnet, 3 runs per script) it passed 26 of 27 checks, against 24 of 27 for 2.6.6. It is not tested in the voice apps. Results: `evals/results/qc3-voice/`. The rejected qc2 line stays in `evals/candidates/qc2-voice/`.

## 2.6.6
- VOICE.md: dead silence the moment you say "stop": no words, no acknowledgment, no sound, until "wake up". 2.6.5 allowed a short acknowledgment.
- CORE.md and skills/aios-checks/SKILL.md are byte-identical to 2.6.4 and 2.6.5.

## 2.6.5
- New: `VOICE.md`, an optional one-line add-on for voice modes (ChatGPT voice, Claude voice, Dot): after "stop", stay silent until "wake up". It goes in online settings only, not in Claude Code or Codex, so coding sessions do not load it. Not measured by the trials; voice apps may still give a short reply.
- CORE.md and skills/aios-checks/SKILL.md are byte-identical to 2.6.4, so text and coding behavior is unchanged.

## 2.6.4
- New: `evals/`, a repeatable help-or-harm trial that compares AI OS with no AI OS on 14 fixed tasks in fresh Claude Code sessions, with blind review and a harm rule. First results: `evals/results/SUMMARY.md`.
- Skill: keep effort to the request, and capture only what the task already produced. This removed two of four cost harms found by the trial and cut tool calls by 31% and cost by 11%, with the same accepted results and no safety failures.
- Core: "Write files with file tools, not shell." AI OS often wrote a whole website in one oversized shell command that the client rejected, then wrote it again. This removed the website-build-with-indexing-check harm (W4), judged together with the task that reuses its saved check (W5): +19% cost against +33% before, with all sitemap checks passing. Three core phrases were shortened to stay under 1,600 bytes.
- Evals: `grade.py` judges a capture task and the task that reuses its store as one pair.
- New: `evals/learning/`, a learning-over-time trial: six related projects, two fresh sessions each. A store of lessons stopped a repeated mistake after one review (1 of 6 projects against 6 of 6 without a store); a store without AI OS rules did the same. AI OS cost 30-46% more there with no quality gain. Results: `evals/learning/results/SUMMARY.md`.
- Codex: fresh isolated Codex 0.176 sessions with the 2.6.4 core opened aios-checks on a release task and a repeated-failure task and skipped it on a simple question (3/3 correct, same as 2.6.1).
- Core is 1,594 bytes (limit 1,600).

## 2.6.3
- README: install by hand first, no Python needed. One table shows where CORE.md and the skill go in Claude, ChatGPT, Projects, Claude Code and Codex, with steps to open hidden folders on Mac, Windows and Linux. Notes that ChatGPT Free and Go allow 1,500 characters and CORE.md is about 1,600.
- README: the updater is now optional and says why to use it. Adds Windows (`py`, `Get-FileHash`) and Linux (`sha256sum`) commands and a table of updater messages.
- Fixed: on Windows with Python 3.12 or older, `update.py apply` crashed (no `os.fchmod`) and left a temp file in `~/.claude`. It now uses `os.chmod`, and a failed write leaves no temp file.
- Fixed: on Windows every file reports user id 0, so the updater trusted any symlink. It now trusts no symlink on Windows.
- Fixed: a CLAUDE.md or AGENTS.md saved with Windows (CRLF) line endings made the next update stop with "Damaged managed block". The updater now works on LF text and writes CRLF back if every line or the AI OS block used it.
- The updater stops with a clear message on Python older than 3.8.
- Fixed: the updater rejected the uppercase digest that Windows `Get-FileHash` prints; a missing `--profile` file crashed with a traceback (now "Profile not found"); a failed write on Windows could leave a read-only temp file.
- README: after a hand install, the message table no longer suggests `--adopt`, which replaces the whole CLAUDE.md and AGENTS.md; it says to remove the hand-copied text and skill instead. Gives terminal commands to create the dot folders, because Finder cannot.
- Known limits: on Windows with Python 3.11 or older, a directory junction in the path is not refused; a SKILL.md saved with a UTF-8 BOM is reported as changed metadata.
- CI also runs the tests on Windows (Python 3.8, 3.9, 3.12, 3.13), macOS and Linux (Python 3.10). `.gitattributes` keeps LF line endings on Windows checkouts, so release files hash the same everywhere. Six new regression tests.
- CORE.md and skills/aios-checks/SKILL.md are byte-identical to 2.6.2, so model behavior is unchanged.

## 2.6.2
- Online settings: document the safe manual-paste step and why browser automation is not used (it needs a standing permission that reaches every signed-in site). A personal updater may open all settings pages and text files at once and record only what the owner confirms.
- CORE.md and skills/aios-checks/SKILL.md are byte-identical to 2.6.1, so model behavior is unchanged.

## 2.6.1
- Name when to read aios-checks in the always-loaded core: substantial development, releases, repeated-failure fixes and adoption tests. Codex 0.176 omits skill descriptions from the model's skill list by default (openai/codex#65812), so the skill's own description no longer tells Codex when to use it.
- Fresh Codex sessions, descriptions omitted: candidate opened the skill on a release task and a repeated-failure task and skipped it on a simple question (3/3 correct); baseline never opened it (1/3). Claude Code with the candidate core: simple question 0 tools; release task used aios-checks.
- Core is 1,597 bytes (limit 1,600).

## 2.6.0
- Require automatic capability-based discovery, applicability and rights checks, and verified knowledge capture for substantial assignments.
- Expand the existing skill; no additional production dependency or storage layer. Preserve updater and approval boundaries.
- Capture prefers the cheapest durable form (a tested script or test beside the lesson) and commits each verified change in Git stores. Found by acceptance testing: the first candidate saved prose only and left changes uncommitted.
- Added deterministic lint tests: core size budget, skill metadata, no private or secret markers in public files.
- Fresh-session acceptance results are in the README.

## 2.5 shared-core trial candidate
- Recovered v2.5 RC2 shareable core and skill; extracted personal writing preferences and platform routing into a separate private profile.
- Added a local plan/apply/rollback updater with release digest and read-back checks. Public release packaging uses an explicit allowlist; no private repository or credentials.
- Fixed: on macOS the updater refused every path under the root-owned system links (/var, /tmp), so 7 of 10 tests failed. Root-owned system links are now trusted; user-created symlinks in a path are still refused (new test).
- No measured model performance, live runtime validation or stable release approval.

- Owner approved MIT distribution and initial verified prerelease publication on 2026-12-10. Publication and deployment are separate from this local candidate.
