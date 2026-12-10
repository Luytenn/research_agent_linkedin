A PhD student asked Claude to "Please find Planet 9." Under five hours later it had found something else: a bright dwarf planet candidate hiding in public telescope archives.

Nolan Koblischke, an astrophysics PhD student at the University of Toronto who studies galaxies, not the outer Solar System, described the run on Anthropic's research blog on December 8. Claude wrote its own shift-and-stack pipeline: subtract the stars, shift each image along a hypothetical orbit, sum them, and see if a faint moving object adds up. For each patch of sky it tried up to 25,000 possible paths.

The candidate first showed up in a December 2019 TESS field, then again in TESS images from 2022 and 2023, in ZTF, and in Pan-STARRS images from 2010 to 2014. A Subaru telescope image put it exactly where the orbit predicted. Estimated size: about 700 to 900 km, depending on how reflective it is. At its farthest it is nearly twice as far from the Sun as Pluto.

Independently, an MIT team led by Te Han found the same object in TESS data (arXiv, November 16, eleven new trans-Neptunian objects). The teams combined measurements, which gave about four times the orbit precision of MIT's original fit, and the measurements went to the Minor Planet Center. It is still a candidate, not a confirmed dwarf planet.

What I find most useful here for engineers is not the astronomy. It is how the agent was kept honest:

- Planted ground truth: Claude tested its star-subtraction approaches on fake objects injected into real images before trusting any result.
- Independent confirmation: trying thousands of paths produces false positives, so a hit only counted once it repeated in other epochs and other telescopes.
- Explicit guardrails in the prompt: work only in your own directory, stay under 100 GB, other people share this server.

That is the same recipe for any agent you let loose on a large search space, from log forensics to flaky-test hunting: seeded test cases, a second signal before you believe it, and a resource budget written down.

How are you validating agent findings in your own pipelines: planted test cases, a second independent check, or human review only?

#AI #Claude #AIAgents #Astronomy #SoftwareEngineering

Sources:
1. Anthropic, "Using Claude to find a new dwarf planet candidate in public telescope data" (2026-12-08): https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data
2. Han et al., "Eleven Trans-Neptunian Objects and Eight Candidates Discovered by TESS", arXiv:2611.18452 (2026-11-16): https://arxiv.org/abs/2611.18452
3. TechRadar, "'Please find Planet 9': A PhD student just used Claude AI to find a hidden dwarf planet" (2026-12-09): https://www.techradar.com/ai-platforms-assistants/please-find-planet-9-a-phd-student-just-used-claude-ai-to-find-a-hidden-dwarf-planet-in-12-year-old-space-data-and-it-made-the-astronomical-discovery-in-under-five-hours
