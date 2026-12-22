"""Der Wichtel hat einen Berg Briefe zu bekleben, und der Hund hält ihm vergnügt die Zunge für die Marken hin, da muss er niesen, alle Marken fliegen hoch und bleiben auf ihm kleben. Und nun schaut er selbst wie ein Brief aus dem roten Briefkasten heraus."""
import math

from szene import szene
from _beiwerk import frage, herz
from _buehne import huepft, weich
from _figurinen import bogen, wichtel
from _form import mal
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "briefmarkenhund"
TITEL = "Der Hund als Brief"
MODELL = "Opus 5.6"

WAND, KASTEN, KASTEN_D, GOLD = (30, 84, 100), (226, 36, 48), (150, 18, 40), (255, 210, 60)
HUND = ["..bb.bb...", ".bbwwwbb..", ".bwkwkwb..", ".bwwwwwb..", "..wwnww...", "..wwwww...", ".wwwwwww..", ".wwwwwwwbb", ".ww.www.b."]
HF = {"w": (252, 238, 210), "b": (196, 112, 62), "k": (20, 12, 30), "n": (60, 34, 60)}
MARKEN = ((60, 130, 255), (255, 190, 30), (60, 190, 90), (240, 60, 150), (60, 130, 255), (255, 190, 30), (60, 190, 90))
KLEBT = ((-4, 3), (1, 3), (-2, 0), (-3, 6), (1, 6), (3, 7), (-1, 7))       # Orte auf dem Hund (von oben)
HX, WX, KX = 28, 13, 54                                 # Hund, Wichtel, Briefkasten
BEGINN, TAKT, KITZEL, HATSCHI, KLEBEN, SPRINGT, DRIN, ENDE = 14, 30, 106, 122, 146, 172, 190, 254


def brief(bild, x, y, marke=None):
    x, y = round(x), round(y)
    bild.rechteck(x - 4, y - 2, 8, 5, (250, 250, 255))
    for k in range(3):
        bild.setze(x - 4 + k, y - 2 + k, (150, 170, 220))
        bild.setze(x + 3 - k, y - 2 + k, (150, 170, 220))
    if marke:
        bild.rechteck(x + 1, y - 1, 2, 2, marke)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    kasten(leer, 0)


def kasten(bild, wackelt):
    x = KX - 6 + wackelt
    bild.rechteck(x, 6, 13, 8, KASTEN)
    bild.rechteck(x, 6, 13, 1, KASTEN_D)
    bild.rechteck(x + 2, 9, 9, 3, (255, 250, 240))      # ein weißes Feld mit goldenem Briefumschlag
    for k in range(3):
        bild.setze(x + 3 + k, 9 + k, GOLD)
        bild.setze(x + 9 - k, 9 + k, GOLD)


def hund(bild, x, y, f, zunge=False, nase=False, zu_=False, wedelt=True, unten=None):
    z = list(HUND)
    if zu_ or zu(f, 46, 10):
        z[2] = ".bwwwwwb.."
    if wedelt and (f // 4) % 2:
        z[7], z[6] = ".wwwwwww..", ".wwwwwwwbb"
    if nase:
        z[4] = "..wwnww..."
    y0 = round(y)
    mal(bild, x, y0 if unten is None else y0 - len(z) + unten, z if unten is None else z[:unten], HF)
    kopf = y0 - 8
    if zunge:
        bild.rechteck(round(x) - 1, kopf + 5, 2, 2, (255, 90, 130))


def extra(bild, f, leer):
    # der Berg Briefe links
    runde = (f - BEGINN) // TAKT if f >= BEGINN else -1
    rest = 4 - min(3, max(0, runde + 1)) if f < HATSCHI else 1
    for k in range(rest):
        brief(bild, 4 + (k % 2), 12 - 3 * k)
    niest = HATSCHI <= f < HATSCHI + 10
    wackelt = 0
    if DRIN <= f < DRIN + 8:
        wackelt = (f // 2) % 2
    # der Hund
    if f < SPRINGT:
        kitzelt = KITZEL <= f < HATSCHI
        lecken = 0 <= runde < 3 and 6 <= (f - BEGINN) % TAKT < 14
        y = 13
        if kitzelt and f > KITZEL + 8:                  # holt Luft
            y = 12
        hund(bild, HX + (1 if niest and (f // 2) % 2 else 0), y, f, zunge=lecken or runde >= 0 and f < KITZEL and (f // 6) % 2, zu_=kitzelt and f > KITZEL + 6 or niest, wedelt=f < KITZEL)
        if niest:                                       # hatschi!
            u = f - HATSCHI
            for k in range(7):
                bild.setze(HX - 5 - u - (k % 3) * 2, 9 + (k * 5) % 5 - 2, (220, 240, 255))
    else:
        if f < DRIN:
            x, y = bogen((f - SPRINGT) / (DRIN - SPRINGT), HX, 13, KX, 10, 5)
            hund(bild, x, max(8, y), f)
        else:                                           # nur der Kopf schaut oben heraus
            hund(bild, KX + 0.5 + wackelt, 9 - (huepft(f, 1, 9) if f > DRIN + 14 else 0), f, zunge=(f // 6) % 2 == 0, unten=None, wedelt=False)
    # Marken auf dem Hund
    if f >= HATSCHI:
        for n, (dx, dy) in enumerate(KLEBT):
            if f < SPRINGT:
                ox, oy = HX + dx, 5 + dy
            elif f < DRIN:
                ox, oy = x + dx, max(8, y) - 8 + dy
            else:
                ox, oy = KX + wackelt + dx, 1 + dy - (huepft(f, 1, 9) if f > DRIN + 14 else 0)
                if dy > 4:
                    continue
            u = f - HATSCHI - n
            if u < 0:
                continue
            if u < 22:                                  # wirbeln hoch und kommen auf ihn herunter
                p = u / 22
                sx, sy = 19 + 2 * (n % 3), 9
                mx = sx + (ox - sx) * p + 7 * math.sin(p * math.pi) * (1 if n % 2 else -1)
                my = sy + (oy - sy) * p - 9 * math.sin(p * math.pi)
                bild.rechteck(round(mx), max(0, round(my)), 2, 2, MARKEN[n])
            else:
                bild.rechteck(round(ox), round(oy), 2, 2, MARKEN[n])
    kasten(bild, wackelt)
    # der Wichtel klebt Marke um Marke auf
    froh = f >= DRIN + 8
    wichtel(bild, WX, 13 - (huepft(f, 2, 8) if froh else 0), f, froh=froh)
    if 0 <= runde < 3 and f < KITZEL:
        u = (f - BEGINN) % TAKT
        farbe = MARKEN[runde]
        if u < 18:                                      # der Brief liegt vor ihm bereit
            brief(bild, 20, 12, farbe if u >= 15 else None)
        if u < 15:                                      # Marke zur Zunge und zurück auf den Brief
            p = weich(u, 0, 6) - weich(u, 9, 14)
            bild.rechteck(round(18 + 7 * p), round(9 + 1 * p), 2, 2, farbe)
        elif u >= 18:                                   # der fertige Brief fliegt in den Kasten
            bx, by = bogen((u - 18) / 12, 20, 12, KX, 6, 7)
            if by < 7:
                brief(bild, bx, max(2, by), farbe)
    if KITZEL <= f < HATSCHI and (f // 4) % 2:
        bild.setze(HX - 3, 7, (255, 120, 120))
    if KLEBEN + 4 <= f < SPRINGT - 4:
        frage(bild, 14, 0)
    if f >= DRIN + 16:
        herz(bild, 40, 3 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
