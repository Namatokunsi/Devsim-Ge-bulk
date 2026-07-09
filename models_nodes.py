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

def create_carrier_models(dev):
    """
    Crea i modelli nodali delle densità di portatori:
        n = ni*exp(psi_n)
        p = ni*exp(psi_p)

    e le derivate necessarie per Newton.
    """

    device = dev["device"]
    region = dev["region"]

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

def create_generation_model(dev):
    """
    Crea il modello di generazione ottica:
        G = G0*exp(-alpha*x)
    """

    device = dev["device"]
    region = dev["region"]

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

def create_srh_model(dev):
    """
    Crea il modello SRH a singolo livello:

        R = (n*p - ni^2) / (tau_p*(n+n1) + tau_n*(p+p1))

    con derivate rispetto a psi_n e psi_p.
    """

    device = dev["device"]
    region = dev["region"]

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
        dev,
        name="R",
        equation="R_num/R_den",
        d_n="R_dpsin",
        d_p="R_dpsip",
        d_phi="0"
    )

    print("Created SRH recombination model: R")

def create_net_generation_recombination_models(dev):
    """
    Crea i termini nodali delle equazioni di continuità:

        Net_n = q*(G - R)
        Net_p = q*(R - G)

    """

    make_node_model(
        dev,
        name="Net_n",
        equation="q*(G-R)",
        d_n="-q*R_dpsin",
        d_p="-q*R_dpsip",
        d_phi="0"
    )

    make_node_model(
        dev,
        name="Net_p",
        equation="q*(R-G)",
        d_n="q*R_dpsin",
        d_p="q*R_dpsip",
        d_phi="0"
    )

    print("Created net generation/recombination models: Net_n, Net_p")

def create_poisson_charge_model(dev):
    """
    Crea il termine di carica per Poisson.

    Convenzione usata:
        PoissonEdgeFlux = Permittivity*(phi@n0 - phi@n1)/EdgeLength

    Quindi:
        PoissonCharge = -q*(p - n + Nd - Na)
    """

    make_node_model(
        dev,
        name="PoissonCharge",
        equation="-q*(p-n + Nd - Na)",
        d_n="q*n",
        d_p="-q*p",
        d_phi="0"
    )

    print("Created Poisson charge model: PoissonCharge")

