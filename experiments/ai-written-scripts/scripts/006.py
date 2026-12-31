# packages: numpy
# task: matrix statistics and linear algebra
import numpy as np

rng = np.random.default_rng(42)
data = rng.normal(loc=50, scale=10, size=(100, 4))

print("mean:", data.mean(axis=0).round(2))
print("std:", data.std(axis=0, ddof=1).round(2))

normalized = (data - data.mean(axis=0)) / data.std(axis=0)
cov = np.cov(normalized, rowvar=False)
eigvals, eigvecs = np.linalg.eigh(cov)
order = np.argsort(eigvals)[::-1]
print("eigenvalues:", eigvals[order].round(3))

A = np.array([[3.0, 1.0], [1.0, 2.0]])
b = np.array([9.0, 8.0])
x = np.linalg.solve(A, b)
print("solution:", x)

values, counts = np.unique(rng.integers(0, 5, size=50), return_counts=True)
print(dict(zip(values.tolist(), counts.tolist())))

windows = np.lib.stride_tricks.sliding_window_view(data[:10, 0], 3)
print("rolling mean:", windows.mean(axis=1).round(2))
print("95th percentile:", np.percentile(data, 95))
