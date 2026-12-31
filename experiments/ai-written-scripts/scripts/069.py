# packages: loguru
# task: logging with rotation and structured context
import sys

from loguru import logger

logger.remove()
logger.add(sys.stdout, level="INFO", colorize=False,
           format="{time:HH:mm:ss} | {level: <8} | {name}:{line} - {message} {extra}")
logger.add("app.log", rotation="1 MB", retention="7 days", compression="zip", level="DEBUG")
logger.add("events.jsonl", serialize=True, filter=lambda r: "event" in r["extra"])

logger.debug("debug only goes to file")
logger.info("Server starting on port {}", 8080)
logger.success("Ready")
logger.bind(event="login", user="ann").info("user logged in")

with logger.contextualize(request_id="abc"):
    logger.warning("slow response: {ms} ms", ms=900)


@logger.catch
def divide(a, b):
    return a / b


divide(1, 0)

logger.level("AUDIT", no=25, color="<yellow>")
logger.log("AUDIT", "record changed")


@logger.catch(reraise=False, message="job failed")
def job():
    raise KeyError("missing")


job()
logger.opt(lazy=True).debug("expensive: {}", lambda: sum(range(1000)))
logger.complete()
print(open("events.jsonl").read()[:200])
