from materials.base import RegionConfig

REGION_GE = RegionConfig(

    name="ge",

    material=GE,

    width=8e-4,

    Nd=0.0,
    Na=1e15,
)

REGION_SI = RegionConfig(

    name="si",

    material=SI,

    width=2e-4,

    Nd=1e17,
    Na=0.0,
)