# Jarvis AI Assistant

A fully local JARVIS-style AI assistant inspired by Iron Man, running on your personal computer.

## Current Status ✅

**Core packages installed and working:**
- ✅ CrewAI 1.11.0 with tools
- ✅ LiteLLM for Ollama integration
- ✅ FastAPI for API server
- ✅ ChromaDB for vector memory
- ✅ Ollama models: llama3, deepseek-coder

**Ready to run in minimal mode** - Basic functionality working!

## Features

- **Voice Interface**: Wake word "Hey Jarvis", speech-to-text, text-to-speech
- **Multi-Agent System**: CrewAI orchestration with specialized agents
- **Local LLM**: Uses Ollama with models like llama3, mistral, deepseek-coder
- **Permission System**: Requests approval for critical actions
- **Self-Learning Memory**: Stores interactions and learns over time
- **System Control**: Open apps, run commands, monitor resources
- **Coding Assistant**: Analyze, debug, and generate code
- **Email Management**: Read, summarize, and send emails
- **Browser Automation**: Web search and automation
- **Autonomous Tasks**: Background routines and scheduling

## Quick Start

### 1. Activate Environment
```bash
& c:\D-Drive\Development\AIT\.venv\Scripts\Activate.ps1
cd c:\D-Drive\Development\AIT\jarvis
```

### 2. Ensure Ollama is Running
```bash
ollama serve
ollama pull llama3:latest
ollama pull deepseek-coder:latest
```

### 3. Run Jarvis (Minimal Mode)
```bash
python main.py
```

Jarvis will start in minimal mode and demonstrate basic functionality.

## Installation Progress

### ✅ Completed
- Project structure created
- Core CrewAI system implemented
- Ollama integration configured
- Basic voice/text interfaces
- Memory system with ChromaDB
- Permission management
- API server setup

### 🔄 To Complete Full Installation

Run these commands to install remaining packages:

```bash
# Voice and audio packages
pip install speechrecognition pyttsx3 pydub

# System and monitoring
pip install psutil pyautogui

# Web and automation
pip install playwright beautifulsoup4 requests
playwright install

# Email handling
pip install imapclient

# Additional ML/AI packages (optional)
pip install transformers torch numpy scipy
```

## Configuration

### Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=dummy  # Required for some libraries, even with local models
EMAIL_IMAP_SERVER=imap.gmail.com
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_ADDRESS=your@email.com
EMAIL_PASSWORD=your_app_password
```

### Agent Configuration

Modify `agents/` files to customize agent behaviors and tools.

## Running Jarvis

### Start the Assistant

```bash
python main.py
```

Jarvis will start listening for the wake word "Hey Jarvis".

### API Access

The assistant also exposes a REST API at `http://127.0.0.1:8000`:

- `POST /command` - Process text commands
- `GET /memory` - Get recent interactions
- `POST /learn` - Trigger learning analysis

## Example Commands

- "Hey Jarvis, what's the weather today?"
- "Hey Jarvis, open VS Code"
- "Hey Jarvis, debug this Python script"
- "Hey Jarvis, check my emails"
- "Hey Jarvis, search for Python tutorials"
- "Hey Jarvis, run system diagnostics"

## Security

Jarvis will request explicit permission before:
- Running shell commands
- Sending emails
- Accessing/deleting files
- Installing software
- Making network changes

## Architecture

### Core Components

- **Voice Interface**: Wake word detection, STT, TTS
- **Brain**: Central command processor using CrewAI
- **Agents**: Specialized AI agents for different tasks
- **Memory**: SQLite + ChromaDB for knowledge storage
- **Tools**: System, browser, email, and code utilities
- **API**: FastAPI server for external access

### Agent Types

- **Planner Agent**: Breaks down tasks
- **Research Agent**: Web search and analysis
- **Developer Agent**: Code generation and debugging
- **System Agent**: OS and file management
- **Email Agent**: Email handling
- **Browser Agent**: Web automation
- **Learning Agent**: Self-improvement
- **Security Agent**: Safety checks

## Development

### Adding New Agents

1. Create `agents/new_agent.py`
2. Define the CrewAI agent with role, goal, backstory
3. Add tools from `tools/`
4. Import in `core/brain.py`

### Adding New Tools

1. Create tool functions in `tools/new_tools.py`
2. Use `@tool` decorator
3. Import in relevant agents

## Troubleshooting

### Common Issues

1. **Ollama not responding**: Ensure `ollama serve` is running
2. **Permission denied**: Check microphone/camera permissions
3. **Import errors**: Install all requirements
4. **Voice not working**: Check audio drivers

### Logs

Check console output for detailed error messages.

## License

This project is for educational and personal use.