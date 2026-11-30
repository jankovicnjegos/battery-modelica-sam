# Modelica Battery (PVBatteryGrid)

Modelica battery library with FMU export and SAM cross-check.

## Reproduce (3 commands)

```bash
pip install -r requirements.txt
omc scripts/run_checks.mos
omc scripts/build_fmu.mos && python -m pytest
```

Optional: `python python/compare.py` writes `results/soc.png`.

## Results summary

- OpenModelica checks (`scripts/run_checks.mos`) pass: BatterySimple, controllers, examples.
- FMU builds and simulates (`PVBatteryGrid.fmu`); FMU smoke test passes.
- SAM reference: finite SOC trajectory; non-negative charge/discharge energy; nonzero NPV.
- See `tests/` for assertions.

## Limitations

- SAM uses simplified cell model; Modelica model uses energy-balance battery.
- Hourly (1 h) resolution only; no sub-hourly dynamics.
- No thermal model; losses approximated or disabled.
- Single-node, no grid constraints; no degradation aging beyond SAM defaults.
- FMU exports example system only.
