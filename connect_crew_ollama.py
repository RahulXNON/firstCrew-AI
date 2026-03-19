import os
os.environ["OPENAI_API_KEY"] = "dummy"

from crewai import Agent, Task, Crew, LLM

# Initialize the LLM using Ollama via OpenAI-compatible API
llm = LLM(
    model="llama3:latest",
    base_url="http://localhost:11434/v1"
)

# Create an agent
agent = Agent(
    role="Researcher",
    goal="Answer questions accurately",
    backstory="You are a knowledgeable researcher.",
    llm=llm
)

# Create a task
task = Task(
    description="What is the capital of France?",
    expected_output="A short answer with the capital city.",
    agent=agent
)

# Create a crew
crew = Crew(
    agents=[agent],
    tasks=[task]
)

# Run the crew
result = crew.kickoff()
print(result)