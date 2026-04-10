import speech_recognition as sr

def listen_and_transcribe() -> str:
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n[🎙️ Listening...]")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=15)
            print("[⚙️ Processing Audio...]")
            text = recognizer.recognize_google(audio)
            print(f"\nUser: {text}")
            return text
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except sr.RequestError as e:
            print(f"[!] Speech recognition service error: {e}")
            return ""
        except Exception as e:
            print(f"[!] Audio input error: {e}")
            return ""
