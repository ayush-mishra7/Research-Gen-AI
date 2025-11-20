from groq import Groq
from ..utils import clean_text, format_section

MODEL_NAME = "llama-3.3-70b-versatile"

class ReportAgent:
    """
    Generates the final structured research report using the
    insights produced by the Reasoning Agent.
    Produces a clean, readable, section-wise research document.
    """

    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)

    def run(self, topic: str, reasoning_output: str) -> dict:
        reasoning_output = clean_text(reasoning_output)
        topic = clean_text(topic)

        prompt = f"""
        You are the REPORT GENERATION AGENT in a multi-agent research system.

        Topic: {topic}

        Using ONLY the reasoning output below, generate a full research report.
        Do NOT add new facts outside the reasoning.

        Reasoning Output:
        {reasoning_output}

        Your report MUST include the following sections:
        ---
        # Title
        Research Report on: {topic}

        # Executive Summary
        (2–3 lines summarizing the entire topic)

        # Introduction
        (Explain the topic simply and clearly)

        # Key Insights
        (List major insights, trends, patterns)

        # Comparative Analysis
        (Compare differing viewpoints or arguments)

        # Cause–Effect Relationships
        (Explain cause → effect reasoning)

        # Detailed Discussion
        (Elaborate in a structured format)

        # Conclusion
        (Clear and concise ending)

        # References
        (Use placeholder references derived from earlier agents)
        ---

        Produce clean, readable markdown.
        """

        response = self.client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}]
        )

        content = response.choices[0].message.content
        return {"final_report": content}
