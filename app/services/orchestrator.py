from __future__ import annotations

from app.agents.analysis import AnalysisAgent
from app.agents.report import ReportAgent
from app.agents.research import ResearchAgent
from app.agents.strategy import StrategyAgent
from app.config import KNOWLEDGE_DIR
from app.rag.retriever import SimpleRetriever
from app.schemas import AgentTrace, SolveRequest, SolveResponse


class AgentFlowOrchestrator:
    def __init__(self) -> None:
        retriever = SimpleRetriever(KNOWLEDGE_DIR)
        self.research_agent = ResearchAgent(retriever)
        self.analysis_agent = AnalysisAgent()
        self.strategy_agent = StrategyAgent()
        self.report_agent = ReportAgent()

    def solve(self, request: SolveRequest) -> SolveResponse:
        objective = self._build_objective(request)
        task_breakdown = self._build_task_breakdown(request)

        research_result = self.research_agent.run(request)
        analysis_result = self.analysis_agent.run(request, research_result)
        style = analysis_result.metadata["style"]
        track = analysis_result.metadata["track"]
        constraints = analysis_result.metadata["constraints"]
        strategy_result = self.strategy_agent.run(request, style, track, constraints)

        assumptions = list(dict.fromkeys([*request.assumptions, *research_result.metadata.get("assumptions", [])]))
        key_insights = self._build_key_insights(research_result.output, analysis_result.output)
        final_strategy = strategy_result.output
        summary = self._build_summary(request)
        timeline_label = self._build_timeline_label(request)
        simple_idea = self._build_simple_idea(request, style, timeline_label)
        simple_steps = self._build_simple_steps(final_strategy)
        watchouts = self._build_watchouts(constraints, assumptions)
        technical_recommendations = strategy_result.metadata.get("technical_recommendations", [])

        report_result = self.report_agent.run(
            objective=objective,
            task_breakdown=task_breakdown,
            key_insights=key_insights,
            final_strategy=final_strategy,
            summary=summary,
        )

        return SolveResponse(
            timeline_label=timeline_label,
            simple_idea=simple_idea,
            simple_steps=simple_steps,
            technical_recommendations=technical_recommendations,
            watchouts=watchouts,
            objective=objective,
            task_breakdown=task_breakdown,
            key_insights=key_insights,
            final_strategy=final_strategy,
            summary=summary,
            assumptions=assumptions,
            sources=research_result.metadata["sources"],
            agent_trace=[
                self._to_trace(research_result),
                self._to_trace(analysis_result),
                self._to_trace(strategy_result),
                self._to_trace(report_result),
            ],
            formatted_report=report_result.metadata["formatted_report"],
        )

    def _build_objective(self, request: SolveRequest) -> str:
        objective = request.goal.strip().rstrip(".")
        if request.industry:
            return f"{objective}. Context: {request.industry}."
        return objective

    def _build_task_breakdown(self, request: SolveRequest) -> list[str]:
        breakdown = [
            "Understand exactly what the user wants to achieve.",
            "Pull useful planning context from the local knowledge base.",
            "Turn the goal into clear steps that feel doable in order.",
            "Keep the plan realistic by respecting limits and review points.",
        ]
        if request.constraints:
            breakdown.append(f"Respect these limits: {', '.join(request.constraints)}.")
        return breakdown

    def _build_key_insights(self, research_output: list[str], analysis_output: list[str]) -> list[str]:
        insights = []
        insights.extend(research_output[:3])
        insights.extend(analysis_output[:3])
        return insights

    def _build_summary(self, request: SolveRequest) -> str:
        return (
            "This plan is designed to go beyond generic advice by choosing an approach, stack, and execution order that fit the goal and timeline."
        )

    def _build_timeline_label(self, request: SolveRequest) -> str:
        if request.duration_value:
            return f"{request.duration_value} {request.duration_unit}"
        return "your available timeframe"

    def _build_simple_idea(self, request: SolveRequest, style: str, timeline_label: str) -> str:
        goal = request.goal.strip().rstrip(".")
        ideas = {
            "learning": f"For '{goal}', the plan is organized across {timeline_label} so you learn fundamentals first, then tools, then practical project work.",
            "building": f"For '{goal}', the plan is organized across {timeline_label} with stack selection, core implementation, testing, and deployment.",
            "improvement": f"For '{goal}', the plan is organized across {timeline_label} with measurable routines, tracking, and progressive improvement.",
            "organization": f"For '{goal}', the plan is organized across {timeline_label} with clear priorities, scheduling, and review checkpoints.",
            "general": f"For '{goal}', the plan is organized across {timeline_label} with phased steps, concrete outputs, and room for iteration.",
        }
        return ideas.get(style, ideas["general"])

    def _build_simple_steps(self, final_strategy: list[str]) -> list[str]:
        return [item.rstrip(".") + "." for item in final_strategy[:5]]

    def _build_watchouts(self, constraints: list[str], assumptions: list[str]) -> list[str]:
        watchouts = [f"Keep this in mind: {constraint}." for constraint in constraints[:3]]
        watchouts.extend(f"Assumption used: {assumption}" for assumption in assumptions[:2])
        if not watchouts:
            watchouts.append("Do not try to do everything at once. Prioritize the core deliverable first.")
        return watchouts

    def _to_trace(self, result) -> AgentTrace:
        return AgentTrace(
            agent=result.agent,
            mission=result.mission,
            output=result.output,
            metadata=result.metadata,
        )
