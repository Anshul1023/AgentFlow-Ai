from __future__ import annotations

from app.agents.base import AgentResult, BaseAgent
from app.rag.retriever import SimpleRetriever
from app.schemas import SolveRequest


class ResearchAgent(BaseAgent):
    name = "Research Agent"
    mission = "Retrieve useful context and surface relevant planning guidance."

    def __init__(self, retriever: SimpleRetriever) -> None:
        self.retriever = retriever

    def run(self, request: SolveRequest) -> AgentResult:
        query_parts = [
            request.goal,
            request.industry or "",
            request.desired_outcome or "",
            request.context or "",
            " ".join(request.constraints),
        ]
        query = " ".join(part for part in query_parts if part).strip()
        sources = self.retriever.search(query=query, top_k=request.top_k)

        assumptions: list[str] = []
        if not request.industry:
            assumptions.append("No specific field was provided, so the plan stays general.")
        if not request.constraints:
            assumptions.append("No clear limits were given, so the plan assumes a simple and realistic pace.")
        if not request.duration_value:
            assumptions.append("No timeline was provided, so the plan does not map tasks to exact days or weeks.")
        if not request.desired_outcome:
            assumptions.append("No exact output format was requested, so the response focuses on practical step-by-step actions.")

        insights = [
            f"{source.title}: {source.excerpt}"
            for source in sources
        ]

        return AgentResult(
            agent=self.name,
            mission=self.mission,
            output=insights,
            metadata={"sources": [source.model_dump() for source in sources], "assumptions": assumptions},
        )
