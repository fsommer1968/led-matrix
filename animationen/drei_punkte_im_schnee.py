"""Mitten in einem großen weißen Schneehügel sieht die Maus drei schwarze Punkte und weiß nicht, was das ist. Sie tippt auf den untersten, da blinzeln die beiden anderen. Sie macht einen Satz zurück, der Schnee rutscht herunter, und dort sitzt der große Eisbär, und die Punkte sind seine Augen und seine Nase, und er lacht sie an."""
from szene import szene
from _beiwerk import ausruf, frage
from _form import oval
from _gestalten import huepft
from _krimskrams import schneestaub, wegpunkt
from _raffen import gerafft
from _rumpelkammer import wintertag
from _schatulle import baerkopf, dunkle_maus
from _setzkasten import herzchen

NAME = "drei_punkte_im_schnee"
TITEL = "Drei schwarze Punkte im Schnee"
MODELL = "Opus 5.6"

HIMMEL, WEISS, KOHLE = (60, 130, 224), (244, 248, 255), (30, 14, 36)
DA, GEHT, TIPPT, BLINZELT, WEG, RUTSCHT, FREI, LACHT, ENDE = 24, 50, 74, 84, 104, 116, 146, 160, 236
X = 43


def hinten(bild, f, leer):
    wintertag(bild, leer, HIMMEL)
    oval(leer, X, 15, 20, 13, WEISS)


def extra(bild, f, leer):
    froh = f >= LACHT
    p = wegpunkt(f, ((RUTSCHT, 0), (FREI, 1)))
    if p < 1:                                           # der Schneehügel, in dem drei Punkte stecken
        oval(bild, X, 15 + 14 * p, 20, 13, WEISS)
    if f >= RUTSCHT:
        ohr = (170, 190, 240)
        blinzelt = "zu" if f % 46 < 3 else "auf"
        baerkopf(bild, X, 7, WEISS, (214, 226, 252), ohr, augen="froh" if froh and (f // 11) % 2 else blinzelt, mund="lacht" if froh else "froh")
        bild.rechteck(X - 1, 8, 3, 2, KOHLE)
        if blinzelt == "auf" and not (froh and (f // 11) % 2):
            for s in (-1, 1):                           # Glanz im Auge statt Weiß, sonst fehlt vom Auge ein Stück
                bild.setze(X + 7 * s, 4, (120, 136, 220))
        for s in (-1, 1):                               # letzte Schneebrocken rutschen herunter
            u = f - RUTSCHT
            if u < 24:
                bild.rechteck(X + s * (13 + u // 3) - 2, 5 + u // 2, 4, 2, WEISS)
        schneestaub(bild, X, 13, f - RUTSCHT - 16, 19)
    else:
        zu_ = BLINZELT <= f < BLINZELT + 5 or BLINZELT + 10 <= f < BLINZELT + 15
        for s in (-1, 1):
            if zu_:
                bild.rechteck(X + 7 * s - 2, 6, 5, 1, KOHLE)
            else:
                bild.rechteck(X + 7 * s - (s > 0), 5, 2, 2, KOHLE)
        bild.rechteck(X - 1, 9, 2, 2, KOHLE)
    # die Maus
    mx = wegpunkt(f, ((2, -6), (DA, 12), (GEHT, 12), (TIPPT - 4, 37), (WEG - 6, 37), (WEG + 4, 12)))
    tippt = TIPPT <= f < BLINZELT and (f // 3) % 2
    hop = (f // 3) % 2 if f < DA or GEHT < f < TIPPT - 4 else 0
    if WEG - 6 <= f < WEG + 5:
        hop = round(4 * 6 * (f - WEG + 6) / 11 * (1 - (f - WEG + 6) / 11))
    elif froh:
        hop = huepft(f, 2, 9)
    dunkle_maus(bild, mx + tippt, 13 - hop, f, schal=(240, 56, 76))
    if DA + 4 <= f < GEHT - 2:
        frage(bild, 12, 2, (255, 240, 90))
    elif WEG + 6 <= f < FREI:
        ausruf(bild, 12, 2, (255, 240, 90))
    if f > LACHT + 12:
        herzchen(bild, 22, 2 + (f // 10) % 2, (240, 40, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 196)
