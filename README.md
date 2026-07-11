# PID Control Simulation: Mass-Spring-Damper System

A from-scratch simulation and PID controller implementation for a classic
mechanical system, built to explore control theory fundamentals in Python.

## Overview

This project simulates a mass-spring-damper system — a foundational model
in mechanical and control engineering (think car suspensions, robotic
joints, or vibration damping systems). It progresses in two stages:

1. **Open-loop simulation** — observing how the system behaves with a
   constant force and no feedback.
2. **Closed-loop PID control** — implementing a PID controller from
   scratch to drive the system to a target position, with no external
   control libraries.

## Background

The system follows Newton's second law:

```
m * a = F - k*x - b*v
```

Where `m` is mass, `k` is spring stiffness, `b` is damping coefficient,
`x` is position, `v` is velocity, and `a` is acceleration. The system is
simulated numerically using Euler integration.

## Files

- `step1_open_loop_simulation.py` — baseline system behavior with a
  constant applied force, no control.
- `step2_pid_controller.py` — PID controller implementation that drives
  the system to a target position.

## How to run

```bash
pip install numpy matplotlib
python step1_open_loop_simulation.py
python step2_pid_controller.py
```

## PID Tuning Notes

The PID controller was tuned experimentally by adjusting one gain at a
time:

- **Kp only**: the system approaches the target but settles short of it
  (steady-state error) — a known limitation of proportional-only control.
- **Adding Ki**: eliminates the steady-state error by accumulating the
  persistent error over time, at the cost of some overshoot.
- **Adding Kd**: dampens the overshoot/oscillation introduced by high Kp
  and Ki values, by resisting rapid changes in error.

Final gains used: `Kp=50, Ki=20, Kd=10` — chosen to reach the target
quickly with minimal overshoot.

## Results

**Open-loop response** (constant force, system settles at F/k):

![Open loop result](step1_result.png)

**Closed-loop PID response** (system driven to target = 1.0m):

![PID result](step2_result.png)

## What I learned

- How to numerically simulate a continuous physical system using Euler
  integration.
- The role and trade-offs of each PID term (proportional, integral,
  derivative) through hands-on tuning rather than just theory.
- How steady-state error arises and why integral control is necessary
  to eliminate it.

## Next steps

- Extend to a more complex system (inverted pendulum).
- Deploy the controller on real embedded hardware (ESP32/Arduino).
- Build a backend API to log and serve simulation/sensor data.

## Author

Built as part of a portfolio project while pursuing an M.Sc. in Research
in Computer and Systems Engineering.