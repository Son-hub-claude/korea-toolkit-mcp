# Python 3.14: popular packages that are not ready

We installed the newest release of 1378 popular packages on Python 3.14 (Linux x86_64, ready-made files only) and imported them on 2026-12-27. 1375 work. These 3 do not:

| Package | What happens |
|---|---|
| [pydub](https://koreaapi.dev/py/package/pydub) | crashes: `ModuleNotFoundError: No module named 'pyaudioop'` |
| [ydata-profiling](https://koreaapi.dev/py/package/ydata-profiling) | could not be installed from ready-made files |
| [zipline-reloaded](https://koreaapi.dev/py/package/zipline-reloaded) | needs `bcolz-zipline`, which has no ready-made file yet |

Paste your requirements.txt to see what blocks the move: [koreaapi.dev/py/python-3.14](https://koreaapi.dev/py/python-3.14).
