# prática recu

import _ruta
from formulas import *

# 1
'''
mu0= 12
mu1= 13.5
sigma= 3
alfa= 0.05
beta= 0.10
cola= "derecha"

n= n_ensayo_media(mu0, mu1, sigma, alfa, beta, cola)

ensayo_media(mu0, alfa, n, mu0, sigma, cola, sigma_conocido=True)

beta_media(mu0, 13, alfa, n, sigma, cola)

intervalo_proporcion(7, 35, 0.95, "maximo")


# 2
lista= [128, 119, 131, 124, 117, 135, 122, 126, 130, 118, 127, 121, 133, 125, 120]
n, x, s = resumen_lista(lista, "Limones")

mu0= 120
sigma0= 10
alfa= 0.05
ensayo_media(mu0, alfa, n, x, s, "derecha", sigma_conocido= False)
ensayo_varianza(sigma0, alfa, n, s, "izquierda")

beta_varianza(sigma0, 6, alfa, n, "izquierda")

# c
intervalo_media(n, x, s, 0.95, "bilateral", sigma_conocido=False)
intervalo_varianza(n, s, 0.95, "bilateral")

# d 
n_para_error_media(n, s, 0.95, reduccion=0.20)


# modelo parcial 1 

# 1
mu0= 5.6
sigma= 0.75
alfa= 0.05
beta= 0.01
mu1= 4.8

# a
n = n_ensayo_media(mu0, mu1, sigma, alfa, beta, "izquierda")
ensayo_media(mu0, alfa, n, None, sigma, "izquierda", sigma_conocido=True)

# b
mu1= 5.15
beta_media(mu0, mu1, alfa, n, sigma, "izquierda")
'''
# 2
lista= [70.5, 71.5, 71.0, 74.5, 74.0, 73.5, 70.5, 73.5, 72.5, 71.5, 70.5, 71.0, 71.0, 71.5, 72.5, 72.0, 71.5, 72.0, 72.5, 70.5]

n, x, s = resumen_lista(lista, "Barras")

# a
mu0= 68
alfa= 0.01
ensayo_media(mu0, alfa, n, x, s, "derecha", sigma_conocido=False)
sigma0= 2
ensayo_varianza(sigma0, alfa, n, s, "derecha")

# b, la cola sale del ensayo de varianza
beta_varianza(sigma0, 1.2, alfa, n, "izquierda")

# c 
n_ensayo_varianza(2, 1.2, 0.01, 0.01, "izquierda", n_actual=n)

# d
intervalo_media(n, x, s, 0.95, "bilateral", sigma_conocido=False)
intervalo_varianza(n, s, 0.95, "bilateral")
