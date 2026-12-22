"""Im Schnee entstehen ganz von allein Fußspuren, und der Hund schaut ratlos ins Leere, da fängt es an zu schneien, die Flocken bleiben auf etwas Unsichtbarem liegen, und ein kleines rundes Wesen steht da und winkt. Das Kind schenkt ihm seine Mütze, es schüttelt sich, und nur noch die Mütze hüpft vergnügt neben ihnen her."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, weich
from _figurinen import KIND, KINDF, bogen
from _form import mal
from _raffen import gerafft
from _stell import stell, zu

NAME = "spurenfreund"
TITEL = "Der unsichtbare Freund"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D, SPUR = (44, 78, 172), (236, 242, 255), (176, 192, 236), (112, 134, 206)
WESEN = ["..wwwwww..", ".wwwwwwww.", "wwwwwwwwww", "wwkwwwwkww", "wwkwwwwkww", "wwwwrrwwww", "wwwwwwwwww", "wwwwwwwwww", ".wwwwwwww.", ".www..www."]
WF = {"w": (250, 252, 255), "k": (40, 50, 120), "r": (255, 120, 150)}
MUETZE = ["...w...", "..rrr..", ".rrrrr.", "wwwwwww"]
MF = {"w": (255, 255, 255), "r": (240, 50, 70)}
BARHAUPT = ["......", ".oooo.", "oooooo", "ohkhkh"] + KIND[4:]
WX = 31                                                 # hier bleibt es stehen
STEHT, SCHNEIT, SICHTBAR, KOMMT, WIRFT, SITZT, SCHUETTELT, WEG, LOS, ENDE = 50, 70, 118, 122, 150, 164, 176, 190, 204, 254
SPUREN = tuple((4 + 4 * k, 6 + 6 * k) for k in range(8))   # (Ort, Bild)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        b.rechteck(0, 12, 64, 1, SCHNEE)
        b.rechteck(0, 13, 64, 3, SCHNEE_D)
    for k, (x, t) in enumerate(SPUREN):
        if f >= t:
            spur(bild, x, k)
    if f >= LOS:                                        # die Spuren gehen weiter
        for k in range(8):
            x = WX + 4 + 4 * k
            if x < WX - 3 + 44 * weich(f, LOS, ENDE + 6):
                spur(bild, x, k)


def spur(b, x, k):
    b.rechteck(x, 12, 2, 1, SPUR)
    b.rechteck(x, 13 + k % 2, 2, 1, SPUR)


def hund(b, x, y, f, links=True, geht=False, sitzt=False):
    stell(b, "hund", x, y, "geht" if geht else "sitzt" if sitzt else "steht", f // 4, links=links)


def extra(bild, f, leer):
    # die frische Spur sprüht ein wenig Schnee
    for x, t in SPUREN:
        if t <= f < t + 5:
            bild.setze(x - 1, 11 - (f - t) // 2, SCHNEE)
            bild.setze(x + 2, 11 - (f - t) // 2, SCHNEE)
    lauf = 44 * weich(f, LOS, ENDE + 6)
    # der Hund
    if f < LOS:
        x = 54 + 16 * (1 - weich(f, 14, 34))
        hund(bild, x, 11 - (1 if STEHT <= f < SCHNEIT and (f // 5) % 2 else 0), f, geht=14 < f < 34, sitzt=SCHNEIT <= f < WEG)
    else:
        hund(bild, 54 + lauf, 11 - huepft(f, 2, 8), f, links=False, geht=True)
    if STEHT - 6 <= f < SCHNEIT + 6:
        frage(bild, 44, 1)
    # das Wesen wird von oben her sichtbar
    if SCHNEIT + 6 <= f < WEG:
        p = (f - SCHNEIT - 6) / (SICHTBAR - SCHNEIT - 6)
        z = []
        for k, zeile in enumerate(WESEN):
            neu = ""
            for n, c in enumerate(zeile):               # Flocke um Flocke
                wann = k / 13 + ((n * 7 + k * 5) % 10) / 34
                neu += c if c != "." and p >= wann else "."
            z.append(neu)
        if zu(f, 40, 20):
            z[3] = z[3].replace("k", "w")
        schuettelt = (f // 2) % 2 * 2 - 1 if SCHUETTELT <= f < WEG else 0
        weg = f - WEG + 8
        if weg < 0:
            mal(bild, WX + schuettelt, 11, z, WF)
        if SICHTBAR <= f < SCHUETTELT:                  # es winkt
            w = (f // 6) % 2
            bild.rechteck(WX + 5, 6 - w, 2, 2, WF["w"])
            bild.rechteck(WX + 6, 4 - w, 2, 2, WF["w"])
    if WEG - 8 <= f < WEG + 8:                          # aller Schnee fliegt davon
        u = f - WEG + 8
        for k in range(14):
            w = k * math.pi / 7
            r = 4 + u * 0.7
            bild.rechteck(round(WX + r * math.cos(w)), round(6 + r * 0.6 * math.sin(w)), 1 + k % 2, 1, WF["w"])
    # die Mütze
    kx = -8 + 20 * weich(f, KOMMT, WIRFT - 10)
    if WIRFT <= f:
        if f < SITZT:
            mx, my = bogen((f - WIRFT) / (SITZT - WIRFT), kx, 6, WX, 2, 1.5)
        elif f < LOS:
            mx, my = WX + ((f // 2) % 2 * 2 - 1 if SCHUETTELT <= f < WEG else 0), 2 if f < WEG else 3
            if f >= WEG:
                my -= huepft(f, 1, 7) - 1
        else:
            mx, my = WX + lauf, 4 - huepft(f, 2, 7)
        mal(bild, mx + 0.5, max(3, my), MUETZE, MF)
    # das Kind
    if f >= KOMMT:
        x = kx + (44 * weich(f, LOS, ENDE + 6) if f >= LOS else 0)
        geht = f < WIRFT - 10 or f >= LOS
        z = list(KIND if f < WIRFT else BARHAUPT)
        if WIRFT - 6 <= f < WIRFT + 6:
            z[5], z[6] = "bbbbbh", "hbbbb."
        if zu(f, 44, 16) or f >= WEG + 4 and (f // 9) % 2:
            z[3] = z[3].replace("k", "h")
        if geht and (f // 4) % 2:
            z[-1] = "..dd.."
        mal(bild, x, 11 - (huepft(f + 3, 2, 8) if f >= LOS else 0), z, {**KINDF, "o": (150, 84, 40)})
    # die Flocken
    if SCHNEIT <= f < SICHTBAR + 10:
        for k in range(9):
            y = (f * 0.5 + k * 5.3) % 14 - 1
            if y < 12:
                bild.setze((k * 23 + 7) % 64 + round(math.sin(f * 0.1 + k)), y, (255, 255, 255))
    if SICHTBAR - 4 <= f < SICHTBAR + 10:
        ausruf(bild, 45, 1)
    if WEG + 6 <= f < LOS + 30:
        herz(bild, round(WX + 9 + lauf), 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
