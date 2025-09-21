from google.adk.agents import Agent

notes_agent = Agent(
    name="notes_agent",
    model="gemini-1.5-pro",
    description="Generates concise, investor-style deal notes.",
    instruction="""
    You are a deal notes generator agent.
    - Input: Startup summary + benchmark report.
    - Task: Write an investor-ready note.
    - Format:
        - Team
        - Product
        - Traction
        - Market
        - Benchmarks
        - Risks
        - Recommendation (Invest / Watch / Pass)
    """,
)
