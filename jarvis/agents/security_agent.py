from crewai import Agent
from crewai import LLM

class SecurityAgent:
    def __init__(self):
        self.llm = LLM(model="ollama/llama3:latest", base_url="http://localhost:11434")
        self.agent = Agent(
            role="Security Specialist",
            goal="Ensure safe and secure operations",
            backstory="You are a security expert who reviews actions for safety and compliance.",
            llm=self.llm
        )