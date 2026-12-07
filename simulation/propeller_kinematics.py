#!/usr/bin/env python3
"""Fixed-axis kinematics of one hexacopter propeller (100 RPM).

The physical CAD model is a six-rotor hexacopter. This code models the selected
propeller as a rigid body rotating about a stationary shaft. It is a kinematics
model, not a thrust/torque/flight-dynamics solver.

Coordinates are a *local* right-handed frame:
  +x, +y in the propeller rotation plane; +z along the shaft.
The signed speed can be reversed with --rpm -100.
"""
import argparse
import csv
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Works without a desktop display.
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
import numpy as np

# In-plane components measured in SolidWorks (mm). The 9.53 mm third component
# is out of the assumed rotation plane and is NOT part of the rotation radius.
DX_MM = 214.63
DY_MM = 93.15
OUT_OF_PLANE_MM = 9.53
RPM = 100.0
DURATION_S = 5.0
FPS = 30


def model(radius_m: float, rpm: float, time_s: np.ndarray,
          initial_angle_rad: float = 0.0):
    """Return (theta, x, y, vx, vy, ax, ay) for constant shaft speed."""
    omega = rpm * 2.0 * math.pi / 60.0
    theta = initial_angle_rad + omega * time_s
    x = radius_m * np.cos(theta)
    y = radius_m * np.sin(theta)
    vx = -omega * radius_m * np.sin(theta)
    vy = omega * radius_m * np.cos(theta)
    ax = -(omega ** 2) * radius_m * np.cos(theta)
    ay = -(omega ** 2) * radius_m * np.sin(theta)
    return theta, x, y, vx, vy, ax, ay


def generate(output: Path, rpm: float = RPM, duration: float = DURATION_S,
             fps: int = FPS, animate: bool = True):
    output.mkdir(parents=True, exist_ok=True)
    radius = math.hypot(DX_MM, DY_MM) / 1000.0
    angle0 = math.atan2(DY_MM, DX_MM)
    omega = rpm * 2.0 * math.pi / 60.0
    time = np.linspace(0.0, duration, int(round(duration * fps)) + 1)
    theta, x, y, vx, vy, ax, ay = model(radius, rpm, time, angle0)

    with (output / "kinematics.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["time_s", "angle_rad", "x_m", "y_m",
                         "vx_m_s", "vy_m_s", "ax_m_s2", "ay_m_s2"])
        writer.writerows(zip(time, theta, x, y, vx, vy, ax, ay))

    fig, axs = plt.subplots(3, 1, figsize=(10, 9), sharex=True)
    for ax, one, two, unit, heading in zip(
        axs, (x, vx, ax), (y, vy, ay),
        ("m", "m/s", "m/s²"),
        ("Blade-tip position", "Blade-tip velocity", "Blade-tip acceleration")
    ):
        ax.plot(time, one, label="x component")
        ax.plot(time, two, label="y component")
        ax.set_ylabel(unit)
        ax.set_title(heading)
        ax.legend(loc="upper right")
        ax.grid(True, alpha=0.35)
    axs[-1].set_xlabel("Time (s)")
    fig.suptitle(f"Hexacopter propeller tip — constant {rpm:g} RPM")
    fig.tight_layout()
    fig.savefig(output / "kinematics_plots.png", dpi=170)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(radius * np.cos(np.linspace(0, 2 * math.pi, 400)),
            radius * np.sin(np.linspace(0, 2 * math.pi, 400)),
            "--", alpha=0.55, label="tip trajectory")
    ax.plot([0], [0], "ko", label="shaft center A")
    ax.plot(x[0], y[0], "o", label="blade tip B at t=0")
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("local x (m)")
    ax.set_ylabel("local y (m)")
    ax.set_title("Tip trajectory in the propeller rotation plane")
    ax.grid(True, alpha=0.35)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output / "tip_path.png", dpi=170)
    plt.close(fig)

    if animate:
        fig, ax = plt.subplots(figsize=(6, 6))
        margin = 1.3 * radius
        ax.set_xlim(-margin, margin)
        ax.set_ylim(-margin, margin)
        ax.set_aspect("equal", adjustable="box")
        ax.set_xlabel("local x (m)")
        ax.set_ylabel("local y (m)")
        ax.set_title(f"Illustrative two-blade rotor at {rpm:g} RPM")
        ax.grid(True, alpha=0.3)
        ax.plot([0], [0], "ko")
        blade_line, = ax.plot([], [], "o-", linewidth=5, markersize=5)
        tip_dot, = ax.plot([], [], "ro", markersize=7)
        time_text = ax.text(0.02, 0.95, "", transform=ax.transAxes, va="top")

        def draw(i):
            c, s = math.cos(theta[i]), math.sin(theta[i])
            blade_line.set_data([-radius * c, radius * c],
                                [-radius * s, radius * s])
            tip_dot.set_data([x[i]], [y[i]])
            time_text.set_text(f"t = {time[i]:.2f} s")
            return blade_line, tip_dot, time_text

        movie = FuncAnimation(fig, draw, frames=len(time),
                              interval=1000 / fps, blit=True)
        movie.save(output / "rotor_kinematics.gif", writer=PillowWriter(fps=fps))
        plt.close(fig)

    print(f"In-plane radius: {radius:.6f} m")
    print(f"Axial offset in measurement: {OUT_OF_PLANE_MM:.2f} mm")
    print(f"Angular velocity: {omega:.6f} rad/s")
    print(f"Speed magnitude: {abs(omega)*radius:.6f} m/s")
    print(f"Acceleration magnitude: {omega**2*radius:.6f} m/s^2")
    print(f"Results written to: {output.resolve()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rpm", type=float, default=RPM,
                        help="signed revolutions per minute (default 100)")
    parser.add_argument("--duration", type=float, default=DURATION_S)
    parser.add_argument("--fps", type=int, default=FPS)
    parser.add_argument("--output", type=Path, default=Path("results"))
    parser.add_argument("--no-gif", action="store_true")
    args = parser.parse_args()
    if args.fps <= 0 or args.duration <= 0:
        parser.error("--fps and --duration must be positive")
    generate(args.output, args.rpm, args.duration, args.fps,
             animate=not args.no_gif)


if __name__ == "__main__":
    main()
