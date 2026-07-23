import os
import ctypes
import sys

import numpy as np
import matplotlib.pyplot as plt
import devsim
import devsim.python_packages
from devsim.python_packages.simple_physics import *
from devsim import *

print(devsim.__version__)
sys.path.append("Ge_bulk_devsim")

from params import *

dev = DEVICE

print_parameters(dev)

set_parameters(dev)


