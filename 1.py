import speech_recognition as sr
import pyttsx3
import cv2
import datetime
from groq import Groq

# -------------------- GROQ CLIENT --------------------
client = Groq(api_key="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")

# -------------------- VOICE ENGINE --------------------
engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

# Male voice selection
voices = engine.getProperty("voices")
for v in voices:
    if "male" in v.name.lower():
        engine.setProperty("voice", v.id)
        break

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

# -------------------- LISTEN --------------------
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening…")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio, language="en-IN")
        print("YOU:", command)
        return command.lower()
    except:
        speak("I didn't catch that. Please say again.")
        return ""

# -------------------- CAMERA --------------------
def take_photo():
    speak("Opening camera. Say cheese.")
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        cv2.imshow("Camera - Press SPACE to capture, ESC to exit", frame)

        key = cv2.waitKey(1)
        if key == 32:  # SPACE
            filename = f"photo_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
            cv2.imwrite(filename, frame)
            speak(f"Photo saved as {filename}.")
        elif key == 27:  # ESC
            speak("Closing camera.")
            break

    cap.release()
    cv2.destroyAllWindows()

# -------------------- GROQ CHAT --------------------
def groq_chat(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are Jarvis, a smart AI assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Groq API error: {str(e)}"

# -------------------- MAIN JARVIS LOOP --------------------
def jarvis():
    speak("Hello, I am Jarvis. Online and ready.")

    while True:
        command = listen()

        if command == "":
            continue

        if "exit" in command or "shutdown" in command or "goodbye" in command:
            speak("Goodbye. Shutting down.")
            break

        elif "take photo" in command or "open camera" in command:
            take_photo()
            continue

        else:
            reply = groq_chat(command)
            speak(reply)

# -------------------- START --------------------
jarvis()
