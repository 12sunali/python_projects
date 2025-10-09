import os
os.environ['GRPC_VERBOSITY'] = 'ERROR'

import google.generativeai as genai

# Configure Gemini API with your key
genai.configure(api_key="AIzaSyBbhZZvWHSKaz5lRbrWW5s99GQPQuhoMM4")

# Load a supported Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")  # or "gemini-2.5-flash-lite"
MAX_TEXT_LENGTH = 10000 
def ask_gpt(prompt):
    """
    Send query to Google Gemini and return response text.
    Shortens output for voice assistant if too long.
    """
    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        # Limit length for TTS
        if len(text) > MAX_TEXT_LENGTH:
            text = text[:MAX_TEXT_LENGTH] + "..."  # safety cap
       
        return text, text
    except Exception as e:
        # Return error message to GUI/console
        error_text = f"Error: {e}"
        return f"Error: {e}"
