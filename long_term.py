"""Figure 8. Follow the wave after the two currents switch off at t = 0."""

import matplotlib.pyplot as plt
from fhn import disk1, disk2, equilibrium, simulate
from plots import fields, show_field

times = [0, 300, 1000, 2000, 4000, 8000]
current = 2.0*disk1 - 1.5*disk2
snapshots = simulate(equilibrium(0), "neumann", current, times)

fig, axes = plt.subplots(2, len(times), figsize=(13, 4), layout="constrained")
for i, row in enumerate(axes):
    row[0].set_ylabel(fields[i])
    for ax, pair in zip(row, snapshots):
        image = show_field(ax, pair[i], i)
    fig.colorbar(image, ax=row, shrink=0.85, pad=0.02)

for ax, t in zip(axes[0], times):
    ax.set_title(f"t = {t}")
fig.savefig("long_term.png", dpi=200)
