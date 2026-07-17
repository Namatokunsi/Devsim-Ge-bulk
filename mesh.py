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


def create_mesh_and_device(dev):
    """
    Crea una mesh 1D composta da:

        left contact
            |
            Ge
            |
         Ge/Si interface
            |
            Si
            |
        right contact
    """

    mesh = dev["mesh"]

    W_Ge = dev["W_Ge"]
    W_Si = dev["W_Si"]

    N_Ge = dev["N_Ge"]
    N_Si = dev["N_Si"]

    create_1d_mesh(mesh=mesh)

    # ==================================================
    # MESH LINES
    # ==================================================

    add_1d_mesh_line(
        mesh=mesh,
        pos=0.0,
        ps=W_Ge / N_Ge,
        tag="left"
    )

    add_1d_mesh_line(
        mesh=mesh,
        pos=W_Ge,
        ps=min(W_Ge/N_Ge, W_Si/N_Si),
        tag="interface"
    )

    add_1d_mesh_line(
        mesh=mesh,
        pos=W_Ge + W_Si,
        ps=W_Si / N_Si,
        tag="right"
    )

    # ==================================================
    # CONTACTS
    # ==================================================

    add_1d_contact(
        mesh=mesh,
        name=dev["left_contact"],
        tag="left",
        material="metal"
    )

    add_1d_contact(
        mesh=mesh,
        name=dev["right_contact"],
        tag="right",
        material="metal"
    )

    # ==================================================
    # INTERFACE
    # ==================================================

    add_1d_interface(
        mesh=mesh,
        name=dev["interface"],
        tag="interface"
    )

    # ==================================================
    # REGIONS
    # ==================================================

    add_1d_region(
        mesh=mesh,
        material="Ge",
        region=dev["region_ge"],
        tag1="left",
        tag2="interface"
    )

    add_1d_region(
        mesh=mesh,
        material="Si",
        region=dev["region_si"],
        tag1="interface",
        tag2="right"
    )

    # ==================================================
    # DEVICE
    # ==================================================

    finalize_mesh(mesh=mesh)

    create_device(
        mesh=mesh,
        device=dev["device"]
    )

    print("Created mesh and device")
    print(f"  Ge thickness = {W_Ge:.3e} cm")
    print(f"  Si thickness = {W_Si:.3e} cm")
    print(get_region_list(device=dev["device"]))
    print(get_interface_list(device=dev["device"]))
