"""Figures 6 and 7. Start from each equilibrium and two spatial patterns."""

import numpy as np
from fhn import L, grid, disk1, disk2, equilibrium, simulate
from plots import compare

times = [-200, -100, 0, 10, 40, 120, 300, 400]
current = 2.0*disk1 - 1.5*disk2
x, y = np.meshgrid(grid, grid, indexing="ij")
initial_conditions = {
    "Stable node": equilibrium(0),
    "Saddle": equilibrium(1),
    "Unstable spiral": equilibrium(2),
    "Cosine": (np.cos(np.pi*x/L), 0.1*np.cos(np.pi*y/L)),
    "Sine": (np.sin(np.pi*x/L), 0.1*np.sin(np.pi*y/L)),
}

rows = {}
for name, initial in initial_conditions.items():
    rows[name] = simulate(initial, "neumann", current, times)

compare(rows, times, "initial_conditions")
