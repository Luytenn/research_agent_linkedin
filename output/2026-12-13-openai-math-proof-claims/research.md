# Research: OpenAI's unreviewed math preprints (abc, Extended Riemann Hypothesis, Schanuel)

Date: 2026-12-13 (America/Lima). Category: AI.

## Why this topic
New development (Dec 12): OpenAI added 12 manuscripts to its public openai/math repository claiming proofs of the abc conjecture, the Extended Riemann Hypothesis (ERH) for Dedekind zeta functions of every number field, and Schanuel's conjecture, with Lean formalizations that an independent mathematician checked the same day. Not covered in memory/topics.md in the last 30 days (no math-proof topic). Engineering angle: machine checks verify a proof against a formal statement, not that the statement matches the intended claim, the same gap as AI-written code passing tests.

## Facts (with source)
- Dec 12, 2026: OpenAI added 12 manuscripts to openai/math [3][4][5]. Paper folders are dated Dec 11 [1][5].
- ERH paper 145 pages, abc paper 82 pages, Schanuel paper 21 pages [4][5].
- Credited to "OpenAI"; produced with an unnamed/unreleased internal OpenAI model [1][5]. README: "The vast majority of results were obtained with the same procedure using an unreleased internal OpenAI model" [1].
- README: manuscripts are "best understood as a form of raw research data, rather than polished academic papers"; "~42% top-line results formalized"; "Some of the unformalized results could have issues" [1]; same quotes in [3][4].
- Lean: headline results have Lean formalizations; Riemann results use only Lean's three standard axioms [2][4].
- Sutherland (MIT), ERH page generated 20:00 UTC Dec 12: all checks pass; leanchecker and lean4lean accepted all 2,008 modules; theorems depend only on propext, Classical.choice, Quot.sound [2].
- Sutherland, abc page generated 21:39 UTC Dec 12: ClassicalABC, EffectiveABC, SharpHigherABC pass every check; MinimalFourTermException fails lake comparator and standalone Comparator due to a mismatch in an auxiliary instance's proof term; the author says this "cannot change what the theorems say" [2].
- Both pages: "whether they say what the papers claim is a separate question, not settled by these checks." [2]
- No independent mathematician had publicly reviewed the manuscripts at time of reporting [3][4][5].
- OpenAI withdrew three Hodge conjecture manuscripts in October after a sign error [4]; MadRobot: three papers withdrawn within a day in October [5].
- Context: Anthropic mathematician Levent Alpöge announced Claude-aided results on overlapping problems on Dec 7 [3][4]; OpenAI's paper makes "no claims of priority" [4]. (Not used in the post.)

## Opinions (not used as fact)
- LDS: "A posted proof is not an accepted proof." OfficeChai: would be one of the biggest days in number theory if parts hold up. Pasten and Loeffler reactions (via Scientific American, quoted by MadRobot). Scientific American itself could not be fetched (robots).

## Dropped
- Manuscript totals (748 in 379 families per LDS vs 721/373 in an older README copy): inconsistent snapshot, not needed.
- Clay Mathematics Institute "monitoring" (single secondary source).
- Matrix multiplication exponent 9/4 and VP != VNP claims (not checked against primary).
