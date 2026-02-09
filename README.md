# hypersonic_limits

First-order, normalized physics plots showing why hypersonic vehicles behave nothing like faster aircraft.

This is not a detailed vehicle model. It is intentionally simple: the goal is to illustrate scaling intuition.

## What it plots

1) **Stagnation temperature vs Mach**
   - Uses: T0 = T * (1 + (gamma-1)/2 * M^2)
   - Units: Kelvin

2) **Convective heating proxy vs Mach (normalized)**
   - Uses a first-order scaling: q_dot ~ sqrt(rho) * V^3
   - Output: dimensionless (normalized to 1 at Mach 1)

3) **Control difficulty index vs Mach (normalized proxy)**
   - A system-level proxy: CDI ~ M^2 / rho_rel
   - Output: dimensionless (normalized to 1 at Mach 1)

## How to run

```bash
cd ~/projects/hypersonic_limits
pip install -r requirements.txt
python run_all.py
