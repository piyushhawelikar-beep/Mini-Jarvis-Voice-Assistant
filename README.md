# Mini Jarvis — Voice Assistant (Python)

A small offline-capable voice assistant built with Python. It listens to your voice (or accepts typed commands), performs simple tasks, and speaks responses.

## Features
- Open websites (e.g., "open youtube")
- Tell current time
- Search Wikipedia and read short summaries
- Play music (open Music folder)
- Provide basic system info
- Fallback to text input if speech recognition fails

## Tech Stack / Libraries
- SpeechRecognition (uses Google Web Speech API by default)
- pyttsx3 (offline TTS)
- wikipedia (Python wrapper for Wikipedia)
- webbrowser, os, datetime, platform, subprocess

## How to run
1. (Optional but recommended) Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```
2. Install required packages:
   ```
   pip install -r requirements.txt
   ```
   > Note: For `SpeechRecognition` to work with microphone, you may need `PyAudio`. Installing PyAudio can be platform-dependent:
   > - On Windows: `pip install pipwin` then `pipwin install pyaudio`
   > - On macOS: `brew install portaudio` then `pip install pyaudio`
   > - On Linux: use your package manager to install portaudio development headers then `pip install pyaudio`
3. Run:
   ```
   python jarvis.py
   ```
4. Speak commands like:
   - "Open youtube"
   - "What time is it?"
   - "Search wikipedia for Python programming"
   - "Play music"
   - "Help"
   - "Exit"

## Notes
- The SpeechRecognition library uses the Google Web Speech API by default for recognition — that requires internet access. The TTS (pyttsx3) works offline.
- The program falls back to typed input if speech recognition fails.
- This is a lightweight project suitable for college assignments and can be extended (add wake words, integrate GPT, add scheduled tasks, GUI, etc.).

## License
MIT
