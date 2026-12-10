# Research: REVIEW.md, repo-committed rules for Claude Code reviews

Date (America/Lima): 2026-12-09
Category: Claude

## Why this topic
Claude Code 2.1.341 (2026-12-09) fixed /code-review not following a repository's REVIEW.md in cloud
sessions, closing out a run of REVIEW.md changes since late November (root file in local /code-review
from v2.1.333, subfolder files from v2.1.334 on 2026-12-01, rule-skipping fixes in 2.1.335 to 2.1.337).
The last Claude Code post (2026-12-08) covered guardrail changes in 2.1.339/2.1.340, not code review,
so this is a different subject.

## Facts (from official docs and changelog)
- REVIEW.md is a file at the repository root with instructions for reviews alone; CLAUDE.md holds project
  instructions read for every task, reviews included (Customize Code Review).
- Documented uses: redefine what Important means, cap nits, skip paths and finding classes (generated code,
  lockfiles, vendored deps, what CI enforces), add always-check rules, require evidence for a class of finding.
- Code Review reads REVIEW.md from the PR's base branch or the default branch, never from the PR's own changes.
- From the root file on a protected default branch it honors: lowering severity, excluding paths/files/classes,
  capping nits. Subdirectory REVIEW.md files are read only with branch protection (table in docs).
- Subdirectory files are skipped inside exact-named folders: tests, fixtures, examples, samples, demos,
  generated, vendor, third_party, node_modules, and others (case-insensitive whole-name match).
- Subdirectory files for changed paths: 150,000 bytes total (excluding root).
- Includes: `@file` lines in the root file, root-level files only, at most eight, REVIEW.md + includes under
  150,000 bytes combined, applied only when read from a protected branch; 64 Markdown link limit.
- Included skills: `.claude/skills/<folder>/SKILL.md`, body only, SKILL.md max 30,000 bytes including frontmatter.
- Local /code-review: root REVIEW.md from origin's default branch as of last fetch (v2.1.333+); subfolder files
  for committed changes when reviewing a commit range or no target (v2.1.334+). Works on any plan.
- Managed Code Review: Team and Enterprise, GitHub; find, verify, rank, post; a review by itself does not
  approve or block a PR.
- Changelog 2.1.341 (Dec 9, 2026): "Fixed /code-review not following a repository's REVIEW.md in cloud sessions".

## Opinion (mine, labelled as takeaway in the post)
- Treat review rules like CI config: protected branch, changed via reviewed PR, narrow exclusions.

## Not used
- vandeblaak.com weekly summary (secondary; used only to cross-check version dates). It dates 2.1.333 to
  Nov 30 (npm); the official changelog excerpt read did not show 2.1.333, so no date is given for it.
