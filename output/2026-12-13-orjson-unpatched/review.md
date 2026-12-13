# Review

## Fact-check (fact-checker agent, each claim against its cited source)
21 claims checked against Trail of Bits (primary) and Simon Willison. 17 supported, none unsupported after fixes. Fixes applied:
- Hook said bugs were found "in July"; the ToB page gives no discovery date (only BleepingComputer does). Now "Four months after the first report" (Aug 6 to Dec 10).
- Removed pydantic_core as an alternative; ToB's Dec 11 update replaced it with jiter.
- "Did not answer for four months" overstated; now "went quiet after a single reply" (Aug 26).
- "CERT/CC" kept: BleepingComputer and The Hacker News use it; ToB says "CERT".
Opinion lines are framed as the author's ("My read", "What I'd do").

## Checklist
- Accuracy: pass.
- Originality: pass. Own angle (AI finding vs maintainer fixing) and own checklist; no copied text.
- Writing: pass. Hook first line, short paragraphs, 4-item checklist, question, 6 hashtags, 2,966 characters.
- Relevance: pass. AI-found vulnerabilities, open source supply chain, AI stacks depend on orjson.
- Image: pass. 1920x1080 rendered locally with scripts/generate_image.py (exit 0); headline, subtitle, 5 chips and footer fit, no overlap.
- Sources: pass. Trail of Bits primary post, oss-security, BleepingComputer, The Hacker News, Simon Willison.
