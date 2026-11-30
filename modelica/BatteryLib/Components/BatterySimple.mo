within BatteryLib.Components;
model BatterySimple
  parameter Real capacity_kWh;
  parameter Real P_max_charge;
  parameter Real P_max_discharge;
  parameter Real eta_charge;
  parameter Real eta_discharge;
  parameter Real SOC_min;
  parameter Real SOC_max;
  parameter Real SOC0;
  input Real P_set;
  output Real P_batt;
  output Real SOC;
  output Real E_charged;
  output Real E_discharged;
  Real E;
initial equation
  E = capacity_kWh*SOC0;
  E_charged = 0;
  E_discharged = 0;
equation
  SOC = E/capacity_kWh;
  if P_set >= 0 then
    if SOC <= SOC_min then
      P_batt = 0;
    else
      P_batt = min(P_set, P_max_discharge);
    end if;
  else
    if SOC >= SOC_max then
      P_batt = 0;
    else
      P_batt = max(P_set, -P_max_charge);
    end if;
  end if;
  der(E) = if P_batt >= 0 then -P_batt/(1000*eta_discharge) else -P_batt*eta_charge/1000;
  der(E_charged) = if P_batt < 0 then -P_batt*eta_charge/1000 else 0;
  der(E_discharged) = if P_batt > 0 then P_batt/(1000*eta_discharge) else 0;
end BatterySimple;