within BatteryLib.Examples;
model BackupLoad
  BatteryLib.Components.BatterySimple b(capacity_kWh=10, P_max_charge=5000, P_max_discharge=5000, eta_charge=0.95, eta_discharge=0.95, SOC_min=0.1, SOC_max=0.9, SOC0=0.5);
  Real load = 1000;
  Boolean outage = time < 100000;
  Real backup_duration = 14400;
  Real soc_end = 0.1;
equation
  b.P_set = if outage then load else 0;
end BackupLoad;