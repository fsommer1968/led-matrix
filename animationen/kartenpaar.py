"""Auf zwei Spielkarten schauen sich Herzkönig und Herzdame sehnsüchtig an, um Mitternacht springen sie heraus und tanzen. Als die Maus kommt, hüpfen sie schnell zurück, doch in der Eile beide in dieselbe Karte."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus, wurf
from _raffen import gerafft
from _stell import zimmer, zu
from _strahlen import strahlen

NAME = "kartenpaar"
TITEL = "Herzkönig und Herzdame"
MODELL = "Opus 5.6"

WAND = (24, 62, 74)
KARTE, KARTE_D, HERZ = (255, 252, 240), (190, 200, 225), (235, 35, 60)
KOENIG = ["y.y.y.", "yyyyyy", ".hkhk.", ".hhhh.", ".bbbb.", "rrbbrr", "rryyrr", "hrrrrh", ".rrrr.", ".d..d."]
DAME = [".y.y..", ".yyyy.", "ahkhka", "ahhhha", "a.mm.a", ".pppp.", "hppppp", "pppwpp", "pppwpp", "pppppp"]
KF = {"y": (255, 190, 30), "h": (246, 204, 170), "k": (24, 16, 44), "b": (150, 90, 50), "r": (220, 40, 60), "d": (60, 50, 110), "a": (150, 80, 40), "m": (220, 40, 70), "p": (230, 70, 170), "w": (255, 220, 240)}
K1, K2, KB = 3, 47, 14                                  # linke Kanten und Breite der beiden Karten
RAUS, TANZ, HOERT, ZURUECK, DRIN, MERKT, ENDE = 56, 72, 146, 158, 172, 196, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(170, 100, 54), dunkel=(104, 58, 32))


def karte(bild, x):
    bild.rechteck(x, 0, KB, 14, KARTE)
    bild.rechteck(x + KB - 1, 0, 1, 14, KARTE_D)
    for hx, hy in ((x + 1, 0), (x + KB - 5, 0)):       # kleine Herzen in den Ecken
        bild.setze(hx, hy, HERZ)
        bild.setze(hx + 2, hy, HERZ)
        bild.rechteck(hx, hy + 1, 3, 1, HERZ)
        bild.setze(hx + 1, hy + 2, HERZ)


def person(bild, x, y, f, zeilen, links=False, froh=False, versatz=0):
    z = list(zeilen)
    if zu(f, 50, 12 + versatz) or froh and (f // 9 + versatz) % 3 == 0:
        z[2] = z[2].replace("k", "h")
    mal(bild, x, y, z, KF, links)


def extra(bild, f, leer):
    # Feuerwerk hinter den Karten
    for t, x, c in ((RAUS - 6, 32, 0), (TANZ + 14, 24, 1), (TANZ + 34, 40, 2), (TANZ + 54, 30, 0)):
        strahlen(bild, f, t, x, 4, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)))[c], 4, WAND, 26)
    karte(bild, K1)
    karte(bild, K2)
    m1, m2 = K1 + 7, K2 + 7
    if f < RAUS:                                        # Sehnsucht: beide beugen sich zueinander
        neigt = round(1.5 * max(0, math.sin((f - 16) * 0.16))) if f > 16 else 0
        person(bild, m1 + neigt, 12, f, KOENIG)
        person(bild, m2 - neigt, 12, f, DAME, links=True, versatz=9)
    elif f < TANZ:                                      # hinaus
        p = weich(f, RAUS, TANZ)
        for zeilen, a, b, links in ((KOENIG, m1, 28, False), (DAME, m2, 36, True)):
            x, y = wurf(p, a, 12, b, 13, 2)
            person(bild, x, y, f, zeilen, links)
    elif f < ZURUECK:                                   # Walzer: Sie umkreisen sich und hüpfen
        u = f - TANZ
        w = u * 0.17 if f < HOERT else (HOERT - TANZ) * 0.17
        ab = 4 * math.cos(w)
        ab = max(3.4, abs(ab)) * (1 if ab >= 0 else -1)
        mitte = 32 + (4 * math.sin(u * 0.07) if f < HOERT else 4 * math.sin((HOERT - TANZ) * 0.07))
        hopp = huepft(f, 1, 6) if f < HOERT else 0
        vorn = [(KOENIG, mitte - ab, ab < 0, 0), (DAME, mitte + ab, ab > 0, 9)]
        for zeilen, x, links, v in vorn:
            person(bild, x, 13 - hopp, f, zeilen, links, froh=f < HOERT, versatz=v)
    elif f < DRIN:                                      # schnell zurück – beide nach links
        p = weich(f, ZURUECK, DRIN)
        w = (HOERT - TANZ) * 0.17
        ab = 4 * math.cos(w)
        ab = max(3.4, abs(ab)) * (1 if ab >= 0 else -1)
        mitte = 32 + 4 * math.sin((HOERT - TANZ) * 0.07)
        for zeilen, a, b, links in ((KOENIG, mitte - ab, m1 - 3.5, True), (DAME, mitte + ab, m1 + 3, True)):
            x, y = wurf(p, a, 13, b, 12, 2)
            person(bild, x, y, f, zeilen, links)
    else:                                               # stocksteif in derselben Karte, dann ein Kuss
        froh = f > MERKT + 20
        person(bild, m1 - 3.5, 12, f, KOENIG, False, froh=froh)
        person(bild, m1 + 3, 12, f, DAME, True, froh=froh, versatz=9)
    # die Maus kommt von rechts, schaut in die leere Karte und wundert sich
    if f >= HOERT:
        if f < MERKT:
            x = 70 - 28 * weich(f, HOERT, DRIN + 6)
            links, geht = True, f < DRIN + 6
        else:
            x, links, geht = 42 - 12 * weich(f, MERKT + 10, MERKT + 24), f > MERKT + 8, MERKT + 10 < f < MERKT + 24
        hopp = huepft(f, 1, 4) if geht else huepft(f, 2, 8) if f > MERKT + 30 else 0
        maus(bild, x, 13 - hopp, f, links=links)


bilder = gerafft(szene("kammer", [], [eff("herz", 26, 24, 32, 6), eff("ausruf", HOERT, 12, 26, 0), eff("frage", MERKT - 6, 18, 41, 2), eff("herz", MERKT + 28, 26, 23, 5)], ende=ENDE, hinten=hinten, extra=extra), 226)
