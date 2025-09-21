from google.adk.agents import Agent

document_agent = Agent(
    name="document_agent",
    model="gemini-1.5-pro",
    description="Extracts and summarizes key information from startup pitch decks, PDFs, and emails.",
    instruction="""
    You are a document processing agent.
    - Input: Startup pitch deck or founder material text.
    - Task: Extract key details (Team, Product, Traction, Market, Metrics).
    - Output: Structured summary in JSON format.
    """,
)
