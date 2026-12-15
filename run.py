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
    # Setup SessionService and Runner for execution
    agent = root_agent or get_root_agent()
    session_service = InMemorySessionService()
    session = await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=session_id,
    )
    runner = Runner(agent=agent, app_name=APP_NAME, session_service=session_service)
    return session, runner


async def call_agent_async(query: str, root_agent: Agent | None = None, session_id: str = SESSION_ID) -> str:
    content = types.Content(role="user", parts=[types.Part(text=query)])
    session, runner = await setup_session_and_runner(root_agent=root_agent, session_id=session_id)
    final_response_text = "No response received."

    async with runner:
        async for event in runner.run_async(
            user_id=USER_ID,
            session_id=session.id,
            new_message=content,
        ):
            # Key Concept: is_final_response() marks the concluding message for the turn.
            # Consume the full event stream (avoid breaking early) so ADK 2.x completes cleanly.
            if event.is_final_response():
                if event.content and event.content.parts:
                    text_parts = [
                        part.text
                        for part in event.content.parts
                        if part.text and not getattr(part, "thought", False)
                    ]
                    if text_parts:
                        final_response_text = "".join(text_parts)
                elif event.actions and event.actions.escalate:
                    final_response_text = f"Agent escalated: {event.error_message or 'No specific message.'}"

    print(f"<<< Agent Response: {final_response_text}")
    return final_response_text


async def run_agent_pipeline(query: str) -> str:
    root_agent = get_root_agent()
    return await call_agent_async(query=query, root_agent=root_agent, session_id=SESSION_ID)


if __name__ == "__main__":
    user_query = (
        "I'm planning a trip to Paris in the spring. What are some must-see attractions and local events "
        "during that time?"
    )
    asyncio.run(run_agent_pipeline(query=user_query))
