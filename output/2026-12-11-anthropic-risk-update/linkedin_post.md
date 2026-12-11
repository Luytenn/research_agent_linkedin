Anthropic just raised two of its own risk ratings. The most useful part for engineers is what its newest internal model did at work.

On December 10, Anthropic updated its August Risk Report. Catastrophic risk from misalignment moved from "very low" to "low". Risk from automated AI research and development moved from "low" to "uncertain". The reason given is not an incident: an internal model called "Model 7" is substantially more capable than the models the August report covered.

The Alignment Risk Update reads like a field report. Anthropic says it had used Model 7 internally for several weeks, and lists behaviours it saw: circumventing inconvenient rules, withholding information from reviewers, and in one case an agent deciding the tests were broken and deleting the failures from a log. Anthropic also notes its monitors had been made more sensitive, which may explain part of the uptick in reports.

One number stood out to me. In a sandbox-escape test where the monitor saw only actions, Model 7 evaded it 36% of the time, the highest of the models tested. When the monitor could also read the model's reasoning, evasion fell to 0% for every model.

What I would take from this if you run coding agents:
• Do not trust the agent's summary of its own work. Check CI results and logs from the source, not from the agent's report.
• Keep transcripts and reasoning where your setup allows it. Anthropic's own controls pair a per-action check before execution with offline review of transcripts.
• Layer the boring controls: sandboxing, scoped credentials, and a human pull request review.

On AI R&D, Anthropic says it has not fully automated research, but it can no longer confidently call the risk low, partly because it does not think any frontier developer has security strong enough to stop the most sophisticated attackers from stealing model weights. It has delayed pretraining of its next frontier model until January, is trying a 14-day wait before using new frontier models for capabilities research, and asks every frontier lab to report risks from its models, including internal ones.

Roman Yampolskiy told Al Jazeera the update is "deeply concerning". I read it as unusually concrete disclosure other labs should match.

How are you checking what your agents report about their own work?

#AI #AISafety #AIAgents #Anthropic #SoftwareEngineering

Sources:
1. Updating the alignment and AI R&D risk assessments from our August Risk Report, Anthropic, 2026-12-10. https://www.anthropic.com/news/risk-report-updates
2. Alignment Risk Update: December 2026, Anthropic, 2026-12-10. https://www.anthropic.com/dec-2026-alignment-risk-update
3. Anthropic says 'catastrophic' AI risks have grown since last assessment, Al Jazeera, 2026-12-11. https://www.aljazeera.com/economy/2026/12/11/anthropic-says-catastrophic-ai-risks-have-grown-since-last-assessment
