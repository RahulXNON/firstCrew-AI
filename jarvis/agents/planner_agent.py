from crewai import Agent
from crewai import LLM

class PlannerAgent:
    def __init__(self):
        self.llm = LLM(model="ollama/llama3:latest", base_url="http://localhost:11434")
        self.agent = Agent(
            role="Task Planner",
            goal="Break down user requests into executable subtasks",
            backstory="You are an expert at analyzing user intent and creating detailed task plans.",
            llm=self.llm
        )