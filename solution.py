import os
import ctypes
import sys

sys.path.append("Ge_bulk_devsim")

import numpy as np
import devsim
import devsim.python_packages
from devsim.python_packages.simple_physics import *
from devsim import *
from helpers import *

# =========================
# SOLUTION EXTRACTION
# =========================

def extract_solution(dev, eq, phys):
    """
    Estrae la soluzione DEVSim e la organizza in un dizionario.

    Returns
    -------
    sol : dict
        Dizionario contenente profili nodali ed edge:
            x, x_edge
            n, p
            dn, dp
            psi_n, psi_p
            phi, phi_dev
            Efield
            Jn, Jp
            G, R
            rho_num
            PoissonCharge
    """

    device = dev["device"]
    region = dev["region"]

    # =========================
    # Node coordinates
    # =========================

    x = np.array(
        get_node_model_values(
            device=device,
            region=region,
            name="x"
        )
    )

    # Edge centers
    x_edge = 0.5 * (x[:-1] + x[1:])

    # =========================
    # Node solution variables
    # =========================

    psi_n = np.array(
        get_node_model_values(
            device=device,
            region=region,
            name="psi_n"
        )
    )

    psi_p = np.array(
        get_node_model_values(
            device=device,
            region=region,
            name="psi_p"
        )
    )

    phi = np.array(
        get_node_model_values(
            device=device,
            region=region,
            name="phi"
        )
    )

    # =========================
    # Carrier densities
    # =========================

    n = np.array(
        get_node_model_values(
            device=device,
            region=region,
            name="n"
        )
    )

    p = np.array(
        get_node_model_values(
            device=device,
            region=region,
            name="p"
        )
    )

    dn = n - eq["n_eq"]
    dp = p - eq["p_eq"]

    # =========================
    # Generation / recombination
    # =========================

    G = np.array(
        get_node_model_values(
            device=device,
            region=region,
            name="G"
        )
    )

    R = np.array(
        get_node_model_values(
            device=device,
            region=region,
            name="R"
        )
    )

    # =========================
    # Charge diagnostics
    # =========================

    rho_num = p - n + phys["Nd"] - phys["Na"]

    PoissonCharge = np.array(
        get_node_model_values(
            device=device,
            region=region,
            name="PoissonCharge"
        )
    )

    # =========================
    # Edge quantities
    # =========================

    Efield = np.array(
        get_edge_model_values(
            device=device,
            region=region,
            name="Efield"
        )
    )

    Jn = np.array(
        get_edge_model_values(
            device=device,
            region=region,
            name="Jn"
        )
    )

    Jp = np.array(
        get_edge_model_values(
            device=device,
            region=region,
            name="Jp"
        )
    )

    EdgeLength = np.array(
        get_edge_model_values(
            device=device,
            region=region,
            name="EdgeLength"
        )
    )

    # =========================
    # Package everything
    # =========================

    sol = {
        "x": x,
        "x_edge": x_edge,
        "EdgeLength": EdgeLength,

        "psi_n": psi_n,
        "psi_p": psi_p,

        "n": n,
        "p": p,
        "dn": dn,
        "dp": dp,

        "phi": phi,
        "phi_dev": phi - eq["phi_eq"],

        "G": G,
        "R": R,

        "rho_num": rho_num,
        "PoissonCharge": PoissonCharge,

        "Efield": Efield,
        "Jn": Jn,
        "Jp": Jp,
        "Jtot": Jn + Jp,
    }

    return sol

def extract_metrics(sol, eq, phys):
    """
    Calcola metriche sintetiche dalla soluzione estratta.
    """

    x = sol["x"]

    G_total = np.trapezoid(sol["G"], x)
    R_total = np.trapezoid(sol["R"], x)

    metrics = {
        # Excess carriers
        "dn_max": sol["dn"].max(),
        "dp_max": sol["dp"].max(),
        "dn_min": sol["dn"].min(),
        "dp_min": sol["dp"].min(),

        # Injection level
        "dn_max_over_neq": sol["dn"].max() / eq["n_eq"],
        "dp_max_over_peq": sol["dp"].max() / eq["p_eq"],

        # Carrier extrema
        "n_min": sol["n"].min(),
        "n_max": sol["n"].max(),
        "p_min": sol["p"].min(),
        "p_max": sol["p"].max(),

        # Log variables
        "psi_n_min": sol["psi_n"].min(),
        "psi_n_max": sol["psi_n"].max(),
        "psi_p_min": sol["psi_p"].min(),
        "psi_p_max": sol["psi_p"].max(),

        # Potential and electric field
        "phi_min": sol["phi"].min(),
        "phi_max": sol["phi"].max(),
        "phi_dev_min": sol["phi_dev"].min(),
        "phi_dev_max": sol["phi_dev"].max(),
        "E_abs_max": np.max(np.abs(sol["Efield"])),

        # Currents
        "Jn_min": sol["Jn"].min(),
        "Jn_max": sol["Jn"].max(),
        "Jp_min": sol["Jp"].min(),
        "Jp_max": sol["Jp"].max(),
        "Jtot_min": sol["Jtot"].min(),
        "Jtot_max": sol["Jtot"].max(),

        # Charge neutrality
        "rho_num_abs_max": np.max(np.abs(sol["rho_num"])),
        "rho_num_abs_max_over_Na": np.max(np.abs(sol["rho_num"])) / phys["Na"],

        # Integrated generation/recombination
        "G_total": G_total,
        "R_total": R_total,
        "G_minus_R_total": G_total - R_total,
    }

    return metrics
        
def print_metrics(metrics):
    """
    Stampa ordinata delle metriche.
    """

    print("Simulation metrics")
    print("-" * 60)

    for key, value in metrics.items():
        print(f"{key:25s} = {value:.6e}")

# =========================
# PLOTTING FUNCTIONS
# =========================

def plot_excess_carriers(sol):
    """
    Plotta n-n_eq e p-p_eq.
    """

    x = sol["x"]

    plt.figure()
    plt.plot(x, sol["dn"], label="n - n_eq")
    plt.plot(x, sol["dp"], label="p - p_eq")
    plt.xlabel("x (cm)")
    plt.ylabel("Excess carrier density (cm$^{-3}$)")
    plt.title("Excess carriers")
    plt.legend()
    plt.grid(True)

def plot_carrier_densities(sol):
    """
    Plotta n e p assoluti.
    """

    x = sol["x"]

    plt.figure()
    plt.semilogy(x, sol["n"], label="n")
    plt.semilogy(x, sol["p"], label="p")
    plt.xlabel("x (cm)")
    plt.ylabel("Carrier density (cm$^{-3}$)")
    plt.title("Carrier densities")
    plt.legend()
    plt.grid(True, which="both")

def plot_potential(sol):
    """
    Plotta phi.
    """

    x = sol["x"]

    plt.figure()
    plt.plot(x, sol["phi"])
    plt.xlabel("x (cm)")
    plt.ylabel("phi (V)")
    plt.title("Electrostatic potential")
    plt.grid(True)

def plot_electric_field(sol):
    """
    Plotta il campo elettrico Efield sugli edge.
    """

    plt.figure()
    plt.plot(sol["x_edge"], sol["Efield"])
    plt.xlabel("x (cm)")
    plt.ylabel("Efield (V/cm)")
    plt.title("Electric field")
    plt.grid(True)

def plot_currents(sol):
    """
    Plotta Jn, Jp e Jtot.
    
    Nota:
        Se q è fisico in DEVSim, queste correnti sono già in A/cm^2.
    """

    plt.figure()
    plt.plot(sol["x_edge"], sol["Jn"], label="Jn")
    plt.plot(sol["x_edge"], sol["Jp"], label="Jp")
    plt.plot(sol["x_edge"], sol["Jtot"], label="Jn + Jp", linestyle="--")
    plt.xlabel("x (cm)")
    plt.ylabel("Current density (A/cm$^2$)")
    plt.title("Current densities")
    plt.legend()
    plt.grid(True)

def plot_generation_recombination(sol):
    """
    Plotta G e R.
    """

    x = sol["x"]

    plt.figure()
    plt.plot(x, sol["G"], label="G")
    plt.plot(x, sol["R"], label="R")
    plt.xlabel("x (cm)")
    plt.ylabel("Rate (cm$^{-3}$ s$^{-1}$)")
    plt.title("Generation and recombination")
    plt.legend()
    plt.grid(True)

def plot_charge_neutrality(sol):
    """
    Plotta rho_num = p - n + Nd - Na.
    """

    x = sol["x"]

    plt.figure()
    plt.plot(x, sol["rho_num"])
    plt.xlabel("x (cm)")
    plt.ylabel("p - n + Nd - Na (cm$^{-3}$)")
    plt.title("Net charge density diagnostic")
    plt.grid(True)

def plot_excess_difference(sol):
    """
    Plotta differenza tra eccessi:
        dp - dn
    """

    x = sol["x"]

    plt.figure()
    plt.plot(x, sol["dp"] - sol["dn"])
    plt.xlabel("x (cm)")
    plt.ylabel("(p - p_eq) - (n - n_eq) (cm$^{-3}$)")
    plt.title("Excess carrier imbalance")
    plt.grid(True)