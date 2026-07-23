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


def create_mesh_and_device(device):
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

    mesh = "mesh"

    W_Ge = device.ge_region.width
    W_Si = device.si_region.width

    N_Ge = device.ge_region.N
    N_Si = device.si_region.N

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
        name=device.left_contact.name,
        tag="left",
        material="metal"
    )

    add_1d_contact(
        mesh=mesh,
        name=device.right_contact.name,
        tag="right",
        material="metal"
    )

    # ==================================================
    # INTERFACE
    # ==================================================

    add_1d_interface(
        mesh=mesh,
        name=device.interface.name,
        tag="interface"
    )

    # ==================================================
    # REGIONS
    # ==================================================

    add_1d_region(
        mesh=mesh,
        material="Ge",
        region=device.ge_region.name,
        tag1="left",
        tag2="interface"
    )

    add_1d_region(
        mesh=mesh,
        material="Si",
        region=device.si_region.name,
        tag1="interface",
        tag2="right"
    )

    # ==================================================
    # DEVICE
    # ==================================================

    finalize_mesh(mesh=mesh)

    create_device(
        mesh=mesh,
        device=device.name
    )

    print("Created mesh and device")
    print(f"  Ge thickness = {W_Ge:.3e} cm")
    print(f"  Si thickness = {W_Si:.3e} cm")
    print(get_region_list(device=device.name))
    print(get_interface_list(device=device.name))
