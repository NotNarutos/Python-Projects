import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from openai import OpenAI
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")

app = FastAPI(
    title="Jarvis AI",
    version="0.2.0",
    telemetry={"tracing": False, "metrics": False, "logs": False},
)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)
    history: list[dict[str, str]] = Field(default_factory=list, max_length=20)


class ChatResponse(BaseModel):
    reply: str
    mode: str = "demo"


def demo_reply(message: str) -> str:
    text = message.lower().strip()
    if text in {"/help", "help", "what can you do?", "what can you do"}:
        return (
            "I'm running in free demo mode. Try these commands:\n"
            "• help — show this guide\n"
            "• plan my day — create a simple study/work plan\n"
            "• build an app — get a starter app-building checklist\n"
            "• explain [topic] — get a simple explanation framework\n"
            "• about — see what is currently enabled\n\n"
            "A connected AI model is not enabled yet, so I can't answer arbitrary questions like a full AI assistant."
        )
    if "about" in text or "status" in text:
        return (
            "Jarvis status: interface online; free demo brain active; chat commands enabled; "
            "cloud AI, voice, long-term memory, external app control and automatic app generation are not connected yet. "
            "No API key or payment is needed for this demo mode."
        )
    if "plan my day" in text or "study plan" in text or "organise my day" in text or "organize my day" in text:
        return (
            "Here's a simple 2-hour focus plan:\n\n"
            "1. 10 min — choose one priority and gather materials.\n"
            "2. 40 min — focused work on the hardest task.\n"
            "3. 10 min — break.\n"
            "4. 40 min — practise questions or continue the task.\n"
            "5. 15 min — review what you completed.\n"
            "6. 5 min — write the next step for tomorrow.\n\n"
            "Tell me your available time and tasks to customise this."
        )
    if "build an app" in text or "make an app" in text or "create an app" in text:
        return (
            "App-building mode (starter guide):\n\n"
            "1. Describe the app's purpose and who will use it.\n"
            "2. List the 3 most important screens.\n"
            "3. Build the interface first, then add data storage.\n"
            "4. Add integrations only after the basic flow works.\n"
            "5. Test on your tablet and fix errors before sharing.\n\n"
            "I can help write the code and update this GitHub project, but automatic one-click app generation is not implemented yet."
        )
    if text.startswith("explain "):
        topic = message[8:].strip()
        return (
            f"Let's break down: {topic}\n\n"
            "1. Start with a one-sentence definition.\n"
            "2. Identify the key idea or rule.\n"
            "3. Work through one simple example.\n"
            "4. Try a practice question and check each step.\n\n"
            "The demo brain uses a fixed guide, not live AI knowledge. A connected model will be needed for a full explanation."
        )
    if "hello" in text or "hi jarvis" in text or text == "hi":
        return "Hello. Jarvis demo mode is online. Type 'help' to see the commands I can handle right now."
    return (
        "I received your message, but the free demo brain only understands a few built-in commands. "
        "Type 'help' to see them. A full conversational AI needs a model connection; this demo does not use a paid API."
    )


@app.get("/")
async def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/api/health")
async def health():
    configured = bool(os.getenv("OPENAI_API_KEY"))
    return {
        "status": "ok",
        "assistant": "Jarvis",
        "configured": configured,
        "mode": "ai" if configured else "demo",
    }


@app.post("/api/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return ChatResponse(reply=demo_reply(payload.message), mode="demo")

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
        return ChatResponse(reply=reply, mode="ai")
    except Exception as exc:
        raise Exception("The AI service could not complete the request. Check your configuration and try again.") from exc
