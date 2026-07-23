import numpy as np


def extract_metrics(sol, dev):

    metrics = {}

    ge = dev.ge_region
    si = dev.si_region

    eq_ge = ge.eq
    eq_si = si.eq

    # ==========================================
    # EXCESS CARRIERS
    # ==========================================

    dn_ge = sol["ge"]["n"] - eq_ge.n_eq
    dp_ge = sol["ge"]["p"] - eq_ge.p_eq

    dn_si = sol["si"]["n"] - eq_si.n_eq
    dp_si = sol["si"]["p"] - eq_si.p_eq

    metrics["dn_ge_max"] = np.max(dn_ge)
    metrics["dp_ge_max"] = np.max(dp_ge)

    metrics["dn_si_max"] = np.max(dn_si)
    metrics["dp_si_max"] = np.max(dp_si)

    # ==========================================
    # CARRIER DENSITIES
    # ==========================================

    metrics["n_ge_min"] = np.min(sol["ge"]["n"])
    metrics["n_ge_max"] = np.max(sol["ge"]["n"])

    metrics["p_ge_min"] = np.min(sol["ge"]["p"])
    metrics["p_ge_max"] = np.max(sol["ge"]["p"])

    metrics["n_si_min"] = np.min(sol["si"]["n"])
    metrics["n_si_max"] = np.max(sol["si"]["n"])

    metrics["p_si_min"] = np.min(sol["si"]["p"])
    metrics["p_si_max"] = np.max(sol["si"]["p"])

    # ==========================================
    # POTENTIAL
    # ==========================================

    metrics["phi_min"] = np.min(
        sol["device"]["phi"]
    )

    metrics["phi_max"] = np.max(
        sol["device"]["phi"]
    )

    metrics["phi_jump_interface"] = (
        sol["ge"]["phi"][-1]
        - sol["si"]["phi"][0]
    )

    # ==========================================
    # QUASI FERMI
    # ==========================================

    metrics["psi_n_min"] = np.min(
        sol["device"]["psi_n"]
    )

    metrics["psi_n_max"] = np.max(
        sol["device"]["psi_n"]
    )

    metrics["psi_p_min"] = np.min(
        sol["device"]["psi_p"]
    )

    metrics["psi_p_max"] = np.max(
        sol["device"]["psi_p"]
    )

    # ==========================================
    # SPACE CHARGE
    # ==========================================

    rho_ge = (
        sol["ge"]["p"]
        - sol["ge"]["n"]
        + ge.Nd
        - ge.Na
    )

    rho_si = (
        sol["si"]["p"]
        - sol["si"]["n"]
        + si.Nd
        - si.Na
    )

    metrics["rho_ge_abs_max"] = np.max(
        np.abs(rho_ge)
    )

    metrics["rho_si_abs_max"] = np.max(
        np.abs(rho_si)
    )

    metrics["rho_abs_max"] = max(
        metrics["rho_ge_abs_max"],
        metrics["rho_si_abs_max"],
    )

    # ==========================================
    # ELECTRIC FIELD
    # ==========================================

    E = sol["device"]["Efield"]

    metrics["E_min"] = np.min(E)
    metrics["E_max"] = np.max(E)

    metrics["E_abs_max"] = np.max(
        np.abs(E)
    )

    # ==========================================
    # CURRENTS
    # ==========================================

    Jn = sol["device"]["Jn"]
    Jp = sol["device"]["Jp"]

    metrics["Jn_abs_max"] = np.max(
        np.abs(Jn)
    )

    metrics["Jp_abs_max"] = np.max(
        np.abs(Jp)
    )

    metrics["Jtot_abs_max"] = np.max(
        np.abs(Jn + Jp)
    )

    # ==========================================
    # INTERFACE VALUES
    # ==========================================

    metrics["n_interface_ge"] = (
        sol["ge"]["n"][-1]
    )

    metrics["n_interface_si"] = (
        sol["si"]["n"][0]
    )

    metrics["p_interface_ge"] = (
        sol["ge"]["p"][-1]
    )

    metrics["p_interface_si"] = (
        sol["si"]["p"][0]
    )

    metrics["Fn_interface_ge"] = (
        sol["ge"]["Fn"][-1]
    )

    metrics["Fn_interface_si"] = (
        sol["si"]["Fn"][0]
    )

    metrics["Fp_interface_ge"] = (
        sol["ge"]["Fp"][-1]
    )

    metrics["Fp_interface_si"] = (
        sol["si"]["Fp"][0]
    )

    return metrics


def print_metrics(metrics):

    print()
    print("=" * 60)
    print("METRICS")
    print("=" * 60)

    for key, value in metrics.items():

        try:
            print(
                f"{key:30s} = {value:.6e}"
            )

        except Exception:

            print(
                f"{key:30s} = {value}"
            )