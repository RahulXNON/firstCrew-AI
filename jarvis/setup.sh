#!/bin/bash

# Jarvis Setup Script

echo "Setting up Jarvis AI Assistant..."

# Check Python version
python_version=$(python3 --version | cut -d' ' -f2 | cut -d. -f1-2)
required_version="3.11"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "Error: Python $required_version or higher is required. Found $python_version"
    exit 1
fi

echo "Python version check passed: $python_version"

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv jarvis_env
source jarvis_env/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Install Playwright browsers
echo "Installing Playwright browsers..."
playwright install

# Check Ollama
echo "Checking Ollama installation..."
if ! command -v ollama &> /dev/null; then
    echo "Warning: Ollama not found. Please install from https://ollama.ai"
else
    echo "Ollama found. Pulling required models..."
    ollama pull llama3:latest
    ollama pull mistral:latest
    ollama pull deepseek-coder:latest
fi

echo "Setup complete! Run 'python main.py' to start Jarvis."
echo "Make sure Ollama is running with 'ollama serve' in another terminal."