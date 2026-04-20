from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class AgentResult:
    agent: str
    mission: str
    output: list[str]
    metadata: dict = field(default_factory=dict)


class BaseAgent:
    name = "Base Agent"
    mission = "Complete the assigned task."

    def run(self, *args, **kwargs) -> AgentResult:
        raise NotImplementedError
