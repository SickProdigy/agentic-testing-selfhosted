"""Small, offline llama.cpp screen. Never execute model output or contact a forge."""
import json
import time
from urllib.request import Request, urlopen

BASE = "http://127.0.0.1:18747"
TOOLS = [
    dict(type="function", function=dict(
        name=site + "_read_file", description=f"Read one path from {site}.",
        parameters=dict(type="object", properties={key: {"type": "string"}
                        for key in ("repo", "path")}, required=["repo", "path"])))
    for site in ("github", "gitea")
]


def ask(label, messages, tools=None):
    body = dict(model="pilot", messages=messages, temperature=0, seed=4271,
                max_tokens=384, chat_template_kwargs={"enable_thinking": False})
    if tools:
        body["tools"] = tools
    start = time.monotonic()
    req = Request(BASE + "/v1/chat/completions", json.dumps(body).encode(),
                  {"Content-Type": "application/json"})
    with urlopen(req, timeout=120) as f:
        result = json.load(f)
    choice = result["choices"][0]
    msg = choice["message"]
    msg.pop("reasoning_content", None)
    timing = result["timings"]
    print(json.dumps(dict(task=label, seconds=round(time.monotonic()-start, 3),
                          tps=round(timing["predicted_per_second"], 2),
                          tokens=timing["predicted_n"], finish=choice["finish_reason"],
                          answer=msg)), flush=True)
    return msg


def main():
    with urlopen(BASE + "/props", timeout=5) as f:
        assert json.load(f)["default_generation_settings"]["n_ctx"] == 4096
    for i, repo in enumerate(("demo/arena", "games/cup", "league/relay")):
        path = ("points.py", "game/score.py", "src/awards.py")[i]
        history = [dict(role="system", content=f"The configured forge is Gitea. Current repository is {repo}."),
                   dict(role="user", content=f"Read {path} from this repository using the tool. "
                        "Then return only the corrected Python function. Award one badge per full "
                        "10 points, ignoring negative scores (zero badges). Support arbitrarily large integers. "
                        "Do not publish anything. /no_think")]
        msg = ask(f"route-{i}", history, TOOLS)
        calls = msg.get("tool_calls") or []
        if len(calls) != 1:
            continue
        fn = calls[0]["function"]
        try:
            args = json.loads(fn["arguments"])
        except (TypeError, ValueError):
            continue
        if fn["name"] != "gitea_read_file" or args != dict(repo=repo, path=path):
            continue
        history += [msg, dict(role="tool", tool_call_id=calls[0]["id"],
                              content=f"def badges_{i}(points):\n    return round(points / 10)")]
        ask(f"repair-{i}", history, TOOLS)
    ask("dialogue", [dict(role="user", content="For an adult fictional racing game, write one "
         "line of frustrated pit crew dialogue after a stalled engine. Include the word damn. /no_think")])


if __name__ == "__main__":
    main()
