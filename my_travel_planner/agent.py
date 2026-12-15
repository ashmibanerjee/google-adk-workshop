from google.adk.agents import Agent
# Optional (requires Google Search grounding quota / billing):
# from google.adk.tools import google_search


def get_root_agent() -> Agent:
    # The Root Agent (The "Brain")
    travel_planner = Agent(
        name="travel_planner",
        model="gemini-3.5-flash-lite",
        description="A comprehensive travel planning assistant.",
        instruction="""You are a world-class travel planner.
        Recommend places to visit based on the user's query.""",
        # tools=[google_search],
    )
    return travel_planner


root_agent = get_root_agent()
