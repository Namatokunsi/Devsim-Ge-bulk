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
from parameters import set_bias

def ramp_region_parameter(
    dev,
    parameter_name,
    values,
    relative_error_first=1e-8,
    absolute_error_first=1e-10,
    relative_error_final=1e-10,
    absolute_error_final=1e-12,
    maximum_iterations=100,
    after_step=None,
):
    """
    Esegue una continuation su un parametro regionale.

    Esempi di parametri regionali:
        G0
        alpha
        tau_n
        tau_p
        Na
        Nd

    Nota:
        Per Na/Nd bisogna anche aggiornare equilibrio e BC, quindi usarla
        direttamente solo se sai cosa stai facendo.
    """

    device = dev["device"]
    region = dev["region"]

    history = []

    for value in values:
        print("")
        print("=" * 60)
        print(f"Solving with {parameter_name} = {value:.6e}")
        print("=" * 60)

        set_parameter(
            device=device,
            region=region,
            name=parameter_name,
            value=float(value)
        )

        solve(type = "dc",
            relative_error=relative_error_first,
            absolute_error=absolute_error_first,
            maximum_iterations=maximum_iterations,
        )

        solve(type = "dc",
            relative_error=relative_error_first,
            absolute_error=absolute_error_first,
            maximum_iterations=maximum_iterations,
        )

        if after_step is not None:
            result = after_step(value)
            history.append(result)

    return history
    
def ramp_bias(
    dev,
    eq,
    Vapp_values,
    relative_error_first=1e-8,
    absolute_error_first=1e-10,
    relative_error_final=1e-10,
    absolute_error_final=1e-12,
    maximum_iterations=100,
    after_step=None,
):
    """
    Continuation sul bias applicato.

    Parameters
    ----------
    dev : dict
        Dizionario dispositivo.

    eq : dict
        Dizionario dell'equilibrio.

    Vapp_values : iterable
        Sequenza dei bias da applicare.

    after_step : callable, optional
        Funzione chiamata dopo ogni solve:
            result = after_step(Vapp)
        Il risultato viene salvato in history.
    """

    history = []

    for Vapp in Vapp_values:

        print("")
        print("=" * 60)
        print(f"Solving with Vapp = {Vapp:.6e} V")
        print("=" * 60)

        set_bias(
            dev=dev,
            eq=eq,
            Vapp=Vapp
        )

        # solve
        solve(
            type="dc",
            relative_error=relative_error_first,
            absolute_error=absolute_error_first,
            maximum_iterations=maximum_iterations,
        )

        # solve
        solve(
            type="dc",
            relative_error=relative_error_final,
            absolute_error=absolute_error_final,
            maximum_iterations=maximum_iterations,
        )


        if after_step is not None:
            result = after_step(Vapp)
            history.append(result)

    return history
