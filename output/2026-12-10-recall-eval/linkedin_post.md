Your coding agent's memory can look solved on chat data and still miss a third of what it needs on real agent transcripts.

On December 9, Hugging Face published recall-eval, an Apache-2.0 benchmark for memory tools that help coding agents recall earlier sessions. It has 676 questions across six sets, in English, Chinese and Portuguese, drawn from real coding-agent session logs (funes-memory, pi sessions, SWE-chat) plus two ShareGPT chat sets as a control. Each question asks about something like a decision the user stated, something the user asked the agent to check, or the verdict of a test or build, and is worded so it shares no run of four words with the message that answers it.

The headline is the gap between chat and agent work. On ShareGPT chat, plain BM25 plus a cross-encoder reranker finds the answer in its top 8 hits 96% of the time, against a 97% ceiling. On the coding-agent sets, BM25's top 30 misses the answer for 19% to 33% of questions, so the reranker never even sees it. The authors' explanation is simple: a coding agent's sessions are mostly tool calls and tool results, not conversation.

Two design choices are worth copying for any agent memory you build or buy:

• Report recall next to reply size. A tool can inflate found@8 by dumping whole transcripts into context, so the scorer also prints the median reply size.
• Score against the exact messages that hold the answer. A question counts as found only when one of the first 8 hits shows a gold message, and score.py needs nothing beyond the Python standard library.

Read the vendor result with care. Hugging Face's own memory tool, funes 1.14.0, reaches 82% to 92% found@8 on the four coding sets, but the post says plainly that funes was tuned on this dataset, so it is "playing at home."

The practical takeaway: before you trust an agent's memory layer, run it on your own transcripts. The benchmark ships session lists and a scorer, so you can point your tool at it, or build a few dozen questions from your own team's sessions the same way.

How do you check today whether your agent remembers the right decision, rather than a plausible one?

#AIAgents #CodingAgents #LLMEvaluation #RAG #SoftwareEngineering

Sources:
1. Hugging Face, "recall-eval" (Dec 9, 2026): https://huggingface.co/blog/recall-eval
2. recall-eval dataset card: https://huggingface.co/datasets/huggingface/recall-eval
3. funes, durable memory for AI coding agents: https://github.com/huggingface/funes
