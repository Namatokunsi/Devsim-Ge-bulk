
import numpy as np
import matplotlib.pyplot as plt
import devsim
import devsim.python_packages
from devsim.python_packages.simple_physics import *
from dataclasses import dataclass
from devsim import *

def set_parameters(dev):

    load_global_parameters(
        dev
    )

    load_material_parameters(
        dev,
        dev.ge_region.name,
        dev.ge_region.material
    )

    load_material_parameters(
        dev,
        dev.si_region.name,
        dev.si_region.material
    )

    load_region_parameters(
        dev,
        dev.ge_region
    )

    load_region_parameters(
        dev,
        dev.si_region
    )   

    load_interface_parameters(
        dev,
        dev.interface
    )
    load_equilibrium_parameters(
        dev
    )


def load_material_parameters(
    dev,
    region_params,
    material_params
):

    device = dev.name
    region = region_params
    material = material_params
 
    Et = material.Et

    n1 = material.ni * np.exp(
        Et / dev.Vt
    )
    
    p1 = material.ni * np.exp(
        -Et / dev.Vt
    )



    parameters = {

        "Eg": material.Eg,
        "chi": material.chi,

        "Nc": material.Nc,
        "Nv": material.Nv,

        "ni": material.ni,

        "epsr": material.epsr,

        "mu_n": material.mun,
        "mu_p": material.mup,

        "vn": material.vn,
        "vp": material.vp,

        "tau_n": material.taun,
        "tau_p": material.taup,

        "Et": material.Et,

        "n1": n1,
        "p1": p1,
    }

    for name, value in parameters.items():

        set_parameter(
            device=device,
            region=region,
            name=name,
            value=value
        )

def load_region_parameters(
    dev,
    region_params
):

    device = dev.name
    region_cfg = region_params

    set_parameter(
        device=device,
        region=region_cfg.name,
        name="Nd",
        value=region_cfg.Nd
    )

    set_parameter(
        device=device,
        region=region_cfg.name,
        name="Na",
        value=region_cfg.Na
    )

def load_interface_parameters(
    dev,
    interface_params
):

    device = dev.name
    interface = interface_params

    ni_int = np.sqrt(dev.si_region.material.ni * dev.ge_region.material.ni)
    vn_int = 0.5 * (dev.si_region.material.vn + dev.ge_region.material.vn)
    vp_int = 0.5 * (dev.si_region.material.vp + dev.ge_region.material.vp)

    parameters = {

        "ni_si": dev.si_region.material.ni,
        "ni_ge": dev.ge_region.material.ni,

        "Nc_ge": dev.ge_region.material.Nc,
        "Nc_si": dev.si_region.material.Nc,

        "ni_int": ni_int,
        "vn_int": vn_int,
        "vp_int": vp_int,

        "DeltaEc": interface.DeltaEc,
        "DeltaEv": interface.DeltaEv,

        "Sn_int": interface.Sn_int,
        "Sp_int": interface.Sp_int,

        "chi_ge": dev.ge_region.material.chi,
        "Eg_ge": dev.ge_region.material.Eg,
        "chi_si": dev.si_region.material.chi,
        "Eg_si": dev.si_region.material.Eg,

        "gamma": interface.gamma,

        "Qit": interface.Qit,
    }

    for name, value in parameters.items():

        set_parameter(
            device=device,
            name=name,
            value=value
        )


def load_global_parameters(
    dev
):

    device = dev.name

    set_parameter(
        device=device,
        name="T",
        value=dev.T
    )
    set_parameter(
        device=device,
        name="Vt",
        value=dev.Vt
    )
    set_parameter(
        device=device,
        name="G0",
        value=dev.generation
    )
    set_parameter(
        device=device,
        name="alpha",
        value=dev.alpha
    )
    set_parameter(
        device=device,
        name="q",
        value=dev.q
    )
    set_parameter(
        device=device,
        name="eps0",
        value=dev.eps0
    )

    set_parameter(
        device=device,
        name="Sn_left",
        value=dev.left_contact.Sn
    )

    set_parameter(
        device=device,
        name="Sp_left",
        value=dev.left_contact.Sp
    )

    set_parameter(
        device=device,
        name="Sn_right",
        value=dev.right_contact.Sn
    )

    set_parameter(
        device=device,
        name="Sp_right",
        value=dev.right_contact.Sp
    )
    
    Permittivity = dev.eps0 * dev.ge_region.material.epsr

    set_parameter(
        device=device,
        name="Permittivity",
        value=Permittivity
    )
    

def load_equilibrium_parameters(dev):

    eq_ge = dev.ge_region.eq
    eq_si = dev.si_region.eq
    device = dev.name

    # ==========================================
    # LEFT CONTACT (Ge side)
    # ==========================================

    set_parameter(
        device=device,
        name="psi_n_eq_left",
        value=eq_ge.psi_n0
    )

    set_parameter(
        device=device,
        name="psi_p_eq_left",
        value=eq_ge.psi_p0
    )

    set_parameter(
        device=device,
        name="V_left",
        value=eq_ge.phi_eq + dev.left_contact.bias
    )

    # ==========================================
    # RIGHT CONTACT (Si side)
    # ==========================================

    set_parameter(
        device=device,
        name="psi_n_eq_right",
        value=eq_si.psi_n0
    )

    set_parameter(
        device=device,
        name="psi_p_eq_right",
        value=eq_si.psi_p0
    )

    set_parameter(
        device=device,
        name="V_right",
        value=eq_si.phi_eq + dev.right_contact.bias
    )

    set_parameter(
        device=device,
        name="n_eq_left",
        value=eq_ge.n_eq
    )

    set_parameter(
        device=device,
        name="p_eq_left",
        value=eq_ge.p_eq
    )

    set_parameter(
        device=device,
        name="n_eq_right",
        value=eq_si.n_eq
    )

    set_parameter(
        device=device,
        name="p_eq_right",
        value=eq_si.p_eq
    )

    print("Loaded equilibrium BC parameters")
