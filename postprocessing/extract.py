import numpy as np

from devsim import (
    get_node_model_values,
    get_edge_model_values,
    get_parameter,
)


def extract_region_solution(
    device,
    region_name,
    material,
    Vt,
):

    """
    Estrae la soluzione di una singola regione.
    """

    x = np.array(
        get_node_model_values(
            device=device,
            region=region_name,
            name="x",
        )
    )

    phi = np.array(
        get_node_model_values(
            device=device,
            region=region_name,
            name="phi",
        )
    )

    psi_n = np.array(
        get_node_model_values(
            device=device,
            region=region_name,
            name="psi_n",
        )
    )

    psi_p = np.array(
        get_node_model_values(
            device=device,
            region=region_name,
            name="psi_p",
        )
    )

    n = np.array(
        get_node_model_values(
            device=device,
            region=region_name,
            name="n",
        )
    )

    p = np.array(
        get_node_model_values(
            device=device,
            region=region_name,
            name="p",
        )
    )

    Efield = np.array(
        get_edge_model_values(
            device=device,
            region=region_name,
            name="Efield",
        )
    )

    Jn = np.array(
        get_edge_model_values(
            device=device,
            region=region_name,
            name="Jn",
        )
    )

    Jp = np.array(
        get_edge_model_values(
            device=device,
            region=region_name,
            name="Jp",
        )
    )

    x_edge = 0.5 * (
        x[:-1] + x[1:]
    )

    # ==========================================
    # BAND DIAGRAM
    # ==========================================

    Ec = -phi - material.chi

    Ev = Ec - material.Eg

    Ei = Ec - material.Eg / 2.0

    Fn = Ei + Vt * psi_n

    Fp = Ei - Vt * psi_p

    return {
        "x": x,
        "phi": phi,
        "psi_n": psi_n,
        "psi_p": psi_p,
        "n": n,
        "p": p,
        "Jn": Jn,
        "Jp": Jp,
        "Ec": Ec,
        "Ev": Ev,
        "Ei": Ei,
        "Fn": Fn,
        "Fp": Fp,
        "x_edge": x_edge,
        "Efield": Efield,
    }


def extract_solution(dev):

    device = dev.name

    Vt = dev.Vt

    region_ge = dev.ge_region
    region_si = dev.si_region

    sol = {}

    # ==========================================
    # GE
    # ==========================================

    sol["ge"] = extract_region_solution(
        device=device,
        region_name=region_ge.name,
        material=region_ge.material,
        Vt=Vt,
    )

    # ==========================================
    # SI
    # ==========================================

    sol["si"] = extract_region_solution(
        device=device,
        region_name=region_si.name,
        material=region_si.material,
        Vt=Vt,
    )

    # ==========================================
    # WHOLE DEVICE
    # ==========================================

    ge = sol["ge"]
    si = sol["si"]

    sol["device"] = {

        "x": np.concatenate([
            ge["x"],
            si["x"][1:],
        ]),

        "phi": np.concatenate([
            ge["phi"],
            si["phi"][1:],
        ]),

        "psi_n": np.concatenate([
            ge["psi_n"],
            si["psi_n"][1:],
        ]),

        "psi_p": np.concatenate([
            ge["psi_p"],
            si["psi_p"][1:],
        ]),

        "n": np.concatenate([
            ge["n"],
            si["n"][1:],
        ]),

        "p": np.concatenate([
            ge["p"],
            si["p"][1:],
        ]),

        "Ec": np.concatenate([
            ge["Ec"],
            si["Ec"][1:],
        ]),

        "Ev": np.concatenate([
            ge["Ev"],
            si["Ev"][1:],
        ]),

        "Ei": np.concatenate([
            ge["Ei"],
            si["Ei"][1:],
        ]),

        "Fn": np.concatenate([
            ge["Fn"],
            si["Fn"][1:],
        ]),

        "Fp": np.concatenate([
            ge["Fp"],
            si["Fp"][1:],
        ]),

        "x_edge": np.concatenate([
            ge["x_edge"],
            si["x_edge"],
        ]),

        "Efield": np.concatenate([
            ge["Efield"],
            si["Efield"],
        ]),

        "Jn": np.concatenate([
            ge["Jn"],
            si["Jn"],
        ]),

        "Jp": np.concatenate([
            ge["Jp"],
            si["Jp"],
        ]),
    }

    # ==========================================
    # INTERFACE POSITION
    # ==========================================

    sol["interface_x"] = region_ge.width

    return sol