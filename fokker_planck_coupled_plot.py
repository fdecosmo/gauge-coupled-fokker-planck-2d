"""
Final State Plotting Script for 2D Fokker-Planck Coupled Solver
===============================================================
Imports the 2D numerical solver module and generates a static 3-panel plot:
  - Left:   X-Marginal density P_x(x) at t=0 and t=t_final
  - Center: Y-Marginal density P_y(y) at t=0 and t=t_final
  - Right:  2D Iso-density contour lines in the (x, y) plane at t=0 and t=t_final
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from fokker_planck_coupled_solver_2D import run_simulation


def plot_final_state():
    """Runs the 2D simulation and renders marginals and 2D contour lines."""
    # Execute numerical core without history tracking for optimal computational performance
    results = run_simulation(save_history=False, verbose=False)

    x_vals = results['x_vals']
    y_vals = results['y_vals']
    X = results['X']
    Y = results['Y']
    dx = x_vals[1] - x_vals[0]
    dy = y_vals[1] - y_vals[0]

    Ps_init = results['Ps_init']
    Ps_final = results['Ps_final']
    t_final = results['t_final']
    N_dist = results['N_dist']

    # 1D marginal probability densities:
    # P_x(x) = int P(x, y) dy   and   P_y(y) = int P(x, y) dx
    Px_init = [np.sum(p, axis=1) * dy for p in Ps_init]
    Py_init = [np.sum(p, axis=0) * dx for p in Ps_init]

    Px_final = [np.sum(p, axis=1) * dy for p in Ps_final]
    Py_final = [np.sum(p, axis=0) * dx for p in Ps_final]

    colors = ['blue', 'green', 'red', 'purple', 'orange'][:N_dist]
    labels = [f"P{i+1}" for i in range(N_dist)]

    fig, (ax_x, ax_y, ax_xy) = plt.subplots(1, 3, figsize=(17, 5.2))

    # -------------------------------------------------------------------------
    # Panel 1: X-Marginal P_x(x)
    # -------------------------------------------------------------------------
    for i in range(N_dist):
        ax_x.plot(x_vals, Px_init[i], '--', color=colors[i], alpha=0.4, linewidth=1.5, label=f"{labels[i]} Initial ($t=0$)")
        ax_x.plot(x_vals, Px_final[i], '-', color=colors[i], linewidth=2.0, label=f"{labels[i]} Final ($t={t_final}$s)")

    ax_x.set_title("Marginal Density $P_x(x)$", fontsize=12, fontweight='bold')
    ax_x.set_xlabel("Spatial coordinate $x$", fontsize=11)
    ax_x.set_ylabel("Marginal Probability Density", fontsize=11)
    ax_x.grid(True, linestyle='--', alpha=0.5)
    ax_x.set_xlim(x_vals[0], x_vals[-1])
    ax_x.set_ylim(-0.05, 0.65)
    ax_x.legend(loc="upper right", fontsize=8.5, framealpha=0.9)

    # -------------------------------------------------------------------------
    # Panel 2: Y-Marginal P_y(y)
    # -------------------------------------------------------------------------
    for i in range(N_dist):
        ax_y.plot(y_vals, Py_init[i], '--', color=colors[i], alpha=0.4, linewidth=1.5, label=f"{labels[i]} Initial ($t=0$)")
        ax_y.plot(y_vals, Py_final[i], '-', color=colors[i], linewidth=2.0, label=f"{labels[i]} Final ($t={t_final}$s)")

    ax_y.set_title("Marginal Density $P_y(y)$", fontsize=12, fontweight='bold')
    ax_y.set_xlabel("Spatial coordinate $y$", fontsize=11)
    ax_y.set_ylabel("Marginal Probability Density", fontsize=11)
    ax_y.grid(True, linestyle='--', alpha=0.5)
    ax_y.set_xlim(y_vals[0], y_vals[-1])
    ax_y.set_ylim(-0.05, 0.65)
    ax_y.legend(loc="upper right", fontsize=8.5, framealpha=0.9)

    # -------------------------------------------------------------------------
    # Panel 3: 2D Contour Lines in the (x, y) Plane
    # -------------------------------------------------------------------------
    for i in range(N_dist):
        levels_init = np.linspace(0.2 * Ps_init[i].max(), 0.85 * Ps_init[i].max(), 4)
        ax_xy.contour(X, Y, Ps_init[i], levels=levels_init, colors=colors[i], linestyles='--', linewidths=1.3, alpha=0.45)

        p_max = Ps_final[i].max()
        if p_max > 1e-8:
            levels_final = np.linspace(0.2 * p_max, 0.85 * p_max, 4)
            ax_xy.contour(X, Y, Ps_final[i], levels=levels_final, colors=colors[i], linestyles='-', linewidths=1.8)

    legend_handles = [
        Line2D([0], [0], color=colors[i], lw=2, label=f"{labels[i]} Final ($t={t_final}$s)")
        for i in range(N_dist)
    ] + [
        Line2D([0], [0], color='gray', lw=1.5, ls='--', alpha=0.6, label="Initial contours ($t=0$)")
    ]

    ax_xy.set_title("Iso-Density Contours in $(x, y)$", fontsize=12, fontweight='bold')
    ax_xy.set_xlabel("Spatial coordinate $x$", fontsize=11)
    ax_xy.set_ylabel("Spatial coordinate $y$", fontsize=11)
    ax_xy.set_xlim(x_vals[0], x_vals[-1])
    ax_xy.set_ylim(y_vals[0], y_vals[-1])
    ax_xy.set_aspect('equal')
    ax_xy.grid(True, linestyle='--', alpha=0.5)
    ax_xy.legend(handles=legend_handles, loc="upper right", fontsize=8.5, framealpha=0.9)

    fig.suptitle("2D Coupled Fokker-Planck System: Marginals & $(x,y)$ Contours", fontsize=13, fontweight='bold')
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    plot_final_state()
