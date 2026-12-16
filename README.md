# From Brief Stimuli to Persistent Neural Waves

Minghan Fan and Floyd Liu · MATH 474 · Macalester College

We use the FitzHugh–Nagumo reaction–diffusion model to study how neural waves
spread after a brief current is switched off.

## Run one experiment

From this folder, install the packages once with
`python3 -m pip install numpy scipy matplotlib pillow`.
Then choose a command below. Each script saves its own output in the current folder.

| Paper | Slides | Command | Output |
| --- | --- | --- | --- |
| Fig. 1 | 7–8 | `python3 phase_plane.py` | Phase portrait and three close-ups |
| Figs. 2–3 | 14–16 | `python3 currents.py` | Five current configurations |
| Figs. 4–5 | 17 | `python3 boundaries.py` | Periodic, Neumann and Dirichlet boundaries |
| Figs. 6–7 | 18 | `python3 initial_conditions.py` | Three equilibria, cosine and sine |
| Fig. 8 | 19 | `python3 long_term.py` | Six snapshots through t = 8000 |
| | 13–19 | `python3 animation.py` | One example GIF of excitation and recovery |

The comparisons save separate PNGs for excitation (`_u`) and recovery (`_v`).
The long run takes 41,000 time steps. To see the wave sooner, try the GIF,
which ends at t = 300. To animate a different case, copy its current,
initial state and boundary condition into `animation.py`.

## Numerical method

The solver in `fhn.py` follows the MATH 474 course notebook
*FitzHugh–Nagumo System* (`FitzHughNagumo.ipynb`). Each step consists of
a half step of FFT diffusion, a full RK23 reaction step and another half
step of diffusion. We use even reflection for no-flux boundaries and odd
reflection for zero Dirichlet boundaries.

The 200 × 200 domain has 160 × 160 cell centers. The time step is 0.2.
Current is on from t = −200 until t = 0, then stays off. The plotting
functions in `plots.py` keep each field's color scale fixed across runs.
