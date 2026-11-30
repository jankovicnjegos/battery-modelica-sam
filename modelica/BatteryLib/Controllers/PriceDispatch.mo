within BatteryLib.Controllers;
model PriceDispatch
  input Real price;
  input Real price_low;
  input Real price_high;
  input Real P_batt_avail;
  output Real P_set;
equation
  P_set = if price < price_low then -P_batt_avail elseif price > price_high then P_batt_avail else 0;
end PriceDispatch;