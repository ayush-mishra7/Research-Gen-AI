from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
import os

from .agents.orchestrator import Orchestrator

app = FastAPI(title="ResearchGen AI – Multi-Agent Research System")

# Load .env file
load_dotenv()

# Fetch API key securely
API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("❌ GROQ_API_KEY not found. Please set it in your .env file.")

# Initialize orchestrator
orchestrator = Orchestrator(api_key=API_KEY)


# Request Model
class ResearchInput(BaseModel):
    topic: str
    depth: str | None = "standard"


@app.post("/research")
async def run_research(req: ResearchInput):
    """
    Multi-Agent Research Endpoint.
    Orchestrates all agents.
    """
    result = orchestrator.run(topic=req.topic, depth=req.depth)

    return {
        "topic": req.topic,
        "summary": result["summary"],
        "report": result["report"],
        "sources": result["sources"]
    }
