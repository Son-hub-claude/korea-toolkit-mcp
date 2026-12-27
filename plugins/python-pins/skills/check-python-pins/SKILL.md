---
name: check-python-pins
description: Check pinned Python packages against real install results before running pip. Use when about to install an old repository's requirements.txt or pyproject, when an import fails right after a fresh install (ImportError, ModuleNotFoundError, AttributeError, TypeError from inside a package), or when moving a project to Python 3.12, 3.13, 3.14 or 3.15.
---

# Check Python pins

Old pins often install without a complaint and then crash, because a dependency without an upper limit moved on (flask 2.2 with werkzeug 3, openai 1.30 with httpx 0.28, pandas 2.0 with numpy 2). This service has installed and run thousands of versions of popular packages and knows which ones crash, why, and which pin brings them back.

## How to call it

Use the `python-pins` MCP tools when they are connected:

- `check_python_requirements`: a whole list, plus the Python version you will use
- `explain_python_error`: an error message or full traceback
- `python_package_versions`: one package, for example to find the oldest version that supports Python 3.14

Without MCP, send the file with curl:

```bash
curl -s --data-binary @requirements.txt "https://api.koreaapi.dev/v1/py/requirements?python=3.12&trial=1"
curl -s --data-binary @error.txt "https://api.koreaapi.dev/v1/py/error?trial=1"
```

## What to do with the answer

1. `fixedRequirements` is the corrected list. Add the pins to the project's own file in its own format, and keep the user's versions unless they asked for an upgrade.
2. `change` lists versions that cannot run on the chosen Python, with the oldest version that can.
3. `noResult` lists what the service has not tested. Treat those as unknown, not as safe.
4. Install and run the project once. Fixes were proven for each package alone, not for the whole list together.

## Cost and privacy

- A clean list or an unknown error is free. When a problem is found, the first 5 answers a day are free. After that an answer costs $0.02 in USDC through x402. Never pay without the user's permission.
- The package names and versions, or the error text, are sent to api.koreaapi.dev and are not stored. Remove private package names and secrets first.
- People can look up the same data free at https://koreaapi.dev/py.
