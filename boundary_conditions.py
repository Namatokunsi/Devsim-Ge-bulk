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

def create_contact_bc_on_side(
    dev,
    side,
    Contactmodel="Dirichlet"
):
    """
    Create contact boundary conditions.

    side:
        "left" or "right"

    Available models:
        Dirichlet
        SVR
    """

    if side not in ["left", "right"]:
        raise ValueError(
            "side must be either 'left' or 'right'"
        )

    device = dev.name

    # ==========================================
    # CONTACT NAME
    # ==========================================

    if side == "left":
        contact = dev.left_contact.name
    else:
        contact = dev.right_contact.name

    # ==========================================
    # PARAMETER NAMES
    # ==========================================

    psi_n_eq = f"psi_n_eq_{side}"
    psi_p_eq = f"psi_p_eq_{side}"

    voltage_parameter = f"V_{side}"

    # ==========================================
    # SRV CONTACT MODEL
    # ==========================================

    if Contactmodel == "SVR":

        Sn = f"Sn_{side}"
        Sp = f"Sp_{side}"

                
        Sn = f"Sn_{side}"
        Sp = f"Sp_{side}"

        n_eq = f"n_eq_{side}"
        p_eq = f"p_eq_{side}"


        # ----------------------
        # Electron BC
        # ----------------------

        make_contact_model(
            device=device,
            contact=contact,
            name=f"BC_n_{side}",
            equation=f"q*{Sn}*(n-{n_eq})",
            d_n=f"q*{Sn}*n",
            d_p="0",
            d_phi="0",
        )

        # ----------------------
        # Hole BC
        # ----------------------

        make_contact_model(
            device=device,
            contact=contact,
            name=f"BC_p_{side}",
            equation=f"-q*{Sp}*(p-{p_eq})",
            d_n="0",
            d_p=f"-q*{Sp}*p",
            d_phi="0",
        )

        # ----------------------
        # Potential BC
        # ----------------------

        make_contact_model(
            device = device,
            contact=contact,
            name=f"BC_phi_{side}",
            equation=f"phi-{voltage_parameter}",
            d_n="0",
            d_p="0",
            d_phi="1",
        )

        contact_equation(
            device=device,
            contact=contact,
            name="phi",
            node_model=f"BC_phi_{side}",
        )

        contact_equation(
            device=device,
            contact=contact,
            name="n",
            edge_model="Jn",
            node_model=f"BC_n_{side}",
        )

        contact_equation(
            device=device,
            contact=contact,
            name="p",
            edge_model="Jp",
            node_model=f"BC_p_{side}",
        )

        print(
            f"Created SRV BCs on {side} contact"
        )

    # ==========================================
    # DIRICHLET CONTACT MODEL
    # ==========================================

    else:

        bc_n_name = f"BC_n_{side}"
        bc_p_name = f"BC_p_{side}"
        bc_phi_name = f"BC_phi_{side}"

        # ----------------------
        # Electron BC
        # ----------------------

        make_contact_model(
            device = device,
            contact=contact,
            name=bc_n_name,
            equation=f"psi_n-{psi_n_eq}",
            d_n="1",
            d_p="0",
            d_phi="0",
        )

        contact_equation(
            device=device,
            contact=contact,
            name="n",
            node_model=bc_n_name,
        )

        # ----------------------
        # Hole BC
        # ----------------------

        make_contact_model(
            device = device,
            contact=contact,
            name=bc_p_name,
            equation=f"psi_p-{psi_p_eq}",
            d_n="0",
            d_p="1",
            d_phi="0",
        )

        contact_equation(
            device=device,
            contact=contact,
            name="p",
            node_model=bc_p_name,
        )

        # ----------------------
        # Potential BC
        # ----------------------

        make_contact_model(
            device = device,
            contact=contact,
            name=bc_phi_name,
            equation=f"phi-{voltage_parameter}",
            d_n="0",
            d_p="0",
            d_phi="1",
        )

        contact_equation(
            device=device,
            contact=contact,
            name="phi",
            node_model=bc_phi_name,
        )

        print(
            f"Created Dirichlet BCs on {side} contact "
            f"('{contact}')"
        )