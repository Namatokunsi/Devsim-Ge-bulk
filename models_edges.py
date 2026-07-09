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

def create_electric_field_model(dev):
    """
    Crea il modello edge del campo elettrico:

        Efield = -(phi@n1 - phi@n0)/EdgeLength
               =  (phi@n0 - phi@n1)/EdgeLength
    """

    make_edge_model(
        dev,
        name="Efield",
        equation="-(phi@n1 - phi@n0)/EdgeLength",
        d_phi0="1/EdgeLength",
        d_phi1="-1/EdgeLength"
    )

    print("Created edge model: Efield")
    
def create_poisson_edge_flux_model(dev):
    """
    Crea il flusso edge per l'equazione di Poisson:

        PoissonEdgeFlux = Permittivity*(phi@n0 - phi@n1)/EdgeLength

    Coerente con:

        Efield = (phi@n0 - phi@n1)/EdgeLength
    """

    make_edge_model(
        dev,
        name="PoissonEdgeFlux",
        equation="Permittivity*(phi@n0 - phi@n1)/EdgeLength",
        d_phi0="Permittivity/EdgeLength",
        d_phi1="-Permittivity/EdgeLength"
    )

    print("Created edge model: PoissonEdgeFlux")

def create_sg_voltage_drop_model(dev):
    """
    Crea il potential drop adimensionale usato da Scharfetter-Gummel:

        vdiff = (phi@n0 - phi@n1)/Vt
    """

    device = dev["device"]
    region = dev["region"]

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

def create_electron_sg_current_model(dev):
    """
    Crea la corrente elettronica Scharfetter-Gummel:

        Jn = q*mu_n*Vt/EdgeLength *
             [ n@n1*B(-vdiff) - n@n0*B(vdiff) ]

    con:
        n@ni = ni*exp(psi_n@ni)

    La forma con clipping evita overflow durante stress test.
    """

    device = dev["device"]
    region = dev["region"]

    Jn_SG = (
        "q*mu_n*Vt/EdgeLength*("
        "ni*exp(max(min(psi_n@n1,40),-40))*B(-vdiff)"
        " - "
        "ni*exp(max(min(psi_n@n0,40),-40))*B(vdiff)"
        ")"
    )

    edge_model(
        device=device,
        region=region,
        name="Jn",
        equation=Jn_SG
    )

    CreateEdgeModelDerivatives(
        device,
        region,
        "Jn",
        Jn_SG,
        "psi_n"
    )

    CreateEdgeModelDerivatives(
        device,
        region,
        "Jn",
        Jn_SG,
        "phi"
    )

    # Jn non dipende direttamente da psi_p
    edge_model(device=device, region=region, name="Jn:psi_p@n0", equation="0")
    edge_model(device=device, region=region, name="Jn:psi_p@n1", equation="0")

    print("Created edge model: Jn")

def create_hole_sg_current_model(dev):
    """
    Crea la corrente lacunare Scharfetter-Gummel:

        Jp = q*mu_p*Vt/EdgeLength *
             [ p@n0*B(-vdiff) - p@n1*B(vdiff) ]

    con:
        p@ni = ni*exp(psi_p@ni)

    La forma con clipping evita overflow durante stress test.
    """

    device = dev["device"]
    region = dev["region"]

    Jp_SG = (
        "q*mu_p*Vt/EdgeLength*("
        "ni*exp(psi_p@n0)*B(-vdiff)"
        " - "
        "ni*exp(psi_p@n1)*B(vdiff)"
        ")"
    )

    edge_model(
        device=device,
        region=region,
        name="Jp",
        equation=Jp_SG
    )

    CreateEdgeModelDerivatives(
        device,
        region,
        "Jp",
        Jp_SG,
        "psi_p"
    )

    CreateEdgeModelDerivatives(
        device,
        region,
        "Jp",
        Jp_SG,
        "phi"
    )

    # Jp non dipende direttamente da psi_n
    edge_model(device=device, region=region, name="Jp:psi_n@n0", equation="0")
    edge_model(device=device, region=region, name="Jp:psi_n@n1", equation="0")

    print("Created edge model: Jp")