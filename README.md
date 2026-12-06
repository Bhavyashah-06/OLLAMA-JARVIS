# OLLAMA-JARVIS

A privacy-first, locally run JARVIS-style assistant for Windows, powered by Ollama.

> **Status:** Starter scaffold. The local text-chat path is implemented; wake-word, microphone capture, speech transcription, and spoken output are planned integration points and must be tested on your hardware before daily use.

## Features
- Local LLM inference through Ollama (`http://127.0.0.1:11434`)
- Python 3.11 project layout
- Configurable model and assistant name
- Console chat with in-memory conversation history
- Optional voice modules planned as separate components
- Manual launch and shutdown; no Windows startup registration

## Requirements
- Windows 10/11
- Python 3.11
- Ollama for Windows
- Enough RAM/VRAM for the selected model

## Quick start
1. Install Ollama from https://ollama.com/download/windows
2. Open PowerShell and run:
   ```powershell
   ollama pull qwen2.5:3b
   ollama list
   ```
3. Install Python 3.11.
4. Clone this repository and enter its folder:
   ```powershell
   git clone https://github.com/YOUR-USERNAME/ollama-jarvis.git
   cd ollama-jarvis
   ```
5. Create and activate a virtual environment:
   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
6. Install dependencies:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
7. Copy `.env.example` to `.env` and adjust settings if needed.
8. Start Ollama (the desktop app normally runs its local server), then launch:
   ```powershell
   python -m jarvis
   ```

Alternatively, double-click `run_jarvis.bat` after setup.

## Configuration
Edit `.env`:
- `OLLAMA_HOST`: local Ollama server URL
- `OLLAMA_MODEL`: installed model tag
- `JARVIS_NAME`: assistant display name
- `MAX_HISTORY_MESSAGES`: number of recent messages retained in RAM

No API key is required for local inference. Do not put passwords, tokens, or personal data in this repository.

## Current commands
- Type a message to chat.
- Type `/clear` to clear the in-memory conversation.
- Type `/exit` to quit.

## Safety and privacy
- The app sends prompts to the local Ollama server configured above.
- Conversation history is held in memory and is not saved by this starter.
- Do not expose Ollama's port to the public internet.
- Microphone access is not active in this starter.
- No automatic startup, background persistence, LinkedIn integration, external account actions, private-file access, or operating-system control is included.
- Review code and permissions before enabling future voice or automation features.

## Roadmap
- [ ] Wake phrase detection (e.g. “Hello, JARVIS”)
- [ ] Faster Whisper speech-to-text
- [ ] Windows SAPI text-to-speech
- [ ] Push-to-talk / microphone consent controls
- [ ] Explicitly allowlisted desktop actions with confirmation
- [ ] Tests, logging controls, and packaging

## Troubleshooting
- **Cannot connect:** open Ollama and verify `http://127.0.0.1:11434` is reachable.
- **Model missing:** run `ollama pull qwen2.5:3b` and check `ollama list`.
- **Slow responses:** choose a smaller model or reduce context/history.

## License
MIT. Third-party packages and model weights retain their own licenses. See `LICENSE`.
