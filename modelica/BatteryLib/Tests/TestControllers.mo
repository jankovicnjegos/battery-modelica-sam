within BatteryLib.Tests;
model TestControllers
  BatteryLib.Controllers.SelfConsumption sc(P_pv=6000, P_load=4000, P_batt_avail=5000);
  BatteryLib.Controllers.PriceDispatch pd(price=0.05, price_low=0.1, price_high=0.2, P_batt_avail=5000);
equation
  assert(sc.P_set == -2000, "sc");
  assert(pd.P_set == -5000, "pd");
end TestControllers;