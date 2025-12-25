# voice-assistant-python
# MY_ai — Voice Assistant

**Project Overview**
- **Description:** A simple, voice-driven assistant implemented in `MY_ai.py` that listens for spoken commands, opens websites, and fetches short summaries from Wikipedia.
- **Language:** Python

**Features**
- **Speech Recognition:** Uses Google Speech Recognition via the `speech_recognition` library to transcribe microphone input.
- **Text-to-Speech:** Uses `pyttsx3` for offline text-to-speech responses.
- **Web Shortcuts:** Open popular websites (Google, YouTube, GitHub, etc.) using voice commands.
- **Wikipedia Lookup:** Provides brief summaries for spoken queries (e.g., "tell me about Python").

**Prerequisites**
- **Python:** 3.8+ recommended.
- **Microphone:** A working system microphone and appropriate drivers.
- **Windows notes:** On Windows you'll typically need `PyAudio` for microphone input — installing via `pipwin` is recommended if `pip install pyaudio` fails.

**Installation**
- **Clone or copy project files** to your local machine.
- **Optional (virtualenv):**

	```bash
	python -m venv venv
	venv\Scripts\activate
	```

- **Install dependencies:**

	```bash
	pip install -r requirements.txt
	```

- **Windows PyAudio fallback:** If `pyaudio` fails to install via pip, run:

	```bash
	pip install pipwin
	pipwin install pyaudio
	```

**Running the Assistant**
- From the project root, run:

	```bash
	python MY_ai.py
	```

- On startup the assistant will greet you and begin listening for commands.

**Usage & Voice Commands**
- **Open websites:** Say e.g. "open Google", "open YouTube", or "open GitHub" — the assistant supports common site keywords.
- **Wikipedia lookup:** Say "tell me about <topic>" or "what is <topic>" to receive a short spoken summary.
- **Exit:** Say "exit" or "quit" to stop the assistant.

**Examples**
- "Open YouTube" — opens https://www.youtube.com in your default browser and announces the action.
- "Tell me about machine learning" — the assistant reads a two-sentence Wikipedia summary.

**Configuration & Code Notes**
- **Main script:** See `MY_ai.py` for the implementation details including the speech loop, website shortcuts, and Wikipedia integration.
- **Website list:** The assistant reads its shortcut sites from an internal dictionary in `MY_ai.py` — edit this dictionary to add or remove sites.
- **Speech API:** The script uses Google Cloud Speech via the `recognize_google` helper in `speech_recognition`. This works without an API key for short usage but requires internet connectivity.

**Troubleshooting**
- **No audio input / Microphone not found:** Ensure microphone is connected and set as the default recording device. Test with other voice apps.
- **Speech recognition errors:** If you see repeated recognition errors, check your internet connection (required for Google recognizer) and ambient noise levels.
- **PyAudio install errors on Windows:** Use `pipwin` as shown above, or install a matching wheel from unofficial binaries.

**Security & Privacy**
- **Local processing:** `pyttsx3` runs locally. Speech recognition uses Google's online recognizer by default — audio is sent to Google's servers for transcription.
- **Privacy:** Avoid sending sensitive information via voice while using the default recognizer. If needed, replace the recognizer with an offline engine.

**Contributing**
- Contributions and suggestions are welcome. Please open issues or submit pull requests with clear descriptions and tests where applicable.

**License**
- This project does not include a license file. Add a `LICENSE` to clarify reuse and distribution terms.

**Acknowledgments**
- Built with `speech_recognition`, `pyttsx3`, and `wikipedia` Python libraries.

**Files**
- **Main script:** [MY_ai.py](MY_ai.py)
- **Dependencies:** [requirements.txt](requirements.txt)

