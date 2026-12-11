# Changelog

## 2.6 knowledge-reuse trial candidate
- Require automatic capability-based discovery, applicability and rights checks, and verified knowledge capture for substantial assignments.
- Expand the existing skill; no additional production dependency or storage layer. Preserve updater and approval boundaries.
- No stable release or model-runtime acceptance claimed.

## 2.5 shared-core trial candidate
- Recovered v2.5 RC2 shareable core and skill; extracted personal writing preferences and platform routing into a separate private profile.
- Added a local plan/apply/rollback updater with release digest and read-back checks. Public release packaging uses an explicit allowlist; no private repository or credentials.
- Fixed: on macOS the updater refused every path under the root-owned system links (/var, /tmp), so 7 of 10 tests failed. Root-owned system links are now trusted; user-created symlinks in a path are still refused (new test).
- No measured model performance, live runtime validation or stable release approval.

- Owner approved MIT distribution and initial verified prerelease publication on 2026-12-10. Publication and deployment are separate from this local candidate.
