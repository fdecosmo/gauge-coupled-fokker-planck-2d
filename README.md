# 2D SU(2) Gauge-Coupled Fokker-Planck System Solver

2D numerical extension of the gauge-coupled Fokker–Planck framework introduced in:
> **De Cosmo, Di Natale, and Cieri (2026)**, *"A Gauge-Inspired Coupled Fokker–Planck System for Multistate Stochastic Dynamics: Formalism and 1-D Numerical Implementation"*.

---

## 1. Repository Files

- `fokker_planck_coupled_solver_2D.py`: Core 2D numerical solver engine implementing the coupled Fokker–Planck system using an inverted operator-splitting scheme and a 2D MPDATA advective transport algorithm with cross-derivative corrections.
- `fokker_planck_coupled_plot_2D.py`: Post-processing visualization script to display static initial/final marginal probability density profiles ($P_x(x)$, $P_y(y)$) and 2D iso-density contours in the $(x, y)$ plane.
- `fokker_planck_coupled_animated_plot_2D.py`: Interactive visualization script generating real-time animations of the temporal evolution of the marginals and 2D iso-density contours for all coupled probability sectors.

---

## 2. Governing Equations & Numerical Algorithm

The code solves a coupled triplet of non-linear 2D Fokker–Planck equations for sectors $a \in \{1, 2, 3\}$ on $\Omega = [x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}]$:

$$\frac{\partial P_a}{\partial t} = -\nabla \cdot \left[ \mathbf{v}_a(x, y) P_a \right] + D_a \nabla^2 P_a + I_a[P, \mathbf{J}, g]$$

where:
- $P_a(x, y, t)$: 2D probability density distribution of sector $a$.
- $\mathbf{v}_a(x, y) = \big(v_{a,x}(x, y),\, v_{a,y}(x, y)\big)$: Spatially dependent 2D drift velocity vector field.
- $D_a$: Constant isotropic diffusion coefficient for sector $a$.
- $\mathbf{J}_a(x, y, t) = \big(J_{a,x}(x, y, t),\, J_{a,y}(x, y, t)\big)$: Local physical probability current density vector, defined as:
  $$\mathbf{J}_a(x, y, t) = \mathbf{v}_a(x, y) P_a(x, y, t) - D_a \nabla P_a(x, y, t)$$
- $I_a(x, y, t)$: Non-local gauge coupling source term containing 2D spatial domain integrals ($\Gamma$) and time-memory accumulators ($\Theta$) up to quadratic order $\mathcal{O}(g^2)$.
- $g$: Global non-Abelian $SU(2)$ gauge coupling constant. Setting $g = 0.0$ recovers uncoupled 2D Fokker–Planck evolution.

---

## 3. Execution & Usage

Run standalone 2D solver with terminal diagnostic logs:

    python fokker_planck_coupled_solver_2D.py

Generate static plots of initial vs. final marginals and $(x, y)$ contour lines:

    python fokker_planck_coupled_plot_2D.py

Run interactive real-time animation of 2D time evolution:

    python fokker_planck_coupled_animated_plot_2D.py

---

## 4. Parameter Configuration & Customization

All physical, numerical, and initial parameters are defined inside the `run_simulation()` function in `fokker_planck_coupled_solver_2D.py`:

### a) Grid & Integration Parameters

    Nx = 60                # Spatial grid resolution along x (number of nodes)
    Ny = 60                # Spatial grid resolution along y (number of nodes)
    x_vals = [0, 10]       # Spatial domain range [x_min, x_max]
    y_vals = [0, 10]       # Spatial domain range [y_min, y_max]
    dt = 0.0005            # Time step size (seconds, satisfies 2D CFL bound)
    t_final = 1.0          # Total simulation time (seconds)

### b) Gauge Coupling Parameter

    g = 0.2                # Interaction strength (g = 0.0 for uncoupled)

### c) 2D Drift Vector Fields $\mathbf{v}_a(x, y)$

Arbitrary spatially dependent 2D vector functions returning $(v_{a,x}, v_{a,y})$ per sector.
Examples (Linear 2D Ornstein–Uhlenbeck drift $\mathbf{v}_a(x, y) = (\alpha_{a,x} x,\, \alpha_{a,y} y)$):

    drift_funcs = [
        lambda x, y: (0.3 * x, 0.3 * y),   # Sector 1 drift vector field
        lambda x, y: (0.5 * x, 0.5 * y),   # Sector 2 drift vector field
        lambda x, y: (0.7 * x, 0.7 * y)    # Sector 3 drift vector field
    ]

### d) Diffusion Coefficients $D_a$

Arbitrary positive scalar constants defined per sector.

    diff_coeffs = [0.10, 0.15, 0.20]  # [D_1, D_2, D_3]

### e) Initial Conditions $P_a(x, y, 0)$

Arbitrary non-negative 2D distribution profiles normalized to unit integrated probability ($\iint_\Omega P_a(x,y,0)\,dx\,dy = 1$).
Example (2D Gaussians centered at $(x, y) = (5.0, 5.0)$):

    Ps = [init_gauss_2d(X, Y, cx=5.0, cy=5.0, width=1.0, dx=dx, dy=dy) for _ in range(3)]

---

## 5. Citation

There is currently no dedicated manuscript for the 2D implementation. If you use this codebase in your research, please cite the foundational 1D formalism and numerical paper:

    @article{DeCosmo2026,
    author        = {De Cosmo, Francesco Pio and Di Natale, Gianluca and Cieri, Leandro}, 
    title         = {A Gauge-Inspired Coupled {Fokker--Planck} System for Multistate Stochastic Dynamics: Formalism and {1-D} Numerical Implementation},
    journal       = {arXiv preprint arXiv:2610.14052},
    eprint        = {2610.14052},
    archiveprefix = {arXiv},
    primaryclass  = {physics.comp-ph},
    year          = {2026},
    doi           = {10.48550/arXiv.2610.14052}
    }
