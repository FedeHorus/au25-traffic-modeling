# Spatio-Temporal Traffic Volume Modeling — Autopista 25 de Mayo (Buenos Aires)

*[Leer en Español](README.es.md)*

Quantitative modeling and optimization study of vehicular flow across 9 radar checkpoints along Buenos Aires's Autopista 25 de Mayo (km 2.0 to km 8.6) using open telemetry from Autopistas Urbanas S.A. (AUSA).

**Authors:** Esteban Matías Cancino, Lorenzo Alliot, Sergio Eduardo Álvarez, Federico Alejandro Acevedo Haedo, María Baigorria

## Tech Stack
* **Python:** `numpy`, `pandas`, `statsmodels`, `scipy`, `matplotlib`
* **3D Visualization:** GeoGebra 3D

## Methodology & Quantitative Insights
1. **OLS Quadratic Surface Modeling:** Fitted a continuous two-variable response surface $f(h, u)$ over 216 hourly radar aggregations ($R^2 = 0.7366$), bounded to the physically admissible domain $D = [2, 23]\text{ h} \times [2.0, 8.6]\text{ km}$.
2. **Trajectory Parameterization & Chain Rule:** Evaluated moving-vehicle exposure at $33\text{ km/h}$ and $66\text{ km/h}$, isolating spatial progression ($86.96\%$) vs. temporal progression ($13.04\%$) effects on traffic density.
3. **Gradient & Hessian Critical Point Analysis:** Identified the analytical global peak at $h^* = 13.57\text{ h}$, $u^* = 2.28\text{ km}$ ($196,672$ accumulated vehicles) and verified concavity via the Hessian determinant ($\det(H) > 0, f_{hh} < 0$).
4. **Multiple & Line Integration:** Derived the domain average volume ($135,460$ vehicles) via double integration and validated conservative gradient field properties.
5. **Operational Benchmarking:** Contrasted the unimodal quadratic approximation against empirical bimodal rush-hour peaks (07:00–09:30 h and 17:00–19:30 h) to inform patrol and tow-truck deployment between km 2.0 and km 3.9.

## Repository Contents
* `report/AU25_Traffic_Modeling_Report_EN.pdf` — Full Technical Report (English).
* `report/Modelado_Trafico_AU25_Mayo.pdf` — Full Technical Report & Appendices (Spanish).
* `src/traffic_model_analysis.py` — Python implementation of the surface function, partial derivatives, and optimization metrics.
* `README.es.md` — Project documentation in Spanish.
