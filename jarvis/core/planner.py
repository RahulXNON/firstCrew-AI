from crewai import Agent, Task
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

    async def analyze_intent(self, command: str) -> str:
        """Analyze user command to determine intent"""
        task = Task(
            description=f"Analyze this command and determine the primary intent: {command}",
            expected_output="Single word intent category (e.g., research, code, system, email, browser)",
            agent=self.agent
        )

        crew = Crew(agents=[self.agent], tasks=[task])
        result = crew.kickoff()
        return str(result).strip()

    async def create_subtasks(self, command: str, intent: str) -> list:
        """Create subtasks for the command"""
        task = Task(
            description=f"Break down this {intent} command into specific subtasks: {command}",
            expected_output="List of subtasks as bullet points",
            agent=self.agent
        )

        crew = Crew(agents=[self.agent], tasks=[task])
        result = crew.kickoff()
        return str(result).split('\n')