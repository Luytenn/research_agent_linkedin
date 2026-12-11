# Review: 2026-12-11 Programmatic tool calling in GitHub Copilot

Fact-check table (fact-checker definition applied inline against fetched sources):
| Claim | Source | Verdict |
|---|---|---|
| Public preview Dec 10 for Copilot CLI, app and SDK | GitHub Changelog | supported |
| Model writes JavaScript, run via run_program, only final result returned | GitHub Changelog | supported |
| Loops, dependent calls, filtering happen in code | GitHub Changelog | supported |
| Claude API lists PTC as stable, allowed_callers, Python in code execution container | Claude docs (status: stable; async Python functions) | supported |
| OpenAI: JavaScript in isolated V8 runtime | OpenAI docs | supported |
| ~38% fewer billed input tokens, 75-tool benchmark, no accuracy change | Claude docs | supported |
| 20-40% typical savings with 10-49 tool definitions | Claude docs | supported |
| τ²-bench: unchanged scores, ~8% more cost, 1-2 sequential calls per turn | Claude docs | supported |
| Fit/weak-fit lists | Claude docs | supported |
| Copilot programs and calls go through permission prompts, hooks, sandbox | GitHub Changelog | supported |
| allowed_callers not a security boundary; results are strings that may carry code | Claude docs | supported |
| OpenAI: check arguments per call, approval for high-impact actions | OpenAI docs | supported |
| Opt-in steps and versions (CLI 1.0.123+, app 1.7.0+, SDK 2.0.11+) | GitHub Changelog | supported |
| "Three vendors now agree on the shape" | Opinion | labelled as framing |

- Factual accuracy: pass. All numbers attributed to Anthropic's docs; no Copilot numbers claimed.
- Originality: pass. Own framing (cross-vendor convergence, when it pays vs costs) and checklist.
- Writing: pass. Hook first line, short paragraphs, 5 hashtags, 2,913 characters.
- Relevance: pass. AI agents, Claude, engineering automation.
- Image quality: pass. 1920x1080, headline one line, subtitle two lines, chips and footer fit.
- Sources: pass. Three official primary sources (GitHub, Anthropic, OpenAI).
- Facebook publish: failed, exit 1 (Graph API OAuthException 190/463, Page token expired 2026-12-08 16:00 PST). Not retried.
- Note: dry run (no --publish) crashes with KeyError 'approval' when the standing policy is used, because the dry-run print reads meta['approval']; the --publish path is unaffected.
