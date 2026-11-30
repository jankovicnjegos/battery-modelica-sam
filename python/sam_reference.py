import numpy as np
import PySAM.BatteryStateful as BatteryStateful


def run_sam(power_cmds, nominal_energy=10.0, initial_soc=0.5):
    m = BatteryStateful.new("BatteryStateful")
    m.ParamsPack.nominal_energy = nominal_energy
    m.ParamsPack.nominal_voltage = 48.0
    m.ParamsPack.loss_choice = 0
    m.ParamsPack.monthly_idle_loss = (0,) * 12
    m.ParamsPack.monthly_charge_loss = (0,) * 12
    m.ParamsPack.monthly_discharge_loss = (0,) * 12
    m.ParamsPack.mass = 1.0
    m.ParamsPack.Cp = 0.0
    m.ParamsPack.surface_area = 0.0
    m.ParamsPack.h = 0.0
    m.ParamsPack.T_room_init = 25.0
    m.ParamsPack.cap_vs_temp = ((0, 100), (50, 95))
    m.ParamsCell.initial_SOC = initial_soc * 100.0
    m.ParamsCell.life_model = 0
    m.ParamsCell.calendar_choice = 0
    m.ParamsCell.chem = 1
    m.ParamsCell.minimum_SOC = 0.0
    m.ParamsCell.maximum_SOC = 100.0
    m.ParamsCell.Vnom_default = 48.0
    m.ParamsCell.Vfull = 48.0
    m.ParamsCell.Vnom = 48.0
    m.ParamsCell.Vexp = 48.0
    m.ParamsCell.Vcut = 40.0
    m.ParamsCell.C_rate = 1.0
    m.ParamsCell.Qfull = 100.0
    m.ParamsCell.Qnom = 80.0
    m.ParamsCell.Qexp = 90.0
    m.ParamsCell.resistance = 0.05
    m.ParamsCell.cycling_matrix = ((0, 100, 100), (50, 500, 95), (100, 1000, 80))
    m.Controls.dt_hr = 1.0
    m.Controls.control_mode = 1.0
    m.Controls.input_power = 0.0
    m.setup()
    socs = []
    e_ch = 0.0
    e_dis = 0.0
    for p in power_cmds:
        m.Controls.input_power = float(p)
        m.execute(0)
        socs.append(m.StatePack.SOC / 100.0)
        if p > 0:
            e_ch += p
        else:
            e_dis += -p
    return np.array(socs), e_ch, e_dis