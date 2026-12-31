# packages: apscheduler
# task: background job scheduler
import logging
import time
from datetime import datetime, timedelta

from apscheduler.events import EVENT_JOB_ERROR, EVENT_JOB_EXECUTED
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

logging.getLogger("apscheduler").setLevel(logging.CRITICAL)
results = []


def tick(label):
    results.append(label)
    print(datetime.now().strftime("%H:%M:%S"), label)


def broken():
    raise RuntimeError("boom")


def listener(event):
    if event.exception:
        print("job failed:", event.job_id, event.exception)


scheduler = BackgroundScheduler(timezone="UTC", job_defaults={"coalesce": True, "max_instances": 1})
scheduler.add_listener(listener, EVENT_JOB_EXECUTED | EVENT_JOB_ERROR)
scheduler.add_job(tick, "interval", seconds=1, args=["interval"], id="every_second")
scheduler.add_job(tick, "date", run_date=datetime.now().astimezone() + timedelta(seconds=2), args=["once"])
scheduler.add_job(tick, CronTrigger.from_crontab("0 9 * * mon-fri", timezone="UTC"), args=["cron"], id="weekday")
scheduler.add_job(broken, "date", id="broken")

scheduler.start()
for job in scheduler.get_jobs():
    print(job.id, job.next_run_time)
time.sleep(3.5)
scheduler.pause_job("every_second")
scheduler.remove_job("weekday")
scheduler.shutdown(wait=True)
print(results)
