import os
from mcp import Server, tool

LOG_DIR = "./demo-logs/"

server = Server("sre-logs")

@tool
def list_logs():
    """List available log files."""
    return {"files": os.listdir(LOG_DIR)}

@tool
def get_log(filename: str):
    """Return log content."""
    full = os.path.join(LOG_DIR, filename)
    if not os.path.exists(full):
        return {"error": "not found"}
    return {"content": open(full).read()}

if __name__ == "__main__":
    server.run_stdio()