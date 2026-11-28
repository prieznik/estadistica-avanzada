# =====================================================================
#  FINAL ANTICIPADO 14/09/2026 - TEMA 1 (Dopazo) - CONSIGNA
#  Resolvelo con plantilla_recuperatorio.txt y compará con final_1409_resolucion.py
# =====================================================================
#  En cada problema: a) justificar las hipótesis; b) explicar las distribuciones.
#
#  1) Un fabricante de hilos de alambre para cuerda de tensión dinámica desea
#     controlar la resistencia promedio a la tracción, que se desea lo más alta
#     posible. Si la resistencia promedio es de 4,8 Tn (baja) se debe detener el
#     proceso con probabilidad 0,99; si es de 5,6 Tn (alta y deseable) no se
#     debe detener con probabilidad 0,95. Desvío estándar conocido: 0,75 Tn.
#     a) Hipótesis nula, condición de rechazo y regla de decisión.
#     b) ¿Probabilidad de no detener el proceso cuando la resistencia promedio
#        es de 5,15 Tn?
#
#  2) Compra de barras de hierro: se tiene que asegurar que la resistencia
#     promedio supere las 68 Dynas y el desvío sea inferior a 2 Dynas; si no,
#     se rechaza la partida. Muestra de 20 barras (Dynas):
#       70,5 71,5 71,0 74,5 74,0 73,5 70,5 73,5 72,5 71,5
#       70,5 71,0 71,0 71,5 72,5 72,0 71,5 72,0 72,5 70,5
#     a) ¿Los datos son concluyentes para aceptar la partida? Riesgo del 1%.
#     b) ¿Probabilidad de detectar que el desvío estándar es de 1,2 Dynas?
#     c) ¿Cuántas barras más para que la probabilidad anterior valga 0,99?
#     d) Estimar con 95% de seguridad la resistencia promedio y el desvío.
# =====================================================================

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from formulas import *

barras = [70.5, 71.5, 71.0, 74.5, 74.0, 73.5, 70.5, 73.5, 72.5, 71.5,
          70.5, 71.0, 71.0, 71.5, 72.5, 72.0, 71.5, 72.0, 72.5, 70.5]

# 1 a)

# 1 b)

# 2 a)

# 2 b)

# 2 c)

# 2 d)
