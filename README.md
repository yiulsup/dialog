# Ollama Dialog Assistant

This repository contains two simple dialog assistants using a local Ollama model.

There are two versions:

1. **Console Dialog**  
   Type your message with the keyboard and get a text response in the terminal.

2. **Voice Dialog**  
   Speak through a microphone, convert speech to text with Whisper STT, send it to Ollama, generate speech with Piper TTS, and play the answer through a speaker.

---

## 1. Requirements

### Common Requirements

Install Python packages:

```bash
pip install requests
```

Install and run Ollama:

```bash
ollama serve
```

Pull the model:

```bash
ollama pull llama3.2:3b
```

You can change the model name inside the Python file:

```python
OLLAMA_MODEL = "llama3.2:3b"
```

---

## 2. Console Dialog Version

This version does not use a microphone, speaker, STT, or TTS.

It only uses keyboard input and terminal output.

### Example file name

Recommended:

```bash
dialog_console.py
```

### Run

```bash
python3 dialog_console.py
```

### Usage

After running:

```text
You: hello
Assistant: Hello Kevin! How can I help you?
```

To stop:

```text
exit
```

or

```text
quit
```

### Console Dialog Example Code

```python
#!/usr/bin/env python3

import requests

OLLAMA_MODEL = "llama3.2:3b"
OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_ollama(user_text):
    prompt = f"""
You are a helpful assistant.
The user's name is Kevin.
Answer shortly and naturally.

User:
{user_text}

Assistant:
"""

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()

    return response.json().get("response", "").strip()


def main():
    print("Console Ollama Assistant Started")
    print(f"MODEL: {OLLAMA_MODEL}")
    print("Type your message and press ENTER.")
    print("Type 'exit' or 'quit' to stop.\n")

    while True:
        user_text = input("You: ").strip()

        if user_text.lower() in ["exit", "quit"]:
            print("Assistant stopped.")
            break

        if not user_text:
            continue

        reply = ask_ollama(user_text)

        if not reply:
            reply = "Sorry, I could not generate a response."

        print(f"Assistant: {reply}\n")


if __name__ == "__main__":
    main()
```

---

## 3. Voice Dialog Version

The voice version uses:

- `arecord` for microphone recording
- `faster-whisper` for STT
- `Ollama` for LLM response generation
- `Piper` for TTS
- `aplay` for speaker playback

### Example file name

Recommended:

```bash
dialog_voice.py
```

---

## 4. Voice Dialog Requirements

Install Python packages:

```bash
pip install requests faster-whisper
```

Install ALSA tools:

```bash
sudo apt update
sudo apt install alsa-utils
```

Install Piper TTS.

If you installed Piper with Snap, the path may look like:

```bash
/snap/bin/piper-tts.piper-cli
```

Check your Piper path:

```bash
which piper
which piper-tts.piper-cli
```

---

## 5. Check Audio Devices

List recording devices:

```bash
arecord -l
```

List playback devices:

```bash
aplay -l
```

Example device settings inside `dialog_voice.py`:

```python
MIC_DEVICE = "plughw:2,0"
SPEAKER_DEVICE = "plughw:0,0"
```

Change these values depending on your system.

---

## 6. Piper TTS Model

The voice version uses a Piper `.onnx` voice model.

Example:

```python
PIPER_MODEL = "/home/soo/Work/Audio/TTS/en_US-amy-medium.onnx"
```

Make sure this file exists.

You can check:

```bash
ls /home/soo/Work/Audio/TTS/
```

---

## 7. Run Voice Dialog

Start Ollama first:

```bash
ollama serve
```

In another terminal:

```bash
python3 dialog_voice.py
```

Then press ENTER to record your voice.

Example flow:

```text
Press ENTER to speak...
Recording from MIC...
Transcribing with Whisper...

You said: hello
Assistant: Hello Kevin!
Generating speech with Piper...
Playing to speaker...
```

Stop with:

```bash
Ctrl + C
```

---

## 8. Important Settings

Inside the voice dialog file:

```python
RECORD_SECONDS = 5
```

This means the microphone records for 5 seconds after pressing ENTER.

You can increase it:

```python
RECORD_SECONDS = 10
```

Whisper model:

```python
WHISPER_MODEL = "small"
WHISPER_DEVICE = "cpu"
WHISPER_COMPUTE = "int8"
```

For GPU, you can try:

```python
WHISPER_DEVICE = "cuda"
WHISPER_COMPUTE = "float16"
```

---

## 9. GitHub Upload Example

Initialize Git:

```bash
git init
git add .
git commit -m "first commit"
```

Set Git identity if needed:

```bash
git config --global user.email "your_email@example.com"
git config --global user.name "Your Name"
```

Add remote repository:

```bash
git remote add origin https://github.com/yiulsup/dialog.git
```

If origin already exists:

```bash
git remote set-url origin https://github.com/yiulsup/dialog.git
```

Push to GitHub:

```bash
git branch -M main
git push -u origin main
```

---

## 10. Recommended Repository Structure

```text
dialog/
├── README.md
├── dialog_console.py
└── dialog_voice.py
```

---

## 11. Troubleshooting

### Error: `src refspec main does not match any`

This usually means there is no commit yet.

Fix:

```bash
git add .
git commit -m "first commit"
git branch -M main
git push -u origin main
```

### Error: `Author identity unknown`

Set your Git name and email:

```bash
git config --global user.email "your_email@example.com"
git config --global user.name "Your Name"
```

Then commit again:

```bash
git commit -m "first commit"
```

### No microphone input

Check devices:

```bash
arecord -l
```

Then update:

```python
MIC_DEVICE = "plughw:X,Y"
```

### No speaker output

Check playback devices:

```bash
aplay -l
```

Then update:

```python
SPEAKER_DEVICE = "plughw:X,Y"
```

### Ollama connection error

Make sure Ollama is running:

```bash
ollama serve
```

Also check the URL:

```python
OLLAMA_URL = "http://localhost:11434/api/generate"
```

---

## 12. Summary

Use `dialog_console.py` when you want a simple keyboard-based chatbot.

Use `dialog_voice.py` when you want a microphone and speaker-based voice assistant.

Both versions use the same local Ollama model.
