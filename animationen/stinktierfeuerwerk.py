"""Das Stinktier dreht sich um und hebt den Schwanz, da rennen alle Tiere erschrocken davon. Doch heraus sprüht ein prächtiges buntes Feuerwerk, und einer nach dem anderen kommt staunend zurück."""
import math

from szene import blume, eff, gestalt, szene
from _buehne import draussen, weich

NAME = "stinktierfeuerwerk"
TITEL = "Das Stinktierfeuerwerk"
MODELL = "Opus 5.6"

HIMMEL = (16, 30, 100)
S = {"b": (78, 70, 120), "w": (255, 255, 255), "k": (8, 8, 20), "n": (255, 130, 160)}
# Blick nach rechts, der Schwanz ist links
TIER = ["........b.b..", ".......bbwbb.", ".......bwkbbb", ".......bbbbbn", "wwwwwwwbbbbb.", "bbbbbbbbbbb..", "bbbbbbbbbb...", "bbbbbbbbbb...", ".bb....bb...."]
SCHWANZ = ["..bwwb.", ".bbwwbb", ".bbwwbb", ".bbwwbb", "..bwwbb", "..bwwb.", "..bwwb.", "..bwb.."]
LIEGT = [".bbbb.", "bbwwww", "bwwwww", ".bbbb."]
FARBEN = [(255, 80, 90), (255, 215, 60), (110, 240, 130), (110, 210, 255), (255, 130, 230), (255, 160, 60)]
SX = 7
DREHT, HEBT, FLUCHT, SPRUEHT, FREUT, ENDE = 28, 38, 50, 72, 186, 230
GAESTE = [("maus", 31, 130), ("hase", 41, 110), ("fuchs", 50, 150)]   # Name, Platz, Rückkehr


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def stinktier(bild, f):
    y = 5
    if f < DREHT:                                       # noch schaut es freundlich herüber
        bild.figur(SX - 5, 9, LIEGT, S)
        bild.figur(SX, y, TIER, S)
        return
    hoch = weich(f, HEBT, HEBT + 10)
    wackelt = (f // 3) % 2 if HEBT + 10 <= f < SPRUEHT else 0
    if hoch < 0.4:
        bild.figur(SX + 12, 9, [z[::-1] for z in LIEGT], S)
    else:
        n = round(8 * hoch)
        bild.figur(SX + 10 + wackelt, 9 - n + 1, SCHWANZ[:n + 1], S)
    froh = f >= FREUT and (f // 6) % 2
    bild.figur(SX, y - (1 if froh else 0), TIER, S, spiegeln=True)
    if f >= FREUT:
        bild.setze(SX + 2, y + 3 - (1 if froh else 0), (255, 90, 120))


def feuerwerk(bild, f):
    if f < SPRUEHT:
        return
    qx, qy = SX + 14, 2
    for n in range(13):                                 # die Funken schießen heraus
        t = SPRUEHT + 9 * n
        zx, zy = 27 + (n * 13) % 34, 3
        u = f - t
        if 0 <= u < 9:
            for k in range(3):
                p = max(0, u - k) / 9
                bild.setze(qx + (zx - qx) * p, qy + (zy - qy) * p - 1.5 * math.sin(math.pi * p), FARBEN[n % 6] if k else (255, 255, 255))
        blume(bild, f, t + 9, zx, zy, FARBEN[n % 6], 3)
    if f < SPRUEHT + 118:
        for k in range(3):
            v = (f * 0.9 + 2.3 * k) % 8
            bild.setze(qx + v, max(0, qy - 1 + (k - 1) * v * 0.3 + 0.03 * v * v), FARBEN[(k + f // 6) % 6])


def gaeste(bild, f):
    for n, (name, platz, zurueck) in enumerate(GAESTE):
        flucht = FLUCHT + 3 * (2 - n)
        if f < flucht:
            x, art, spiegeln, k = platz, "sitzt", True, 0
            if f >= HEBT + 8:                           # nanu, sie weichen zurück
                x += (f // 2) % 2
        elif f < zurueck:
            x = platz + 1.9 * (f - flucht)
            art, spiegeln, k = "geht", False, (f // 3) % 2
        else:
            x = 66 - (66 - platz) * weich(f, zurueck, zurueck + 26)
            art, spiegeln, k = ("geht", True, (f // 5) % 2) if f < zurueck + 26 else ("sitzt", True, 0)
        if x > 64:
            continue
        if name == "hase" and art == "sitzt":
            art = "steht"
        z, c = gestalt(name, art, k)
        y = 14 - len(z)
        if f >= FREUT and (f // 6 + n) % 2:
            y -= 1
        bild.figur(round(x), y, z, c, spiegeln=spiegeln)


def extra(bild, f, leer):
    feuerwerk(bild, f)
    gaeste(bild, f)
    stinktier(bild, f)


bilder = szene("kammer", [], [eff("ausruf", HEBT + 6, 16, 45, 0), eff("herz", FREUT + 4, 26, 26, 4)], ende=ENDE, hinten=hinten, extra=extra)
