In a shared Slack channel, an AI agent's access belongs to the channel, not to whoever tagged it.

Claude Tag went GA in Slack on December 8 for Team and Enterprise plans. You tag @Claude in a thread, it works in a sandbox and reports back there. Anthropic says 20,000+ organizations use it weekly.

The part worth reading before rollout is the identity model. In channels, Claude acts under its own service accounts: the Claude app in Slack, the Claude GitHub App for code, and a service account for every other connected tool. The docs are explicit about the consequence: anyone in a channel where a connector applies can ask Claude to act with that credential. Whatever the connected account can read or write, every member of that channel can now reach. (Your personal connectors are separate and need your approval.)

That makes the scope of each connector the real permission boundary. Four details from the docs deserve a look:

• By default, anyone in the paired Slack workspace can tag Claude, with or without a Claude account, until an Owner restricts it.
• The first credential you add for a service on the Connectors tab applies to all of Slack as soon as you save it.
• Access on a public channel reaches anyone who joins it.
• Isolating a credential does not isolate knowledge: workspace notes saved from public channels are read by sessions in every channel of that workspace, and Claude can search public channels by keyword.

The engineering underneath is solid: credentials are injected at a proxy, so the model and sandbox are not given the key, and outbound traffic is default-deny beyond an allowlist. But a well-protected credential with a broad scope is still a broad grant.

What I would do before inviting it into #incidents or #payments:

• Connect a dedicated service identity per tool, never a personal login.
• Add sensitive credentials from the channel page or a single-channel bundle, and keep that channel private.
• Restrict who can tag Claude, and check each channel's access table before sharing it via Slack Connect.

The adoption figure is vendor-reported. The access model is documented, and your security review should start there.

How are you scoping agent credentials in shared channels today?

#AIAgents #Claude #Slack #AppSec #PlatformEngineering

Sources:
1. Claude Tag is now generally available in Slack (Claude blog, Dec 8): https://claude.com/blog/claude-tag-generally-available-in-slack
2. Claude Tag in Slack is now generally available (Claude changelog, Dec 8): https://claude.com/changelog/claude-tag-in-slack-is-generally-available
3. Security and data handling (Claude Tag docs): https://claude.com/docs/claude-tag/concepts/security-and-data
4. How agent identity works (Claude Tag docs): https://claude.com/docs/claude-tag/concepts/agent-identity
5. Anthropic takes Claude Tag out of beta with new Slack controls (Unite.AI, Dec 8): https://www.unite.ai/anthropic-takes-claude-tag-out-of-beta-with-new-slack-controls/
