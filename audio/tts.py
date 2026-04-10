import pyttsx3

def _init_engine():
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        # Try to find a sophisticated sounding English voice
        for voice in voices:
            if "english" in voice.name.lower() and ("zira" in voice.name.lower() or "david" in voice.name.lower() or "hazel" in voice.name.lower()):
                engine.setProperty('voice', voice.id)
                break
        engine.setProperty('rate', 175) # Slightly faster than default for a snappier response
        return engine
    except Exception as e:
        print(f"Warning: TTS Engine failed to initialize. {e}")
        return None

tts_engine = _init_engine()

def speak(text: str):
    if not text:
        return
    print(f"\nJ.A.R.V.I.S.: {text}\n")
    if tts_engine:
        try:
            tts_engine.say(text)
            tts_engine.runAndWait()
        except Exception as e:
            print(f"[TTS Error: {e}]")
