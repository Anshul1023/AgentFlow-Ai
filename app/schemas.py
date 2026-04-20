from __future__ import annotations

from typing import Any
from pydantic import BaseModel, Field


class SolveRequest(BaseModel):
    goal: str = Field(..., min_length=10, description="Business problem or objective.")
    industry: str | None = Field(default=None, description="Industry or market context.")
    constraints: list[str] = Field(default_factory=list, description="Known constraints.")
    desired_outcome: str | None = Field(
        default=None,
        description="What the user wants the system to produce.",
    )
    context: str | None = Field(default=None, description="Supporting business context.")
    assumptions: list[str] = Field(
        default_factory=list,
        description="Optional assumptions supplied by the user.",
    )
    duration_value: int | None = Field(default=None, ge=1, le=365, description="How long the user wants the plan to take.")
    duration_unit: str = Field(default="days", description="Time unit for the plan, such as days, weeks, or months.")
    top_k: int = Field(default=3, ge=1, le=5, description="Number of documents to retrieve.")


class RetrievedSource(BaseModel):
    source: str
    title: str
    score: float
    excerpt: str


class AgentTrace(BaseModel):
    agent: str
    mission: str
    output: list[str]
    metadata: dict[str, Any] = Field(default_factory=dict)


class SolveResponse(BaseModel):
    timeline_label: str
    simple_idea: str
    simple_steps: list[str]
    technical_recommendations: list[str]
    watchouts: list[str]
    objective: str
    task_breakdown: list[str]
    key_insights: list[str]
    final_strategy: list[str]
    summary: str
    assumptions: list[str]
    sources: list[RetrievedSource]
    agent_trace: list[AgentTrace]
    formatted_report: str
