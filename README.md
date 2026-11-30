# Modelica Battery (PVBatteryGrid)

Modelica battery library with FMU export and SAM cross-check.

## About

A small, reusable Modelica battery library plus a Python workflow that (1) simulates it, (2) runs the same case in NREL SAM through PySAM, and (3) reports where the two differ and why. Built as a portfolio project mirroring "extend a Modelica battery model + Python/PySAM finance workflow and verify against SAM reference outputs".

## Architecture

```mermaid
flowchart LR
    A[profiles.py<br/>seeded 8760h load/PV/price] --> B[Modelica BatteryLib]
    B --> C[build_fmu.mos]
    C --> D[FMU]
    D --> E[run_fmu.py\nfmpy]
    E --> F[compare.py]
    B --> G[OpenModelica sim]
    G --> F
    H[PySAM BatteryStateful] --> F
    I[PySAM Cashloan + Utilityrate5] --> F
    F --> J[results/\nCSV + plots]
```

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

## Battery model

```mermaid
flowchart LR
    Pset[P_set (W)] --> Lim[Power limit]
    Lim --> Eff[Efficiency]
    Eff --> Int[Integrate energy]
    Int --> SOC[SoC]
    SOC --> Window[SoC window clamp]
    Window --> Pout[P_batt (W)]
    SOC --> Eout[E_charged / E_discharged]
```

Energy balance: `dE/dt = P_set * eta` (charge) or `P_set / eta` (discharge), with `SoC = E / capacity`. SoC clamped to `[SOC_min, SOC_max]`; power clamped to max charge/discharge.

## Limitations

- SAM uses simplified cell model; Modelica model uses energy-balance battery.
- Hourly (1 h) resolution only; no sub-hourly dynamics.
- No thermal model; losses approximated or disabled.
- Single-node, no grid constraints; no degradation aging beyond SAM defaults.
- FMU exports example system only.
