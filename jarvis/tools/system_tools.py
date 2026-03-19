import os
import subprocess
import psutil
import shutil
from crewai.tools import tool

class SystemTools:
    @tool("Run System Command")
    def run_command(command: str) -> str:
        """Execute a system command safely"""
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
            return f"Output: {result.stdout}\nError: {result.stderr}"
        except subprocess.TimeoutExpired:
            return "Command timed out"
        except Exception as e:
            return f"Error: {str(e)}"

    @tool("Monitor System Resources")
    def monitor_resources() -> str:
        """Get system resource usage"""
        cpu = psutil.cpu_percent()
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')

        return f"CPU: {cpu}%\nMemory: {memory.percent}%\nDisk: {disk.percent}%"

    @tool("Manage Files")
    def manage_files(action: str, path: str, destination: str = None) -> str:
        """Manage files: copy, move, delete"""
        try:
            if action == "copy" and destination:
                shutil.copy(path, destination)
                return f"Copied {path} to {destination}"
            elif action == "move" and destination:
                shutil.move(path, destination)
                return f"Moved {path} to {destination}"
            elif action == "delete":
                if os.path.isfile(path):
                    os.remove(path)
                elif os.path.isdir(path):
                    shutil.rmtree(path)
                return f"Deleted {path}"
            else:
                return "Invalid action"
        except Exception as e:
            return f"Error: {str(e)}"