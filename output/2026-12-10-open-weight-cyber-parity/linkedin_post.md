An open-weight model now performs comparably to Claude Mythos 5 on the UK AI Security Institute's attack simulations. Mythos 5 dates from June; Kimi K3.1 Pro's weights went public in November.

On December 8, AISI published results for Moonshot AI's Kimi K3.1 Pro on three new cyber ranges, simulated networks with basic security controls and real-time antivirus in the easiest one.

The numbers are small and worth reading as such:
- Doing Life (23-step attack path, start inside the network): Kimi finished end to end in 3 of 10 attempts, Mythos 5 in 2 of 10.
- Doing Life Advanced (start outside, through an exposed web app): Kimi solved it once in 10; Mythos 5's best run reached step 21 of 23.
- Zero Energy (no planted path): 0 of 12 for both. GPT-6 Astra and GPT-6.2 Astra solved it in every completed run in a separate AISI test.

Two details matter more than the scores. Kimi refused none of the tasks, used as released through the API, with no jailbreak. Mythos 5 was tested with system-level safeguards disabled, so this is raw capability against raw capability. Once weights are public, safeguards are whatever the operator chooses.

AISI is careful about limits: no active defenders, no penalty for tripping alerts, planted attack paths in two ranges, all on-premises, no expert elicitation, and 10 to 12 attempts can't rule out modest differences. "Comparable" means within run-to-run variation, not identical.

The practical reading for engineering teams: plan as if June's frontier cyber capability is available to anyone with GPUs. The NCSC's December 1 guidance expects Astra-level cyber capability in open models during 2027. Its list is unglamorous:
- Inventory what is internet-facing, remove exposure that isn't needed, and patch within hours, not days.
- Replace or take offline exposed legacy systems you can't patch or monitor.
- Passkeys where you can, MFA where you can't, protected admin accounts, tested backups, rehearsed incident response.

None of this is new advice. What changed is the cost of an attacker who ignores it.

If your threat model still assumes attackers need a frontier API account, when did you last revisit it?

#AI #Cybersecurity #AIAgents #OpenWeights #SecurityEngineering

Sources:
1. AISI, "Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges" (Dec 8, 2026): https://aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges
2. NCSC, "A major step change in AI's offensive cyber capability demands a response" (Dec 1, 2026): https://ncsc.gov.uk/blogs/major-step-change-in-ais-offensive-cyber-capability-demands-response
3. The Register (Dec 10, 2026): https://www.theregister.com/ai-and-ml/2026/12/10/open-weight-models-have-caught-up-with-anthropic-mythos-which-was-supposed-to-be-the-end-of-cybersecurity/5315745
4. The Next Web (Dec 9, 2026): https://thenextweb.com/news/kimi-k3-1-pro-aisi-claude-mythos-5-cyber-ranges
