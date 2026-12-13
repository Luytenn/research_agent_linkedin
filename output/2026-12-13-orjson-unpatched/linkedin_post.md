AI models found critical bugs in orjson. Four months after the first report, there is still no fixed release.

On December 10, Trail of Bits published five CVEs in orjson, the fast Python JSON library with about eight million downloads a day and roughly 3,000 direct and 17,000 indirect dependents. Trail of Bits and OpenAI found the issues independently, and the disclosure says both used GPT-5.6, GPT-6 and GPT-6 Cyber.

Serializing untrusted data can lead to code execution. On the parsing side, a weak hash in orjson's key cache lets an attacker change what the app reads: in the Trail of Bits demo, a validated JWT gives admin: False with the standard json module and admin: True with orjson. Affected: 3.13.0 and releases back to at least 3.10.6. Older ones may be affected too, so downgrading is not a fix.

The timeline is the real story. First report on August 6. One reply from the maintainer on August 26 that did not confirm the bugs. PSF security staff and CERT/CC followed up. Two new releases (3.12.0 and 3.13.0) shipped without fixes. A November 17 advisory deadline passed in silence, so the researchers published without a patch.

My read: AI made finding these bugs cheap. It did not make fixing them cheap. Fixing still needs one person with commit rights, and that person went quiet after a single reply. As AI scanning finds more bugs, maintainer responsiveness becomes part of your supply-chain risk.

What I'd do this week:
- Check whether you depend on it, even indirectly: uv tree --frozen --invert --package orjson, or pip show orjson and read Required-by. AI stacks are a likely place to look, since Simon Willison lists vLLM, DSPy, AutoGPT and Streamlit among its dependents.
- Move to the standard json module or jiter if the speed and API fit.
- If you can't yet, use meteorjson, Trail of Bits' fork with the orjson 3.13 API and security fixes promised through May 31, 2027. That date is a deadline, not a plan.
- Add "does the maintainer answer security reports?" to how you pick dependencies.

Do you track maintainer health for your critical dependencies, or only CVEs?

#AI #AIAgents #OpenSource #SoftwareSupplyChain #Python #AppSec

Sources:
1. Trail of Bits, "Unpatched critical vulnerabilities in orjson" (Dec 10, 2026): https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/
2. oss-security mailing list, orjson disclosure (Dec 2026): https://www.openwall.com/lists/oss-security/2026/12/11/1
3. BleepingComputer, "Unpatched critical orjson Python library flaws allow code execution" (Dec 11, 2026): https://bleepingcomputer.com/news/security/unpatched-critical-orjson-python-library-flaws-allow-code-execution
4. The Hacker News, orjson disclosure coverage (Dec 10, 2026): https://thehackernews.com/2026/12/python-library-with-238-million-monthly.html
5. Simon Willison's weblog, orjson link post (Dec 11, 2026): https://simonwillison.net/2026/dec/11/unpatched-critical-vulnerabilities-in-orjson
