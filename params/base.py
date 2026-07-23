from dataclasses import dataclass
from typing import Optional


@dataclass
class MaterialConfig:

    # --------------------------------------------------
    # IDENTIFICATION
    # --------------------------------------------------

    name: str

    # --------------------------------------------------
    # BAND STRUCTURE
    # --------------------------------------------------

    Eg: float
    chi: float

    # --------------------------------------------------
    # DENSITY OF STATES
    # --------------------------------------------------

    Nc: float
    Nv: float

    ni: float

    # --------------------------------------------------
    # DIELECTRIC
    # --------------------------------------------------

    epsr: float

    # --------------------------------------------------
    # MOBILITIES
    # --------------------------------------------------

    mun: float
    mup: float

    # --------------------------------------------------
    # THERMAL VELOCITIES
    # --------------------------------------------------

    vn: float
    vp: float

    # --------------------------------------------------
    # SRH PARAMETERS
    # --------------------------------------------------

    taun: float
    taup: float

    Et: float = 0.0

    # --------------------------------------------------
    # OPTIONAL
    # --------------------------------------------------

    strain: float = 0.0


@dataclass
class RegionConfig:

    name: str

    material: MaterialConfig

    width: float

    Na: float
    Nd: float

    N: float

    eq: Optional["Equilibrium"] = None

@dataclass
class InterfaceConfig:

    name: str

    DeltaEc: float
    DeltaEv: float

    Sn_int: float
    Sp_int: float

    Qit: float

    gamma: float

@dataclass
class DeviceConfig:

    name: str

    ge_region: RegionConfig

    si_region: RegionConfig

    interface: InterfaceConfig

    right_contact: str
    left_contact: str

    generation: float

    alpha: float

    T: float

    Vt: float

    eps0: float

    q: float

    bias: float

@dataclass
class Equilibrium:

    Delta: float

    n_eq: float
    p_eq: float

    rho_eq: float

    psi_n0: float
    psi_p0: float

    phi_eq: float


@dataclass
class ContactConfig:

    name: str

    bias: float

    
    Sn: float = 1e7
    Sp: float = 1e7