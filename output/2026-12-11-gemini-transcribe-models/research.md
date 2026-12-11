# Research: Gemini Transcribe 1 and Gemini Transcribe Live 1 (2026-12-11)

## Why this topic
New developer-facing models released Dec 10, 2026; speech-to-text for voice agents and phone audio not covered in memory/topics.md in the last 30 days.

## Facts (sources)
- Google blog (Dec 10, 2026; Parisa Haghani, Anton Beckerman): two models, Gemini Transcribe Live 1 (streaming; cascaded voice agents, live 8 kHz calls) and Gemini Transcribe 1 (batch; word-level timestamps; up to 8 speakers on recordings under 15 minutes; audio up to 8 hours; ~30% faster than Gemini 3.5 Transcribe). Up to 1,000 custom vocabulary terms per request; automatic language tags. Live 1: 88 languages; Transcribe 1: 93. Available via Gemini API and Google AI Studio; GA in Gemini for business; Gemini app, YouTube captions; rolling out to Chrome and Antigravity. Partners: Pipecat, Agora, LiveKit, Stream.
- Vendor-reported benchmarks (same blog): Voice Arena Live 1 #1 streaming on WER and entity accuracy; Artificial Analysis Live 1 2.6% streaming WER (#3 overall), Transcribe 1 2.2% non-streaming WER; FLEURS 19 of 25 languages under 5% WER/CER.
- AI Studio live transcription docs: model `gemini-transcribe-live-1`; sessions up to 10 minutes; raw 16-bit PCM at 16 kHz or 8 kHz, mono; VERBATIM and SMART modes; no diarization or word timestamps on Live API, setting either returns 400 INVALID_ARGUMENT; ephemeral tokens for clients.
- AI Studio pricing: Transcribe 1 paid $1.25/1M audio tokens in, $7.50/1M text out, est. ~$0.19/hour; Live 1 $2.50 in, $15.00 out, est. ~$0.38/hour; free tier free of charge, free-tier data used to improve products (paid: no). Hourly figures are estimates (25 audio tokens/s, 175 text tokens/min).

## Independent test (opinion/limited evidence)
- Flavio Copes (Dec 11, 2026): one author's recordings. Transcribe 1 0.12% WER on clean 5-min video; podcast (AI-generated voices) 0.95% vs 2.18% (old), 0.82% with vocabulary; Live 1 noisy 8 kHz phone audio (pink noise mixed in) 1.10% vs 4.41%; "macOS" fixed by vocabulary; SMART can't combine with speaker labels or timestamps; interim captions must be replaced, not appended; free tier audio may be used.

## Not found / gaps
- Cloud docs page content was not readable beyond its description. The Verge was blocked. No independent large-scale benchmark yet.
