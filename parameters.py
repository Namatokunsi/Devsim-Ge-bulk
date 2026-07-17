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

def define_device_parameters():
    # =========================
    # DEVICE / MESH PARAMETERS
    # =========================

    dev = {

        "device": "dev1",
        "mesh": "mesh1",

        "region_ge": "ge",
        "region_si": "si",

        "left_contact": "left",
        "right_contact": "right",

        "interface": "ge_si",

        "W_Ge": 8e-4,
        "W_Si": 2e-4,

        "N_Ge": 200,
        "N_Si": 50,


    }

    return dev

def define_interface_parameters():
    # =========================
    # INTERFACE PARAMETERS
    # =========================

    interface_params = {

        "Sn_int": 1e2,
        "Sp_int": 1e2,

        "vn_int": 1e7,
        "vp_int": 1e7,

        "Et_int": 0.0,
        "DeltaEc": 0.05,
        "DeltaEv": 0.41,

        "Qit": 1e12
    }

    return interface_params

def define_default_parameters_Ge():
    """
    Definisce i dizionari principali del modello:

        mat  -> parametri materiale Germanio
        dev  -> geometria, mesh, nomi DEVSim
        phys -> parametri fisici/simulazione
        eq   -> equilibrio calcolato da compute_equilibrium(mat, phys)

    Returns
    -------
    mat, dev, phys, eq : tuple of dict
    """


    # =========================
    # MATERIAL PARAMETERS
    # =========================

    mat = {

        # Fundamental constants
        "q": 1.602176634e-19,       # C
        "kT_q": 0.02585,            # V, at 300 K
        "eps0": 8.854e-14,          # F/cm
        "T": 300,        

        # Germanium parameters at 300 K
        "eps_r": 16.0,
        "Eg": 0.66,                 # eV
        "chi": 4.0,                 # eV

        "Nc": 1.04e19,              # cm^-3
        "Nv": 6.0e18,               # cm^-3
        "ni": 2.4e13,               # cm^-3

        "mu_n": 3900.0,             # cm^2/Vs
        "mu_p": 1900.0,             # cm^2/Vs

        "mn_eff": 0.22,             # m*/m0
        "mp_eff": 0.34,             # m*/m0

        # Lattice / thermal
        "lattice_a": 5.646e-8,      # cm
        "phonon_energy": 0.037,     # eV
        "thermal_conductivity": 0.6 # W/cmK
    }

    # Derived material quantities
    mat["Permittivity"] = mat["eps_r"] * mat["eps0"]      # F/cm
    mat["Dn"] = mat["mu_n"] * mat["kT_q"]                 # cm^2/s
    mat["Dp"] = mat["mu_p"] * mat["kT_q"]                 # cm^2/s


 


    # =========================
    # PHYSICS / SIMULATION PARAMETERS
    # =========================

    phys = {

        # TDD / lifetime related
        "Ntdd": 1e7,
        "tau_tdd": 0.7 / 3e7,

        # Doping
        "Nd": 0.0,
        "Na": 1e15,

        # SRH lifetimes
        "tau_n": 2e-8,
        "tau_p": 2e-8,

        # Trap energy relative to intrinsic level
        "Et_Ei": 0.02,

        # Optical generation
        "G0": 0,      # cm^-3 s^-1
        "alpha": 1e4,    # cm^-1



        # Applied voltage
        "Vapp": 0,

        #BC selection
        "Contactmodel": "Dirichlet"
    }

    # Keep tau as the TDD-related lifetime, if needed elsewhere
    phys["tau"] = phys["tau_tdd"]

    # =========================
    # EQUILIBRIUM
    # =========================

    eq = compute_equilibrium(mat, phys)

    return mat, phys, eq

def define_default_parameters_Si():
    """
    Definisce i dizionari principali del modello:

        mat  -> parametri materiale Germanio
        dev  -> geometria, mesh, nomi DEVSim
        phys -> parametri fisici/simulazione
        eq   -> equilibrio calcolato da compute_equilibrium(mat, phys)

    Returns
    -------
    mat, dev, phys, eq : tuple of dict
    """

    # =========================
    # MATERIAL PARAMETERS
    # =========================

    mat = {

    # Fundamental constants
    "q": 1.602176634e-19,       # C
    "kT_q": 0.02585,            # V, at 300 K
    "eps0": 8.854e-14,          # F/cm
    "T": 300,

    # =========================
    # Silicon @ 300 K
    # =========================

    "eps_r": 11.7,

    "Eg": 1.12,               # eV
    "chi": 4.05,              # eV

    "Nc": 2.8e19,             # cm^-3
    "Nv": 1.04e19,            # cm^-3

    "ni": 1.0e10,             # cm^-3

    "mu_n": 1350.0,           # cm^2/Vs
    "mu_p": 480.0,            # cm^2/Vs

    # opzionali
    "mn_eff": 1.08,
    "mp_eff": 0.56,

    "lattice_a": 5.431e-8,    # cm
    "thermal_conductivity": 1.5, # W/cmK
    }

    # Derived material quantities
    mat["Permittivity"] = mat["eps_r"] * mat["eps0"]      # F/cm
    mat["Dn"] = mat["mu_n"] * mat["kT_q"]                 # cm^2/s
    mat["Dp"] = mat["mu_p"] * mat["kT_q"]                 # cm^2/s


    # =========================
    # DEVICE / MESH PARAMETERS
    # =========================

    dev = {

        "device": "dev1",
        "mesh": "mesh1",

        "region_ge": "ge",
        "region_si": "si",

        "left_contact": "left",
        "right_contact": "right",

        "interface": "ge_si",

        "W_Ge": 8e-4,
        "W_Si": 2e-4,

        "N_Ge": 200,
        "N_Si": 50,
    }


    # =========================
    # PHYSICS / SIMULATION PARAMETERS
    # =========================

    phys = {
        # Temperature
        "T": 300.0,

        # TDD / lifetime related
        "Ntdd": 1e7,
        "tau_tdd": 0.7 / 3e7,

        # Doping
        "Nd": 1e17,
        "Na": 0,

        # SRH lifetimes
        "tau_n": 2e-8,
        "tau_p": 2e-8,

        # Trap energy relative to intrinsic level
        "Et_Ei": 0.02,

        # Optical generation
        "G0": 0,      # cm^-3 s^-1
        "alpha": 1e4,    # cm^-1




        # Applied voltage
        "Vapp": 1,

        #BC selection
        "Contactmodel": "Dirichlet"
    }

    # Keep tau as the TDD-related lifetime, if needed elsewhere
    phys["tau"] = phys["tau_tdd"]

    # =========================
    # EQUILIBRIUM
    # =========================

    eq = compute_equilibrium(mat, phys)

    return mat, phys, eq


def compute_equilibrium(mat, phys):
    ni = mat["ni"]
    Vt = mat["kT_q"]

    Na = phys["Na"]
    Nd = phys["Nd"]

    Delta = Na - Nd   # positive for p-type, negative for n-type

    if abs(Delta) < 1e-30:
        # Intrinsic material
        n_eq = ni
        p_eq = ni

    elif Delta > 0:
        # p-type
        p_eq = 0.5 * (Delta + np.sqrt(Delta**2 + 4.0 * ni**2))
        n_eq = ni**2 / p_eq

    else:
        # n-type
        Delta_n = -Delta
        n_eq = 0.5 * (Delta_n + np.sqrt(Delta_n**2 + 4.0 * ni**2))
        p_eq = ni**2 / n_eq

    psi_n0 = np.log(n_eq / ni)
    psi_p0 = np.log(p_eq / ni)
    phi_eq = Vt * np.log(p_eq / ni)

    rho_eq = p_eq - n_eq + Nd - Na

    Vapp = phys["Vapp"]
    V_left = phi_eq
    V_right = phi_eq + Vapp

    eq = {
        "Delta": Delta,

        "n_eq": n_eq,
        "p_eq": p_eq,
        "rho_eq": rho_eq,

        "psi_n0": psi_n0,
        "psi_p0": psi_p0,
        "phi_eq": phi_eq,

        "V_left": V_left,
        "V_right": V_right,
    }

    return eq

def set_all_parameters(device, region, mat, phys, eq):
    # =========================
    # MATERIAL PARAMETERS
    # =========================

    set_parameter(device=device, region=region, name="Permittivity", value=mat["Permittivity"])

    set_parameter(device=device, region=region, name="Eg", value=mat["Eg"])
    set_parameter(device=device, region=region, name="Nc", value=mat["Nc"])
    set_parameter(device=device, region=region, name="Nv", value=mat["Nv"])
    set_parameter(device=device, region=region, name="ni", value=mat["ni"])

    set_parameter(device=device, region=region, name="mu_n", value=mat["mu_n"])
    set_parameter(device=device, region=region, name="mu_p", value=mat["mu_p"])

    set_parameter(device=device, region=region, name="Dn", value=mat["Dn"])
    set_parameter(device=device, region=region, name="Dp", value=mat["Dp"])


    # =========================
    # EQUILIBRIUM PARAMETERS
    # =========================

    set_parameter(device=device, region=region, name="n_eq", value=eq["n_eq"])
    set_parameter(device=device, region=region, name="p_eq", value=eq["p_eq"])

    set_parameter(device=device, region=region, name="psi_n_eq", value=eq["psi_n0"])
    set_parameter(device=device, region=region, name="psi_p_eq", value=eq["psi_p0"])

    set_parameter(device=device, region=region, name="V_left", value=eq["V_left"])
    set_parameter(device=device, region=region, name="V_right", value=eq["V_right"])

    # =========================
    # SRH PARAMETERS
    # =========================

    n1 = mat["ni"] * np.exp(phys["Et_Ei"] / mat["kT_q"])
    p1 = mat["ni"] * np.exp(-phys["Et_Ei"] / mat["kT_q"])

    set_parameter(device=device, region=region, name="n1", value=n1)
    set_parameter(device=device, region=region, name="p1", value=p1)

    set_parameter(device=device, region=region, name="tau", value=phys["tau"])
    set_parameter(device=device, region=region, name="tau_n", value=phys["tau_n"])
    set_parameter(device=device, region=region, name="tau_p", value=phys["tau_p"])

    # =========================
    # DOPING
    # =========================

    set_parameter(device=device, region=region, name="Nd", value=phys["Nd"])
    set_parameter(device=device, region=region, name="Na", value=phys["Na"])

    # =========================
    # GENERATION
    # =========================

    set_parameter(device=device, region=region, name="G0", value=phys["G0"])
    set_parameter(device=device, region=region, name="alpha", value=phys["alpha"])

def set_device_parameters(device, mat_ge, mat_si):
    # =========================
    # DEVICE PARAMETERS
    # =========================

    set_parameter(device=device, name="T", value=mat_ge["T"])
    set_parameter(device=device, name="q", value=mat_ge["q"])
    set_parameter(device=device, name="eps0", value=mat_ge["eps0"])
    set_parameter(device=device, name="Vt", value=mat_ge["kT_q"])

    ni_int = np.sqrt(mat_ge["ni"] * mat_si["ni"])
    set_parameter(device=device, name="ni_int", value=ni_int)
    set_parameter(device=device,  name="ni_ge", value=mat_ge["ni"])
    set_parameter(device=device,  name="ni_si", value=mat_si["ni"])
    set_parameter(device=device, name="gamma", value=1)


def set_interface_parameters(device, interface_params):
    """
    Imposta i parametri dell'interfaccia Ge-Si.

    Parameters
    ----------
    device : str
        Nome del dispositivo DEVSim.
    interface : str
        Nome dell'interfaccia DEVSim.
    mat : dict
        Dizionario dei parametri del materiale.
    phys : dict
        Dizionario dei parametri fisici/simulazione.
    """

    # =========================
    # INTERFACE PARAMETERS
    # =========================

    set_parameter(device=device, name="vn_int", value=interface_params["vn_int"])
    set_parameter(device=device, name="vp_int", value=interface_params["vp_int"])

    set_parameter(device=device, name="Sn_int", value=interface_params["Sn_int"])
    set_parameter(device=device, name="Sp_int", value=interface_params["Sp_int"])

    set_parameter(device=device, name="Et_int", value=interface_params["Et_int"])
    
    set_parameter(device=device, name="DeltaEc", value=interface_params["DeltaEc"])
    set_parameter(device=device, name="DeltaEv", value=interface_params["DeltaEv"])
    set_parameter(device=device, name="Qit", value=interface_params["Qit"])




def set_bias(dev, region, eq, Vapp):
    """
    Aggiorna il bias applicato modificando V_right.

    Convenzione:
        V_left  = phi_eq
        V_right = phi_eq + Vapp
    """
    device = dev["device"]

    V_left = eq["phi_eq"]
    V_right = eq["phi_eq"] + Vapp

    set_parameter(
        device=device,
        region=region,
        name="V_left",
        value=V_left
    )

    set_parameter(
        device=device,
        region=region,
        name="V_right",
        value=V_right
    )

    print(f"Updated bias: Vapp = {Vapp:.6e} V")
    print(f"  V_left  = {V_left:.6e} V")
    print(f"  V_right = {V_right:.6e} V")