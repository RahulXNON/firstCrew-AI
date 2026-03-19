import os
# Some libraries expect an API key even when using a local Ollama server.
# Using a dummy key is fine when talking to a local OpenAI-compatible endpoint.
os.environ["OPENAI_API_KEY"] = "dummy"

from crewai import Agent, Task, Crew, LLM

# Initialize the LLM using Ollama via LiteLLM (recommended for Ollama provider).
# NOTE: Ollama's LiteLLM provider expects the base URL to be the server root.
# (litellm will append the correct `api/generate` path internally.)
llm = LLM(
    model="ollama/llama3:latest",
    base_url="http://localhost:11434",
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