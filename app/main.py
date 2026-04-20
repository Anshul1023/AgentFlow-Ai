from __future__ import annotations

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.config import STATIC_DIR
from app.schemas import SolveRequest, SolveResponse
from app.services.orchestrator import AgentFlowOrchestrator


app = FastAPI(
    title="AgentFlow AI",
    description="Autonomous multi-agent business problem solver with lightweight RAG grounding.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
orchestrator = AgentFlowOrchestrator()


@app.get("/", include_in_schema=False)
def read_index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/solve", response_model=SolveResponse)
def solve(request: SolveRequest) -> SolveResponse:
    return orchestrator.solve(request)
