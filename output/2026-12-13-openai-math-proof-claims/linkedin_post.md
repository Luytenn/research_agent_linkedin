The computer checks passed on OpenAI's claimed proofs of the abc conjecture and an extended Riemann Hypothesis. That still does not mean they are proved.

On December 12, OpenAI added 12 manuscripts to its public openai/math repository on GitHub. They include a 145-page paper claiming the Extended Riemann Hypothesis for every number field, an 82-page abc conjecture paper and a 21-page Schanuel's conjecture paper, all credited to "OpenAI" and produced with an unnamed internal model.

The headline results come with Lean formalizations. MIT mathematician Andrew Sutherland ran them through several independent proof checkers the same day. The Riemann files passed every check. The main abc results passed; one smaller theorem failed a strict comparison, which he attributes to a technical difference, not a different statement.

Here is the line that matters, from his own report: "whether they say what the papers claim is a separate question, not settled by these checks."

A checker confirms the proof matches the formal statement. It cannot tell you that statement is the conjecture mathematicians care about. That takes people, and no independent mathematician has publicly reviewed the papers yet.

OpenAI's own wording is careful. The repository calls the manuscripts "raw research data, rather than polished academic papers," says about 42% of top-line results are formalized, and warns that some unformalized results "could have issues." In October it withdrew three Hodge conjecture manuscripts after a sign error.

If you ship AI-written code, you already live with this gap. A green test suite proves the code matches the tests. It does not prove the tests describe what you meant.

What I take from it:
- Review the spec, not just the result. The test, type or contract an agent's output is checked against deserves the closest human read.
- Know what each check covers. "All checks pass" means nothing until you know what was checked.
- Keep the label honest. A machine-checked claim beats an unchecked one, and is still weaker than a reviewed one.

Where in your pipeline does a person read the spec that the AI's output is checked against?

#ArtificialIntelligence #AIAgents #FormalVerification #SoftwareEngineering #Mathematics

Sources:
1. OpenAI, openai/math repository (Dec 12, 2026): https://github.com/openai/math
2. Andrew Sutherland (MIT), ERH and abc check reports (Dec 12, 2026): https://math.mit.edu/~drew/erh and https://math.mit.edu/~drew/abc
3. Let's Data Science (Dec 12, 2026): https://letsdatascience.com/news/openai-posts-unreviewed-manuscript-claiming-proof-of-abc-con-d93fa8be
4. OfficeChai (Dec 12, 2026): https://officechai.com/ai/openai-releases-its-own-proofs-of-the-riemann-hypothesis-and-abc-conjecture-days-after-claude-assisted-claims/
5. MadRobot (Dec 13, 2026): https://madrobot.blog/2026/12/13/openai-abc-schanuel-riemann-proofs-lean/
