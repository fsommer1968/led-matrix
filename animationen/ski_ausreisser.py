"""Das Mädchen saust auf zwei langen Skiern den Hang hinab, da holpert es über einen Buckel, und der gelbe Ski löst sich und flitzt allein davon. Auf einem Bein fährt es wackelnd hinterher und erwischt ihn doch nie, bis er unten aufrecht in einem Schneehaufen steckt und ein Vögelchen darauf sitzt und auf sie wartet."""
import math

from szene import szene
from _form import mal, zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import KIND, HAUT, SCHATTEN, SCHNEE, TAG, WEISS, DUNKEL
from _setzkasten import herzchen, tanne
from _stell import zu

NAME = "ski_ausreisser"
TITEL = "Halt, mein Ski!"
MODELL = "Opus 5.6"

ROT, GELB, FERN = (236, 40, 66), (255, 206, 40), (70, 130, 206)
FARBEN = {"w": WEISS, "m": (170, 70, 220), "h": HAUT, "k": DUNKEL, "s": (255, 130, 60), "j": (230, 60, 140), "p": (60, 90, 190), "b": (120, 70, 60), "g": (150, 90, 80)}
BUCKEL, LOS, WEG, NECKT, WEG2, HAUFEN, STEHT, FROH, ENDE = 44, 48, 66, 96, 124, 140, 164, 178, 210
MX = 18


def weit(f):
    """So weit ist die Landschaft schon vorbeigezogen; am Schluss bremst das Mädchen."""
    v = 1.5
    return v * f if f < HAUFEN else v * HAUFEN + v * 14 * (1 - math.exp(-(f - HAUFEN) / 14))


def ski(b, x, y, farbe):
    """Langer Ski von der Seite mit hochgebogener Spitze, 15 breit."""
    x, y = round(x), round(y)
    b.rechteck(x - 7, y, 13, 1, farbe)
    b.setze(x + 6, y - 1, farbe)
    b.setze(x + 7, y - 2, farbe)


def maedchen(b, x, y, f, einbeinig=False, froh=False, rudert=False, mund="", stoecke=True):
    z = list(KIND)
    if zu(f, 54, 12) or froh and (f // 9) % 2:
        z[4], z[5] = ".hhhhhh..", ".hhghghh."
    if einbeinig:                                       # ein Bein ist hochgezogen, grüner Socken
        z[10], z[11] = "..ppppg..".replace("g", "."), "..bb....."
    x, y = round(x), round(y)
    mal(b, x + 0.5, y, z, FARBEN)
    b.rechteck(x - 6, y - 7, 2, 1, (200, 120, 50))      # der Zopf weht
    b.setze(x - 7, y - 6 + (f // 4) % 2, (200, 120, 50))
    if einbeinig:
        b.rechteck(x + 2, y - 2, 3, 1, FARBEN["p"])
        b.rechteck(x + 4, y - 1 - (f // 4) % 2, 2, 2, (90, 220, 120))
    if mund:
        b.rechteck(x + 1, y - 5, 2 if mund == "lacht" else 1, 1, (200, 40, 70))
    if rudert:
        v = (f // 3) % 2
        b.rechteck(x - 6, y - 4 - 2 * v, 2, 1, FARBEN["j"])
        b.rechteck(x + 4, y - 6 + 2 * v, 2, 1, FARBEN["j"])
        b.setze(x - 7, y - 4 - 2 * v, HAUT)
        b.setze(x + 6, y - 6 + 2 * v, HAUT)
    elif stoecke:
        for k in range(6):
            b.setze(x + 4 - k, y - 4 + k // 1 if k < 5 else y, (110, 60, 160))


def landschaft(b, w):
    b.rechteck(0, 0, 64, 12, TAG)
    b.rechteck(0, 12, 64, 4, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    for k in range(5):
        tanne(b, (k * 19 - round(w * 0.6)) % 95 - 14, 11, FERN, False)
    for k in range(5):                                  # Schneewellen vorn zeigen die Fahrt
        b.rechteck(round(k * 17 - w) % 85 - 10, 14, 6, 1, SCHATTEN)


def extra(bild, f, leer):
    w = weit(f)
    landschaft(bild, w)
    landschaft(leer, w)
    # der Buckel huscht unter ihr durch
    bx = MX + 4 - (w - weit(BUCKEL))
    for r, n in enumerate((3, 7, 11)):
        bild.rechteck(round(bx) - n // 2, 11 + r - 1 + 1, n, 1, WEISS)
    hopst = 2 * math.sin(math.pi * (f - BUCKEL) / 10) if BUCKEL <= f < BUCKEL + 10 else 0
    # der Schneehaufen mit dem Ski und dem Vögelchen
    hx = 48 + (weit(ENDE) - w)
    if hx < 75:
        hx = round(hx)
        for r, n in enumerate((5, 9, 13, 15)):
            bild.rechteck(hx - n // 2, 10 + r, n, 1, WEISS if r < 3 else SCHNEE)
        bild.rechteck(hx - 3, 1, 1, 1, GELB)            # aufrecht wie ein Brett, die Spitze oben
        bild.rechteck(hx - 3, 2, 2, 9, GELB)
        bild.rechteck(hx - 3, 6, 2, 2, (90, 50, 120))   # die Bindung
        hop = huepft(f, 2, 6) if f >= STEHT else 0      # daneben wartet ein Vögelchen
        auge = "bbbb" if zu(f, 40, 10) else "bkbb"
        mal(bild, hx + 3, 9 - hop, [".bbb.", "o" + auge, ".rrbb", ".rrb."], {"b": (150, 70, 220), "k": WEISS, "o": (255, 130, 30), "r": (255, 170, 90)})
    # das Mädchen
    if f < LOS:
        ski(bild, MX + 1, 13 - hopst, ROT)
        ski(bild, MX - 2, 12 - hopst, GELB)
        maedchen(bild, MX, 12 - round(hopst), f)
    else:
        x = MX + (wegpunkt(f, ((LOS, 0), (NECKT, 8), (WEG2, 12), (HAUFEN, 6), (STEHT, 14))))
        wackel = round(math.sin(f * 0.5)) if f < STEHT else 0
        froh = f >= FROH
        ski(bild, x + 1, 13, ROT)
        maedchen(bild, x + (wackel if not froh else 0), 12 - (huepft(f, 1, 7) if froh else round(hopst / 2)), f, einbeinig=True, froh=froh, rudert=not froh, mund="lacht" if froh else "o")
        zeichen(bild, f, "ausruf", LOS + 2, 24, 29, 0, (255, 60, 90))
    # der gelbe Ski flitzt voraus, wartet kurz und saust wieder los
    if LOS <= f < HAUFEN:
        sx = wegpunkt(f, ((LOS, MX), (WEG, 48), (NECKT, 45), (NECKT + 10, 40), (WEG2, 80)))
        sy = 13 - (1 if (f // 3) % 2 and f > WEG else 0)
        ski(bild, sx, sy, GELB)
        for k in range(3):
            if f < WEG or f > NECKT + 10:
                bild.rechteck(round(sx) - 11 - 4 * k, 9 + 2 * (k % 2), 3, 1, WEISS)
    if f >= FROH:
        herzchen(bild, 40, 0)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
