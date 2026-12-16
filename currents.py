"""Figures 2 and 3. Change the current while keeping the tissue initially at rest."""

from fhn import disk1, disk2, equilibrium, simulate
from plots import compare

times = [-100, 0, 10, 40, 120, 300]
currents = {
    "Weak\n+0.1": 0.1*disk1,
    "Strong\n+2.0": 2.0*disk1,
    "Negative\n−1.5": -1.5*disk1,
    "Strong + weak\n+2.0, +0.1": 2.0*disk1 + 0.1*disk2,
    "Opposite signs\n+2.0, −1.5": 2.0*disk1 - 1.5*disk2,
}

rows = {}
for name, current in currents.items():
    rows[name] = simulate(equilibrium(0), "neumann", current, times)

compare(rows, times, "currents", currents)
