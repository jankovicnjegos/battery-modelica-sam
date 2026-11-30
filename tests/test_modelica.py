import os, subprocess
OMC = os.environ.get("OMC", r"C:\Program Files\OpenModelica1.27.1-64bit\bin\omc.exe")
def test_run_checks():
    r = subprocess.run([OMC, "scripts/run_checks.mos"], cwd=".", capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr