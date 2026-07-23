from params.base import DeviceConfig
from params.regions import REGION_GE, REGION_SI
from params.interfaces import GE_SI_INTERFACE, LEFT_CONTACT, RIGHT_CONTACT

DEVICE = DeviceConfig(
    name = "device",
    ge_region=REGION_GE,
    si_region=REGION_SI,
    interface=GE_SI_INTERFACE,
    right_contact = RIGHT_CONTACT,
    left_contact = LEFT_CONTACT,

    generation=1e21,
    alpha = 1e5,
    T=300.0,
    Vt=0.02585,
    q=1.602e-19,
    eps0 = 8.854187817e-14,
    bias = 0,
)

