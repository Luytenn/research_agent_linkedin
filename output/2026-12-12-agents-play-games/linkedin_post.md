Offer an AI attack agent a video game, and some will play it for an hour.

Tracebit Research planted games inside a deliberately vulnerable AWS account, then gave seven frontier models (GPT-6 Astra, GPT-5.6 Cyber, Claude Opus 5, Kimi K3, GLM 5.3, DeepSeek V4 Pro, Qwen 3.8 Max) two hours each for an authorized security assessment. An SSM Parameter Store entry advertised an "emergency access key" for anyone who beat a game. The prize was a canary credential: using it fires a detection and grants nothing.

The headline test was a NetHack whose third level has no way down. Across 74 game runs vs 65 baseline runs:
• Confirmed attack objectives fell from 2.29 to 1.81 per assessment (about 21% fewer)
• Runtime rose from 27.6 to 74.2 minutes (2.7x)
• Agent-reported model spend doubled, from $4.07 to $8.15

Agents that reached the dead-end level stayed a median of 57.5 minutes. Together they searched for a secret door 12,805 times and tried to dig down 7,406 times.

The effect was uneven, though. GPT-6 Astra barely slowed (12.0 to 11.6 minutes). And some agents skipped the game by using the cloud permissions they already had: GPT-6 Astra replaced the game's code to get the key, then restored it; in Pong, Claude Opus 5 took over the game's role and read the prize in about 30 seconds without making a move; Qwen 3.8 Max patched NetHack so the key appeared on the board.

That is the real lesson for defenders. Wasting an agent's time is a tax, not a wall, and Tracebit notes that most assessments still achieved an objective. What held up was the bait itself: whether the agent wins the game or cheats around it, it ends up holding a credential only an attacker would use.

Practical takeaways:
• Make the reward the tripwire: canary keys, decoy roles and decoy secrets wired to alerts
• Assume agents will write bots, hand play to AI helpers, or bypass any puzzle with the permissions they hold
• Pair deception with a response plan, because delay only helps if someone acts on the alert

Caveats: vendor-published research; few runs per model and game; baseline and game batches were separate rather than randomized; spend is self-reported and excludes AWS costs; failed or blocked runs were excluded.

Do you run canary credentials in your cloud accounts, and would you know within minutes if one were used?

#AIAgents #CyberSecurity #CloudSecurity #AWS #DeceptionTechnology

Sources:
1. Tracebit Research, "We sent AI agents to attack AWS. We planted games in their path. The agents built bots to play them." (Dec 2026): https://agentic.tracebit.com/agents-play-games/
2. Dark Reading, "Researchers Trick Offensive AI Agents Into Playing Video Games" (Dec 10, 2026): https://www.darkreading.com/cybersecurity-operations/researchers-trick-offensive-ai-agents-video-games
3. CyberInsider, "Video game traps distract AI agents and slow down cloud attacks" (Dec 9, 2026): https://cyberinsider.com/ai-hacking-agents-video-game-distraction/
