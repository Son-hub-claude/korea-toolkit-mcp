# packages: sympy
# task: symbolic math, calculus and equation solving
import sympy as sp

x, y = sp.symbols("x y", real=True)
n = sp.symbols("n", integer=True, positive=True)

expr = (x + 1) ** 3 - (x - 1) ** 3
print(sp.expand(expr))
print(sp.factor(x ** 4 - 1))
print(sp.simplify((sp.sin(x) ** 2 + sp.cos(x) ** 2) * x))

f = x ** 2 * sp.exp(-x)
print("derivative:", sp.diff(f, x))
print("integral:", sp.integrate(f, (x, 0, sp.oo)))
print("limit:", sp.limit(sp.sin(x) / x, x, 0))
print("series:", sp.series(sp.cos(x), x, 0, 6))
print("sum:", sp.summation(1 / n ** 2, (n, 1, sp.oo)))

print(sp.solve(x ** 2 - 5 * x + 6, x))
print(sp.solve([x + y - 10, x - y - 2], [x, y]))
print(sp.solveset(sp.sin(x), x, domain=sp.S.Reals))

g = sp.Function("g")
ode = sp.Eq(g(x).diff(x, 2) + g(x), 0)
print(sp.dsolve(ode, g(x)))

M = sp.Matrix([[2, 1], [1, 2]])
print(M.eigenvals(), M.inv(), M.det())

fast = sp.lambdify(x, f, "math")
print(fast(2.0), sp.N(sp.pi, 30))
print(sp.latex(sp.Integral(f, x)))
