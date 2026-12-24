"""Links von der Wand sitzt der kleine Bär allein vor seinem Christbaum, und ihm fehlt der Stern. Rechts von der Wand sitzt die Maus allein mit einem Stern, und ihr fehlt der Christbaum. Er klopft an die Wand, und sie klopft zurück, da knabbert sie ein Loch hinein, schlüpft hindurch, und nun haben sie alles, was sie brauchen."""
from szene import szene
from _beiwerk import ausruf
from _form import tannenbaum
from _fundstuecke import hoch_dann_rueber
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import stern5
from _setzkasten import herzchen
from _wunderkammer import schaubaer
from _zettelkasten import klopfstriche, tropfen_rollt

NAME = "wand_dazwischen"
TITEL = "Nur eine Wand dazwischen"
MODELL = "Opus 5.6"

LINKS, RECHTS, BODEN, BODEN_D = (120, 46, 92), (34, 76, 140), (206, 128, 76), (134, 80, 60)
STEIN, FUGE = (236, 176, 130), (180, 110, 96)
WX, BX = 34, 13                                         # linke Spalte der Wand (4 breit), Mitte des Christbaums
KLOPFT, HOERT, ZURUECK, NAGT, OFFEN, DURCH, STERN, DA, ENDE = 46, 60, 82, 112, 146, 158, 178, 196, 264
KUGELN = ((-2, 7, (255, 80, 90)), (2, 9, (90, 190, 255)), (-5, 12, (255, 214, 60)), (0, 11, (255, 130, 220)), (5, 12, (255, 130, 50)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, WX, 14, LINKS)
        b.rechteck(WX + 4, 0, 26, 14, RECHTS)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
        b.rechteck(WX, 0, 4, 14, STEIN)
        for y in (2, 6, 10):
            b.rechteck(WX, y, 4, 1, FUGE)


def extra(bild, f, leer):
    licht = f >= DA
    tannenbaum(bild, BX, 4, 12, farbe=(0, 150, 66), hell=(70, 210, 110))
    for k, (dx, y, c) in enumerate(KUGELN):
        bild.setze(BX + dx, y, c if licht and (f // 8 + k) % 3 else tuple(v * 2 // 3 for v in c))
    # das Loch in der Wand
    loch = 0 if f < NAGT + 6 else min(6, 1 + (f - NAGT - 6) // 5)
    if loch:
        for r in range(loch):
            breit = min(4, 1 + (loch - r + 1)) if loch < 6 else 4
            bild.rechteck(WX + 4 - breit, 13 - r, breit, 1, (60, 40, 90))
    # der Bär
    klopft = KLOPFT <= f < HOERT + 6
    bx = wegpunkt(f, ((24, 24), (KLOPFT - 4, 29), (NAGT, 29), (NAGT + 14, 24)))
    froh = f >= DA
    if f < DA + 4:
        blick = -1 if f < 24 else 1
    else:
        blick = -1
    schaubaer(bild, bx + (1 if klopft and (f // 3) % 2 else 0), 13 - (huepft(f, 2, 10) if froh else 0), f, blick=blick, froh=froh and f > DA + 12, staunt=OFFEN - 20 <= f < DURCH)
    klopfstriche(bild, WX - 1, 3, -1, klopft and (f // 3) % 2)
    if 10 <= f < 28:
        tropfen_rollt(bild, 21, 10, f - 10)
    # die Maus und ihr Stern
    mx = wegpunkt(f, ((HOERT, 48), (ZURUECK - 4, 42), (NAGT, 42), (OFFEN, 41), (DURCH - 6, 44), (DURCH + 12, 24 + 14)))
    mklopft = ZURUECK <= f < ZURUECK + 20
    nagt = NAGT <= f < OFFEN
    if f < DURCH:
        hop = 2 if HOERT <= f < HOERT + 6 else 0
        maus(bild, mx - (1 if (mklopft or nagt) and (f // 3) % 2 else 0), 13 - hop, f, links=f >= HOERT, schal=(90, 220, 120), versatz=20)
        klopfstriche(bild, WX + 4, 4, 1, mklopft and (f // 3) % 2)
        if nagt and f >= NAGT + 6:
            for k in range(2):
                bild.setze(WX + 5 + k, 10 + (f // 2 + 2 * k) % 4, STEIN)
        if 10 <= f < 28:
            tropfen_rollt(bild, 51, 11, f - 10)
    else:                                               # sie schlüpft durch und schiebt den Stern vor sich her
        x = wegpunkt(f, ((DURCH, 44), (STERN, 38), (STERN + 8, 38), (DA, 31)))
        maus(bild, x, 13 - (huepft(f + 5, 3, 10) if froh else 0), f, links=True, schal=(90, 220, 120))
    # der Stern
    if f < OFFEN + 4:
        sx, sy = 57, 11
    elif f < STERN:
        sx, sy = wegpunkt(f, ((OFFEN + 4, 57), (DURCH - 4, 47), (DURCH, 40), (STERN, 32))), 11
    else:
        sx, sy = hoch_dann_rueber((f - STERN) / (DA - STERN), 32, 11, BX, 2, 0)
    stern5(bild, sx, sy)
    if froh and (f // 6) % 2:
        for dx, dy in ((-5, 1), (5, 1), (-4, -1), (4, -1)):
            bild.setze(BX + dx, 2 + dy, (255, 240, 170))
    if HOERT <= f < HOERT + 14:
        ausruf(bild, 48, 2)
    if f >= DA + 10:
        herzchen(bild, 28, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
