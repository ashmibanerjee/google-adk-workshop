# Travel Planner AI

A production-ready AI travel planning agent built with **Google ADK (v2.x)**, **Gemini**, and **FastAPI** — demonstrated at the *From Agents to APIs: Building Production-Ready AI Systems in Python with Google ADK* workshop.

> Looking for the workshop starter template with TODO placeholders? Switch to the `main` branch (`git checkout main`).

---

## Stack

| Layer | Technology |
|---|---|
| Agent framework | [Google ADK](https://google.github.io/adk-docs/) (`google-adk >= 2.16.1`) |
| LLM | Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`) |
| API server | FastAPI + Uvicorn |
| Runtime | Python 3.11+ |
| Dependency management | [uv](https://docs.astral.sh/uv/) |

> **Model Selection Note:** `gemini-3.5-flash-lite` is configured by default for fast, reliable responses on the Google AI Studio free tier. You can switch to another available Gemini model (e.g., `gemini-flash-latest` or `gemini-3.8-flash`) or uncomment `tools=[google_search]` in `my_travel_planner/agent.py` if your key has Search grounding quota/billing enabled.

---

## Project Structure

```
google-adk/
├── my_travel_planner/
│   ├── __init__.py       # Exposes the agent module for ADK CLI & Web UI
│   ├── agent.py          # Root agent definition
│   └── .env              # API keys (not committed)
├── run.py                # Agent runner & session setup
├── api.py                # FastAPI endpoint
├── pyproject.toml        # Project dependencies
└── uv.lock               # Locked dependency versions
```

---

## Getting Started

### 1. Prerequisites

- **Python 3.11+**
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/) package manager:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Install Dependencies

Clone the repo and run:

```bash
uv sync
```

This creates a `.venv` virtual environment and installs all locked dependencies from `pyproject.toml` and `uv.lock`.

You can either prefix commands with `uv run` (shown below) or activate the virtual environment directly:

```bash
source .venv/bin/activate      # Mac / Linux
.venv\Scripts\activate         # Windows
```

---

### 3. Set Up Environment Variables

Create the `.env` file inside `my_travel_planner/`:

```bash
touch my_travel_planner/.env
```

**Option 1 — Google AI Studio API Key (Recommended for the workshop):**

```env
GOOGLE_API_KEY=your_gemini_api_key_here
GOOGLE_GENAI_USE_VERTEXAI=False
```

> Get your key from [Google AI Studio](https://aistudio.google.com/app/apikey).

**Option 2 — Google Cloud Vertex AI:**

```env
GOOGLE_GENAI_USE_VERTEXAI=True
GOOGLE_APPLICATION_CREDENTIALS=path/to/application_default_credentials.json
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=your-location
```

---

### 4. Run the FastAPI Server

```bash
uv run uvicorn api:app --reload
```

The server starts at **`http://localhost:8000`**.

- Interactive docs (Swagger UI): [http://localhost:8000/docs](http://localhost:8000/docs)

---

### 5. Query the Agent

**Using `curl`:**

```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "Best things to do in Paris in spring?"}'
```

**Example response:**

```json
{
  "query": "Best things to do in Paris in spring?",
  "response": "Paris in spring is magical! Here are some must-dos: ..."
}
```

---

### Other Ways to Run the Agent

**Run directly from the terminal (script only):**

```bash
uv run python run.py
```

**Interactive chat via the ADK CLI:**

```bash
uv run adk run my_travel_planner
```

**ADK Developer Web UI:**

```bash
uv run adk web --port 8000
```

Opens the built-in ADK Web UI at **`http://localhost:8000`** where you can select `my_travel_planner`, chat with the agent, and inspect events and traces.
