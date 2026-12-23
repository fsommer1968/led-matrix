"""Es ist Mitternacht, doch der Glocke fällt der Klöppel heraus, und sie bleibt stumm, und die Eule weiß nicht weiter. Da kommt der Specht geflogen und hämmert mit dem Schnabel gegen die Glocke, Schlag für Schlag, und bei jedem blüht eine Rakete auf, und zum Schluss ist ihm so schwindelig, dass Sterne um seinen Kopf kreisen."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import NACHT, draussen, weich
from _flohmarkt import eule, schallwelle
from _form import mal
from _gestalten import huepft
from _raffen import gerafft
from _sammelkiste import specht
from _strahlen import strahlen

NAME = "spechtschlag"
TITEL = "Der Specht schlägt zwölf"
MODELL = "Opus 5.6"

GX, PFOSTEN, SX = 20, 33, 28                            # Glocke, Pfosten, Platz des Spechts
GLOCKE = ["....ggg....", "...ggggg...", "..ghggggg..", "..ghggggg..", "..ghggggg..", ".gghggggdg.", ".gghggggdg.", "ggggggggggg", "ddddddddddd"]
GF = {"g": (255, 200, 50), "h": (255, 246, 190), "d": (206, 124, 30)}
HOLZ, HOLZ_H = (150, 96, 80), (200, 140, 110)
FAELLT, LIEGT, KOMMT, DA, SCHLAG, TAKT, ENDE = 16, 28, 44, 66, 72, 10, 254
FERTIG = SCHLAG + 12 * TAKT
FARBEN = (((255, 235, 240), (255, 70, 110)), ((255, 250, 200), (255, 190, 40)), ((225, 250, 255), (80, 190, 255)), ((235, 255, 225), (100, 230, 110)))
ORTE = ((43, 6), (57, 6))


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def extra(bild, f, leer):
    n = (f - SCHLAG) // TAKT if f >= SCHLAG else -1
    u = (f - SCHLAG) % TAKT if f >= SCHLAG else 0
    schlaegt = 0 <= n < 12
    # bei jedem Schlag eine Rakete, weit weg von den Figuren
    for k in range(12):
        x, y = ORTE[k % 2]
        strahlen(bild, f, SCHLAG + k * TAKT + 1, x, y, FARBEN[k % 4], r=5, grund=NACHT, dauer=19)
    for k in range(2):                                  # und zum Schluss beide zusammen
        strahlen(bild, f, FERTIG + 14 + 4 * k, *ORTE[k], FARBEN[k + 1], r=5, grund=NACHT, dauer=36)
    # das Gestell
    bild.rechteck(8, 0, 28, 1, HOLZ_H)
    bild.rechteck(PFOSTEN, 1, 2, 13, HOLZ)
    bild.rechteck(PFOSTEN, 1, 1, 13, HOLZ_H)
    # die Glocke zuckt bei jedem Schlag
    zuckt = -1 if schlaegt and u < 3 else 1 if schlaegt and 3 <= u < 6 else 0
    if f < FAELLT + 4:                                  # erst läutet sie noch
        zuckt = round(math.sin(f * 0.5))
    mal(bild, GX + 0.5 + zuckt, 9, GLOCKE, GF)
    # der Klöppel fällt heraus und kullert davon
    if f < FAELLT:
        kx, ky = GX - 2 * zuckt, 11
    else:
        p = weich(f, FAELLT, LIEGT)
        kx, ky = GX - 6 * weich(f, FAELLT + 4, LIEGT + 10), 11 + 2 * min(1, p * 2) - abs(round(1.4 * math.sin(p * 6))) * (p < 1)
    bild.rechteck(round(kx) - 1, round(ky) - 1, 3, 2, (226, 150, 60))
    bild.setze(round(kx), round(ky) - 1, (255, 226, 150))
    if schlaegt and u < 6:
        schallwelle(bild, u, GX, 6, rechts=False, r0=7, n=1)
    # die Eule
    froh = f >= FERTIG
    eule(bild, 5, 13 - (huepft(f, 2, 9) if froh else 0), f, froh=froh, weit=FAELLT + 4 <= f < KOMMT, blick=1 if f >= KOMMT else 0)
    if LIEGT <= f < KOMMT + 10:
        frage(bild, 2, 0)
    # der Specht
    if f >= KOMMT:
        p = weich(f, KOMMT, DA)
        x, y = 70 + (SX - 70) * p, 6 + 5 * p + math.sin(f * 0.8) * (1 - p)
        if schlaegt:
            x -= 1 if u < 3 else -1 if u >= 7 else 0
        if f >= FERTIG:
            x += (f // 9) % 2
        specht(bild, x, y, links=True, zu_=schlaegt and u < 3 or froh and (f // 6) % 2)
        if f < DA:                                      # Flügelschlag
            s = (f // 2) % 2
            for k in range(3):
                bild.setze(round(x) + 1 + k, round(y) - 2 - (k if s else -k // 2), (150, 170, 255))
        if froh:
            for k in range(3):                          # Sternchen kreisen um seinen Kopf
                w = f * 0.3 + k * 2 * math.pi / 3
                bild.rechteck(round(SX + 0.5 + 2.6 * math.cos(w)), round(3.4 + 1.2 * math.sin(w)), 2, 1, (255, 230, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
