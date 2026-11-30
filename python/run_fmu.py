import os
import numpy as np
from fmpy import simulate_fmu


def run_fmu(fmu_path):
    res = simulate_fmu(fmu_path, stop_time=3600.0, step_size=3600.0)
    return res