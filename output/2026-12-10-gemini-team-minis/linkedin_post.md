Google just gave team AI agents their own work email address. That inbox is now part of your attack surface.

On December 9, Google began a phased global rollout of its Gemini agent to organizations of every size, and added "minis": smaller coworker agents for recurring work. Minis are in preview.

The interesting part is identity. Personal minis act for one person, reach only what that person grants and talk only to that person. Team minis get their own Google Workspace account, a verified corporate identity and a dedicated address like name@agents.yourcompany.com. They start with zero default access to private emails, chats or files, and see only the folders, threads and Chat spaces people share with them.

Google lists the guardrails: a visible agent badge, a designated human owner, a live agent registry, least-privilege access, human approval before sensitive actions, Model Armor screening inputs and outputs for prompt injection, and tool calls logged against the agent's identity.

That is the right shape. Agents as accountable identities, not shared user sessions. But two questions stay open, as Tech Times pointed out: Google's launch posts don't say whether a team mini's address accepts mail from outside the company, or whether forwarded mail gets the same screening. And indirect prompt injection still has no known complete fix.

My read: "zero default access" protects what the agent can see on day one. After that, every share is a grant, and every shared thread is input someone else may have written.

Before you enable team minis:
- Onboard each one like a service account: named owner, documented scope, review date.
- Decide who may email it, and test what happens when an outsider does.
- Treat "share this folder with the mini" as a permission change, and log it like one.

Who in your org would own an agent's inbox: IT, security, or the team that created it?

#AIAgents #AISecurity #PromptInjection #IdentityManagement #GoogleWorkspace

Sources:
1. Google Cloud Blog, Thomas Kurian, Scaling the Gemini agent for every business (2026-12-09): https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent
2. Google (The Keyword), Sundar Pichai, Bringing the Gemini agent to businesses everywhere (2026-12-09): https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/
3. Tech Times, Gemini agent rollout gives AI team minis work email; Google's posts don't say who can email them (2026-12-10): https://www.techtimes.com/articles/332442/20261210/gemini-agent-rollout-gives-ai-team-minis-work-email-googles-posts-dont-say-who-can-email-them.htm
4. The Next Web, Google adds 'minis' to its Gemini agent (2026-12-09): https://thenextweb.com/news/google-gemini-agent-minis-workspace-ai-coworkers
