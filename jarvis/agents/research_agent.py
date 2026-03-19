from crewai import Agent
from crewai import LLM
from tools.browser_tools import BrowserTools

class ResearchAgent:
    def __init__(self):
        self.llm = LLM(model="ollama/llama3:latest", base_url="http://localhost:11434")
        self.agent = Agent(
            role="Research Specialist",
            goal="Gather and analyze information from various sources",
            backstory="You are a thorough researcher who can search the web, analyze documents, and synthesize information.",
            llm=self.llm,
            tools=[BrowserTools.search_web, BrowserTools.scrape_page]
        )