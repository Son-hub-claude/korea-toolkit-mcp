# packages: celery
# task: Celery tasks with chaining
from celery import Celery, chain, chord, group
from celery.schedules import crontab

app = Celery("tasks", broker="memory://", backend="cache+memory://")
app.conf.update(task_always_eager=True, task_eager_propagates=True, task_serializer="json")


@app.task
def add(x, y):
    return x + y


@app.task
def total(values):
    return sum(values)


@app.task(bind=True, max_retries=3, default_retry_delay=0)
def flaky(self, n):
    if self.request.retries < n:
        raise self.retry(exc=ValueError("not yet"))
    return f"ok after {self.request.retries} retries"


app.conf.beat_schedule = {
    "nightly": {"task": add.name, "schedule": crontab(hour=2, minute=0), "args": (1, 1)},
}

print(add.delay(2, 3).get())
print(add.apply_async(args=(10, 5), countdown=1).get())
print(chain(add.s(1, 2), add.s(3), add.s(4)).apply_async().get())
print(group(add.s(i, i) for i in range(5)).apply_async().get())
print(chord((add.s(i, 1) for i in range(4)), total.s()).apply_async().get())
print(flaky.delay(2).get())
print(sorted(name for name in app.tasks if not name.startswith("celery.")))
print(app.conf.beat_schedule)
