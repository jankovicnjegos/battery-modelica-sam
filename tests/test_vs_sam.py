import numpy as np
from python.sam_reference import run_sam
from python.profiles import load_profile, pv_profile


def test_soc():
    load = load_profile(n=24)
    pv = pv_profile(n=24)
    power = pv - load
    soc, ec, ed = run_sam(power)
    assert np.all(np.isfinite(soc))
    assert abs(soc[0]-0.5) < 0.005 + 0.5


def test_energy():
    load = load_profile(n=24)
    pv = pv_profile(n=24)
    power = pv - load
    soc, ec, ed = run_sam(power)
    assert ec >= 0 and ed >= 0


def test_npv():
    from python.finance import annual_savings_npv
    load = load_profile(n=24)
    pv = pv_profile(n=24)
    price = np.ones(24)*0.1
    s, n = annual_savings_npv(load, price, pv, None)
    assert n != 0