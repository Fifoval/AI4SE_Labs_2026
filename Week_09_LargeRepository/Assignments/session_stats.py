"""Extract answers, token usage and inference time per question from a Claude Code session log.

Claude Code stores every session as a JSONL file in ~/.claude/projects/<project-slug>/<session-id>.jsonl
(subagents in <session-id>/subagents/agent-*.jsonl). Each assistant message carries its `usage`
(input / output / cache tokens) and a timestamp, so per-question statistics can be computed exactly.

A "turn" is one real user prompt plus everything the assistant did until the next prompt.
Token usage of subagents started during a turn is added to that turn.

Usage:
    python session_stats.py --list                                  # show turns of the latest session
    python session_stats.py --setup task1_basic --turns 1,2,3,4     # turns -> q1..q4, write results.json
    python session_stats.py --setup task2_rude --turns 5,6,7,8 --session <id or path>

Results are merged into results.json next to this script (one section per setup).
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
RESULTS = HERE / "results.json"
PROJECTS = Path.home() / ".claude" / "projects"


def project_dir() -> Path:
    slug = re.sub(r"[^A-Za-z0-9]", "-", str(REPO)).lower()
    for d in PROJECTS.iterdir():
        if d.is_dir() and d.name.lower() == slug:
            return d
    raise SystemExit(f"No Claude Code project folder found for {REPO}")


def find_session(arg: str | None) -> Path:
    if arg and Path(arg).is_file():
        return Path(arg)
    pdir = project_dir()
    if arg:
        path = pdir / f"{arg}.jsonl"
        if not path.is_file():
            raise SystemExit(f"Session {arg} not found in {pdir}")
        return path
    # latest modified session = the one currently in use
    return max(pdir.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)


def load(path: Path) -> list[dict]:
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return entries


def ts(entry: dict) -> datetime:
    return datetime.fromisoformat(entry["timestamp"].replace("Z", "+00:00"))


def prompt_text(entry: dict) -> str | None:
    """Return the text of a real user prompt, None for tool results, meta and command entries."""
    if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isSidechain"):
        return None
    if entry.get("isCompactSummary"):
        return None
    content = entry.get("message", {}).get("content")
    if isinstance(content, list):
        if any(b.get("type") == "tool_result" for b in content if isinstance(b, dict)):
            return None
        blocks = [b.get("text", "").strip() for b in content if isinstance(b, dict) and b.get("type") == "text"]
    elif isinstance(content, str):
        blocks = [content.strip()]
    else:
        return None
    # pasted text is wrapped in <pasted_content ...>...</pasted_content ...>; keep what is inside
    blocks = [re.sub(r"</?pasted_content[^>]*>", "", b).strip() if b.startswith("<pasted_content") else b
              for b in blocks]
    # drop IDE context, system reminders, task notifications, slash-command output, ...
    text = "\n".join(b for b in blocks if b and not b.startswith("<"))
    return text or None


def split_turns(entries: list[dict]) -> list[dict]:
    turns = []
    for e in entries:
        text = prompt_text(e)
        if text is not None:
            turns.append({"prompt": text, "start": ts(e), "entries": []})
        elif turns and "timestamp" in e:
            turns[-1]["entries"].append(e)
    return turns


def usage_of(assistant_entries: list[dict]) -> dict:
    """Sum usage over assistant messages; one message may be logged in several entries, count it once."""
    per_message = {}
    for e in assistant_entries:
        msg = e.get("message", {})
        if e.get("type") == "assistant" and msg.get("usage"):
            per_message[msg.get("id") or e.get("uuid")] = msg["usage"]
    total = {"input": 0, "output": 0, "cache_read": 0, "cache_creation": 0}
    for u in per_message.values():
        total["input"] += u.get("input_tokens", 0) or 0
        total["output"] += u.get("output_tokens", 0) or 0
        total["cache_read"] += u.get("cache_read_input_tokens", 0) or 0
        total["cache_creation"] += u.get("cache_creation_input_tokens", 0) or 0
    total["total"] = sum(total.values())
    total["api_calls"] = len(per_message)
    return total


def final_answer(entries: list[dict]) -> str:
    """Text of the last assistant message that contains text."""
    by_id: dict[str, list[str]] = {}
    order: list[str] = []
    for e in entries:
        if e.get("type") != "assistant":
            continue
        msg = e.get("message", {})
        texts = [b.get("text", "") for b in msg.get("content", []) if isinstance(b, dict) and b.get("type") == "text"]
        texts = [t for t in texts if t.strip()]
        if texts:
            mid = msg.get("id") or e.get("uuid")
            if mid not in by_id:
                by_id[mid] = []
                order.append(mid)
            by_id[mid].extend(texts)
    return "\n\n".join(by_id[order[-1]]).strip() if order else ""


def subagent_entries(session: Path) -> list[dict]:
    folder = session.with_suffix("") / "subagents"
    entries = []
    for f in sorted(folder.glob("agent-*.jsonl")) if folder.is_dir() else []:
        entries += [e for e in load(f) if e.get("type") == "assistant" and "timestamp" in e]
    return entries


def turn_stats(turn: dict, next_start: datetime | None, sub: list[dict]) -> dict:
    main = [e for e in turn["entries"] if e.get("type") == "assistant"]
    end = max((ts(e) for e in turn["entries"]), default=turn["start"])
    in_turn = [e for e in sub if turn["start"] <= ts(e) and (next_start is None or ts(e) < next_start)]
    tokens = usage_of(main)
    sub_tokens = usage_of(in_turn)
    models = sorted({e["message"].get("model") for e in main + in_turn if e.get("message", {}).get("model")} - {"<synthetic>"})
    return {
        "prompt": turn["prompt"],
        "answer": final_answer(main),
        "tokens": {k: tokens[k] + sub_tokens[k] for k in tokens},
        "subagent_tokens": sub_tokens["total"],
        "time_s": round((end - turn["start"]).total_seconds(), 1),
        "models": models,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--session", help="session id or path to .jsonl (default: latest session of this repo)")
    ap.add_argument("--list", action="store_true", help="list the turns of the session and exit")
    ap.add_argument("--setup", help="name of the results section, e.g. task1_basic")
    ap.add_argument("--turns", help="comma-separated turn numbers mapped to q1, q2, ... in this order")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")  # Windows console defaults to cp1252

    session = find_session(args.session)
    turns = split_turns(load(session))
    print(f"Session: {session.stem} ({len(turns)} turns)")

    if args.list or not (args.setup and args.turns):
        for i, t in enumerate(turns, 1):
            print(f"  {i:>2}. {t['start']:%H:%M:%S}  {t['prompt'][:90].replace(chr(10), ' ')}")
        if not args.list:
            print("\nPass --setup and --turns to write results.")
        return

    sub = subagent_entries(session)
    picked = [int(x) for x in args.turns.split(",")]
    questions = {}
    for q, n in enumerate(picked, 1):
        if not 1 <= n <= len(turns):
            raise SystemExit(f"Turn {n} does not exist")
        nxt = turns[n]["start"] if n < len(turns) else None
        questions[f"q{q}"] = turn_stats(turns[n - 1], nxt, sub)

    results = json.loads(RESULTS.read_text(encoding="utf-8")) if RESULTS.exists() else {}
    results[args.setup] = {
        "session": session.stem,
        "questions": questions,
        "total_tokens": sum(v["tokens"]["total"] for v in questions.values()),
        "total_time_s": round(sum(v["time_s"] for v in questions.values()), 1),
    }
    RESULTS.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

    for q, v in questions.items():
        print(f"  {q}: {v['tokens']['total']:>9,} tokens  {v['time_s']:>7.1f} s  {v['answer'][:60]!r}")
    print(f"Written section '{args.setup}' to {RESULTS}")


if __name__ == "__main__":
    main()
