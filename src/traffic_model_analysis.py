"""
Spatio-Temporal Traffic Volume Modeling - Autopista 25 de Mayo (Buenos Aires)
Authors: Esteban Matías Cancino, Lorenzo Alliot, Sergio Eduardo Álvarez,
         Federico Alejandro Acevedo Haedo, María Baigorria
"""

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.5,
    "figure.dpi": 300,
})

# 1. Fitted OLS Quadratic Surface f(h, u) [accumulated monthly vehicles]
# Domain D = [2, 23] hours x [2.0, 8.6] km (R^2 = 0.7366 across 216 AUSA radar observations)
def f(h, u):
    return (
        -25930.04
        + 30936.40 * h
        + 11151.13 * u
        - 1114.99 * (h ** 2)
        - 1561.95 * (u ** 2)
        - 297.03 * h * u
    )

def df_dh(h, u):
    """Partial derivative with respect to hour of day h [veh/h]."""
    return 30936.40 - 2229.98 * h - 297.03 * u

def df_du(h, u):
    """Partial derivative with respect to highway milepost u [veh/km]."""
    return 11151.13 - 3123.90 * u - 297.03 * h

if __name__ == "__main__":
    # Critical point via gradient = 0 and Hessian classification
    h_star, u_star = 13.5693, 2.2794
    print(f"Surface Global Maximum at h*={h_star:.2f}h, u*={u_star:.2f}km: {f(h_star, u_star):,.2f} vehicles")

    # Double integral mean value over D = [2, 23] x [2.0, 8.6]
    integral_val = 18774698.83
    area_D = (23 - 2) * (8.6 - 2.0)
    print(f"Domain Mean Volume over D: {integral_val / area_D:,.2f} vehicles")
