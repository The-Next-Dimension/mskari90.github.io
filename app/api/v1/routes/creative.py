from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from enum import Enum
import os

import httpx
from fastapi import APIRouter, HTTPException, Request, status
from pydantic import BaseModel, Field

from app.config import settings

router = APIRouter()
_requests: dict[str, deque[datetime]] = defaultdict(deque)
WINDOW = timedelta(hours=1)
MAX_REQUESTS_PER_HOUR = int(os.getenv("AI_REQUESTS_PER_HOUR", "20"))


class CreativeMode(str, Enum):
    song_idea = "song_idea"
    lyrics = "lyrics"
    hook = "hook"
    rewrite = "rewrite"
    flow = "flow"


class CreativeRequest(BaseModel):
    mode: CreativeMode = CreativeMode.lyrics
    idea: str = Field(min_length=3, max_length=3000)
    genre: str = Field(default="Hip-hop / Rap", max_length=80)
    mood: str = Field(default="Powerful and uplifting", max_length=100)
    tempo: str = Field(default="Mid-tempo", max_length=80)
    perspective: str = Field(default="First person", max_length=80)


class CreativeResponse(BaseModel):
    text: str
    model: str


def _output_text(payload: dict) -> str:
    direct = payload.get("output_text")
    if isinstance(direct, str) and direct.strip():
        return direct.strip()
    chunks: list[str] = []
    for item in payload.get("output", []):
        for part in item.get("content", []):
            if part.get("type") == "output_text" and part.get("text"):
                chunks.append(part["text"])
    return "\n".join(chunks).strip()


@router.get("/creative/status")
def creative_status() -> dict[str, object]:
    return {
        "provider": "OpenAI",
        "configured": bool(settings.openai_api_key),
        "model": settings.openai_model,
        "ready": bool(settings.openai_api_key),
    }


@router.post("/creative/generate", response_model=CreativeResponse)
async def generate_creative(request: Request, body: CreativeRequest) -> CreativeResponse:
    if not settings.openai_api_key:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="AI is not configured yet. Add OPENAI_API_KEY to the backend environment variables.",
        )

    now = datetime.now(timezone.utc)
    client_ip = request.client.host if request.client else "unknown"
    history = _requests[client_ip]
    while history and now - history[0] > WINDOW:
        history.popleft()
    if len(history) >= MAX_REQUESTS_PER_HOUR:
        raise HTTPException(status_code=429, detail="Creative request limit reached. Try again later.")
    history.append(now)

    mode_instructions = {
        CreativeMode.song_idea: "Develop a distinctive song concept with a title, central story, emotional arc, and suggested structure.",
        CreativeMode.lyrics: "Write original, performance-ready rap lyrics with a memorable structure, internal rhymes, varied cadence, and a strong narrative. Include a hook and clearly labeled verses.",
        CreativeMode.hook: "Write three distinct, memorable chorus or hook options with strong rhythm and concise phrasing.",
        CreativeMode.rewrite: "Rewrite and strengthen the supplied draft while preserving its meaning and the user's voice. Improve rhyme, clarity, rhythm, and originality.",
        CreativeMode.flow: "Analyze the idea for cadence and delivery. Provide a bar-by-bar flow map, stress cues, breath marks, and optional ad-libs.",
    }

    instructions = (
        "You are The Next Dimension Studios' collaborative rap songwriter and creative producer. "
        "Create original work; do not imitate a living artist's identifiable style. "
        "Prioritize precise rhyme craft, natural language, strong storytelling, memorable hooks, "
        "performable cadence, and useful production notes. Never claim generated text is a finished audio recording. "
        + mode_instructions[body.mode]
    )
    prompt = (
        f"Genre: {body.genre}\nMood: {body.mood}\nTempo: {body.tempo}\n"
        f"Perspective: {body.perspective}\nCreative brief / draft:\n{body.idea}"
    )

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                "https://api.openai.com/v1/responses",
                headers={
                    "Authorization": f"Bearer {settings.openai_api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": settings.openai_model,
                    "instructions": instructions,
                    "input": prompt,
                    "max_output_tokens": 1800,
                },
            )
    except httpx.TimeoutException as exc:
        raise HTTPException(status_code=504, detail="The AI service took too long. Please retry.") from exc
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail="Could not reach the AI provider.") from exc

    if response.is_error:
        # Do not return provider response bodies because they may contain sensitive diagnostics.
        raise HTTPException(status_code=502, detail="The AI provider rejected the request. Check the backend key, model, and API billing.")
    text = _output_text(response.json())
    if not text:
        raise HTTPException(status_code=502, detail="The AI provider returned an empty response.")
    return CreativeResponse(text=text, model=settings.openai_model)
