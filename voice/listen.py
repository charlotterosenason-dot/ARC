import json
import queue
from pathlib import Path

import sounddevice as sd
from vosk import Model, KaldiRecognizer, SetLogLevel

SetLogLevel(-1)  # Suppress Vosk logs

MODEL_PATH = Path(__file__).parent / "models" / "vosk-model-small-en-us-0.15"

model = Model(str(MODEL_PATH))

q = queue.Queue()


def callback(indata, frames, time, status):
    if status:
        print(status)
    q.put(bytes(indata))


def listen():

    recognizer = KaldiRecognizer(model, 16000)

    print("\n🎤 Listening... Speak now.\n")

    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=callback,
    ):

        while True:

            data = q.get()

            if recognizer.AcceptWaveform(data):

                result = json.loads(recognizer.Result())

                text = result.get("text", "")

                if text:
                    return text