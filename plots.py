"""Plot the same color scale for each field across all experiments."""

import matplotlib.pyplot as plt
import numpy as np

fields = ["Excitation u", "Recovery v"]
limits = [1.7, 0.35]


def show_field(ax, z, i):
    ax.set(xticks=[], yticks=[])
    return ax.imshow(z.T, origin="lower", cmap="magma", vmin=-limits[i], vmax=limits[i])


def compare(rows, times, filename, currents=None):
    # The current comparison has one extra column showing the stimulus.
    start = 1 if currents is not None else 0
    cols = len(times) + start
    for i, variable in enumerate(["u", "v"]):
        fig, axes = plt.subplots(len(rows), cols, layout="constrained",
                                 figsize=(1.5*cols + 1.8, 1.5*len(rows) + 0.6))
        for row, (name, snapshots) in zip(axes, rows.items()):
            row[0].set_ylabel(name, rotation=0, ha="right", va="center", labelpad=8)
            if currents is not None:
                row[0].imshow(np.sign(currents[name].T), origin="lower", cmap="bwr",
                              vmin=-1, vmax=1)
                row[0].set(xticks=[], yticks=[])
            for ax, pair in zip(row[start:], snapshots):
                image = show_field(ax, pair[i], i)

        if currents is not None:
            axes[0, 0].set_title("Current sign")
        for ax, t in zip(axes[0, start:], times):
            ax.set_title(f"t = {t}")
        fig.colorbar(image, ax=axes[:, start:], label=fields[i], shrink=0.8, pad=0.02)
        fig.savefig(f"{filename}_{variable}.png", dpi=200)
        plt.close(fig)
