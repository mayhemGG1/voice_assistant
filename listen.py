import sounddevice as sd
from faster_whisper import WhisperModel
import time

SAMPLE_RATE = 16000
SECONDS = 5

model = WhisperModel("small", device="cpu", compute_type="int8")

def listen():
    print("Говори...")

    audio = sd.rec(SAMPLE_RATE*SECONDS, samplerate=SAMPLE_RATE, channels=1, dtype="float32")
    sd.wait()
    audio = audio.flatten()
    start = time.perf_counter()
    segments, info = model.transcribe(
        audio,
        language="uk",
        beam_size=1,
        initial_prompt="відкрий термінал, відкрий браузер, зроби скріншот",
    )
    
    text = " ".join(segment.text for segment in segments)
    print(time.perf_counter() - start)
    return text
