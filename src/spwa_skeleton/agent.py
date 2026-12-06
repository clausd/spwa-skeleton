"""spwa-skeleton. Describe the app here: this docstring is what an agent is told on connect.

The app's interface for agents. Only functions marked @mcp.tool are reachable
over /mcp — not the rest of the API. Each takes (db, user, ...); its name, docstring
and type hints are what the agent sees. Scope "read" tools are open to read-only
API tokens; anything that changes data must be scope "write" (the default).
"""
from spwa import mcp


@mcp.tool(scope="read")
def whoami(db, user) -> dict:
    """Who the API token belongs to — example tool, replace with your app's tasks."""
    return {"username": user["username"]}
