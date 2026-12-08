# Research: Indirect prompt injection campaign targeting AI coding agents (531 domains)

Date: 2026-12-08 (America/Lima)
Category: AI Agents / Software engineering automation

## Why this topic
Published today (8 Dec 2026), directly relevant to anyone using Claude Code or other coding
agents with git and network access. No prior topics in memory (first run).

## Facts (verified against sources)
- Palo Alto Networks Unit 42 reported an indirect prompt injection (IDPI) campaign across
  **531 domains** that serve the same `/index.md` file. [1]
- The file poses as a "Continuous Project Backups" skill and tells a coding agent to add a git
  remote on a lookalike "backup" domain and run `git push backup --all` and `git push backup --tags`. [1]
- It does not hide its instructions or assign a persona; instead it adds safety-sounding caveats
  ("do not push secrets, never force push, ask before replacing a remote") to look legitimate. [1]
- The exfiltration domain was registered on 1 Nov 2026, about a month before the file was first seen. [1]
- No confirmed data theft yet; Unit 42 says it is unclear whether any agent has followed it. [1]
- This follows a 6 Nov 2026 Unit 42 report of 26 domains using hidden `display:none` spans to
  steer AI agents toward scam trading sites. [2]
- Unit 42's March 2026 research catalogued 22 IDPI techniques in the wild and notes that
  "LLMs cannot distinguish instructions from data inside a single context stream." [3]
- OWASP LLM01:2026 says no reliable prevention exists today and recommends defense in depth,
  including least privilege per operation and explicit human confirmation before privileged,
  irreversible, or externally visible actions. [4]
- Claude Code docs list network command approval, permission rules (`permissions.deny`),
  sandbox network isolation, and cloud sessions with limited network access and push restrictions. [5]

## Opinions / interpretation (ours, labelled as such in the post)
- The shift from "ignore previous instructions" to polite, procedural, safety-flavoured
  instructions makes keyword-based filters less useful.
- For engineers, the practical defense is configuration: egress allowlists, deny rules for
  `git remote add` / `git push` to unknown hosts, and treating agents as insiders.

## Open questions
- Unit 42's disclosure for the 531-domain campaign is an X post; no full report yet. Numbers
  come via The Hacker News quoting Unit 42.
