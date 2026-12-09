OpenAI, Microsoft, NVIDIA and Notion just agreed on something every engineer who juggles two coding agents already feels: your context should not be locked inside one tool.

On December 7 the four companies published an open letter launching "Interoperable Context", a working group to make the knowledge you give agents portable. The examples in the letter are practical: a shared knowledge base across agents, skills and instructions you write once and reuse, and documents one agent creates that another can pick up.

There is no new product or launch date. The commitments are to adopt and extend existing standards where they exist, co-develop new ones where they don't, and invite other companies in. The letter names four building blocks: MCP, AGENTS.md, Agent Skills and Agent Plugins.

The line between portable and private is the interesting part. The letter says conversation histories, memories, personalization and other internal state can reasonably stay inside each platform. So what moves is the deliberate, reviewable context (instructions, skills, shared documents), not the vendor's memory of you.

Worth noting who is not on the letter: Anthropic and Google are not listed as collaborators, even though Anthropic originated both MCP and the Agent Skills format, and Google created A2A. Reuters describes MCP and A2A as the standards already bridging agents today.

What I would do with this now, as an engineering team:
- Keep agent instructions in plain files in the repo (AGENTS.md next to the README), not in one tool's settings screen.
- Package repeatable workflows as skills: a folder with a SKILL.md (name, description, instructions) plus scripts. Agents load only the name and description until a task needs the rest.
- Expose internal systems through MCP servers once, instead of writing a plugin per assistant.

Portable context also means portable risk: a skill or instruction file that every agent trusts is a prompt injection target for every agent. Review those files like code.

Are your agent instructions in version control yet, or still scattered across tool settings?

#AIAgents #MCP #DeveloperTools #SoftwareEngineering #GenerativeAI

Sources:
1. Interoperable Context, open letter (Dec 7, 2026): https://interoperable-context.org/letter
2. Reuters via The Star, "Nvidia, OpenAI, Microsoft to form consortium to make AI agents interoperable" (Dec 8, 2026): https://www.thestar.com.my/tech/tech-news/2026/12/08/nvidia-openai-microsoft-to-form-consortium-to-make-ai-agents-interoperable-bloomberg-news-reports
3. tbreak, "OpenAI and Microsoft form group to connect AI agents" (Dec 8, 2026): https://tbreak.com/openai-microsoft-nvidia-notion-ai-agents-interoperable-context/
4. Agent Skills overview: https://agentskills.io/
5. OpenAI, Agentic AI Foundation and AGENTS.md (Dec 9, 2025): https://openai.com/index/agentic-ai-foundation/
