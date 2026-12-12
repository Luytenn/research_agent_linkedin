A 27B open-weight model, fine-tuned on about 12,000 agent turns, now beats the best result of its base model by 11 tasks on an observability benchmark. The useful lesson is how Grafana Labs checks it.

On December 10, Grafana released O11y-1 Flash under Apache 2.0, in BF16 and FP8 on Hugging Face. It is a LoRA fine-tune of Qwen3.8-27B, trained on 11,976 synthetic examples from Grafana Assistant sessions (no customer data, per Grafana). It works through the open source Grafana MCP server against Loki, Grafana, Tempo and Mimir.

The numbers, all Grafana's own: on o11y-bench 1.1 it solved 52 of 64 tasks on all three attempts, versus 41 for the best Qwen3.8-27B result. Dashboarding went from 1 of 7 to 4 of 7. General skills held: IFBench 79 vs 79.5, within noise. The New Stack notes Claude Opus 5.5 still solves 60 of 64 on that leaderboard, so it is not the best model on that leaderboard, but it is one you can host yourself.

Grafana also lists the limits: some tasks regressed, the benchmark covers a narrow task set, the base and fine-tune were served by different providers, and the model can still write wrong queries or reach unsupported conclusions. Its advice: start with a narrowly scoped service account.

The second release answers the obvious next question: did the agent actually do the job? Gavel-1 models read agent conversations and return fail, partial or pass probabilities. On Grafana's internal JudgeBench (538 sessions, 94 tasks) the preview model scored 88.2 vs 66.0 for Claude Haiku 5.5, at about a quarter of the cost based on early internal testing. The open 2B Nano is, in Grafana's words, "not yet reliable as a pass or fail decision model" (it passes 45% of bad sessions), and Grafana says the probabilities "aren't perfectly calibrated."

What I take from it for engineering teams:
- Build the eval before you pick the model.
- A small specialist you host can be good enough when the task is narrow and the tools are well defined (MCP helps).
- Treat any judge model as a signal: set thresholds on your own labelled sessions and measure missed failures and false alarms.

Self-hosting changes where inference runs, not what the agent can touch. That still comes down to the permissions you give it.

Would you trade a few points of accuracy for a model you can run inside your own network?

#AIAgents #Observability #OpenSource #LLMOps #SRE

Sources:
1. Grafana Labs, Introducing Grafana O11y-1 Flash (Dec 10, 2026): https://grafana.com/blog/introducing-grafana-o11y-1-flash/
2. Grafana Labs, press release: specialized open-weight and decision models (Dec 10, 2026): https://grafana.com/press/2026/grafana-labs-introduces-specialized-open-weight-and-decision-models/
3. Grafana Labs, Introducing Grafana Gavel-1 (Dec 10, 2026): https://grafana.com/blog/introducing-gavel-1/
4. The New Stack, Grafana observability AI models (Dec 10, 2026): https://thenewstack.io/grafana-observability-ai-models/
