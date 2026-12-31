# packages: schedule
# task: run jobs on a schedule
import datetime as dt
import time

import schedule

log = []


def heartbeat():
    log.append(("heartbeat", dt.datetime.now()))
    print("beat")


def report(name):
    print("report for", name)


def one_off():
    print("running once")
    return schedule.CancelJob


schedule.every(1).seconds.do(heartbeat).tag("monitor")
schedule.every(2).seconds.do(report, name="ops").tag("reports")
schedule.every().day.at("09:00").do(report, name="daily").tag("reports")
schedule.every().monday.at("18:30").do(report, name="weekly")
schedule.every(1).seconds.do(one_off)
schedule.every(1).to(3).seconds.until(dt.timedelta(seconds=4)).do(lambda: print("random interval"))

for job in schedule.get_jobs():
    print(job)

deadline = time.time() + 5
while time.time() < deadline:
    schedule.run_pending()
    time.sleep(0.2)

print("next run:", schedule.next_run())
print("idle seconds:", schedule.idle_seconds())
schedule.clear("reports")
print(len(schedule.get_jobs()), "jobs left")
print(len(log), "heartbeats")
schedule.clear()
