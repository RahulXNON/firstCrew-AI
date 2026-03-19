import asyncio
from crewai import Crew, Task
from agents.planner_agent import PlannerAgent
from agents.research_agent import ResearchAgent
from agents.developer_agent import DeveloperAgent
from agents.system_agent import SystemAgent
from agents.email_agent import EmailAgent
from agents.browser_agent import BrowserAgent
from agents.learning_agent import LearningAgent
from agents.security_agent import SecurityAgent
from memory.memory_store import MemoryStore

class Brain:
    def __init__(self):
        self.planner = PlannerAgent()
        self.research = ResearchAgent()
        self.developer = DeveloperAgent()
        self.system = SystemAgent()
        self.email = EmailAgent()
        self.browser = BrowserAgent()
        self.learning = LearningAgent()
        self.security = SecurityAgent()

    async def process_command(self, command: str, permissions, memory: MemoryStore) -> str:
        """Process user command through agent crew"""
        try:
            # Get intent from planner
            intent = await self.planner.analyze_intent(command)

            # Create appropriate crew based on intent
            crew = self._create_crew_for_intent(intent)

            # Create main task
            main_task = Task(
                description=f"Execute user command: {command}",
                expected_output="Completed task with results",
                agent=self.planner.agent
            )

            # Add subtasks based on intent
            subtasks = await self._break_into_subtasks(command, intent)
            crew.tasks = [main_task] + subtasks

            # Check permissions for critical actions
            if self._requires_permission(intent):
                approved = await permissions.request_approval(f"Execute {intent} task: {command}")
                if not approved:
                    return "Task cancelled - permission denied"

            # Execute crew
            result = crew.kickoff()

            # Store learning
            await memory.store_task(command, result)

            return str(result)

        except Exception as e:
            return f"Error processing command: {str(e)}"

    def _create_crew_for_intent(self, intent: str) -> Crew:
        """Create crew based on command intent"""
        agents = [self.planner.agent]

        if "research" in intent.lower():
            agents.append(self.research.agent)
        if "code" in intent.lower() or "debug" in intent.lower():
            agents.append(self.developer.agent)
        if "system" in intent.lower() or "file" in intent.lower():
            agents.append(self.system.agent)
        if "email" in intent.lower():
            agents.append(self.email.agent)
        if "browser" in intent.lower() or "web" in intent.lower():
            agents.append(self.browser.agent)
        if "learn" in intent.lower():
            agents.append(self.learning.agent)
        if "security" in intent.lower():
            agents.append(self.security.agent)

        return Crew(agents=agents, tasks=[])

    async def _break_into_subtasks(self, command: str, intent: str) -> list:
        """Break command into subtasks"""
        # This would use the planner agent to decompose
        return []

    def _requires_permission(self, intent: str) -> bool:
        """Check if intent requires permission"""
        critical_intents = ["system", "install", "delete", "email", "network"]
        return any(word in intent.lower() for word in critical_intents)