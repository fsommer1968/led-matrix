"""Da läuft ein Kind mit einem Schal, der nicht enden will. Und was hängt ganz hinten dran?"""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "endlos_schal"
TITEL = "Der endlose Schal"
MODELL = "Opus 5.5"

SCHAL = [(255, 30, 60), (255, 30, 60), (255, 30, 60), (245, 245, 255), (245, 245, 255), (40, 120, 255), (40, 120, 255), (40, 120, 255), (255, 200, 0), (255, 200, 0)]
LANG = 100
HUND_SITZ = LANG + 12


def extra(bild, f, leer):
    v = 0.86
    kx = round(-8 + f * v)                      # das Kind ganz vorn
    if f < 112:
        z, farben = gestalt("kind_gelb")
        bild.figur(kx, 14 - len(z) - f // 5 % 2, z, farben)
    for n in range(LANG):                       # der Schal
        x = kx - n
        if 0 <= x < 64:
            welle = round(0.6 * ((x + f // 3) // 6 % 2)) if n < LANG - 4 else 0
            c = SCHAL[(n // 1) % len(SCHAL)]
            bild.rechteck(x, 9 + welle, 1, 2, c)
    hx = kx - LANG - 6                          # ein Hund hält sich mit den Zähnen fest
    z, farben = gestalt("hund")
    bild.figur(hx - 7, 14 - len(z), z, farben)
    for k in range(3):
        bild.setze(hx - 10 - k * 3, 13 - (f // 3 + k) % 3, WEISS)
    # und dahinter, am Hundeschwanz, der Schneemann
    z, farben = gestalt("schneemann")
    sx = hx - 22
    bild.figur(sx, 14 - len(z), z, farben)
    bild.rechteck(sx + 9, 10, 7, 1, (255, 30, 60))
    mx = sx - 14
    z, farben = gestalt("maeuschen")
    bild.figur(mx, 14 - len(z) - f // 4 % 2, z, farben)
    bild.rechteck(mx + 7, 11, 8, 1, (40, 120, 255))


bilder = szene("schneefeld", [], [eff("frage", 96, 24, 30, 1), eff("ausruf", 158, 18, 32, 0), eff("herz", 206, 24, 34, 1)], ende=250, extra=extra)
