# 120 Python scripts written by an AI from memory, and what happened when we ran them

An AI assistant wrote 120 short scripts without looking anything up. On 27 December 2026 we installed the newest release of every package each script names and ran it once.

| Result | Scripts |
|---|---|
| Ran | 104 |
| Stopped | 15 |
| Could not be installed | 1 |

What stopped the 15:

| Cause | Scripts |
|---|---|
| A package changed | 033, 044, 067 |
| An optional package was missing | 036, 043, 082, 095 |
| A newer Python dropped a module | 108 |
| A mistake in the script | 053, 107 |
| Our test setup: no browser, no real Redis server, time limit | 037, 083, 103, 104, 110 |

The fixes, and what we take from it: https://koreaapi.dev/py/ai-code-test

## Files

- `scripts/` holds the scripts as they were written. The first line names the packages, the second the task.
- `results.csv` has one row per script: result, cause, last line of the error, Python version and the versions we installed.

## How we ran them

Each script got its own empty environment on Linux x86_64 with Python 3.13, or 3.12 where a package had no 3.13 build. Only the packages named in the first line were installed, plus their own requirements. The scripts ran without internet access, so none of them could reach a real service. Keys and addresses in the scripts are made up.

## Limits

One assistant, one day, 120 scripts. Take the cases as examples. The numbers are too small to be rates.

You may reuse the scripts and the results under the license of this repository.
