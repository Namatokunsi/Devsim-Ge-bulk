from dataclasses import dataclass


@dataclass
class Material:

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
class Region:

    name: str

    material: Material

    width: float

    Na: float
    Nd: float

@dataclass
class InterfaceConfig:

    DeltaEc: float
    DeltaEv: float

    Sn_int: float
    Sp_int: float

    Qit: float

    gamma: float