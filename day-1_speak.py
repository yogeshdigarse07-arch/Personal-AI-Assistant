import pyttsx3
import datetime



def speak(text):
    print(f"Assistant: {text}")
    engine = pyttsx3.init()
    engine.setProperty('rate',175)
    engine.say(text)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        speak("Good Morning YG!")
    elif hour < 18:
        speak("Good Afternoon YG!")
    else:
        speak("Good Evening YG!")

wishMe()
speak("System online hai. Bataiye kya madad laroon?")
