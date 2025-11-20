from groq import Groq
from ..utils import clean_text, format_section

MODEL_NAME = "llama-3.3-70b-versatile"

class ReasoningAgent:
    """
    Performs deeper reasoning, comparative analysis, trend evaluation,
    and high-level insight generation based on extracted research data.
    """

    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)

    def run(self, extracted_data: str) -> dict:
        extracted_data = clean_text(extracted_data)

        prompt = f"""
        You are the REASONING AGENT in a multi-agent research system.

        Your job:
        - Interpret and analyze the extracted data
        - Make logical inferences
        - Identify patterns, trends, and connections
        - Create a deeper understanding of the topic
        - Generate meaningful insights
        - Compare viewpoints if contrasting arguments exist
        - Provide cause–effect reasoning where relevant

        Use ONLY the extracted data below:
        {extracted_data}

        Return the output in the following structure:
        ---
        ANALYSIS:
        - insight 1
        - insight 2

        COMPARATIVE REASONING:
        - comparison 1
        - comparison 2

        CAUSE_EFFECT:
        - cause → effect explanation

        KEY TAKEAWAYS:
        - takeaway 1
        - takeaway 2
        ---
        """

        response = self.client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}]
        )

        content = response.choices[0].message.content
        return {"reasoning_output": content}
