# =====================================================================
#  UNA POBLACIÓN: MEDIA (Z o t) Y VARIANZA / DESVÍO (χ²)
#  Primer parcial (capítulos 1 y 2 del cuadernillo)
# =====================================================================
#
#  QUÉ RESPONDE
#    ¿El promedio (o el desvío) de UNA población cumple un valor?
#    ¿Entre qué valores está μ o σ? ¿Qué n necesito? ¿Cuánto vale β?
#
#  Z o t (media)
#    σ "se mantiene", "histórico", "se sabe", "el proceso tiene"
#        → σ CONOCIDO → Z           (sigma_conocido=True)
#    solo tenés la muestra (S)  → t con ν = n - 1   (sigma_conocido=False)
#
#  α Y β  (regla que no falla)
#    α habla del mundo H0 (no cambió nada) · β habla del mundo H1 (sí cambió)
#      rechazar en mundo H0 ...... α          no rechazar en mundo H0 .... 1 - α
#      no rechazar en mundo H1 ... β          rechazar en mundo H1 ....... 1 - β
#
#  LAS FUNCIONES
#    ensayo_media(mu0, alfa, n, x, s, cola, sigma_conocido)
#    intervalo_media(n, x, s, confianza, tipo, sigma_conocido)
#    beta_media(mu0, mu1, alfa, n, sigma, cola)
#    n_ensayo_media(mu0, mu1, sigma, alfa, beta, cola)
#    n_para_error_media(n, s, confianza, reduccion, sigma_conocido)
#    ensayo_varianza(sigma0, alfa, n, s, cola)
#    intervalo_varianza(n, s, confianza, tipo)
#    beta_varianza(sigma0, sigma1, alfa, n, cola)
# =====================================================================

import math
from scipy.stats import norm, t, chi2
from formulas._formato import titulo, seccion, linea, flecha, fin


def _n(x, dec=4):
    return f"{x:.{dec}f}".replace(".", ",")


def _g(v):
    return f"{v:g}".replace(".", ",")


def _cola_ok(cola, bilateral=True):
    ok = ("derecha", "izquierda", "bilateral") if bilateral else ("derecha", "izquierda")
    if cola not in ok:
        raise ValueError(f'cola = {" / ".join(chr(34) + c + chr(34) for c in ok)}')


def _tipo_ok(tipo):
    if tipo not in ("bilateral", "minimo", "maximo"):
        raise ValueError('tipo = "bilateral", "minimo" o "maximo"')


# --- MEDIA -----------------------------------------------------------

# CUÁNDO: "¿se puede afirmar que el promedio es mayor / menor a μ0?",
#         "¿cumple con el promedio de ...?", "¿se modifica el sistema?".
# PARA QUÉ: el ensayo completo para la hoja.
#   sigma_conocido=True  → s es el σ de la consigna, usa Z
#   sigma_conocido=False → s es el S de la muestra, usa t (ν = n - 1)
#   x = None → todavía no hay muestra (inciso "tamaño, hipótesis, CR y RD"):
#              imprime todo menos la decisión.
def ensayo_media(mu0, alfa, n, x, s, cola, sigma_conocido=False):
    _cola_ok(cola)
    se = s / math.sqrt(n)
    sym = "σ" if sigma_conocido else "S"
    p = 1 - alfa / 2 if cola == "bilateral" else 1 - alfa
    if sigma_conocido:
        k = norm.ppf(p)
        kt = f"Z({_g(round(p, 4))})"
        dist = "Normal (Z): σ conocido (lo da la consigna: histórico / se mantiene)."
    else:
        k = t.ppf(p, n - 1)
        kt = f"t({_g(round(p, 4))} ; {n - 1})"
        dist = (f"t de Student con ν = n - 1 = {n - 1}: σ desconocido, se estima con S "
                "(calculado con la muestra).")
    s0, s1 = {"derecha": ("≤", ">"), "izquierda": ("≥", "<"), "bilateral": ("=", "≠")}[cola]
    titulo("Ensayo de hipótesis de la media (una población)")
    seccion("Hipótesis")
    linea(f"H0: μ {s0} {_g(mu0)}")
    linea(f"H1: μ {s1} {_g(mu0)}   (lo que se quiere demostrar / lo que hace actuar)")
    linea(f"Cola {cola}   ·   α = {_g(alfa)}")
    seccion("Justificación")
    linea(f"Se ensaya un promedio → distribución de x̄ con {dist}")
    seccion("Muestra")
    if x is None:
        linea(f"n = {n}   ·   {sym} = {_n(s)}   (todavía no hay muestra: no hay x̄)")
    else:
        linea(f"n = {n}   ·   x̄ = {_n(x)}   ·   {sym} = {_n(s)}")
    seccion("Valor crítico")
    if cola == "bilateral":
        a, b = mu0 - k * se, mu0 + k * se
        linea(f"x̄c = μ0 ∓ {kt} · {sym}/√n")
        linea(f"    = {_g(mu0)} ∓ {_n(k)} · {_n(s)}/√{n}")
        linea(f"    → x̄c1 = {_n(a)}   ·   x̄c2 = {_n(b)}")
        cr = f"Si x̄ < {_n(a)}  o  x̄ > {_n(b)}  →  se rechaza H0"
        rech = None if x is None else (x < a or x > b)
    else:
        op = "+" if cola == "derecha" else "-"
        xc = mu0 + k * se if cola == "derecha" else mu0 - k * se
        linea(f"x̄c = μ0 {op} {kt} · {sym}/√n")
        linea(f"    = {_g(mu0)} {op} {_n(k)} · {_n(s)}/√{n}")
        linea(f"    = {_n(xc)}")
        cr = f"Si x̄ {'>' if cola == 'derecha' else '<'} {_n(xc)}  →  se rechaza H0"
        rech = None if x is None else (x > xc if cola == "derecha" else x < xc)
    seccion("CR (condición de rechazo)")
    linea(cr)
    seccion("RD (regla de decisión) · completala con la acción del problema")
    linea(f"Si {cr.split('  →')[0][3:]} → [se hace la acción: se modifica / se adopta / se compra]")
    linea("Si no → [no se hace la acción: se sigue como está]")
    if x is None:
        linea("(no hay decisión: en este inciso todavía no hay muestra)")
        fin()
        return None
    seccion("Decisión")
    linea(f"x̄ = {_n(x)}  {'entra en' if rech else 'no entra en'} la CR")
    flecha(f"SE RECHAZA H0: se puede afirmar que μ {s1} {_g(mu0)}" if rech
           else f"NO se rechaza H0: no hay pruebas de que μ {s1} {_g(mu0)}")
    fin()
    return rech


# CUÁNDO: "estimar el promedio", "con un N.C. del 99%", "como mínimo / máximo".
#   N.C. = nivel de confianza = 1 - α
def intervalo_media(n, x, s, confianza, tipo="bilateral", sigma_conocido=False):
    _tipo_ok(tipo)
    alfa = 1 - confianza
    p = 1 - alfa / 2 if tipo == "bilateral" else 1 - alfa
    sym = "σ" if sigma_conocido else "S"
    if sigma_conocido:
        k = norm.ppf(p)
        kt = f"Z({_g(round(p, 4))})"
    else:
        k = t.ppf(p, n - 1)
        kt = f"t({_g(round(p, 4))} ; {n - 1})"
    e = k * s / math.sqrt(n)
    titulo("Estimación de la media μ")
    seccion("Justificación")
    linea("Normal (Z), σ conocido." if sigma_conocido else
          f"t de Student con ν = n - 1 = {n - 1} (σ desconocido, se usa S).")
    seccion("Límites")
    op = {"bilateral": "∓", "minimo": "-", "maximo": "+"}[tipo]
    linea(f"x̄ {op} {kt} · {sym}/√n = {_n(x)} {op} {_n(k)} · {_n(s)}/√{n}")
    linea(f"= {_n(x)} {op} {_n(e)}      (e = error de estimación = {_n(e)})")
    if tipo == "bilateral":
        res = (x - e, x + e)
        flecha(f"P({_n(res[0])} ≤ μ ≤ {_n(res[1])}) = {_g(confianza)}")
        linea(f"  El promedio poblacional está entre {_n(res[0])} y {_n(res[1])},")
    elif tipo == "minimo":
        res = x - e
        flecha(f"P({_n(res)} ≤ μ < +∞) = {_g(confianza)}")
        linea(f"  El promedio poblacional es como mínimo {_n(res)},")
    else:
        res = x + e
        flecha(f"P(-∞ < μ ≤ {_n(res)}) = {_g(confianza)}")
        linea(f"  El promedio poblacional es como máximo {_n(res)},")
    linea(f"  con un {_g(round(confianza * 100, 2))}% de confianza.")
    fin()
    return res


# CUÁNDO: "¿probabilidad de (no) modificar / (no) detectar si en realidad
#         el promedio es μ1?" (σ conocido, Z).
#   cola = la MISMA del ensayo
def beta_media(mu0, mu1, alfa, n, sigma, cola):
    _cola_ok(cola, bilateral=False)
    se = sigma / math.sqrt(n)
    k = norm.ppf(1 - alfa)
    xc = mu0 + k * se if cola == "derecha" else mu0 - k * se
    z = (xc - mu1) / se
    beta = norm.cdf(z) if cola == "derecha" else 1 - norm.cdf(z)
    titulo(f"β y potencia (1 - β) si en realidad μ1 = {_g(mu1)}")
    seccion("Qué es")
    linea("Mundo H1: en realidad μ = μ1 (sí cambió).")
    linea("β = probabilidad de NO rechazar H0 en ese mundo.")
    seccion("Paso 1 · La línea (la misma del ensayo)")
    linea(f"x̄c = {_g(mu0)} {'+' if cola == 'derecha' else '-'} Z({_g(1 - alfa)}) · σ/√n = {_n(xc)}")
    seccion(f"Paso 2 · β = caer del lado de NO rechazar, si en realidad μ = {_g(mu1)}")
    if cola == "derecha":
        linea(f"β = P(x̄ ≤ {_n(xc)}  /  μ = {_g(mu1)})")
    else:
        linea(f"β = P(x̄ ≥ {_n(xc)}  /  μ = {_g(mu1)})")
    seccion("Paso 3 · Pasar a Z con el μ real y buscar en la tabla")
    linea(f"Z = (x̄c - μ1) / (σ/√n) = ({_n(xc)} - {_g(mu1)}) / ({_g(sigma)}/√{n}) = {_n(z)}")
    linea(f"β = {'1 - ' if cola == 'izquierda' else ''}Φ({_n(z)}) = {_n(beta)}")
    linea(f"1 - β = {_n(1 - beta)}")
    linea(f"(μ1 = el valor \"en realidad\" de ESTE inciso: {_g(mu1)})")
    seccion("Cuál responde la consigna")
    linea("NO rechazar (no modificar, no detectar, aceptar) → β")
    flecha(f"β = {_n(beta)}")
    linea("Rechazar (modificar, detectar, detener) → 1 - β (potencia)")
    flecha(f"1 - β = {_n(1 - beta)}")
    fin()
    return beta


# CUÁNDO: "indicar el tamaño de la muestra" y te dan μ0, μ1, σ y dos
#         probabilidades (una es α y la otra β: usá la regla de los mundos).
#   n = [ (Z(1-α) + Z(1-β)) · σ / (μ1 - μ0) ]²   → siempre para ARRIBA
#   (bilateral: Z(1-α/2) en vez de Z(1-α))
def n_ensayo_media(mu0, mu1, sigma, alfa, beta, cola):
    _cola_ok(cola)
    pa = 1 - alfa / 2 if cola == "bilateral" else 1 - alfa
    za, zb = norm.ppf(pa), norm.ppf(1 - beta)
    bruto = ((za + zb) * sigma / (mu1 - mu0)) ** 2
    n = math.ceil(bruto - 1e-9)
    titulo("Tamaño de muestra del ensayo (con α y β)")
    seccion("Datos")
    linea(f"μ0 = {_g(mu0)} (mundo H0)   ·   μ1 = {_g(mu1)} (mundo H1)   ·   σ = {_g(sigma)}")
    linea(f"α = {_g(alfa)}   ·   β = {_g(beta)}")
    seccion("Cálculo")
    ta = "Z(1-α/2)" if cola == "bilateral" else "Z(1-α)"
    linea(f"n = [ ({ta} + Z(1-β)) · σ / (μ1 - μ0) ]²")
    linea(f"  = [ ({_n(za)} + {_n(zb)}) · {_g(sigma)} / ({_g(mu1)} - {_g(mu0)}) ]²")
    linea(f"  = {_n(bruto)}")
    flecha(f"n = {n}   (siempre se redondea para arriba)")
    fin()
    return n


# CUÁNDO: "¿cuántos datos MÁS para reducir el error de estimación un X%?"
#         (reduccion = 0.15 para 15%), o para llegar a un error e dado
#         (pasá e_objetivo y dejá reduccion=None).
#   Con t es iterativo: la t cambia con n.
def n_para_error_media(n, s, confianza, reduccion=None, sigma_conocido=False, e_objetivo=None):
    alfa = 1 - confianza
    p = 1 - alfa / 2

    def k(m):
        return norm.ppf(p) if sigma_conocido else t.ppf(p, m - 1)

    e_actual = k(n) * s / math.sqrt(n)
    if e_objetivo is None:
        e_objetivo = e_actual * (1 - reduccion)
    m = 2
    while k(m) * s / math.sqrt(m) > e_objetivo:
        m += 1
    sym = "σ" if sigma_conocido else "S"
    kt = "Z(1-α/2)" if sigma_conocido else "t(1-α/2 ; n-1)"
    titulo("Tamaño de muestra para el error de estimación")
    seccion("Error actual")
    linea(f"e = {kt} · {sym}/√n = {_n(k(n))} · {_n(s)}/√{n} = {_n(e_actual)}")
    seccion("Error buscado")
    if reduccion is not None:
        linea(f"e' = e · (1 - {_g(reduccion)}) = {_n(e_actual)} · {_g(1 - reduccion)} = {_n(e_objetivo)}")
    else:
        linea(f"e' = {_n(e_objetivo)}")
    z = norm.ppf(p)
    if sigma_conocido:
        seccion("Nuevo n   ( n = (Z · σ / e')²  → para arriba )")
        bruto = (z * s / e_objetivo) ** 2
        linea(f"n = ({_n(z)} · {_n(s)} / {_n(e_objetivo)})² = {_n(bruto, 2)}  →  {m}")
    else:
        seccion("Nuevo n   ( n = (t · S / e')²  → método iterativo, como en el apunte )")
        linea("La t depende de n: se arranca con Z y se recalcula con la t del n obtenido.")
        bruto = (z * s / e_objetivo) ** 2
        actual = math.ceil(bruto - 1e-9)
        linea(f"Iteración 1 (con Z):  n = ({_n(z)} · {_n(s)} / {_n(e_objetivo)})² = {_n(bruto, 2)}  →  {actual}")
        vistos = [actual]
        for i in range(2, 7):
            tt = t.ppf(p, actual - 1)
            bruto = (tt * s / e_objetivo) ** 2
            nuevo = max(2, math.ceil(bruto - 1e-9))
            linea(f"Iteración {i} (t({_g(round(p, 4))} ; {actual - 1}) = {_n(tt)}):  "
                  f"n = ({_n(tt)} · {_n(s)} / {_n(e_objetivo)})² = {_n(bruto, 2)}  →  {nuevo}")
            if nuevo == actual:
                linea("Se repite el n → se terminó.")
                break
            if nuevo in vistos:
                linea(f"Oscila entre {min(nuevo, actual)} y {max(nuevo, actual)} → se toma el mayor.")
                break
            vistos.append(nuevo)
            actual = nuevo
        seccion("Verificación")
        if m > 2:
            linea(f"n = {m - 1}: e = {_n(k(m - 1))} · {_n(s)}/√{m - 1} = {_n(k(m - 1) * s / math.sqrt(m - 1))} > {_n(e_objetivo)}  (no alcanza)")
        linea(f"n = {m}: e = {_n(k(m))} · {_n(s)}/√{m} = {_n(k(m) * s / math.sqrt(m))} ≤ {_n(e_objetivo)}  ✓")
    flecha(f"n nuevo = {m}   →   datos MÁS = {m} - {n} = {m - n}")
    fin()
    return m


# --- VARIANZA / DESVÍO (χ²) ------------------------------------------

def _chi2_texto(p, nu):
    return f"χ²({_g(round(p, 4))} ; {nu})"


# CUÁNDO: "desvío menor a 0,55", "variabilidad mayor a...", "¿es regular?"
#   σ0 = el desvío de la consigna (no la varianza)
#   "desvío MENOR a σ0" se quiere asegurar → H1: σ < σ0 → "izquierda"
def ensayo_varianza(sigma0, alfa, n, s, cola):
    _cola_ok(cola, bilateral=False)
    nu = n - 1
    v0 = sigma0 ** 2
    if cola == "derecha":
        q = chi2.ppf(1 - alfa, nu)
        qt = _chi2_texto(1 - alfa, nu)
        s0, s1 = "≤", ">"
    else:
        q = chi2.ppf(alfa, nu)
        qt = _chi2_texto(alfa, nu)
        s0, s1 = "≥", "<"
    s2c = q * v0 / nu
    rech = s ** 2 > s2c if cola == "derecha" else s ** 2 < s2c
    titulo("Ensayo de hipótesis de la varianza / desvío (χ²)")
    seccion("Hipótesis")
    linea(f"H0: σ² {s0} {_n(v0)}   (σ {s0} {_g(sigma0)})")
    linea(f"H1: σ² {s1} {_n(v0)}   (σ {s1} {_g(sigma0)})")
    linea(f"Cola {cola}   ·   α = {_g(alfa)}")
    seccion("Justificación")
    linea(f"Se ensaya una varianza → χ² = (n - 1)·S²/σ² con ν = n - 1 = {nu}")
    seccion("Muestra")
    linea(f"n = {n}   ·   S = {_n(s)}   ·   S² = {_n(s ** 2)}")
    seccion("Valor crítico")
    linea(f"S²c = {qt} · σ0² / (n - 1)")
    linea(f"    = {_n(q)} · {_n(v0)} / {nu}")
    linea(f"    = {_n(s2c)}      (Sc = √S²c = {_n(math.sqrt(s2c))})")
    seccion("CR (condición de rechazo)")
    linea(f"Si S² {'>' if cola == 'derecha' else '<'} {_n(s2c)}  →  se rechaza H0")
    seccion("RD (regla de decisión) · completala con la acción del problema")
    linea(f"Si S² {'>' if cola == 'derecha' else '<'} {_n(s2c)} → [se hace la acción]   ·   Si no → [no se hace]")
    linea("⚠ Si la consigna pide DOS condiciones (promedio Y desvío), la acción")
    linea("  se hace solo si se rechazan las dos H0.")
    seccion("Decisión")
    linea(f"S² = {_n(s ** 2)}  {'entra en' if rech else 'no entra en'} la CR")
    flecha(f"SE RECHAZA H0: se puede afirmar que σ {s1} {_g(sigma0)}" if rech
           else f"NO se rechaza H0: no hay pruebas de que σ {s1} {_g(sigma0)}")
    fin()
    return rech


# CUÁNDO: "estimar el desvío / la varianza", "con un N.C. del 99%".
def intervalo_varianza(n, s, confianza, tipo="bilateral"):
    _tipo_ok(tipo)
    nu = n - 1
    alfa = 1 - confianza
    num = nu * s ** 2
    titulo("Estimación de la varianza σ² y del desvío σ (χ²)")
    seccion("Justificación")
    linea(f"χ² = (n - 1)·S²/σ² con ν = n - 1 = {nu}")
    seccion("Límites")
    linea(f"(n - 1)·S² = {nu} · {_n(s ** 2)} = {_n(num)}")
    if tipo in ("bilateral", "minimo"):
        pa = 1 - alfa / 2 if tipo == "bilateral" else 1 - alfa
        qa = chi2.ppf(pa, nu)
        A = num / qa
        linea(f"A = (n - 1)·S² / {_chi2_texto(pa, nu)} = {_n(num)} / {_n(qa)} = {_n(A)}")
    if tipo in ("bilateral", "maximo"):
        pb = alfa / 2 if tipo == "bilateral" else alfa
        qb = chi2.ppf(pb, nu)
        B = num / qb
        linea(f"B = (n - 1)·S² / {_chi2_texto(pb, nu)} = {_n(num)} / {_n(qb)} = {_n(B)}")
    c = _g(confianza)
    if tipo == "bilateral":
        flecha(f"P({_n(A)} ≤ σ² ≤ {_n(B)}) = {c}")
        flecha(f"P({_n(math.sqrt(A))} ≤ σ ≤ {_n(math.sqrt(B))}) = {c}   (raíz de los límites)")
        res = (math.sqrt(A), math.sqrt(B))
    elif tipo == "minimo":
        flecha(f"P({_n(A)} ≤ σ² < +∞) = {c}   →   P({_n(math.sqrt(A))} ≤ σ < +∞) = {c}")
        res = math.sqrt(A)
    else:
        flecha(f"P(0 ≤ σ² ≤ {_n(B)}) = {c}   →   P(0 ≤ σ ≤ {_n(math.sqrt(B))}) = {c}")
        res = math.sqrt(B)
    fin()
    return res


# CUÁNDO: "¿probabilidad de no detectar que el desvío es σ1?"
#   cola = la MISMA del ensayo de varianza
def beta_varianza(sigma0, sigma1, alfa, n, cola):
    _cola_ok(cola, bilateral=False)
    nu = n - 1
    if cola == "derecha":
        q = chi2.ppf(1 - alfa, nu)
        qt = _chi2_texto(1 - alfa, nu)
    else:
        q = chi2.ppf(alfa, nu)
        qt = _chi2_texto(alfa, nu)
    s2c = q * sigma0 ** 2 / nu
    arg = nu * s2c / sigma1 ** 2
    beta = chi2.cdf(arg, nu) if cola == "derecha" else 1 - chi2.cdf(arg, nu)
    titulo(f"β y potencia (1 - β) si en realidad σ1 = {_g(sigma1)}")
    seccion("Qué es")
    linea("Mundo H1: en realidad σ = σ1. β = probabilidad de NO rechazar H0 ahí.")
    seccion("Paso 1 · La línea (la misma del ensayo)")
    linea(f"S²c = {qt} · σ0² / (n - 1) = {_n(s2c)}")
    seccion(f"Paso 2 · β = caer del lado de NO rechazar, si en realidad σ = {_g(sigma1)}")
    if cola == "derecha":
        linea(f"β = P(S² ≤ {_n(s2c)}  /  σ = {_g(sigma1)})")
    else:
        linea(f"β = P(S² ≥ {_n(s2c)}  /  σ = {_g(sigma1)})")
    seccion("Paso 3 · Pasar a χ² con el σ real y buscar en la tabla")
    linea(f"χ² = (n - 1)·S²c / σ1² = {nu} · {_n(s2c)} / {_n(sigma1 ** 2)} = {_n(arg)}")
    if cola == "derecha":
        linea(f"β = P(χ²({nu}) ≤ {_n(arg)}) = {_n(beta)}")
    else:
        linea(f"β = P(χ²({nu}) ≥ {_n(arg)}) = {_n(beta)}")
    linea(f"1 - β = {_n(1 - beta)}")
    seccion("Cuál responde la consigna")
    linea("NO rechazar (no detectar, aceptar) → β")
    flecha(f"β = {_n(beta)}")
    linea("Rechazar (detectar, actuar) → 1 - β")
    flecha(f"1 - β = {_n(1 - beta)}")
    fin()
    return beta


# CUÁNDO: "¿cuántos datos (más) para que la probabilidad de detectar que el
#         desvío es σ1 valga X?" → tamaño de muestra del ensayo del desvío.
#   Ecuación de García (cuadernillo cap. 1 pág. 14 y cap. 2): da ν sin tanteo.
#   beta = 1 - (probabilidad de detectar)   ·   cola = la del ensayo
#   n_actual (opcional) = el n que ya tenías → te dice cuántos MÁS
def n_ensayo_varianza(sigma0, sigma1, alfa, beta, cola, n_actual=None):
    _cola_ok(cola, bilateral=False)
    za, zb = norm.ppf(1 - alfa), norm.ppf(1 - beta)
    if cola == "izquierda":
        R = sigma0 ** 2 / sigma1 ** 2
        c = R ** (1 / 3)
        a = (zb + c * za) / (2 * (c - 1))
        rtxt = "R = σ0² / σ1²"
        atxt = "a = ( Z(1-β) + ∛R · Z(1-α) ) / ( 2·(∛R - 1) )"
        areem = f"( {_n(zb)} + {_n(c)} · {_n(za)} ) / ( 2·({_n(c)} - 1) )"
        rtab = "R = χ²(1-β ; ν) / χ²(α ; ν)"
    else:
        R = sigma1 ** 2 / sigma0 ** 2
        c = R ** (1 / 3)
        a = (za + c * zb) / (2 * (c - 1))
        rtxt = "R = σ1² / σ0²"
        atxt = "a = ( Z(1-α) + ∛R · Z(1-β) ) / ( 2·(∛R - 1) )"
        areem = f"( {_n(za)} + {_n(c)} · {_n(zb)} ) / ( 2·({_n(c)} - 1) )"
        rtab = "R = χ²(1-α ; ν) / χ²(β ; ν)"
    nu_g = 2 / 9 * (a + math.sqrt(a * a + 1)) ** 2
    nu = math.ceil(nu_g - 1e-9)

    def potencia(v):
        if cola == "izquierda":
            s2c = chi2.ppf(alfa, v) * sigma0 ** 2 / v
            return chi2.cdf(v * s2c / sigma1 ** 2, v)
        s2c = chi2.ppf(1 - alfa, v) * sigma0 ** 2 / v
        return 1 - chi2.cdf(v * s2c / sigma1 ** 2, v)

    while potencia(nu) < 1 - beta - 1e-9:
        nu += 1
    while nu > 2 and potencia(nu - 1) >= 1 - beta - 1e-9:
        nu -= 1
    n = nu + 1
    titulo("Tamaño de muestra del ensayo del desvío (ecuación de García)")
    seccion("Datos")
    linea(f"σ0 = {_g(sigma0)} (H0)   ·   σ1 = {_g(sigma1)} (en realidad)   ·   α = {_g(alfa)}   ·   β = {_g(beta)}")
    linea(f"(probabilidad de detectar = 1 - β = {_g(round(1 - beta, 4))})")
    seccion("Relación que tiene que cumplir ν")
    linea(f"{rtab} = {rtxt} = {_n(R)}")
    seccion("Ecuación de García")
    linea(atxt)
    linea(f"  = {areem} = {_n(a)}")
    linea("ν = (2/9) · ( a + √(a² + 1) )²")
    linea(f"  = (2/9) · ( {_n(a)} + √({_n(a)}² + 1) )² = {_n(nu_g, 2)}  →  {nu}")
    seccion("Verificación")
    if nu > 2:
        linea(f"ν = {nu - 1}: 1 - β = {_n(potencia(nu - 1))} < {_g(round(1 - beta, 4))}  (no alcanza)")
    linea(f"ν = {nu}: 1 - β = {_n(potencia(nu))} ≥ {_g(round(1 - beta, 4))}  ✓")
    if n_actual is None:
        flecha(f"n = ν + 1 = {n}")
    else:
        flecha(f"n = ν + 1 = {n}   →   datos MÁS = {n} - {n_actual} = {n - n_actual}")
    fin()
    return n


# CUÁNDO: "¿cuántos datos (más) para reducir en un X% la RELACIÓN de la
#         estimación del desvío?" o "para que el límite superior sea el doble
#         (o un 50% mayor) que el inferior".
#   Relación entre límites del desvío: R' = B'/A'. García usa R = R'².
#   (cuadernillo cap. 1 pág. 14-15 · guía Tema II problemas 4 a 7)
#   reduccion = 0.30 para "reducir un 30%"  ·  relacion = 2 para "el doble",
#   1.5 para "un 50% mayor"  (usá una de las dos)
def n_relacion_desvio(n, confianza, reduccion=None, relacion=None):
    alfa = 1 - confianza
    nu0 = n - 1
    qa, qb = chi2.ppf(1 - alfa / 2, nu0), chi2.ppf(alfa / 2, nu0)
    r_act = math.sqrt(qa / qb)
    titulo("Tamaño de muestra por relación entre límites del desvío (García)")
    seccion("Relación actual (n = " + str(n) + ")")
    linea(f"R' = B'/A' = √( χ²({_g(round(1 - alfa / 2, 4))} ; {nu0}) / χ²({_g(round(alfa / 2, 4))} ; {nu0}) )")
    linea(f"   = √( {_n(qa)} / {_n(qb)} ) = {_n(r_act)}")
    seccion("Relación buscada")
    if relacion is None:
        r_new = r_act * (1 - reduccion)
        linea(f"R'' = R' · (1 - {_g(reduccion)}) = {_n(r_act)} · {_g(round(1 - reduccion, 4))} = {_n(r_new)}")
    else:
        r_new = relacion
        linea(f"R'' = {_g(relacion)}")
    R = r_new ** 2
    linea(f"R = R''² = {_n(R)}   (García usa la relación de la VARIANZA)")
    z = norm.ppf(1 - alfa / 2)
    c = R ** (1 / 3)
    a = z * (c + 1) / (2 * (c - 1))
    nu = 2 / 9 * (a + math.sqrt(a * a + 1)) ** 2
    seccion("Ecuación de García")
    linea("a = Z(1-α/2) · (∛R + 1) / ( 2·(∛R - 1) )")
    linea(f"  = {_n(z)} · ({_n(c)} + 1) / ( 2·({_n(c)} - 1) ) = {_n(a)}")
    linea("ν = (2/9) · ( a + √(a² + 1) )²")
    linea(f"  = (2/9) · ( {_n(a)} + √({_n(a)}² + 1) )² = {_n(nu, 2)}")
    m = math.ceil(nu - 1e-9) + 1
    flecha(f"n = ν + 1 = {m}   →   datos MÁS = {m} - {n} = {m - n}")
    fin()
    return m
