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

def create_ge_si_interface_psi(dev):

    
    # hybrid:
    #   solver converge alla soluzione banale. Non adatto alle condizioni Jn,Jp
    #
    # fluxterm:
    #   solver itera correttamente. Fa crashare il kernel nel caso si definiscono interface_model con altri interface_model, è consigliato utilizzare le stringhe python per definire le equazioni dei modelli.
    #
    # mantenere fluxterm


    device = dev["device"]
    interface = dev["interface"]

    # ==================================================
    # SRH AUXILIARY LEVELS
    # ==================================================
    '''
    interface_model(
        device=device,
        interface=interface,
        name="n1_int",
        equation="1"
    )

    interface_model(
        device=device,
        interface=interface,
        name="p1_int",
        equation="1"
    )
    '''
    n1_int = "1"
    p1_int = "1"


    NAVG = "0.5*(ni_ge*exp(psi_n@r0)+ni_si*exp(psi_n@r1))"
    PAVG = "0.5*(ni_ge*exp(psi_p@r0)+ni_si*exp(psi_p@r1))"

    D = f"((({NAVG}+{n1_int})/Sn_int)+(({PAVG}+{p1_int})/Sp_int))"
    N = f"(({NAVG})*({PAVG})-ni_int*ni_int)"

    RINT = f"({N}/{D})"

    R0_int = "(ni_int*vn_int)"

    RINT_norm = f"({RINT}/{R0_int})"
    '''
    interface_model(
        device=device,
        interface=interface,
        name="RINT",
        equation=f"{RINT}"
    )
    '''
    interface_model(
        device=device,
        interface=interface,
        name="RINT_norm",
        equation=f"{RINT_norm}"
    )
    # ==========================================
    # SRH DERIVATIVES
    # ==========================================
    
    dR_dn = f"(gamma*((({PAVG})*({D}))-({N})/Sn_int)/(({D})*({D})))"
    dR_dp = f"(gamma*((({NAVG})*({D}))-({N})/Sp_int)/(({D})*({D})))"

    dn_dpsin_r0 = f"0.5*ni_ge*exp(psi_n@r0)"
    dn_dpsin_r1 = f"0.5*ni_si*exp(psi_n@r1)"

    dp_dpsip_r0 = f"0.5*ni_ge*exp(psi_p@r0)"
    dp_dpsip_r1 = f"0.5*ni_si*exp(psi_p@r1)"

    
    interface_model(
        device=device,
        interface=interface,
        name="test_dR_dn",
        equation=dR_dn
    )

    interface_model(
        device=device,
        interface=interface,
        name="test_dR_dp",
        equation=dR_dp
    )
    

    '''
    interface_model(
        device=device,
        interface=interface,
        name="RINT_norm:psi_n@r0",
        equation=f"(({dR_dn})*({dn_dpsin_r0}))/{R0_int}"
    )

    interface_model(
        device=device,
        interface=interface,
        name="RINT_norm:psi_n@r1",
        equation=f"(({dR_dn})*({dn_dpsin_r1}))/{R0_int}"
    )

    interface_model(
        device=device,
        interface=interface,
        name="RINT_norm:psi_p@r0",
        equation=f"(({dR_dp})*({dp_dpsip_r0}))/{R0_int}"
    )

    interface_model(
        device=device,
        interface=interface,
        name="RINT_norm:psi_p@r1",
        equation=f"(({dR_dp})*({dp_dpsip_r1}))/{R0_int}"
    )
    '''
    # ==========================================
    # ELECTRON QUASI-FERMI CONTINUITY
    # ==========================================

    interface_model(
        device=device,
        interface=interface,
        name="Jn_interface",
        equation=f"psi_n@r0-psi_n@r1+log(ni_ge/ni_si)+DeltaEc/Vt+gamma*{RINT_norm}"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jn_interface:psi_n@r0",
        equation=f"1 + ((({dR_dn})*({dn_dpsin_r0}))/{R0_int})"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jn_interface:psi_n@r1",
        equation=f"-1 + ((({dR_dn})*({dn_dpsin_r1}))/{R0_int})"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jn_interface:psi_p@r0",
        equation=f"((({dR_dp})*({dp_dpsip_r0}))/{R0_int})"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jn_interface:psi_p@r1",
        equation=f"((({dR_dp})*({dp_dpsip_r1}))/{R0_int})"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jn_interface:phi@r0",
        equation="0"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jn_interface:phi@r1",
        equation="0"
    )

    # ==========================================
    # HOLE QUASI-FERMI CONTINUITY
    # ==========================================

    interface_model(
        device=device,
        interface=interface,
        name="Jp_interface",
        equation=f"psi_p@r0-psi_p@r1+log(ni_ge/ni_si)-DeltaEv/Vt-gamma*{RINT_norm}"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jp_interface:psi_p@r0",
        equation=f"1 - ((({dR_dp})*({dp_dpsip_r0}))/{R0_int})"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jp_interface:psi_p@r1",
        equation=f"-1 - ((({dR_dp})*({dp_dpsip_r1}))/{R0_int})"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jp_interface:psi_n@r0",
        equation=f"-((({dR_dn})*({dn_dpsin_r0}))/{R0_int})"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jp_interface:psi_n@r1",
        equation=f"-((({dR_dn})*({dn_dpsin_r1}))/{R0_int})"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jp_interface:phi@r0",
        equation="0"
    )

    interface_model(
        device=device,
        interface=interface,
        name="Jp_interface:phi@r1",
        equation="0"
    )


    

    # ==========================================
    # POTENTIAL CONTINUITY
    # ==========================================

    interface_model(
        device=device,
        interface=interface,
        name="phi_continuity",
        equation="phi@r0-phi@r1 + DeltaEc"
    )

    interface_model(
        device=device,
        interface=interface,
        name="phi_continuity:phi@r0",
        equation="1"
    )

    interface_model(
        device=device,
        interface=interface,
        name="phi_continuity:phi@r1",
        equation="-1"
    )

    # ==========================================
    # INTERFACE EQUATIONS
    # ==========================================

    interface_equation(
        device=device,
        interface=interface,
        name="phi",
        interface_model="phi_continuity",
        type="continuous"
    )

    interface_equation(
        device=device,
        interface=interface,
        name="n",
        interface_model="Jn_interface",
        type="fluxterm"
    )

    interface_equation(
        device=device,
        interface=interface,
        name="p",
        interface_model="Jp_interface",
        type="fluxterm"
    )

    print("Created psi-based interface")


