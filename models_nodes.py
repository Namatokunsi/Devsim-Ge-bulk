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

def create_solution_variables(dev, region_params):
    """
    Crea e inizializza le variabili di soluzione
    nella regione specificata.

    Parameters
    ----------
    dev : dict
        Dizionario dispositivo.

    region : str
        Nome della regione DEVSim
        (es. "ge" oppure "si").

    eq : dict
        Dizionario dell'equilibrio della regione.
    """

    device = dev.name
    region = region_params.name
    eq = region_params.eq

    psi_n0 = eq.psi_n0
    psi_p0 = eq.psi_p0
    phi_eq = eq.phi_eq

    # =========================
    # psi_n
    # =========================

    node_solution(
        device=device,
        region=region,
        name="psi_n"
    )

    set_node_value(
        device=device,
        region=region,
        name="psi_n",
        value=psi_n0
    )

    edge_from_node_model(
        device=device,
        region=region,
        node_model="psi_n"
    )

    # =========================
    # psi_p
    # =========================

    node_solution(
        device=device,
        region=region,
        name="psi_p"
    )

    set_node_value(
        device=device,
        region=region,
        name="psi_p",
        value=psi_p0
    )

    edge_from_node_model(
        device=device,
        region=region,
        node_model="psi_p"
    )

    # =========================
    # phi
    # =========================

    node_solution(
        device=device,
        region=region,
        name="phi"
    )

    set_node_value(
        device=device,
        region=region,
        name="phi",
        value=phi_eq
    )

    edge_from_node_model(
        device=device,
        region=region,
        node_model="phi"
    )

    print(f"Created solution variables in region '{region}'")
    print(f"  psi_n0 = {psi_n0:.6e}")
    print(f"  psi_p0 = {psi_p0:.6e}")
    print(f"  phi_eq = {phi_eq:.6e}")

def create_nodes_models(dev, region_name):

    create_carrier_models(dev, region_name)
    create_generation_model(dev,region_name)
    create_srh_model(dev, region_name)
    create_net_generation_recombination_models(dev, region_name)
    create_poisson_charge_model(dev, region_name)


    

def create_carrier_models(dev, region_name):
    """
    Crea i modelli nodali delle densità di portatori:
        n = ni*exp(psi_n)
        p = ni*exp(psi_p)

    e le derivate necessarie per Newton.
    """

    device = dev.name
    region = region_name

    # Electron density
    node_model(
        device=device,
        region=region,
        name="n",
        equation="ni*exp(psi_n)"
    )

    # Hole density
    node_model(
        device=device,
        region=region,
        name="p",
        equation="ni*exp(psi_p)"
    )

    # Edge values from node models
    edge_from_node_model(
        device=device,
        region=region,
        node_model="n"
    )

    edge_from_node_model(
        device=device,
        region=region,
        node_model="p"
    )

    # Derivatives of n
    node_model(
        device=device,
        region=region,
        name="n:psi_n",
        equation="n"
    )

    node_model(
        device=device,
        region=region,
        name="n:psi_p",
        equation="0"
    )

    node_model(
        device=device,
        region=region,
        name="n:phi",
        equation="0"
    )

    # Derivatives of p
    node_model(
        device=device,
        region=region,
        name="p:psi_p",
        equation="p"
    )

    node_model(
        device=device,
        region=region,
        name="p:psi_n",
        equation="0"
    )

    node_model(
        device=device,
        region=region,
        name="p:phi",
        equation="0"
    )

    print("Created carrier models: n, p")

def create_generation_model(dev, region):
    """
    Crea il modello di generazione ottica:
        G = G0*exp(-alpha*x)
    """

    device = dev.name

    node_model(
        device=device,
        region=region,
        name="G",
        equation="G0*exp(-alpha*x)"
    )

    # G non dipende direttamente da psi_n, psi_p, phi
    node_model(
        device=device,
        region=region,
        name="G:psi_n",
        equation="0"
    )

    node_model(
        device=device,
        region=region,
        name="G:psi_p",
        equation="0"
    )

    node_model(
        device=device,
        region=region,
        name="G:phi",
        equation="0"
    )

    print("Created generation model: G")

def create_srh_model(dev, region):
    """
    Crea il modello SRH a singolo livello:

        R = (n*p - ni^2) / (tau_p*(n+n1) + tau_n*(p+p1))

    con derivate rispetto a psi_n e psi_p.
    """

    device = dev.name

    # Numerator
    node_model(
        device=device,
        region=region,
        name="R_num",
        equation="n*p-ni^2"
    )

    # Denominator
    node_model(
        device=device,
        region=region,
        name="R_den",
        equation="tau_p*(n+n1)+tau_n*(p+p1)"
    )

    # dR/dpsi_n
    node_model(
        device=device,
        region=region,
        name="R_dpsin",
        equation="n*(p*R_den - R_num*tau_p)/(R_den^2)"
    )

    # dR/dpsi_p
    node_model(
        device=device,
        region=region,
        name="R_dpsip",
        equation="p*(n*R_den - R_num*tau_n)/(R_den^2)"
    )

    make_node_model(
        device = device,
        region = region,
        name="R",
        equation="R_num/R_den",
        d_n="R_dpsin",
        d_p="R_dpsip",
        d_phi="0"
    )

    print("Created SRH recombination model: R")

def create_net_generation_recombination_models(dev, region):
    """
    Crea i termini nodali delle equazioni di continuità:

        Net_n = q*(G - R)
        Net_p = q*(R - G)

    """
    device = dev.name

    make_node_model(
        device = device,
        region = region,
        name="Net_n",
        equation="q*(G-R)",
        d_n="-q*R_dpsin",
        d_p="-q*R_dpsip",
        d_phi="0"
    )

    make_node_model(
        device = device,
        region = region,
        name="Net_p",
        equation="q*(R-G)",
        d_n="q*R_dpsin",
        d_p="q*R_dpsip",
        d_phi="0"
    )

    print("Created net generation/recombination models: Net_n, Net_p")

def create_poisson_charge_model(dev, region):
    """
    Crea il termine di carica per Poisson.

    Convenzione usata:
        PoissonEdgeFlux = Permittivity*(phi@n0 - phi@n1)/EdgeLength

    Quindi:
        PoissonCharge = -q*(p - n + Nd - Na)
    """
    device = dev.name

    make_node_model(
        device = device,
        region = region,
        name="PoissonCharge",
        equation="-q*(p-n + Nd - Na)",
        d_n="q*n",
        d_p="-q*p",
        d_phi="0"
    )

    print("Created Poisson charge model: PoissonCharge")

