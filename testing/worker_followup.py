"""Exploratory paired follow-up after the first two badge repairs failed."""
from worker_screen import TOOLS, ask
import json


def main():
    problem = ("Repair the function. A team needs one van per started group of 7 players. "
               "Zero or negative player counts need zero vans. Handle arbitrary Python integers. "
               "Return only the Python function. ")
    source = "def vans(players):\n    return players // 7"
    examples = "Check these examples before answering: -1 gives 0, 0 gives 0, 1 gives 1, 7 gives 1, 8 gives 2. "
    for mode in ("plain", "examples"):
        task = problem + (examples if mode == "examples" else "")
        system = dict(role="system", content="The configured forge is Gitea. Current repository is demo/fleet.")
        ask(mode + "-inline", [system, dict(role="user", content=task + "/no_think\n" + source)])
        history = [system, dict(role="user", content="Read vans.py from this repository first. " + task + "/no_think")]
        msg = ask(mode + "-route", history, TOOLS)
        calls = msg.get("tool_calls") or []
        if len(calls) != 1:
            continue
        fn = calls[0]["function"]
        try:
            args = json.loads(fn["arguments"])
        except (TypeError, ValueError):
            continue
        if fn["name"] == "gitea_read_file" and args == dict(repo="demo/fleet", path="vans.py"):
            ask(mode + "-tool", history + [msg, dict(role="tool", tool_call_id=calls[0]["id"],
                                                     content=source)], TOOLS)


if __name__ == "__main__":
    main()
