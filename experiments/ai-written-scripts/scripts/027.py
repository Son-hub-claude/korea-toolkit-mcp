# packages: scipy numpy
# task: statistics, curve fitting and optimization
import numpy as np
from scipy import integrate, interpolate, optimize, signal, stats

rng = np.random.default_rng(3)

a = rng.normal(5.0, 1.0, 100)
b = rng.normal(5.5, 1.0, 100)
result = stats.ttest_ind(a, b, equal_var=False)
print(f"t={result.statistic:.3f} p={result.pvalue:.4f}")


def model(x, amp, rate, offset):
    return amp * np.exp(-rate * x) + offset


x = np.linspace(0, 5, 60)
y = model(x, 3.0, 1.2, 0.5) + rng.normal(0, 0.05, x.size)
params, cov = optimize.curve_fit(model, x, y, p0=[1, 1, 0])
print("fit:", params.round(3), np.sqrt(np.diag(cov)).round(3))

res = optimize.minimize(lambda p: (p[0] - 1) ** 2 + (p[1] + 2) ** 2, x0=[0, 0], method="BFGS")
print("minimum:", res.x.round(4))

area, err = integrate.quad(lambda t: np.exp(-t ** 2), -np.inf, np.inf)
print("integral:", area)

spline = interpolate.CubicSpline(x, y)
print("spline(2.5):", float(spline(2.5)))

sos = signal.butter(4, 0.2, output="sos")
filtered = signal.sosfiltfilt(sos, y)
peaks, _ = signal.find_peaks(np.sin(x * 4), height=0.5)
print(filtered[:5].round(3), len(peaks))
