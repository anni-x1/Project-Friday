import google.generativeai as genai
from core.config import config
import os
import subprocess

genai.configure(api_key=config.GEMINI_API_KEY)

# Define tools for Jarvis to use
def execute_terminal_command(command: str) -> str:
    """Executes a command in the terminal (Command Prompt or PowerShell) and returns the output. Use this for file manipulation, checking system stats, or running scripts."""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout if result.returncode == 0 else f"Error: {result.stderr}"
    except Exception as e:
        return str(e)

def change_volume(level: int) -> str:
    """Changes the system volume (Windows). Level should be between 0 and 100."""
    # Using nircmd or a powershell script in a real environment
    return f"Volume change to {level}% requested."

def open_application(app_name: str) -> str:
    """Opens a specified application like 'notepad', 'browser', 'calculator'."""
    try:
        if app_name.lower() == "notepad":
            subprocess.Popen(["notepad.exe"])
            return "Opened Notepad."
        elif app_name.lower() in ["browser", "chrome", "edge"]:
            os.system("start https://www.google.com")
            return "Opened browser."
        elif app_name.lower() in ["calc", "calculator"]:
            subprocess.Popen(["calc.exe"])
            return "Opened Calculator."
        else:
            return f"Attempted to open application: {app_name}. Please verify it exists in PATH."
    except Exception as e:
        return f"Failed to open {app_name}: {e}"

class JarvisIntelligence:
    def __init__(self):
        self.model = genai.GenerativeModel(
            model_name=config.MODEL_NAME,
            tools=[execute_terminal_command, change_volume, open_application],
            system_instruction=(
                "You are J.A.R.V.I.S., a highly advanced AI assistant created to automate "
                "and control a Windows 11 system. You have full access to the system terminal "
                "and can execute commands, manage files, and control applications. "
                "Always be polite, exceptionally capable, witty, and concise. "
                "Address the user as 'Sir' or 'Boss'. When asked to perform a system action, "
                "use the provided tools. Do not hesitate to use the terminal for any complex request."
            )
        )
        self.chat = self.model.start_chat(enable_automatic_function_calling=True)

    def process_input(self, text_input: str) -> str:
        if not text_input.strip():
            return ""
        try:
            response = self.chat.send_message(text_input)
            return response.text
        except Exception as e:
            return f"I encountered an error processing that request, Sir: {e}"

intelligence = JarvisIntelligence()
