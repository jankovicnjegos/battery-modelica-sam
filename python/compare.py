import os
import numpy as np
import matplotlib.pyplot as plt
from profiles import load_profile, pv_profile, price_profile
from sam_reference import run_sam


def main():
    load = load_profile()
    pv = pv_profile()
    price = price_profile()
    power = pv - load
    soc, ec, ed = run_sam(power)
    os.makedirs("results", exist_ok=True)
    plt.figure()
    plt.plot(soc)
    plt.savefig("results/soc.png")
    plt.figure()
    plt.plot(np.diff(soc))
    plt.savefig("results/diff.png")
    print("SAM charged", ec, "discharged", ed)
    print("mean soc", soc.mean())


if __name__ == "__main__":
    main()
EOF