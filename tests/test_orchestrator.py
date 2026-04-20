import unittest

from app.schemas import SolveRequest
from app.services.orchestrator import AgentFlowOrchestrator


class AgentFlowOrchestratorTests(unittest.TestCase):
    def test_returns_prompt_aligned_sections(self) -> None:
        orchestrator = AgentFlowOrchestrator()
        response = orchestrator.solve(
            SolveRequest(
                goal="Reduce churn for our mid-market SaaS customers after a pricing change.",
                industry="B2B SaaS",
                constraints=["Need results in 90 days", "Cannot add headcount immediately"],
                desired_outcome="A retention strategy with measurable KPIs",
                context="Onboarding friction and pricing confusion appear to be increasing churn.",
            )
        )

        self.assertTrue(response.objective)
        self.assertTrue(response.simple_idea)
        self.assertGreaterEqual(len(response.simple_steps), 3)
        self.assertGreaterEqual(len(response.task_breakdown), 4)
        self.assertGreaterEqual(len(response.key_insights), 3)
        self.assertGreaterEqual(len(response.final_strategy), 4)
        self.assertIn("Objective", response.formatted_report)
        self.assertEqual(len(response.agent_trace), 4)

    def test_builds_generic_study_plan_without_business_jargon(self) -> None:
        orchestrator = AgentFlowOrchestrator()
        response = orchestrator.solve(
            SolveRequest(
                goal="I want a plan to complete my biology subject in 30 days.",
                desired_outcome="A daily study plan",
                duration_value=30,
                duration_unit="days",
            )
        )

        self.assertIn("biology", response.simple_idea.lower())
        self.assertTrue(any("study" in step.lower() or "topic" in step.lower() or "chapter" in step.lower() for step in response.simple_steps))
        self.assertNotIn("revenue", response.simple_idea.lower())
        self.assertNotIn("business", response.summary.lower())

    def test_builds_technical_python_plan(self) -> None:
        orchestrator = AgentFlowOrchestrator()
        response = orchestrator.solve(
            SolveRequest(
                goal="I want to learn Python and LLM development.",
                duration_value=30,
                duration_unit="days",
            )
        )

        self.assertEqual(response.timeline_label, "30 days")
        self.assertTrue(any("pandas" in step.lower() or "llm" in step.lower() or "api" in step.lower() for step in response.simple_steps))
        self.assertTrue(any("pytest" in item.lower() or "venv" in item.lower() for item in response.technical_recommendations))


if __name__ == "__main__":
    unittest.main()
