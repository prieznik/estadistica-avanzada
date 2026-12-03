# =====================================================================
#  PROPORCIONES - Porcentajes (proceso de Bernoulli, modelo Binomial)
# =====================================================================
#
#  QUÉ RESPONDE
#    ¿Cumple un porcentaje máximo o mínimo? ¿Qué porcentaje hay en toda
#    la población? ¿Cuántas unidades hay que revisar?
#    Es el EJERCICIO 2 de casi todos los segundos parciales.
#
#  SEÑALES EN LA CONSIGNA
#    "porcentaje de fallas máximo del 7%", "de 95 unidades, 8 tienen
#    fallas", "fracción defectuosa", "estimar el porcentaje de unidades
#    en buenas condiciones", "¿cuántas unidades más...?"
#    También: "estimar el porcentaje de equipos por debajo de 14.000 hs"
#    sobre una tabla -> contás r con contar_debajo() de datos.py.
#
#  LA IDEA
#    Cada unidad es "éxito" o "no". En una muestra de n hay r éxitos.
#    r sigue una Binomial. El apunte calcula TODO EXACTO con la Binomial
#    (por eso en una resolución dice "por exacto"):
#      Gb(r / n ; p) = P(R ≥ r)   probabilidad acumulada DERECHA
#      Fb(r / n ; p) = P(R ≤ r)   probabilidad acumulada IZQUIERDA
#    Solo los tamaños de muestra para estimar se hacen con la
#    aproximación Normal (no hay fórmula exacta).
#
#  COSAS QUE TENÉS QUE SABER
#    - r y rc son CANTIDADES enteras (unidades), no porcentajes.
#    - Definí bien qué es "éxito": si preguntan por las BUENAS,
#      r = n - fallas.
#    - p va entre 0 y 1 (7% -> 0.07).
#    - Control de producción / recepción -> planteo OPTIMISTA
#      ("fallas máximo del 7%" -> H0: p ≤ 0,07, cola derecha).
#    - Inversión / mejora -> planteo PESIMISTA.
#    - "Reducir en un 30% la relación de los límites" -> R nuevo = R · 0,70
#      (así lo hace la guía, problema 15 del Tema III).
#
#  QUÉ DECIDÍS VOS / QUÉ CALCULA EL PROGRAMA
#    Vos: qué es éxito, p0, α, la cola (con hipotesis.py), la conclusión.
#    Programa: rc, α real, β, límites del intervalo y tamaños de muestra.
# =====================================================================

import math
from scipy.stats import binom, norm
from scipy.optimize import brentq
from formulas._formato import titulo, seccion, linea, flecha, fin


def _n(x, dec=4):
    return f"{x:.{dec}f}".replace(".", ",")


def _pct(x):
    return f"{x * 100:.2f}".replace(".", ",") + "%"


def _chequear_cola(cola, permitidas=("derecha", "izquierda")):
    if cola not in permitidas:
        raise ValueError(
            f'cola = "{cola}" no existe. Usá ' + " o ".join(f'"{c}"' for c in permitidas)
            + '. (Ojo: "maximo" y "minimo" son para el tipo de los intervalos, no para la cola.)')


def _chequear_tipo(tipo):
    if tipo not in ("bilateral", "maximo", "minimo"):
        raise ValueError(f'tipo = "{tipo}" no existe. Usá "bilateral", "maximo" o "minimo".')


# --- Las dos acumuladas del apunte ------------------------------------

# Gb(r/n ; p) = P(R ≥ r)   (acumulada derecha)
def Gb(r, n, p):
    return float(binom.sf(r - 1, n, p))


# Fb(r/n ; p) = P(R ≤ r)   (acumulada izquierda)
def Fb(r, n, p):
    return float(binom.cdf(r, n, p))


# --- Ensayo de hipótesis -----------------------------------------------

# CUÁNDO: "¿cumple la especificación?", "¿se puede asegurar que el
#         porcentaje supera / es menor que...?"
# PARA QUÉ: el valor crítico rc (cantidad de éxitos que marca la línea).
#   cola "derecha"   (H1: p > p0) -> el MENOR rc con Gb(rc/n ; p0) ≤ α
#                                    se rechaza si r ≥ rc
#   cola "izquierda" (H1: p < p0) -> el MAYOR rc con Fb(rc/n ; p0) ≤ α
#                                    se rechaza si r ≤ rc
# Devuelve None si con ese n no se puede rechazar nunca.
def valor_critico_proporcion(p0, n, alfa, cola):
    _chequear_cola(cola)
    if cola == "derecha":
        for rc in range(0, n + 2):
            if Gb(rc, n, p0) <= alfa:
                return rc
        return None
    rc_valido = None
    for rc in range(0, n + 1):
        if Fb(rc, n, p0) <= alfa:
            rc_valido = rc
        else:
            break
    return rc_valido


# CUÁNDO: ya tenés r (de la muestra) y rc.
# PARA QUÉ: True = se rechaza H0; False = no se rechaza.
def rechaza_h0_proporcion(r, rc, cola):
    if rc is None:
        return False
    return r >= rc if cola == "derecha" else r <= rc


# CUÁNDO: para chequear la decisión por otro camino ("a posteriori").
# PARA QUÉ: α* = probabilidad de obtener lo observado (o algo más extremo)
#   si H0 fuera cierta. Se rechaza si α* ≤ α.
def alfa_a_posteriori(r, n, p0, cola):
    return Gb(r, n, p0) if cola == "derecha" else Fb(r, n, p0)


# CUÁNDO: querés todo el ensayo de una, impreso para la hoja.
# PARA QUÉ: imprime el planteo, las fórmulas, rc, la regla de decisión
#   y la conclusión, listo para copiar en la hoja. Devuelve True/False.
def ensayo_proporcion(p0, n, r, alfa, cola):
    _chequear_cola(cola)
    rc = valor_critico_proporcion(p0, n, alfa, cola)
    a_post = alfa_a_posteriori(r, n, p0, cola)
    signo_h0, signo_h1 = ("≤", ">") if cola == "derecha" else ("≥", "<")
    titulo("Ensayo de una proporción (Binomial)")
    seccion("Hipótesis")
    linea(f"H0: p {signo_h0} {_n(p0)}")
    linea(f"H1: p {signo_h1} {_n(p0)}")
    linea(f"Cola {cola}   ·   α = {_n(alfa)}")
    seccion("Justificación")
    linea("Modelo Binomial (proceso de Bernoulli): cada unidad es éxito o no,")
    linea(f"con probabilidad constante. n = {n}, p0 = {_n(p0)}.")
    seccion("Muestra")
    linea(f"r = {r} éxitos en n = {n}   (p̂ = r/n = {r}/{n} = {_n(r / n)})")
    seccion("Valor crítico")
    if rc is None:
        linea("Con este n no existe un rc que cumpla el riesgo pedido.")
        seccion("Decisión")
        flecha("No se puede rechazar H0.")
        fin()
        return False
    if cola == "derecha":
        linea("rc = el MENOR valor tal que Gb(rc/n ; p0) ≤ α")
        linea(f"   → Gb({rc}/{n} ; {_n(p0)}) = {_n(Gb(rc, n, p0))} ≤ {_n(alfa)}")
        if rc - 1 >= 0:
            linea(f"     (con {rc - 1}: Gb({rc - 1}/{n} ; {_n(p0)}) = {_n(Gb(rc - 1, n, p0))} > {_n(alfa)})")
        linea(f"rc = {rc}")
        cr = f"Si r ≥ {rc}  →  se rechaza H0"
    else:
        linea("rc = el MAYOR valor tal que Fb(rc/n ; p0) ≤ α")
        linea(f"   → Fb({rc}/{n} ; {_n(p0)}) = {_n(Fb(rc, n, p0))} ≤ {_n(alfa)}")
        if rc + 1 <= n:
            linea(f"     (con {rc + 1}: Fb({rc + 1}/{n} ; {_n(p0)}) = {_n(Fb(rc + 1, n, p0))} > {_n(alfa)})")
        linea(f"rc = {rc}")
        cr = f"Si r ≤ {rc}  →  se rechaza H0"
    rechaza = rechaza_h0_proporcion(r, rc, cola)
    seccion("CR (condición de rechazo)")
    linea(cr)
    seccion("RD (regla de decisión)")
    linea(f"Si se rechaza H0  →  se puede afirmar H1 (p {signo_h1} {_n(p0)})")
    linea("[completá con la acción del problema: ej. se rechaza el lote]")
    seccion("Decisión")
    linea(f"r = {r}  {'entra en' if rechaza else 'no entra en'} la CR")
    flecha("SE RECHAZA H0 (se puede afirmar H1)" if rechaza
           else "NO se rechaza H0 (no hay pruebas suficientes para H1)")
    fn = "Gb" if cola == "derecha" else "Fb"
    seccion("Verificación a posteriori")
    linea(f"α* = {fn}({r}/{n} ; {_n(p0)}) = {_n(a_post)} "
          f"{'≤' if a_post <= alfa else '>'} α = {_n(alfa)}  →  misma decisión")
    fin()
    return rechaza


# CUÁNDO: "¿cuál es la probabilidad de NO detectar / no cambiar / no
#         rechazar si el porcentaje en realidad es p1?"
# PARA QUÉ: β (error tipo II). La potencia ("probabilidad de detectar",
#   "de cambiar", "de rechazar") es 1 - β.
#   cola "derecha":   β = Fb(rc - 1 / n ; p1)
#   cola "izquierda": β = Gb(rc + 1 / n ; p1)
def beta_proporcion(rc, n, p1, cola, mostrar=True):
    _chequear_cola(cola)
    if cola == "derecha":
        beta = Fb(rc - 1, n, p1)
        no_rechaza = f"r ≤ {rc - 1}"
        formula = f"β = Fb(rc-1 / n ; p*) = Fb({rc - 1}/{n} ; {_n(p1)})"
    else:
        beta = Gb(rc + 1, n, p1)
        no_rechaza = f"r ≥ {rc + 1}"
        formula = f"β = Gb(rc+1 / n ; p*) = Gb({rc + 1}/{n} ; {_n(p1)})"
    if mostrar:
        titulo(f"β y potencia (1 - β) si en realidad p* = {_n(p1)}")
        seccion("Qué es")
        linea(f"p* = el valor \"en realidad\" de la consigna (en la guía se llama p1) = {_n(p1)}")
        linea(f"β  = probabilidad de NO rechazar H0 ({no_rechaza}) cuando en realidad p = p*")
        seccion("Cálculo")
        linea(formula)
        linea(f"  = {_n(beta)}")
        linea(f"1 - β = {_n(1 - beta)}")
        seccion("Cuál responde la consigna")
        linea(f"Si pregunta por lo que pasa al RECHAZAR H0 (detectar, detener, cambiar, rechazar el lote):")
        flecha(f"1 - β = {_n(1 - beta)}  →  \"La probabilidad de [detectar/detener/cambiar] si en realidad")
        linea(f"  p = {_n(p1)} es {_n(1 - beta)}\"")
        linea(f"Si pregunta por lo que pasa al NO rechazar H0 (no detectar, aceptar, no cambiar):")
        flecha(f"β = {_n(beta)}  →  \"La probabilidad de [no detectar/aceptar] si en realidad")
        linea(f"  p = {_n(p1)} es {_n(beta)}\"")
        fin()
    return beta


# CUÁNDO: "determinar el tamaño de muestra y la condición de rechazo"
#         cuando te dan α Y β (o una probabilidad de detectar).
# PARA QUÉ: el menor n (y su rc) que cumple las dos condiciones. Exacto.
#   p1 = el valor "malo" (o "bueno") que querés detectar con prob. 1 - β
def n_ensayo_proporcion(p0, p1, alfa, beta, cola, n_max=20000):
    for n in range(1, n_max + 1):
        rc = valor_critico_proporcion(p0, n, alfa, cola)
        if rc is not None and beta_proporcion(rc, n, p1, cola, mostrar=False) <= beta:
            return n, rc
    return None


# --- Estimación (intervalos) -------------------------------------------

# CUÁNDO: "estimar el porcentaje de...", "con un N.C. del 95%",
#         "porcentaje máximo / mínimo".
# PARA QUÉ: límites exactos con la Binomial, como el apunte:
#   Gb(r/n ; A) = α/2   y   Fb(r/n ; B) = α/2
#   tipo = "bilateral" -> (A, B)
#          "maximo"    -> B  con Fb(r/n ; B) = α   (porcentaje máximo)
#          "minimo"    -> A  con Gb(r/n ; A) = α   (porcentaje mínimo)
def intervalo_proporcion(r, n, confianza, tipo="bilateral", mostrar=True):
    _chequear_tipo(tipo)
    alfa = 1 - confianza
    cola = alfa / 2 if tipo == "bilateral" else alfa

    def limite_A(prob):
        return 0.0 if r == 0 else brentq(lambda p: Gb(r, n, p) - prob, 1e-12, 1 - 1e-12)

    def limite_B(prob):
        return 1.0 if r == n else brentq(lambda p: Fb(r, n, p) - prob, 1e-12, 1 - 1e-12)

    if mostrar:
        titulo("Estimación de una proporción (Binomial exacta)")
        seccion("Datos")
        linea(f"r = {r}   ·   n = {n}   ·   p̂ = r/n = {_n(r / n)}")
        linea(f"Confianza = {_n(confianza, 2)}")
    if tipo == "bilateral":
        A, B = limite_A(cola), limite_B(cola)
        if mostrar:
            seccion("Límites  (A y B son los p que hacen cumplir cada ecuación; se buscan probando valores)")
            linea(f"Gb(r/n ; A) = α/2  →  Gb({r}/{n} ; A) = {_n(cola)}  →  A = {_n(A)}")
            linea(f"Fb(r/n ; B) = α/2  →  Fb({r}/{n} ; B) = {_n(cola)}  →  B = {_n(B)}")
            seccion("Resultado")
            flecha(f"P({_n(A)} ≤ p ≤ {_n(B)}) = {_n(confianza, 2)}   →   entre {_n(A * 100, 2)}% y {_n(B * 100, 2)}%")
            fin()
        return (A, B)
    if tipo == "maximo":
        B = limite_B(cola)
        if mostrar:
            seccion("Límite superior  (B = el p que hace Fb(r/n ; B) = α; se busca probando valores)")
            linea(f"Fb(r/n ; B) = α  →  Fb({r}/{n} ; B) = {_n(cola)}  →  B = {_n(B)}")
            seccion("Resultado (proporción MÁXIMA)")
            flecha(f"P(0 ≤ p ≤ {_n(B)}) = {_n(confianza, 2)}   →   como máximo {_n(B * 100, 2)}%")
            fin()
        return B
    A = limite_A(cola)
    if mostrar:
        seccion("Límite inferior  (A = el p que hace Gb(r/n ; A) = α; se busca probando valores)")
        linea(f"Gb(r/n ; A) = α  →  Gb({r}/{n} ; A) = {_n(cola)}  →  A = {_n(A)}")
        seccion("Resultado (proporción MÍNIMA)")
        flecha(f"P({_n(A)} ≤ p ≤ 1) = {_n(confianza, 2)}   →   como mínimo {_n(A * 100, 2)}%")
        fin()
    return A


# CUÁNDO: necesitás el error o la relación de un intervalo (A, B).
# error = (B - A) / 2        relación R = B / A
def error_intervalo(A, B):
    return (B - A) / 2


def relacion_intervalo(A, B):
    return B / A


# CUÁNDO: "reducir en un X% el error / la relación anterior".
# PARA QUÉ: el nuevo valor objetivo. Ej: reducir(1.44546, 0.30) -> 1.0118
def reducir(valor, porcentaje):
    return valor * (1 - porcentaje)


# CUÁNDO: "¿cuántas unidades para un error de ...?" (aprox. Normal)
# PARA QUÉ: n = (Z / e)² · p̂ · (1 - p̂) + 1   (redondeado para arriba)
def n_para_error_proporcion(p_hat, e, confianza, mostrar=True):
    z = norm.ppf(1 - (1 - confianza) / 2)
    n_real = (z / e) ** 2 * p_hat * (1 - p_hat) + 1
    n = int(-(-n_real // 1))
    if mostrar:
        titulo("Tamaño de muestra (error)")
        seccion("Fórmula (aproximación Normal)")
        linea("n = (Z / e)² · p̂ · (1 - p̂) + 1")
        seccion("Cálculo")
        linea(f"n = ({_n(z)} / {_n(e)})² · {_n(p_hat)} · {_n(1 - p_hat)} + 1")
        linea(f"  = {_n(n_real, 2)}")
        seccion("Resultado")
        flecha(f"n = {n}   (unidades MÁS = n nuevo - n que ya tenías)")
        fin()
    return n


# CUÁNDO: "¿cuántas unidades para reducir la relación de los límites?"
#         (aprox. Normal, fórmula del apunte de Estimación)
# PARA QUÉ: n = ((R + 1) / (R - 1) · Z)² · (1/p̂ - 1) + 1
def n_para_relacion_proporcion(p_hat, R, confianza, mostrar=True):
    if R <= 1:
        raise ValueError("La relación objetivo tiene que ser mayor que 1.")
    z = norm.ppf(1 - (1 - confianza) / 2)
    n_real = ((R + 1) / (R - 1) * z) ** 2 * (1 / p_hat - 1) + 1
    n = int(-(-n_real // 1))
    if mostrar:
        titulo("Tamaño de muestra (relación)")
        seccion("Fórmula (aproximación Normal)")
        linea("n = ((R + 1)/(R - 1) · Z)² · (1/p̂ - 1) + 1")
        seccion("Cálculo")
        linea(f"n = (({_n(R)} + 1)/({_n(R)} - 1) · {_n(z)})² · (1/{_n(p_hat)} - 1) + 1")
        linea(f"  = {_n(n_real, 2)}")
        seccion("Resultado")
        flecha(f"n = {n}   (unidades MÁS = n nuevo - n que ya tenías)")
        fin()
    return n


# --- Comparar DOS proporciones con una sospecha (más que / menos que) ---
#
# CUÁNDO: "se sospecha que el turno mañana tiene menos defectuosos que el
#         turno tarde", "¿se verifica la sospecha?" (dos grupos, un %).
# PARA QUÉ: ensayo con la aproximación Normal, como la guía (Tema VI,
#   problema 1, método 3). Grupo 1 = el que debería tener el % MÁS GRANDE,
#   así H1: p1 > p2 y la cola es "derecha".
#   (Si solo pregunta "¿difieren?", también sirve contingencia: prueba de
#   consistencia con Chi cuadrado.)
def _sigma_g(r1, n1, r2, n2):
    pa = (r1 + r2) / (n1 + n2)
    return pa, math.sqrt(pa * (1 - pa) * (1 / (n1 - 1) + 1 / (n2 - 1)))


def comparar_proporciones(r1, n1, r2, n2, alfa, cola, nombres=("1", "2"), mostrar=True):
    _chequear_cola(cola)
    a, b = nombres
    p1, p2 = r1 / n1, r2 / n2
    pa, sg = _sigma_g(r1, n1, r2, n2)
    z = norm.ppf(1 - alfa)
    g = p1 - p2
    if cola == "derecha":
        gc = z * sg
        rechaza = g >= gc
        s0, s1, op, cr = "≤", ">", "+", f"Si g ≥ {_n(z * sg)}  →  se rechaza H0"
    else:
        gc = -z * sg
        rechaza = g <= gc
        s0, s1, op, cr = "≥", "<", "-", f"Si g ≤ {_n(-z * sg)}  →  se rechaza H0"
    if mostrar:
        titulo("Comparación de dos proporciones (aproximación Normal)")
        seccion("Hipótesis")
        linea(f"H0: p{a} {s0} p{b}")
        linea(f"H1: p{a} {s1} p{b}")
        linea(f"Cola {cola}   ·   α = {_n(alfa, 2)}")
        linea(f"(En las fórmulas: δ = p{a} - p{b}   y   δ0 = 0)")
        seccion("Justificación")
        linea("Se comparan dos procesos de Bernoulli. Con muestras grandes se usa la")
        linea("aproximación Normal (guía, Tema VI, problema 1, método 3).")
        seccion("Muestra")
        linea(f"p̂{a} = r{a}/n{a} = {r1}/{n1} = {_n(p1)}")
        linea(f"p̂{b} = r{b}/n{b} = {r2}/{n2} = {_n(p2)}")
        linea(f"g = p̂{a} - p̂{b} = {_n(p1)} - {_n(p2)} = {_n(g)}")
        seccion("Valor crítico")
        linea(f"p̂a = (r{a} + r{b}) / (n{a} + n{b}) = ({r1} + {r2}) / ({n1} + {n2}) = {_n(pa)}")
        linea(f"gc = {op}Z(1-α) · √( p̂a·(1 - p̂a)·(1/(n{a}-1) + 1/(n{b}-1)) )")
        linea(f"   = {op}{_n(z)} · √( {_n(pa)}·{_n(1 - pa)}·(1/{n1 - 1} + 1/{n2 - 1}) )")
        linea(f"   = {_n(gc)}")
        seccion("CR (condición de rechazo)")
        linea(cr)
        seccion("RD (regla de decisión)")
        linea(f"Si se rechaza H0  →  se puede afirmar que p{a} {s1} p{b}")
        seccion("Decisión")
        mayor = g >= gc
        linea(f"g = {_n(g)}  {'≥' if mayor else '<'}  {_n(gc)}")
        flecha(f"SE RECHAZA H0: se puede afirmar que p{a} {s1} p{b}" if rechaza
               else f"NO se rechaza H0: no hay pruebas suficientes de que p{a} {s1} p{b}")
        fin()
    return rechaza


# CUÁNDO: "¿cuál es la probabilidad de detectar que el turno tarde tiene un
#         2% más de defectuosos?" (después de comparar_proporciones).
#   diferencia = la diferencia "en realidad" de la consigna (2% → 0.02)
def potencia_dos_proporciones(r1, n1, r2, n2, alfa, cola, diferencia, nombres=("1", "2")):
    _chequear_cola(cola)
    a, b = nombres
    pa, sg = _sigma_g(r1, n1, r2, n2)
    z = norm.ppf(1 - alfa)
    if cola == "derecha":
        gc = z * sg
        beta = norm.cdf((gc - diferencia) / sg)
        formula = f"β = Φ( (gc - δ*) / σg ) = Φ( ({_n(gc)} - {_n(diferencia)}) / {_n(sg)} )"
    else:
        gc = -z * sg
        beta = 1 - norm.cdf((gc - diferencia) / sg)
        formula = f"β = 1 - Φ( (gc - δ*) / σg ) = 1 - Φ( ({_n(gc)} - ({_n(diferencia)})) / {_n(sg)} )"
    titulo(f"β y potencia si en realidad p{a} - p{b} = {_n(diferencia)}")
    seccion("Qué es")
    linea(f"δ* = la diferencia \"en realidad\" de la consigna = {_n(diferencia)}")
    linea("β  = probabilidad de NO rechazar H0 cuando en realidad la diferencia es δ*")
    seccion("Cálculo")
    linea(f"σg = √( p̂a·(1 - p̂a)·(1/(n{a}-1) + 1/(n{b}-1)) ) = {_n(sg)}   ·   gc = {_n(gc)}")
    linea(formula)
    linea(f"  = {_n(beta)}")
    linea(f"1 - β = {_n(1 - beta)}")
    seccion("Cuál responde la consigna")
    linea("Si pregunta por DETECTAR (rechazar H0):")
    flecha(f"1 - β = {_n(1 - beta)}  →  \"La probabilidad de detectar que la diferencia es "
           f"{_n(diferencia)} es {_n(1 - beta)}\"")
    linea("Si pregunta por NO detectar:")
    flecha(f"β = {_n(beta)}")
    fin()
    return beta
