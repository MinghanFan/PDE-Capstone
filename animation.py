"""Save one simulation as a GIF for the slides."""

import matplotlib.pyplot as plt
from matplotlib.animation import PillowWriter
from fhn import disk1, disk2, equilibrium, simulate
from plots import fields, show_field

times = range(-200, 301, 5)  # For the long run, use range(-200, 8001, 20).
current = 2.0*disk1 - 1.5*disk2
snapshots = simulate(equilibrium(0), "neumann", current, times)

fig, axes = plt.subplots(1, 2, figsize=(8, 4), layout="constrained")
images = []
for i, ax in enumerate(axes):
    image = show_field(ax, snapshots[0][i], i)
    ax.set_title(fields[i])
    fig.colorbar(image, ax=ax, shrink=0.8)
    images.append(image)

writer = PillowWriter(fps=10)
with writer.saving(fig, "wave.gif", dpi=90):
    for t, (u, v) in zip(times, snapshots):
        fig.suptitle(f"t = {t}")
        images[0].set_data(u.T)
        images[1].set_data(v.T)
        writer.grab_frame()
