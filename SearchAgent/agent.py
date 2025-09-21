"""A simple agent that uses the google_search tool."""

from google.adk.agents import Agent
from google.adk.tools import google_search
from .prompt import INSTRUCTIONS

search_agent = Agent(
    model='gemini-2.5-flash',
    description="This is the Search agent that will search for the organization's background and compare with competitors",
    name='SearchAgent',
    instruction=INSTRUCTIONS,
    tools=[google_search],
)
