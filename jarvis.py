import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import wikipedia
import os
import platform
import subprocess
import sys

# Initialize TTS engine
engine = pyttsx3.init()
engine.setProperty('rate', 160)

def speak(text):
    """Speak out the given text (and print it)."""
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen(timeout=5, phrase_time_limit=7):
    """Listen from microphone and return recognized text. Falls back to text input on error."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.7)
        try:
            audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            command = r.recognize_google(audio)
            print("You:", command)
            return command.lower()
        except sr.WaitTimeoutError:
            print("No speech detected (timeout).")
            return None
        except sr.UnknownValueError:
            print("Sorry, could not understand audio.")
            return None
        except sr.RequestError as e:
            print("Speech recognition service error:", e)
            return None

def open_website(site):
    if not site.startswith("http"):
        site = "https://www." + site
    webbrowser.open(site)
    speak(f"Opening {site}")

def tell_time():
    now = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {now}")

def search_wikipedia(query):
    try:
        summary = wikipedia.summary(query, sentences=2)
        speak(f"According to Wikipedia: {summary}")
    except Exception as e:
        speak("Sorry, I couldn't find that on Wikipedia.")

def play_music(path=None):
    """Play a music file or open music folder. Path optional."""
    try:
        if path and os.path.exists(path):
            if platform.system() == "Windows":
                os.startfile(path)
            elif platform.system() == "Darwin":
                subprocess.call(["open", path])
            else:
                subprocess.call(["xdg-open", path])
            speak("Playing music.")
        else:
            # open default music folder
            home = os.path.expanduser("~")
            music_folder = os.path.join(home, "Music")
            if os.path.exists(music_folder):
                if platform.system() == "Windows":
                    os.startfile(music_folder)
                elif platform.system() == "Darwin":
                    subprocess.call(["open", music_folder])
                else:
                    subprocess.call(["xdg-open", music_folder])
                speak("Opened your Music folder.")
            else:
                speak("Music folder not found.")
    except Exception as e:
        speak("Unable to play music: " + str(e))

def system_info():
    info = f"Platform: {platform.system()} {platform.release()}. Python version {platform.python_version()}."
    speak(info)

def help_text():
    txt = ("I can help with: open website, tell time, search wikipedia, play music, system info, and exit. "
           "Say commands like 'open youtube', 'what time is it', 'search wikipedia for python', or 'play music'.")
    speak(txt)

def main_loop():
    speak("Hello! I am Mini Jarvis. Say 'help' to hear what I can do or say 'exit' to quit.")
    while True:
        cmd = listen()
        if cmd is None:
            # fallback to text input
            speak("I didn't catch that. Type your command or 'exit':")
            cmd = input("Type command (or 'exit'): ").strip().lower()
        if not cmd:
            continue

        # exit
        if any(word in cmd for word in ["exit", "quit", "stop", "bye"]):
            speak("Goodbye! Have a nice day.")
            break

        if "help" in cmd:
            help_text()
            continue

        if "open" in cmd:
            # e.g., "open youtube" or "open google.com"
            site = cmd.replace("open", "").strip()
            if site:
                open_website(site)
            else:
                speak("Which site should I open?")
            continue

        if "time" in cmd:
            tell_time()
            continue

        if "wikipedia" in cmd or cmd.startswith("search "):
            # handle "search wikipedia for X" or "wikipedia X" or "search X"
            q = cmd.replace("wikipedia", "").replace("search", "").replace("for", "").strip()
            if q:
                search_wikipedia(q)
            else:
                speak("What should I search on Wikipedia?")
            continue

        if "play music" in cmd or "music" in cmd:
            play_music()
            continue

        if "system" in cmd or "info" in cmd:
            system_info()
            continue

        # fallback simple reply
        speak("Sorry, I didn't understand that command. Say 'help' to hear options.")

if __name__ == "__main__":
    try:
        main_loop()
    except KeyboardInterrupt:
        speak("Shutting down. Goodbye.")
