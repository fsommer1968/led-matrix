"""Auf dem roten Türchen steht eine große gelbe 8, der ist es dort langweilig, und sie hüpft hinunter in den Schnee. Da schneit es sie zu, bis beide Kringel weiß und kugelrund sind, die Maus wirft ihr eine Möhre und einen Hut zu, und aus der 8 ist ein Schneemann geworden."""
from szene import szene
from _buehne import weich
from _figurinen import bogen, zittern
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import herzchen, moehre_steil, nacht, tuerchen, wird, zylinder

NAME = "achtmann"
TITEL = "Die Acht im Schnee"
MODELL = "Opus 5.6"

ACHT = ["..yyyyy..", ".yyyyyyy.", ".yy...yy.", ".yy...yy.", ".yyyyyyy.", "yyyyyyyyy", "yyy...yyy", "yy.....yy", "yyy...yyy", "yyyyyyyyy", ".yyyyyyy."]
MANN = ["..wwwww..", ".wwwwwww.", ".wkwwwkw.", ".wwwwwww.", ".rrrrrrr.", "wwwwwwrrw", "wwwwkwrrw", "wwwwwwwww", "wwwwkwwww", "wwwwwwwww", ".wwwwwww."]
BLIND = [z.replace("k", "w").replace("r", "w") for z in MANN]
FB = {"y": (255, 214, 60), "w": (255, 255, 255), "k": (24, 18, 50), "r": (240, 50, 66), "d": (142, 20, 48)}
STERNE = ((27, 2), (44, 1), (55, 4), (61, 2))
AX = 36                                                 # hier steht die Acht im Schnee
RUCK, AB, UNTEN, SCHNEIT, VOLL, AUGEN, WURF1, DA1, WURF2, DA2, ENDE = 22, 40, 58, 66, 108, 116, 138, 150, 170, 186, 254


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def extra(bild, f, leer):
    tuerchen(bild, 3, 21)
    if f >= AB:                                         # auf der Tür bleibt ein leerer Abdruck
        wird(bild, 11.5, 12, [z.replace("y", "d") for z in ACHT], ACHT, FB, 0)
    if f < AB:
        wird(bild, 11.5 + (zittern(f) if f >= RUCK else 0), 12, ACHT, ACHT, FB, 0)
    else:
        x, y = bogen((f - AB) / (UNTEN - AB), 11.5, 12, AX - 0.5, 13, 1.6)
        platt = UNTEN <= f < UNTEN + 4
        if f < SCHNEIT:
            wird(bild, x, round(y), ACHT[:4] + ACHT[5:] if platt else ACHT, ACHT[:4] + ACHT[5:] if platt else ACHT, FB, 0)
        elif f < AUGEN:
            wird(bild, AX - 0.5, 13, ACHT, BLIND, FB, (f - SCHNEIT) / (VOLL - SCHNEIT), None, von_unten=True)
        else:
            z = list(MANN)                              # erst die Augen, dann die Knöpfe, dann der Schal
            if f < AUGEN + 7:
                z[5:] = BLIND[5:]
            if f < AUGEN + 14:
                z[4:7] = [r.replace("r", "w") for r in z[4:7]]
            if f % 48 in (2, 3, 4) or f >= DA2 + 6 and (f // 9) % 3 == 0:
                z[2] = BLIND[2]
            wird(bild, AX - 0.5, 13, z, z, FB, 0)
    if SCHNEIT - 8 <= f < VOLL + 4:                     # nur über der Acht schneit es
        for k in range(9):
            x = AX - 4 + (k * 5) % 9
            y = ((f - SCHNEIT + 8) * 0.45 + k * 3.7) % 13 - 1
            if y < (f - SCHNEIT + 8) * 0.45 and f < VOLL - 4 + k:
                bild.setze(x, y, (255, 255, 255))
    # die Maus kommt mit Möhre und Hut
    x = 78 - 22 * weich(f, 76, 118)
    froh = f >= DA2 + 6
    y = 13 - (huepft(f, 2, 10) if froh else 0)
    maus(bild, x, y, f, links=True, zu_=froh and (f // 10) % 2 == 0)
    if f < WURF1:
        moehre_steil(bild, x - 5, 12)
    elif f < DA1:
        mx, my = bogen((f - WURF1) / (DA1 - WURF1), x - 5, 12, AX + 6, 8, 1)
        moehre_steil(bild, mx, my)
    else:                                               # sie sitzt mitten im Gesicht und zeigt zur Maus
        bild.rechteck(AX, 6, 4, 1, (255, 130, 30))
    if f < WURF2:
        zylinder(bild, x + 1, 8)
    else:
        hx, hy = bogen((f - WURF2) / (DA2 - WURF2), x + 1, 8, AX, 2, 2.4)
        zylinder(bild, hx, hy)
    if f >= DA2 + 4:                                    # er winkt mit beiden Zweigen
        w = (f // 7) % 2
        for s in (-1, 1):
            bild.linie(AX + 5 * s, 9, AX + 8 * s, 7 - 2 * (w if s < 0 else 1 - w), (236, 164, 110))
    if f >= DA2 + 22:
        herzchen(bild, 48, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 195)
