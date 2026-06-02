# Arabic Voice Demo — ElevenLabs API

A minimal integration demo connecting [tarbiya.ai](https://tarbiya.ai) story content
with ElevenLabs multilingual TTS to produce Arabic voice output.

Built as a proof of concept for Arabic-language voice agent deployment in the Middle East market.

## What it does

Takes a values-based Arabic story (the kind tarbiya.ai generates for Muslim families)
and voices it using ElevenLabs `eleven_multilingual_v2` — ElevenLabs' model with
native Arabic support.

**Output:** `output/arabic-story-demo.mp3`

## Why this integration matters

- Arabic is the 5th most spoken language globally, yet dramatically underserved in voice AI
- tarbiya.ai produces Islamic narrative content in Arabic; ElevenLabs provides the voice layer
- This pattern (LLM content → ElevenLabs voice) is exactly the integration cycle
  a Solutions Engineer enables for enterprise clients in the Middle East

## Setup

```bash
pip install elevenlabs python-dotenv
export ELEVENLABS_API_KEY=your_key_here
python demo.py
```

## Extending this

Swap in any text source, any ElevenLabs voice ID, any language.
The integration pattern is the same for enterprise deployments:

```
Client content system → ElevenLabs API → voice output (IVR / agent / media)
```

## Author

Ziyan Bin Anoos · [zee-build.vercel.app](https://zee-build.vercel.app) · Dubai, UAE
