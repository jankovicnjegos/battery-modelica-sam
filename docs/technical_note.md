# Technical Note: Modelica Battery Library

## Method

A Modelica library (`BatteryLib`) implements a simplified battery energy model, controllers, and example systems. Models are checked with OpenModelica (`scripts/run_checks.mos`) and exported as an FMU (`scripts/build_fmu.mos`). A Python workflow runs the FMU and compares against NREL SAM (`PySAM.BatteryStateful`) on synthetic load/PV profiles.

## Model equations

BatterySimple (energy balance):

- `E(t+dt) = E(t) + (P_charge - P_discharge - P_loss) * dt`
- `SOC = E / E_nom`
- Charge/discharge limited by `P_max` and SOC bounds `[SOC_min, SOC_max]`.
- Round-trip efficiency applied on charge and discharge.

Controllers:

- SelfConsumption: charge when PV surplus, discharge when load deficit.
- PriceDispatch: charge when price low, discharge when price high.

## Assumptions

- Hourly time step (dt = 1 h), constant parameters.
- No thermal effects; losses disabled or approximated.
- Ideal power electronics; no grid export limits.
- Synthetic profiles (seeded RNG), not measured data.

## Verification results

- `omc scripts/run_checks.mos`: pass (all models).
- FMU build + smoke test: pass (`PVBatteryGrid.fmu` simulates, finite time).
- SAM reference tests: finite SOC; non-negative charge/discharge energy; nonzero NPV.
- Plot: `results/soc.png` from `python/compare.py`.

## Remaining differences vs SAM

- SAM models cell-level voltage/capacity and temperature; Modelica uses energy balance. Causes SOC trajectory differences under high C-rates.
- SAM applies charge/discharge loss factors and idle loss; Modelica may disable them.
- Different control logic: SAM control_mode=1 (input power) vs Modelica controllers.

## Limitations

- No degradation/aging beyond SAM defaults; no thermal model.
- Single battery, no multi-node or grid constraints.
- FMU exports example system only; not parameterized for arbitrary configs.

## Next steps

- Add thermal model and degradation.
- Parameterize FMU inputs/outputs for arbitrary profiles.
- Automate SAM-vs-Modelica SOC comparison with tolerance.
- Add sub-hourly resolution and grid export constraints.
