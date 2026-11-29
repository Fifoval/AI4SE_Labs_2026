"""Minimal local MCP server (stdio transport, no dependencies) with one tool.

Tool ``task_outputs(week, task)`` returns the OUTPUT section of a lab task's assignment,
i.e. what has to be submitted for that task.

MCP over stdio = JSON-RPC 2.0, one JSON message per line on stdin/stdout.
Handled methods: initialize, notifications/initialized, ping, tools/list, tools/call.

Run by the coding assistant via .mcp.json in the repo root:
    python Week_08_Dissecting/Assignments/Task_7/server.py
"""

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SERVER_INFO = {"name": "lab-tools", "version": "1.0.0"}

TOOL = {
    "name": "task_outputs",
    "description": "Return the required OUTPUT section of an AI4SE lab task assignment "
                   "(what has to be submitted), e.g. week=8, task=7.",
    "inputSchema": {
        "type": "object",
        "properties": {
            "week": {"type": "integer", "description": "Lab week number, e.g. 8"},
            "task": {"type": "integer", "description": "Task number within the week, e.g. 7"},
        },
        "required": ["week", "task"],
    },
}


def task_outputs(week: int, task: int) -> str:
    for week_dir in REPO.glob(f"Week_{week:02d}_*"):
        for task_dir in (week_dir / "Assignments").glob("Task_*"):
            if task_dir.name == f"Task_{task}" or task_dir.name.startswith(f"Task_{task}_"):
                for md in task_dir.glob("*Task_*.md"):
                    text = md.read_text(encoding="utf-8")
                    if "## OUTPUT:" in text:
                        return f"{md.relative_to(REPO).as_posix()}:\n{text.split('## OUTPUT:', 1)[1].strip()}"
    raise ValueError(f"No assignment found for week {week}, task {task}")


def handle(msg: dict):
    """Return the result for a request, or None for notifications."""
    method, params = msg.get("method"), msg.get("params") or {}
    if method == "initialize":
        return {"protocolVersion": params.get("protocolVersion", "2025-06-18"),
                "capabilities": {"tools": {}}, "serverInfo": SERVER_INFO}
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": [TOOL]}
    if method == "tools/call":
        if params.get("name") != TOOL["name"]:
            raise LookupError(f"Unknown tool {params.get('name')}")
        args = params.get("arguments") or {}
        try:
            text, is_error = task_outputs(int(args["week"]), int(args["task"])), False
        except (KeyError, ValueError) as exc:
            text, is_error = str(exc), True
        return {"content": [{"type": "text", "text": text}], "isError": is_error}
    if method is None or method.startswith("notifications/"):
        return None
    raise LookupError(f"Method not found: {method}")


def main() -> None:
    for line in sys.stdin:
        if not line.strip():
            continue
        msg = json.loads(line)
        try:
            result = handle(msg)
            reply = None if "id" not in msg else {"jsonrpc": "2.0", "id": msg["id"], "result": result}
        except LookupError as exc:
            reply = {"jsonrpc": "2.0", "id": msg.get("id"),
                     "error": {"code": -32601, "message": str(exc)}}
        if reply is not None:
            sys.stdout.write(json.dumps(reply, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
