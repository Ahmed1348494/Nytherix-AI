import os
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from openai import OpenAI
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"
load_dotenv(ROOT / ".env")

app = FastAPI(title="Nytherix AI", version="0.3.0")
app.mount("/static", StaticFiles(directory=FRONTEND), name="static")


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=4000)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    history: list[ChatMessage] = Field(default_factory=list, max_length=12)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "project": "Nytherix AI",
        "version": "0.3.0",
        "ai_configured": bool(os.getenv("XAI_API_KEY")),
        "provider": "xAI / Grok",
    }


@app.get("/")
def home():
    return FileResponse(FRONTEND / "index.html")


@app.post("/api/chat")
def chat(request: ChatRequest):
    api_key = os.getenv("XAI_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="لم يتم إعداد مفتاح Grok بعد. أضف XAI_API_KEY في إعدادات الخادم.",
        )

    try:
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.x.ai/v1",
        )
        conversation = [
            {
                "role": "system",
                "content": (
                    "You are Nytherix AI, a helpful, honest and safe assistant. "
                    "Reply in the language used by the user. Keep explanations clear "
                    "and suitable for a general audience. Never claim to have performed "
                    "actions you did not perform."
                ),
            }
        ]
        conversation.extend(
            {"role": item.role, "content": item.content}
            for item in request.history[-12:]
        )
        conversation.append({"role": "user", "content": request.message})

        response = client.chat.completions.create(
            model=os.getenv("XAI_MODEL", "grok-3-mini"),
            messages=conversation,
            max_tokens=700,
        )
        answer = (response.choices[0].message.content or "").strip()
        if not answer:
            raise HTTPException(status_code=502, detail="لم يصل رد نصي من النموذج.")
        return {"reply": answer}
    except HTTPException:
        raise
    except Exception:
        # Do not expose provider errors, credentials, or internal details to the browser.
        raise HTTPException(
            status_code=502,
            detail="تعذر الحصول على رد من Grok الآن. تحقق من إعدادات API ثم حاول مرة أخرى.",
        )
