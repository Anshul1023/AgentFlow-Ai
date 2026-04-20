from __future__ import annotations

from app.agents.base import AgentResult, BaseAgent


class ReportAgent(BaseAgent):
    name = "Report Agent"
    mission = "Compile the final deliverable in the required structure."

    def run(
        self,
        objective: str,
        task_breakdown: list[str],
        key_insights: list[str],
        final_strategy: list[str],
        summary: str,
    ) -> AgentResult:
        sections = [
            "# Objective",
            objective,
            "",
            "# Task Breakdown",
            *[f"- {item}" for item in task_breakdown],
            "",
            "# Key Insights (RAG + Analysis)",
            *[f"- {item}" for item in key_insights],
            "",
            "# Final Strategy / Solution",
            *[f"- {item}" for item in final_strategy],
            "",
            "# Summary",
            summary,
        ]

        return AgentResult(
            agent=self.name,
            mission=self.mission,
            output=["Compiled final structured report."],
            metadata={"formatted_report": "\n".join(sections)},
        )
