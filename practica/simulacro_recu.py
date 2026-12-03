import _ruta
from formulas import *

'''
# 1 
# a 
mu0= 2
mu1= 3.2
sigma= 0.65
alfa= 0.05
beta= 0.10
cola= "izquierda"
n = n_ensayo_media(mu0, mu1, sigma, alfa, beta, cola)

ensayo_media(mu0, alfa, n, None, sigma, cola, sigma_conocido=True)

# 1 
lista= [60.0, 61.5, 61.0, 64.0, 63.0, 63.5, 60.5, 63.5, 62.5, 61.5, 60.5, 60.5, 61.5, 61.5, 62.5, 62.0, 61.5, 62.0, 62.0, 59.5]
n, x, s = resumen_lista(lista, "Barras")

# a
mu0= 59
alfa= 0.01
ensayo_media(mu0, alfa, n, x, s, "derecha", sigma_conocido=False)
sigma0= 1.35
ensayo_varianza(sigma0, alfa, n, s, "izquierda")

# b 
intervalo_media(n, x, s, 0.95, "bilateral", sigma_conocido=False)
intervalo_varianza(n, s, 0.95, "bilateral")

# c
n_relacion_desvio(n, 0.95, reduccion=0.25)
'''
# 2 
mu0= 5.5
mu1= mu0 - (mu0 * 0.2)
sigma= 1.55

n = n_ensayo_media(mu0, mu1, sigma, 0.05, 0.01, "izquierda")
ensayo_media(mu0, 0.05, n, None, sigma, "izquierda", sigma_conocido=True)
