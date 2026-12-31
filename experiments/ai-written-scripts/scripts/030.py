# packages: psutil
# task: system resource monitor
import os
import time
from datetime import datetime

import psutil


def gb(n):
    return f"{n / 1024 ** 3:.2f} GB"


print("boot:", datetime.fromtimestamp(psutil.boot_time()))
print("cpus:", psutil.cpu_count(logical=False), "physical,", psutil.cpu_count(), "logical")
print("per-cpu %:", psutil.cpu_percent(interval=0.5, percpu=True))

mem = psutil.virtual_memory()
print("memory:", gb(mem.used), "/", gb(mem.total), f"({mem.percent}%)")
print("swap:", psutil.swap_memory().percent, "%")

for part in psutil.disk_partitions():
    try:
        usage = psutil.disk_usage(part.mountpoint)
    except PermissionError:
        continue
    print(part.mountpoint, part.fstype, f"{usage.percent}% used")

net = psutil.net_io_counters()
time.sleep(1)
net2 = psutil.net_io_counters()
print("sent/s:", net2.bytes_sent - net.bytes_sent, "recv/s:", net2.bytes_recv - net.bytes_recv)

procs = []
for p in psutil.process_iter(["pid", "name", "memory_info"]):
    if p.info["memory_info"]:
        procs.append(p.info)
for info in sorted(procs, key=lambda i: i["memory_info"].rss, reverse=True)[:5]:
    print(info["pid"], info["name"], gb(info["memory_info"].rss))

me = psutil.Process(os.getpid())
with me.oneshot():
    print(me.name(), me.num_threads(), me.memory_info().rss)
