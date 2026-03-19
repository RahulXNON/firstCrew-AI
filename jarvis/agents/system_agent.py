from crewai import Agent
from crewai import LLM
from tools.system_tools import SystemTools

class SystemAgent:
    def __init__(self):
        self.llm = LLM(model="ollama/llama3:latest", base_url="http://localhost:11434")
        self.agent = Agent(
            role="System Administrator",
            goal="Manage system resources and execute system commands",
            backstory="You are a system expert who can monitor resources, run commands, manage files, and maintain system health.",
            llm=self.llm,
            tools=[SystemTools.run_command, SystemTools.monitor_resources, SystemTools.manage_files]
        )