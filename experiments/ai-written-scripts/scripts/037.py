# packages: redis fakeredis
# task: caching, counters and queues with Redis
import json
import time

import fakeredis

r = fakeredis.FakeRedis(decode_responses=True)

r.set("greeting", "hello", ex=60)
print(r.get("greeting"), r.ttl("greeting"))

for _ in range(5):
    r.incr("visits")
print("visits", r.get("visits"))

r.hset("user:1", mapping={"name": "ann", "age": 30})
print(r.hgetall("user:1"))

r.rpush("jobs", *[json.dumps({"id": i}) for i in range(3)])
while (job := r.lpop("jobs")) is not None:
    print("processing", json.loads(job))

r.zadd("scores", {"ann": 50, "bob": 80, "cat": 65})
print(r.zrevrange("scores", 0, -1, withscores=True))

with r.pipeline() as pipe:
    pipe.sadd("tags", "a", "b", "c")
    pipe.scard("tags")
    print(pipe.execute())

pubsub = r.pubsub()
pubsub.subscribe("news")
pubsub.get_message(timeout=1)
r.publish("news", "release")
time.sleep(0.05)
print(pubsub.get_message(timeout=1))

lock = r.lock("resource", timeout=5, blocking_timeout=1)
if lock.acquire():
    print("locked")
    lock.release()
print(sorted(r.scan_iter("*")))
