"""FitzHugh–Nagumo solver adapted from the MATH 474 notebook FitzHughNagumo.ipynb."""

import numpy as np
from scipy.fftpack import fft2, ifft2, fftfreq
from scipy.integrate import solve_ivp

a, b, epsilon = 0.2, 2.0, 0.01
L, N = 200.0, 160
dt = 0.2
D = 1.0  # Both variables have the same diffusion coefficient.

# The boundaries fall halfway between a grid point and its reflection.
grid = (np.arange(N) + 0.5) * L / N
x, y = grid[:, None], grid[None, :]
disk1 = (x - 65)**2 + (y - 85)**2 <= 25**2
disk2 = (x - 106.25)**2 + (y - 97.5)**2 <= 25**2

# The three roots give the stable node, saddle and unstable spiral, in order.
u_eq = np.sort(np.roots([b, 0, 1 - b, a]))
v_eq = (u_eq + a) / b


def equilibrium(i):
    return np.full((N, N), u_eq[i]), np.full((N, N), v_eq[i])


def reactiondiffusion_f(u, v):
    return u - u**3 - v


def reactiondiffusion_g(u, v):
    return epsilon * (u - b*v + a)


def my_heatstep(z, boundary, factor):
    # Even reflection for Neumann, odd reflection for Dirichlet.
    if boundary != "periodic":
        sign = {"neumann": 1, "dirichlet": -1}[boundary]
        z = np.concatenate((z, sign*z[::-1, :]), axis=0)
        z = np.concatenate((z, sign*z[:, ::-1]), axis=1)
    return ifft2(fft2(z) * factor).real[:N, :N]


def myreactionstep_solveivp(u, v, current):
    n = u.size
    current = np.asarray(current).ravel()

    def f(t, Y):
        uu, vv = Y[:n], Y[n:]
        du = reactiondiffusion_f(uu, vv) + current
        dv = reactiondiffusion_g(uu, vv)
        return np.concatenate((du, dv))

    Y0 = np.concatenate((u.ravel(), v.ravel()))
    sol = solve_ivp(f, (0, dt), Y0, method="RK23", rtol=1e-4, atol=1e-4, t_eval=[dt])
    if not sol.success:
        raise RuntimeError(sol.message)
    end = sol.y[:, -1]
    return end[:n].reshape(u.shape), end[n:].reshape(v.shape)


def mycombinedstep(u, v, current, boundary, factor):
    # Strang splitting: half diffusion, full reaction, half diffusion.
    u = my_heatstep(u, boundary, factor)
    v = my_heatstep(v, boundary, factor)
    u, v = myreactionstep_solveivp(u, v, current)
    u = my_heatstep(u, boundary, factor)
    v = my_heatstep(v, boundary, factor)
    return u, v


def simulate(initial, boundary, current, times):
    """Return (u, v) at the requested times, in increasing order."""
    u, v = initial
    # Reflection doubles the domain length and keeps the same grid spacing.
    size = N if boundary == "periodic" else 2*N
    k = 2*np.pi * fftfreq(size, d=L/N)
    factor = np.exp(-D * dt/2 * (k[:, None]**2 + k[None, :]**2))

    step = round(-200 / dt)
    snapshots = []
    for t in times:
        while step < round(t / dt):
            I = current if step < 0 else 0.0
            u, v = mycombinedstep(u, v, I, boundary, factor)
            step += 1
        snapshots.append((u.copy(), v.copy()))
    return snapshots
