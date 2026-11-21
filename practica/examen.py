import _ruta
from formulas import *

tablaA= [(100,150,7), (150,200,41), (200,250,55), (250,300,16), (300,350,9)]
tablaB= [(100,150,5), (150,200,48), (200,250,40), (250,300,8), (300,350,7)]

nA, xA, sA= resumen_tabla(tablaA, "Procedimiento A")
nB, xB, sB= resumen_tabla(tablaB, "Procedimiento B")

metodo = metodo_para_medias(nA, xA, sA, nB, xB, sB, nombres=("Procedimiento A", "Procedimiento B"))
ensayo_medias(metodo, 0, 0.05, nA, xA, sA, nB, xB, sB, "bilateral", nombres=("PA", "PB"))

intervalo_diferencia(metodo, 0.90, nA, xA, sA, nB, xB, sB, "minimo", nombres=("PA", "PB"))

bondad_ajuste(tablaB, "gamma", 0.05)

'''
# 2
ensayo_proporcion(0.07, 95, 8, 0.10, "derecha")

intervalo_proporcion(95-8, 95, 0.95, "bilateral")

#3
x= [2.5, 5.03, 7.6, 11.6, 13, 19.6, 16.2, 13, 14, 15, 14.5]
y= [10.8, 6.95, 4.1, 1.55, 0.98, 0.14, 0.6, 1.4, 1.58, 1.01, 1.1]

regresion_simple(x, y, 0.05, nombres=("Presencia de particulas", "Espesor del recubrimiento"))
'''
