"""Die Maus spielt auf der Geige so schön, dass der Kater eine Gänsehaut bekommt, erst ein paar weiße Federn, dann immer mehr, und auf einmal ist er eine Gans. Dem Bären geht es genauso, und nun schnattern zwei dicke Gänse mit Katzen- und Bärenohren im Takt, bis das Lied zu Ende ist und alle Federn wie Schnee davonfliegen."""
import math

from szene import szene
from _beiwerk import baer
from _buehne import huepft, weich
from _form import mal
from _fundus import ebene
from _gestalten import maus
from _manege import GANS, note
from _raffen import gerafft
from _stell import zimmer
from _truhe import katersitzt
from _zutaten import puff

NAME = "gaensehaut"
TITEL = "Eine richtige Gänsehaut"
MODELL = "Opus 5.6"

WAND = (70, 48, 132)
FEDER, FEDER_D = (255, 255, 255), (196, 206, 244)
GF = {"y": FEDER, "k": (24, 16, 40), "o": (255, 150, 30)}
OHREN = (((255, 140, 40), (255, 170, 90)), ((190, 114, 54), (235, 180, 115)))
SPIELT, STUFEN_K, GANS_K, STUFEN_B, GANS_B, AUS, WEG, ENDE = 18, (40, 54, 68), 82, (96, 108, 120), 132, 200, 206, 254
KX, BX = 33, 52
NOTEN = ((255, 225, 90), (120, 230, 255), (255, 130, 190))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (214, 130, 84), (130, 84, 60))


def geige(b, x, y, f, spielt):
    """Kleine Geige vor der Maus, der Bogen streicht darüber."""
    x, y = round(x), round(y)
    b.rechteck(x + 3, y - 3, 3, 2, (240, 130, 50))
    b.setze(x + 4, y - 2, (120, 50, 30))
    b.rechteck(x + 6, y - 4, 2, 1, (160, 80, 40))
    d = round(1.6 * math.sin(f * 0.45)) if spielt else 0
    for k in range(5):
        b.setze(x + 3 + d + k // 2, y - 6 + k, (255, 250, 230))


def federn(b, zeichne, p, saat):
    """Zeichnet eine Figur und ersetzt den Anteil p ihrer Bildpunkte durch weiße Federn."""
    e = ebene()
    zeichne(e)
    for y, z in enumerate(e.px):
        for x, c in enumerate(z):
            if c is None:
                continue
            h = (x * x * 31 + y * y * 17 + x * y * 7 + 13 * x + saat) % 101 / 101
            if h < p and sum(c) > 120:
                c = FEDER if (x + y) % 3 else FEDER_D
            b.setze(x, y, c)


def gans(b, x, y, f, art):
    """Weiße Gans mit den Ohren des Tiers, das in ihr steckt; schaut nach links."""
    z = list(GANS)
    takt = (f // 5 + art) % 2
    if takt:                                            # der Schnabel geht auf
        z[1], z[2] = "......ykyo", "......yyy."
        z[3] = ".......yyo"
    if (f // 5) % 2:
        z[4], z[5] = "yy....yyy.", ".yyyyyyyy."
    mal(b, x, y, z, GF, links=True)
    x0 = round(x - 5)
    oben = round(y) - 8
    c, h = OHREN[art]
    for q in (1, 3) if art == 0 else (0, 3):            # Ohren über dem Kopf
        b.setze(x0 + q, oben - 1, c)
        if art == 0:
            b.setze(x0 + q, oben, c)
        else:
            b.setze(x0 + q, oben, h)
    fl = takt
    for k in range(3):                                  # der Flügel schlägt
        b.rechteck(x0 + 3 + k, round(y) - 4 + (k // 2) - 2 * fl, 2, 2, FEDER_D)


def extra(bild, f, leer):
    spielt = SPIELT <= f < AUS
    mx = 7
    if f < SPIELT:
        mx = -7 + 14 * weich(f, 0, SPIELT - 2)
    maus(bild, mx, 13 - (huepft(f, 1, 9) if spielt else huepft(f, 2, 8) if f > WEG + 16 else 0), f, zu_=spielt and (f // 16) % 3 == 1)
    geige(bild, mx, 13, f, spielt)
    # Noten fliegen zu den Zuhörern
    if spielt:
        for k in range(2):
            u = f - SPIELT - 20 * k
            if u >= 0 and u % 40 < 37:
                note(bild, 14 + 11 * (u % 40) / 40, 5 - 4 * (u % 40) / 40, NOTEN[(k + 2 * (u // 40)) % 3])
    # Kater und Bär, erst mit Fell, dann mit Federn
    for art, (x, stufen, wann) in enumerate(((KX, STUFEN_K, GANS_K), (BX, STUFEN_B, GANS_B))):
        if wann <= f < WEG + 6 * art:
            gans(bild, x, 13 - huepft(f + 5 * art, 1, 9), f, art)
            if art and f > GANS_B + 10 and (f // 10) % 2 and f < AUS:
                note(bild, x - 10, 1, FEDER)
        else:
            p = (0, 0.12, 0.3, 0.55)[sum(f >= t for t in stufen)] if f < wann else 0
            zittert = 1 if any(0 <= f - t < 8 and (f // 2) % 2 for t in stufen) else 0
            froh = f >= WEG
            if art == 0:
                federn(bild, lambda e: katersitzt(e, x + zittert, 13, f, augen="zu" if f < stufen[0] and spielt and (f // 20) % 2 else "weit" if wann - 14 < f < wann else "auf"), p, 3)
            else:
                federn(bild, lambda e: baer(e, x + zittert, 13, f, froh=froh and f > WEG + 20, schreck=wann - 12 < f < wann), p, 8)
        for t in (wann, WEG + 6 * art):
            puff(bild, x, 8, f - t, 12, FEDER, r=7)
    # zuletzt schweben die Federn wie Schnee herunter
    for k in range(11):
        u = f - WEG - 5 - 2 * (k % 4)
        if 0 <= u:
            x = 26 + 3.4 * k + 1.6 * math.sin(u * 0.2 + k)
            y = min(13, 1 + (k * 5) % 6 + u * 0.27)
            if y < 13:
                bild.setze(x, y, FEDER)
                bild.setze(x + 1, y - (1 if math.sin(u * 0.2 + k) > 0 else 0), FEDER_D)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
