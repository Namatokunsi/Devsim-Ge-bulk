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

def create_edge_models(dev, region_name):
    create_electric_field_model(dev,region_name)
    create_poisson_edge_flux_model(dev,region_name)
    create_sg_voltage_drop_model(dev, region_name)
    create_electron_sg_current_model(dev,region_name)
    create_hole_sg_current_model(dev,region_name)


def create_electric_field_model(dev, region_name):
    """
    Crea il modello edge del campo elettrico:

        Efield = -(phi@n1 - phi@n0)/EdgeLength
               =  (phi@n0 - phi@n1)/EdgeLength
    """
    device = dev.name
    region = region_name

    make_edge_model(
        device = device,
        region=region,
        name="Efield",
        equation="-(phi@n1 - phi@n0)/EdgeLength",
        d_phi0="1/EdgeLength",
        d_phi1="-1/EdgeLength"
    )

    print("Created edge model: Efield")
    
def create_poisson_edge_flux_model(dev, region_name):
    """
    Crea il flusso edge per l'equazione di Poisson:

        PoissonEdgeFlux = Permittivity*(phi@n0 - phi@n1)/EdgeLength

    Coerente con:

        Efield = (phi@n0 - phi@n1)/EdgeLength
    """

    device = dev.name
    region = region_name

    make_edge_model(
        device = device,
        region=region,
        name="PoissonEdgeFlux",
        equation="Permittivity*(phi@n0 - phi@n1)/EdgeLength",
        d_phi0="Permittivity/EdgeLength",
        d_phi1="-Permittivity/EdgeLength"
    )

    print("Created edge model: PoissonEdgeFlux")

def create_sg_voltage_drop_model(dev, region_name):
    """
    Crea il potential drop adimensionale usato da Scharfetter-Gummel:

        vdiff = (phi@n0 - phi@n1)/Vt
    """

    device = dev.name
    region = region_name

    edge_model(
        device=device,
        region=region,
        name="vdiff",
        equation="(phi@n0 - phi@n1)/Vt"
    )

    edge_model(
        device=device,
        region=region,
        name="vdiff:phi@n0",
        equation="1/Vt"
    )

    edge_model(
        device=device,
        region=region,
        name="vdiff:phi@n1",
        equation="-1/Vt"
    )

    # vdiff non dipende direttamente da psi_n o psi_p
    edge_model(device=device, region=region, name="vdiff:psi_n@n0", equation="0")
    edge_model(device=device, region=region, name="vdiff:psi_n@n1", equation="0")
    edge_model(device=device, region=region, name="vdiff:psi_p@n0", equation="0")
    edge_model(device=device, region=region, name="vdiff:psi_p@n1", equation="0")

    print("Created edge model: vdiff")

def create_electron_sg_current_model(dev, region_name):
    """
    Crea la corrente elettronica Scharfetter-Gummel:

        Jn = q*mu_n*Vt/EdgeLength *
             [ n@n1*B(-vdiff) - n@n0*B(vdiff) ]

    con:
        n@ni = ni*exp(psi_n@ni)

    La forma con clipping evita overflow durante stress test.
    """

    device = dev.name
    region = region_name


    Bp = "diff(B(vdiff),vdiff)"

    Jn = (
        "q*mu_n*Vt/EdgeLength*("
        "ni*exp(max(min(psi_n@n1,40),-40))*B(-vdiff)"
        "-"
        "ni*exp(max(min(psi_n@n0,40),-40))*B(vdiff)"
        ")"
    )

    dJn_dpsin0 = (
        "-q*mu_n*Vt/EdgeLength*"
        "ni*exp(max(min(psi_n@n0,40),-40))*B(vdiff)"
    )

    dJn_dpsin1 = (
        "+q*mu_n*Vt/EdgeLength*"
        "ni*exp(max(min(psi_n@n1,40),-40))*B(-vdiff)"
    )

    dJn_dphi0 = (
        "q*mu_n/EdgeLength*("
        "-ni*exp(max(min(psi_n@n1,40),-40))*(" + Bp + ")"
        "-"
        "ni*exp(max(min(psi_n@n0,40),-40))*(" + Bp + ")"
        ")"
    )

    dJn_dphi1 = (
        "q*mu_n/EdgeLength*("
        "+ni*exp(max(min(psi_n@n1,40),-40))*(" + Bp + ")"
        "+"
        "ni*exp(max(min(psi_n@n0,40),-40))*(" + Bp + ")"
        ")"
    )

    make_edge_model(
        device = device,
        region = region,
        name="Jn",
        equation=Jn,
        d_n0=dJn_dpsin0,
        d_n1=dJn_dpsin1,
        d_p0="0",
        d_p1="0",
        d_phi0=dJn_dphi0,
        d_phi1=dJn_dphi1,
    )

    print("Created edge model: Jn")

    print("Created edge model: Jn")

def create_hole_sg_current_model(dev, region_name):
    """
    Crea la corrente lacunare Scharfetter-Gummel:

        Jp = q*mu_p*Vt/EdgeLength *
             [ p@n0*B(-vdiff) - p@n1*B(vdiff) ]

    con:
        p@ni = ni*exp(psi_p@ni)

    La forma con clipping evita overflow durante stress test.
    """
    
    device = dev.name
    region = region_name

    Bp = "diff(B(vdiff),vdiff)"

    Jp = (
        "q*mu_p*Vt/EdgeLength*("
        "ni*exp(max(min(psi_p@n0,40),-40))*B(-vdiff)"
        "-"
        "ni*exp(max(min(psi_p@n1,40),-40))*B(vdiff)"
        ")"
    )

    dJp_dpsip0 = (
        "+q*mu_p*Vt/EdgeLength*"
        "ni*exp(max(min(psi_p@n0,40),-40))*B(-vdiff)"
    )

    dJp_dpsip1 = (
        "-q*mu_p*Vt/EdgeLength*"
        "ni*exp(max(min(psi_p@n1,40),-40))*B(vdiff)"
    )

    dJp_dphi0 = (
        "q*mu_p/EdgeLength*("
        "-ni*exp(max(min(psi_p@n0,40),-40))*(" + Bp + ")"
        "-"
        "ni*exp(max(min(psi_p@n1,40),-40))*(" + Bp + ")"
        ")"
    )

    dJp_dphi1 = (
        "q*mu_p/EdgeLength*("
        "+ni*exp(max(min(psi_p@n0,40),-40))*(" + Bp + ")"
        "+"
        "ni*exp(max(min(psi_p@n1,40),-40))*(" + Bp + ")"
        ")"
    )

    make_edge_model(
        device = device,
        region=region,
        name="Jp",
        equation=Jp,
        d_n0="0",
        d_n1="0",
        d_p0=dJp_dpsip0,
        d_p1=dJp_dpsip1,
        d_phi0=dJp_dphi0,
        d_phi1=dJp_dphi1,
    )

    print("Created edge model: Jp")

    print("Created edge model: Jp")