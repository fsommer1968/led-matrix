"""Das Kind fährt mit dem Fahrrad durch den tiefen Schnee, es schlingert in lauter Schlangenlinien und plumpst mitten in den weichen Schneehaufen. Da wirbeln die beiden Ski, die darin steckten, durch die Luft und landen genau unter den Rädern, und nun gleitet es jubelnd und schnurgerade davon."""
import math

from szene import szene
from _form import mal, strich, zeichen
from _gestalten import wurf
from _krimskrams import wegpunkt
from _neubau import DUNKEL, HAUT, SCHNEE, TAG, WEISS
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen, tanne
from _stell import zu

NAME = "fahrrad_schnee"
TITEL = "Das Fahrrad im Schnee"
MODELL = "Opus 5.6"

HUEGEL, SPUR = (206, 222, 255), (90, 120, 225)
RAHMEN, SKI = (24, 60, 200), (255, 116, 20)
JACKE, HOSE, HELM = (236, 40, 66), (30, 160, 110), (255, 206, 50)
STIEFEL = (70, 44, 60)
KF = {"r": JACKE, "h": HAUT, "k": DUNKEL, "z": (150, 90, 80), "m": (150, 40, 70), "w": WEISS}
RUMMS, LANDET1, LANDET2, SCHAUT, HOPST, SITZT, ROLLT, ENDE = 78, 108, 116, 122, 140, 154, 160, 250
HALT, HAUFEN = 34, 54                                    # hier bleibt das Rad stecken, dort liegt der Schneehaufen

KOPF = ["..rwrr..", ".rrwrrr.", ".hhkhkh.", ".hhkhkhh", ".hhhhhh."]


def bahn(x):
    """Die Schlangenlinie, auf der die Räder rollen."""
    return round(13 + 1.45 * math.sin(x * 0.36))


def kopf(b, x, y, f, mund="", schnee=False, links=False):
    """Kopf mit rotem Fahrradhelm, 8 breit und 5 hoch, unterste Zeile y."""
    z = list(KOPF)
    if zu(f, 50, 44):
        z[2] = ".hhhhhh."
    if mund == "o":
        z[4] = ".hhhmmh."
    elif mund == "lacht":
        z[4] = ".hhmmmh."
    mal(b, x, y, z, KF, links)
    if schnee:
        b.rechteck(round(x) - 3, round(y) - 5, 5, 1, WEISS)
        b.rechteck(round(x) - 1, round(y) - 6, 3, 1, WEISS)


def ski(b, x, y):
    """Ein Ski von der Seite unter dem Rad mit der Nabe bei x: lange Sohle auf Zeile y, vorn hochgebogen."""
    b.rechteck(x - 5, y, 9, 1, SKI)
    b.rechteck(x + 4, y - 1, 1, 1, SKI)
    b.rechteck(x + 5, y - 2, 1, 1, SKI)


def arme_hoch(b, x, y):
    """Beide Arme jubelnd in die Höhe, Schultern neben (x, y)."""
    for d in (-1, 1):
        for q in range(3):
            b.rechteck(x + d * (3 + q) - (d < 0), y - q, 2, 1, JACKE)
        b.rechteck(x + d * 6 - (d < 0), y - 4, 2, 2, HAUT)


def fahrrad(b, x, yh, yv, f, dreht=True, fahrer=True, auf_ski=False, mund="", schal=False):
    """Fahrrad nach rechts, 17 breit; yh und yv = unterste Zeile von Hinter- und Vorderrad; mit Fahrer 13 hoch."""
    x, yh, yv = round(x), round(yh), round(yv)
    if auf_ski:                                          # ein Ski unter jedem Rad
        ski(b, x - 6, yh)
        ski(b, x + 6, yv)
        yh, yv = yh - 1, yv - 1
    for hub, y in ((x - 6, yh), (x + 6, yv)):
        q = (f // 3) % 2 if dreht else 0
        z = [".kkk.", "k.s.k", "k.s.k", "k.s.k", ".kkk."] if q else [".kkk.", "k...k", "ksssk", "k...k", ".kkk."]
        mal(b, hub + 0.5, y, z, {"k": DUNKEL, "s": (120, 130, 170)})
    m = round((yh + yv) / 2)
    for p in (((x - 6, yh - 2), (x - 1, m - 2)), ((x - 1, m - 2), (x + 3, m - 5)), ((x - 6, yh - 2), (x - 3, m - 5)), ((x - 3, m - 5), (x + 4, m - 5)), ((x + 4, m - 6), (x + 6, yv - 2))):
        strich(b, p, RAHMEN)
    if not fahrer:
        b.rechteck(x - 4, m - 6, 3, 1, DUNKEL)           # Sattel und Lenker
        b.rechteck(x + 3, m - 7, 3, 1, DUNKEL)
        return
    p = (f // 5) % 2 if dreht else 0
    b.rechteck(x - 3, m - 5, 4, 1, HOSE)                 # Beine: abwechselnd tritt das eine oder das andere
    if p:
        b.rechteck(x, m - 5, 2, 3, HOSE)
        b.rechteck(x, m - 2, 3, 1, STIEFEL)
    else:
        b.rechteck(x - 1, m - 5, 2, 2, HOSE)
        b.rechteck(x + 1, m - 4, 2, 1, HOSE)
        b.rechteck(x + 2, m - 3, 3, 1, STIEFEL)
    b.rechteck(x - 4, m - 7, 5, 1, HELM)                 # gelber Schal, darunter die Jacke
    b.rechteck(x - 4, m - 6, 5, 1, JACKE)
    b.rechteck(x + 1, m - 7, 3, 2, JACKE)
    b.rechteck(x + 4, m - 7, 2, 1, HAUT)
    if schal:                                            # der gelbe Schal flattert im Fahrtwind
        for q in range(7):
            b.rechteck(x - 4 - q, m - 8 + round(0.9 * math.sin(q * 0.9 + f * 0.6)), 1, 2, HELM)
    kopf(b, x - 1, m - 8, f, mund)


def haufen(b, platt, x):
    """Der Schneehaufen, vorher hoch und rund, nachher flach gedrückt; x = Mitte."""
    breiten = (10, 9, 7) if platt else (10, 10, 9, 8, 7, 5, 3)
    for k, w in enumerate(breiten):
        b.rechteck(x - w, 13 - k, 2 * w + 1, 1, HUEGEL)
        b.rechteck(x - w, 13 - k, 2, 1, WEISS)


def buehne(e, s):
    """Himmel, Schnee und Tannen; s = so viele Spalten ist die Fahrt schon gegangen."""
    e.rechteck(0, 0, 64, 10, TAG)
    e.rechteck(0, 10, 64, 6, SCHNEE)
    for x in (5, 16, 84, 108, 170):
        tanne(e, x - s, 10)


def extra(bild, f, leer):
    buehne(leer, 0)
    haufen(leer, False, HAUFEN)
    b = bild
    # nach dem Aufsteigen fährt der Blick mit: Tannen, Haufen und alte Spur bleiben zurück
    s = round(wegpunkt(f, ((ROLLT, 0), (ROLLT + 24, 22)))) if f < ROLLT + 24 else round(22 + 1.35 * (f - ROLLT - 24))
    buehne(b, s)
    x1 = -12 + (HALT + 12) * min(1, f / RUMMS)
    for x in range(0, round(x1) - 5):                    # die Schlangenlinie im Schnee
        b.setze(x - s, bahn(x), SPUR)
    if s:                                                # dahinter die neue Spur, schnurgerade
        b.rechteck(max(0, HALT - 10 - s), 15, HALT - 10 - max(0, HALT - 10 - s), 1, SPUR)
    haufen(b, f >= RUMMS + 3, HAUFEN - s)
    if f < RUMMS + 1:                                    # die beiden Ski stecken im Haufen, mit Bindung und gebogener Spitze
        for x, tief in ((47, 9), (51, 8)):
            b.rechteck(x, 2, 2, tief - 1, SKI)
            b.rechteck(x - 1, 1, 2, 1, SKI)
            b.rechteck(x, 5, 2, 1, WEISS)
    # die Ski schießen aus dem Schnee nach oben hinaus und schweben hinter dem Rad wieder herunter
    for x0, ziel, t in ((47, HALT - 6, LANDET1), (51, HALT + 6, LANDET2)):
        if RUMMS + 1 <= f < RUMMS + 6:
            u = f - RUMMS
            b.rechteck(x0, 2 - 3 * u, 2, 9, SKI)
            b.rechteck(x0, 5 - 3 * u, 2, 1, WEISS)
        elif t - 18 <= f < t:
            p = (f - t + 18) / 18
            ski(b, ziel + round(2 * math.sin(f * 0.35) * (1 - p)), round(-2 + 17 * p))
    # das Kind auf dem Rad schlingert heran
    if f < RUMMS:
        fahrrad(b, x1, bahn(x1 - 6), bahn(x1 + 6), f, mund="o" if (f // 12) % 2 else "")
    elif f < SITZT:
        hops = 0
        for t in (LANDET1, LANDET2):
            if t <= f < t + 6:
                hops = (1, 2, 2, 2, 1, 1)[f - t]
        if f >= LANDET1:
            ski(b, HALT - 6, 15)
        if f >= LANDET2:
            ski(b, HALT + 6, 15)
        fahrrad(b, HALT, 14 - hops, 14 - hops, f, False, False)
    if RUMMS <= f < RUMMS + 18:                          # der Schnee spritzt
        u = f - RUMMS
        for k in range(8):
            q = -1 if k % 2 else 1
            px = HAUFEN + q * (3 + (0.35 + 0.09 * (k % 4)) * u)
            py = 7 - (0.9 + 0.13 * (k * 3 % 5)) * u + 0.07 * u * u
            if py < 13:
                b.rechteck(round(px), round(py), 1 + k % 3 // 2, 1 + k % 3 // 2, WEISS)
    # das Kind fliegt in den Haufen, sitzt darin, hopst zurück aufs Rad
    if RUMMS <= f < RUMMS + 13:
        x, y = wurf(max(0, f - RUMMS - 3) / 10, HALT - 1, 7, HAUFEN, 8, 2)
        x, y = round(x), round(y)
        b.rechteck(x - 3, y, 5, 1, HELM)
        b.rechteck(x - 3, y + 1, 5, 2, JACKE)
        b.rechteck(x + 2, y + 1, 4, 1, JACKE)            # Arme nach vorn, Beine hinterher
        b.rechteck(x + 6, y + 1, 1, 1, HAUT)
        b.rechteck(x - 7, y + 2, 5, 2, HOSE)
        b.rechteck(x - 9, y + 1, 2, 3, STIEFEL)
        kopf(b, x, max(4, y - 1), f, "o")
    elif RUMMS + 13 <= f < HOPST:                        # es sitzt auf dem Haufen, die Stiefel nach vorn gestreckt
        idee = f >= SCHAUT
        b.rechteck(HAUFEN - 3, 8, 6, 1, HELM)
        b.rechteck(HAUFEN - 3, 9, 6, 3, JACKE)
        b.rechteck(HAUFEN - 7, 11, 6, 2, HOSE)
        b.rechteck(HAUFEN - 9, 10, 2, 3, STIEFEL)
        if idee:
            arme_hoch(b, HAUFEN, 9)
        else:
            for d in (-1, 1):
                b.rechteck(HAUFEN + (3 if d > 0 else -5), 9, 2, 2, JACKE)
                b.rechteck(HAUFEN + (4 if d > 0 else -5), 11, 1, 1, HAUT)
        kopf(b, HAUFEN, 7, f, "lacht" if idee else "o", True, True)
    elif HOPST <= f < SITZT:
        x, y = wurf((f - HOPST) / (SITZT - HOPST), HAUFEN, 7, HALT - 1, 6, 1.5)
        x, y = round(x), max(5, round(y))
        b.rechteck(x - 3, y + 1, 6, 1, HELM)
        b.rechteck(x - 3, y + 2, 6, 2, JACKE)
        arme_hoch(b, x, y + 2)
        b.rechteck(x - 3, y + 4, 2, 2, HOSE)
        b.rechteck(x + 1, y + 4, 2, 2, HOSE)
        b.rechteck(x - 4, y + 6, 3, 1, STIEFEL)
        b.rechteck(x + 1, y + 6, 3, 1, STIEFEL)
        kopf(b, x, y, f, "lacht", links=True)
    # und los, über den platten Haufen hinweg und schnurgerade weiter
    if f >= SITZT:
        def h(q):
            return 15 - round(max(0, 2 - abs(q + s - HAUFEN) * 0.2))
        fahrrad(b, HALT, h(HALT - 6), h(HALT + 6), f, s > 0, auf_ski=True, mund="lacht", schal=f > ROLLT + 6)
    zeichen(b, f, "ausruf", SCHAUT, 16, 44, 0, (230, 40, 60))
    if f >= ROLLT + 58:
        herzchen(b, 48, 1 + (f // 10) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 194)
