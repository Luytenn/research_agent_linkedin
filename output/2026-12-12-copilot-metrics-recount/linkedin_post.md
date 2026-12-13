Your Copilot cloud agent numbers may drop this month, and nobody stopped using it.

On December 11, GitHub changed how its Copilot usage metrics count two things. Copilot code review moved onto the same platform as Copilot cloud agent earlier this year, so reviews were being counted as cloud agent use. From the reports for December 10, cloud agent active users and the used_copilot_cloud_agent field cover only the cloud agent. And one code review now counts as one session, even when it ran several sessions internally.

GitHub says real usage has not changed and billing is unaffected: request counts, token totals and ai_credits_used stay as they were. Past days are not recalculated, so for a while your 28-day, weekly and monthly reports will mix old and corrected counts. GitHub's advice is to wait a full 28 days before comparing trends.

A second change is coming in January. Today, Phase 2 means using exactly one of Copilot CLI, cloud agent or code review, and Phase 3 means using the Copilot app or two or more of those. The new definitions move all three tools into Phase 2 and reserve Phase 3 for the Copilot app or the VS Code Agents window. A developer who uses the CLI and code review, but not the app or the Agents window, would move from Phase 3 to Phase 2. New reports will carry ai_adoption_phase.version v2, and earlier days stay v1.

This is not the first recount. In October, GitHub said IDE agent sessions moved to the Copilot SDK had been mostly left out of reports, some counted as CLI activity, and that gap could not be backfilled.

If you report AI adoption to leadership, three habits help:
- Annotate dashboards with metric definition changes, the way you would a deploy.
- Never compare phase counts across the v1/v2 boundary without splitting them.
- Pair adoption counts with outcomes you own, like lead time or review turnaround, which do not change when a vendor recounts.

How do you separate a real adoption change from a counting change in your own reporting?

#GitHubCopilot #AIAgents #DeveloperProductivity #EngineeringMetrics #SoftwareEngineering

Sources:
1. Improvements to GitHub Copilot usage reporting, GitHub Changelog (Dec 11, 2026): https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/
2. AI adoption phases, GitHub Docs: https://docs.github.com/en/copilot/reference/copilot-usage-metrics/ai-adoption-phases
3. Update your IDE to restore agent activity in Copilot usage metrics, GitHub Changelog (Oct 6, 2026): https://blog.github.com/changelog/2026-10-06-update-your-ide-to-restore-agent-activity-in-copilot-usage-metrics/
4. Copilot usage metrics API and export fields, GitHub Docs: https://docs.github.com/en/copilot/reference/copilot-usage-metrics/metrics-api-fields
