import numpy as np
import matplotlib.pyplot as plt


def plot_all(sol, dev):

    plot_carriers(sol)

    plot_excess_carriers(sol, dev)

    plot_phi(sol)

    plot_psi(sol)

    plot_electric_field(sol)

    plot_space_charge(sol, dev)

    plot_currents(sol)

    plot_band_diagram(sol)

    plt.show()

def plot_currents(sol):

    plt.figure(figsize=(8, 5))

    Jtot = (
        sol["device"]["Jn"]
        + sol["device"]["Jp"]
    )

    plt.plot(
        sol["device"]["x_edge"] * 1e4,
        sol["device"]["Jn"],
        label="Jn"
    )

    plt.plot(
        sol["device"]["x_edge"] * 1e4,
        sol["device"]["Jp"],
        label="Jp"
    )

    plt.plot(
        sol["device"]["x_edge"] * 1e4,
        Jtot,
        label="Jtot"
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--"
    )

    plt.xlabel("x (μm)")
    plt.ylabel(r"Current density (A/cm$^2$)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()



def plot_carriers(sol):

    plt.figure(figsize=(8, 5))

    plt.semilogy(
        sol["device"]["x"] * 1e4,
        sol["device"]["n"],
        label="n"
    )

    plt.semilogy(
        sol["device"]["x"] * 1e4,
        sol["device"]["p"],
        label="p"
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--",
        label="Ge/Si interface"
    )

    plt.xlabel("x (μm)")
    plt.ylabel(r"Carrier density (cm$^{-3}$)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_excess_carriers(sol, dev):

    eq_ge = dev.ge_region.eq
    eq_si = dev.si_region.eq

    dn_ge = sol["ge"]["n"] - eq_ge.n_eq
    dp_ge = sol["ge"]["p"] - eq_ge.p_eq

    dn_si = sol["si"]["n"] - eq_si.n_eq
    dp_si = sol["si"]["p"] - eq_si.p_eq

    x = np.concatenate([
        sol["ge"]["x"],
        sol["si"]["x"][1:]
    ])

    dn = np.concatenate([
        dn_ge,
        dn_si[1:]
    ])

    dp = np.concatenate([
        dp_ge,
        dp_si[1:]
    ])

    plt.figure(figsize=(8, 5))

    plt.semilogy(
        x * 1e4,
        np.abs(dn),
        label=r"$|\Delta n|$"
    )

    plt.semilogy(
        x * 1e4,
        np.abs(dp),
        label=r"$|\Delta p|$"
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--"
    )

    plt.xlabel("x (μm)")
    plt.ylabel(r"Excess carrier density (cm$^{-3}$)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_excess_carriers(sol, dev):

    eq_ge = dev.ge_region.eq
    eq_si = dev.si_region.eq

    dn_ge = sol["ge"]["n"] - eq_ge.n_eq
    dp_ge = sol["ge"]["p"] - eq_ge.p_eq

    dn_si = sol["si"]["n"] - eq_si.n_eq
    dp_si = sol["si"]["p"] - eq_si.p_eq

    x = np.concatenate([
        sol["ge"]["x"],
        sol["si"]["x"][1:]
    ])

    dn = np.concatenate([
        dn_ge,
        dn_si[1:]
    ])

    dp = np.concatenate([
        dp_ge,
        dp_si[1:]
    ])

    plt.figure(figsize=(8, 5))

    plt.semilogy(
        x * 1e4,
        np.abs(dn),
        label=r"$|\Delta n|$"
    )

    plt.semilogy(
        x * 1e4,
        np.abs(dp),
        label=r"$|\Delta p|$"
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--"
    )

    plt.xlabel("x (μm)")
    plt.ylabel(r"Excess carrier density (cm$^{-3}$)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_psi(sol):

    plt.figure(figsize=(8, 5))

    plt.plot(
        sol["device"]["x"] * 1e4,
        sol["device"]["psi_n"],
        label=r"$\psi_n$"
    )

    plt.plot(
        sol["device"]["x"] * 1e4,
        sol["device"]["psi_p"],
        label=r"$\psi_p$"
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--"
    )

    plt.xlabel("x (μm)")
    plt.ylabel("Psi")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_electric_field(sol):

    plt.figure(figsize=(8, 5))

    plt.plot(
        sol["device"]["x_edge"] * 1e4,
        sol["device"]["Efield"]
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--"
    )

    plt.xlabel("x (μm)")
    plt.ylabel("Electric field (V/cm)")
    plt.grid(True)
    plt.tight_layout()

def plot_space_charge(sol, dev):

    rho_ge = (
        sol["ge"]["p"]
        - sol["ge"]["n"]
        + dev.ge_region.Nd
        - dev.ge_region.Na
    )

    rho_si = (
        sol["si"]["p"]
        - sol["si"]["n"]
        + dev.si_region.Nd
        - dev.si_region.Na
    )

    x = np.concatenate([
        sol["ge"]["x"],
        sol["si"]["x"][1:]
    ])

    rho = np.concatenate([
        rho_ge,
        rho_si[1:]
    ])

    plt.figure(figsize=(8, 5))

    plt.plot(
        x * 1e4,
        rho
    )

    plt.axhline(
        0,
        color="k",
        linewidth=1
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--"
    )

    plt.xlabel("x (μm)")
    plt.ylabel(r"$p-n+N_D-N_A$")
    plt.grid(True)
    plt.tight_layout()

def plot_phi(sol):

    plt.figure(figsize=(8, 5))

    plt.plot(
        sol["device"]["x"] * 1e4,
        sol["device"]["phi"],
        lw=2,
        label="phi"
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--"
    )

    plt.xlabel("x (μm)")
    plt.ylabel("Potential (V)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

def plot_band_diagram(sol):

    plt.figure(figsize=(8, 5))

    plt.plot(
        sol["device"]["x"] * 1e4,
        sol["device"]["Ec"],
        label="Ec"
    )

    plt.plot(
        sol["device"]["x"] * 1e4,
        sol["device"]["Ev"],
        label="Ev"
    )

    plt.plot(
        sol["device"]["x"] * 1e4,
        sol["device"]["Fn"],
        "--",
        label="Fn"
    )

    plt.plot(
        sol["device"]["x"] * 1e4,
        sol["device"]["Fp"],
        "--",
        label="Fp"
    )

    plt.axvline(
        sol["interface_x"] * 1e4,
        color="k",
        linestyle="--"
    )

    plt.xlabel("x (μm)")
    plt.ylabel("Energy (eV)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()