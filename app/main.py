import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from openai import OpenAI
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")

# Telemetry is not needed for this small app and was crashing in Vercel's runtime.
app = FastAPI(
    title="Jarvis AI",
    version="0.1.0",
    telemetry={"tracing": False, "metrics": False, "logs": False},
)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)
    history: list[dict[str, str]] = Field(default_factory=list, max_length=20)


class ChatResponse(BaseModel):
    reply: str


@app.get("/")
async def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/api/health")
async def health():
    return {"status": "ok", "assistant": "Jarvis", "configured": bool(os.getenv("OPENAI_API_KEY"))}


@app.post("/api/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="Jarvis is set up, but no model API key is configured yet. Add OPENAI_API_KEY to your private deployment environment variables.",
        )

    safe_history = []
    for item in payload.history[-20:]:
        role = item.get("role")
        content = item.get("content", "")
        if role in {"user", "assistant"} and isinstance(content, str):
            safe_history.append({"role": role, "content": content[:8000]})

    try:
        client = OpenAI(api_key=api_key)
        result = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            messages=[
                {"role": "system", "content": "You are Jarvis, a helpful, clear, safety-conscious personal AI assistant. Be honest about your capabilities. Never claim to have performed actions you did not perform."},
                *safe_history,
                {"role": "user", "content": payload.message},
            ],
        )
        reply = result.choices[0].message.content or "I couldn't produce a reply. Please try again."
        return ChatResponse(reply=reply)
    except Exception as exc:
        # Avoid returning provider details, credentials, or stack traces to the browser.
        raise HTTPException(status_code=502, detail="The AI service could not complete the request. Check your configuration and try again.") from exc
