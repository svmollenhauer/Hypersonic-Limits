import numpy as np
from atmosphere import rho_exponential, isa_temp_simple

GAMMA = 1.4
R_AIR = 287.05  # J/(kg*K)

def speed_of_sound(T_K: np.ndarray) -> np.ndarray:
    """a = sqrt(gamma * R * T)"""
    return np.sqrt(GAMMA * R_AIR * T_K)

def stagnation_temperature(T_K: np.ndarray, mach: np.ndarray) -> np.ndarray:
    """
    T0 = T * (1 + (gamma-1)/2 * M^2)
    Units: K
    """
    return T_K * (1.0 + (GAMMA - 1.0) / 2.0 * mach**2)

def mach_to_altitude_schedule(mach: np.ndarray) -> np.ndarray:
    """
    A deliberately simple "typical" hypersonic trajectory proxy:
      as Mach increases, vehicles tend to fly higher to reduce heating/drag.

    This is not a real guidance model—just a defensible plotting assumption.

    Outputs altitude in meters.
    """
    M = np.asarray(mach, dtype=float)
    # Clamp for plotting sanity
    M = np.clip(M, 0.2, 12.0)

    # Map M=0.8 -> 10 km, M=8 -> 35 km (linear)
    alt_km = 10.0 + (M - 0.8) * (35.0 - 10.0) / (8.0 - 0.8)
    alt_km = np.clip(alt_km, 8.0, 40.0)
    return alt_km * 1000.0

def heat_flux_relative(mach: np.ndarray) -> np.ndarray:
    """
    First-order convective heating proxy (normalized):
      q_dot ~ sqrt(rho) * V^3
    where V = M * a(T)

    We apply a simple altitude schedule and atmosphere.
    Output is dimensionless and normalized to 1 at M=1.
    """
    M = np.asarray(mach, dtype=float)
    alt = mach_to_altitude_schedule(M)
    rho = rho_exponential(alt)
    T = isa_temp_simple(alt)
    a = speed_of_sound(T)
    V = M * a

    qdot = np.sqrt(rho) * (V**3)

    # Normalize at Mach 1
    M_ref = 1.0
    alt_ref = mach_to_altitude_schedule(np.array([M_ref]))
    rho_ref = rho_exponential(alt_ref)[0]
    T_ref = isa_temp_simple(alt_ref)[0]
    a_ref = speed_of_sound(np.array([T_ref]))[0]
    V_ref = M_ref * a_ref
    qdot_ref = np.sqrt(rho_ref) * (V_ref**3)

    return qdot / qdot_ref

def control_difficulty_index(mach: np.ndarray) -> np.ndarray:
    """
    A non-weapons, non-guidance, system-level proxy:
    "Control gets harder" as:
      - characteristic times shrink with speed (∝ M)
      - aero effectiveness reduces in thinner air (∝ rho)

    Build a dimensionless index that increases with M and decreases with rho:
      CDI ~ M^2 / rho_rel

    Normalized to 1 at M=1.
    """
    M = np.asarray(mach, dtype=float)
    alt = mach_to_altitude_schedule(M)
    rho = rho_exponential(alt)

    # Relative density
    alt_ref = mach_to_altitude_schedule(np.array([1.0]))
    rho_ref = rho_exponential(alt_ref)[0]
    rho_rel = rho / rho_ref

    cdi = (M**2) / np.maximum(rho_rel, 1e-6)

    # Normalize at M=1
    cdi_ref = (1.0**2) / 1.0
    return cdi / cdi_ref
