# Review: 2026-12-10 recall-eval

## Fact-check (fact-checker agent definition, run inline against the cited sources)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Published Dec 9, Apache-2.0 benchmark for coding-agent memory tools | blog, dataset card | supported | license from card metadata |
| 676 questions, six sets, EN/ZH/PT | blog table, card | supported | 240+100+100+36+100+100 |
| Sets from funes-memory, pi sessions, SWE-chat, plus two ShareGPT control sets | blog, card | supported | first draft said "Claude Code"; reworded, not verified |
| decision / investigation / verdict kinds | blog | supported | card lists three more kinds; post says "something like" |
| No run of four words shared with answer message | blog | supported | |
| ShareGPT BM25 + reranker 96% found@8 vs 97% ceiling | blog chart alt text | supported | |
| BM25 top 30 misses 19-33% on coding sets | blog | supported | verbatim |
| Sessions mostly tool calls and tool results | blog | supported | stated about coding-agent sessions vs LongMemEval |
| Reply size reported to stop transcript dumping | blog | supported | verbatim |
| Found = gold message within first 8 hits; score.py stdlib only | dataset card | supported | |
| funes 1.14.0 82-92% on four coding sets; tuned on dataset, "playing at home" | blog | supported | |
| Image headline "up to 1 in 3" | blog (19-33%) | supported | first render said "1 in 3", corrected to "up to" |
Unsupported claims removed: "Claude Code" as a session source; "not against a model's opinion" framing.

## Checklist
- Factual accuracy: pass
- Originality: pass (own framing: chat vs agent transcript gap, what to copy, vendor caveat)
- Writing: pass (hook first line, short paragraphs, question, 5 hashtags, 2,476 characters)
- Relevance: pass (AI agents, coding agents, engineering evaluation)
- Image quality: pass (1920x1080, text fits; re-rendered twice to fix accuracy and an orphaned subtitle word)
- Sources: pass (primary: Hugging Face blog, dataset card, GitHub repo)
