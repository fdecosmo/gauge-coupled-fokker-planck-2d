"""
Animation and Visualization Script for 2D Fokker-Planck Coupled Solver
======================================================================
Imports the 2D numerical solver module and generates an interactive 3-panel
Matplotlib animation showing:
  - Left:   Real-time X-Marginal density P_x(x, t)
  - Center: Real-time Y-Marginal density P_y(y, t)
  - Right:  Real-time 2D iso-density contour lines in the (x, y) plane
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.animation import FuncAnimation
from fokker_planck_coupled_solver_2D import run_simulation


def build_animation():
    """Runs the 2D simulation and launches the interactive 3-panel line animation."""
    # Execute numerical core with history enabled and logging disabled
    results = run_simulation(save_history=True, verbose=False)

    x_vals = results['x_vals']
    y_vals = results['y_vals']
    X = results['X']
    Y = results['Y']
    dx = x_vals[1] - x_vals[0]
    dy = y_vals[1] - y_vals[0]

    Ps_init = results['Ps_init']
    storia_ps = results['STORIA_Ps']
    dt = results['dt']
    t_final = results['t_final']
    N_dist = results['N_dist']

    # Precompute 1D marginals for initial state and all saved time steps
    Px_init = [np.sum(p, axis=1) * dy for p in Ps_init]
    Py_init = [np.sum(p, axis=0) * dx for p in Ps_init]

    storia_px = [[np.sum(frame[i], axis=1) * dy for i in range(N_dist)] for frame in storia_ps]
    storia_py = [[np.sum(frame[i], axis=0) * dx for i in range(N_dist)] for frame in storia_ps]

    colors = ['blue', 'green', 'red', 'purple', 'orange'][:N_dist]
    labels = [f"P{i+1}" for i in range(N_dist)]

    fig, (ax_x, ax_y, ax_xy) = plt.subplots(1, 3, figsize=(17, 5.2))
    lines_x = []
    lines_y = []

    # -------------------------------------------------------------------------
    # Panels 1 & 2: Static Initial References (dashed) & Real-time Lines (solid)
    # -------------------------------------------------------------------------
    for i in range(N_dist):
        ax_x.plot(x_vals, Px_init[i], '--', color=colors[i], alpha=0.3, label=f"{labels[i]} Initial (t=0)")
        lx, = ax_x.plot([], [], color=colors[i], lw=2, label=f"{labels[i]} Real-time")
        lines_x.append(lx)

        ax_y.plot(y_vals, Py_init[i], '--', color=colors[i], alpha=0.3, label=f"{labels[i]} Initial (t=0)")
        ly, = ax_y.plot([], [], color=colors[i], lw=2, label=f"{labels[i]} Real-time")
        lines_y.append(ly)

    ax_x.set_title("Marginal Density $P_x(x, t)$", fontsize=12, fontweight='bold')
    ax_x.set_xlabel("x")
    ax_x.set_ylabel("Marginal Probability Density")
    ax_x.grid(True, linestyle='--', alpha=0.5)
    ax_x.set_xlim(x_vals[0], x_vals[-1])
    ax_x.set_ylim(-0.05, 0.65)
    ax_x.legend(loc="upper right", fontsize=8.5)

    ax_y.set_title("Marginal Density $P_y(y, t)$", fontsize=12, fontweight='bold')
    ax_y.set_xlabel("y")
    ax_y.set_ylabel("Marginal Probability Density")
    ax_y.grid(True, linestyle='--', alpha=0.5)
    ax_y.set_xlim(y_vals[0], y_vals[-1])
    ax_y.set_ylim(-0.05, 0.65)
    ax_y.legend(loc="upper right", fontsize=8.5)

    # -------------------------------------------------------------------------
    # Panel 3: 2D Contour Lines in the (x, y) Plane
    # -------------------------------------------------------------------------
    def draw_init_contours():
        for i in range(N_dist):
            levels_init = np.linspace(0.2 * Ps_init[i].max(), 0.85 * Ps_init[i].max(), 4)
            ax_xy.contour(X, Y, Ps_init[i], levels=levels_init, colors=colors[i], linestyles='--', linewidths=1.2, alpha=0.35)

    legend_handles = [
        Line2D([0], [0], color=colors[i], lw=2, label=f"{labels[i]} Real-time")
        for i in range(N_dist)
    ] + [
        Line2D([0], [0], color='gray', lw=1.2, ls='--', alpha=0.5, label="Initial (t=0)")
    ]

    def style_xy_axis():
        ax_xy.set_title("Iso-Density Contours in $(x, y)$", fontsize=12, fontweight='bold')
        ax_xy.set_xlabel("x")
        ax_xy.set_ylabel("y")
        ax_xy.set_xlim(x_vals[0], x_vals[-1])
        ax_xy.set_ylim(y_vals[0], y_vals[-1])
        ax_xy.set_aspect('equal')
        ax_xy.grid(True, linestyle='--', alpha=0.5)
        ax_xy.legend(handles=legend_handles, loc="upper right", fontsize=8.5)

    draw_init_contours()
    style_xy_axis()
    
    fig.suptitle("2D Coupled Fokker-Planck System: Marginals & $(x,y)$ Contours", fontsize=13, fontweight='bold')
    time_text = ax_x.text(0.05, 0.92, '', transform=ax_x.transAxes, fontsize=10.5, fontweight='bold')

    # Subsampling frames for smooth animation playback (1 frame every 10 iterations)
    passo_frame = 10
    indici_frame = list(range(0, len(storia_ps), passo_frame))
    if indici_frame[-1] != len(storia_ps) - 1:
        indici_frame.append(len(storia_ps) - 1)

    def init_anim():
        for lx, ly in zip(lines_x, lines_y):
            lx.set_data([], [])
            ly.set_data([], [])
        time_text.set_text('')
        return lines_x + lines_y + [time_text]

    def update(frame_idx):
        px_curr = storia_px[frame_idx]
        py_curr = storia_py[frame_idx]
        p2d_curr = storia_ps[frame_idx]

        for i in range(N_dist):
            lines_x[i].set_data(x_vals, px_curr[i])
            lines_y[i].set_data(y_vals, py_curr[i])

        # Redraw 2D iso-density contour lines for current time step
        ax_xy.clear()
        draw_init_contours()
        for i in range(N_dist):
            p_max = p2d_curr[i].max()
            if p_max > 1e-8:
                levels_curr = np.linspace(0.2 * p_max, 0.85 * p_max, 4)
                ax_xy.contour(X, Y, p2d_curr[i], levels=levels_curr, colors=colors[i], linestyles='-', linewidths=1.8)
        style_xy_axis()

        tempo_corrente = frame_idx * dt
        time_text.set_text(f"Time: {tempo_corrente:.4f} s / {t_final} s (Step: {frame_idx})")
        return lines_x + lines_y + [time_text]

    anim = FuncAnimation(
        fig,
        update,
        frames=indici_frame,
        init_func=init_anim,
        blit=False,
        interval=30
    )

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    build_animation()

