"""
Step 2: Mass-Spring-Damper System WITH PID Control ("Closed Loop")
--------------------------------------------------------------------
Now we close the loop: instead of applying a constant force and
letting the system settle wherever physics takes it, we continuously
measure the error (target - actual position) and adjust the force
using a PID controller to drive the system to our chosen target.

Same physics as Step 1:
  m * a = F - k*x - b*v

The difference: F is no longer constant. It's now calculated every
time step by the PID controller based on the current error.
"""

import numpy as np
import matplotlib.pyplot as plt

# ---- System parameters (same physical system as Step 1) ----
m = 1.0    # mass (kg)
k = 20.0   # spring stiffness (N/m)
b = 2.0    # damping coefficient (N*s/m)

# ---- Control target ----
target = 1.0   # we want the mass to move to position x = 1.0 m

# ---- PID gains (these are the values you'll experiment with / "tune") ----
Kp = 50   # proportional gain
Ki = 20   # integral gain
Kd = 10  # derivative gain

# ---- Simulation settings ----
dt = 0.01
t_end = 5.0
steps = int(t_end / dt)

# ---- Initial conditions ----
x = 0.0
v = 0.0

# ---- PID controller state (these persist between time steps) ----
integral = 0.0
previous_error = 0.0

# ---- Storage for plotting ----
time_history = []
position_history = []
force_history = []

for i in range(steps):
    t = i * dt

    # ---- PID CONTROLLER ----
    error = target - x

    # Proportional term: react to current error
    P_term = Kp * error

    # Integral term: react to accumulated past error
    integral += error * dt
    I_term = Ki * integral

    # Derivative term: react to rate of change of error (damps overshoot)
    derivative = (error - previous_error) / dt
    D_term = Kd * derivative

    # Combine into the force we'll apply this time step
    F = P_term + I_term + D_term

    previous_error = error

    # ---- PHYSICS SIMULATION (same as Step 1) ----
    a = (F - k * x - b * v) / m
    v = v + a * dt
    x = x + v * dt

    # ---- Save results ----
    time_history.append(t)
    position_history.append(x)
    force_history.append(F)

# ---- Plot results ----
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 8))

ax1.plot(time_history, position_history, label="Position (x)")
ax1.axhline(y=target, color="gray", linestyle="--", label="Target")
ax1.set_xlabel("Time (s)")
ax1.set_ylabel("Position (m)")
ax1.set_title(f"PID-Controlled System (Kp={Kp}, Ki={Ki}, Kd={Kd})")
ax1.legend()
ax1.grid(True)

ax2.plot(time_history, force_history, color="orange", label="Control Force (F)")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Force (N)")
ax2.set_title("Controller Output Over Time")
ax2.legend()
ax2.grid(True)

plt.tight_layout()
plt.savefig("step2_result.png")
plt.show()

print("Simulation complete. Plot saved as step2_result.png")
print(f"Final position: {x:.4f} m (target was {target} m)")
print(f"Final error: {target - x:.4f} m")