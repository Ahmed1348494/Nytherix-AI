# Nytherix AI

A cross-platform AI assistant project by Nytherix.

## Project status
**Phase 1 — foundation.** This repository contains the initial project structure and a safe local starter.

## Stack
- Python + FastAPI backend
- HTML, CSS and JavaScript frontend
- OpenAI API integration (server-side only; never expose API keys in browser code)
- Supabase planned for accounts and persistent chat memory

## Run locally
1. Install Python 3.11 or newer.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and configure values when ready.
5. Start the backend: `uvicorn backend.main:app --reload`
6. Open `http://127.0.0.1:8000`.

The chat interface currently runs in demo mode until an API key is configured.

## Safety
Do not commit `.env`, API keys, passwords, or personal data.
