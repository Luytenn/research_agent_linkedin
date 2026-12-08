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
6. Image: run `python3 scripts/generate_image.py --prompt "<prompt>" --out output/<date>/generated_image.png`.
   If it exits non-zero, record the failure in review.md and metadata.json. Never fake an image.
7. Review: accuracy, originality, writing quality, relevance, image quality, source validity.
8. Save to `output/YYYY-MM-DD/`: research.md, sources.md, linkedin_post.md,
   generated_image.png (if generated), review.md, metadata.json.
9. Update memory: `memory/topics.md`, `memory/research-history.md`, `memory/publishing-history.md`.
   Status is `draft` until publication is confirmed by a human.
10. Commit to `main` with message `draft: YYYY-MM-DD <topic>` and push.

## Rules
- Dates use America/Lima.
- Never mark anything `published` without confirmation.
- If an integration fails, keep partial results and report the failure.
- Do not change past output folders except to fix a status the human confirmed.

## Image generation
`scripts/generate_image.py` uses `OPENAI_API_KEY` (gpt-image-1) or `GEMINI_API_KEY`
(Imagen) from the environment, whichever is set. With neither set it exits with code 2.
