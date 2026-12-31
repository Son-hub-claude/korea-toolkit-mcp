# packages: tenacity
# task: retry flaky functions with backoff
import asyncio
import logging
import random

from tenacity import (AsyncRetrying, RetryError, before_sleep_log, retry, retry_if_exception_type,
                      retry_if_result, stop_after_attempt, stop_after_delay, wait_exponential,
                      wait_fixed, wait_random)

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("demo")
random.seed(1)
calls = {"n": 0}


@retry(stop=stop_after_attempt(5) | stop_after_delay(10),
       wait=wait_exponential(multiplier=0.05, max=1) + wait_random(0, 0.05),
       retry=retry_if_exception_type(ConnectionError),
       before_sleep=before_sleep_log(log, logging.WARNING))
def flaky():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("temporary")
    return "ok"


@retry(retry=retry_if_result(lambda r: r is None), stop=stop_after_attempt(3), wait=wait_fixed(0.01))
def returns_none():
    return None


async def main():
    async for attempt in AsyncRetrying(stop=stop_after_attempt(3), wait=wait_fixed(0.01), reraise=True):
        with attempt:
            if attempt.retry_state.attempt_number < 2:
                raise ValueError("again")
            print("async succeeded on", attempt.retry_state.attempt_number)


print(flaky(), "after", calls["n"], "calls")
print(flaky.statistics["attempt_number"])
try:
    returns_none()
except RetryError as e:
    print("gave up:", e.last_attempt.result())
asyncio.run(main())
