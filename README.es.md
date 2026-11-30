# Modelado Espacio-Temporal del Volumen Vehicular — Autopista 25 de Mayo (C.A.B.A.)

*[Read in English](README.md)*

Estudio cuantitativo y de optimización multivariable sobre el flujo vehicular registrado en 9 radares de la Autopista 25 de Mayo (km 2,0 a km 8,6) utilizando datos abiertos de Autopistas Urbanas S.A. (AUSA).

**Autores:** Esteban Matías Cancino, Lorenzo Alliot, Sergio Eduardo Álvarez, Federico Alejandro Acevedo Haedo, María Baigorria

## Stack Tecnológico
* **Python:** `numpy`, `pandas`, `statsmodels`, `scipy`, `matplotlib`
* **Visualización 3D:** GeoGebra 3D

## Metodología y Resultados Clave
1. **Ajuste de Superficie Cuadrática (MCO):** Estimación de una superficie continua $f(h, u)$ sobre 216 observaciones horarias agregadas ($R^2 = 0,7366$), acotada al dominio físicamente admisible $D = [2, 23]\text{ h} \times [2,0; 8,6]\text{ km}$.
2. **Parametrización de Trayectorias y Regla de la Cadena:** Evaluación de recorridos móviles a $33\text{ km/h}$ y $66\text{ km/h}$, descomponiendo la variación total en el aporte espacial ($86,96\%$) frente al avance temporal ($13,04\%$).
3. **Gradiente y Matriz Hessiana:** Localización del máximo global analítico en $h^* = 13,57\text{ h}$, $u^* = 2,28\text{ km}$ ($196.672$ vehículos acumulados) y clasificación mediante el determinante Hessiano ($\det(H) > 0, f_{hh} < 0$).
4. **Integrales Múltiples y de Línea:** Cálculo del volumen medio sobre el dominio ($135.460$ vehículos) mediante integral doble y verificación de campo gradiente conservativo.
5. **Contraste Operativo:** Comparación entre el ajuste parabólico unimodal y los picos bimodales reales de hora pico (07:00–09:30 h y 17:00–19:30 h) para orientar la asignación de recursos viales entre los km 2,0 y 3,9.

## Contenido del Repositorio
* `report/Modelado_Trafico_AU25_Mayo.pdf` — Informe Técnico Completo y Anexos (Español).
* `report/AU25_Traffic_Modeling_Report_EN.pdf` — Informe Técnico Completo (Inglés).
* `src/traffic_model_analysis.py` — Implementación en Python de la superficie ajustada y sus derivadas parciales.
* `README.md` — Documentación del proyecto en inglés.
