# Research: Claude Explore beta (shared artifacts become discoverable)

Date (America/Lima): 2026-12-11

## Why this topic
Not covered in the last 30 days (memory/topics.md has no Explore or artifact-sharing entry). Launched 2026-12-09, Claude category, with a concrete admin/governance angle for engineering teams.

## Facts (from primary sources)
- Claude Blog, 2026-12-09: Explore is in beta on web and desktop. Team and Enterprise get a company Explore page; on by default for Team, off until an Owner turns it on for Enterprise. Not yet available to HIPAA-ready orgs. Public page browsable without login, not available in the EU or UK. Ultra can claim a username and make a profile public; Team/Enterprise profiles can't be public. Copies from the public page don't include saved data; a copy of a company artifact may include the original's files and saved data the user can see. Quote: "We haven't verified everything these artifacts do, so check what an artifact can access before you connect your accounts." Klaviyo: more than 7,000 artifacts this year (Kyle Jiang quote).
- Help Center, Manage Explore (18944548): Owner/Primary Owner or Enterprise custom role enables it; Artifacts and Organization-wide sharing must be on. Team starts with "All artifacts"; Enterprise starts with "New artifacts" or "Only what members add". Feature: Owners, Admins, people under "Who can feature" (15 artifacts; Enterprise 15 per group, 45 across groups). "The person who made an artifact isn't asked or notified when it's featured." Users "can search and browse artifacts their coworkers shared, including ones that weren't sent to them directly"; "Users only see artifacts they could already open." Compliance API "Records views, copies, sharing, featuring, and changes to Explore settings." Turning off "Organization artifacts in Explore" deletes/unshares nothing; links still work.
- Help Center, Use Explore (18944521): Show on Explore requires sharing "Anyone at [organization]" or "Anyone with the link"; artifacts shared only with specific people/folders and legacy artifacts don't appear. Copy = private copy of original's files; saved data only from your org's artifacts and only what you can see; comments not copied. "Other people make these artifacts, and Anthropic doesn't verify them." Connector carry-over not stated.
- 9to5Mac, 2026-12-09: confirms beta on web/desktop incl. Mac app, Team default on, Enterprise owners must enable, admins can feature tools, public page not in EU/UK.

## Opinions / interpretation (ours, labelled in the post as practical advice)
- Discovery turns loosely shared tools into a catalogue; audit org-wide and link-shared artifacts holding saved data.
- Treat a copied artifact like a forked repo.

## Not claimed
- No adoption numbers beyond Klaviyo's quote. Help Center says "some regions" rather than naming EU/UK; EU/UK claim comes from the Claude Blog and 9to5Mac.
