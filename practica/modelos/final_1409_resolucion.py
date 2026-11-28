# =====================================================================
#  FINAL ANTICIPADO 14/09/2026 - TEMA 1 - RESOLUCIÓN (verificada 28/11)
# =====================================================================
#  1 a) Acción: detener. Control: H0 = el proceso anda bien.
#       H0: μ ≥ 5,6   H1: μ < 5,6 (cola izquierda). Z (σ conocido).
#       "no detener con 5,6 con prob. 0,95" → mundo H0, no rechazar → 1 - α = 0,95 → α = 0,05
#       "detener con 4,8 con prob. 0,99"   → mundo H1, rechazar    → 1 - β = 0,99 → β = 0,01
#       n = 14 · CR: x̄ < 5,2703 → se rechaza H0
#       RD: si x̄ < 5,2703 se detiene el proceso; si no, se sigue produciendo.
#  1 b) 5,15 < 5,6 → mundo H1; no detener = no rechazar → β = 0,2742
#  2 a) Dos ensayos, α = 0,01. Media (t, ν = 19): x̄ = 71,90 > x̄c = 68,6930 → se rechaza.
#       Desvío (χ², izquierda): S² = 1,4895 < S²c = 1,6069 → se rechaza.
#       Los dos → los datos son concluyentes: se acepta (se compra) la partida.
#  2 b) 1,2 < 2 → mundo H1; detectar = rechazar → 1 - β = 0,6743
#  2 c) 1 - β = 0,99 → β = 0,01 · García: ν = 43 → n = 44 → 24 barras más
#  2 d) μ entre 71,3288 y 72,4712 Dynas · σ entre 0,9281 y 1,7825 Dynas
# =====================================================================

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from formulas import *

# 1 a)
n1 = n_ensayo_media(5.6, 4.8, 0.75, 0.05, 0.01, "izquierda")
ensayo_media(5.6, 0.05, n1, None, 0.75, "izquierda", sigma_conocido=True)
# 1 b)
beta_media(5.6, 5.15, 0.05, n1, 0.75, "izquierda")

# 2 a)
barras = [70.5, 71.5, 71.0, 74.5, 74.0, 73.5, 70.5, 73.5, 72.5, 71.5,
          70.5, 71.0, 71.0, 71.5, 72.5, 72.0, 71.5, 72.0, 72.5, 70.5]
n, x, s = resumen_lista(barras, "Barras")
ensayo_media(68, 0.01, n, x, s, "derecha")
ensayo_varianza(2, 0.01, n, s, "izquierda")
# 2 b)
beta_varianza(2, 1.2, 0.01, n, "izquierda")
# 2 c)
n_ensayo_varianza(2, 1.2, 0.01, 0.01, "izquierda", n_actual=n)
# 2 d)
intervalo_media(n, x, s, 0.95)
intervalo_varianza(n, s, 0.95)
