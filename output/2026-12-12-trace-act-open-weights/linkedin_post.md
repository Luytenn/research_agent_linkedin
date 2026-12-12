A US bill would require ID checks to download some open-weight models. The word most engineers will trip on: "derived".

On December 9, Reps. Josh Gottheimer and John Moolenaar introduced the bipartisan TRACE Act (reported as H.R. 11301). It is a proposal, not law. Their release says it would make platforms like Hugging Face and GitHub register anyone who uploads or downloads powerful AI models, agents and hacking tools from China and other foreign adversaries.

Some summaries, including Bankless, say it also covers any model above a size threshold. The bill text published by the sponsor reads differently. A foundation model is covered only if it comes from a "foreign entity of concern", or is derived from one, AND it meets a total-parameter level set by Commerce, is designated by Commerce, or its uploader declares an offensive cyber or CBRN weapons use. A large US model with no such link is not covered.

The catch for builders: "derived" includes fine-tuning, distilling, merging and quantizing the weights, and the parameter count includes adapters. So a fine-tune or quantization of a covered base model could be covered too, even one made by a US team, when it is hosted on a platform that is US-based or serves US users.

What registration would look like, per the text:
- Downloaders: name, country, affiliation, verified email and phone, payment info if applicable. Command-line and API pulls count.
- Uploaders: government ID for individuals, formation documents and beneficial owners for organizations.
- Fines up to $50,000 per violation for platforms, $10,000 for users who knowingly lie. No open-source or academic carve-out in the text.

The threshold itself is not in the bill. Commerce would set it within a year of enactment and revisit it at least yearly, so how many models it reaches is still unknown.

Takeaway: nothing changes today, but record which base models your fine-tunes and quantizations descend from, and where CI pulls weights from. That lineage is what the bill keys on, and it is good supply-chain hygiene anyway.

Do you track the lineage of the open weights you ship?

#AI #OpenSource #AIPolicy #MachineLearning #SoftwareEngineering

Sources:
1. Office of Rep. Gottheimer, "Gottheimer, Moolenaar Introduce Bipartisan Legislation to Stop Cybercriminals from Using Open Source AI Hacking Tools" (Dec 9, 2026): https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools
2. TRACE Act bill text (sponsor PDF): https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf
3. Bankless via Yahoo News, "TRACE Act Would Put KYC on Open-Weight AI Downloads" (Dec 10, 2026): https://www.yahoo.com/news/politics/articles/trace-act-put-kyc-open-140724835.html
4. Latent Space AINews, "TRACE Act tracks Open Weights Downloads" (Dec 10, 2026): https://latent.space/p/ainews-template-substack-style-02ee96225573512b
