within BatteryLib.Controllers;
model SelfConsumption
  input Real P_pv;
  input Real P_load;
  input Real P_batt_avail;
  output Real P_set;
equation
  P_set = if P_pv >= P_load then -(P_pv - P_load) else min(P_load - P_pv, P_batt_avail);
end SelfConsumption;