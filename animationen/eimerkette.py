"""In der Silvesternacht fallen auf einmal die Sterne vom Himmel und liegen auf einem Haufen im Schnee. Da bilden alle eine Eimerkette, der Eimer wandert von Pfote zu Pfote, und der Elefant schleudert Stern für Stern mit dem Rüssel zurück an den Himmel, bis alle wieder funkeln."""
import math

from szene import szene
from _buehne import draussen, weich
from _figurinen import bogen, stern
from _fundus import elefant
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _spielkiste import haeschen

NAME = "eimerkette"
TITEL = "Die Eimerkette für die Sterne"
MODELL = "Opus 5.6"

MX, HX, BX, EX = 13, 26, 38, 56                         # Maus, Hase, kleiner Bär, Elefant
ORTE = (18, 18, 31, 44)                                 # hier hält der Eimer
HAUFEN = ((1, 12), (5, 12), (3, 9), (7, 9), (5, 6))
HIMMEL = ((37, 1), (21, 2), (30, 3), (5, 2), (13, 4))   # da gehören sie hin
FAELLT, START, TAKT, ENDE = 8, 40, 38, 254              # fünf Runden zu je 38 Bildern, die letzte ohne Rückweg
RUNDEN = 5
FERTIG = START + TAKT * RUNDEN - 6                      # 224


def hinten(bild, f, leer):
    draussen(bild, leer)


def eimerort(v):
    """Spalte des Eimers und ob der Stern noch darin liegt; v = Bilder seit Beginn der Runde."""
    x = ORTE[0]
    for k, t in enumerate((3, 9, 15)):
        x += (ORTE[k + 1] - ORTE[k]) * weich(v, t, t + 5)
    x -= (ORTE[3] - ORTE[0]) * weich(v, 25, 35)         # leer geht es zurück
    return x


def extra(bild, f, leer):
    n, v = divmod(f - START, TAKT) if f >= START else (-1, 0)
    glanz = None                                        # hier leuchtet ein Stern aus dem Eimer
    fertig = f >= FERTIG
    # die Sterne: am Himmel, im Haufen, im Eimer, im Flug
    for k in range(5):
        hx, hy = HIMMEL[k]
        lx, ly = HAUFEN[k]
        weggenommen = START + TAKT * (4 - k)            # von oben wird abgetragen
        wurf = weggenommen + 26
        if f < FAELLT + 3 * k:
            stern(bild, hx, hy, gross=False)
        elif f < FAELLT + 3 * k + 14:                   # herunter vom Himmel
            p = (f - FAELLT - 3 * k) / 14
            stern(bild, hx + (lx - hx) * math.sin(math.pi / 2 * p), hy + (ly - hy) * p ** 3, gross=False)
        elif f < weggenommen:
            stern(bild, lx, ly, gross=False, farbe=(230, 180, 60) if (f // 9 + k) % 3 else (255, 220, 70))
        elif f < wurf:
            u = f - weggenommen
            x = eimerort(u)
            if u < 8:                                   # über die Maus hinweg in den Eimer
                x, y = bogen(u / 8, lx, ly, x, 9, 4.0 if ly > 10 else 2.4)
            else:
                y = 10 - (1 if any(t <= u < t + 5 for t in (9, 15)) else 0)
                if u > 19:                              # im Griff des Rüssels
                    x, y = 45, 8 - 5 * weich(u, 21, 26)
            if u < 8 or u > 19:
                stern(bild, x, y, gross=False)
            else:
                glanz = round(x), y
        else:
            q = weich(f, wurf, wurf + 12)
            y = 3 + (hy - 3) * q - 1.2 * math.sin(math.pi * q)
            hell = q < 1 or (f // 10 + k) % 4
            stern(bild, 45 + (hx - 45) * q, max(1, y), gross=False, farbe=(255, 220, 70) if hell else (200, 150, 50))
    # der Eimer
    u = v if 0 <= n < RUNDEN else 0
    ex = eimerort(u)
    letzte = n >= RUNDEN - 1 and u > 25 or n >= RUNDEN
    ex = ORTE[3] if letzte else ex
    # die Kette
    ab = lambda t: 1 if 0 <= n < RUNDEN and t <= u < t + 5 else 0  # noqa: E731
    froh = fertig
    maus(bild, MX, 13 - (huepft(f, 2, 8) if froh else ab(0)), f, zu_=froh and (f // 9) % 2)
    haeschen(bild, HX, 13 - (huepft(f + 3, 2, 8) if froh else ab(9)), f, froh=froh, versatz=9)
    baerchen(bild, BX, 13 - (huepft(f + 6, 2, 8) if froh else ab(15)), f, froh=froh)
    if 0 <= n < RUNDEN and 17 <= u < 21:                # der Rüssel greift in den Eimer
        q = weich(u, 17, 21)
        ruessel = [(0, 0), (2, 0), (3 + q, 1 + q)]
    elif 0 <= n < RUNDEN and 21 <= u < 34:              # und schleudert den Stern hinauf
        q = weich(u, 21, 26) * (1 - weich(u, 29, 34))
        ruessel = [(0, 0), (2, 0), (3, 1 - 4 * q)]
    elif froh:
        ruessel = [(0, 0), (2, -1), (4, -4)]
    else:
        ruessel = [(0, 0), (1, 2), (1, 5)]
    # vor ihren Bäuchen wandert der Eimer von Pfote zu Pfote
    zieht = any(t <= u < t + 5 for t in (9, 15)) or 24 < u < 36
    x = round(ex)
    bild.rechteck(x - 2, 11, 5, 1, (190, 230, 255) if not glanz else (255, 225, 90))
    bild.rechteck(x - 2, 12, 5, 1, (70, 150, 255))
    bild.rechteck(x - 1, 13, 3, 1, (70, 150, 255))
    if glanz and not zieht:
        bild.rechteck(x, 9, 1, 2, (255, 240, 160))
    elefant(bild, EX, 13, f, ruessel, links=True, froh=froh)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
