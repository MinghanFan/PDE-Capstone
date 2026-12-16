"""Figures 4 and 5. Change only the boundary condition."""

from fhn import disk1, disk2, equilibrium, simulate
from plots import compare

times = [-100, 0, 10, 40, 120, 300]
current = 2.0*disk1 - 1.5*disk2

rows = {}
for boundary in ["periodic", "neumann", "dirichlet"]:
    rows[boundary.capitalize()] = simulate(equilibrium(0), boundary, current, times)

compare(rows, times, "boundaries")
