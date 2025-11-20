from groq import Groq
from ..utils import clean_text, format_section

MODEL_NAME = "llama-3.3-70b-versatile"

class ExtractionAgent:
    """
    Extracts structured research information from
    the SearchAgent output.
    """

    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)

    def run(self, search_output: str) -> dict:
        search_output = clean_text(search_output)

        prompt = f"""
        You are the EXTRACTION AGENT in a multi-agent research system.

        Your goals:
        - Extract key facts
        - Extract definitions of important terms
        - Extract entities (organizations, places, keywords)
        - Extract timelines or historical context
        - Extract any strong arguments or contrasting viewpoints

        Use ONLY the information below:
        {search_output}

        Return the output in this format:
        ---
        FACTS:
        - fact 1
        - fact 2

        DEFINITIONS:
        - term: definition

        ENTITIES:
        - entity 1
        - entity 2

        ARGUMENTS:
        - argument 1
        - argument 2

        TIMELINES:
        - timeline event 1
        - timeline event 2
        ---
        """

        response = self.client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}]
        )

        content = response.choices[0].message.content
        return {"extracted_data": content}
