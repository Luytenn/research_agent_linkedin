# Research: EY agentic AI survey, halting vs recovering (2026-12-12)

## Why this topic
Covered in the news Dec 11 (Fortune) after EY's Dec 3 release. Not covered in memory/topics.md. Related to the Dec 10 RSA revocation-speed post, but this angle is different: recovery (rollback) vs halting, and designing for reversibility. Android/Kotlin sources had nothing uncovered (Android Developers Blog latest posts Dec 7-10 all already drafted).

## Facts (from EY primary pages)
- EY + Oxford Economics, anonymous online survey, 1,754 senior leaders (1,606 C-suite, 148 senior government officials), all organizations already using agents; 25 countries, 17 sectors; revenue/budget >= US$250M (US$1B in larger markets); fieldwork 17 Jul - 19 Aug 2026. Self-reported, unweighted; group comparisons are associations, not cause.
- 41% let agents make or approve material business decisions.
- 99% at least one agent issue or near miss in 12 months requiring intervention; 53% one with potential impact (data exposure, privacy, IP). Severity not measured.
- 65% can immediately halt an agent or revoke access; 52% apply live monitoring to most or all agents.
- Agentic chain of control (monitor + detect + recover across most or all agents): 6%. Funnel: monitoring (live monitoring + audit logs) 26% (456), + detection 11% (194), + recovery 6% (105).
- Chain vs others: errors taking effect 23% vs 38%; time/cost savings as top outcome 64% vs 39%; incorrect actions stopped before effect 77% vs 62%.
- Chain is a research construct, not an audit/assurance framework or effectiveness assessment.
- Reversibility: some actions (sent message, executed payment) cannot be reversed. Where reversible, test the rollback; where not, define when human approval is required before execution, test containment, notification and remediation.

## Opinions / commentary
- Fortune quotes Gartner (Verma: board pressure drives fast deployment), Blackstraw (Arya: slow drift, poor data, excess access, no owner), CMU/OpenHands (Neubig: accidental data exfiltration top worry).
- DEV Community (Vectle, vendor account): near-miss counts are a logging decision; log interventions as structured events.
- Post's engineering recommendations (reversibility classification, staged/idempotent writes, intervention logs, rollback drills) are the author's own.

## Contradictions / cautions
- Press release lists "19% sign and execute contracts"; Insights body gives "22% submit regulatory filings" alongside 21% financial transactions. Not used in the post.
- Insights also mentions a separate "26% cannot produce an audit log"; different from the 26% monitoring stage. Not used.
- EY Insights metadata shows an earlier first-publish date (2026-04-13) than the displayed 03 Dec 2026; treated as Dec 3.
- Whether EY names it "Trust in Agentic AI" / "first" was not confirmed by the fact-checker; removed from the post.
