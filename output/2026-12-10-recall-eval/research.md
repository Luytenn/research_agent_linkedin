# Research: Hugging Face recall-eval, a benchmark for coding-agent memory

Date (America/Lima): 2026-12-10
Category: AI Agents

## Why this topic
Published Dec 9, 2026; not covered in memory/topics.md. Agent memory retrieval has not been covered in the last 30 days (closest: Interoperable Context on portable context, 2026-12-09, which is about formats, not retrieval quality).

## Facts (from sources)
- Hugging Face blog "recall-eval" (Dec 9, 2026, David Corvoysier): "Coding agents are goldfish, and memory tools keep them consistent between sessions. To improve our own, funes, we needed a benchmark."
- 676 questions in six sets: funes-memory 240 EN (139 sessions, 38,703 messages); thomasmustier-pi-sessions 100 EN (715 sessions, 161,068 messages); swe-chat 100 ZH (635 sessions, 104,646 messages) and 36 PT (153 sessions, 39,414 messages); sharegpt 100 EN and 100 ZH (2,000 sessions, 6,738 messages) as a chat control.
- Question kinds include decision ("a choice the user stated"), investigation ("something the user asked the agent to check"), verdict ("the outcome of a test, build or benchmark"); the dataset card also lists opening, follow-up, correction.
- Questions share "no run of four words (six Chinese characters) with the message containing the answer."
- Metrics: hit@1, hit@5, found@8, MRR, median reply size. "Without reply size next to recall, a tool could inflate found@8 simply by dumping whole transcripts into the agent's context."
- Dataset card: "A question is found when one of its first 8 hits shows one of its gold messages." score.py uses only Python's standard library. License Apache-2.0.
- Baseline: on sharegpt chat, BM25 + cross-encoder reranking reach 96% found@8 vs a 97% top-30 ceiling. "On coding-agent transcripts, BM25's top 30 misses the answer for 19% to 33% of the questions, so the reranker never sees it."
- Reason given: LongMemEval "is built from chat histories, while a coding agent's sessions are mostly tool calls and tool results."
- funes 1.14.0: 82-92% found@8 on the four coding-agent sets, 98-99% on sharegpt. "funes was tuned on this dataset, so it is playing at home here."
- Example: funes 1.14.0 on thomasmustier-pi-sessions hit@1 38, hit@5 79, found@8 87, MRR 0.543, median reply 15,656 chars.
- gte-reranker-modernbert-base had best MRR (0.398) among open rerankers on funes-memory.
- funes (GitHub): "Durable memory for your AI coding agents"; indexes Claude Code, Codex, pi and Hermes sessions; local Lance dataset; fuses vector + BM25 search and reranks; Apache 2.0.

## Opinions / interpretation (ours)
- Chat-based memory benchmarks overstate how well memory works for coding agents.
- Teams should evaluate memory layers on their own transcripts and report recall with reply size.

## Not used
- Exact reason coding transcripts are harder beyond "mostly tool calls and tool results" (not stated in the post).
- funes GitHub release version (page copy shows no releases; version taken from the blog only).
