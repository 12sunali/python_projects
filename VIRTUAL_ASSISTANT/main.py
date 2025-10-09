# main.py
import pyttsx3
import webbrowser
import requests
from client import ask_gpt
from musiclibrary import music
import pvporcupine
import pyaudio
import struct
import speech_recognition as sr
import time

# Initialize TTS
engine = pyttsx3.init(driverName="sapi5")

NEWS_API_KEY = "47f2ba3da45e49c899a616e29e0ccb43"

# Supported websites
websites = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "facebook": "https://www.facebook.com",
    "linkedin": "https://www.linkedin.com/in/sunali-sharma-4bb396227/",
    "twitter": "https://www.twitter.com",
    "instagram": "https://www.instagram.com",
    "portfolio": "https://sunali-portfolio.netlify.app/",
    "resume": "https://drive.google.com/file/d/1ln8mKfrLQp5J9p8417cBNsvXYiT1z3L_/view?usp=sharing",
    "github": "https://github.com/12sunali"
}

def speak(text):
    engine.say(text)
    engine.runAndWait()

def process_command(command):
    command_lower = command.lower()
    
    # Open websites
    for site, url in websites.items():
        if f"open {site}" in command_lower:
            webbrowser.open(url)
            speak(f"Opening {site}")
            return f"Opening {site}"

    # Play music
    if command_lower.startswith("play"):
        try:
            song = command_lower.split(" ", 1)[1]
            link = music.get(song)
            if link:
                webbrowser.open(link)
                speak(f"Playing {song}")
                return f"Playing {song}"
            else:
                speak(f"Song {song} not found")
                return f"Song {song} not found"
        except IndexError:
            speak("Please specify a song")
            return "Please specify a song"

    # News headlines
    if "news" in command_lower:
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}")
        if r.status_code == 200:
            articles = r.json().get("articles", [])
            if articles:
                speak("Top news headlines are:")
                headlines = []
                for article in articles[:5]:
                    speak(article["title"])
                    headlines.append(article["title"])
                return "\n".join(headlines)
            else:
                speak("No news found")
                return "No news found"
        else:
            speak("Failed to fetch news")
            return "Failed to fetch news"

    # Default: GPT query
    
    response = ask_gpt(command)
    speak(response)
    return response

# --- Computer-word assistant loop (runs only if this file executed directly) ---
if __name__ == "__main__":
    # Porcupine setup
    porcupine = pvporcupine.create(
        access_key="3raNp0yodCMSfgFbPSHOS9UAiMH8azHzUL3iX6KVEX3cc1m662KNUg==",
        keywords=["computer"]
    )
    pa = pyaudio.PyAudio()
    stream = pa.open(
        rate=porcupine.sample_rate,
        channels=1,
        format=pyaudio.paInt16,
        input=True,
        frames_per_buffer=porcupine.frame_length
    )

    recognizer = sr.Recognizer()
    mic = sr.Microphone()  # default mic

    print("Initializing assistant...")
    speak("Desktop is ready. Say 'Computer' to start.")
    print("Assistant initialized. Waiting for 'Computer' word...")

    try:
        while True:
            pcm = stream.read(porcupine.frame_length, exception_on_overflow=False)
            pcm = struct.unpack_from("h" * porcupine.frame_length, pcm)
            result = porcupine.process(pcm)
            if result >= 0:
                speak("Yes?")
                print("Listening for command...")
                with mic as source:
                    recognizer.adjust_for_ambient_noise(source, duration=1)
                    try:
                        audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
                        command = recognizer.recognize_google(audio)
                        print("Command:", command)
                        process_command(command)
                    except sr.UnknownValueError:
                        speak("Sorry, I did not understand. Please repeat.")
                    except sr.RequestError:
                        speak("Network error. Cannot process the command.")
                time.sleep(0.5)

    except KeyboardInterrupt:
        print("Exiting Desktop...")

    finally:
        stream.stop_stream()
        stream.close()
        pa.terminate()
        porcupine.delete()
