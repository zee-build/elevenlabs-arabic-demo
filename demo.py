"""
Arabic Voice Demo — ElevenLabs API
Built by Ziyan Bin Anoos as part of the ElevenLabs SE application (Middle East).

Bridges tarbiya.ai (values-based AI stories for Muslim families) with ElevenLabs
multilingual TTS to produce Arabic voice output.

Setup:
    pip install elevenlabs python-dotenv
    export ELEVENLABS_API_KEY=your_key_here
    python demo.py
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

try:
    from elevenlabs import ElevenLabs
except ImportError:
    print("Run: pip install elevenlabs python-dotenv")
    sys.exit(1)

# ── Story content (sample tarbiya.ai output — Arabic values story) ────────────

ARABIC_STORY = """
في قريةٍ هادئة على ضفاف النهر، كان يعيش فتىً صغيرٌ اسمه عمر.
كان عمر معروفاً بين أهل القرية بصدقه وكرمه، فلم يمرّ يومٌ إلا وقد ساعد جاراً
أو أطعم مسكيناً.

ذات صباح، وجد عمر كيساً ممتلئاً بالذهب على جانب الطريق.
توقّف وفكّر: "هذا المال ليس لي، ولا بدّ أن صاحبه يبحث عنه الآن."

بدلاً من أن يأخذ الكيس لنفسه، جلس عمر مكانه طوال اليوم حتى جاء رجلٌ عجوز
يبكي ويقول: "ضاع مالي! كيف سأطعم أولادي؟"

مدّ عمر يده بالكيس وقال بابتسامة: "هذا لك يا عمي. الأمانة أغلى من الذهب."

فبكى الرجل من الفرح، ودعا لعمر بالخير. وعاد عمر إلى بيته قلبه مليءٌ بالسعادة —
لأن أجمل ما يملكه الإنسان ليس ما في يده، بل ما في قلبه.
"""

ENGLISH_TITLE = "The Boy and the Gold — A Tarbiya Story"

# ── Voice configuration ───────────────────────────────────────────────────────

# eleven_multilingual_v2 supports Arabic natively
MODEL_ID = "eleven_multilingual_v2"

# "Sara" (ElevenLabs built-in) works well for Arabic; swap to any voice_id you prefer
# Browse voices: https://elevenlabs.io/voice-library
VOICE_ID = "EXAVITQu4vr4xnSDxMaL"  # Sara — warm, clear, multilingual

OUTPUT_DIR = Path("output")
OUTPUT_FILE = OUTPUT_DIR / "arabic-story-demo.mp3"


def generate_arabic_voice(api_key: str) -> None:
    client = ElevenLabs(api_key=api_key)

    print(f"Generating: {ENGLISH_TITLE}")
    print(f"Model:      {MODEL_ID}")
    print(f"Voice ID:   {VOICE_ID}")
    print()

    audio_stream = client.text_to_speech.convert(
        text=ARABIC_STORY,
        voice_id=VOICE_ID,
        model_id=MODEL_ID,
        output_format="mp3_44100_128",
    )

    OUTPUT_DIR.mkdir(exist_ok=True)
    with open(OUTPUT_FILE, "wb") as f:
        for chunk in audio_stream:
            f.write(chunk)

    size_kb = OUTPUT_FILE.stat().st_size // 1024
    print(f"Done. Saved to: {OUTPUT_FILE} ({size_kb} KB)")
    print()
    print("What this demo shows:")
    print("  - ElevenLabs multilingual_v2 handling Arabic script natively")
    print("  - Integration pattern: content (tarbiya.ai) + voice layer (ElevenLabs)")
    print("  - Proof of concept for Arabic-language voice agent deployment in the ME market")


def main():
    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        print("Error: ELEVENLABS_API_KEY not set.")
        print("Get your key at: https://elevenlabs.io/app/settings/api-keys")
        print("Then run: export ELEVENLABS_API_KEY=your_key_here")
        sys.exit(1)

    generate_arabic_voice(api_key)


if __name__ == "__main__":
    main()
