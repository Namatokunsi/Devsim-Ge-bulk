from dataclasses import asdict

def print_parameters(dev):

    print_dataclass(
        "GE MATERIAL",
        dev.ge_region.material
    )

    print_dataclass(
        "SI MATERIAL",
        dev.si_region.material
    )

    print_dataclass(
        "GE REGION",
        dev.ge_region
    )

    print_dataclass(
        "SI REGION",
        dev.si_region
    )

    print_dataclass(
        "INTERFACE",
        dev.interface
    )


def print_dataclass(title, obj):

    print()
    print("=" * 60)
    print(title)
    print("=" * 60)

    for k, v in asdict(obj).items():
        print(f"{k:15s} : {v}")


def validate_parameters(dev):

    # ==================================================
    # MATERIALS
    # ==================================================

    for region in [dev.ge_region, dev.si_region]:

        mat = region.material

        assert mat.Eg > 0, \
            f"{mat.name}: Eg must be > 0"

        assert mat.chi > 0, \
            f"{mat.name}: chi must be > 0"

        assert mat.Nc > 0, \
            f"{mat.name}: Nc must be > 0"

        assert mat.Nv > 0, \
            f"{mat.name}: Nv must be > 0"

        assert mat.ni > 0, \
            f"{mat.name}: ni must be > 0"

        assert mat.epsr > 1, \
            f"{mat.name}: epsr must be > 1"

        assert mat.mun > 0, \
            f"{mat.name}: mun must be > 0"

        assert mat.mup > 0, \
            f"{mat.name}: mup must be > 0"

        assert mat.vn > 0, \
            f"{mat.name}: vn must be > 0"

        assert mat.vp > 0, \
            f"{mat.name}: vp must be > 0"

        assert mat.taun > 0, \
            f"{mat.name}: taun must be > 0"

        assert mat.taup > 0, \
            f"{mat.name}: taup must be > 0"

    # ==================================================
    # REGIONS
    # ==================================================

    for region in [dev.ge_region, dev.si_region]:

        assert region.width > 0, \
            f"{region.name}: width must be > 0"

        assert region.Na >= 0, \
            f"{region.name}: Na must be >= 0"

        assert region.Nd >= 0, \
            f"{region.name}: Nd must be >= 0"

    # ==================================================
    # INTERFACE
    # ==================================================

    interface = dev.interface

    assert interface.DeltaEc >= 0, \
        "DeltaEc must be >= 0"

    assert interface.DeltaEv >= 0, \
        "DeltaEv must be >= 0"

    assert interface.Sn_int > 0, \
        "Sn_int must be > 0"

    assert interface.Sp_int > 0, \
        "Sp_int must be > 0"

    # Qit può essere positiva o negativa
    assert np.isfinite(interface.Qit), \
        "Qit must be finite"

    # ==================================================
    # NUMERICS
    # ==================================================

    numerics = dev.numerics

    assert numerics.gamma >= 0, \
        "gamma must be >= 0"

    # ==================================================
    # PHYSICAL SANITY CHECKS
    # ==================================================

    assert dev.si_region.material.Eg > \
           dev.ge_region.material.Eg, \
           "Expected Eg(Si) > Eg(Ge)"

    assert dev.si_region.material.ni < \
           dev.ge_region.material.ni, \
           "Expected ni(Si) < ni(Ge)"

    assert (
        dev.interface.DeltaEc +
        dev.interface.DeltaEv
    ) <= (
        dev.si_region.material.Eg -
        dev.ge_region.material.Eg +
        0.2
    ), \
        "Band offsets look inconsistent"

    print("Parameter validation passed.")