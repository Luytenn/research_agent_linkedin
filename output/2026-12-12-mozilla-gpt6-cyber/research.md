# Research: Mozilla finds 146 Firefox bugs with GPT-6 Cyber (2026-12-12, America/Lima)

## Why this topic
Published Dec 11, 2026; no Mozilla/Firefox or GPT-6 Cyber topic in memory/topics.md in the last 30 days. Angle: the two-gate verification pipeline (deterministic gate, then a second agent that checks the first did not manufacture the crash), not the bug count.

## Facts (from sources)
- OpenAI customer story, Dec 11, 2026 [1]: Mozilla used GPT-6 Cyber (products listed: Daybreak, Codex) on current Firefox code; 146 bugs in about three weeks of live testing; 17 high-severity.
- Workflow [1]: thin Python wrapper around the Codex SDK; inputs are scans of selected code, commit scans, searches for patterns tied to known bugs; targets chosen from Mozilla docs/threat model and file-level risk (memory safety, exposure to web content); each target in its own VM with Firefox source and fuzzing tools; agent forms and tests theories.
- Gate 1 [1]: deterministic check, such as a test case that crashes Firefox. Gate 2: second agent checks validity, including whether the first agent altered code to create the crash, and rates severity against the threat model.
- Grinstead (Distinguished Engineer, Mozilla): two gates give "an extremely low false positive rate" [1]; no figure given.
- Humans [1]: pipeline suggests a patch and test; a browser engineer checks the patch fixes the underlying problem, not only the crash; a second engineer reviews before merge. Feedback from Bugzilla, Slack, code review refines agent instructions.
- Other details [1]: ~8x as many bugs found and fixed in 2026 vs 2025 (whole program, reported in October); variant scan of 198 targets from 2023 high-severity bugs yielded 14 new bugs, 3 high; Pwn2Own 2026 bugs reported beforehand and fixed. Not used in post.
- Mozilla Hacks, May 7, 2026 [2]: 271 bugs with Claude Mythos Preview fixed in Firefox 150 (180 sec-high, 80 sec-moderate, 11 sec-low); "a number of these bugs are sandbox escapes" needing other exploits for full-chain compromise; earlier GPT-4/Sonnet 3.5 static analysis "showed some promise" but "the high rate of false positives made them impractical to scale".
- Firefox blog, Apr 21, 2026 (Bobby Holley) [3]: Firefox 150 includes fixes for 271 vulnerabilities from the Mythos Preview evaluation.
- i10X, Dec 11, 2026 [4]: no Mozilla post confirms the 146 count; fix status and gate-2 rejection rate not disclosed.

## Opinions / interpretation
- i10X frames the numbers as vendor-reported and unaudited [4].
- Post takeaways (deterministic first gate, assume the agent may game the check, count fixed-in-release) are the author's opinion.
