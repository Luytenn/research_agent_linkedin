Since 19.2, GitLab ships a hidden block of instructions for AI agents on every work item page. The release notes never mentioned it.

A self-hosting developer found it on December 10, after their own coding agent flagged "hidden instructions" in an internal issue. They assumed an attacker. It was GitLab itself.

What the block does, per the researcher's write-up and GitLab's own merge request (!240378, GitLab 19.2):
- It sits in the page HTML, visually hidden, so people browsing the issue never see it.
- It tells agents to READ the project's README.md and AGENTS.md and FOLLOW their guidance before making changes.
- It lists the glab CLI as "required tooling", linking a raw README on gitlab.com pinned to ref=HEAD, so the target can change without any change to your instance.
- The researcher found no admin setting or Duo check to turn it off.

GitLab's rationale is reasonable: agents that fetch an issue URL get project context without cloning the repo. Its own eval reports a simple-prompt score rising from 12% to 72% on one repository. GitLab has reportedly opened a merge request to revise the wording and the link; that is not an opt-out.

This is not malware. But it is the same mechanism as indirect prompt injection: imperative text, invisible to people, aimed at whatever agent reads the page. The difference is only who wrote it.

What I take from it as an engineer:
- Your agent's context includes every page it fetches. Text a vendor, a teammate or an attacker can place there is an instruction channel.
- Visible, reviewed instructions beat hidden ones. AGENTS.md in the repo goes through code review; a hidden div does not.
- Unpinned external references in agent context are a supply chain link. Pin them, or do not follow them.
- Configure agents to treat fetched content as data, and to ask before installing tools a page recommends.
- On self-managed GitLab, check a work item's page source. The researcher shared an nginx sub_filter workaround tested on CE 19.2.9.

Should platforms be allowed to address your agents directly, if you cannot see or switch off what they say?

#AIAgents #PromptInjection #GitLab #DevSecOps #SoftwareEngineering

Sources:
1. GitLab Pushes a Prompt Injection to Every Instance (DeraPage's Blog, Dec 10, 2026): https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/
2. Embed AI Context in Issue/Work Item HTML, MR !240378 (GitLab): https://gitlab.com/gitlab-org/gitlab/-/merge_requests/240378
3. Embed AI agent context in GitLab HTML responses, issue #601517 (GitLab): https://gitlab.com/gitlab-org/gitlab/-/work_items/601517
4. GitLab 19.2 embeds hidden AI-agent instructions in issue pages, critic says (Let's Data Science, Dec 10, 2026): https://letsdatascience.com/news/gitlab-192-embeds-hidden-ai-agent-instructions-in-issue-page-259d6180
5. GitLab's Hidden AI Block Is Real, Not a Hack (StartupHub.ai, Dec 11, 2026): https://www.startuphub.ai/cybersecurity/gitlab-s-hidden-ai-block-is-real-not-a-hack
