"""A tiny MCP server: the carrier's fuel surcharge for a week, as a tool Copilot can call.

It speaks the Model Context Protocol over stdin and stdout, one JSON message
per line, with nothing but the standard library. Real servers use an SDK;
this one is short enough to read in a minute.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

# The carrier's system. In real life this is a network call; in the lab it is a file that
# `lab.py start 18` puts outside the project folder, where Copilot's file tools don't reach.
SYSTEM = Path(__file__).resolve().parents[2] / ".carrier-system" / "rates.json"


def load() -> dict:
    """{"this_week": "2026-W49", "basis_points": {"2026-W49": 1375, ...}}"""
    return json.loads(SYSTEM.read_text(encoding="utf-8"))


TOOL = {
    "name": "fuel_surcharge",
    "description": "The carrier's fuel surcharge for a week, in basis points (1250 is 12.5%). "
    "Use it, don't guess a rate. With no week, returns this week's.",
    "inputSchema": {
        "type": "object",
        "properties": {"week": {"type": "string", "description": "ISO week, like 2026-W49"}},
    },
}


def call_tool(arguments: dict) -> dict:
    try:
        system = load()
    except (OSError, ValueError):
        return {"content": [{"type": "text", "text": "The carrier's system is not reachable."}], "isError": True}
    week = str(arguments.get("week") or system["this_week"])
    if week not in system["basis_points"]:
        return {"content": [{"type": "text", "text": f"No fuel surcharge published for {week!r}."}], "isError": True}
    points = system["basis_points"][week]
    text = f"Fuel surcharge for {week}: {points} basis points ({points / 100:.2f}%)"
    return {"content": [{"type": "text", "text": text}]}


def handle(message: dict) -> dict | None:
    method, params = message.get("method"), message.get("params") or {}
    if "id" not in message:
        return None  # a notification, such as notifications/initialized
    if method == "initialize":
        result = {
            "protocolVersion": params.get("protocolVersion", "2025-06-18"),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "carrier", "version": "1.0.0"},
        }
    elif method == "tools/list":
        result = {"tools": [TOOL]}
    elif method == "tools/call" and params.get("name") == TOOL["name"]:
        result = call_tool(params.get("arguments") or {})
    elif method == "ping":
        result = {}
    else:
        return {"jsonrpc": "2.0", "id": message["id"], "error": {"code": -32601, "message": f"unknown method {method}"}}
    return {"jsonrpc": "2.0", "id": message["id"], "result": result}


def main() -> int:
    for line in sys.stdin:
        if not line.strip():
            continue
        reply = handle(json.loads(line))
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
