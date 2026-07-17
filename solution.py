import os
import ctypes
import sys

sys.path.append("Ge_bulk_devsim")

import numpy as np
import devsim
import devsim.python_packages
import matplotlib.pyplot as plt
from devsim.python_packages.simple_physics import *
from devsim import *
from helpers import *


def extract_solution(dev):

    device = dev["device"]

    region_ge = dev["region_ge"]
    region_si = dev["region_si"]

    sol = {}

    # ==================================================
    # GE REGION
    # ==================================================

    x_ge = np.array(
        get_node_model_values(
            device=device,
            region=region_ge,
            name="x"
        )
    )

    phi_ge = np.array(
        get_node_model_values(
            device=device,
            region=region_ge,
            name="phi"
        )
    )

    psi_n_ge = np.array(
        get_node_model_values(
            device=device,
            region=region_ge,
            name="psi_n"
        )
    )

    psi_p_ge = np.array(
        get_node_model_values(
            device=device,
            region=region_ge,
            name="psi_p"
        )
    )

    n_ge = np.array(
        get_node_model_values(
            device=device,
            region=region_ge,
            name="n"
        )
    )

    p_ge = np.array(
        get_node_model_values(
            device=device,
            region=region_ge,
            name="p"
        )
    )

    E_ge = np.array(
        get_edge_model_values(
            device=device,
            region=region_ge,
            name="Efield"
        )
    )

    x_edge_ge = 0.5 * (
        x_ge[:-1] + x_ge[1:]
    )
    Jn_ge = np.array(
        get_edge_model_values(
            device=device,
            region=region_ge,
            name="Jn"
        )
    )

    Jp_ge = np.array(
        get_edge_model_values(
            device=device,
            region=region_ge,
            name="Jp"
        )
    )

    Vt = get_parameter(
        device=device,
        name="Vt"
    )

    Ec_ge = -phi_ge - 4.0
    Ev_ge = Ec_ge - 0.66
    
    Ei_ge = -phi_ge - 4.0 - 0.66/2

    Fn_ge = Ei_ge + Vt*psi_n_ge

    Fp_ge = Ei_ge - Vt*psi_p_ge

    sol["ge"] = {

        "x": x_ge,
        "phi": phi_ge,
        "psi_n": psi_n_ge,
        "psi_p": psi_p_ge,
        "n": n_ge,
        "p": p_ge,
        "Jn": Jn_ge,
        "Jp": Jp_ge,

        "Ec": Ec_ge,
        "Ev": Ev_ge,
        "Fn": Fn_ge,
        "Fp": Fp_ge,


        "x_edge": x_edge_ge,
        "Efield": E_ge,
    }

    # ==================================================
    # SI REGION
    # ==================================================

    x_si_local = np.array(
        get_node_model_values(
            device=device,
            region=region_si,
            name="x"
        )
    )

    x_si = x_si_local

    phi_si = np.array(
        get_node_model_values(
            device=device,
            region=region_si,
            name="phi"
        )
    )

    psi_n_si = np.array(
        get_node_model_values(
            device=device,
            region=region_si,
            name="psi_n"
        )
    )

    psi_p_si = np.array(
        get_node_model_values(
            device=device,
            region=region_si,
            name="psi_p"
        )
    )

    n_si = np.array(
        get_node_model_values(
            device=device,
            region=region_si,
            name="n"
        )
    )

    p_si = np.array(
        get_node_model_values(
            device=device,
            region=region_si,
            name="p"
        )
    )

    E_si = np.array(
        get_edge_model_values(
            device=device,
            region=region_si,
            name="Efield"
        )
    )

    x_edge_si = (
        0.5 * (
            x_si_local[:-1]
            + x_si_local[1:]
        )
    )
    Jn_si = np.array(
        get_edge_model_values(
            device=device,
            region=region_si,
            name="Jn"
        )
    )

    Jp_si = np.array(
        get_edge_model_values(
            device=device,
            region=region_si,
            name="Jp"
        )
    )

    Ec_si = -phi_si - 4.05

    Ev_si = Ec_si - 1.12


    Ei_si = -phi_si - 4.05 - 1.12/2

    Fn_si = Ei_si + Vt*psi_n_si

    Fp_si = Ei_si - Vt*psi_p_si



    sol["si"] = {

        "x": x_si,
        "phi": phi_si,
        "psi_n": psi_n_si,
        "psi_p": psi_p_si,
        "n": n_si,
        "p": p_si,
        "Jn": Jn_si,
        "Jp": Jp_si,

        
        "Ec": Ec_si,
        "Ev": Ev_si,
        "Fn": Fn_si,
        "Fp": Fp_si,


        "x_edge": x_edge_si,
        "Efield": E_si,
    }

    # ==================================================
    # WHOLE DEVICE
    # ==================================================

    sol["device"] = {

        "x": np.concatenate([
            x_ge,
            x_si[1:]
        ]),

        "phi": np.concatenate([
            phi_ge,
            phi_si[1:]
        ]),

        "psi_n": np.concatenate([
            psi_n_ge,
            psi_n_si[1:]
        ]),

        "psi_p": np.concatenate([
            psi_p_ge,
            psi_p_si[1:]
        ]),

        "n": np.concatenate([
            n_ge,
            n_si[1:]
        ]),

        "p": np.concatenate([
            p_ge,
            p_si[1:]
        ]),

        "x_edge": np.concatenate([
            x_edge_ge,
            x_edge_si
        ]),

        "Efield": np.concatenate([
            E_ge,
            E_si
        ]),

        "Jn": np.concatenate([
            Jn_ge,
            Jn_si
        ]),

        "Jp": np.concatenate([
            Jp_ge,
            Jp_si
        ]),
        "Ec": np.concatenate([
            Ec_ge,
            Ec_si[1:]
        ]),

        "Ev": np.concatenate([
            Ev_ge,
            Ev_si[1:]
        ]),

        "Fn": np.concatenate([
            Fn_ge,
            Fn_si[1:]
        ]),

        "Fp": np.concatenate([
            Fp_ge,
            Fp_si[1:]
        ]),
    }

    # ==================================================
    # INTERFACE POSITION
    # ==================================================

    sol["interface_x"] = dev["W_Ge"]

    print(x_ge[0], x_ge[-1])
    print(x_si_local[0], x_si_local[-1])

    return sol

def extract_metrics(sol, eq_ge, eq_si, phys_ge, phys_si):

    metrics = {}

    # ==================================================
    # EXCESS CARRIERS
    # ==================================================

    dn_ge = sol["ge"]["n"] - eq_ge["n_eq"]
    dp_ge = sol["ge"]["p"] - eq_ge["p_eq"]

    dn_si = sol["si"]["n"] - eq_si["n_eq"]
    dp_si = sol["si"]["p"] - eq_si["p_eq"]

    metrics["dn_ge_max"] = np.max(dn_ge)
    metrics["dp_ge_max"] = np.max(dp_ge)

    metrics["dn_si_max"] = np.max(dn_si)
    metrics["dp_si_max"] = np.max(dp_si)

    # ==================================================
    # CARRIER DENSITIES
    # ==================================================

    metrics["n_ge_min"] = np.min(sol["ge"]["n"])
    metrics["n_ge_max"] = np.max(sol["ge"]["n"])

    metrics["p_ge_min"] = np.min(sol["ge"]["p"])
    metrics["p_ge_max"] = np.max(sol["ge"]["p"])

    metrics["n_si_min"] = np.min(sol["si"]["n"])
    metrics["n_si_max"] = np.max(sol["si"]["n"])

    metrics["p_si_min"] = np.min(sol["si"]["p"])
    metrics["p_si_max"] = np.max(sol["si"]["p"])

    # ==================================================
    # POTENTIAL
    # ==================================================

    metrics["phi_min"] = np.min(sol["device"]["phi"])
    metrics["phi_max"] = np.max(sol["device"]["phi"])

    metrics["phi_jump_interface"] = (
        sol["ge"]["phi"][-1]
        - sol["si"]["phi"][0]
    )

    # ==================================================
    # QUASI FERMI
    # ==================================================

    metrics["psi_n_min"] = np.min(sol["device"]["psi_n"])
    metrics["psi_n_max"] = np.max(sol["device"]["psi_n"])

    metrics["psi_p_min"] = np.min(sol["device"]["psi_p"])
    metrics["psi_p_max"] = np.max(sol["device"]["psi_p"])

    # ==================================================
    # SPACE CHARGE
    # ==================================================

    rho_ge = (
        sol["ge"]["p"]
        - sol["ge"]["n"]
        + phys_ge["Nd"]
        - phys_ge["Na"]
    )

    rho_si = (
        sol["si"]["p"]
        - sol["si"]["n"]
        + phys_si["Nd"]
        - phys_si["Na"]
    )

    metrics["rho_ge_abs_max"] = np.max(np.abs(rho_ge))
    metrics["rho_si_abs_max"] = np.max(np.abs(rho_si))

    metrics["rho_abs_max"] = max(
        metrics["rho_ge_abs_max"],
        metrics["rho_si_abs_max"]
    )

    # ==================================================
    # ELECTRIC FIELD
    # ==================================================

    E = sol["device"]["Efield"]

    metrics["E_min"] = np.min(E)
    metrics["E_max"] = np.max(E)

    metrics["E_abs_max"] = np.max(np.abs(E))

    # ==================================================
    # INTERFACE
    # ==================================================

    metrics["n_interface_ge"] = sol["ge"]["n"][-1]
    metrics["n_interface_si"] = sol["si"]["n"][0]

    metrics["p_interface_ge"] = sol["ge"]["p"][-1]
    metrics["p_interface_si"] = sol["si"]["p"][0]


    return metrics

def print_metrics(metrics):

    for k, v in metrics.items():

        try:
            print(f"{k:30s} = {v:.6e}")
        except Exception:
            print(f"{k:30s} = {v}")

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

def plot_carriers(sol):

    plt.figure(figsize=(8, 5))

    plt.semilogy(
        sol["device"]["x"] * 1e4,
        sol["device"]["n"],
        label="n"
    )

    plt.semilogy(
        sol["device"]["x"] * 1e4,
        sol["device"]["p"],
        label="p"
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--",
        label="Ge/Si interface"
    )

    plt.xlabel("x (μm)")
    plt.ylabel(r"Carrier density (cm$^{-3}$)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_excess_carriers(sol, eq_ge, eq_si):

    dn_ge = sol["ge"]["n"] - eq_ge["n_eq"]
    dp_ge = sol["ge"]["p"] - eq_ge["p_eq"]

    dn_si = sol["si"]["n"] - eq_si["n_eq"]
    dp_si = sol["si"]["p"] - eq_si["p_eq"]

    x = np.concatenate([
        sol["ge"]["x"],
        sol["si"]["x"][1:]
    ])

    dn = np.concatenate([
        dn_ge,
        dn_si[1:]
    ])

    dp = np.concatenate([
        dp_ge,
        dp_si[1:]
    ])

    plt.figure(figsize=(8, 5))

    plt.semilogy(
        x * 1e4,
        np.abs(dn),
        label=r"$|\Delta n|$"
    )

    plt.semilogy(
        x * 1e4,
        np.abs(dp),
        label=r"$|\Delta p|$"
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--",
        label="Ge/Si interface"
    )

    plt.xlabel("x (μm)")
    plt.ylabel(r"Excess carrier density (cm$^{-3}$)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_psi(sol):

    plt.figure()

    plt.plot(
        sol["ge"]["x"]*1e4,
        sol["ge"]["psi_n"],
        label="psi_n Ge"
    )

    plt.plot(
        sol["ge"]["x"]*1e4,
        sol["ge"]["psi_p"],
        label="psi_p Ge"
    )

    plt.plot(
        sol["si"]["x"]*1e4,
        sol["si"]["psi_n"],
        "--",
        label="psi_n Si"
    )

    plt.plot(
        sol["si"]["x"]*1e4,
        sol["si"]["psi_p"],
        "--",
        label="psi_p Si"
    )

    plt.xlabel("x (µm)")
    plt.ylabel("psi")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_phi(sol):

    plt.figure(figsize=(8, 5))

    plt.plot(
        sol["device"]["x"] * 1e4,
        sol["device"]["phi"],
        lw=2,
        label="phi"
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--",
        label="Ge/Si interface"
    )

    plt.xlabel("x (μm)")
    plt.ylabel("Potential (V)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_quasi_fermi(sol):

    plt.figure(figsize=(8, 5))

    plt.plot(
        sol["device"]["x"] * 1e4,
        sol["device"]["psi_n"],
        label=r"$\psi_n$"
    )

    plt.plot(
        sol["device"]["x"] * 1e4,
        sol["device"]["psi_p"],
        label=r"$\psi_p$"
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--",
        label="Ge/Si interface"
    )

    plt.xlabel("x (μm)")
    plt.ylabel("Quasi-Fermi Potential")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_electric_field(sol):

    plt.figure(figsize=(8, 5))

    plt.plot(
        sol["device"]["x_edge"] * 1e4,
        sol["device"]["Efield"]
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--",
        label="Ge/Si interface"
    )

    plt.xlabel("x (μm)")
    plt.ylabel("Electric field (V/cm)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_currents(sol):

    plt.figure(figsize=(8,5))

    
    print(sol["ge"]["Fn"][-1])
    print(sol["si"]["Fn"][0])

    print(sol["ge"]["Fp"][-1])
    print(sol["si"]["Fp"][0])


    plt.plot(
        sol["device"]["x_edge"]*1e4,
        sol["device"]["Jn"],
        label="Jn"
    )

    plt.plot(
        sol["device"]["x_edge"]*1e4,
        sol["device"]["Jp"],
        label="Jp"
    )

    plt.plot(
        sol["device"]["x_edge"]*1e4,
        sol["device"]["Jn"] + sol["device"]["Jp"],
        label="Jtot"
    )

    plt.axvline(
        sol["interface_x"]*1e4,
        color="k",
        linestyle="--",
        label="Ge/Si interface"
    )

    plt.xlabel("x (μm)")
    plt.ylabel(r"Current density (A/cm$^2$)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_generation_recombination(sol):
    """
    Plotta G e R.
    """

    

    plt.figure()
    plt.plot(x, sol["G"], label="G")
    plt.plot(x, sol["R"], label="R")
    plt.xlabel("x (cm)")
    plt.ylabel("Rate (cm$^{-3}$ s$^{-1}$)")
    plt.title("Generation and recombination")
    plt.legend()
    plt.grid(True)

def plot_space_charge(sol, phys_ge, phys_si):

    rho_ge = (
        sol["ge"]["p"]
        - sol["ge"]["n"]
        + phys_ge["Nd"]
        - phys_ge["Na"]
    )

    rho_si = (
        sol["si"]["p"]
        - sol["si"]["n"]
        + phys_si["Nd"]
        - phys_si["Na"]
    )

    x = np.concatenate([
        sol["ge"]["x"],
        sol["si"]["x"][1:]
    ])

    rho = np.concatenate([
        rho_ge,
        rho_si[1:]
    ])

    plt.figure(figsize=(8, 5))

    plt.plot(
        x * 1e4,
        rho
    )

    plt.axhline(
        0,
        color="k",
        linewidth=1
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--",
        label="Ge/Si interface"
    )

    plt.xlabel("x (μm)")
    plt.ylabel(r"$p-n+N_D-N_A$ (cm$^{-3}$)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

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


def plot_band_diagram(sol):

    plt.figure(figsize=(8,5))

    plt.plot(
        sol["device"]["x"]*1e4,
        sol["device"]["Ec"],
        label="Ec"
    )

    plt.plot(
        sol["device"]["x"]*1e4,
        sol["device"]["Ev"],
        label="Ev"
    )

    plt.plot(
        sol["device"]["x"]*1e4,
        sol["device"]["Fn"],
        "--",
        label="Fn"
    )

    plt.plot(
        sol["device"]["x"]*1e4,
        sol["device"]["Fp"],
        "--",
        label="Fp"
    )

    plt.axvline(
        sol["interface_x"]*1e4,
        color="k",
        linestyle="--",
        label="Ge/Si interface"
    )

    plt.xlabel("x (μm)")
    plt.ylabel("Energy (eV)")

    plt.grid(True)
    plt.legend()
    plt.tight_layout()

