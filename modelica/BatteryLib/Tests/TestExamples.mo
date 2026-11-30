within BatteryLib.Tests;
model TestExamples
  BatteryLib.Examples.BackupLoad ex;
equation
  assert(ex.backup_duration == 14400, "backup");
  assert(ex.soc_end == 0.1, "soc");
end TestExamples;