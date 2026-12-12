Same team, same work, smaller number: GitHub just changed how Copilot counts agent activity, and your adoption chart will show it.

On December 11, GitHub announced fixes to Copilot usage reporting, effective from December 10 data. Copilot code review runs on the same platform as Copilot cloud agent, so review activity had been counted as cloud agent use. And one review could run several internal sessions, each counted. Now cloud agent counts include only cloud agent use, and each review counts once.

GitHub is clear that "actual Copilot usage hasn't changed, only how it's counted has." Billing is untouched. But earlier days are not restated, so 28-day, weekly and monthly totals mix old and new counting until the old days age out. GitHub's advice: wait a full 28 days before comparing trends.

A second change lands in January. Adoption phases get redefined: Phase 2 becomes "Agent use" (cloud agent, code review or CLI), and Phase 3 becomes "Agent first" (the Copilot app or the VS Code Agents window). Today "Agent first" is the name of Phase 2. So the same label will soon describe a different group of developers. Reports will mark the new rules as version v2; earlier days stay v1 and are not recalculated.

This is not a one-off. In October, GitHub reported that IDEs which had recently moved agent sessions to the Copilot SDK stopped identifying their source, so most of that agent activity was left out of reports and some was counted as CLI. GitHub said it could not backfill the missing data.

Vendors fix telemetry. The risk sits with us, when a dashboard number goes into a slide about AI ROI without its definition attached.

What I would do before the next quarterly review:
- Store the definition version (like ai_adoption_phase.version) next to every number you export.
- Annotate Dec 10 and the January phase change on every trend chart.
- Compare like for like: same window, same definition, or say plainly that you can't.

GitHub's own docs call ROI comparisons "directional associations, not proof." Treat agent adoption metrics as instrumentation that is still being calibrated.

How are you tracking agent adoption on your team, and do you version the definitions?

#GitHubCopilot #AIAgents #EngineeringMetrics #DeveloperProductivity #SoftwareEngineering

Sources:
1. GitHub Changelog, "Improvements to GitHub Copilot usage reporting" (Dec 11, 2026): https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/
2. GitHub Docs, "AI adoption phases": https://docs.github.com/en/copilot/reference/copilot-usage-metrics/ai-adoption-phases
3. GitHub Changelog, "Update your IDE to restore agent activity in Copilot usage metrics" (Oct 6, 2026): https://github.blog/changelog/2026-10-06-update-your-ide-to-restore-agent-activity-in-copilot-usage-metrics
4. GitHub Docs, "Interpreting usage and adoption metrics for GitHub Copilot": https://docs.github.com/en/copilot/reference/copilot-usage-metrics/interpret-copilot-metrics
