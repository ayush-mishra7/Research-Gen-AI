from pydantic import BaseModel

class ResearchRequest(BaseModel):
    topic: str
    depth: str | None = "standard"   # standard, deep, expert

class MultiAgentResponse(BaseModel):
    summary: str
    report: str
    sources: list[str]
