"""Die Maus sitzt auf der roten Säule im großen Thermometer und fährt damit auf und ab wie im Aufzug, kommt die Wolke, sinkt sie bis ganz hinunter und bibbert. Da umarmt der Bär die kalte Kugel, und die Säule schießt so schnell hinauf, dass die Maus oben hinausfliegt und auf der Wolke in der Sonne landet."""
from szene import szene
from _allerlei import sonne, wolke
from _beiwerk import ausruf
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import mischen, platzer, zu

NAME = "thermolift"
TITEL = "Der Thermometer-Aufzug"
MODELL = "Opus 5.6"

WARM, KALT = (110, 180, 246), (50, 84, 170)
GLAS, ROT, ROT_H, INNEN = (240, 248, 255), (236, 30, 50), (255, 130, 130), (70, 110, 196)
TX = 22                                                 # Mitte des Thermometers
WOLKE_, TIEF, BAER_, UMARMT, SCHUSS, LANDET, BRILLE, ENDE = 56, 90, 98, 126, 140, 166, 180, 254
BAERS = ["....bb..bb", "...bbbbbbb", "...bbbkbbk", "..bbbbbbnn", "..bbbbbbnk", ".bbbbbbbbb", "bbbbbbbbbb", "bbbbbbbbbb", "bbbboobbbb", ".bbboobbb.", ".bbb..bbb."]
BF = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34)}


def kaelte(f):
    return round(5 * (weich(f, WOLKE_, TIEF) - weich(f, SCHUSS, SCHUSS + 20))) / 5


def hinten(bild, f, leer):
    draussen(bild, leer, WARM)
    bild.rechteck(0, 0, 64, 14, mischen(WARM, KALT, kaelte(f)))


def saeule(f):
    """Oberkante der roten Säule: 5 (warm) bis 9 (kalt)."""
    if f < WOLKE_:
        return 7 + 2 * (weich(f, 10, 24) - 2 * weich(f, 26, 46)) if f < 26 else 9 - 4 * weich(f, 26, 46)
    if f < SCHUSS:
        return 5 + 4 * weich(f, WOLKE_ + 6, TIEF)
    return max(0, 9 - 9 * (f - SCHUSS) / 5)


def extra(bild, f, leer):
    # Sonne und Wolke
    her, fort = weich(f, WOLKE_, WOLKE_ + 26), weich(f, SCHUSS + 2, LANDET - 4)
    sonne(bild, 56, 5, f, strahlt=her < 0.6 or fort > 0.4)
    wx, wy = 74 - 20 * her - 14 * fort, 6 + 3 * fort + (f // 22) % 2
    wolke(bild, wx, wy, f, laune="wuetend" if WOLKE_ + 20 <= f < SCHUSS else "froh", links=True)
    if WOLKE_ + 16 <= f < SCHUSS:                       # aus ihr schneit es
        for k in range(5):
            y = 10 + (f * 0.25 + 3 * k) % 5
            if y < 13.5:
                bild.setze(47 + 3 * k, y, (255, 255, 255))
    # das Thermometer
    oben = saeule(f)
    zittert = (f // 2) % 2 if UMARMT + 4 <= f < SCHUSS else 0
    x = TX + zittert
    bild.rechteck(x - 4, 0, 9, 12, INNEN)
    scheibe(bild, x, 15, 6.5, GLAS)                     # die dicke Kugel ragt halb aus dem Schnee
    scheibe(bild, x, 15, 5.4, ROT)
    o = round(oben)
    bild.rechteck(x - 3, o, 7, 13 - o, ROT)
    bild.rechteck(x - 3, o, 7, 1, ROT_H)
    bild.rechteck(x - 4, 0, 1, 10, GLAS)
    bild.rechteck(x + 4, 0, 1, 10, GLAS)
    for y in (2, 5, 8):                                 # Striche am Glas
        bild.rechteck(x + 5, y, 2, 1, GLAS)
    bild.rechteck(x - 2, 11, 1, 2, ROT_H)
    # die Maus
    if f < SCHUSS + 3:
        friert = TIEF <= f < SCHUSS
        maus(bild, x + (f // 2 % 2 if friert else 0), o - 1, f, zu_=friert and (f // 10) % 2 == 0)
    elif f < LANDET:
        mx, my = bogen((f - SCHUSS - 3) / (LANDET - SCHUSS - 3), TX, 3, 40, 5, 3)
        maus(bild, mx, my, f)
    else:
        my = 5 + (f // 22) % 2 - (huepft(f, 1, 9) if LANDET + 4 < f < BRILLE else 0)
        maus(bild, 40, my, f)
        if f >= BRILLE:                                 # mit Sonnenbrille in der Sonne
            bild.rechteck(40, my - 2, 3, 1, (30, 20, 60))
    if TIEF - 4 <= f < BAER_ + 16:
        ausruf(bild, 13, 0)
    if SCHUSS <= f < SCHUSS + 14:
        platzer(bild, f, SCHUSS, TX, 2, ROT_H, 7, 12)
    # der Bär umarmt die Kugel
    if f >= BAER_:
        bx = -6 + 16 * weich(f, BAER_, UMARMT)
        if f >= LANDET + 6:
            bx = 10 - 2 * weich(f, LANDET + 6, LANDET + 14)
        z = list(BAERS)
        if zu(f, 50, 24) or UMARMT <= f < SCHUSS or f > BRILLE and (f // 10) % 2:
            z[2] = "...bbbnbbn"
        if BAER_ < f < UMARMT and (f // 4) % 2:
            z[-1] = "..bbbbbb.."
        mal(bild, bx, 13, z, BF)
        if UMARMT <= f < LANDET:                        # die Arme um die Kugel
            bild.rechteck(round(bx) + 4, 10, 6, 2, BF["b"])
            bild.setze(round(bx) + 10, 11, BF["b"])
        if f > BRILLE:
            herzen(bild, f, BRILLE + 4, ((15, 2), (52, 11)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
