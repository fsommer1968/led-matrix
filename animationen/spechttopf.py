"""Der Specht klopft am Baum, und jedes Mal plumpst dem Hasen darunter der Schnee vom Ast auf den Kopf. Da setzt sich der Hase einen Kochtopf auf, und der Specht findet den Topf viel schöner und trommelt darauf."""
from szene import eff, szene
from _buehne import draussen, weich
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "spechttopf"
TITEL = "Der Specht und der Topf"
MODELL = "Opus 5.6"

HIMMEL = (40, 62, 150)
STAMM, STAMM_D = (170, 104, 56), (124, 72, 40)
WEISS, BLAU = (255, 255, 255), (185, 208, 250)
TOPF, TOPF_H, TOPF_D = (186, 202, 232), (255, 255, 255), (120, 136, 190)
HASE = ["..w..w..", "..w..w..", "..p..p..", ".wwwwww.", ".wkwwkw.", ".wwppww.", "wwwwwwww", ".wwwwww.", ".ww..ww."]
FLACH = ["ww....ww", ".wwwwww.", ".wkwwkw.", ".wwppww.", "wwwwwwww", ".wwwwww.", ".ww..ww."]
HF = {"w": (250, 248, 255), "p": (255, 150, 180), "k": (24, 18, 44)}
SPECHT = ["..rr..", ".rrkoo", ".www..", "bwww..", "bbww..", ".b...."]
PICKT = ["......", "..rr..", ".rrkoo", ".www..", "bbww..", "bb...."]
SF = {"r": (240, 40, 60), "k": (24, 18, 44), "o": (255, 200, 70), "w": (250, 245, 235), "b": (60, 60, 120)}
AST = 4                                                 # Zeile des Asts über dem Hasen
KLOPF = (28, 66, 104)                                   # hier klopft er je zwölf Bilder lang
HOLT, TOPF_AUF, MERKT, TROMMEL, ENDE = 126, 158, 166, 184, 250


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def hoert(f):
    """Schüttelt das Klopfen gerade den Baum?"""
    return any(t <= f < t + 12 for t in KLOPF)


def extra(bild, f, leer):
    wackel = 1 if hoert(f) and (f // 2) % 2 else 0
    orte = (26, 14, 20)
    # wo der Hase steht: Er weicht aus, aber genau unter die nächste Portion
    liegt = 0                                           # Schnee auf dem Kopf
    hx = orte[0]
    for n, t in enumerate(KLOPF):
        if n < 2 and f >= t + 26:
            hx = orte[n] + (orte[n + 1] - orte[n]) * weich(f, t + 26, t + 36)
        if t + 11 <= f < t + 26:
            liegt = 3 if f < t + 20 else 2
    mit_topf = f >= HOLT + 18
    if f >= HOLT:                                       # hinter dem Stamm vorbei hinaus und mit Topf zurück
        hx = 20 + 52 * weich(f, HOLT, HOLT + 17) - 16 * weich(f, HOLT + 19, TOPF_AUF)
    geht = any(t + 26 <= f < t + 36 for t in KLOPF[:2]) or HOLT <= f < TOPF_AUF - 3
    bebt = 1 if f >= TROMMEL and (f // 3) % 4 == 0 else 0
    z = list(FLACH if liegt or mit_topf else HASE)
    y = 13 - (1 if geht and (f // 3) % 2 else 0)
    augen = 2 if len(z) == len(FLACH) else 4
    if liegt or zu(f, 53, 15) or f > TROMMEL + 14 and (f // 12) % 2:
        z[augen] = z[augen].replace("k", "p" if liegt else "w")
    if mit_topf:
        z = z[1:]                                       # die Ohren stecken unter dem Topf
    mal(bild, hx, y, z, HF)
    if liegt:
        bild.rechteck(round(hx) - 3, 7 - liegt, 6, liegt, WEISS)
        bild.rechteck(round(hx) - 4, 7, 8, 1, BLAU)
    if mit_topf:                                        # der Kochtopf sitzt umgedreht auf dem Kopf
        x, o = round(hx), y - 9 + bebt
        bild.rechteck(x - 4, o, 8, 4, TOPF)
        bild.rechteck(x - 4, o + 3, 8, 1, TOPF_D)
        bild.rechteck(x - 3, o, 1, 3, TOPF_H)
        bild.rechteck(x + 4, o + 2, 4, 1, (250, 120, 50))   # der lange Stiel
    # Stamm mit Ast, der Ast reicht über den Hasen
    bild.rechteck(41, 0, 7, 14, STAMM)
    bild.rechteck(46, 0, 2, 14, STAMM_D)
    bild.rechteck(11, AST, 30, 1, STAMM)
    bild.rechteck(26, AST + 1, 15, 1, STAMM)
    # der Schnee auf dem Ast: eine Portion fällt je Klopfen
    for n, sx in enumerate(orte):
        t = KLOPF[n] + 6
        if f < t:
            y = AST - 2 + wackel
            bild.rechteck(sx - 3, y, 7, 2 - wackel, WEISS)
            bild.rechteck(sx - 2, y - 1, 5, 1, WEISS)
        elif f < t + 5:                                 # fällt
            bild.rechteck(sx - 3, round(AST + 1 + 1.6 * (f - t) / 4), 6, 3, WEISS)
    # der Specht klammert rechts am Stamm
    kommt = weich(f, 2, 18)
    x, py = 51 + 16 * (1 - kommt), 9 - 3 * (1 - kommt)
    trommelt = f >= TROMMEL
    pickt = (hoert(f) or trommelt and (f - TROMMEL) % 14 < 9) and (f // 2) % 2
    links = f < MERKT                                   # dann entdeckt er den Topf und dreht sich um
    if not links:
        x = 50
    mal(bild, x - (1 if links else -1) * pickt, py, PICKT if pickt else SPECHT, SF, links=links)
    if f < 18 and (f // 2) % 2:
        bild.rechteck(round(x) - 1, round(py) - 6, 3, 1, SF["b"])


bilder = gerafft(szene("kammer", [], [eff("frage", KLOPF[0] + 14, 12, 36, 7), eff("ausruf", MERKT + 2, 12, 51, 0), eff("note", TROMMEL + 6, 24, 33, 9), eff("note", TROMMEL + 28, 24, 27, 8), eff("note", TROMMEL + 44, 14, 34, 9)], ende=ENDE, hinten=hinten, extra=extra), 236)
