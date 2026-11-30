import io
import speech_recognition as sr


def transcribe_audio(audio_file, language="en-IN"):
    """
    Convert uploaded WAV audio into text.
    Supports English and Telugu language codes.
    """

    recognizer = sr.Recognizer()

    try:
        audio_bytes = audio_file.getvalue()

        with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
            audio_data = recognizer.record(source)

        text = recognizer.recognize_google(
            audio_data,
            language=language
        )

        return {
            "success": True,
            "text": text,
            "error": None
        }

    except sr.UnknownValueError:
        return {
            "success": False,
            "text": "",
            "error": "Speech could not be understood."
        }

    except sr.RequestError as error:
        return {
            "success": False,
            "text": "",
            "error": f"Speech recognition service error: {error}"
        }

    except Exception as error:
        return {
        "success": False,
        "text": "",
        "error": str(error)
        }
