from crewai import Agent
from crewai import LLM
from tools.code_tools import CodeTools

class DeveloperAgent:
    def __init__(self):
        self.llm = LLM(model="ollama/deepseek-coder:latest", base_url="http://localhost:11434")
        self.agent = Agent(
            role="Code Developer",
            goal="Write, debug, and improve code",
            backstory="You are an expert programmer who can analyze codebases, generate code, debug issues, and explain solutions.",
            llm=self.llm,
            tools=[CodeTools.analyze_code, CodeTools.run_tests, CodeTools.debug_code]
        )