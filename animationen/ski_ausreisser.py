"""Das Mädchen saust auf zwei langen Skiern den Hang hinab, da holpert es über einen Buckel, und der gelbe Ski löst sich und flitzt allein davon. Auf einem Bein fährt es wackelnd hinterher und erwischt ihn doch nie, bis er unten aufrecht in einem Schneehaufen steckt und wartet, und schon saust sie wieder auf zwei Skiern weiter."""
import math

from szene import szene
from _form import mal, zeichen
from _krimskrams import wegpunkt
from _neubau import KIND, HAUT, SCHATTEN, SCHNEE, TAG, WEISS, DUNKEL
from _setzkasten import herzchen, tanne
from _stell import zu

NAME = "ski_ausreisser"
TITEL = "Halt, mein Ski!"
MODELL = "Opus 5.6"

ROT, GELB, FERN = (236, 40, 66), (255, 206, 40), (70, 130, 206)
FARBEN = {"w": WEISS, "m": (170, 70, 220), "h": HAUT, "k": DUNKEL, "s": (255, 130, 60), "j": (230, 60, 140), "p": (60, 90, 190), "b": (120, 70, 60), "g": (150, 90, 80)}
BUCKEL, LOS, WEG, NECKT, WEG2, HAUFEN, STEHT, KIPPT, FROH, ENDE = 44, 48, 66, 96, 124, 128, 152, 164, 172, 214
MX = 18


def weit(f):
    """So weit ist die Landschaft schon vorbeigezogen; am Schluss bremst das Mädchen."""
    v = 1.5
    w = v * f if f < HAUFEN else v * HAUFEN + v * 14 * (1 - math.exp(-(f - HAUFEN) / 14))
    return w + (0.02 * (f - FROH - 6) ** 2 if f > FROH + 6 else 0)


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
    hx = 48 + (weit(FROH) - w)
    if -12 < hx < 75:
        hx = round(hx)
        for r, n in enumerate((5, 9, 13, 15)):
            bild.rechteck(hx - n // 2, 10 + r, n, 1, WEISS if r < 3 else SCHNEE)
        if f < KIPPT:
            wackelt = round(math.sin(f * 0.6)) if STEHT <= f else 0
            bild.setze(hx - 2 + wackelt, 0, GELB)       # aufrecht wie ein Brett, oben die gebogene Spitze
            bild.setze(hx - 3 + wackelt, 1, GELB)
            bild.rechteck(hx - 4 + wackelt, 2, 1, 4, GELB)
            bild.rechteck(hx - 4, 6, 1, 5, GELB)
            bild.rechteck(hx - 5, 7, 2, 2, (90, 50, 120))   # die Bindung
        elif f < KIPPT + 4:                             # sie zieht ihn heraus, er fällt vor ihre Füße
            for k in range(12):
                bild.setze(hx - 4 - k, 10 - k // 2 + (f - KIPPT), GELB)
    # das Mädchen
    if f < LOS:
        ski(bild, MX + 1, 13 - hopst, ROT)
        ski(bild, MX - 2, 12 - hopst, GELB)
        maedchen(bild, MX, 12 - round(hopst), f)
    else:
        x = MX + (wegpunkt(f, ((LOS, 0), (NECKT, 8), (WEG2, 12), (HAUFEN, 6), (STEHT, 17), (KIPPT, 17), (FROH + 10, 12))))
        wackel = round(math.sin(f * 0.5)) if f < STEHT else 0
        froh = f >= FROH
        ski(bild, x + 1, 13, ROT)
        if f >= KIPPT + 4:                              # beide Skier sind wieder dran
            ski(bild, x - 2, 12, GELB)
        maedchen(bild, x + (wackel if not froh else 0), 12 - (0 if froh else round(hopst / 2)), f, einbeinig=f < KIPPT + 4, froh=froh, rudert=f < KIPPT + 4, mund="lacht" if froh else "o")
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
        herzchen(bild, 44, 0)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
