import subprocess
import os
from crewai.tools import tool

class CodeTools:
    @tool("Analyze Code")
    def analyze_code(file_path: str) -> str:
        """Analyze code file for issues"""
        if not os.path.exists(file_path):
            return f"File not found: {file_path}"

        try:
            # Run basic analysis
            with open(file_path, 'r') as f:
                content = f.read()

            lines = len(content.split('\n'))
            return f"File {file_path}: {lines} lines, basic analysis complete"
        except Exception as e:
            return f"Error analyzing code: {str(e)}"

    @tool("Run Tests")
    def run_tests(test_command: str) -> str:
        """Run test suite"""
        try:
            result = subprocess.run(test_command, shell=True, capture_output=True, text=True, timeout=60)
            return f"Test output: {result.stdout}\nErrors: {result.stderr}"
        except subprocess.TimeoutExpired:
            return "Tests timed out"
        except Exception as e:
            return f"Error running tests: {str(e)}"

    @tool("Debug Code")
    def debug_code(code: str, error: str) -> str:
        """Debug code issues"""
        # This would use LLM to analyze
        return f"Debug analysis for error: {error}"