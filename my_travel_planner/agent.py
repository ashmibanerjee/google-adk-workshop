from google.adk.agents import Agent
# Optional (requires Google Search grounding quota / billing):
# from google.adk.tools import google_search


def get_root_agent() -> Agent:
    """Workshop TODO: construct and return the root travel planner Agent."""
    raise NotImplementedError(
        "Implement get_root_agent() by instantiating google.adk.agents.Agent with your model "
        "(e.g. 'gemini-3.5-flash-lite' or 'gemini-flash-latest'), description, instruction, "
        "and optional tools (e.g. tools=[google_search])."
    )


# Workshop TODO: expose root_agent once get_root_agent() is implemented (required for `adk web` and `adk run`).
# root_agent = get_root_agent()
