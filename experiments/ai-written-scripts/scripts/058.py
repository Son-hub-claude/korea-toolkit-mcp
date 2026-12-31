# packages: structlog
# task: structured JSON logging
import logging
import sys

import structlog

logging.basicConfig(format="%(message)s", stream=sys.stdout, level=logging.INFO)

structlog.configure(
    processors=[
        structlog.contextvars.merge_contextvars,
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.processors.TimeStamper(fmt="iso", utc=True),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.JSONRenderer(),
    ],
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)

log = structlog.get_logger("app")
structlog.contextvars.bind_contextvars(request_id="r-123")

log.info("request_started", path="/users", method="GET")
user_log = log.bind(user_id=42)
user_log.warning("slow_query", ms=830)
user_log.debug("hidden")

try:
    1 / 0
except ZeroDivisionError:
    user_log.exception("failed")

with structlog.testing.capture_logs() as captured:
    structlog.get_logger().info("in_test", value=1)

structlog.contextvars.clear_contextvars()
log.info("done")
print(captured)
