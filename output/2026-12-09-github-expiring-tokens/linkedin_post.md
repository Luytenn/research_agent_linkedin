From January 5, 2027, a new GitHub App or OAuth app can no longer issue a user token that never expires.

GitHub announced the change on December 4. Expiring user access tokens were already the default for new apps, but developers could opt out at registration. That opt-out goes away for apps registered on or after January 5, on GitHub.com and GHE.com. Existing apps and tokens already issued are not affected.

GitHub's reasoning is one sentence: a non-expiring token stays valid until it is revoked, so a leaked token can be used indefinitely.

That risk is not theoretical. In late November, BleepingComputer reported CloudSEK's findings on a ten-day campaign that stole more than 50,000 credentials from at least 19,000 hosts at 400 organizations. The haul included GitHub access tokens and Claude Code OAuth tokens, and the attacker used AI tooling to validate and rank what it stole.

What the new default looks like in practice:
- The user access token (ghu_) lasts eight hours.
- The refresh token (ghr_) lasts six months and is single-use: refreshing returns a new pair and invalidates the old one.
- The refresh call is a POST to github.com/login/oauth/access_token with grant_type=refresh_token. client_secret is required, except for tokens from the device flow.

If you are building an integration, a CLI, or an agent tool on GitHub:
- Make sure your app or auth SDK handles the refresh flow before you register a new app.
- Persist the rotated refresh token atomically. Two workers refreshing with the same token is a classic way to log users out.
- Treat token expiry as a normal state, not an error path.

For existing OAuth apps, the docs describe two routes: opt in per sign-in with the offline_access scope, or require expiring tokens for the whole app. Neither expires tokens you have already issued, so users need to sign in again to switch.

Short-lived credentials will not stop an intrusion, but they shrink how long a stolen token stays useful. With agents holding more of our credentials, that window matters.

Does your GitHub integration already handle refresh tokens, or is a long-lived token still doing the work?

#GitHub #AppSecurity #OAuth #DevOps #AIAgents

Sources:
1. GitHub Changelog, "New GitHub Apps and OAuth apps require expiring user tokens" (2026-12-04): https://github.blog/changelog/2026-12-04-require-expiring-user-tokens-for-new-github-apps-and-oauth-apps-ga-ga/
2. GitHub Docs, "Refreshing user access tokens": https://docs.github.com/apps/creating-github-apps/authenticating-with-a-github-app/refreshing-user-access-tokens
3. GitHub Docs, "Authorizing OAuth apps: Expiring access tokens": https://docs.github.com/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps#expiring-access-tokens
4. BleepingComputer, "AI-powered React2Keys campaign steals secrets from 400 organizations" (2026-11-30): https://www.bleepingcomputer.com/news/security/ai-powered-react2keys-campaign-steals-secrets-from-400-organizations/
