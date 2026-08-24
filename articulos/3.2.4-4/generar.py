# -*- coding: utf-8 -*-
"""Genera esquema.svg del Art. 3.2.4 apdo. 4 (Berrocales) - regla de PLANTA.

Escalas declaradas:
  - Paneles A y B (planta general): 1 m = 8,0 px
  - Panel C (detalle del soportal, planta y seccion auxiliar): 1 m = 13,5 px

Todas las coordenadas salen de magnitudes en metros por la escala.
Al final se comprueba numericamente que px / escala devuelve la cota.
"""

W, H = 1020, 928

S = 8.0        # px por metro, paneles A y B
SC = 13.5      # px por metro, panel C

NEGRO = "#1a1a1a"
EDIF = "#f2f2f0"
FORJADO = "#c8c8c4"
AZUL = "#1a6ba8"
ROJO = "#b03030"
OCRE = "#d9b44a"
OCRE_T = "#8a6d10"
VERDE = "#2c7a3f"
GRIS = "#999"
VIA = "#dedbd2"

out = []
add = out.append


def r(v):
    return round(v, 2)


def txt(x, y, s, fs=12, fill=NEGRO, anchor="start", weight=None, rot=None):
    a = 'font-size="%s" fill="%s"' % (fs, fill)
    if anchor != "start":
        a += ' text-anchor="%s"' % anchor
    if weight:
        a += ' font-weight="%s"' % weight
    if rot is not None:
        a += ' transform="rotate(%s %s %s)"' % (rot, r(x), r(y))
    add('<text x="%s" y="%s" %s>%s</text>' % (r(x), r(y), a, s))


def line(x1, y1, x2, y2, color=NEGRO, w=1, dash=None):
    a = 'stroke="%s" stroke-width="%s"' % (color, w)
    if dash:
        a += ' stroke-dasharray="%s"' % dash
    add('<line x1="%s" y1="%s" x2="%s" y2="%s" %s/>'
        % (r(x1), r(y1), r(x2), r(y2), a))


def poly(pts, fill="none", stroke=NEGRO, w=1.5, dash=None, close=True):
    d = " ".join("%s,%s" % (r(p[0]), r(p[1])) for p in pts)
    a = 'fill="%s" stroke="%s" stroke-width="%s"' % (fill, stroke, w)
    if dash:
        a += ' stroke-dasharray="%s"' % dash
    add('<%s points="%s" %s/>' % ("polygon" if close else "polyline", d, a))


def rect(x, y, w_, h_, fill="none", stroke=None, sw=1):
    a = 'fill="%s"' % fill
    if stroke:
        a += ' stroke="%s" stroke-width="%s"' % (stroke, sw)
    add('<rect x="%s" y="%s" width="%s" height="%s" %s/>'
        % (r(x), r(y), r(w_), r(h_), a))


def dot(x, y, label, dx=8, dy=-7, anchor="start", fs=10.5):
    add('<circle cx="%s" cy="%s" r="3.5" fill="%s"/>' % (r(x), r(y), ROJO))
    txt(x + dx, y + dy, label, fs=fs, fill=ROJO, anchor=anchor)


def dimh(x1, x2, y, label, color=AZUL, fs=13, weight="bold", ext=None,
         lift=7):
    line(x1, y, x2, y, color, 1.2)
    add('<path d="M %s %s l 8 -4 l 0 8 z" fill="%s"/>' % (r(x1), r(y), color))
    add('<path d="M %s %s l -8 -4 l 0 8 z" fill="%s"/>' % (r(x2), r(y), color))
    if ext:
        line(x1, ext[0], x1, ext[1], color, 0.8)
        line(x2, ext[0], x2, ext[1], color, 0.8)
    txt((x1 + x2) / 2.0, y - lift, label, fs=fs, fill=color, anchor="middle",
        weight=weight)


def dimv(y1, y2, x, label, color=AZUL, fs=13, weight="bold", ext=None,
         lift=8):
    line(x, y1, x, y2, color, 1.2)
    add('<path d="M %s %s l -4 8 l 8 0 z" fill="%s"/>' % (r(x), r(y1), color))
    add('<path d="M %s %s l -4 -8 l 8 0 z" fill="%s"/>' % (r(x), r(y2), color))
    if ext:
        line(ext[0], y1, ext[1], y1, color, 0.8)
        line(ext[0], y2, ext[1], y2, color, 0.8)
    txt(x - lift, (y1 + y2) / 2.0, label, fs=fs, fill=color, anchor="middle",
        weight=weight, rot=-90)


# ================================================================ cabecera
add('<svg xmlns="http://www.w3.org/2000/svg" width="%s" height="%s" '
    'viewBox="0 0 %s %s" font-family="Helvetica, Arial, sans-serif">'
    % (W, H, W, H))
add('<!-- Art. 3.2.4 apdo. 4, Ordenanzas de Berrocales. Vista en PLANTA. -->')
add('<!-- Escala paneles A y B: 1 m = 8,0 px | panel C: 1 m = 13,5 px -->')
rect(0, 0, W, H, "#ffffff")

txt(30, 42, "Art. 3.2.4 apdo. 4 &#183; Fachadas sobre la alineaci&#243;n "
            "oficial &#183; PLANTA", 21, NEGRO, weight="bold")
txt(30, 65, "Fachadas exteriores sobre y a lo largo de la alineaci&#243;n "
            "oficial, en toda su altura, en un m&#237;nimo del 30% de la "
            "longitud de cada lindero o frente.", 12.5, "#555")

# ================================================================= PANEL A
add('<g id="panel-A">')

AX, AY = 70.0, 360.0
L1 = 40.0        # frente 1, sin contar el chaflan (hipotesis de dibujo)
L2 = 15.0        # frente 2, sin contar el chaflan (hipotesis de dibujo)
A_SEG = 5.0      # fachada sobre la alineacion, tramo izquierdo
B_SEG = 7.0      # fachada sobre la alineacion, tramo derecho
X_B0 = 30.0      # arranque del tramo b
RETR = 4.0       # fondo del retranqueo dibujado (no lo fija el articulo)
FONDO = 20.0     # fondo del area de movimiento (hipotesis de dibujo)
CHAF = 5.0       # cateto del chaflan oficial (no lo fija el articulo)
FB2 = 8.0        # arranque de la fachada del frente 2


def A(x, y):
    return (AX + x * S, AY - y * S)


txt(30, 100, "A &#183; CASO GENERAL &#183; el 30% se cumple frente a frente",
    15, NEGRO, weight="bold")
txt(30, 120, "fachada sobre la alineaci&#243;n &#8805; 0,30 &#183; L en cada "
             "frente &#183; el chafl&#225;n no computa en L", 12.5, "#333")

# via publica
rect(A(-1, 0)[0], AY, (L1 + 1 + CHAF + 4) * S, 7 * S, VIA)
rect(A(L1 + CHAF, FONDO)[0], A(0, FONDO)[1], 4 * S, FONDO * S, VIA)

# lindero interior = limite del area de movimiento
poly([A(0, 0), A(0, FONDO), A(L1 + CHAF, FONDO)], stroke=ROJO, w=1.2,
     dash="7,5", close=False)
txt(A(1, FONDO)[0], A(0, FONDO)[1] - 8,
    "l&#237;mite del &#225;rea de movimiento (lindero)", 10.5, ROJO)

# edificio
poly([A(0, 0), A(A_SEG, 0), A(A_SEG, RETR), A(X_B0, RETR), A(X_B0, 0),
      A(X_B0 + B_SEG, 0), A(L1 + CHAF, FB2), A(L1 + CHAF, FONDO),
      A(0, FONDO)], fill=EDIF, stroke=NEGRO, w=1.5)
txt(A(14, 13)[0], A(0, 13)[1], "EDIFICIO", 13, "#8a8a80", anchor="middle",
    weight="bold")

# alineacion oficial: frente 1 + chaflan + frente 2
line(A(0, 0)[0], AY, A(L1, 0)[0], AY, ROJO, 2.4)
line(A(L1, 0)[0], AY, A(L1 + CHAF, CHAF)[0], A(0, CHAF)[1], ROJO, 2.4)
line(A(L1 + CHAF, CHAF)[0], A(0, CHAF)[1], A(L1 + CHAF, FONDO)[0],
     A(0, FONDO)[1], ROJO, 2.4)

# tramos de fachada efectivamente sobre la alineacion
for x1, x2 in [(0.0, A_SEG), (X_B0, X_B0 + B_SEG)]:
    line(A(x1, 0)[0], AY, A(x2, 0)[0], AY, VERDE, 5)
line(A(L1 + CHAF, FB2)[0], A(0, FB2)[1], A(L1 + CHAF, FONDO)[0],
     A(0, FONDO)[1], VERDE, 5)

# bisectriz del angulo formado por las alineaciones
line(A(L1 + CHAF, 0)[0], AY, A(X_B0 + B_SEG, CHAF + 3)[0],
     A(0, CHAF + 3)[1], ROJO, 0.9, dash="9,3,2,3")
txt(A(X_B0 + B_SEG - 0.6, CHAF + 3.4)[0], A(0, CHAF + 3.4)[1], "bisectriz",
    10, ROJO, anchor="end")

# cotas del frente 1
dimh(A(0, 0)[0], A(A_SEG, 0)[0], AY + 22, "a = 5,00", fs=12,
     ext=(AY, AY + 28))
dimh(A(X_B0, 0)[0], A(X_B0 + B_SEG, 0)[0], AY + 22, "b = 7,00", fs=12,
     ext=(AY, AY + 28))
dimh(A(0, 0)[0], A(L1, 0)[0], AY + 44, "L = 40,00 m", ext=(AY + 28, AY + 50))
txt(A(0, 0)[0], AY + 62, "L es hip&#243;tesis de dibujo: el art&#237;culo no "
    "la fija &#8594; PENDIENTE del plano de ordenaci&#243;n", 10.5, ROJO)

# cota del frente 2
dimv(A(0, FONDO)[1], A(0, CHAF)[1], A(L1 + CHAF + 3.2, 0)[0], "L2 = 15,00",
     fs=11.5)

# origenes de medicion
line(A(0, 0)[0], AY, A(A_SEG + 1.1, 2.4)[0], A(0, 2.4)[1], ROJO, 0.8)
dot(*A(0, 0), label="inicio del frente 1 (lindero)", dx=48, dy=-19)
line(A(L1, 0)[0], AY, A(X_B0 - 0.4, 0.9)[0], A(0, 0.9)[1], ROJO, 0.8)
dot(*A(L1, 0), label="fin del frente 1 = arranque del chafl&#225;n",
    dx=-82, dy=-5, anchor="end")
dot(*A(L1 + CHAF, CHAF), label="inicio del frente 2", dx=9, dy=15)

txt(30, 438, "ALINEACI&#211;N OFICIAL (l&#237;nea de calle) = frente del "
             "&#225;rea de movimiento", 11, ROJO)
txt(30, 456, "el chafl&#225;n no computa en L y puede retraerse con forma "
             "sim&#233;trica respecto a la bisectriz", 11, ROJO)
txt(30, 474, "frente 1: a + b = 12,00 m = 0,30 &#183; L (40,00) &#183; "
             "CUMPLE en el l&#237;mite", 12.5, VERDE)
txt(30, 492, "frente 2: 12,00 m &#8805; 0,30 &#183; L2 = 4,50 m &#183; "
             "CUMPLE (0,80 &#183; L2)", 12.5, VERDE)
add('</g>')

# ================================================================= PANEL B
add('<g id="panel-B">')

BX, BY = 600.0, 360.0
MZ_X, MZ_Y = 40.0, 20.0
DESP = 6.0       # desplazamiento dibujado; el articulo no lo acota


def B(x, y):
    return (BX + x * S, BY - y * S)


txt(540, 100, "B &#183; MANZANA COMPLETA &#183; CASO 1 (apdo. a)", 15,
    NEGRO, weight="bold")
txt(540, 120, "una fachada entera, sin cota, hasta el fondo del &#225;rea",
    12.5, "#333")

rect(B(-3, MZ_Y + 3)[0], B(0, MZ_Y + 3)[1], (MZ_X + 6) * S, (MZ_Y + 6) * S,
     VIA)
rect(B(0, MZ_Y)[0], B(0, MZ_Y)[1], MZ_X * S, MZ_Y * S, "#ffffff")
txt(B(-1.6, 10)[0], B(0, 10)[1], "V&#205;A P&#218;BLICA", 10.5, "#8a8a80",
    anchor="middle", rot=-90)

poly([B(0, DESP), B(MZ_X, DESP), B(MZ_X, MZ_Y), B(0, MZ_Y)], fill=EDIF,
     stroke=NEGRO, w=1.5)
txt(B(20, 14)[0], B(0, 14)[1], "EDIFICIO", 13, "#8a8a80", anchor="middle",
    weight="bold")

poly([B(0, 0), B(MZ_X, 0), B(MZ_X, MZ_Y), B(0, MZ_Y)], stroke=ROJO, w=2.4)
txt(B(20, 0)[0], AY + 34, "ALINEACI&#211;N OFICIAL", 10.5, ROJO,
    anchor="middle")

# el limite del area de movimiento, dibujado por dentro para que se vea:
# aqui coincide con la alineacion, y el edificio nunca lo rebasa
OFF = 0.6
poly([B(OFF, OFF), B(MZ_X - OFF, OFF), B(MZ_X - OFF, MZ_Y - OFF),
      B(OFF, MZ_Y - OFF)], stroke=OCRE, w=2.6, dash="8,4")
txt(B(20, MZ_Y)[0], B(0, MZ_Y)[1] - 9, "L&#205;MITE DEL &#193;REA DE "
    "MOVIMIENTO &#183; el edificio nunca lo rebasa", 10, OCRE_T,
    anchor="middle")

for p1, p2 in [(B(0, DESP), B(0, MZ_Y)), (B(MZ_X, DESP), B(MZ_X, MZ_Y)),
               (B(0, MZ_Y), B(MZ_X, MZ_Y))]:
    line(p1[0], p1[1], p2[0], p2[1], VERDE, 5)

dimv(B(0, DESP)[1], B(0, 0)[1], B(8, 0)[0], "desplazamiento", color=ROJO,
     fs=10.5, weight=None)
txt(B(9, 3.2)[0], B(0, 3.2)[1], "cota no fijada por el art&#237;culo", 10,
    ROJO)
dot(*B(32, 0), label="alineaci&#243;n oficial (frente sur)", dx=-8, dy=-8,
    anchor="end")
dot(*B(32, DESP), label="cara exterior de la fachada desplazada", dx=-8,
    dy=-8, anchor="end")

txt(540, 456, "el 30% no rige en el frente desplazado; el l&#237;mite es "
              "el fondo del &#225;rea de movimiento", 11, ROJO)
txt(540, 474, "frente sur: 0,00 m sobre la alineaci&#243;n &#183; CUMPLE por "
              "la excepci&#243;n a)", 12.5, VERDE)
txt(540, 492, "resto de frentes: fachada sobre la alineaci&#243;n en toda su "
              "longitud &#183; CUMPLE", 12.5, VERDE)
add('</g>')

# ================================================================= PANEL C
add('<g id="panel-C">')
line(30, 516, 990, 516, "#d0d0cc", 1)
txt(30, 540, "C &#183; MANZANA COMPLETA &#183; CASO 2 (apdo. b) &#183; "
             "RETRANQUEO DESDE LA PLANTA PRIMERA", 15, NEGRO, weight="bold")
txt(30, 560, "con soportal en planta baja seg&#250;n el art. 6.10.7: ancho "
             "interior libre &#8805; 300 cm y altura &#8805; la de la planta "
             "baja", 12.5, "#333")

# ---- C1 : planta de la planta baja
CPX, CPY = 90.0, 718.0
SOP = 3.0        # ancho interior libre del soportal (art. 6.10.7)
PILAR = 0.40     # canto del pilar (no lo fija el articulo, no se acota)
MURO = 0.50      # espesor del cerramiento (no lo fija el articulo)
L_SOP = 20.0     # longitud dibujada del soportal
FONDO_PB = 9.0   # fondo dibujado de la planta baja


def CP(x, y):
    return (CPX + x * SC, CPY - y * SC)


txt(90, 582, "PLANTA BAJA", 12.5, NEGRO, weight="bold")
rect(CP(-1, 0)[0], CPY, 23 * SC, 32, VIA)
txt(CP(10, 0)[0], CPY + 22, "V&#205;A P&#218;BLICA", 10.5, "#8a8a80",
    anchor="middle")

rect(CP(0, PILAR + SOP)[0], CP(0, PILAR + SOP)[1], L_SOP * SC, SOP * SC,
     "#f7edd0")
txt(CP(10, 1.55)[0], CP(0, 1.55)[1], "SOPORTAL", 12.5, OCRE_T,
    anchor="middle", weight="bold")

rect(CP(0, FONDO_PB)[0], CP(0, FONDO_PB)[1], L_SOP * SC,
     (FONDO_PB - PILAR - SOP) * SC, EDIF, NEGRO, 1.5)
rect(CP(0, PILAR + SOP + MURO)[0], CP(0, PILAR + SOP + MURO)[1],
     L_SOP * SC, MURO * SC, FORJADO, NEGRO, 1.2)
txt(CP(10, 6.0)[0], CP(0, 6.0)[1], "PLANTA BAJA CERRADA", 12, "#8a8a80",
    anchor="middle")

# el limite del area de movimiento, al fondo: el edificio no lo rebasa
line(CP(0, FONDO_PB)[0], CP(0, FONDO_PB)[1], CP(L_SOP, FONDO_PB)[0],
     CP(0, FONDO_PB)[1], OCRE, 2.8, dash="8,4")
txt(CP(10, FONDO_PB)[0], CP(0, FONDO_PB)[1] + 13,
    "L&#205;MITE DEL &#193;REA DE MOVIMIENTO", 10, OCRE_T, anchor="middle")

for i in range(5):
    px = 1.8 + 4.0 * i
    rect(CP(px, PILAR)[0], CP(px, PILAR)[1], PILAR * SC, PILAR * SC,
         OCRE, NEGRO, 1)

line(CP(-1, 0)[0], CPY, CP(22, 0)[0], CPY, ROJO, 2.4)
txt(CP(-1, 0)[0], CPY + 13, "ALINEACI&#211;N OFICIAL", 10.5, ROJO)

dimv(CP(0, PILAR)[1], CP(0, PILAR + SOP)[1], CP(21.2, 0)[0], "3,00 m", fs=13)
dot(CP(21.2, 0)[0], CP(0, PILAR)[1], "cara interior del pilar del soportal",
    dx=10, dy=6)
dot(CP(21.2, 0)[0], CP(0, PILAR + SOP)[1], "cara exterior del paramento de",
    dx=10, dy=-5)
txt(CP(21.2, 0)[0] + 10, CP(0, PILAR + SOP)[1] + 9,
    "fachada de planta baja", 10.5, ROJO)

# ---- C2 : seccion auxiliar
CSX, CSY = 740.0, 736.0
H_SOP = 3.10      # altura libre minima de planta baja, art. 3.2.10.a
FONDO_C = 12.0
FORJ = 8.0
N_PL, H_PL = 2, 3.0


def CS(x, y):
    return (CSX + x * SC, CSY - y * SC)


txt(620, 586, "SECCI&#211;N AUXILIAR (solo para el apdo. b)", 12.5, NEGRO,
    weight="bold")

line(CS(-2, 0)[0], CSY, CS(FONDO_C + 1, 0)[0], CSY, NEGRO, 2)
x_h = CS(-2, 0)[0]
while x_h < CS(FONDO_C + 0.4, 0)[0]:
    line(x_h + 10, CSY, x_h, CSY + 10, GRIS, 1)
    x_h += 24

y_forj = CS(0, H_SOP)[1]
x_cerr = CS(PILAR + SOP, 0)[0]

# forjado de planta primera: vuela sobre el soportal hasta la alineacion
rect(CS(0, 0)[0], y_forj - FORJ, FONDO_C * SC, FORJ, FORJADO, NEGRO, 0.8)
# plantas 1a y superiores, retranqueadas
rect(x_cerr, y_forj - FORJ - N_PL * H_PL * SC,
     CS(FONDO_C, 0)[0] - x_cerr, N_PL * H_PL * SC, EDIF, NEGRO, 1.5)
rect(x_cerr, y_forj - FORJ - H_PL * SC, CS(FONDO_C, 0)[0] - x_cerr, 6,
     FORJADO, NEGRO, 0.8)
txt((x_cerr + CS(FONDO_C, 0)[0]) / 2.0, y_forj - FORJ - N_PL * H_PL * SC + 32,
    "plantas 1&#170; y superiores", 11.5, "#8a8a80", anchor="middle")

rect(CS(0, 0)[0], y_forj - FORJ, PILAR * SC, CSY - (y_forj - FORJ), OCRE,
     NEGRO, 1)
rect(x_cerr, y_forj - FORJ, MURO * SC, CSY - (y_forj - FORJ), FORJADO,
     NEGRO, 1)
txt(CS(1.9, 0)[0], CSY - 40, "SOPORTAL", 9.5, OCRE_T, anchor="middle",
    weight="bold")

line(CS(0, 0)[0], CSY + 14, CS(0, 0)[0], y_forj - FORJ - 40, ROJO, 1.2,
     dash="5,4")
txt(CS(0, 0)[0] - 6, y_forj - FORJ - 44, "alineaci&#243;n oficial", 10.5,
    ROJO, anchor="end")

dimh(CS(PILAR, 0)[0], CS(PILAR + SOP, 0)[0], CSY - 12, "3,00 m", fs=12.5)
dimv(CSY, y_forj - FORJ, CS(-1.1, 0)[0], "3,10 m", fs=12)

txt(30, 768, "ancho interior libre = 3,00 m &#8805; 3,00 m (300 cm, art. "
             "6.10.7) &#183; CUMPLE en el l&#237;mite", 12.5, VERDE)
txt(30, 786, "el soportal ocupa la alineaci&#243;n en planta baja; el "
             "cerramiento queda 3,00 m por detr&#225;s", 12.5, VERDE)
txt(620, 768, "h &#8805; 3,10 m = altura libre de planta baja (art. "
              "3.2.10.a) &#183; CUMPLE en el l&#237;mite", 11, VERDE)
txt(620, 786, "retranqueo de plantas 1&#170;+ no acotado por el "
              "art&#237;culo", 11, ROJO)
add('</g>')

# ============================================== bloque de criterio tecnico
line(30, 808, 990, 808, "#d0d0cc", 1)
txt(30, 828, "REQUIERE CRITERIO T&#201;CNICO", 12, ROJO, weight="bold")
crit = [
    "L (longitud total de cada lindero o frente) no consta en el "
    "art&#237;culo: se toma del plano de ordenaci&#243;n o de la ficha del "
    "&#225;rea de movimiento. Sin L no hay 30% comprobable.",
    "&#171;En toda su altura&#187; no se verifica en planta: obliga a "
    "comprobar el plano de fachada en toda la altura del edificio, no solo "
    "el contorno de la planta baja.",
    "Los dos casos exigen ACTUACI&#211;N POR MANZANA COMPLETA: no valen "
    "para una parcela que ocupa solo un trozo de manzana. Es la "
    "condici&#243;n de aplicaci&#243;n de ambas excepciones.",
    "El art&#237;culo no acota el chafl&#225;n ni el fondo del retranqueo: "
    "solo exige forma sim&#233;trica respecto a la bisectriz y no salir del "
    "&#225;rea de movimiento.",
]
for i, c in enumerate(crit):
    txt(30, 848 + i * 15, "&#183; " + c, 11, "#444")

add('</svg>')
svg = "\n".join(out)

# ============================================================ comprobacion
tol = 1e-6
assert abs((A(A_SEG, 0)[0] - A(0, 0)[0]) / S - 5.00) < tol
assert abs((A(X_B0 + B_SEG, 0)[0] - A(X_B0, 0)[0]) / S - 7.00) < tol
assert abs((A(L1, 0)[0] - A(0, 0)[0]) / S - 40.00) < tol
assert abs((A(0, CHAF)[1] - A(0, FONDO)[1]) / S - L2) < tol
assert abs((A_SEG + B_SEG) - 0.30 * L1) < tol           # caso limite exacto
assert (FONDO - FB2) / L2 >= 0.30                       # frente 2 cumple
assert abs((B(0, 0)[1] - B(0, DESP)[1]) / S - DESP) < tol
assert abs((CP(0, PILAR)[1] - CP(0, PILAR + SOP)[1]) / SC - 3.00) < tol
assert abs((CS(PILAR + SOP, 0)[0] - CS(PILAR, 0)[0]) / SC - 3.00) < tol
# chaflan oficial y chaflan retranqueado, ambos a 45 grados => simetricos
# respecto a la bisectriz del angulo formado por las alineaciones
assert abs((A(L1 + CHAF, CHAF)[1] - A(L1, 0)[1])
           - (A(L1, 0)[0] - A(L1 + CHAF, CHAF)[0])) < tol
assert abs((A(L1 + CHAF, FB2)[1] - A(X_B0 + B_SEG, 0)[1])
           - (A(X_B0 + B_SEG, 0)[0] - A(L1 + CHAF, FB2)[0])) < tol

import xml.dom.minidom
xml.dom.minidom.parseString(svg)      # falla si el SVG no es XML valido

with open("esquema.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print("esquema.svg escrito y comprobado")
