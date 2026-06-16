#!/usr/bin/env python3

import subprocess
import requests
from faster_whisper import WhisperModel

MIC_DEVICE = "plughw:2,0"
SPEAKER_DEVICE = "plughw:0,0"

RECORD_SECONDS = 5
RECORD_RATE = 16000
RECORD_CHANNELS = 1

WHISPER_MODEL = "small"
WHISPER_DEVICE = "cpu"
WHISPER_COMPUTE = "int8"

OLLAMA_MODEL = "llama3.2:3b"
OLLAMA_URL = "http://localhost:11434/api/generate"

PIPER_BIN = "/snap/bin/piper-tts.piper-cli"
PIPER_MODEL = "/home/soo/Work/Audio/TTS/en_US-amy-medium.onnx"

MIC_FILE = "mic.wav"
REPLY_WAV = "reply.wav"


def record_audio():
    print("Recording from MIC...")

    subprocess.run([
        "arecord",
        "-D", MIC_DEVICE,
        "-f", "S16_LE",
        "-r", str(RECORD_RATE),
        "-c", str(RECORD_CHANNELS),
        "-d", str(RECORD_SECONDS),
        MIC_FILE,
    ], check=True)


def transcribe_audio(whisper):
    print("Transcribing with Whisper...")

    segments, _ = whisper.transcribe(
        MIC_FILE,
        beam_size=5,
        language="en"
    )

    text = ""
    for segment in segments:
        text += segment.text.strip() + " "

    return text.strip()


def ask_ollama(user_text):
    print("Sending to Ollama llama3.2:3b...")

    prompt = f"""
You are a helpful voice assistant.
The user's name is Kevin.
Answer shortly and naturally.

User said:
{user_text}
"""

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()

    return response.json().get("response", "").strip()


def text_to_speech_piper(text):
    print("Generating speech with Piper...")

    subprocess.run([
        PIPER_BIN,
        "--model", PIPER_MODEL,
        "--output_file", REPLY_WAV,
    ], input=text.encode("utf-8"), check=True)


def play_audio():
    print("Playing to speaker...")

    subprocess.run([
        "aplay",
        "-D", SPEAKER_DEVICE,
        REPLY_WAV
    ], check=True)


def main():
    print("Voice Ollama Assistant Started")
    print(f"MIC     : {MIC_DEVICE}")
    print(f"SPEAKER : {SPEAKER_DEVICE}")
    print(f"MODEL   : {OLLAMA_MODEL}")
    print("Press Ctrl+C to stop.\n")

    whisper = WhisperModel(
        WHISPER_MODEL,
        device=WHISPER_DEVICE,
        compute_type=WHISPER_COMPUTE
    )

    while True:
        input("Press ENTER to speak...")

        record_audio()

        user_text = transcribe_audio(whisper)

        if not user_text:
            print("No speech detected.")
            continue

        print(f"\nYou said: {user_text}")

        reply = ask_ollama(user_text)

        if not reply:
            reply = "Sorry, I could not generate a response."

        print(f"Assistant: {reply}\n")

        text_to_speech_piper(reply)
        play_audio()


if __name__ == "__main__":
    main()