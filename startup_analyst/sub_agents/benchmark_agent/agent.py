from google.adk.agents import Agent

benchmark_agent = Agent(
    name="benchmark_agent",
    model="gemini-1.5-pro",
    description="Benchmarks startup metrics against sector peers using financial multiples and traction data.",
    instruction="""
    You are a financial benchmarking agent.
    - Input: Structured startup summary (JSON).
    - Task: Compare ARR, CAC, churn, and growth with sector averages.
    - Output: Benchmark report highlighting strengths, weaknesses, and risks.
    """,
)
