import os
import ctypes

import numpy as np
import devsim
import devsim.python_packages
from devsim.python_packages.simple_physics import *
from devsim import *

from params.base import *

# Define Helper Functions

def make_node_model(device, region, name, equation, d_n="0", d_p="0", d_phi="0"):
    """
    Crea un node model e le sue derivate rispetto a:
        psi_n, psi_p, phi
    """

    node_model(
        device=device,
        region=region,
        name=name,
        equation=equation
    )

    node_model(
        device=device,
        region=region,
        name=f"{name}:psi_n",
        equation=d_n
    )

    node_model(
        device=device,
        region=region,
        name=f"{name}:psi_p",
        equation=d_p
    )

    node_model(
        device=device,
        region=region,
        name=f"{name}:phi",
        equation=d_phi
    )


def make_edge_model(device, region, name, equation, d_n0="0", d_n1="0", d_p0="0", d_p1="0", d_phi0="0", d_phi1="0",):
    """
    Crea un edge model e le sue derivate rispetto a:
        psi_n@n0, psi_n@n1
        psi_p@n0, psi_p@n1
        phi@n0,   phi@n1
    """

    edge_model(
        device=device,
        region=region,
        name=name,
        equation=equation
    )

    edge_model(
        device=device,
        region=region,
        name=f"{name}:psi_n@n0",
        equation=d_n0
    )

    edge_model(
        device=device,
        region=region,
        name=f"{name}:psi_n@n1",
        equation=d_n1
    )

    edge_model(
        device=device,
        region=region,
        name=f"{name}:psi_p@n0",
        equation=d_p0
    )

    edge_model(
        device=device,
        region=region,
        name=f"{name}:psi_p@n1",
        equation=d_p1
    )

    edge_model(
        device=device,
        region=region,
        name=f"{name}:phi@n0",
        equation=d_phi0
    )

    edge_model(
        device=device,
        region=region,
        name=f"{name}:phi@n1",
        equation=d_phi1
    )


def make_contact_model(device, contact, name, equation, d_n="0", d_p="0", d_phi="0"):
    """
    Crea un contact node model e le sue derivate rispetto a:
        psi_n, psi_p, phi
    """

    contact_node_model(
        device=device,
        contact=contact,
        name=name,
        equation=equation
    )

    contact_node_model(
        device=device,
        contact=contact,
        name=f"{name}:psi_n",
        equation=d_n
    )

    contact_node_model(
        device=device,
        contact=contact,
        name=f"{name}:psi_p",
        equation=d_p
    )

    contact_node_model(
        device=device,
        contact=contact,
        name=f"{name}:phi",
        equation=d_phi
    )


def contact_potential(Nnet, ni, Vt):

    if abs(Nnet) < ni:
        return 0.0

    return Vt*np.sign(Nnet)*np.log(abs(Nnet)/ni)

def compute_equilibrium(dev, region):
    material = region.material

    ni = material.ni
    Vt = dev.Vt

    Na = region.Na
    Nd = region.Nd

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
    phi_eq = Vt * psi_p0
    phi_eq = 0

    rho_eq = p_eq - n_eq + Nd - Na

    return Equilibrium(
        Delta=Delta,
        n_eq=n_eq,
        p_eq=p_eq,
        rho_eq=rho_eq,
        psi_n0=psi_n0,
        psi_p0=psi_p0,
        phi_eq=phi_eq,
    )