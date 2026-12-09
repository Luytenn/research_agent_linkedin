# Research: GitHub requires expiring user tokens for new GitHub Apps and OAuth apps (2026-12-09)

## Why this topic
Automation category last covered 2026-12-09 with GitHub Actions `pull_request_target` (a different change: workflow event policy). No post in the last 30 days covered GitHub app/OAuth token lifetimes. The changelog entry is dated 2026-12-04 and takes effect 2027-01-05, so it is timely and actionable for anyone building GitHub integrations or agent tooling.

## Facts (from primary sources)
- Changelog 2026-12-04: "Starting January 5, 2027, newly registered GitHub Apps and OAuth apps support only expiring user access tokens." Applies to GitHub.com and GHE.com. [1]
- Expiring tokens were already the default for new apps; developers could opt out at registration. That opt-out is removed for new apps. [1]
- Existing apps and tokens issued before the date are not affected. [1]
- Rationale: "A non-expiring token stays valid until it's revoked, so a leaked token can be used indefinitely." [1]
- Advice: make sure the app or auth SDK supports the refresh token flow before registering. [1]
- GitHub App user access token expires after eight hours (`expires_in` 28800); refresh token after six months (`refresh_token_expires_in` 15897600). [2]
- Prefixes: access token `ghu_`, refresh token `ghr_`. [2]
- Refresh: POST https://github.com/login/oauth/access_token with client_id, client_secret (not required for device-flow tokens), grant_type=refresh_token, refresh_token. [2]
- Rotation: "Once you use a refresh token, that refresh token and the old user access token will no longer work." [2]
- OAuth apps: access token eight hours, refresh token six months without use; web and device flows both support expiring tokens; opt in per sign-in with `offline_access` scope; or require expiring tokens for the app globally; existing tokens stay long-lived, users must sign in again to switch. [3]
- BleepingComputer (2026-11-30), on CloudSEK findings: ten-day campaign Nov 9 to 19, more than 50,000 credentials from at least 19,000 hosts at 400 organizations; stolen items included GitHub access tokens and Claude Code OAuth tokens; attacker used AI tooling to validate and rank stolen secrets. [4]

## Opinions / interpretation
- Post's engineering advice (persist rotated refresh tokens atomically, avoid concurrent refresh races, treat expiry as normal) is our editorial guidance derived from the documented single-use rotation in [2], labeled as practical takeaways.
- Linking the React2Keys campaign is context for why token lifetime matters. The article does not say the stolen GitHub tokens were GitHub App or OAuth user tokens, so the post does not claim the change would have stopped that campaign.

## Not used
- Counts of GitHub or Claude Code tokens specifically in React2Keys: not given by the source.
