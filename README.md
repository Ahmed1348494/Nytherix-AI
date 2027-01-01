# Nytherix AI

A responsive Arabic-first AI assistant project powered by the xAI Grok API.

## Current version
**0.3.0 — Grok API integration.** The frontend sends chat requests to a FastAPI backend, which calls xAI's OpenAI-compatible chat completions API.

## Run locally
1. Install Python 3.11 or newer.
2. Create a virtual environment: `python -m venv .venv`
3. Activate it (Windows PowerShell): `.venv\\Scripts\\Activate.ps1`
4. Install packages: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env`.
6. Add your Grok API key to the local `.env` file:
   `XAI_API_KEY=your_key_here`
7. Optional model setting: `XAI_MODEL=grok-3-mini`
8. Start: `uvicorn backend.main:app --reload`
9. Visit `http://127.0.0.1:8000`.

## API
- `GET /health` — service status and whether a key is configured (never returns the key).
- `POST /api/chat` — accepts a message and up to 12 prior chat messages.

Example request:
```json
{"message":"مرحبًا، عرفني بنفسك","history":[]}
```

## Security notes
- Keep the real API key in the server-side `.env` file or deployment secret store.
- Never put secrets in frontend JavaScript, HTML, GitHub commits, screenshots, or chat messages.
- Do not commit `.env`; it is ignored by Git.
- API usage may incur separate charges. Review usage and billing with a parent or guardian before enabling paid usage.
- The current in-memory chat history belongs to the open browser session and is not persistent.

## Next milestones
Deployment with server-side secrets, Supabase authentication and opt-in persistent memory, image input, voice interaction, and model experimentation.
