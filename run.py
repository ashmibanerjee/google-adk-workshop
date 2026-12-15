import asyncio
from pathlib import Path
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types  # For creating message Content/Parts

load_dotenv(Path(__file__).parent / "my_travel_planner" / ".env")  # Load environment variables from the .env file

from my_travel_planner.agent import get_root_agent

APP_NAME = "my_travel_planner"
USER_ID = "user_1"
SESSION_ID = "session_001"


async def setup_session_and_runner(root_agent: Agent | None = None, session_id: str = SESSION_ID):
    """Workshop TODO: set up the InMemorySessionService and Runner instances."""
    raise NotImplementedError(
        "Instantiate InMemorySessionService, create a session, and return the session along with a Runner bound to "
        "your root agent."
    )


async def call_agent_async(query: str, root_agent: Agent | None = None, session_id: str = SESSION_ID) -> str:
    """Workshop TODO: send the user's query to the runner and capture the final response."""
    raise NotImplementedError(
        "Create a google.genai.types.Content payload, run it inside `async with runner:` using runner.run_async(), "
        "consume the full event stream, and collect the final response text from event.is_final_response()."
    )


async def run_agent_pipeline(query: str) -> str:
    """Workshop TODO: orchestrate the call by wiring up the root agent and async runner helper."""
    raise NotImplementedError(
        "Call get_root_agent(), pass it into call_agent_async(), and return the text you receive back."
    )


if __name__ == "__main__":
    user_query = (
        "I'm planning a trip to Paris in the spring. What are some must-see attractions and local events "
        "during that time?"
    )
    asyncio.run(run_agent_pipeline(query=user_query))
