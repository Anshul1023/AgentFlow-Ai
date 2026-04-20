from __future__ import annotations

from app.agents.base import AgentResult, BaseAgent
from app.schemas import SolveRequest


def infer_plan_style(text: str) -> str:
    lowered = text.lower()

    if any(keyword in lowered for keyword in ["study", "learn", "subject", "topic", "exam", "chapter", "syllabus"]):
        return "learning"
    if any(keyword in lowered for keyword in ["workout", "gym", "muscle", "fat loss", "weight loss", "exercise", "training"]):
        return "workout"
    if any(keyword in lowered for keyword in ["build", "make", "create", "app", "website", "project", "product"]):
        return "building"
    if any(keyword in lowered for keyword in ["improve", "practice", "fitness", "health", "habit", "routine", "discipline"]):
        return "improvement"
    if any(keyword in lowered for keyword in ["organize", "schedule", "manage", "arrange", "plan my day", "time table"]):
        return "organization"
    return "general"


def infer_technical_track(text: str) -> str:
    lowered = text.lower()
    if "python" in lowered:
        return "learn_python"
    if any(keyword in lowered for keyword in ["javascript", "js ", " js", "node.js", "nodejs", "react"]):
        return "learn_javascript"
    if any(keyword in lowered for keyword in ["workout", "gym", "chest", "back", "legs", "push pull legs", "fat loss", "muscle gain"]):
        return "workout_plan"
    if any(keyword in lowered for keyword in ["llm", "openai", "rag", "ai app", "chatbot", "agent"]):
        return "build_ai"
    if any(keyword in lowered for keyword in ["e-commerce", "ecommerce", "store", "shop"]):
        return "build_ecommerce"
    if any(keyword in lowered for keyword in ["fitness app", "mobile app", "android app", "ios app"]):
        return "build_mobile_app"
    if any(keyword in lowered for keyword in ["website", "web app", "portfolio", "dashboard"]):
        return "build_web"
    return "generic"


class AnalysisAgent(BaseAgent):
    name = "Analysis Agent"
    mission = "Understand the goal, spot the best planning approach, and keep the plan realistic."

    def run(self, request: SolveRequest, research_output: AgentResult) -> AgentResult:
        combined = " ".join(filter(None, [request.goal, request.context or "", request.desired_outcome or ""]))
        style = infer_plan_style(combined)
        track = infer_technical_track(combined)
        constraints = request.constraints or [
            "Available time",
            "Current skill level",
            "Need for a technically useful plan",
        ]

        analysis_lines = [
            "Make the end goal concrete enough that the stack, milestones, and deployment path can be chosen.",
            "Break the work into implementation phases so the plan maps cleanly to the available time window.",
            "Choose a practical first version, then add advanced features only after the core flow works.",
            f"Main planning style inferred from the request: {style}.",
            f"Technical track inferred from the request: {track}.",
            f"Limits or conditions to respect: {', '.join(constraints)}.",
        ]

        if research_output.output:
            analysis_lines.append(
                "Retrieved context suggests using phased delivery with regular review instead of trying to finish everything at once."
            )

        return AgentResult(
            agent=self.name,
            mission=self.mission,
            output=analysis_lines,
            metadata={"style": style, "track": track, "constraints": constraints},
        )
