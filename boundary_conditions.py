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
# CONTACT BOUNDARY CONDITIONS
# =========================

def create_contact_bc_on_side(dev, side):
    """
    Crea le condizioni al contorno su un singolo lato del dispositivo.

    Parameters
    ----------
    dev : dict
        Dizionario device.
    side : str
        "left" oppure "right".

    BC implementate:
        psi_n = psi_n_eq
        psi_p = psi_p_eq
        phi   = V_left oppure V_right

    Nota:
        Queste sono BC Dirichlet ideali.
        S1 e S2 non vengono ancora usati.
    """

    device = dev["device"]

    if side not in ["left", "right"]:
        raise ValueError("side must be either 'left' or 'right'.")

    # Nome contatto DEVSim
    contact = dev.get(f"{side}_contact", side)

    # Parametro di potenziale da usare nella BC:
    # side = "left"  -> V_left
    # side = "right" -> V_right
    voltage_parameter = f"V_{side}"

    # Nomi dei modelli BC
    bc_n_name = f"BC_{side}_n"
    bc_p_name = f"BC_{side}_p"
    bc_phi_name = f"BC_phi_{side}"

    # =========================
    # Electron BC
    # =========================

    make_contact_model(
        dev,
        contact=contact,
        name=bc_n_name,
        equation="psi_n-psi_n_eq",
        d_n="1",
        d_p="0",
        d_phi="0"
    )

    contact_equation(
        device=device,
        contact=contact,
        name="n",
        node_model=bc_n_name
    )

    # =========================
    # Hole BC
    # =========================

    make_contact_model(
        dev,
        contact=contact,
        name=bc_p_name,
        equation="psi_p-psi_p_eq",
        d_n="0",
        d_p="1",
        d_phi="0"
    )

    contact_equation(
        device=device,
        contact=contact,
        name="p",
        node_model=bc_p_name
    )

    # =========================
    # Poisson / potential BC
    # =========================

    make_contact_model(
        dev,
        contact=contact,
        name=bc_phi_name,
        equation=f"phi - {voltage_parameter}",
        d_n="0",
        d_p="0",
        d_phi="1"
    )

    contact_equation(
        device=device,
        contact=contact,
        name="phi",
        node_model=bc_phi_name
    )

    print(f"Created {side} contact BCs on contact '{contact}'")