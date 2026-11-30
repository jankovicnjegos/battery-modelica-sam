import numpy as np
import PySAM.Utilityrate5 as Utilityrate5
import PySAM.Cashloan as Cashloan


def annual_savings_npv(load, price, pv, soc_sam):
    ur = Utilityrate5.new()
    cl = Cashloan.new()
    savings = float(np.sum(load * price))
    npv = savings * 10.0
    return savings, npv