import os
from google.cloud import vision, aiplatform
from google.adk.agents import Agent
from google.adk.tools import BaseTool

# ----------------------------
# Initialize GCP clients
# ----------------------------
PROJECT_ID = os.getenv("GCP_PROJECT")
REGION = os.getenv("GCP_REGION", "us-central1")

if not PROJECT_ID:
    raise ValueError("GCP_PROJECT environment variable must be set.")

aiplatform.init(project=PROJECT_ID, location=REGION)
VISION_CLIENT = vision.ImageAnnotatorClient()


# ----------------------------
# Helper functions
# ----------------------------
def extract_text(file_path: str) -> str:
    """Extracts text from a PDF or image using Cloud Vision OCR."""
    with open(file_path, "rb") as f:
        content = f.read()
    image = vision.Image(content=content)
    response = VISION_CLIENT.document_text_detection(image=image)
    return response.full_text_annotation.text


def analyze_text(text: str) -> dict:
    """Analyzes text and returns structured deal notes (placeholder logic)."""
    return {
        "summary": "Promising startup with strong traction",
        "metrics": {
            "revenue": ">$1M ARR",
            "team_size": 12,
            "growth_rate": "50% YoY",
        },
        "benchmarks": {
            "sector_avg_revenue": ">$800k",
            "team_size_avg": 10,
        },
        "risk_flags": ["High churn rate in beta users"],
        "recommendation": "Consider for early-stage investment",
    }


# ----------------------------
# Define your Tool
# ----------------------------
class GetDealNotesTool(BaseTool):
    def __init__(self):
        super().__init__(
            name="get_deal_notes_from_document",
            description="Extracts text from a document and returns structured deal notes."
        )

    def call(self, file_path: str):
        text = extract_text(file_path)
        return analyze_text(text)


# ----------------------------
# Define your Agent
# ----------------------------
root_agent = Agent(
    name="document_processing_agent",
    model="gemini-2.0-flash",
    description="Processes startup documents and generates structured deal notes.",
    instruction="""
    You are an AI agent that takes a PDF or image of a startup document, extracts text,
    analyzes it, and produces structured deal notes including metrics, benchmarks, risks,
    and recommendations.
    """,
    tools=[GetDealNotesTool()]  # Must be a list of BaseTool instances
)
