from google.adk.agents import Agent
from .sub_agents.document_agent.agent import document_agent
from .sub_agents.benchmark_agent.agent import benchmark_agent
from .sub_agents.notes_agent.agent import notes_agent

manager = Agent(
    name="manager",
    model="gemini-2.0-flash",
    description="Manager agent that orchestrates startup analysis.",
    instruction="""
    You are the manager agent responsible for orchestrating startup evaluation.
    
    Workflow:
    1. Delegate to document_agent to extract startup summary.
    2. Send the result to benchmark_agent for peer comparison.
    3. Send both summary and benchmarks to notes_agent to generate deal notes.
    4. Return final investor-ready deal note.

    Always ensure flow = document_agent → benchmark_agent → notes_agent.
    """,
    sub_agents=[document_agent, benchmark_agent, notes_agent],
)
