import numpy as np

def rho_exponential(alt_m: np.ndarray | float, rho0: float = 1.225, H: float = 8500.0) -> np.ndarray:
    """
    Very simple exponential density model.
    rho(h) = rho0 * exp(-h/H)

    alt_m: altitude in meters
    rho0: sea-level density (kg/m^3)
    H: scale height (m)
    """
    alt = np.asarray(alt_m, dtype=float)
    return rho0 * np.exp(-alt / H)

def isa_temp_simple(alt_m: np.ndarray | float) -> np.ndarray:
    """
    Simple temperature profile:
      - Linear lapse rate to 11 km
      - Constant to ~20 km
      - Mild increase above (super simplified)

    Returns temperature in K.
    """
    alt = np.asarray(alt_m, dtype=float)

    T0 = 288.15
    L = 0.0065  # K/m
    trop = 11000.0

    T = np.empty_like(alt)

    # 0–11 km
    mask1 = alt <= trop
    T[mask1] = T0 - L * alt[mask1]

    # 11–20 km
    mask2 = (alt > trop) & (alt <= 20000.0)
    T_trop = T0 - L * trop
    T[mask2] = T_trop

    # 20–40 km (mild increase, not ISA-accurate; good enough for a first-order demo)
    mask3 = alt > 20000.0
    T[mask3] = T_trop + 0.001 * (alt[mask3] - 20000.0)

    return T
