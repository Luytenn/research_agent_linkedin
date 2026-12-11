# Review: 2026-12-10 auto mode ignores skill hook approvals

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | pass | fact-checker agent: 14 claims, 0 unsupported/contradicted, 4 partial. Fixed: opening line narrowed to skill hooks (allowed-tools still pre-approves); "chose vs travels" framing now notes project settings hooks still approve and change covers personal skills; "package as plugin" -> plugin hooks/hooks.json. /hooks source labels verified in hooks.md ("The /hooks menu"). |
| Originality | pass | Own synthesis across changelog, hooks, permissions and skills docs; trust-boundary framing and checklist are not in the release note. |
| Writing | pass | Hook first line, short paragraphs, bullets + numbered steps, closing question, 5 hashtags, 2,752 characters (< 3,000). |
| Relevance | pass | Claude Code permission change released the same day; affects teams running auto mode or -p in CI. |
| Image quality | pass | 1920x1080 rendered locally; first two renders orphaned the last subtitle word, re-rendered with a shorter subtitle; text fits. |
| Sources | pass | 4 primary Anthropic docs + 1 Anthropic Engineering post, all fetched 2026-12-10. Single-vendor sourcing noted; no independent coverage found. |

Status: draft. Auto-publish to Facebook under config/publish_policy.json.
