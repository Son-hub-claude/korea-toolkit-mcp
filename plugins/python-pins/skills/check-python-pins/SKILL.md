---
name: check-python-pins
description: Check pinned Python packages against real install results before running pip. Use when about to install an old repository's requirements.txt or pyproject, when pip or uv says that versions conflict (ResolutionImpossible, "No solution found") or refuses a release because of invalid metadata, when an import fails right after a fresh install (ImportError, ModuleNotFoundError, AttributeError, TypeError from inside a package), or when moving a project to Python 3.12, 3.13, 3.14 or 3.15.
---

# Check Python pins

Old pins often install without a complaint and then crash, because a dependency without an upper limit moved on (flask 2.2 with werkzeug 3, openai 1.30 with httpx 0.28, pandas 2.0 with numpy 2). This service has installed and run more than 14,000 versions of 1,509 popular packages and knows which ones crash, why, and which pin brings them back. It also finds pins that cannot be installed together and the smallest change that makes them fit.

## How to call it

Use the `python-pins` MCP tools when they are connected:

- `check_python_requirements`: a whole list, plus the Python version you will use
- `explain_python_error`: a traceback, an error message, or the whole output of a failed pip or uv install
- `python_package_versions`: one package, for example to find the oldest version that supports Python 3.14, or which NumPy versions a pandas version works with

Without MCP, send the file with curl:

```bash
curl -s --data-binary @requirements.txt "https://api.koreaapi.dev/v1/py/requirements?python=3.12&trial=1"
curl -s --data-binary @error.txt "https://api.koreaapi.dev/v1/py/error?trial=1"
```

## What to do with the answer

1. `fixedRequirements` is the corrected list. Add the pins to the project's own file in its own format, and keep the user's versions unless they asked for an upgrade.
2. `change` lists versions that have to be replaced, each with the reason: no version for the chosen Python, a conflict with another line, or a release that current pip and uv refuse.
3. `conflicts` names the lines that cannot be installed together and why. Say which line you changed.
4. `noResult` lists what the service has not tested. Treat those as unknown, not as safe.
5. Install and run the project once. Most repairs were proven for each package alone. On lists the service had never seen, at least one of its repairs worked for 217 of 238 broken lists, so a few still need work.

## Cost and privacy

- A clean list or an unknown error is free. When a problem is found, the first 5 answers a day are free. After that an answer costs $0.02 in USDC through x402. Never pay without the user's permission.
- The package names and versions, or the error text, are sent to api.koreaapi.dev and are not stored. Remove private package names and secrets first.
- People can look up the same data free at https://koreaapi.dev/py.
