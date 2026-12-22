"""Die Bahnschranke geht zu, die roten Lichter blinken, Auto, Kind und Hund warten und warten auf den großen Zug, endlich tutet es. Und vorbei tuckert ganz gemächlich die Maus auf ihrer winzigen Spielzeuglok und zieht eine schlafende Schnecke hinter sich her."""
import math

from szene import szene
from _beiwerk import herz, note
from _buehne import huepft, weich
from _figurinen import KIND, KINDF
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "schrankenmaus"
TITEL = "An der Bahnschranke"
MODELL = "Opus 5.6"

HIMMEL, STRASSE, SCHIENE = (70, 136, 222), (84, 96, 156), (206, 214, 240)
AUTO = ["..rrrrrrr..", ".rcccccccr.", ".rcccccccr.", "rrrrrrrrrrr", "ryyrrrrryyr", "rrrrrrrrrrr", ".kk.....kk."]
AF = {"r": (235, 50, 60), "c": (170, 225, 255), "y": (255, 240, 130), "w": (240, 240, 250), "k": (40, 36, 60)}
HUND = ["oo...oo", "oofffoo", "ofkfkfo", ".ffnff.", "..fff..", ".fffff.", ".fffff.", ".ff.ff."]
HF = {"o": (170, 96, 50), "f": (250, 226, 180), "k": (24, 14, 34), "n": (40, 20, 40)}
LOK = ["......yy..", "gg....yy..", "gggggggggg", "gggggggggg", ".ww..ww.ww"]
LF = {"y": (255, 210, 60), "g": (40, 180, 100), "w": (60, 50, 100)}
MAUSI = [".aa.a.", ".bbbb.", ".bbkba", ".sssb."]
MF = {"a": (255, 130, 165), "b": (196, 200, 226), "k": (16, 12, 30), "s": (255, 200, 60)}
SCHNECKE = [".hhh....", "hhdhh...", "hdhhh.gg", "hhhhhggg", "gggggggg"]
GF = {"h": (255, 150, 70), "d": (180, 80, 40), "g": (190, 220, 110)}
FUSS = 9                                                # hier stehen die Wartenden
STEHER = ((15, "auto"), (32, "kind"), (46, "hund"))
ZU, TUTET, FAEHRT, WEG, AUF, ENDE = 14, 98, 106, 206, 212, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 7, HIMMEL)
        b.rechteck(0, 7, 64, 8, STRASSE)
        b.rechteck(0, 15, 64, 1, SCHIENE)


def balken(b, x, y, lang, winkel, s):
    """Halbe Schranke, rot-weiß geringelt, um winkel (0 = zu, 1 = offen) nach oben geklappt."""
    w = winkel * math.pi / 2
    for k in range(lang):
        b.setze(x + s * k * math.cos(w), y - k * math.sin(w), (225, 35, 55) if (k // 5) % 2 == 0 else (255, 255, 255))


def extra(bild, f, leer):
    # wie viel Schnee ihnen schon auf dem Kopf liegt
    haube = 2 * weich(f, 34, TUTET) if f < AUF + 6 else 0
    fx = -14 + 98 * (f - FAEHRT) / (WEG - FAEHRT) if f >= FAEHRT else -20
    for n, (x, wer) in enumerate(STEHER):
        y = FUSS
        froh = f >= AUF + 4
        if froh:
            y -= huepft(f + 4 * n, 2, 8)
        elif TUTET <= f < TUTET + 8:
            y -= huepft(f - TUTET, 2, 8)
        if wer == "auto":
            z, farben, b = list(AUTO), AF, 7
            if f >= AUF and (f // 5) % 2 or 50 < f < 90 and (f // 8) % 3 == 0:
                farben = {**AF, "y": (255, 255, 230)}
            # am Steuer sitzt die Henne
            mal(bild, x + 0.5, y, z, farben)
            bild.rechteck(x - 1, y - 5, 3, 2, (255, 255, 255))
            bild.setze(x, y - 4, (255, 140, 30))
        elif wer == "kind":
            z, farben, b = list(KIND), KINDF, 5
            if zu(f, 44, 10) or 60 < f < 92 and (f // 12) % 2 or froh and (f // 9) % 2:
                z[3] = ".hhhh."
            elif FAEHRT + 10 < f < WEG:                 # die Augen folgen der Lok
                z[3] = ".khkh." if fx + 4 < x + 4 else ".hkhk."
            mal(bild, x, y, z, farben)
        else:
            z, farben, b = list(HUND), HF, 7
            if zu(f, 38, 22) or 66 < f < 92 or froh and (f // 9) % 2:
                z[2] = "offfffo"
            if froh:
                z[4] = "..frf.."
            mal(bild, x + 0.5, y, z, {**farben, "r": (255, 100, 130)})
        for k in range(round(haube)):
            h = b // 2 - k
            oben = y - {"auto": 7, "kind": 8, "hund": 8}[wer]
            bild.rechteck(x - h - (1 if wer == "kind" else 0), oben - k + (0 if wer == "auto" else 1), 2 * h + 1, 1, (255, 255, 255))
        if AUF + 4 <= f < AUF + 14:                     # der Schnee fällt herunter
            u = f - AUF - 4
            for s in (-1, 1):
                bild.rechteck(round(x + s * (3 + u * 0.4)), 3 + u, 2, 1, (255, 255, 255))
    if 30 <= f < TUTET + 4:                             # es schneit
        for k in range(4):
            yy = (f * 0.4 + k * 4.1) % 13 - 1
            if yy < 7:
                bild.setze((k * 23 + 4) % 64, yy, (255, 255, 255))
    # die Schranke
    w = 1 - weich(f, ZU - 6, ZU + 8) if f < AUF else weich(f, AUF, AUF + 12)
    for x, s in ((3, 1), (60, -1)):
        bild.rechteck(x, 5, 1, 6, (90, 94, 130))
        bild.rechteck(x - 2, 1, 5, 4, (40, 40, 66))
        an = ZU - 10 <= f < AUF and (f // 7) % 2 == (0 if s > 0 else 1)
        bild.rechteck(x - 1, 2, 3, 2, (255, 40, 40) if an else (110, 30, 50))
        balken(bild, x + s, 8, 28, w, s)
    # der Zug
    if TUTET <= f < FAEHRT + 8:
        note(bild, f, 8, 2, (255, 240, 120), 8)
        note(bild, f + 4, 23, 2, (255, 255, 255), 8)
    if FAEHRT <= f < WEG:
        x = round(fx)
        w1 = (f // 4) % 2
        mal(bild, x - 3, 11 - w1, MAUSI if not zu(f, 40, 8) else [*MAUSI[:2], ".bbbba", MAUSI[3]], MF)
        mal(bild, x, 14, LOK if not w1 else LOK[:4] + ["ww..ww.ww."], LF)
        bild.rechteck(x - 8, 13, 3, 1, (255, 210, 60))
        bild.rechteck(x - 17, 13, 9, 1, (90, 140, 255))
        bild.rechteck(x - 16, 14, 2, 1, LF["w"])
        bild.rechteck(x - 11, 14, 2, 1, LF["w"])
        mal(bild, x - 13, 12, SCHNECKE, GF)
        u = f % 18                                      # ein kleines Dampfwölkchen
        if u < 14:
            bild.rechteck(x + 1 - u // 3, 8 - u // 4, 2 + u // 7, 1 + u // 7, (255, 255, 255))
    if f >= AUF + 14:
        herz(bild, 54, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
