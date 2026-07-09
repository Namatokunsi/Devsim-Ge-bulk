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
    Crea mesh 1D, contatti, regione e device DEVSim.

    Parameters
    ----------
    dev : dict
        Dizionario contenente:
        - device
        - region
        - mesh
        - W
        - N
        - material
        - left_contact
        - right_contact
    """

    device = dev["device"]
    region = dev["region"]
    mesh = dev["mesh"]

    W = dev["W"]
    N = dev["N"]

    material = dev.get("material", "Ge")
    left_contact = dev.get("left_contact", "left")
    right_contact = dev.get("right_contact", "right")

    dx_target = W / (N - 1) 

    # =========================
    # MESH 1D
    # =========================

    create_1d_mesh(mesh=mesh)

    # Left boundary
    add_1d_mesh_line(
        mesh=mesh,
        pos=0.0,
        tag=left_contact,
        ps=dx_target
    )

    # Internal nodes
    for i in range(1, N - 1):
        x_i = W * i / (N - 1)

        add_1d_mesh_line(
            mesh=mesh,
            pos=x_i,
            ps=dx_target
        )

    # Right boundary
    add_1d_mesh_line(
        mesh=mesh,
        pos=W,
        tag=right_contact,
        ps=dx_target
    )

    # =========================
    # CONTACTS
    # =========================

    add_1d_contact(
        mesh=mesh,
        name=left_contact,
        tag=left_contact,
        material="metal"
    )

    add_1d_contact(
        mesh=mesh,
        name=right_contact,
        tag=right_contact,
        material="metal"
    )

    # =========================
    # REGION
    # =========================

    add_1d_region(
        mesh=mesh,
        material=material,
        region=region,
        tag1=left_contact,
        tag2=right_contact
    )

    # =========================
    # FINALIZE
    # =========================

    finalize_mesh(mesh=mesh)
    create_device(mesh=mesh, device=device)

    print("Created 1D device")
    print("  device =", device)
    print("  region =", region)
    print("  mesh   =", mesh)
    print("  W      =", W, "cm")
    print("  N      =", N)
    print("  dx     ≈", W / (N - 1), "cm")

def create_solution_variables(dev, eq):

    psi_n0 = eq["psi_n0"]
    psi_p0 = eq["psi_p0"]
    phi_eq = eq["phi_eq"]
    
    device = dev["device"]
    region = dev["region"]

    
    node_solution(device=device, region=region, name="psi_n")
    set_node_value(device=device, region=region, name="psi_n", value = psi_n0)
    edge_from_node_model(device=device, region=region, node_model="psi_n")
    
    
    node_solution(device=device, region=region, name="psi_p")
    edge_from_node_model(device=device, region=region, node_model="psi_p")
    set_node_value(device=device, region=region, name="psi_p", value = psi_p0)
    
    
    node_solution(device=device, region=region, name="phi")
    edge_from_node_model(device=device, region=region, node_model="phi")
    set_node_value(device=device, region=region, name="phi", value = phi_eq)

    print("Created solution variables")
    print(f"  psi_n initial value = {eq['psi_n0']:.6e}")
    print(f"  psi_p initial value = {eq['psi_p0']:.6e}")
    print(f"  phi   initial value = {eq['phi_eq']:.6e} V")

