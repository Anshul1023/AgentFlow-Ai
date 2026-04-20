from __future__ import annotations

from app.agents.base import AgentResult, BaseAgent
from app.schemas import SolveRequest


def _clean_goal(goal: str) -> str:
    return goal.strip().rstrip(".")


def _timeline_label(request: SolveRequest) -> str:
    if request.duration_value:
        return f"{request.duration_value} {request.duration_unit}"
    return "a flexible timeline"


class StrategyAgent(BaseAgent):
    name = "Strategy Agent"
    mission = "Turn the goal into a deep, practical, timeline-based plan."

    def run(self, request: SolveRequest, style: str, track: str, constraints: list[str]) -> AgentResult:
        goal = _clean_goal(request.goal)
        timeline = _timeline_label(request)
        steps, recommendations = self._generate_plan(goal, timeline, style, track)

        if constraints:
            steps.append(f"Final check: keep the plan realistic around these limits: {', '.join(constraints)}.")

        return AgentResult(
            agent=self.name,
            mission=self.mission,
            output=steps,
            metadata={"style": style, "track": track, "technical_recommendations": recommendations},
        )

    def _generate_plan(self, goal: str, timeline: str, style: str, track: str) -> tuple[list[str], list[str]]:
        if track == "learn_python":
            return (
                [
                    f"Phase 1 for {timeline}: cover Python basics deeply: variables, data types, conditions, loops, functions, modules, file handling, and error handling.",
                    "Phase 2: move into practical Python: OOP, virtual environments, pip, APIs, JSON, and working with project structure.",
                    "Phase 3: add useful libraries: NumPy for arrays, pandas for tabular data, matplotlib or seaborn for charts, and requests for API work.",
                    "Phase 4: build mini projects such as a CLI tool, a small API script, a data-cleaning task, and one automation script.",
                    "Final stretch: if AI is part of the goal, learn how to call LLM APIs, structure prompts, parse JSON outputs, and build a small retrieval or chatbot project.",
                ],
                [
                    "Use Python 3.12+ with `venv`.",
                    "Use VS Code, `black`, `ruff`, and `pytest`.",
                    "For data work, prioritize pandas and NumPy.",
                    "For AI work, learn APIs before jumping into full frameworks.",
                ],
            )

        if track == "build_ecommerce":
            return (
                [
                    f"Phase 1 for {timeline}: define MVP scope: product catalog, auth, cart, checkout, orders, admin basics, and payment flow.",
                    "Phase 2: build the frontend with Next.js or React, using Tailwind CSS and a component system for product pages, cart, and checkout UI.",
                    "Phase 3: build the backend with FastAPI or Node/NestJS, plus PostgreSQL for products, users, orders, and inventory.",
                    "Phase 4: integrate Stripe for payments, add auth with Clerk or Supabase Auth, and connect image/media storage.",
                    "Phase 5: deploy frontend to Vercel, backend to Railway/Render/Fly.io, database to Neon/Supabase, then add analytics, email, and caching.",
                ],
                [
                    "Frontend: Next.js is the better default if you want SEO and easier deployment.",
                    "Backend: FastAPI is strong if you want Python and clean APIs; NestJS is great if you prefer TypeScript end to end.",
                    "Database: PostgreSQL over MongoDB for e-commerce because orders and inventory are relational.",
                    "Payments: Stripe first, not custom payment logic.",
                ],
            )

        if track == "build_mobile_app":
            return (
                [
                    f"Phase 1 for {timeline}: define the fitness app MVP: onboarding, workout plans, progress tracking, reminders, profile, and analytics.",
                    "Phase 2: build the mobile frontend using React Native with Expo for faster development, or Flutter if you want one strongly structured cross-platform codebase.",
                    "Phase 3: build backend APIs with FastAPI, add PostgreSQL for users/workouts/progress, and add auth using Supabase Auth or Firebase Auth.",
                    "Phase 4: add AI features only where they matter, such as personalized workout suggestions, habit nudges, or nutrition guidance using an LLM API plus structured prompts.",
                    "Phase 5: test on real devices, then deploy with Expo EAS or app stores, and host backend on Railway/Render/Fly.io with monitoring and crash reporting.",
                ],
                [
                    "Use React Native + Expo if speed matters.",
                    "Use FastAPI + PostgreSQL for a clean Python backend.",
                    "Use Supabase if you want auth, database, and storage faster.",
                    "Use AI for recommendations, not for core tracking logic.",
                ],
            )

        if track == "build_ai":
            return (
                [
                    f"Phase 1 for {timeline}: define the exact AI flow: input, prompt, tools, outputs, guardrails, and what the user should get at the end.",
                    "Phase 2: build a normal product first: frontend, backend API, database, auth, and logging before adding advanced agent logic.",
                    "Phase 3: integrate the LLM with clear prompts, structured outputs, retries, and validation instead of raw free-text responses.",
                    "Phase 4: if the app needs memory or knowledge, add retrieval with embeddings, chunking, metadata filters, and a vector store.",
                    "Phase 5: deploy with observability: token usage tracking, latency logging, prompt versioning, and fallback handling for model failures.",
                ],
                [
                    "Use a standard app stack plus AI, not AI-only architecture.",
                    "Prefer structured outputs and schema validation.",
                    "Use RAG only if the app truly needs outside knowledge.",
                    "Track prompt versions and model costs from the start.",
                ],
            )

        if track == "build_web":
            return (
                [
                    f"Phase 1 for {timeline}: define the main user flow, required pages, data model, and which features are MVP versus later.",
                    "Phase 2: build frontend with Next.js or React for the UI, routing, forms, and reusable components.",
                    "Phase 3: build APIs with FastAPI or Node, connect PostgreSQL, and add authentication if users need accounts.",
                    "Phase 4: test the full flow end to end, including forms, validation, loading states, and error handling.",
                    "Phase 5: deploy frontend to Vercel and backend/database to a managed host, then add analytics, monitoring, and SEO if relevant.",
                ],
                [
                    "Use Next.js if you want one strong full-stack frontend choice.",
                    "Use FastAPI if you prefer Python APIs.",
                    "Use PostgreSQL unless there is a strong reason not to.",
                    "Deploy early and test the real hosted version, not only local.",
                ],
            )

        if style == "learning":
            return (
                [
                    f"Split {timeline} into learning blocks with a clear target for each block.",
                    "Use a sequence of fundamentals, practice, projects, and revision instead of only reading theory.",
                    "Add one small applied project after each major topic so the learning becomes practical quickly.",
                    "Track weak areas and repeat them using recall, quizzes, or implementation work.",
                    "Finish with one portfolio-ready project or final revision round depending on the subject.",
                ],
                [
                    "Use projects and practice, not passive study only.",
                    "Time-block revision into the plan from the start.",
                ],
            )

        return (
            [
                f"Break the goal into phases across {timeline} instead of treating it like one large task.",
                "Start with scope, then tools/skills, then implementation or practice, then review and improvement.",
                "Keep the early phase focused on the smallest useful result you can complete.",
                "Use regular checkpoints to see what is working and what needs to change.",
                "End with one concrete deliverable, proof of progress, or final test.",
            ],
            [
                "Choose tools that reduce complexity early.",
                "Do not overbuild the first version.",
            ],
        )
