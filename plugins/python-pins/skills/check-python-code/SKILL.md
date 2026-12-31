---
name: check-python-code
description: Check Python code for functions, classes, methods and keyword arguments that no longer exist in today's package releases, get the replacement, and see what else the code needs installed. Use after writing code from memory for fast-moving packages (pandas, numpy, scikit-learn, openai, langchain, pydantic, transformers, httpx, matplotlib and about 500 more), before running an old script or notebook, when upgrading a package across major versions, or on errors like "has no attribute", "cannot import name", "No module named" and "got an unexpected keyword argument".
---

# Check Python code against today's releases

You learned these packages at older versions. pandas 3, numpy 2, pydantic 2, openai 1 and later, langchain 1 and Python 3.13 to 3.15 all removed names that are still common in code. This service compared the releases of 540 packages and the standard library, looked the names up in real installs, and knows what each release removed and what replaces it. It also knows about 330 calls that need a package pip does not install by itself, such as `DataFrame.to_excel` without openpyxl.

## How to call it

Use the `python-pins` MCP tools when they are connected:

- `check_python_code`: source code, a notebook, or several files. Add `requirements` to check against the versions the project pins instead of the newest ones.
- `python_breaking_changes`: one package and two versions, for example pandas from 1.5.3 to 3.0
- `explain_python_error`: an error message or a full traceback. "No module named X" returns the install name, and that is always free

Without MCP, send the file with curl:

```bash
curl -s --data-binary @app.py "https://api.koreaapi.dev/v1/py/code?trial=1"
curl -s "https://api.koreaapi.dev/v1/py/changes?package=pandas&from=1.5.3&trial=1"
```

A whole project in one call:

```bash
git ls-files '*.py' | while read -r f; do echo "# file: $f"; cat "$f"; echo; done | curl -s --data-binary @- "https://api.koreaapi.dev/v1/py/code?trial=1"
```

## What to do with the answer

1. Each entry in `problems` has the line, the old name, the release that removed it and usually `use`. When `testedExample` is there, its `after` code was run on the current release. Follow it.
2. `tooNewForYourVersion` lists names that the pinned versions do not have yet. Use an older name or raise the pin.
3. `breaksWhenYouUpgrade` lists what still works on the pinned versions and stops later. Mention it, and change it only if the user wants the upgrade.
4. `possible` entries depend on the type of an object. Check the type in the code before you change anything.
5. `orKeepTheCodeAndPin` is the way to run old code unchanged.
6. `install` is one command for everything the code imports, and `alsoNeeds` lists what those packages leave out. Both are free. With `requirements`, a package that is missing from them counts as a problem.
7. The service reads code and does not run it. Run the tests after the change.

## Cost and privacy

- Clean code is free. When a problem is found, the first 5 answers a day are free. After that an answer costs $0.02 in USDC through x402. Never pay without the user's permission.
- The code is sent to api.koreaapi.dev. It is read there, not run and not stored. Ask the user before you send private code, and remove secrets first.
- People can paste code free at https://koreaapi.dev/py, and look up single names at https://koreaapi.dev/py/removed.
