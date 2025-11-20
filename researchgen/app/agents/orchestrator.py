from .search_agent import SearchAgent
from .extraction_agent import ExtractionAgent
from .reasoning_agent import ReasoningAgent
from .report_agent import ReportAgent

class Orchestrator:
    """
    Coordinates all agents end-to-end:
    1. Search Agent
    2. Extraction Agent
    3. Reasoning Agent
    4. Report Agent

    Returns a unified output containing:
    - summary
    - full report
    - sources
    """

    def __init__(self, api_key: str):
        self.search_agent = SearchAgent(api_key)
        self.extraction_agent = ExtractionAgent(api_key)
        self.reasoning_agent = ReasoningAgent(api_key)
        self.report_agent = ReportAgent(api_key)

    def run(self, topic: str, depth: str = "standard") -> dict:
        """
        Execute multi-agent pipeline step-by-step.
        """

        # SEARCH PHASE
        search_result = self.search_agent.run(topic)
        search_output = search_result["search_output"]

        # Extract sources for final report
        sources = []
        for line in search_output.split("\n"):
            if line.strip().startswith("- http"):
                sources.append(line.strip("- ").strip())

        # EXTRACTION PHASE
        extraction_result = self.extraction_agent.run(search_output)
        extraction_output = extraction_result["extracted_data"]

        # REASONING PHASE
        reasoning_result = self.reasoning_agent.run(extraction_output)
        reasoning_output = reasoning_result["reasoning_output"]

        # REPORT GENERATION PHASE
        final_report = self.report_agent.run(topic, reasoning_output)["final_report"]

        # SHORT SUMMARY (produced from reasoning insights)
        summary = self._make_summary(reasoning_output)

        return {
            "summary": summary,
            "report": final_report,
            "sources": sources
        }

    def _make_summary(self, reasoning_output: str) -> str:
        """
        Creates a simple 2–3 line summary from the reasoning agent output.
        """
        summary_prompt = f"""
        Summarize the following reasoning output in 3–4 lines:

        {reasoning_output}
        """

        # Using the same model via SearchAgent's Groq client
        response = self.search_agent.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": summary_prompt}]
        )

        return response.choices[0].message.content
