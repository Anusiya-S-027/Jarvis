# JARVIS -- Voice Controlled AI Assistant

JARVIS is a Python-based voice-controlled AI assistant that listens to
user commands, responds using AI (Groq LLM), speaks replies aloud, and
interacts with system hardware like the microphone and camera.

## Features

-   Voice recognition using SpeechRecognition
-   Text-to-speech using pyttsx3
-   AI responses using Groq (LLaMA 3.1)
-   Camera access and photo capture using OpenCV
-   Real-time interaction
-   Male voice selection

## Technologies Used

-   Python 3.8+
-   speech_recognition
-   pyttsx3
-   opencv-python
-   groq
-   pyaudio

## Project Structure

    jarvis/
    ├── jarvis.py
    ├── README.md

## Installation

``` bash
pip install speechrecognition pyttsx3 opencv-python groq pyaudio
```

## Groq API Key

Replace the API key in the code:

``` python
client = Groq(api_key="YOUR_GROQ_API_KEY")
```

## Run the Project

``` bash
python jarvis.py
```

## Voice Commands

-   "Take photo"
-   "Open camera"
-   "Exit" / "Shutdown" / "Goodbye"

Camera Controls: - SPACE → Capture photo - ESC → Exit camera

## Author

Anusiya S

## License

Educational use only.
