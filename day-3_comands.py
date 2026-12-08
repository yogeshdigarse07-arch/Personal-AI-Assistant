import datetime
import webbrowser
import wikipedia
import os
import pyttsx3


def executeCommand(query, speak_func):
    query = query.lower()

    if 'wikipedia' in query:
        speak_func('wikipedia par dhoondh raha hoon...')
        topic = query.replace("wikipedia","").strip()
        try:
            results = wikipedia.summary(topic, sentences=2)
            speak_func(results)
        except Exception:
            speak_func("Maaf kijiye, Wikipedia par iske bare me jankari nahi mili")

    elif 'open youtube' in query:
        speak_func("Youtube khol raha hoon")
        webbrowser.open("https://youtube.com")

    elif 'open google'in query:
        speak_func("Google khol raha hoon")
        webbrowser.open("https://google.com")

    elif 'the time' in query:
        strTime = datetime.datetime.now().strftime("%I:%M %p")
        speak_func(f"Abhi samay hua hai {strTime}")        
