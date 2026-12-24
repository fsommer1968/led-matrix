"""Vier Pinguine schieben den roten Bob an, und einer nach dem anderen springt hinein, nur der letzte stolpert und fällt auf den Bauch. Der Bob saust ohne ihn davon, doch auf dem Bauch rutscht er viel schneller, er überholt die drei, fährt als Erster ins Ziel und bekommt den Pokal."""
from szene import szene
from _beiwerk import ausruf
from _figurinen import PINGU, PINGUF, bogen
from _form import mal
from _gestalten import huepft
from _kramladen import benommen
from _krimskrams import dreh, wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _spielkiste import BAUCHPINGU, BPF

NAME = "viererbob"
TITEL = "Der Vierte im Bob"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D, BERG = (120, 190, 255), (240, 246, 255), (176, 206, 246), (156, 208, 255)
BOB = ["r.......................", "rrrrrrrrrrrrrrrrrrrrr...", "rrrwwwwwwwwwwwwwwwwwwrr.", "rrrrrrrrrrrrrrrrrrrrrrrr", ".yyyyyyyyyyyyyyyyyyyyyy."]
BOBF = {"r": (236, 40, 56), "w": (255, 255, 255), "y": (120, 130, 190)}
POKAL = ["y.yyy.y", "yyyyyyy", ".yyyyy.", "..yyy..", "...y...", "..yyy.."]
SCHALS = ((90, 220, 110), (80, 170, 255), (200, 110, 255), (255, 200, 40))
SCHIEBT, REIN, STOLPERT, LIEGT, RUTSCHT, EIN, VORN, ZIEL, HALT, STEHT, ENDE = 14, 38, 64, 72, 98, 114, 146, 158, 198, 204, 254
TEMPO = ((0, 0), (SCHIEBT, 0), (REIN, 1.0), (STOLPERT, 1.6), (LIEGT, 0), (RUTSCHT, 0), (EIN, 2.8), (ZIEL + 8, 3.0), (HALT, 0), (999, 0))
WEG = [0.0]
for _f in range(ENDE + 1):
    WEG.append(WEG[-1] + wegpunkt(_f, TEMPO))
TOR = WEG[ZIEL] + 50                                    # hier steht das Ziel an der Strecke


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 9, HIMMEL)
        b.rechteck(0, 9, 64, 1, EIS)
        b.rechteck(0, 10, 64, 6, EIS_D)
        b.rechteck(0, 10, 64, 1, EIS)


def pinguin(b, x, y, f, schal, froh=False, oben=8, geht=False, versatz=0):
    z = list(PINGU)
    z[3] = "ksssssk"
    if froh and (f // 9 + versatz) % 2 or (f + 9 * versatz) % 52 in (10, 11):
        z[2] = ".kwwwoo"
    if geht and (f // 3 + versatz) % 2:
        z[-1] = "..oo.oo"
    mal(b, x, y - 8 + oben, z[:oben], {**PINGUF, "s": schal})


def extra(bild, f, leer):
    s = WEG[f]
    for k in range(12):                                 # ferne Berge und die Streifen im Eis ziehen vorbei
        x = round(k * 22 - s * 0.4) % 264 - 30
        for d in range(5):
            bild.rechteck(x - 2 * d, 4 + d, 4 * d + 2, 1, BERG)
    for k in range(30):
        x = round(k * 16 - s) % 480 - 10
        bild.rechteck(x, 13 if k % 2 else 15, 7, 1, (206, 226, 255))
    tor = round(TOR - s)
    # das Ziel: zwei Pfosten und ein kariertes Band
    if -30 < tor < 80:
        bild.rechteck(tor - 1, 0, 2, 10, (236, 40, 56))
        for k in range(9):
            for y in range(3):
                bild.setze(tor + 1 + k, y, (255, 255, 255) if (k // 2 + y) % 2 else (40, 40, 90))
        bild.rechteck(tor + 10, 0, 2, 10, (236, 40, 56))
    # der Bob in der hinteren Spur, in ihm die drei Köpfe
    bx = wegpunkt(f, ((0, 45), (STOLPERT, 45), (RUTSCHT - 4, 84), (EIN, 84), (VORN, 14), (999, 14)))
    ab = f >= HALT
    for n in range(3):
        t = REIN + 8 * n
        ziel = bx + 7 - 7 * n
        start = bx - 15 - 8 * n
        if f < t:
            pinguin(bild, start, 10, f, SCHALS[n], geht=f >= SCHIEBT, versatz=n)
        elif f < t + 9:
            x, y = bogen((f - t) / 9, start, 10, ziel, 8, 1)
            pinguin(bild, x, max(7, y), f, SCHALS[n], versatz=n)
        else:
            pinguin(bild, ziel, 8 - (huepft(f + 5 * n, 1, 8) if ab else 0), f, SCHALS[n], oben=6, froh=ab, versatz=n)
    mal(bild, bx, 10, BOB, BOBF)
    # der Vierte
    if f < STOLPERT:
        pinguin(bild, bx - 39, 10, f, SCHALS[3], geht=f >= SCHIEBT, versatz=3)
    elif f < STEHT:
        p = min(1, (f - STOLPERT) / (LIEGT - STOLPERT))
        x = wegpunkt(f, ((STOLPERT, 6), (LIEGT, 16), (RUTSCHT, 16), (VORN, 46), (999, 46)))
        y = 10 + 4 * p + (1 if RUTSCHT <= f < HALT and (f // 4) % 2 else 0)
        z = [r for r in BAUCHPINGU]
        z[4] = ".owwwwwss..."
        z[3] = "okwwwwwss..."
        if LIEGT <= f < RUTSCHT and (f // 8) % 3 == 0:
            z[1] = z[1].replace("w", "k")
        if p < 0.3:
            pinguin(bild, x, 10, f, SCHALS[3])
        elif p < 0.75:                                  # er kippt vornüber
            zp = list(PINGU)
            zp[3] = "ksssssk"
            dreh(bild, round(x) + 1, 8, zp, {**PINGUF, "s": SCHALS[3]}, 0.8)
        else:
            mal(bild, x, y, z, {**BPF, "s": SCHALS[3]})
        if LIEGT <= f < LIEGT + 16:
            benommen(bild, f, x + 4, 5, 3, 5)
        if LIEGT + 18 <= f < RUTSCHT:
            ausruf(bild, 22, 2, (230, 40, 70))
        if RUTSCHT + 10 <= f < HALT - 8:                # Fahrtwind
            for k in range(3):
                u = (f * 2 + 5 * k) % 10
                bild.rechteck(round(x) - 9 - u, 11 + 2 * k, 4, 1, (255, 255, 255))
    else:
        h = huepft(f, 2, 10)
        pinguin(bild, 46, 14 - h, f, SCHALS[3], froh=True)
        mal(bild, 56.5, min(14, 4 + 0.9 * (f - STEHT)), POKAL, {"y": (255, 190, 20)})
        if f > STEHT + 12:
            bild.setze(55, 10, (255, 250, 210))
        herzchen(bild, 34, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
