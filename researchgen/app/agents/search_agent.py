from groq import Groq
from ..utils import clean_text

MODEL_NAME = "llama-3.3-70b-versatile"   # Use your supported model

class SearchAgent:
    """
    Simulates a research search step using the LLM.
    Instead of live web browsing, it generates
    high-level relevant information based on the topic.
    """

    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)

    def run(self, topic: str) -> dict:
        topic = clean_text(topic)

        prompt = f"""
        You are the SEARCH AGENT in a multi-agent research system.

        Your task:
        - Generate high-level search-style findings about the topic
        - Include 5–7 key points
        - Include 3 hypothetical (but realistic) reference links
        - Do NOT generate deep analysis — only surface-level search results

        Topic: {topic}

        Return output in this format:
        ---
        FINDINGS:
        - point 1
        - point 2
        ...

        SOURCES:
        - link 1
        - link 2
        ...
        ---
        """

        response = self.client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}]
        )

        content = response.choices[0].message.content
        return {"search_output": content}
