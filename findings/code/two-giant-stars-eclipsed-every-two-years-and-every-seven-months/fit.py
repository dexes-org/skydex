"""Period fit. Usage: python3 fit.py light_curve.csv period first_eclipse_mjd second_eclipse_phase"""
import sys, numpy as np, pandas as pd
from scipy.optimize import least_squares
g = pd.read_csv(sys.argv[1]); P0, T0, S0 = map(float, sys.argv[2:5])
t, r, y = g.mjd.values, (g.light == "Red light").values, 100 - g.percent.values
def model(p):
    a, b = [np.clip((p[2] / 2 - abs((t - p[1] - s * p[0] + p[0] / 2) % p[0] - p[0] / 2)) / p[3], 0, 1) for s in (0, p[8])]
    return a * np.where(r, p[4], p[5]) + b * np.where(r, p[6], p[7])
f = least_squares(lambda p: (y - model(p)) / np.where(r, 1.5, 2.2), [P0, T0, 15, 4, 15, 20, 5, 5, S0], loss="soft_l1", x_scale=[.1, 1, 1, 1, 1, 1, 1, 1, .01])
e = np.sqrt(np.diag(np.linalg.inv(f.jac.T @ f.jac)) * max(1, 2 * f.cost / (len(y) - 9)))
for n, v, s in zip("period mid_eclipse length ingress main_red main_green second_red second_green second_phase".split(), f.x, e): print(f"{n:15s} {v:10.3f} +- {s:.3f}")
