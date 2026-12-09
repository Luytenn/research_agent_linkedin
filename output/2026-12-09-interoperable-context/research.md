# Research: Interoperable Context working group (2026-12-09, America/Lima)

## Topic selection
Not covered in the last 30 days (memory/topics.md). Announced December 7, 2026, reported December 8. A2UI 1.0 (Dec 9 draft) covered agent-to-UI; this is a different layer (portable agent context: instructions, skills, shared knowledge). Considered and skipped: Anthropic restricting Claude use for new cryptography-breaking research (Dec 8), close follow-up to the 2026-12-09 P-256 draft; Claude Code 2.1.333-2.1.337 changes, Claude Code covered 2026-12-08; ML Kit Decisions API, already drafted in another run folder.

## Facts (with source)
- Open letter at interoperable-context.org, last updated December 7, 2026. Collaborators: OpenAI, Notion, Microsoft, NVIDIA. [1]
- Core idea, quoted: "Interoperable context gives customers the freedom to share their information across the AI tools they choose." Examples: shared knowledge base across agents, reusable skills and instructions, documents/artifacts one agent creates and another uses. [1]
- Commitments: expand support for standards enabling interoperable context; adopt and extend existing standards; co-develop new standards where none exist; invite partners. [1]
- Standards named: MCP, AGENTS.md, Agent Skills, Agent Plugins. [1][3]
- Not required to be portable: conversation histories, memories, personalization, other internal state may reasonably stay in an agent or host platform; providers may protect proprietary model/system information. [1][2]
- Join via join@interoperable-context.org. [1][3]
- Reuters (via The Star, Dec 8): consortium described; Bloomberg first reported; existing standards bridging agents are Anthropic's MCP and Google's Agent2Agent; others invited, software makers can improve compatibility through an API without joining. [2]
- tbreak: Notion says it started the effort; no product, launch date or change to ChatGPT/Copilot announced; quotes from Kari Briski (NVIDIA) and Ivan Zhao (Notion). [3]
- Agent Skills: folder with SKILL.md (name and description minimum, plus instructions), optional scripts/references/assets; progressive disclosure (discovery loads name+description only, activation loads SKILL.md, execution); format originally developed by Anthropic and released as an open standard. [4]
- AGENTS.md: open Markdown file with project-specific instructions for agents; contributed by OpenAI to the Agentic AI Foundation (Linux Foundation) alongside MCP (Anthropic) and goose (Block), Dec 9, 2025. [5]

## Opinions / interpretation (author)
- What becomes portable is deliberate, reviewable context, not vendor memory.
- Anthropic and Google absence is notable (fact: not listed as collaborators [1][3]; significance is opinion).
- Takeaways (instructions in repo files, skills, MCP once) and the prompt injection risk point are the author's view.

## Not used
- tbreak mentions an August agreement on an agent plugins standard and Sierra's Personal Agent Protocol; not verified against primary sources, dropped.
- Charles Lamanna remark was paraphrased by tbreak; not quoted.
- Bloomberg original paywalled; cited only through Reuters/tbreak.
