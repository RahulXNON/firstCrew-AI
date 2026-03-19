from crewai import Agent
from crewai import LLM
from memory.memory_store import MemoryStore

class LearningAgent:
    def __init__(self, memory: MemoryStore):
        self.llm = LLM(model="ollama/llama3:latest", base_url="http://localhost:11434")
        self.memory = memory
        self.agent = Agent(
            role="Learning Specialist",
            goal="Analyze interactions and improve system performance",
            backstory="You are a learning expert who analyzes past interactions, identifies patterns, and suggests improvements.",
            llm=self.llm
        )

    async def analyze_and_improve(self):
        """Periodically analyze memory and suggest improvements"""
        # Get recent interactions
        interactions = await self.memory.get_recent_interactions()

        # Analyze patterns
        insights = await self._analyze_patterns(interactions)

        # Store insights
        await self.memory.store_insights(insights)

        return insights

    async def _analyze_patterns(self, interactions):
        """Analyze interaction patterns"""
        # This would use the agent to analyze data
        return "Analysis complete"