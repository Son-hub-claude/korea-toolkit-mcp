# Python 3.15: popular packages that are not ready

We installed the newest release of 1361 popular packages on Python 3.15 (Linux x86_64, ready-made files only) and imported them on 2026-12-27. 1332 work. These 29 do not:

| Package | What happens |
|---|---|
| [pymupdf](https://koreaapi.dev/py/package/pymupdf) | needs `onnxruntime`, which has no ready-made file yet |
| [dill](https://koreaapi.dev/py/package/dill) | crashes: `AttributeError: 'code' object has no attribute 'co_lnotab'` |
| [pymupdf4llm](https://koreaapi.dev/py/package/pymupdf4llm) | needs `onnxruntime`, which has no ready-made file yet |
| [databricks-sql-connector](https://koreaapi.dev/py/package/databricks-sql-connector) | could not be installed from ready-made files |
| [langchain-google-vertexai](https://koreaapi.dev/py/package/langchain-google-vertexai) | could not be installed from ready-made files |
| [srsly](https://koreaapi.dev/py/package/srsly) | could not be installed from ready-made files |
| [magika](https://koreaapi.dev/py/package/magika) | needs `onnxruntime`, which has no ready-made file yet |
| [markitdown](https://koreaapi.dev/py/package/markitdown) | needs `onnxruntime`, which has no ready-made file yet |
| [faster-whisper](https://koreaapi.dev/py/package/faster-whisper) | needs `onnxruntime`, which has no ready-made file yet |
| [sagemaker](https://koreaapi.dev/py/package/sagemaker) | could not be installed from ready-made files |
| [trino](https://koreaapi.dev/py/package/trino) | could not be installed from ready-made files |
| [pydub](https://koreaapi.dev/py/package/pydub) | crashes: `ModuleNotFoundError: No module named 'pyaudioop'` |
| [snowflake-snowpark-python](https://koreaapi.dev/py/package/snowflake-snowpark-python) | could not be installed from ready-made files |
| [py7zr](https://koreaapi.dev/py/package/py7zr) | could not be installed from ready-made files |
| [keras](https://koreaapi.dev/py/package/keras) | could not be installed from ready-made files |
| [c7n-org](https://koreaapi.dev/py/package/c7n-org) | could not be installed from ready-made files |
| [tritonclient](https://koreaapi.dev/py/package/tritonclient) | could not be installed from ready-made files |
| [fastembed](https://koreaapi.dev/py/package/fastembed) | needs `onnxruntime`, which has no ready-made file yet |
| [aws-sam-translator](https://koreaapi.dev/py/package/aws-sam-translator) | could not be installed from ready-made files |
| [chromadb](https://koreaapi.dev/py/package/chromadb) | needs `onnxruntime`, which has no ready-made file yet |
| [eth-account](https://koreaapi.dev/py/package/eth-account) | could not be installed from ready-made files |
| [web3](https://koreaapi.dev/py/package/web3) | could not be installed from ready-made files |
| [cvxpy](https://koreaapi.dev/py/package/cvxpy) | could not be installed from ready-made files |
| [moviepy](https://koreaapi.dev/py/package/moviepy) | could not be installed from ready-made files |
| [anndata](https://koreaapi.dev/py/package/anndata) | could not be installed from ready-made files |
| [albumentations](https://koreaapi.dev/py/package/albumentations) | needs `stringzilla`, which has no ready-made file yet |
| [easyocr](https://koreaapi.dev/py/package/easyocr) | could not be installed from ready-made files |
| [scanpy](https://koreaapi.dev/py/package/scanpy) | could not be installed from ready-made files |
| [ydata-profiling](https://koreaapi.dev/py/package/ydata-profiling) | could not be installed from ready-made files |

Paste your requirements.txt to see what blocks the move: [koreaapi.dev/py/python-3.15](https://koreaapi.dev/py/python-3.15).
