# LinkedIn Research Agent

Autonomous daily agent that researches AI and Android development news and drafts an
original LinkedIn post with a 16:9 image. **Drafts only. Never publish without explicit
human approval.**

## Scope
Topics: Artificial Intelligence, AI agents, Claude and Claude Code, Android development,
Kotlin and Jetpack Compose, software engineering automation.

## Daily workflow
Follow `.claude/skills/linkedin-research/SKILL.md` step by step. Summary:
1. Initialize: read this file, the skill, `.claude/agents/`, and every file in `memory/`.
2. Select a topic not covered in the last 30 days (check `memory/topics.md`) unless there
   is a significant new development, and say why.
3. Research: web search, prefer official docs and reputable technical outlets, at least
   three sources, record title, URL, publication date, key findings; separate facts from opinions.
4. Fact-check with the `fact-checker` agent definition: verify claims against the original
   source, flag contradictions, drop unsupported claims. Never invent sources or numbers.
5. Write the post (English, professional, educational, hook first line, short paragraphs,
   3 to 6 hashtags, references at the end). Keep it under 3,000 characters.
6. Image: render locally (no third-party APIs, no API keys):
   `python3 scripts/generate_image.py --title "<short headline>" --subtitle "<one-line idea>" --category "<category>" --tags "<tag1,tag2,...>" --footer "Sources: <publishers>" --out output/<date>/generated_image.png`
   Then open the PNG and check the text fits and reads well. If it exits non-zero, record the
   failure in review.md and metadata.json. Never fake an image.
7. Review: accuracy, originality, writing quality, relevance, image quality, source validity.
8. Save to `output/YYYY-MM-DD/`: research.md, sources.md, linkedin_post.md,
   generated_image.png (if generated), review.md, metadata.json.
9. Update memory: `memory/topics.md`, `memory/research-history.md`, `memory/publishing-history.md`.
   Status is `draft` until publication is confirmed by a human.
10. Commit to `main` with message `draft: YYYY-MM-DD <topic>` and push.
11. Publish the new draft to the Facebook Page as described in Publishing, then commit and push again.

## Publishing (Facebook Page only)
- Only `scripts/publish_facebook.py` publishes, and only to the Facebook Page (Graph API).
- Standing approval: `config/publish_policy.json` has `facebook_auto_publish: true`, granted by Juan
  on 2026-12-08. After each new draft is committed, run
  `python3 scripts/publish_facebook.py --draft output/<folder> --publish` once, then commit and push
  the updated metadata.json.
- Never publish a draft twice. The script refuses if the draft is already published.
- Never change `config/publish_policy.json` yourself. Only Juan changes it.
- LinkedIn is never published automatically.
- Dry run: `python3 scripts/publish_facebook.py --draft output/<folder>`.

## Rules
- Dates use America/Lima.
- Never mark anything `published` without confirmation.
- If an integration fails, keep partial results and report the failure.
- Do not change past output folders except to fix a status the human confirmed.

## Image generation
`scripts/generate_image.py` renders a 1920x1080 (16:9) typographic card with Pillow: dark navy
gradient, category accent colour, headline, subtitle, hashtag chips and a node-graph motif
seeded by the title. It uses no network and no API keys; never add a third-party image API.
Exit codes: 0 ok, 1 render error, 2 Pillow missing (`pip install pillow`).
