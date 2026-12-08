import os
import io
import datetime
import webbrowser
import pyttsx3
import speech_recognition as sr
import sounddevice as sd
from scipy.io.wavfile import write
import wikipedia
from dotenv import load_dotenv
from google import genai

# .env फ़ाइल से API Key लोड करें
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# बोलने (Text-to-Speech) के लिए इंजन सेटअप
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # महिला आवाज़ के लिए voices[1].id कर सकते हैं
engine.setProperty('rate', 175)            # बोलने की गति

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

# माइक से आवाज़ सुनने (Speech-to-Text) का फ़ंक्शन
import numpy as np

# अपने आप असली Intel माइक और उसका सही Sample Rate ढूंढने के लिए
def get_real_mic():
    devices = sd.query_devices()
    for i, dev in enumerate(devices):
        if "Intel" in dev['name'] and dev['max_input_channels'] > 0 and "MME" in sd.query_hostapis(dev['hostapi'])['name']:
            return i, int(dev['default_samplerate'])
    # अगर ऊपर वाला न मिले, तो कोई भी असली Microphone ढूंढे (Virtual/DroidCam को छोड़कर)
    for i, dev in enumerate(devices):
        if "Microphone" in dev['name'] and "Virtual" not in dev['name'] and "DroidCam" not in dev['name'] and dev['max_input_channels'] > 0:
            return i, int(dev['default_samplerate'])
    return None, 44100

MIC_ID, MIC_RATE = get_real_mic()

def listen(duration=5):
    recognizer = sr.Recognizer()
    print(f"\nSun raha hoon... (Boliye) [Mic: {MIC_ID}, Rate: {MIC_RATE}]")
    try:
        recording = sd.rec(int(duration * MIC_RATE), samplerate=MIC_RATE, channels=1, dtype='int16', device=MIC_ID)
        sd.wait()

        volume = np.abs(recording).mean()
        if volume < 30:
            print(f"⚠️ Awaaz bahut dheemi hai (Volume: {volume:.0f}). Thoda paas aakar bolein.")
            return ""

        wav_io = io.BytesIO()
        write(wav_io, MIC_RATE, recording)
        wav_io.seek(0)

        with sr.AudioFile(wav_io) as source:
            audio_data = recognizer.record(source)
            command = recognizer.recognize_google(audio_data, language='en-IN')
            print(f"Aapne kaha: {command}")
            return command.lower()

    except sr.UnknownValueError:
        print("Awaaz aayi par shabd samajh nahi aaye.")
        return ""
    except Exception as e:
        print(f"Mic Error: {e}")
        return ""

# आधुनिक Gemini AI दिमाग
def askAI(question):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Answer concisely in 2 simple sentences without markdown symbols: {question}"
        )
        return response.text
    except Exception as e:
        return "Abhi AI server se sampark nahi ho pa raha hai."

# मुख्य प्रोग्राम
if __name__ == "__main__":
    speak("Namaste! Main aapka AI Assistant hoon. Bataiye main kya madad kar sakta hoon?")

    while True:
        query = listen()

        if not query:
            continue

        # 1. समय पूछने पर
        if "time" in query:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"Abhi samay ho raha hai {current_time}")

        # 2. वेबसाइट खोलने पर
        elif "open youtube" in query:
            speak("YouTube khol raha hoon.")
            webbrowser.open("https://youtube.com")

        elif "open google" in query:
            speak("Google khol raha hoon.")
            webbrowser.open("https://google.com")

        # 3. Wikipedia पर खोजने पर
        elif "wikipedia" in query:
            speak("Wikipedia par khoj raha hoon...")
            topic = query.replace("wikipedia", "").strip()
            try:
                summary = wikipedia.summary(topic, sentences=2)
                speak(summary)
            except Exception:
                speak("Wikipedia par is vishay ki jaankari nahi mili.")

        # 4. असिस्टेंट को बंद करने पर
        elif "exit" in query or "stop" in query or "bye" in query:
            speak("Alvida! Phir milenge.")
            break

        # 5. बाकी किसी भी सवाल का जवाब Gemini AI से लें
        else:
            answer = askAI(query)
            speak(answer)


git add main.py