import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import pyjokes

#Intializing the Speech Engine

#pip install SpeechRecognition pyttsx3 wikipedia pyjokes


def speak(text):
    print(f"Assistant: {text}")
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except:
        print("Speech output not supported in Colab.")

#We then create a wish_user() function to greet the user based on the current time

def wish_user():
    #if the time is before 12 pm
    if datetime.datetime.now().hour < 12:
        speak("Good morning!")
    #if the time is before 6 pm
    elif 12 <= datetime.datetime.now().hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("I am your voice assistant. How can I help you today?")

#Stimulate the voice command

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            command = r.recognize_google(audio)
            print(f"You (voice): {command}")
            return command.lower()
        except Exception as e:
            print("Voice recognition failed or timed out. Switching to text input.")
            return input("You (type your command): ").lower()

# Main Assistant function

def run_assistant():
    wish_user()
    while True:
        query = take_command()

        if 'wikipedia' in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                speak(results)
            except Exception as e:
                speak("Sorry, I couldn't find any information on that.")

        elif 'open youtube' in query:
            speak("Opening YouTube...")
            webbrowser.open('https://www.youtube.com')
        
        elif 'open google' in query:
            speak("Opening Google...")
            webbrowser.open('https://www.google.com')

        elif 'time' in query:
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The current time is {current_time}")
        
        elif 'joke' in query:
            joke = pyjokes.get_joke()
            speak(joke)
        
        elif 'date' in query or 'day' in query:
            today = datetime.datetime.now().strftime("%A, %B %d, %Y")
            speak(f"Today is {today}")

        if 'wikipedia' in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                speak(results)
            except Exception as e:
                speak("Sorry, I couldn't find any information on that.")

        elif 'open youtube' in query:
            speak("Opening YouTube...")
            webbrowser.open('https://www.youtube.com')
        
        elif 'open google' in query:
            speak("Opening Google...")
            webbrowser.open('https://www.google.com')

        elif 'time' in query:
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The current time is {current_time}")

        elif 'date' in query or 'day' in query:
            today = datetime.datetime.now().strftime("%A, %B %d, %Y")
            speak(f"Today is {today}")

        elif 'president' in query:
            speak("Let me check Wikipedia for the current president of the United States...")
            try:
                results = wikipedia.summary("President of the United States", sentences=2)
                speak(results)
            except Exception as e:
                speak("Sorry, I couldn't find the information.")

        elif 'joke' in query:
            joke = pyjokes.get_joke()
            speak(joke)

        elif 'exit' in query or 'bye' in query:
            speak("Goodbye! See you again soon.")
            break

        else:
            speak("I didn't understand that command. Please try again.")

run_assistant()
