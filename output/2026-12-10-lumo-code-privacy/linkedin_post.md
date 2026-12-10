"Encrypted on your device" does not mean the model can't read your code.

Proton released Lumo Code on December 10: an open-source coding agent for macOS, Windows and Linux, plus an OpenAI-compatible Lumo API. It is pitched on privacy, and its feature list doubles as a checklist for any coding agent. It also shows where each promise stops.

What each feature actually protects:

1. Request encryption. Lumo Code encrypts requests on your machine before they reach Proton's inference servers in Switzerland and the EU. Proton's security write-up for Lumo is clear that the inference server holds the private key and decrypts the prompt to run the model. So this protects transit and Proton's internal path, not the model's view. What remains is a no-logs promise you are trusting.

2. Privacy mode. Before a request leaves your computer, it swaps emails, phone numbers, card numbers, API keys and terms you specify for placeholders, then restores them in the reply. An optional on-device model can also catch names and places. This is the control that still helps when you point Lumo Code at Anthropic or OpenAI models, whose own data policies then apply. It only covers what it can recognise.

3. Folder boundary. The agent can only read and write inside the project folder you started it in. Plan mode is read-only, and permission rules can block actions such as pushing code.

4. Signed activity record. Every session keeps a signed log, and "lumo verify" checks that the record was not altered and that files still match what the agent left. Agent audit trails are usually plain logs, so tamper evidence is the part I would like to see everywhere.

5. Hunting. It watches error trackers, failed CI runs and tickets. With fixes enabled, it prepares a patch in a separate checkout, runs your tests and opens a draft GitLab merge request. It never merges by itself.

Caveats: Proton's launch post has no coding benchmarks and does not name the licence. The privacy claims are Proton's own, and outside coverage notes that trusting them depends on independent review of the code.

Takeaways for any agent you evaluate:
- Ask where prompts are decrypted, not only whether they are encrypted
- Redact secrets on the client, whatever the provider
- Prefer tamper-evident session logs over plain ones
- Let autonomous fixers open drafts, and keep merging human

Which of these does your current coding agent give you?

#AIAgents #CodingAgents #Privacy #DevSecOps #SoftwareEngineering

Sources:
1. Proton blog, Lumo Code and Lumo API launch (Dec 10, 2026): https://proton.me/blog/lumo-code-api
2. Proton blog, Lumo security model (Dec 5, 2026): https://proton.me/zh/blog/lumo-security-model
3. CyberInsider (Dec 10, 2026): https://cyberinsider.com/proton-lumo-code-private-ai-coding-agent
4. Emergent (Dec 10, 2026): https://emergent.sh/news/proton-lumo-code-private-open-source-terminal
