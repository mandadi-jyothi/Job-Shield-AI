"""
JobShield AI - Translator
Optional online translation between English and Telugu.

Requires:
    pip install deep-translator
"""

def translate_text(text, target_language="en"):
    """
    Translate text into English or Telugu.

    Args:
        text (str): Text to translate.
        target_language (str): "en" for English or "te" for Telugu.

    Returns:
        str: Translated text, or original text if translation fails.
    """

    if not isinstance(text, str) or not text.strip():
        return ""

    language = target_language.strip().lower()

    language_codes = {
        "english": "en",
        "en": "en",
        "telugu": "te",
        "te": "te",
    }

    target_code = language_codes.get(language)

    if target_code is None:
        raise ValueError("Supported languages are English ('en') and Telugu ('te').")

    try:
        from deep_translator import GoogleTranslator

        translated = GoogleTranslator(
            source="auto",
            target=target_code
        ).translate(text)

        return translated if translated else text

    except ImportError:
        print("Translation package missing. Install using: pip install deep-translator")
        return text

    except Exception as error:
        print("Translation unavailable:", error)
        return text


if __name__ == "__main__":
    sample_text = "Pay a registration fee to confirm your job."

    print("Original:", sample_text)
    print("Telugu:", translate_text(sample_text, "te"))
    print("English:", translate_text("ఉద్యోగం కోసం డబ్బులు చెల్లించవద్దు", "en"))
