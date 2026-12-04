# Jarvis AI

A personal AI assistant project with a clean web chat interface and a Python backend. This is the foundation; voice, memory, and app-building tools will be added in later stages.

## Requirements
- Python 3.11 or newer
- An API key for an OpenAI-compatible model provider (keep it private)

## Run locally

1. Clone or download this repository.
2. Create and activate a virtual environment:
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your API key to `OPENAI_API_KEY`.
5. Start the app: `uvicorn app.main:app --reload`
6. Open `http://127.0.0.1:8000` in your browser.

## Security
- Never commit `.env`, API keys, passwords, or other secrets.
- Do not expose the backend API directly to the public internet without authentication and rate limits.
- Treat assistant output as untrusted input. Review any generated code before running it.

## Project layout

```text
app/
  main.py          FastAPI backend
  static/          Browser interface
.env.example       Configuration template
requirements.txt   Python dependencies
```

## Roadmap
1. Core chat interface and backend (current)
2. Conversation history and preferences
3. Optional voice input/output
4. Sandboxed project/app generation with explicit review before running
5. Additional integrations and automations

Jarvis is under active development. Features listed in the roadmap are not implemented yet.