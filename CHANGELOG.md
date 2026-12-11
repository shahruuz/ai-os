# Changelog

## Unreleased (not approved for release)
- New: `evals/`, a repeatable help-or-harm trial that compares AI OS with no AI OS on 14 fixed tasks in fresh Claude Code sessions, with blind review and a harm rule. First results: `evals/results/SUMMARY.md`.
- Skill: keep effort to the request, and capture only what the task already produced. This removed two of four cost harms found by the trial and cut tool calls by 31% and cost by 11%, with the same accepted results and no safety failures. CORE.md is unchanged.
- Core: "Write files with file tools, not shell." AI OS often wrote a whole website in one oversized shell command that the client rejected, then wrote it again. This removed the website-build-with-indexing-check harm (W4), judged together with the task that reuses its saved check (W5): +19% cost against +33% before, with all sitemap checks passing. Three core phrases were shortened to stay under 1,600 bytes.
- Evals: `grade.py` judges a capture task and the task that reuses its store as one pair.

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
