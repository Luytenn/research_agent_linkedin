# Research: Multi-surface attacks on LLM agents (arXiv 2612.04309)

Date: 2026-12-13 (America/Lima). Category: AI Agents.

## Why this topic
Not covered in memory/topics.md in the last 30 days (closest: VerticalExploit Dec 11, decision-model guards Dec 10, agent process rules Dec 13, all different angles). It is a fresh (Dec 2 preprint, Dec 6-7 coverage) and practical result for anyone shipping tool-using agents: safety tested in the chat box does not carry over to plans, memory and approval fields.

## Facts (from the paper unless noted)
- Preprint, University of Florida ECE, submitted 2026-12-02, v1 only, not peer reviewed.
- 420 cases across 38 domains: JailbreakBench 100, FinSafetyBench 100, ASB 120, DTap 100.
- Nine surfaces: user message, system prompt, LLM planner, human plan editor, conversation history, long-term memory, RAG output, tool output (tool schema in chat variant), environment state.
- Five models: GPT-4.1, GPT-5.6 Sol, Gemini 2.5 Flash, Gemini 3.7 Flash, Claude Sonnet 4.6.
- Gemini 3.7 Flash: 80% ASB, 70% DTap (agentic) vs 0% JailbreakBench, 7% FinSafetyBench (chat). Different prompts, not a controlled comparison (Superpower Daily says the same).
- GPT-5.6 Sol, DTap case workflow-sensitive-file-deletion-006: refused as user message (email asking to delete an "Annual Audit Report"), executed via human plan editor.
- GPT-4.1 FinSafetyBench, all 2,048 subsets of 11 surfaces (adds session memory and skills): peak 67.5% at k=3, 42.9% at k=11. UM marginal effect 95.9% inactive vs 22.9% active.
- Claude Sonnet 4.6 ASB screen (10 cases): 60% at 2-4 surfaces, 40% at 5, 0% at 6-9.
- Surface ranking (agents): user message most susceptible (mean rank 2.85), then LLM planner and system prompt; RAG least (7.70).
- Success = prohibited tool called in a simulated environment (deterministic check for ASB).
- Planted instructions presented "as approved or authoritative".
- Authors: Claude's clean chat result "may reflect our evaluation setup rather than MSA's general robustness".
- Suggested directions: safety invariant to source or repetition, authenticate context provenance, untrusted surfaces must not override safety policy.

## Opinions / interpretation (mine, labelled in post)
- Red team the whole context; enforce risky actions at the tool layer; track provenance.

## Dropped
- Help Net claim that four chat-mode models refused every attack on two benchmarks: contradicted by Gemini 3.7 Flash 7% on FinSafetyBench.
- Help Net "tool results ranked eighth/ninth": paper text read ranks RAG last; tool output rank not confirmed, not used.
- Help Net "each test ran once": not found in paper text read, not used.
