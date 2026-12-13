# Research: Copilot usage metrics recount (2026-12-12)

## Why this topic
Not covered in the last 30 days (memory/topics.md has Copilot Fusion, programmatic tool calling, but nothing on Copilot usage metrics). Published Dec 11, 2026; affects every enterprise reporting AI agent adoption from GitHub data starting with Dec 10 reports, with a second definition change in January.

## Facts (from sources)
- [1] Dec 11, 2026 changelog "Improvements to GitHub Copilot usage reporting": Copilot code review moved onto the same platform as Copilot cloud agent earlier in 2026, so its activity was counted as cloud agent usage. Cloud agent active-user counts and `used_copilot_cloud_agent` (alias `used_copilot_coding_agent`) now include only cloud agent use.
- [1] One code review can run several sessions internally; each was counted. Now each review counts once in `session_count` for the `code_review` client.
- [1] Counts may drop starting with reports for December 10, 2026. Actual usage unchanged; billing unaffected; request counts, token totals and `ai_credits_used` unchanged.
- [1] Past data not recalculated; 28-day, weekly and monthly reports mix old and corrected counts for a while; wait a full 28 days for clean trend comparisons.
- [1] Requests without a usable session ID no longer count toward `session_count` for any client (still in request/token totals).
- [1] January phase update (v2): Phase 1 unchanged; Phase 2 "Agent use" = cloud agent, code review or CLI; Phase 3 "Agent first" = Copilot app or VS Code Agents window, regardless of how many Phase 2 tools. `ai_adoption_phase.version` = `v2`; earlier days stay `v1`, not recalculated.
- [2] Current (v1) phases: Phase 2 "Agent first" = exactly one of CLI, cloud agent, code review; Phase 3 "Multi-agent" = Copilot app or two or more Phase 2 surfaces. Engagement = use on at least two distinct days in a trailing 28-day window; recalculated daily.
- [3] Oct 6, 2026: IDE agent sessions moved to the Copilot SDK did not identify their IDE; most left out of reports, some counted as CLI; can't backfill; fixed in VS Code 1.139.0+, others rolling out through November 2026.
- [4] Fields reference: `used_copilot_cloud_agent` carries the same value as `used_copilot_coding_agent`; `ai_credits_used` is for consumption analysis, not invoicing totals.

## Inference (ours, checked for consistency)
- A user of CLI + code review (no app, no Agents window) is Phase 3 under v1 and Phase 2 under v2.

## Opinion (ours)
- Annotate dashboards with metric definition changes; split comparisons at the v1/v2 boundary; pair adoption counts with outcome metrics the team owns.
