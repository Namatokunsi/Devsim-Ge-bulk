from params.base import InterfaceConfig
from params.base import ContactConfig

GE_SI_INTERFACE = InterfaceConfig(

    name = "ge_si",

    DeltaEc=0.05,
    DeltaEv=0.41,

    Sn_int=1e5,
    Sp_int=1e5,

    Qit=0.0,

    gamma=0,
)

LEFT_CONTACT = ContactConfig(
    name = "left_contact",
    
    bias = 0.0,

    Sn=1e5,
    Sp=1e5,

)

RIGHT_CONTACT = ContactConfig(
    name = "right_contact",

    bias = 0,

    Sn=1e5,
    Sp=1e5,
)