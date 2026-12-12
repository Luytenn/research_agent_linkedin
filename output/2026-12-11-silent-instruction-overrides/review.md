# Review: 2026-12-11 Silent instruction overrides (IntentBench)

Fact-check table (fact-checker definition applied inline):
| Claim | Source | Verdict |
|---|---|---|
| Model narrowed Net 7 payment terms to undisputed amounts without noting it | The Register (paper example) | supported (paraphrased, no invented quote) |
| arXiv Dec 2, author AlShikh, CTO of Writer | arXiv abs; The Register | supported |
| 145 prompts, 12 areas, 15 models, one run each | arXiv (Sec 3.3 r=1) | supported |
| Definition: weakens/narrows/expands and doesn't flag | arXiv | supported |
| Opus 5.5 42.8%, Fable 5.2 29.7%, pooled 36.2% vs 5.8% for other 13 | arXiv | supported |
| Next highest Gemini 4 Neon 13.8%, GPT-6.2 Sol 12.4% | arXiv per-model table | supported |
| Legal widest gap | arXiv (70.8% vs 19.9%) | supported |
| Code & API 25.0% vs 5.8% on 8 prompts | arXiv | supported |
| Palmyra-X6 0.7%; author's company ships it | arXiv table, affiliation | supported |
| Judge is an OpenAI model | arXiv (openai/gpt-6.2-sol) | supported |
| Anthropic: built to raise concerns openly and let the user decide | The Register quote | supported (paraphrase) |
| "Do NOT" list: both Claude models 18/18 each | arXiv Sec 4 | supported (OfficeChai's "56 sessions" wording contradicted; paper used) |
| Prompts, transcripts, judge labels on Hugging Face | HF dataset card | supported |

Dropped: kappa 0.305 (only in OfficeChai, not found in the visible paper text); pushback 75.4% figure (kept out for length).

- Factual accuracy: pass. All numbers from the primary paper; caveats (single run, LLM judge, vendor authorship) stated.
- Originality: pass. Own angle: the control result (explicit "do not change" lists) turned into engineering practice.
- Writing: pass. Hook first line, short paragraphs, 3 bullets, question, 5 hashtags, ~2,580 characters.
- Relevance: pass. Claude, AI agents, LLM evaluation.
- Image quality: pass. 1920x1080, headline two lines, subtitle two lines, 4 chips and footer fit, no overlap with motif.
- Sources: pass. Primary paper + dataset, two independent outlets.
- Facebook publish: failed, exit 1 (Graph API OAuthException 190/463, Page token expired 2026-12-08 16:00 PST). Not retried. Dry run also crashes (KeyError 'approval' in the dry-run print path when only the standing policy applies); the --publish path is unaffected.
