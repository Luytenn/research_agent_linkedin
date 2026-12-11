On December 9, Claude's Microsoft 365 write tools began rolling out in organisations whose admins never configured them.

Anthropic's changelog says write tools that were off by default will gradually turn on, set to "Always ask", for eligible Team and Enterprise organisations that first added the connector before November 9. Tools an admin blocked stay blocked. The Help Center adds that HIPAA-enabled organisations are excluded.

A second change lands at the same time. For 11 Outlook, Calendar and Teams tools, members could not pick "Always allow", so every use needed a confirmation. That limit ends on or after December 9: members can choose "Always allow" wherever an admin allows it.

"Always ask" is a sensible default. The part worth an admin's hour is the other path. Per Anthropic's help pages:

- A tool set to "Always allow" can run without asking anyone, including in "Automatically approve" mode and in some scheduled tasks.
- Saving connector settings takes effect immediately, so unblocked tools turn on and members' earlier "Always allow" choices can start working.
- In Automatically approve mode, sends can run unless an automated check flags them as risky, and the docs say the check can miss risky actions.
- Emails Claude sends carry an agent-initiated header. Teams messages, calendar writes and file writes are not tagged yet.

The risky moment is rarely the new capability. It is an old "allow" meeting a capability nobody re-reviewed.

What I would do this week as a tenant admin:

1. Decide each write tool on purpose in Connectors: Blocked, Always ask, or Always allow only for tested workflows.
2. Keep Cowork's "Allow 'Always allow' for connector tools" off (the default) unless you need it.
3. Check scheduled tasks. On "Always ask" they may wait for approval or finish without the tool; on "Always allow" they act unattended.
4. Remember the Entra side: write scopes such as Mail.Send and ChatMessage.Send need admin consent, and re-running consent restores permissions you revoked.
5. Watch the Microsoft 365 audit log for Graph calls.

Approval prompts are a control. Defaults are a decision.

How are you deciding which agent actions get "Always allow" in your organisation?

#AIAgents #Claude #Microsoft365 #AIGovernance #Security

Sources:
1. Anthropic, "Microsoft 365 connector write tools turning on by default" (Dec 9, 2026): https://claude.com/changelog/microsoft-365-write-tools-turning-on
2. Claude Help Center, "Set up the Microsoft 365 connector": https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector
3. Claude Help Center, "Microsoft 365 connector security guide": https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide
4. WindowsForum, "Claude Microsoft 365 Connector Enables Write Tools by Default" (Dec 9, 2026): https://windowsforum.com/news/claude-microsoft-365-connector-enables-write-tools-by-default-admins-should-review-approval-settings.456141/
