import os, subprocess
import numpy as np
OMC = os.environ.get("OMC", r"C:\Program Files\OpenModelica1.27.1-64bit\bin\omc.exe")


def test_fmu():
    r = subprocess.run([OMC, "scripts/build_fmu.mos"], cwd=".", capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    fmu = "PVBatteryGrid.fmu"
    assert os.path.exists(fmu)
    from python.run_fmu import run_fmu
    res = run_fmu(fmu)
    assert np.all(np.isfinite(res["time"]))