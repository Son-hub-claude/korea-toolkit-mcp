# packages: numba numpy
# task: speed up numeric loops with Numba
import time

import numpy as np
from numba import njit, prange, vectorize, float64


@njit(cache=False)
def monte_carlo_pi(n, seed):
    np.random.seed(seed)
    inside = 0
    for _ in range(n):
        x, y = np.random.random(), np.random.random()
        if x * x + y * y <= 1.0:
            inside += 1
    return 4.0 * inside / n


@njit(parallel=True, fastmath=True)
def pairwise_min_distance(points):
    n = points.shape[0]
    out = np.empty(n)
    for i in prange(n):
        best = np.inf
        for j in range(n):
            if i != j:
                d = np.sqrt(np.sum((points[i] - points[j]) ** 2))
                best = min(best, d)
        out[i] = best
    return out


@vectorize([float64(float64, float64)])
def clipped_ratio(a, b):
    return min(a / (b + 1e-9), 10.0)


monte_carlo_pi(10, 0)
start = time.perf_counter()
pi = monte_carlo_pi(5_000_000, 1)
print(f"pi={pi:.4f} in {time.perf_counter() - start:.3f}s")
print("python version:", monte_carlo_pi.py_func(10_000, 1))

pts = np.random.default_rng(0).random((800, 3))
print(pairwise_min_distance(pts)[:5])
print(clipped_ratio(np.arange(5.0), np.arange(5.0)[::-1]))
