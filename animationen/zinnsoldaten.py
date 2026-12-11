"""Fünf Zinnsoldaten marschieren im Gleichschritt. Der letzte bleibt bei der kleinen Tänzerin stehen – und schenkt ihr eine Blume."""
from basis import GELB, ROT, WEISS
from szene import eff, szene, zwischen

NAME = "zinnsoldaten"
TITEL = "Die Zinnsoldaten"
MODELL = "Opus 5.5"

A = [".kkk.", ".kkk.", ".hhh.", "grrrg", "rrrrr", ".www.", ".bbb.", ".b.b.", ".s.s."]
B = [".kkk.", ".kkk.", ".hhh.", "grrrg", "rrrrr", ".www.", ".bbb.", "sb.b.", "...s."]
SF = {"k": (60, 60, 90), "h": (214, 173, 143), "g": (255, 200, 0), "r": ROT, "w": WEISS, "b": (0, 70, 230), "s": (90, 60, 40)}
TANZ = [["..bb..", "..hh..", "h.pp.h", ".hpph.", "pppppp", "..h...", "..hh..", "..w..."], ["..bb..", "..hh..", "h.pp..", ".hpphh", "pppppp", "...h..", "..hh..", "...w.."]]
TF = {"b": (255, 170, 0), "h": (224, 180, 150), "p": (255, 70, 160), "w": WEISS}
AB, STOPP, ZURUECK, DA = 30, 84, 104, 146


def rose(bild, x, y):
    bild.rechteck(x, y + 1, 1, 3, (0, 170, 60))
    bild.rechteck(x - 1, y - 1, 3, 2, (255, 30, 60))


def soldat(bild, x, f, laeuft, links=False, hopp=0):
    y = 5 - (f // 5 % 2 if laeuft else hopp)
    bild.figur(round(x), y, B if laeuft and f // 5 % 2 else A, SF, spiegeln=links)


def extra(bild, f, leer):
    for k in range(4):                          # vier marschieren davon
        x = 50 - 9 * k + max(0, f - AB) * 0.62
        if x < 66:
            soldat(bild, x, f, f >= AB)
    # die Tänzerin auf ihrer Spieldose
    bild.rechteck(3, 12, 10, 2, (0, 150, 200))
    bild.rechteck(4, 11, 8, 1, GELB)
    hopp = f // 6 % 2 if f >= DA + 30 else 0
    bild.figur(5, 3 - hopp, TANZ[f // 8 % 2 if f < ZURUECK else 1], TF)
    # der fünfte dreht um
    weit = 14 + (STOPP - AB) * 0.44
    if f < STOPP:
        soldat(bild, 14 + max(0, f - AB) * 0.44, f, f >= AB)
    elif f < ZURUECK:
        soldat(bild, weit, f, False, links=f >= STOPP + 10)
    elif f < DA:
        x = zwischen(f, ZURUECK, DA, weit, 18)
        soldat(bild, x, f, True, links=True)
        rose(bild, round(x) - 2, 5)
    else:
        soldat(bild, 18, f, False, links=True, hopp=hopp)
        if f < DA + 24:
            rose(bild, 16, 5)
        else:
            rose(bild, 11, 4 - hopp)
    if f >= 196:                                # einer schaut nach, wo er bleibt
        soldat(bild, zwischen(f, 196, 214, 66, 52), f, f < 214, links=True)


bilder = szene("kammer", [], [eff("note", 8, 24, 15, 0), eff("note", 46, 24, 15, 0), eff("frage", STOPP + 2, 18, 39, 0), eff("herz", DA + 26, 26, 14, 0), eff("herz", DA + 46, 26, 18, 0), eff("herz", DA + 70, 24, 14, 0), eff("ausruf", 216, 18, 54, 0)], ende=250, extra=extra)
