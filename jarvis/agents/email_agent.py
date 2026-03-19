from crewai import Agent
from crewai import LLM
from tools.email_tools import EmailTools

class EmailAgent:
    def __init__(self):
        self.llm = LLM(model="ollama/llama3:latest", base_url="http://localhost:11434")
        self.agent = Agent(
            role="Email Assistant",
            goal="Manage email communications",
            backstory="You are an email specialist who can read, summarize, draft, and send emails.",
            llm=self.llm,
            tools=[EmailTools.read_emails, EmailTools.send_email, EmailTools.summarize_emails]
        )