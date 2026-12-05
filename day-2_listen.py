import io
import time
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr


def takeCommand():
    fs = 16000
    chunk_duration =0.5
    silence_limit = 2.0
    threshold = 10
    print("\nn/sun raha hoon...(Aaram e bolein..)")
    frames = []
    silent_chunks =0
    started_speaking =False

    with sd.InputStream(device=3,samplerate=fs, channels =1, dtype='int16')as stream:
        while True:
            data, _ = stream.read(int(fs * chunk_duration))
            frames.append(data)
            volume = np.abs(data).mean()
            print(f"Mic Volume: {int(volume)} ", end="\r")


            if volume > threshold:
                started_speaking =True
                silent_chunks=0
            elif started_speaking:
                silent_chunks += 1
                if silent_chunks * chunk_duration >= silence_limit:
                    break

    recording = np.concatenate(frames,axis =0)
    wav_buffer = io.BytesIO()
    write(wav_buffer,fs,recording)
    wav_buffer.seek(0)

    r = sr.Recognizer()
    with sr.AudioFile(wav_buffer)as source:
        audio = r.record(source)


    try:
        print("Samajh raha hoon...")
        query = r.recognize_google(audio,language='en-IN')
        print(f"aapne kaha: {query}")
        return query.lower()
    except Exception:
        print("Awaaz saaf nahi aayi...")
        return "none"


if __name__ == "__main__":
    takeCommand()
                                   