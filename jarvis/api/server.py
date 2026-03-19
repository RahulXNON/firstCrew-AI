from fastapi import FastAPI
from core.brain import Brain
from memory.memory_store import MemoryStore
from core.permissions import PermissionManager

app = FastAPI(title="Jarvis API")

brain = Brain()
memory = MemoryStore()
permissions = PermissionManager()

@app.post("/command")
async def process_command(command: str):
    """Process a text command"""
    response = await brain.process_command(command, permissions, memory)
    return {"response": response}

@app.get("/memory")
async def get_memory():
    """Get recent memory"""
    interactions = await memory.get_recent_interactions()
    return {"interactions": interactions}

@app.post("/learn")
async def trigger_learning():
    """Trigger learning analysis"""
    from agents.learning_agent import LearningAgent
    learner = LearningAgent(memory)
    insights = await learner.analyze_and_improve()
    return {"insights": insights}

def start_api_server():
    """Start the API server"""
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)