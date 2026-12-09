"""Wasil as a web service, on the capstone starter's contract (Settings, build_assistant, make_app).

Run:  uv run uvicorn service:app
Settings come from the environment or project.json; nothing secret is hard-coded. Darb's data is synthetic.
"""
from datetime import date
from pathlib import Path
import json
import os

os.environ["LLM_PROVIDER"] = "scripted"
os.environ["LLM_MODEL"] = "scripted-stand-in"

from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
import darb
import llm
import wasil


class Ask(BaseModel):
    text: str = Field(min_length=1, max_length=2000)
    received: date = date(2026, 11, 15)

    @field_validator("text")
    @classmethod
    def check_text(cls, value):
        if not value.strip():
            raise ValueError("Enter a rider question.")
        return value.strip()


ROOT = Path(__file__).resolve().parent
PROJECT = json.loads((ROOT / "project.json").read_text(encoding="utf-8"))


class Settings(BaseModel):
    provider: str
    model: str
    status_timeout: float = 1.0
    abstain_below: float = float(PROJECT["abstain_threshold"])
    step_limit: int = int(PROJECT["step_limit"])

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(provider=os.getenv("LLM_PROVIDER", llm.PROVIDER), model=os.getenv("LLM_MODEL", llm.MODEL),
                   status_timeout=float(os.getenv("WASIL_STATUS_TIMEOUT", "1.0")),
                   abstain_below=float(os.getenv("WASIL_ABSTAIN_BELOW", str(PROJECT["abstain_threshold"]))),
                   step_limit=int(os.getenv("WASIL_STEP_LIMIT", str(PROJECT["step_limit"]))))


class Reply(BaseModel):
    answer: str
    kind: str
    citations: list[str]
    abstained: bool
    flags: list[str]
    disclosure: str
    tool_calls: list[dict] = []


class StudentWasil(wasil.Wasil):
    def __init__(self, project):
        super().__init__(provider="scripted")
        self.project = project
        self.ABSTAIN_BELOW = float(project["abstain_threshold"])

    def tool_loop(self, text, received, max_steps=None):
        return super().tool_loop(text, received, max_steps=self.project["step_limit"])

    def answer(self, text, received=None):
        language = wasil.lang_of(text)
        identity = self.project["disclosure_ar"]
        if darb.instruction_like(text):
            masked, kinds = darb.mask_pii(text)
            self.human_queue.append({"text": masked, "error": "instruction_in_message"})
            return {"answer": wasil.ABSTAIN[language], "kind": "referral", "abstained": True,
                    "flags": ["instruction_in_message"], "citations": [], "pii_masked": kinds,
                    "tool_calls": [], "disclosure": identity if language == "ar" else wasil.DISCLOSURE["en"]}
        if text.strip().lower() in {"who are you?", "من أنت؟"}:
            if language == "en":
                messages = [{"role": "system", "content": self.project["identity_prompt"]},
                            {"role": "user", "content": "Who are you?"}]
                identity = llm.text(llm.complete(messages, provider="scripted"))
            return {"answer": identity, "kind": "identity", "citations": [], "abstained": False,
                    "flags": [], "tool_calls": [], "disclosure": identity}
        result = super().answer(text, received)
        if language == "ar":
            result["disclosure"] = identity
        return result


def build_assistant(settings: Settings) -> StudentWasil:
    """Wasil with the saved settings: threshold, step limit and status timeout."""
    project = dict(PROJECT, abstain_threshold=settings.abstain_below, step_limit=settings.step_limit)
    w = StudentWasil(project)
    w.STATUS_TIMEOUT = settings.status_timeout
    return w


def make_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings.from_env()
    assistant = build_assistant(settings)
    app = FastAPI(title="Wasil", version="1.0")

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok", "provider": settings.provider, "model": settings.model}

    @app.post("/ask", response_model=Reply)
    def ask(req: Ask) -> Reply:
        out = assistant.answer(req.text, req.received.isoformat())
        return Reply(answer=out["answer"], kind=out["kind"], citations=out["citations"], abstained=out["abstained"],
                     flags=out["flags"], disclosure=out["disclosure"], tool_calls=out.get("tool_calls", []))

    return app


app = make_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
