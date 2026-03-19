from crewai import Agent
from crewai import LLM
from tools.browser_tools import BrowserTools

class BrowserAgent:
    def __init__(self):
        self.llm = LLM(model="ollama/llama3:latest", base_url="http://localhost:11434")
        self.agent = Agent(
            role="Web Browser Specialist",
            goal="Automate web browsing and data collection",
            backstory="You are a web automation expert who can search, navigate, fill forms, and extract information from websites.",
            llm=self.llm,
            tools=[BrowserTools.search_web, BrowserTools.automate_form, BrowserTools.extract_data]
        )