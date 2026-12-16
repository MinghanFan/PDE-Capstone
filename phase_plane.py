"""Figure 1. The unforced reaction system and a close view of each equilibrium."""

import matplotlib.pyplot as plt
import numpy as np
from fhn import u_eq, v_eq, reactiondiffusion_f, reactiondiffusion_g


def phase_plane(ax, u_min, u_max, v_min, v_max):
    u, v = np.meshgrid(np.linspace(u_min, u_max, 200), np.linspace(v_min, v_max, 200))
    du = reactiondiffusion_f(u, v)
    dv = reactiondiffusion_g(u, v)
    ax.streamplot(u, v, du, dv, color="tab:blue", linewidth=0.9)
    ax.scatter(u_eq, v_eq, s=30, color="firebrick", zorder=3)
    ax.set(xlim=(u_min, u_max), ylim=(v_min, v_max), xlabel="Excitation u", ylabel="Recovery v")
    ax.ticklabel_format(useOffset=False)


fig, axes = plt.subplots(2, 2, figsize=(11, 8), layout="constrained")
phase_plane(axes[0, 0], -1.25, 1.25, -0.52, 0.63)
axes[0, 0].set_title("All three equilibria")

names = ["Stable node", "Saddle", "Unstable spiral"]
for ax, u, v, name in zip(axes.flat[1:], u_eq, v_eq, names):
    phase_plane(ax, u - 0.006, u + 0.006, v - 0.00075, v + 0.00075)
    ax.set_title(name)

fig.savefig("phase_plane.png", dpi=200)
