"""Stand-in CLI executed in a separate Python process by test_ask.py."""
import json
import os
from pathlib import Path
import sys


args = sys.argv[1:]
capture = Path(os.environ["DUO_TEST_CAPTURE"])
if args == ["auth", "status"]:
    capture.with_suffix(".auth").write_text(json.dumps(args))
    print(json.dumps({"loggedIn": True, "authMethod": os.getenv("DUO_TEST_AUTH", "claude.ai")}))
elif "-p" in args:
    settings = Path(args[args.index("--settings") + 1])
    capture.write_text(json.dumps({
        "args": args, "cwd": os.getcwd(), "input": sys.stdin.read(),
        "settings": json.loads(settings.read_text(encoding="utf-8")),
        "effort": os.environ["CLAUDE_CODE_EFFORT_LEVEL"],
        "key_present": "ANTHROPIC_API_KEY" in os.environ,
    }), encoding="utf-8")
    print(json.dumps([
        {"type": "system", "subtype": "init", "model": os.getenv("DUO_TEST_LATEST", "fake-opus")},
        {"type": "assistant", "message": {}},
        {"type": "result", "subtype": "success", "modelUsage": {"fake-opus": {}},
         "result": os.environ["DUO_TEST_ANSWER"]},
    ]))
else:
    sys.exit("Unexpected invocation")
