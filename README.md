# My First MCP Server — video demo

Demo code for the Agentic AI channel video **"How to Build an MCP Server in 10 Minutes"** (Dr. Basel Magableh).

## Files
- `server.py` — the MCP server (3 tools: `greet`, `add`, `current_time`)
- `test_client.py` — a small MCP client that starts the server, handshakes, lists tools and calls each one
- `demo-test-transcript-2026-12-23.txt` — the recorded live test run (proof it works)
- `requirements.txt` — pinned SDK (`mcp==1.30.0`)

## Run it yourself
```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install "mcp<2"
python test_client.py
```

Tested 2026-12-23 on Python 3.12.3 / mcp SDK 1.30.0 — handshake OK, 3 tools listed, 3 calls answered.
Note: the SDK's 2.x line renames FastMCP; this demo pins `mcp<2` (the 1.x API the video teaches).
