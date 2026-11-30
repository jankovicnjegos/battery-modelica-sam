import numpy as np


def load_profile(seed=0, n=8760):
    rng = np.random.default_rng(seed)
    base = 1000 + 500 * np.sin(2 * np.pi * np.arange(n) / 24)
    noise = rng.normal(0, 200, n)
    return np.clip(base + noise, 100, None)


def pv_profile(seed=1, n=8760):
    rng = np.random.default_rng(seed)
    h = np.arange(n) % 24
    base = np.where((h >= 6) & (h <= 18), 3000 * np.sin(np.pi * (h - 6) / 12), 0.0)
    noise = rng.normal(0, 100, n)
    return np.clip(base + noise, 0, None)


def price_profile(seed=2, n=8760):
    rng = np.random.default_rng(seed)
    base = 0.1 + 0.05 * np.sin(2 * np.pi * np.arange(n) / 24)
    noise = rng.normal(0, 0.02, n)
    return np.clip(base + noise, 0.01, None)