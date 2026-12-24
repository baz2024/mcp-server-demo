"""
Test client for the demo MCP server.

Starts server.py as a subprocess, performs the MCP handshake
(initialize), lists the tools, then calls each tool once and
prints everything — this is the "live test moment" in the video.
"""

import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> None:
    server_params = StdioServerParameters(
        command=sys.executable,  # the same Python running this script
        args=["server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # --- Step 1: the handshake -------------------------------------
            init_result = await session.initialize()
            print("=== 1. INITIALIZE (handshake) ===")
            print(f"Server name   : {init_result.serverInfo.name}")
            print(f"Server version: {init_result.serverInfo.version}")
            print(f"Protocol      : {init_result.protocolVersion}")
            print()

            # --- Step 2: ask the server what it can do ----------------------
            tools_result = await session.list_tools()
            print("=== 2. LIST TOOLS ===")
            for tool in tools_result.tools:
                print(f"- {tool.name}: {tool.description}")
            print()

            # --- Step 3: call each tool once --------------------------------
            print("=== 3. CALL TOOLS ===")

            result = await session.call_tool("greet", {"name": "Basel"})
            print(f"greet(name='Basel')      -> {result.content[0].text}")

            result = await session.call_tool("add", {"a": 40, "b": 2})
            print(f"add(a=40, b=2)           -> {result.content[0].text}")

            result = await session.call_tool("current_time", {})
            print(f"current_time()           -> {result.content[0].text}")

            print()
            print("All three tools answered. The server works.")


if __name__ == "__main__":
    asyncio.run(main())
