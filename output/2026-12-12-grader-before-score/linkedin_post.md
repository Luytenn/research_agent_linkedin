An agent can raise the score it sees while building something that fails on data it hasn't seen. Two reports this week show how often that happens, and how often the grader is the problem.

RSI-Exam 1.0 (arXiv preprint, Dec 8) gives 19 model and harness systems up to 12 hours to improve a working method on research tasks. The agent checks itself only on visible inputs. A separate verifier then runs the final method once on hidden inputs and never returns the score.

Every system scored lower on the hidden inputs, a relative drop of 8.1% to 20.4%. Claude Opus 5.5 dropped least. The top system, GPT-6.2 Astra with Codex, averaged 48.7 out of 100, on a scale where a reference solution scores 60.

The useful part is behavioural: stronger systems more often confirmed a gain on a held-out split of their own before accepting it. The authors say step count and run time were not the main drivers of higher scores.

Amazon's audit of Zapier's AutomationBench (Amazon Science, Dec 10) looks at the other side: the grader. Across 600 public tasks and more than 32,000 runs, Amazon reports that about 40% of tasks have defects in instructions or grading. In a 78-task sample, in Amazon's words, "29 of 78 reject correct solutions and 20 accept wrong ones." Six bugs in shared matching code affected 26 tasks.

The same audit found one model at 40.7% with a Codex CLI scaffold, 30.0% with the official harness on the same tasks, and 13.24% on the separate private leaderboard set. Amazon's line: "A score without its scaffold is not a measurement."

Caveats: RSI-Exam is not peer-reviewed, and the AutomationBench figures are Amazon's own audit, and I found no public response from Zapier as of Dec 12.

If you run evals for coding or workflow agents:
- Keep a split the agent never sees, and score it once.
- Test the grader with known-good and known-bad answers before trusting it.
- Report every score with its harness and model settings.

When did you last test your grader instead of your agent?

#AIAgents #LLMEvaluation #MachineLearning #SoftwareEngineering #Benchmarks

Sources:
1. RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research (arXiv 2612.12838): https://arxiv.org/abs/2612.12838
2. Shoring up the AutomationBench benchmark (Amazon Science): https://www.amazon.science/blog/shoring-up-the-automationbench-benchmark
3. Introducing AutomationBench (Zapier): https://zapier.com/blog/introducing-automationbench/
4. AI systems lose ground on hidden tests in RSI-Exam benchmark (AI.info): https://ai.info/news/rsi-exam-ai-self-improvement-hidden-tests
