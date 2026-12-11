# Research: Claude Microsoft 365 connector write tools turning on by default

Date (America/Lima): 2026-12-10

## Why this topic
Not covered in the last 30 days (memory/topics.md has Claude Tag, WAG, auto mode for skill hooks, but nothing on the Microsoft 365 connector). Changelog entry dated 2026-12-09 changes a default for existing Team and Enterprise tenants, so it is time-sensitive for admins.

## Facts (primary sources)
- Changelog (2026-12-09): starting Dec 9, off-by-default Microsoft 365 write tools gradually turn on with "Always ask" for eligible Team and Enterprise organizations that first added the connector before Nov 9. Saved settings kept; blocked tools/connector stay Blocked. With Always allow, Claude may use a tool without asking anyone, including in Automatically approve mode and in some scheduled tasks. Saving in Connectors takes effect immediately; members' earlier Always allow choices can take effect.
- Set-up article: write tools = Outlook (send, forward, send draft, automatic replies), Calendar (create/change/delete/respond), Teams (chat message, channel post/reply, new chat), Files (OneDrive/SharePoint create/update). Settings Always allow / Always ask / Blocked. Until the change, users can't choose Always allow for 11 tools, so they confirm each use in chat and Cowork; on or after Dec 9 the limit is removed. Removing and re-adding the connector does not remove the limit. Cowork "Allow 'Always allow' for connector tools" is off by default. HIPAA-enabled orgs excluded. Delegated permissions; write scopes include Mail.Send, Mail.ReadWrite, Calendars.ReadWrite, Files.ReadWrite.All, MailboxSettings.ReadWrite, ChatMessage.Send, ChannelMessage.Send, Chat.Create. Scheduled cloud tasks on Always ask may wait for approval or finish without tools.
- Security guide: in Automatically approve mode actions can run without asking unless an automated check flags them as risky; "The check can miss risky actions." Emails carry an agent-initiated attribution header; file writes, calendar writes and Teams messages aren't currently tagged. Graph calls logged in the Microsoft 365 audit log. Entra Global Administrator one-time consent; re-running admin consent adds back every permission requested. Per-user limits on writes, sends and recipients (numbers not disclosed).

## Opinion / analysis (secondary)
- WindowsForum (2026-12-09): approval-by-default is reasonable; the weak point is the default itself and saved settings reactivating old choices; Always ask can stall scheduled tasks, Always allow can act with nobody watching. Recommends Always ask for most, Blocked for must-stay-off, Always allow only for tested workflows.
- Prompt Insights (2026-11-19, pre-change preview): same facts, highlights labelling gap. Used for context only.

## Not used
- Help Center pages show only relative update dates ("Updated yesterday/today"); no absolute date recorded.
