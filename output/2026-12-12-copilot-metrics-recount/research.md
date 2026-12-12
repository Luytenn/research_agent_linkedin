# Research: Copilot usage metrics recount (2026-12-12)

## Why this topic
Not covered in the last 30 days (memory/topics.md has no entry on Copilot usage metrics). Published Dec 11 and changes numbers that engineering leaders put in AI adoption/ROI reports. Category: Automation (engineering metrics for AI agents).

## Facts (from sources)
- S1 (Dec 11): Copilot code review shares a platform with Copilot cloud agent, so its activity was counted as cloud agent usage. Cloud agent active-user counts and `used_copilot_cloud_agent` (alias `used_copilot_coding_agent`) now include only cloud agent use.
- S1: one review could run several background sessions, each counted; now each review counts once in `session_count` for the `code_review` client.
- S1: counts may drop in reports starting Dec 10, 2026; earlier days not restated; 28-day, weekly and monthly totals mix old and corrected counts; wait a full 28 days for clean trends.
- S1: "Your team's actual Copilot usage hasn't changed, only how it's counted has." Billing unaffected (requests, tokens, `ai_credits_used`).
- S1: requests without usable session ID no longer count toward `session_count` for any client (still in request/token totals).
- S1: January: Phase 1 Code first unchanged; Phase 2 "Agent use" = cloud agent, code review or CLI; Phase 3 "Agent first" = Copilot app or VS Code Agents window (which tools, not how many). `ai_adoption_phase.version` = v2; earlier days stay v1, not recalculated.
- S2 (current docs): Phase 2 "Agent first" = exactly one of CLI, cloud agent, code review; Phase 3 "Multi-agent" = Copilot app or two or more Phase 2 surfaces; engagement = at least two distinct days in trailing 28 days; recalculated daily.
- S3 (Oct 6): IDEs that recently moved agent sessions to the Copilot SDK didn't identify the source IDE; "Most of that activity was left out of reports, and some was counted as Copilot CLI activity." "We can't backfill missing data." Billing not affected. Fixed in VS Code 1.139.0+, others Oct/Nov.
- S4: ROI comparisons are "directional associations, not proof that a change in adoption caused a change in output." Distinct counts must not be summed.

## Opinions / interpretation (author)
- The label "Agent first" moves from Phase 2 to Phase 3, so the same label describes a different group (inference from S1 vs S2).
- Recommendation: version metric definitions next to exported numbers, annotate chart breaks.

## Contradictions / caveats
- "Two fixes" appears only in S1's URL slug; the post body also includes a third session_count change.
- S2 and S4 are living docs; fetched copies dated 2026-12-08 and 2026-10-12.
