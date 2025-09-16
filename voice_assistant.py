import speech_recognition as sr
import pyttsx3
import wikipedia
import webbrowser
import datetime
import os
import ctypes
import pyjokes

# Initialize the text-to-speech engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    """Converts text to speech."""
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    """Greets the user based on the time of day."""
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am your AI assistant. How may I help you?")

def takeCommand():
    """Takes microphone input from the user and returns a string."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception as e:
        print("Say that again please...")
        return "None"
    return query

if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand().lower()

        # Logic for executing tasks based on query
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except wikipedia.exceptions.PageError:
                speak("Sorry, I couldn't find a page for that topic.")
            except wikipedia.exceptions.DisambiguationError:
                speak("The search term is ambiguous. Please be more specific.")

        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("google.com")

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("youtube.com")

        elif 'open stack overflow' in query:
            speak("Opening Stack Overflow")
            webbrowser.open("stackoverflow.com")

        elif 'shutdown system' in query:
            speak("Are you sure you want to shut down the system?")
            confirm = takeCommand().lower()
            if 'yes' in confirm:
                os.system("shutdown /s /t 1")
            else:
                speak("Shutdown aborted.")

        # --- New Custom Commands ---
        
        elif 'lock system' in query:
            speak("Locking the system.")
            ctypes.windll.user32.LockWorkStation()

        elif 'make a note' in query:
            speak("What should I write down?")
            note = takeCommand().lower()
            if 'nothing' not in note:
                with open("notes.txt", "a") as file:
                    file.write(f"\n{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}: {note}")
                speak("Note successfully saved.")
            else:
                speak("Okay, I will not write anything.")
        
        elif 'tell me a joke' in query:
            speak(pyjokes.get_joke())

        elif 'exit' in query or 'stop' in query:
            speak("Goodbye!")
            break