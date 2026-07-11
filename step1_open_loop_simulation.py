"""
Step 1: Mass-Spring-Damper Simulation (No Control / "Open Loop")
------------------------------------------------------------------
This is the foundation of our PID control project. Before we add a
controller, we need to understand how the physical system behaves
on its own.

Physical setup:
  A mass (m) is attached to a spring (stiffness k) and a damper
  (friction b). We apply a constant force and watch how the mass
  moves over time.

Newton's Second Law gives us:
  m * a = F - k*x - b*v

Where:
  x = position
  v = velocity (rate of change of x)
  a = acceleration (rate of change of v)
  F = force we apply
"""

import numpy as np
import matplotlib.pyplot as plt

# ---- System parameters (you can experiment with these later) ----
m = 1.0    # mass (kg)
k = 20.0   # spring stiffness (N/m)
b = 2.0    # damping coefficient (N*s/m)
F = 5.0    # constant force applied (N)

# ---- Simulation settings ----
dt = 0.01          # time step (seconds) - smaller = more accurate but slower
t_end = 5.0        # total simulation time (seconds)
steps = int(t_end / dt)

# ---- Initial conditions ----
x = 0.0   # starting position
v = 0.0   # starting velocity

# ---- Storage for plotting ----
time_history = []
position_history = []

# ---- Simulation loop ----
# This is called "Euler integration" - the simplest way to simulate
# a physical system step by step. At each tiny time step, we:
#   1. Calculate acceleration from the forces acting on the mass
#   2. Update velocity using that acceleration
#   3. Update position using that velocity
for i in range(steps):
    t = i * dt

    # Newton's second law rearranged to solve for acceleration:
    # a = (F - k*x - b*v) / m
    a = (F - k * x - b * v) / m

    # Update velocity and position (basic numerical integration)
    v = v + a * dt
    x = x + v * dt

    # Save results for plotting
    time_history.append(t)
    position_history.append(x)

# ---- Plot the result ----
plt.figure(figsize=(8, 5))
plt.plot(time_history, position_history, label="Position (x)")
plt.axhline(y=F / k, color="gray", linestyle="--", label="Steady-state position (F/k)")
plt.xlabel("Time (s)")
plt.ylabel("Position (m)")
plt.title("Mass-Spring-Damper System - No Control (Open Loop)")
plt.legend()
plt.grid(True)
plt.savefig("step1_result.png")
plt.show()

print("Simulation complete. Plot saved as step1_result.png")
print(f"Final position: {x:.4f} m")
print(f"Theoretical steady-state position (F/k): {F/k:.4f} m")