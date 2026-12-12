# Review

## Fact-check (fact-checker procedure, claims checked against the AMD primary source with verbatim quotes)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Published Dec 11 | AMD blog byline, Phoronix | supported | Blog footer says (c) 2025, byline 2026 |
| Uses Claude Code or Codex | AMD | supported | Models not named |
| 587 screened, 179 adopted | AMD | supported | |
| 127 ports pass own tests; 105 on both widths and Windows | AMD (verbatim) | supported | |
| 119 PRs opened, 38 merged or landed | AMD (verbatim), Phoronix | supported | Snapshot Nov 30 |
| Five roles; validator records against exact commit | AMD | supported | |
| "A compile is not evidence." | AMD (verbatim) | supported | |
| Agent can't adopt; person approves every PR | AMD (verbatim) | supported | |
| At most one PR per project; opt-out by comment/issue | AMD (verbatim) | supported | |
| 6,257 builds, 1,992 failed, ~16 per finished port | AMD (verbatim) | supported | |
| ~111M tokens; median ~710K per port | AMD | supported | Lower bounds per AMD |
| Warp size 32 assumption; CDNA 1-4 run 64 | AMD (verbatim) | supported | RDNA/CDNA 5 run 32 |
| wave32 pass doesn't prove wave64 | AMD | supported | |
| Skill 330+ entries, 93 runtime fault patterns, loadable | AMD | supported | |
| >=70 latent bugs, 8 LLVM bugs | AMD (verbatim) | supported | |
| Figures are vendor-reported | AI.info, Phoronix | supported | |
No unsupported claims. Fix applied: "a person opens the PR" changed to "a person approves every PR" (post and image) to match the source wording.

## Checklist
- Accuracy: pass. All numbers trace to the AMD post; vendor-only caveat stated.
- Originality: pass. Own framing (accepted vs generated changes, migration template); no copied paragraphs beyond short attributed quotes.
- Writing: pass. Hook first line, short paragraphs, 3 takeaways, question, 6 hashtags, 2,928 characters.
- Relevance: pass. Engineering automation with AI agents; tied to Android migrations.
- Image: pass. 1920x1080 rendered locally; headline and subtitle fit; the fifth tag chip didn't fit, so 4 tags were used.
- Sources: pass. Primary vendor post + 2 secondary outlets, all dated Dec 11, 2026.
