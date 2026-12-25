"""Bär und Maus stehen unter ihrem großen Schirm im Schneetreiben, da kommt ein Windstoß und klappt ihn um. Nun schneit es ihnen auf den Kopf, und sie schauen traurig drein. Da dreht der Bär den Schirm ganz um und stellt ihn in den Schnee, beide steigen hinein und sausen damit den Hang hinunter."""
import math

from szene import szene
from _form import anteil
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import tanne
from _wunderkammer import schaubaer

NAME = "schirm_wird_schlitten"
TITEL = "Ein Schirm wird Schlitten"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (70, 112, 190), (240, 244, 255), (166, 186, 240)
ROT, GELB, GRIFF = (255, 66, 90), (255, 216, 70), (120, 60, 150)
MX = 30                                                 # Mitte vom Schirm
WIND, KIPPT, TRAURIG, DREHT, STEHT, DRIN, FAHRT, ENDE = 48, 62, 72, 122, 148, 164, 176, 292
WEITEN = (4, 7, 9, 10, 10)                              # halbe Breite vom Dach, von der Spitze an


def schirm(b, x, y, offen=1.0, stiel=6, haken=True):
    """Bunter Schirm, 21 breit: y = oberste Zeile; offen 1 = gewölbt nach oben, 0 = flach, -1 = umgeklappt, die Schüssel zeigt nach oben und der Griff nach unten."""
    x, y = round(x), round(y)
    for k, h in enumerate(WEITEN):
        r = y + 2 + round((k - 2) * offen)
        for dx in range(-h, h + 1):
            b.setze(x + dx, r, ROT if (dx + 10) // 3 % 2 == 0 else GELB)
    if stiel:
        an = y + 3 + round(2 * abs(offen))              # dort beginnt der Stiel unter dem Dach
        b.rechteck(x, an, 1, y + 5 + stiel - an, GRIFF)
        if haken:
            b.setze(x - 1, y + 5 + stiel - 1, GRIFF)


def schuessel(b, x, y):
    """Der Schirm steht auf dem Kopf im Schnee wie eine Schüssel; y = unterste Zeile."""
    x, y = round(x), round(y)
    for k, h in enumerate(WEITEN[:-1] + (10,)):
        for dx in range(-h, h + 1):
            b.setze(x + dx, y - k, ROT if (dx + 10) // 3 % 2 == 0 else GELB)


def mast(b, x, y):
    """Der Stiel ragt aus der Schüssel nach oben, der Griff ist ein Haken."""
    x, y = round(x), round(y)
    b.rechteck(x, y - 10, 1, 7, GRIFF)
    b.setze(x + 1, y - 11, GRIFF)
    b.setze(x + 2, y - 10, GRIFF)


def extra(bild, f, leer):
    neigung = 0.11 * min(1, max(0, (f - FAHRT) / 12)) * (1 if f < ENDE - 34 else max(0, 1 - (f - ENDE + 34) / 12))
    rutscht = f >= FAHRT
    weg = 0 if not rutscht else 1.9 * max(0, min(f, ENDE - 26) - FAHRT) * min(1, (f - FAHRT) / 24)

    def boden(x):
        return 14 + (x - MX) * neigung

    for b, n in ((bild, True), (leer, False)):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):
            y = round(boden(x)) if n else 14
            b.rechteck(x, y, 1, 1, SCHNEE)
            b.rechteck(x, y + 1, 1, 16, SCHNEE_D if y >= 13 else SCHNEE)
    for k in range(8):                                  # Tannen ziehen vorbei
        x = 8 + 37 * k - weg
        if -5 < x < 69 and (rutscht or k < 2):
            if rutscht:                                 # ferne, blasse Tannen, damit sie nicht an den beiden kleben
                tanne(bild, x, round(boden(x)) - 1, (58, 96, 168), False)
            else:
                tanne(bild, (6, 57)[k], 13, (0, 120, 100))
    # der Schirm und wer darunter steht
    oben = f < KIPPT + 8
    y_figur = 13
    drin = f >= STEHT
    if drin:                                            # sie hüpfen hinein
        q = anteil(f, STEHT, DRIN)
        y_figur = 13 - round(3 * q + 1.5 * math.sin(math.pi * q))
    bx, mx = MX - 5, MX + 6
    ruckt = huepft(f, 1, 7) if rutscht and f < ENDE - 26 else 0
    haube = 0
    if TRAURIG + 8 <= f < STEHT:
        haube = 1 if f < TRAURIG + 24 else 2 if f < TRAURIG + 40 else 3
    froh = f >= DRIN
    traurig = TRAURIG + 10 <= f < DREHT
    if drin and f >= STEHT:
        mast(bild, MX, 13 - ruckt)
    if DREHT <= f < STEHT:                              # beide treten zur Seite, während er sich dreht
        q = anteil(f, DREHT, DREHT + 10)
        bx, mx = MX - 5 - 9 * q, MX + 6 + 8 * q
    elif drin:
        q = anteil(f, STEHT, DRIN)
        bx, mx = MX - 14 + 9 * q, MX + 14 - 8 * q
    schaubaer(bild, bx, y_figur - ruckt, f, blick=2 if KIPPT <= f < TRAURIG + 10 else 0, zu_=traurig and f % 36 < 22, haube=haube, froh=froh)
    maus(bild, mx, y_figur - ruckt, f, links=f < DRIN, schal=(130, 236, 130), zu_=traurig and f % 40 < 20)
    if haube:                                           # auch auf der Maus bleibt er liegen
        bild.rechteck(round(mx) - 2, y_figur - 5, 4, 1, (255, 255, 255))
        if haube > 1:
            bild.rechteck(round(mx) - 2, y_figur - 4, 4, 1, (255, 255, 255))
    if f < DREHT:                                       # der Bär hält den Stiel
        bild.rechteck(MX - 2, 10, 2, 2, (190, 114, 54))
    if oben:
        ruck = round(math.sin(f * 1.4)) if f >= WIND else 0
        schirm(bild, MX + ruck, 0, 1 - 2 * anteil(f, KIPPT, KIPPT + 8), stiel=8)
    elif f < DREHT + 8:
        schirm(bild, MX, 0, -1, stiel=8)
    elif f < STEHT:                                     # in der Luft gedreht, dann in den Schnee gestellt
        q = anteil(f, DREHT + 8, STEHT)
        if q < 0.25:                                    # der Stiel klappt von unten nach oben, der Schirm wird kurz flach
            schirm(bild, MX, 0, -1 + 4 * q, stiel=round(8 * (1 - 4 * q)), haken=False)
        elif q < 0.45:
            schirm(bild, MX, 2, 0, stiel=0)
            h = round(4 * (q - 0.25) / 0.2)
            bild.rechteck(MX, 4 - h, 1, h, GRIFF)
        else:
            y = 5 + 8 * (q - 0.45) / 0.55
            schuessel(bild, MX, y)
            mast(bild, MX, y)
    else:
        schuessel(bild, MX, 13 - ruckt)
    # Schneefall; unter dem offenen Schirm bleibt es trocken
    for k in range(20):
        y = (f * 0.45 + 4.7 * k) % 19 - 2
        x = (k * 23 + 5 * (k % 3) + (f * 1.6 if WIND <= f < TRAURIG else 0) - weg * 0.5) % 64
        if oben and abs(x - MX) < 11:
            continue
        if y < round(boden(x)) and not (drin and abs(x - MX) < 14) and not (DREHT <= f and abs(x - MX) < 22):
            if not (abs(x - bx) < 5 and y > y_figur - 8 or abs(x - mx) < 5 and y > y_figur - 6 or abs(x - MX) < 11 and y < 6):
                bild.setze(x, y, (255, 255, 255))
    if WIND <= f < TRAURIG - 2:                         # der Windstoß
        for k, y in enumerate((3, 7, 11)):
            x = (f * 3 + 27 * k) % 88 - 14
            if not MX - 12 < x + 3 < MX + 12:
                bild.rechteck(x, y, 7, 1, (170, 200, 250))
    u = f - STEHT
    if 0 <= u < 12:                                     # beim Hüpfen fallen die Schneehauben ab
        for x0, s in ((MX - 14, -1), (MX + 15, 1)):
            for k in range(4):
                bild.rechteck(round(x0 + s * (2 + k * 1.5 + u * 0.3)), round(6 + 0.6 * u + (k % 2) * 2), 2, 1, (255, 255, 255))
    if rutscht and f < ENDE - 26:                       # Schnee stiebt
        for k in range(5):
            q = (f * 2 + 5 * k) % 16
            x = MX - 9 - q
            bild.setze(x, round(boden(x)) - 1 - k % 3, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
