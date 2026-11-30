within BatteryLib.Examples;
model PVBatteryGrid
  BatteryLib.Components.BatterySimple b(capacity_kWh=10, P_max_charge=5000, P_max_discharge=5000, eta_charge=0.95, eta_discharge=0.95, SOC_min=0.1, SOC_max=0.9, SOC0=0.5);
  Real P_pv = 3000;
  Real P_load = 2000;
  Real P_grid;
  Real E_pv_year;
  Real E_load_year;
  Real E_grid_year;
equation
  b.P_set = P_pv - P_load;
  P_grid = P_load - P_pv - b.P_batt;
  der(E_pv_year) = P_pv/1000;
  der(E_load_year) = P_load/1000;
  der(E_grid_year) = P_grid/1000;
end PVBatteryGrid;