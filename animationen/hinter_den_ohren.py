"""Die Maus friert im Schneetreiben und sucht einen warmen Platz, da hebt der große Elefant sein Ohr hoch, und dahinter ist es noch ganz grün, mit Gras und Blumen und einer kleinen Sonne. Sie hüpft hinein und wärmt sich, und als er auch das andere Ohr hebt, sitzt dort schon der Hase mit der Sonnenbrille."""
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _figurinen import bogen, hase
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "hinter_den_ohren"
TITEL = "Noch grün hinter den Ohren"
MODELL = "Opus 5.6"

HIMMEL = (40, 52, 130)
HAUT, HAUT_D, ROSA = (150, 170, 222), (110, 128, 190), (236, 165, 200)
KOPF = ["...bbbbbbbbb...", "..bbbbbbbbbbb..", ".bbbbbbbbbbbbb.", ".bbbbbbbbbbbbb.", ".bbkbbbbbbbkbb.", ".bbkbbbbbbbkbb.", ".bbbbbbbbbbbbb.", "..bbbbdddbbbb..", "..zzbbbbbbbzz..", "..zz.bdddb.zz..", ".....bbbbb.....", ".....bdddb.....", ".....bbbbb....."]
KF = {"b": HAUT, "d": HAUT_D, "k": (16, 14, 44), "z": (255, 255, 245)}
CX = 32
HEBT, HINEIN, DRIN, HEBT2, OFFEN2, ENDE = 44, 70, 84, 126, 142, 252


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def wiese(b, x0, x1, f, k):
    """Hinter dem Ohr: heller Himmel, Sonne, Gras und Blumen."""
    b.rechteck(x0, 1, x1 - x0 + 1, 10, (150, 224, 255))
    b.rechteck(x0, 9, x1 - x0 + 1, 3, (80, 210, 80))
    sx = x0 + 2 if k == 0 else x1 - 3
    b.rechteck(sx, 2, 2, 2, (255, 215, 60))
    for dx, c in ((1, (255, 90, 120)), (12, (255, 240, 120)), (5, (255, 255, 255))):
        x = x0 + dx if k == 0 else x1 - dx
        b.setze(x, 9, c)


def ohr(b, s, auf):
    """Ohr am Kopf, s = -1 links, 1 rechts; auf = 0 (hängt breit herunter) bis 1 (hochgeklappt, schmal)."""
    breit = 15 - 11 * auf
    for k in range(round(breit)):
        p = k / 14
        oben = 1 + round(2.6 * max(0, p - 0.6) * 2) if auf < 0.5 else 0
        unten = 11 - round(3 * max(0, p - 0.55) * 2) if auf < 0.5 else 11 - k
        x = CX + s * (7 + k)
        b.rechteck(x, oben, 1, unten - oben + 1, HAUT_D if k == 0 else HAUT)
        if 3 <= k <= breit - 5 and auf < 0.5:
            b.rechteck(x, oben + 3, 1, max(1, unten - oben - 5), ROSA)


def extra(bild, f, leer):
    # Schneetreiben
    for k in range(9):
        y = (k * 6 + f * 0.34) % 17 - 1
        x = (k * 23 + 7 - f * 0.25) % 66 - 1
        bild.setze(x, y, (214, 226, 255))
    # hinter den Ohren
    a1 = weich(f, HEBT, HEBT + 14)
    a2 = weich(f, HEBT2, HEBT2 + 14)
    if a1 > 0:
        wiese(bild, CX - 7 - 15, CX - 7, f, 0)
    if a2 > 0:
        wiese(bild, CX + 7, CX + 7 + 15, f, 1)
        froh = f > OFFEN2 + 10
        hase(bild, CX + 15, 9, f)
        bild.rechteck(CX + 13, 5, 2, 1, (20, 16, 50))
        bild.rechteck(CX + 16, 5, 2, 1, (20, 16, 50))
        bild.rechteck(CX + 12, 4, 6, 1, (20, 16, 50))
        if froh and (f // 6) % 2:                       # er winkt
            bild.rechteck(CX + 19, 5, 1, 2, (246, 246, 255))
        else:
            bild.rechteck(CX + 18, 7, 2, 1, (246, 246, 255))
    # die Maus im Warmen
    if f >= DRIN:
        y = 9 - (huepft(f, 1, 9) if f > OFFEN2 + 6 else 0)
        maus(bild, CX - 15, y, f, zu_=f < HEBT2 and (f // 22) % 2 == 0)
    ohr(bild, -1, a1)
    ohr(bild, 1, a2)
    # der Elefant
    z = list(KOPF)
    if zu(f, 56, 20) or f > OFFEN2 + 12 and (f // 10) % 3 == 0:
        z[4], z[5] = z[4].replace("k", "b"), z[5].replace("k", "d")
    elif f < HINEIN:                                    # er schaut zur Maus
        z[4], z[5] = ".bkbbbbbbbkbbb.", ".bkbbbbbbbkbbb."
    for x in (CX - 6, CX + 3):
        bild.rechteck(x, 12, 4, 2, HAUT_D)
    mal(bild, CX + 0.5, 13, z, KF)
    # die Maus friert draußen und hüpft hinein
    if f < DRIN:
        if f < HINEIN:
            x = -4 + 8 * weich(f, 4, 22)
            x += (f // 2) % 2 if 22 < f < HEBT + 8 else 0
            y = 13
        else:
            x, y = bogen((f - HINEIN) / (DRIN - HINEIN), 4, 13, CX - 15, 9, 3)
        maus(bild, x, y, f)
        if f < HEBT and (f // 8) % 3 == 0:
            bild.setze(x + 4, 7, (190, 230, 255))
    if HEBT + 10 <= f < HINEIN:
        ausruf(bild, 4, 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
