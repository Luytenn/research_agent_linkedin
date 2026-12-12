Two House proposals on open-weight AI drew loud reactions this week. The text is narrower than many posts about it, and it still touches how your team pulls models.

The TRACE Act (Reps. Gottheimer and Moolenaar, introduced Dec 9) is a know-your-customer rule for platforms like Hugging Face and GitHub. It covers a "covered model": a foundation model, agent or tool developed or provided by a "foreign entity of concern", or derived from one, (Semafor names China, Iran and North Korea). A foundation model must also cross a Commerce parameter threshold, be designated by Commerce, or be declared for offensive cyber or CBRN use.

Before a download of a covered model, the platform would collect name, country, affiliation, and a verified email and phone. Individual uploaders would show a government ID. Platforms face fines up to $50,000 per violation. The $10,000 user fine applies to knowingly giving false information, not to downloading. Commerce gets a year after enactment to write the rules.

The SAFE AI Act (Reps. Jacobs, Maloy and Beyer) is a discussion draft released Dec 2, not an introduced bill. It targets frontier models (10^26 operations) and developers that have spent $100M+ on training. On weights, it says any release restriction must rest on the model's capabilities, and each developer's framework must set thresholds past which it will not release weights. A "$10M a day" penalty is circulating online. I could not confirm it: the penalty sections were not readable in the public PDF.

What I would do as an engineering lead:

- Inventory the open models in your builds, evals and CI, with their base-model lineage. "Derived from" is the word that could pull a fine-tune into scope.
- Pin model versions and record where each came from, like any dependency.
- Watch the Commerce thresholds if TRACE moves. They decide whether this touches your stack.

TRACE was only introduced Dec 9, and SAFE AI is not yet introduced. This is the moment to comment, not to panic.

Does your team track model provenance today, or would this be a scramble?

#AI #OpenSource #AIPolicy #MachineLearning #SoftwareEngineering

Sources:
1. Rep. Gottheimer, TRACE Act release and bill text, Dec 9, 2026: https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools
2. Semafor (via Yahoo News), Dec 9, 2026: https://www.yahoo.com/news/politics/articles/bipartisan-duo-wants-trace-ai-095343541.html
3. Rep. Jacobs, SAFE AI Act discussion draft release, Dec 2, 2026: https://sarajacobs.house.gov/news/press-releases/reps-sara-jacobs-celeste-maloy-don-beyer-release-discussion-draft-text-of-bold-bipartisan-ai-safety-legislation
4. SAFE AI Act draft text: https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf
5. Nextgov/FCW, Dec 4, 2026: https://www.nextgov.com/artificial-intelligence/2026/12/bipartisan-house-proposal-looks-create-frontier-ai-safety-requirements/417586/
