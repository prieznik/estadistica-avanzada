# =====================================================================
#  PRIMER PARCIAL 24/09 - RESOLUCIÓN (verificada el 26/11)
# =====================================================================
#  RESPUESTAS
#  1 a) α y β: "0,95 de modificar cuando se obtiene 5,8" → mundo H1,
#       rechazar → 1 - β = 0,95 → β = 0,05. "99% de no modificar cuando no
#       hay efecto" → mundo H0, no rechazar → 1 - α = 0,99 → α = 0,01.
#       H0: μ ≤ 4,2  H1: μ > 4,2 (Z, σ conocido). n = 40.
#       CR: x̄ > 5,1306 → se rechaza H0. RD: se modifica el sistema.
#  1 b) 4,98 > 4,2 → mundo H1; no modificar = no rechazar → β = 0,6467.
#  1 c) éxito = pieza mala, r = 40 - 10 = 30 → entre 53,88% y 90,02%.
#  2 a) Dos ensayos, α = 0,01 cada uno. Media (t, ν = 19): x̄ = 4,8210,
#       x̄c = 4,8237 → no se rechaza. Desvío (χ², cola izquierda):
#       S² = 0,1551, S²c = 0,1215 → no se rechaza. No son concluyentes:
#       no se faena.
#  2 b) σ = 0,30 < 0,55 → mundo H1 (lote bueno); no detectar → β = 0,1401.
#  2 c) μ entre 4,5690 y 5,0730 kg · σ entre 0,2764 y 0,6563 kg (99%).
#  2 d) e = 0,2520 → e' = 0,2142 → n = 27 → 7 conejos más.
# =====================================================================

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from formulas import *

# --- 1 a) ---
n = n_ensayo_media(4.2, 5.8, 2.53, 0.01, 0.05, "derecha")
ensayo_media(4.2, 0.01, n, None, 2.53, "derecha", sigma_conocido=True)   # x = None: sin muestra todavía

# --- 1 b) ---
beta_media(4.2, 4.98, 0.01, n, 2.53, "derecha")

# --- 1 c) ---
intervalo_proporcion(n - 10, n, 0.99, "bilateral")

# --- 2 a) ---
conejos = [5.01, 5.11, 5.08, 4.41, 4.37, 4.31, 5.05, 4.35, 4.25, 5.15,
           5.02, 5.09, 5.08, 5.15, 4.23, 5.18, 5.14, 5.17, 4.21, 5.06]
n2, x, s = resumen_lista(conejos, "Conejos")
ensayo_media(4.6, 0.01, n2, x, s, "derecha")
ensayo_varianza(0.55, 0.01, n2, s, "izquierda")

# --- 2 b) ---
beta_varianza(0.55, 0.30, 0.01, n2, "izquierda")

# --- 2 c) ---
intervalo_media(n2, x, s, 0.99)
intervalo_varianza(n2, s, 0.99)

# --- 2 d) ---
n_para_error_media(n2, s, 0.99, reduccion=0.15)
