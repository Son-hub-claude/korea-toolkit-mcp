# packages: tqdm
# task: progress bars for loops and threads
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from tqdm import tqdm, trange
from tqdm.contrib.concurrent import thread_map


def work(x):
    time.sleep(0.01)
    return x * x


total = 0
for i in trange(50, desc="simple"):
    total += work(i)

with tqdm(total=1000, unit="B", unit_scale=True, desc="download") as bar:
    for _ in range(20):
        time.sleep(0.01)
        bar.update(50)

with ThreadPoolExecutor(max_workers=8) as pool:
    futures = [pool.submit(work, i) for i in range(100)]
    results = [f.result() for f in tqdm(as_completed(futures), total=len(futures), desc="threads")]

mapped = thread_map(work, range(60), max_workers=6, desc="thread_map")

pbar = tqdm(["a", "b", "c"], leave=False)
for item in pbar:
    pbar.set_description(f"item {item}")
    pbar.set_postfix(loss=0.1, step=item)
    tqdm.write(f"processed {item}")

print(total, sum(results), sum(mapped))
