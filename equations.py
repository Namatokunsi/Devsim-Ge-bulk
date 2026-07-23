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
# EQUATIONS
# =========================

def create_equations(dev, region_name):
    """
    Crea le tre equazioni bulk del modello:

        1. Continuità elettronica:
            variable_name = psi_n
            node_model    = Net_n
            edge_model    = Jn

        2. Continuità lacunare:
            variable_name = psi_p
            node_model    = Net_p
            edge_model    = Jp

        3. Poisson:
            variable_name = phi
            node_model    = PoissonCharge
            edge_model    = PoissonEdgeFlux
    """

    device = dev.name
    region = region_name

    # =========================
    # Electron continuity equation
    # =========================

    equation(
        device=device,
        region=region,
        name="n",
        variable_name="psi_n",
        node_model="Net_n",
        edge_model="Jn",
        variable_update="default"
    )

    # =========================
    # Hole continuity equation
    # =========================

    equation(
        device=device,
        region=region,
        name="p",
        variable_name="psi_p",
        node_model="Net_p",
        edge_model="Jp",
        variable_update="default"
    )

    # =========================
    # Poisson equation
    # =========================

    equation(
        device=device,
        region=region,
        name="phi",
        variable_name="phi",
        node_model="PoissonCharge",
        edge_model="PoissonEdgeFlux",
        variable_update="default"
    )

    print("Created equations:")
    print("  n   equation -> variable psi_n, node model Net_n, edge model Jn")
    print("  p   equation -> variable psi_p, node model Net_p, edge model Jp")
    print("  phi equation -> variable phi,   node model PoissonCharge, edge model PoissonEdgeFlux")