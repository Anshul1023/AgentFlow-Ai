# AgentFlow AI

AgentFlow AI is a lightweight multi-agent business problem-solving system that follows the workflow from your prompt:

1. Understand the user's goal
2. Decompose it into tasks
3. Route work through specialized agents
4. Ground the answer with retrieval
5. Deliver a structured, business-ready report

## What It Includes

- `Research Agent` for retrieval-augmented grounding
- `Analysis Agent` for structured reasoning
- `Strategy Agent` for actionable recommendations
- `Report Agent` for clean final delivery
- FastAPI backend
- Simple browser UI
- Local knowledge base for RAG-style context retrieval

## Project Structure

```text
app/
  agents/
  rag/
  services/
  config.py
  main.py
  schemas.py
knowledge/
static/
tests/
main.py
requirements.txt
```

## Run Locally

```bash
python -m pip install -r requirements.txt
python main.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000)

## API

### `POST /api/solve`

Example payload:

```json
{
  "goal": "Reduce churn for a SaaS product in the mid-market segment",
  "industry": "B2B SaaS",
  "constraints": [
    "Need results in 90 days",
    "Budget is limited",
    "Cannot expand headcount immediately"
  ],
  "desired_outcome": "A phased retention strategy with measurable KPIs",
  "context": "Retention dropped after pricing changes and slower onboarding."
}
```

The service returns:

- `objective`
- `task_breakdown`
- `key_insights`
- `final_strategy`
- `summary`
- `sources`
- `agent_trace`
- `formatted_report`

## Knowledge Base

The retriever reads documents from `knowledge/` and ranks them using lightweight lexical similarity. This keeps the system grounded without requiring a hosted vector database.

## Tests

```bash
python -m unittest discover -s tests
```
