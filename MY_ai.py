import speech_recognition as sr
import pyttsx3
import webbrowser
import wikipedia

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Function to speak
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to recognize speech
def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio).lower()
            print(f"You said: {command}")
            return command
        except sr.UnknownValueError:
            speak("Sorry, I didn't understand that.")
            return None
        except sr.RequestError:
            speak("Sorry, there seems to be an issue with speech recognition.")
            return None

# Function to open websites
def open_website(command):
    websites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://www.github.com",
        "facebook": "https://www.facebook.com",
        "twitter": "https://www.twitter.com",
        "wikipedia": "https://www.wikipedia.org",
        "reddit": "https://www.reddit.com",
        "instagram": "https://www.instagram.com"
    }

    for site in websites:
        if site in command:
            speak(f"Opening {site}")
            webbrowser.open(websites[site])
            return True
    return False

# Function to search Wikipedia
def search_wikipedia(command):
    if "tell me about" in command or "what is" in command:
        try:
            topic = command.replace("tell me about", "").replace("what is", "").strip()
            speak(f"Searching Wikipedia for {topic}")
            summary = wikipedia.summary(topic, sentences=2)
            print(summary)
            speak(summary)
            return True
        except wikipedia.exceptions.DisambiguationError as e:
            speak("There are multiple results. Please be more specific.")
        except wikipedia.exceptions.PageError:
            speak("I couldn't find any information on that topic.")
        except Exception as e:
            speak("Sorry, something went wrong while searching Wikipedia.")
    return False

# Main loop
def main():
    speak("Hello! How can I help you?")
    
    while True:
        command = recognize_speech()
        if command:
            if "exit" in command or "quit" in command:
                speak("Goodbye!")
                break
            if not open_website(command):
                search_wikipedia(command)

if __name__ == "__main__":
    main()
