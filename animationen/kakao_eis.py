"""Das Kind bringt dem Schneemann einen dampfenden Kakao, doch der erschrickt vor der Hitze. Da steckt er ein Zweiglein in die Tasse, pustet einmal eiskalt darüber und zieht ein Schokoladeneis am Stiel heraus."""
import math

from szene import eff, gestalt, szene
from _buehne import draussen, weich

NAME = "kakao_eis"
TITEL = "Das Kakaoeis"
MODELL = "Opus 5.6"

HIMMEL = (16, 44, 118)
TASSE, TASSE_D, KAKAO, SAHNE, DAMPF = (255, 200, 0), (220, 130, 0), (150, 70, 20), (255, 245, 230), (170, 180, 215)
FROST, EIS, SCHOKO, SCHOKO_H, STIEL = (150, 225, 255), (220, 245, 255), (120, 52, 14), (190, 100, 40), (230, 190, 120)
AST = (170, 92, 30)
F = {"w": (252, 253, 255), "k": (10, 10, 22), "o": (255, 105, 0), "z": (120, 20, 60), "r": (230, 20, 40), "y": (255, 210, 0), "m": (170, 20, 40)}
HUT = ["..zzzzz..", "..yyyyy..", "zzzzzzzzz"]
# der Schneemann schaut nach links zur Tasse
KOPF = {"da": [".wwkwwkww.", "wwwkwwkwww", "wooowwwwww", "wwwwwwwwww", ".wwkkwwww."],
        "schreck": [".wkkwkkww.", "wwkkwkkwww", "wooowwwwww", "wwwkkwwwww", ".wwkkwwww."],
        "pustet": [".wwwwwwww.", "wwkkwkkwww", "wooowwwwww", "wwwwwwwwww", "wkkwwwwww."],
        "froh": [".wwwwwwww.", "wwkkwkkwww", "wooowwwwww", "wkwwwkwwww", ".wkkkwwww."]}
LEIB = [".rrrrrrrrr.", "wwwwwwwwwrr", "wwwwkwwwwwr", "wwwwwwwwwww", "wwwwkwwwwww"]
KIND = [gestalt("kind_pink", "geht", k)[0] for k in range(2)]
STEHT, JUBELT, KF = gestalt("kind_pink", "steht")[0], gestalt("kind_pink", "jubelt")[0], gestalt("kind_pink")[1]
SX, TX = 43, 27                                         # linke Kante des Schneemanns, der Tasse
BRINGT, STELLT, SCHRECK, IDEE, STECKT, HOLT, PUSTET, FROREN, ZIEHT, OBEN, SCHLECKT, ENDE = 8, 40, 50, 74, 84, 96, 104, 134, 142, 156, 166, 242


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def tasse(bild, x, y, frost=0, leer_=False):
    """Große Tasse, 8 breit und 6 hoch, Henkel links; frost 0 bis 1 überzieht sie mit Reif."""
    for k in range(6):
        c = FROST if frost * 6 > k else TASSE
        bild.rechteck(x, y + k, 8, 1, c)
        if k == 5:
            bild.rechteck(x + 1, y + k, 6, 1, TASSE_D if frost < 1 else FROST)
            bild.setze(x, y + k, None)
    for dx, dy in ((-1, 1), (-2, 2), (-2, 3), (-1, 4)):
        bild.setze(x + dx, y + dy, FROST if frost > 0.6 else TASSE)
    if not leer_:
        bild.rechteck(x + 1, y, 6, 1, KAKAO if frost < 0.5 else SCHOKO_H)


def dampf(bild, f, x, y):
    for k in range(3):
        u = (f + k * 9) % 27
        bild.setze(x + 2 + 2 * k + round(math.sin(u * 0.4 + k)), y - 1 - u // 5, DAMPF)


def lutscher(bild, x, y, biss=0):
    """Schokoladeneis am Stiel, 5 breit und 6 hoch, darunter der Stiel."""
    for k in range(6):
        if k < biss:
            continue
        b = 3 if k == 0 else 5
        bild.rechteck(x + (5 - b) // 2, y + k, b, 1, SCHOKO)
        if k:
            bild.setze(x + 1, y + k, SCHOKO_H)
    bild.rechteck(x + 2, y + 6, 1, 3, STIEL)


def schneemann(bild, f):
    schreck = SCHRECK <= f < IDEE
    pustet = PUSTET - 6 <= f < FROREN - 6
    froh = f >= OBEN
    art = "schreck" if schreck else "pustet" if pustet else "froh" if froh else "da"
    dx = (f // 2) % 2 if SCHRECK <= f < SCHRECK + 14 else 0
    zurueck = 1 if schreck or PUSTET - 6 <= f < PUSTET else -1 if PUSTET <= f < FROREN - 6 else 0
    bild.figur(SX, 9, LEIB, F)
    x = SX + zurueck + dx
    bild.figur(x, 4, KOPF[art], F)
    bild.figur(x + 1, 1, HUT, F)
    # der rechte Arm bleibt, der linke arbeitet
    bild.linie(SX + 11, 10, SX + 14, 8, AST)
    bild.setze(SX + 14, 9, AST)
    if STECKT <= f < HOLT:                              # ein Zweiglein in die Tasse
        p = weich(f, STECKT, HOLT - 4)
        ax, ay = TX + 6, 1 + 5 * p
        bild.linie(SX, 10, SX - 5, round(ay + 3), AST)
        bild.rechteck(round(ax) - 2, round(ay), 1, 4, STIEL)
        bild.linie(SX - 5, round(ay + 3), round(ax) - 2, round(ay + 2), AST)
    elif ZIEHT <= f < OBEN:
        p = weich(f, ZIEHT, OBEN)
        bild.linie(SX, 10, TX + 5, round(6 - 4 * p) + 1, AST)
    elif f >= OBEN:
        pass
    elif schreck:
        bild.linie(SX, 10, SX - 3, 7, AST)
        bild.setze(SX - 3, 8, AST)
    else:
        bild.linie(SX, 11, SX - 3, 13, AST)
    if schreck and (f // 5) % 2:                        # ihm wird schon ganz tropfig
        bild.setze(SX + 1, 9, (120, 210, 255))
        bild.setze(SX + 9, 8, (120, 210, 255))


def extra(bild, f, leer):
    # das Kind bringt die Tasse
    x = -10 + 29 * weich(f, BRINGT, STELLT)
    laeuft = BRINGT <= f < STELLT - 6
    if f < STELLT:
        tasse(bild, round(x) + 8, 7 - (f // 4) % 2 * laeuft)
        dampf(bild, f, round(x) + 8, 6)
    if f >= STELLT + 6:
        x -= 6 * weich(f, STELLT + 6, STELLT + 16)
    froh = f >= OBEN + 4
    hopp = round(2 * abs(math.sin((f - OBEN) * 0.28))) if froh else 0
    z = JUBELT if froh and (f // 6) % 2 else KIND[(f // 3) % 2] if laeuft else STEHT
    bild.figur(round(x), 14 - len(z) - hopp, z, KF)
    schneemann(bild, f)
    if f >= STELLT:
        y = 7 + round(min(1, (f - STELLT) / 4))
        frost = min(1, max(0, (f - PUSTET - 4) / (FROREN - PUSTET - 8)))
        if ZIEHT <= f < OBEN:                           # plopp, da kommt es heraus
            p = weich(f, ZIEHT, OBEN)
            for k in range(6):
                yy = round(9 - 8 * p) + k
                if yy < y:
                    b = 3 if k == 0 else 5
                    bild.rechteck(TX + 1 + (5 - b) // 2, yy, b, 1, SCHOKO)
        tasse(bild, TX, y, frost, leer_=f >= ZIEHT)
        if f < PUSTET + 10:
            dampf(bild, f, TX, y)
        if HOLT - 4 <= f < ZIEHT:                       # das Zweiglein steckt
            bild.rechteck(TX + 4, y - 4, 1, 4, STIEL)
    if PUSTET <= f < FROREN - 6:                        # der eisige Atem
        for k in range(9):
            u = (f - PUSTET + k * 2.6) % 15
            if f - PUSTET >= u * 0.6:
                bild.setze(SX - 1 - u, 8 - u * 0.12 + 1.8 * math.sin(k * 2.1) * u / 15, EIS if k % 2 else FROST)
    if f >= OBEN:                                       # und er schleckt genüsslich
        s = f - SCHLECKT
        biss = 0 if s < 14 else 1 if s < 32 else 2 if s < 50 else 3
        hin = 1 if s > 0 and (s // 7) % 2 else 0
        bild.linie(SX, 10, SX - 4 + hin, 11, AST)
        lutscher(bild, SX - 7 + hin, 3, biss)


bilder = szene("kammer", [], [eff("ausruf", SCHRECK, 14, 38, 1), eff("herz", SCHLECKT + 6, 26, 24, 4)], ende=ENDE, hinten=hinten, extra=extra)
