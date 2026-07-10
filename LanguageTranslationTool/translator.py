from deep_translator import GoogleTranslator
from gtts import gTTS
import os

LANGUAGES = {
    "English": "en",
    "Urdu": "ur",
    "Hindi": "hi",
    "Arabic": "ar",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Russian": "ru",
    "Portuguese": "pt",
    "Turkish": "tr",
    "Bengali": "bn"
}


def translate_text(text, source_language, target_language):
    try:

        if not text.strip():
            return "Please enter some text.", None

        translated = GoogleTranslator(
            source=LANGUAGES[source_language],
            target=LANGUAGES[target_language]
        ).translate(text)

        return translated, None

    except Exception as e:
        return f"Error: {e}", None


def generate_audio(text, language):

    os.makedirs("audio", exist_ok=True)

    audio_path = os.path.join("audio", "translated.mp3")

    speech = gTTS(
        text=text,
        lang=LANGUAGES[language]
    )

    speech.save(audio_path)

    return audio_path