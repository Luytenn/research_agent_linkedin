A GPU kernel can pass every test and still read past the end of its buffer. NVIDIA researchers measured how often that happens when AI models write the kernel: about 1 in 17.

The preprint "Correct but Unsafe" (arXiv, December 4) had eight frontier and open-weight models write CUDA kernels for public benchmarks, then ran the accepted ones through NVIDIA Compute Sanitizer and targeted inputs.

What they found:

- Of 2,876 kernels the benchmark accepted, 170 (5.9%) had a confirmed out-of-bounds read, uninitialized read or data race.
- 76 of those 170 still returned the correct output on the input that triggered the bug, so output checks pass them.
- 86 broke only on inputs the tests never used, so a sanitizer run on the test inputs misses them too. One attention kernel used a 32-bit index that wrapped at 8,193 tokens, one past the largest test case; the full model crashed on all 18 prompts tested between 8,193 and 32,768 tokens.
- Prompting barely helped. Dropping the speed request, asking for safety and demanding correctness at every legal input left 2.5% unsafe versus 3.6% at default, a difference the authors call not significant.
- Self-review is a poor gate: models located 30.5% of their own violations but flagged 34.9% of clean kernels.
- Model choice mattered most: GPT-6 Sol produced unsafe kernels at 6.0% of accepted ones, Claude Opus 5.5 at 0.4%.

What worked was checking inside the loop. In 157 optimization runs with GPT-6 Sol, unsafe final kernels fell from 17 to 6 with a sanitizer on tested inputs (about 14% slower final kernels), and to 2 with an LLM auditor searching for breaking inputs. Stating exact sizes and memory layouts in the task cut violations beyond tested inputs from 2.7% to 1.1%.

Caveats: main results are on one GPU generation (Blackwell Ultra), the checker misses some race types, inputs stayed under 1 GiB, and a few models dominate the counts.

My takeaways, for CUDA and for any agent-written low-level code:

1. "Tests pass" is a correctness signal on the inputs you tried, not a safety signal.
2. Run the sanitizer on every candidate, at shapes beyond the test set, before a kernel can win a leaderboard or an optimization round.
3. Put the legal input space in the task definition: sizes, strides, padding, offsets.
4. Track an unsafe rate per model. It varied more than any prompt change.

How does your team gate AI-written native or GPU code today?

#AIAgents #CUDA #GPU #AppSec #SoftwareEngineering

Sources:
1. Correct but Unsafe: Memory- and Thread-Safety Violations in LLM-Generated CUDA Kernels. arXiv:2612.06798 (v1, 2026-12-04). https://arxiv.org/abs/2612.06798
2. AI-written CUDA kernels can pass their tests and still be unsafe. Help Net Security, 2026-12-10. https://www.helpnetsecurity.com/2026/12/10/nvidia-ai-generated-cuda-kernels/
3. Compute Sanitizer documentation (v2026.3.0). NVIDIA. https://docs.nvidia.com/compute-sanitizer/ComputeSanitizer/index.html
