"""
My First MCP Server — the demo from "How to Build an MCP Server in 10 Minutes"
Agentic AI channel (@LearnAgenticAI-Baz) · Dr. Basel Magableh

A tiny Model Context Protocol server with three beginner-friendly tools.
Run it directly:  python server.py        (it speaks MCP over stdio)
"""

from datetime import datetime

from mcp.server.fastmcp import FastMCP

# 1) Create the server. The name is what clients will see.
mcp = FastMCP("my-first-server")


# 2) A tool is just a Python function with a decorator.
@mcp.tool()
def greet(name: str) -> str:
    """Say hello to someone by name."""
    return f"Hello, {name}! Welcome to the world of MCP."


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b


@mcp.tool()
def current_time() -> str:
    """Get the current date and time on this computer."""
    return datetime.now().strftime("%A %d %B %Y, %H:%M:%S")


# 3) Run the server over stdio (the standard transport for local tools).
if __name__ == "__main__":
    mcp.run(transport="stdio")
