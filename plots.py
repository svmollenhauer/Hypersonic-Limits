import os
import numpy as np
import matplotlib.pyplot as plt

from atmosphere import isa_temp_simple
from hypersonic_models import (
    mach_to_altitude_schedule,
    stagnation_temperature,
    heat_flux_relative,
    control_difficulty_index,
)

def ensure_outputs_dir() -> str:
    out_dir = os.path.join(os.path.dirname(__file__), "outputs")
    os.makedirs(out_dir, exist_ok=True)
    return out_dir

def plot_stagnation_temperature(save: bool = True, show: bool = True) -> str:
    out_dir = ensure_outputs_dir()

    mach = np.linspace(0.8, 8.0, 300)
    alt = mach_to_altitude_schedule(mach)
    T = isa_temp_simple(alt)
    T0 = stagnation_temperature(T, mach)

    fig = plt.figure()
    plt.plot(mach, T0)
    plt.axvline(5.0, linestyle="--")
    plt.title("Stagnation Temperature vs Mach Number")
    plt.xlabel("Mach Number (–)")
    plt.ylabel("Stagnation Temperature T0 (K)")
    plt.grid(True, alpha=0.3)
    plt.text(5.05, np.max(T0)*0.85, "Mach 5", fontsize=10)

    path = os.path.join(out_dir, "01_stagnation_temperature_vs_mach.png")
    if save:
        plt.tight_layout()
        plt.savefig(path, dpi=200)
    if show:
        plt.show()
    else:
        plt.close(fig)
    return path

def plot_heat_flux(save: bool = True, show: bool = True) -> str:
    out_dir = ensure_outputs_dir()

    mach = np.linspace(0.8, 8.0, 300)
    qrel = heat_flux_relative(mach)

    fig = plt.figure()
    plt.plot(mach, qrel)
    plt.axvline(5.0, linestyle="--")
    plt.title("Convective Heating Proxy vs Mach (Normalized)")
    plt.xlabel("Mach Number (–)")
    plt.ylabel("Relative Heat Flux (normalized to 1 at Mach 1)")
    plt.grid(True, alpha=0.3)
    plt.text(5.05, np.max(qrel)*0.85, "Mach 5", fontsize=10)

    path = os.path.join(out_dir, "02_heat_flux_proxy_vs_mach.png")
    if save:
        plt.tight_layout()
        plt.savefig(path, dpi=200)
    if show:
        plt.show()
    else:
        plt.close(fig)
    return path

def plot_control_difficulty(save: bool = True, show: bool = True) -> str:
    out_dir = ensure_outputs_dir()

    mach = np.linspace(0.8, 8.0, 300)
    cdi = control_difficulty_index(mach)

    fig = plt.figure()
    plt.plot(mach, cdi)
    plt.axvline(5.0, linestyle="--")
    plt.title("Control Difficulty Index vs Mach (Normalized Proxy)")
    plt.xlabel("Mach Number (–)")
    plt.ylabel("Relative Control Difficulty (normalized to 1 at Mach 1)")
    plt.grid(True, alpha=0.3)
    plt.text(5.05, np.max(cdi)*0.85, "Mach 5", fontsize=10)

    path = os.path.join(out_dir, "03_control_difficulty_index_vs_mach.png")
    if save:
        plt.tight_layout()
        plt.savefig(path, dpi=200)
    if show:
        plt.show()
    else:
        plt.close(fig)
    return path

def make_all_plots(save: bool = True, show: bool = True) -> list[str]:
    paths = []
    paths.append(plot_stagnation_temperature(save=save, show=show))
    paths.append(plot_heat_flux(save=save, show=show))
    paths.append(plot_control_difficulty(save=save, show=show))
    return paths
