Gemini Transcribe 1 handles recordings up to 8 hours at an estimated $0.19 an hour. Speaker labels stop at 15 minutes.

On December 10, Google released two speech-to-text models for developers in the Gemini API and Google AI Studio: Gemini Transcribe 1 for recorded audio and Gemini Transcribe Live 1 for streaming. Both accept up to 1,000 custom vocabulary terms per request and return the detected language. Live 1 covers 88 languages, Transcribe 1 covers 93.

The headline numbers are Google's: on Artificial Analysis, 2.2% non-streaming word error rate for Transcribe 1 and 2.6% streaming for Live 1; on Voice Arena, Live 1 ranks #1 for streaming; and Transcribe 1 processes recorded audio about 30% faster than Gemini 3.5 Transcribe. A first independent test by Flavio Copes on his own recordings points the same way (0.95% vs 2.18% WER on a two-host podcast, 1.10% vs 4.41% for the live model on phone audio with noise he mixed in), but it is one author's small set, and the podcast used AI-generated voices.

The part that shapes your architecture is the limits, not the error rate:

- Live sessions run up to 10 minutes, with no speaker labels and no word timestamps. Asking for either returns a 400.
- Speaker labels (up to 8 speakers) and word timestamps come from the batch model, and diarization only on recordings under 15 minutes.
- Live accepts 16-bit PCM at 16 kHz or 8 kHz, so phone audio is a first-class input.
- Paid tier lists $0.19/hour for batch and $0.38/hour for live, both estimates. On the free tier, Google says your audio is used to improve its products; on paid, it is not.

A practical split: stream with Live 1 for captions and voice agents, then re-run the saved recording through Transcribe 1 when you need who-said-what and timestamps, chunking long meetings into 15-minute pieces if speakers matter. Load your product names into the vocabulary first; in Copes' test that is what fixed names like "macOS".

Before you switch, run your own audio, accents and jargon through both, and keep customer recordings on a paid key.

Would you trade your current speech-to-text provider for a two-model setup like this?

#AI #SpeechToText #VoiceAI #Gemini #DeveloperTools

Sources:
1. Google, "Gemini Transcribe 1: Higher-accuracy AI speech-to-text" (Dec 10, 2026): https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/
2. Google AI Studio docs, "Live transcription with Gemini Live API": https://aistudio.google.com/docs/live-api/live-transcribe
3. Google AI Studio docs, Pricing: https://aistudio.google.com/docs/pricing
4. Flavio Copes, "Testing Gemini Transcribe 1 and Gemini Transcribe Live 1 on real recordings" (Dec 11, 2026): https://flaviocopes.com/gemini-transcribe/
