Cloudflare rebuilt its AI security-audit skill after a model claimed it had "successfully executed" an exploit that never ran, and a second model agreed.

On December 9, Cloudflare open-sourced version 2 of security-audit-skill, the skill that turns a coding agent (Claude Code, Codex, OpenCode or Pi) into a security auditor. Version 1, released in June, let the model run the whole audit. Some runs covered every attack class and some did not, and you could not tell which from the outside. Cloudflare's conclusion: a prompt can ask for behavior, but it cannot enforce it.

So v2 moves the workflow into code. Node.js scripts plan, split, merge and report. Models only review and check. The codebase is cut into small units, and each gets a read-only reviewer that sees only the bug classes relevant to its code, with one pass over what the code does and one over checks that should exist but do not. A separate checker then re-traces every finding to the source and may answer "unclear" instead of guessing. Cloudflare calls the result "kind of a harness pretending to be a skill."

Cloudflare's own numbers: in a blind test on 10 previously fixed bugs in 10 internal repos, one run found 7, the critical part of an eighth, and missed 2 in third-party code it did not read, for about $190 in total. Two runs agreed on nearly 90% of the known bugs they found. A full audit of a typical service costs roughly $15 to $100 in model spend, and incremental audits about a fifth of that.

The README is just as candid about limits. Findings are leads from reading source, not proof, and the default audit runs no code. In the authors' measurements, about half of the medium and low findings were noise or overstated, and one run surfaces about half of what repeated runs find together.

What I take from it for any agent workflow:
- Put the steps that must happen in code, and leave judgment to the model.
- Give verification to a separate checker that is allowed to say "unclear".
- Treat agent findings as leads. Run critical code twice and confirm before you act.

Where do you draw the line between what your agent decides and what your harness enforces?

#AIAgents #AppSec #ClaudeCode #SoftwareEngineering #DevSecOps

Sources:
1. Open-sourcing the new security-audit skill, Cloudflare Blog (Dec 9, 2026): https://blog.cloudflare.com/new-security-audit-skill/
2. cloudflare/security-audit-skill README, GitHub: https://github.com/cloudflare/security-audit-skill
3. Cloudflare Open-Sources Rebuilt Security-Audit Skill for AI Coding Agents, Let's Data Science (Dec 9, 2026): https://letsdatascience.com/news/cloudflare-open-sources-rebuilt-security-audit-skill-for-ai-a3cae17f
4. How to audit your code with Cloudflare's security-audit skill, Flavio Copes (Dec 10, 2026): https://flaviocopes.com/cloudflare-security-audit-skill/
