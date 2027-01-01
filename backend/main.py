from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"

app = FastAPI(title="Nytherix AI", version="0.1.0")
app.mount("/static", StaticFiles(directory=FRONTEND), name="static")


@app.get("/health")
def health():
    return {"status": "ok", "project": "Nytherix AI", "version": "0.1.0"}


@app.get("/")
def home():
    return FileResponse(FRONTEND / "index.html")
