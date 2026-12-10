# Research: Claude finds a dwarf planet candidate in public telescope data

Date (America/Lima): 2026-12-09
Category: Claude

## Why this topic
Published 2026-12-08 on Anthropic's research blog, covered by TechRadar on 2026-12-09. No Claude-as-research-agent
or scientific-discovery post in memory/topics.md in the last 30 days (the 2026-12-09 social science RCT is about
productivity, not an agent-run search). The engineering angle (how the agent's results were verified) is new.

## Facts (from primary source unless noted)
- Author: Nolan Koblischke, University of Toronto astrophysics PhD student who studies galaxies; first-person post on Anthropic's research blog, published 2026-12-08.
- Model: Claude Fable 5.2 (released early November per the post). Post does not say whether Claude Code was used.
- Prompt began "Please find Planet 9"; asked Claude to work only in its own directory, use no more than 100 GB of storage at a time, and noted other people share the server.
- Claude wrote its own shift-and-stack software: subtract starlight, shift images along hypothetical orbits, sum.
- Claude tested subtraction approaches on fake objects planted in real images.
- Up to 25,000 possible paths per patch of sky; search ran just under five hours.
- Data: TESS, Pan-STARRS1, ZTF, Subaru Hyper Suprime-Cam, Isaac Newton Telescope Galactic Plane Surveys (via MAST, IRSA, CADC, HSC Legacy Archive, IGAPS).
- Detection chain: first seen in a December 2019 TESS field; again in TESS 2022 and 2023, then ZTF; Pan-STARRS 2010-2014 at predicted positions; Subaru image at exactly the predicted position.
- Size estimate about 700-900 km depending on albedo; at aphelion nearly twice Pluto's distance from the Sun. Not Planet 9.
- Measurements submitted to the Minor Planet Center; object remains a candidate.
- MIT team led by Te Han found the same object independently (arXiv:2611.18452, 2026-11-16, "seven days after I sent Claude my prompt"); combined data gave about four times the precision of MIT's original orbit fit; Koblischke invited as co-author.
- arXiv:2611.18452 v1 (five authors, Koblischke not yet listed): blind TESS FFI search 2018-07-25 to 2026-11-06, eleven new TNOs plus eight candidates, diameters about 120-910 km at albedo 0.08, 314 known TNOs/Centaurs recovered.
- TechRadar (2026-12-09, Benedict Collins): consistent on under five hours, 700-900 km, 100 GB limit, Subaru check; says "tens of thousands" of trajectories overall.

## Opinions / interpretation
- Anthropic post: "The open question now is how many significant discoveries are sitting in unexplored archives." (author's view)
- TechRadar framing of prompt politeness helping is speculation; not used.
- The post's engineering lesson (planted ground truth, independent confirmation, explicit resource limits) is my own synthesis from the facts above.

## Not used
- Exact albedo-specific sizes (700 km at 0.11, ~910 km at 0.08): post uses the range.
- "Ranks around 20th among known dwarf planets/candidates": kept out for brevity.
- aiweekly.co item "Amateurs Use Claude to Spot Candidate Dwarf Planet in Rubin Data": inconsistent with the primary source (TESS, not Rubin), not used.
