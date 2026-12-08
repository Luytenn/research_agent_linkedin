---
name: linkedin-research
description: Daily research-to-LinkedIn-draft workflow for AI and Android topics. Use for the scheduled daily run.
---

# Daily LinkedIn research run

## metadata.json schema
```json
{
  "date": "YYYY-MM-DD",
  "topic": "string",
  "category": "AI | AI Agents | Claude | Android | Kotlin/Compose | Automation",
  "sources": [{"title": "", "url": "", "publisher": "", "published": "YYYY-MM-DD"}],
  "image": {"status": "generated | failed | skipped", "provider": "local/pillow", "title": "", "subtitle": "", "error": ""},
  "review": {"factual_accuracy": "pass|fail", "originality": "pass|fail", "writing": "pass|fail",
             "relevance": "pass|fail", "image_quality": "pass|fail|n/a", "sources": "pass|fail"},
  "status": "draft",
  "published": false
}
```

## Post template (linkedin_post.md)
- Line 1: hook (a concrete fact or tension, no clickbait).
- 3 to 6 short paragraphs: what happened, why it matters, a practical takeaway for engineers.
- Optional 3-bullet list of takeaways.
- Question to invite discussion.
- Hashtags (3 to 6).
- `Sources:` numbered list with titles and URLs.

## Memory formats
- `memory/topics.md`: table `| Date | Topic | Category | Status |`, newest first.
- `memory/research-history.md`: per run, `## YYYY-MM-DD: <topic>` with sources and key findings.
- `memory/publishing-history.md`: table `| Date | Topic | Status | Published URL | Approved by |`.

## Final report
Selected topic, research summary, sources, post, image location (or failure), review results,
memory updates, execution status.
