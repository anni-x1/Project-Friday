import time
import os
import sys
from core.intelligence import intelligence
from audio.stt import listen_and_transcribe
from audio.tts import speak
from memory.database import log_interaction
from core.config import config

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def boot_sequence():
    clear_screen()
    print("="*60)
    print("  J.A.R.V.I.S. SYSTEM INITIALIZATION SEQUENCE INITIATED   ")
    print("="*60)
    time.sleep(0.5)
    print("[SYSTEM] Loading core modules...")
    time.sleep(0.3)
    print("[SYSTEM] Establishing neural link via Gemini 1.5 Flash...")
    time.sleep(0.4)
    print("[SYSTEM] Calibrating audio subsystems...")
    time.sleep(0.3)
    print("[SYSTEM] Mounting long-term memory databases...")
    time.sleep(0.5)
    print("[SYSTEM] Accessing Windows 11 kernel interfaces...")
    time.sleep(0.2)
    print("[SYSTEM] All systems nominal.\n")
    time.sleep(0.5)
    print("="*60)
    print("                J.A.R.V.I.S. ONLINE                       ")
    print("="*60)
    print("\nWaiting for audio input...\n")

def main():
    boot_sequence()
    
    # Greet the user as requested
    speak("Good morning, Sir. J.A.R.V.I.S. systems are fully online. I have completed the overnight development cycle. My neural net is connected to Gemini, terminal access is granted, and I am ready to automate your workstation. How may I be of assistance today?")
    
    while True:
        try:
            # Main listening loop
            text_input = listen_and_transcribe()
            
            if not text_input:
                continue
                
            # If a wake word is defined, we can check for it, but for a constant conversation mode
            # we just process what we hear. We'll handle basic system commands locally as a fallback.
            if text_input.lower() in ["exit", "shutdown", "go to sleep", "power down"]:
                speak("Shutting down systems. Goodbye, Sir.")
                break
                
            # Route to Intelligence
            response = intelligence.process_input(text_input)
            
            # Speak and log
            speak(response)
            log_interaction(text_input, response)
                
        except KeyboardInterrupt:
            speak("Manual override detected. Shutting down system protocols.")
            sys.exit(0)
        except Exception as e:
            print(f"\n[!] Unexpected Error: {e}")
            time.sleep(1)

if __name__ == "__main__":
    if config.GEMINI_API_KEY == "your_api_key_here":
        print("WARNING: Gemini API Key not set in .env file or environment variables.")
        print("Please configure your GEMINI_API_KEY to enable full intelligence.")
    main()
