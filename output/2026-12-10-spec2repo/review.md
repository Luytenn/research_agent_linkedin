# Review: 2026-12-10 Spec2Repo / SpecBench

- Factual accuracy: pass. Fact-checker agent: 16 claims supported, 2 partial (fixed: "the rest" -> "the average run"; HF date made "December 2026"), 0 contradicted, 0 unsupported. Six figures rest on the project page only (arXiv full text rate-limited); noted in research.md.
- Originality: pass. Own framing (self-tests share the implementation's reading of the spec) and own takeaways; quotes are short and attributed.
- Writing: pass. Hook first line, short paragraphs, list, question, 5 hashtags, references. 2,830 characters (< 3,000).
- Relevance: pass. AI agents and software engineering automation.
- Image quality: pass. 1920x1080 rendered locally (exit 0); opened and checked: headline, subtitle, chips and footer fit and read well.
- Sources: pass. Primary paper + project page, HF listing, Anthropic Engineering. Name discrepancy (SpecBench on arXiv vs Spec2Repo elsewhere) disclosed in the post.

## Facebook publish
Ran once with --publish at 2026-12-10 10:20 (Lima): exit 1, Graph API OAuthException 190/463, Page access token expired 2026-12-08 16:00 PST. Not retried. Status stays draft.
