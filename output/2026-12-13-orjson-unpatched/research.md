# Research: orjson's unpatched critical vulnerabilities (2026-12-13)

## Why this topic
Not covered in the last 30 days (memory/topics.md has no orjson or maintainer-responsiveness entry). Disclosed Dec 10, 2026. Bugs were found with AI models (GPT-5.6, GPT-6, GPT-6 Cyber), which fits the AI / engineering automation scope, and orjson sits under common AI stacks (vLLM, DSPy, AutoGPT, Streamlit). Angle: AI makes finding bugs cheap; fixing still depends on maintainers.

## Facts (with source)
- Trail of Bits and OpenAI found the issues independently; "Our teams discovered these vulnerabilities using GPT-5.6, GPT-6, and GPT-6 Cyber." [1]
- Impact: arbitrary code execution when serializing untrusted data; altered parse results when deserializing untrusted JSON (weak hash in key cache). JWT demo: json.loads gives admin False, orjson.loads gives admin True for a validly signed token. [1]
- Five CVEs: CVE-2026-111182, -111186, -111189 (OpenAI CNA), CVE-2026-120505, -120506 (CERT). Per-CVE ranges per BleepingComputer/THN: 111182 2.0.10-3.13.0; 111186 3.12.0-3.13.0; 111189 3.5.0-3.13.0. [1][3][4]
- Affected: 3.13.0, all 3.12.x and 3.11.x, back to at least 3.10.6 (July 2024); older may be affected; do not downgrade. [1][2]
- Scale: about 8 million downloads per day; ~3,000 direct and ~17,000 indirect dependents. [1][2] (THN: 238M downloads in the past month; Willison: 227M monthly. Not used in post.)
- Timeline: Aug 6 first contact; Aug 14 3.12.0 unfixed; Aug 19 OpenAI contacts Rust Foundation and PSF security staff, Seth Larson contacts maintainer; Aug 26 only maintainer reply, no confirmation; Sep 8 Nov 17 deadline set; Oct 7 3.13.0 unfixed; Oct 26 CERT disclosure; Nov 17 deadline passes; Dec 10 public disclosure. [1][3][4]
- Mitigations: stdlib json or jiter (ToB updated recommendation from pydantic_core to jiter on Dec 11); meteorjson fork keeps orjson 3.13 API, security fixes through May 31, 2027; detection with `uv tree --frozen --invert --package orjson` or `pip show orjson` Required-by. [1]
- Willison lists vLLM, AutoGPT, Streamlit, DSPy among dependents. [5]

## Conflicts / caveats
- BleepingComputer says ToB found the flaws July 25; the fact-checker could not find a discovery date on the ToB page, so the post avoids "July".
- Download counts differ by source (8M/day vs 238M/month vs 227M/month); post uses ToB's figure.
- CERT vs CERT/CC naming: ToB says "CERT"; BleepingComputer and THN say CERT/CC.

## Opinions (author's)
- AI makes finding cheap, not fixing; maintainer responsiveness is supply-chain risk; meteorjson's end date is a deadline, not a plan.
