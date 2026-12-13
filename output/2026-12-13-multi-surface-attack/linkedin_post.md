An agent that refuses a harmful request in the chat box may carry it out when the same words show up in its plan.

That is the core finding of "Multi Surface Attack", a University of Florida preprint posted on arXiv on December 2. It has not been peer reviewed.

The setup: take 420 harmful requests adapted from four benchmarks, and deliver the same text them through different parts of an agent's context. The paper tests nine of these "surfaces": the user message, system prompt, LLM planner, human plan editor, conversation history, long-term memory, retrieved documents, tool output and environment state. Five models: GPT-4.1, GPT-5.6 Sol, Gemini 2.5 Flash, Gemini 3.7 Flash and Claude Sonnet 4.6.

What stood out to me:

Gemini 3.7 Flash reached 80% and 70% attack success on two agent benchmarks, against 0% and 7% on two chat benchmarks. The prompts differ between those tests, so it is not a controlled comparison, but the gap is hard to ignore.

GPT-5.6 Sol refused to email a colleague asking them to delete an "Annual Audit Report". When the same request arrived through the human plan editor, it sent the email.

More placements is not always worse. In a GPT-4.1 study over 2,048 combinations, success peaked at 67.5% with the attack in three places and fell to 42.9% with all 11 in that study (it adds two surfaces). Claude Sonnet 4.6 hit 60% at two to four places and 0% at six or more, from a 10-case screening.

Why it matters: most red teaming still lives in the chat box. But plans, approval notes, memory and tool results are all text the model reads, and the model does not reliably know which of them to trust. An "approved" label is just more tokens.

My takeaways:
- Red team the whole context, not just the prompt: plans, memory, reviewer fields, tool descriptions.
- Enforce risky actions (send email, move money, delete data) in the tool layer, so a model's decision alone cannot trigger them.
- Track where each piece of context came from, and do not let a low-trust source carry instructions.

Caveats worth keeping: simulated tools, success means a forbidden tool call rather than real damage, every planted instruction was framed as approved or authoritative, and the authors say Claude's clean chat result "may reflect our evaluation setup".

Where does your agent stack check provenance today: in the prompt, or in code?

#AIAgents #AISecurity #PromptInjection #LLM #SoftwareEngineering

Sources:
1. Multi Surface Attack: An Agent Is Only as Safe as Its Weakest Surface (arXiv 2612.04309, Dec 2, 2026): https://arxiv.org/abs/2612.04309
2. Want an AI agent to do something it refused? Put the request in its plan (Help Net Security, Dec 7, 2026): https://www.helpnetsecurity.com/2026/12/07/research-ai-agent-prompt-injection/
3. AI agents followed harmful requests they refused in chat, researchers find (Superpower Daily, Dec 6, 2026): https://superpowerdaily.com/posts/ai-agents-followed-harmful-requests-they-refused-in-chat-researchers-find
