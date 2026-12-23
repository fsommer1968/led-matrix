"""Damit er Mitternacht nicht vergisst, macht sich der Elefant einen Knoten in den Rüssel, und als es so weit ist, will er trompeten, doch es kommt nichts heraus, er bläst und bläst, und der Rüssel wird vor dem Knoten immer dicker. Da klettert die Maus auf die Kiste und zieht an der Spitze, der Knoten geht auf, und heraus trompetet er das ganze Feuerwerk."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import bogen
from _form import strich
from _fundus import elefant, faden
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "ruesselknoten"
TITEL = "Der Knoten im Rüssel"
MODELL = "Opus 5.6"

HIMMEL = (28, 34, 122)
HAUT, HAUT_D, KNOTEN = (150, 170, 222), (100, 118, 184), (118, 138, 204)
KNOTET, FEST, MITTER, BLAST1, PAUSE, BLAST2, KLETTERT, ZIEHT, AUF, ENDE = 10, 34, 60, 70, 106, 118, 128, 150, 172, 254
EX, UX, UY = 11, 55, 6                                  # Elefant und Kirchturmuhr


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):                              # der Uhrturm
        b.rechteck(UX - 5, 3, 11, 11, (226, 120, 90))
        for k in range(3):
            b.rechteck(UX - 5 + 2 * (2 - k), k, 11 - 4 * (2 - k), 1, (240, 246, 255))
        scheibe(b, UX, UY + 1, 3.4, (255, 250, 220))
    a = -0.5 * (1 - weich(f, 4, MITTER))
    faden(bild, UX, UY + 1, UX + 3 * math.sin(a * 2), UY + 1 - 3 * math.cos(a * 2), (40, 30, 90))
    faden(bild, UX, UY + 1, UX + 2 * math.sin(a * 0.4), UY + 1 - 2 * math.cos(a * 0.4), (230, 60, 90))
    leer.rechteck(UX, UY - 2, 1, 4, (40, 30, 90))


def extra(bild, f, leer):
    # Feuerwerk aus dem Rüssel
    for k, (t, x, y, c) in enumerate(((10, 36, 4, (255, 90, 140)), (20, 44, 4, (120, 220, 255)), (32, 34, 4, (255, 220, 80)), (44, 43, 4, (170, 255, 130)), (56, 35, 4, (255, 140, 230)))):
        t += AUF
        u = f - t + 9
        if 0 <= u < 9:                                  # die Rakete kommt aus der Spitze
            p = u / 9
            bild.rechteck(round(EX + 15 + (x - EX - 15) * p), round(3 + (y - 3) * p), 2, 1, (255, 240, 180))
        strahlen(bild, f, t, x, y, ((255, 250, 210), c), 3, HIMMEL, 28)
    # wie dick der Rüssel vor dem Knoten ist
    dick = 1.5 * weich(f, BLAST1, PAUSE - 6) - 1.1 * weich(f, PAUSE, PAUSE + 8) + 2.6 * weich(f, BLAST2, ZIEHT + 10)
    presst = BLAST1 <= f < PAUSE or BLAST2 <= f < AUF
    zittert = (f // 2) % 2 if presst else 0
    froh = f >= AUF
    if f < KNOTET:
        elefant(bild, EX, 13, f, ((0, 0), (3, 1), (4, 4), (6, 5)))
    elif f < FEST:                                      # er schlingt den Knoten
        w = (f - KNOTET) * 0.42
        r = 3.2 * (1 - (f - KNOTET) / (FEST - KNOTET)) + 1
        p = [(0, 0), (4, 0)] + [(8 + r * math.cos(w + k * 0.8), -1 + r * math.sin(w + k * 0.8)) for k in range(7)]
        elefant(bild, EX, 13, f, p)
    elif f < AUF:
        # Rüssel: Wurzel, dicker Teil, Knoten, Spitze
        h = -1
        wx, wy = elefant(bild, EX + zittert, 13, f, ((0, 0), (4, h)), zu_=presst or FEST + 10 <= f < MITTER - 2 and (f // 9) % 3 > 0)
        kx = wx + 10
        for q in range(9):
            r = 1 + dick * math.sqrt(max(0, 1 - ((q - 4.6) / 4.6) ** 2))
            bild.rechteck(wx + q, round(wy + h * q / 8 - r + 0.5), 1, max(2, round(2 * r)), HAUT)
            if dick > 1 and 2 < q < 8:                  # Glanz auf der prallen Beule
                bild.setze(wx + q, round(wy + h * q / 8 - r + 0.5) + 1, (200, 214, 246))
        # der Knoten und die Spitze
        zug = 2 * weich(f, ZIEHT + 4, AUF) if f >= ZIEHT else 0
        spitze = (kx + 5 + zug, wy - 3)
        strich(bild, [(kx, wy - 1), spitze], HAUT, 2)
        bild.rechteck(kx - 1, wy - 3, 4, 5, KNOTEN)
        bild.rechteck(kx - 1, wy - 3, 4, 1, (180, 196, 240))
        bild.linie(kx - 1, wy + 1, kx + 2, wy - 2, HAUT_D)
        bild.linie(kx - 1, wy - 2, kx + 2, wy + 1, HAUT_D)
        if presst:
            for k in range(2):                          # rote Backe und Schweiß
                bild.rechteck(wx - 1 + zittert, wy, 2, 2, (255, 130, 160))
            tropfen(bild, f, EX + 1, 2, (200, 230, 255), -1)
        if FEST <= f < FEST + 12:
            for k in range(6):
                w = k * math.pi / 3
                if (f // 3 + k) % 2:
                    bild.setze(kx + 0.5 + 5 * math.cos(w), wy - 1 + 4 * math.sin(w), (255, 235, 120))
    else:                                               # Töröö!
        s = (f // 4) % 2
        elefant(bild, EX, 13 - huepft(f, 1, 9), f, ((0, 0), (4, -1), (7, -4)), froh=f > AUF + 10)
        x, y = EX + 14, 3 - huepft(f, 1, 9)
        for k in range(4):                              # Schall aus der Spitze
            if (f // 3 + k) % 2 and f < AUF + 62:
                bild.setze(x + 2 + k, y - 1 - (k + s) % 3, (255, 230, 120))
                bild.setze(x + 3 + k, y + 1 + (k + s) % 2, (255, 150, 90))
    if MITTER <= f < MITTER + 14:                       # Mitternacht!
        ausruf(bild, 45, 0)
    # die Maus mit der Kiste
    kiste = 34
    if f >= PAUSE - 20:
        p = weich(f, PAUSE - 20, KLETTERT - 6)
        kx = 72 - (72 - kiste) * p
        bild.rechteck(round(kx) - 3, 10, 7, 4, (255, 190, 90))
        bild.rechteck(round(kx) - 3, 10, 7, 1, (255, 225, 150))
        bild.rechteck(round(kx), 11, 1, 3, (200, 130, 60))
        if f < KLETTERT - 4:                            # sie schiebt
            maus(bild, kx + 7, 13, f, links=True)
        elif f < KLETTERT + 8:
            maus(bild, *bogen((f - KLETTERT + 4) / 12, kiste + 7, 13, kiste, 9, 2), f, links=True)
        elif f < AUF:
            z = weich(f, ZIEHT, AUF)
            maus(bild, kiste + 1.5 * z, 9, f, links=True)
            if f >= ZIEHT - 4:                          # Pfoten an der Spitze
                bild.rechteck(29, 5, 3, 1, (255, 150, 180))
        elif f < AUF + 14:                              # sie purzelt hinunter
            maus(bild, *bogen((f - AUF) / 14, kiste + 1.5, 9, 43, 13, 2), f, links=True)
        else:
            maus(bild, 43, 13 - huepft(f, 1, 9), f, links=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
