within BatteryLib.Tests;
model TestBatterySimple
  BatteryLib.Components.BatterySimple b(capacity_kWh=10, P_max_charge=5000, P_max_discharge=5000, eta_charge=0.95, eta_discharge=0.95, SOC_min=0.1, SOC_max=0.9, SOC0=0.5);
  Real E0;
initial equation
  b.P_set = -5000;
equation
  b.P_set = if time < 3600 then -5000 else 5000;
  assert(b.SOC >= 0.1 - 1e-6 and b.SOC <= 0.9 + 1e-6, "SOC window");
end TestBatterySimple;