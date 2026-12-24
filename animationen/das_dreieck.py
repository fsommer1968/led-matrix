"""Ein rotes Dreieck weiß nicht, wohin es gehört. Es setzt sich auf ein Viereck, da ist es ein Dach, doch das Viereck schüttelt den Kopf. Es setzt sich auf einen Kreis, da ist es ein Hut, und auch der Kreis schüttelt ihn ab. Da springt es auf den schmalen Turm, und auf einmal sind die beiden eine Rakete, sie sausen hinauf ins Feuerwerk und kommen strahlend wieder herunter."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import scheibe
from _figurinen import zittern
from _form import mal
from _fundstuecke import hoch_dann_rueber, rueber_dann_tief
from _gestalten import huepft
from _krimskrams import puffchen
from _raffen import gerafft
from _setzkasten import feuerblume, herzchen, nacht
from _stell import zu

NAME = "das_dreieck"
TITEL = "Wohin gehört das Dreieck?"
MODELL = "Opus 5.6"

ROT, BLAU, GELB = (245, 50, 70), (70, 130, 255), (255, 214, 60)
SPITZ = ["....r....", "...rrr...", "..rkrkr..", ".rrrrrrr.", "rrrrrrrrr"]
STERNE = ((3, 2), (28, 0), (43, 2), (61, 5))
HX, KX, TX = 13, 32, 51                                 # Viereck, Kreis, Turm
AUF1, DACH, NEIN, AUF2, HUT, WIRFT, AUF3, SITZT, LOS, OBEN, ZURUECK, DA, ENDE = 24, 40, 66, 86, 102, 124, 144, 160, 180, 196, 222, 240, 262
DAUER = 14


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def augen(b, x, y, f, versatz=0, froh=False, zu_=False, weit=1):
    """Zwei Augen um (x, y)."""
    k = (24, 14, 50)
    if zu_ or zu(f, 50, 10 + versatz) or froh and (f // 9) % 2:
        for s in (-1, 1):
            b.rechteck(x + s * (weit + 1) - (s > 0), y + 1, 2, 1, k)
    else:
        for s in (-1, 1):
            b.rechteck(x + s * (weit + 1), y, 1, 2, k)


def mund(b, x, y, froh, breit=2):
    """Gerader Mund oder ein Lachen."""
    k = (24, 14, 50)
    if not froh:
        b.rechteck(x - 1, y, 3, 1, k)
        return
    for s in (-1, 1):
        b.setze(x + s * breit, y, k)
    b.rechteck(x - breit + 1, y + 1, 2 * breit - 1, 1, k)


def dreieck(b, x, y, f, froh=False):
    z = list(SPITZ)
    if zu(f, 50, 30) or froh and (f // 9) % 2:
        z[2] = z[2].replace("k", "r")
    mal(b, x + 0.5, y, z, {"r": ROT, "k": (255, 255, 255)})


def extra(bild, f, leer):
    winkt = f >= OBEN + 4
    hs = (1 if (f // 3) % 2 else -1) if NEIN - 14 <= f < NEIN + 2 else 0      # nein, sagt das Viereck
    # das Viereck; mit dem Dach ist es ein Haus
    y = 13 - (huepft(f, 1, 9) if winkt else 0)
    haus = DACH <= f < NEIN
    bild.rechteck(HX - 4 + hs, y - 7, 9, 8, BLAU)
    augen(bild, HX + hs, y - 5, f, zu_=hs != 0, froh=winkt)
    if haus and f < NEIN - 14:
        bild.rechteck(HX - 1, y - 2, 3, 3, (255, 236, 150))
    else:
        mund(bild, HX + hs, y - 2, winkt)
    # der Kreis
    s = (1 if (f // 3) % 2 else -1) if WIRFT - 14 <= f < WIRFT + 4 else 0
    y = 13 - (huepft(f + 5, 1, 9) if winkt else 0)
    scheibe(bild, KX + s, y - 3, 3.3, GELB)
    augen(bild, KX + s, y - 5, f, 7, froh=winkt, zu_=s != 0, weit=0)
    mund(bild, KX + s, y - 2, winkt, 1)
    # der Turm; mit der Spitze ist er eine Rakete
    if f < LOS:
        tz = zittern(f) if f >= LOS - 12 else 0
        turm(bild, TX + tz, 13, f, f >= SITZT + 6)
        if f >= LOS - 12:
            puffchen(bild, TX, 13, (f - LOS + 12) % 12, (255, 200, 120), 5)
    elif f < OBEN:
        p = (f - LOS) / (OBEN - LOS)
        ty = round(13 - 22 * p * p)
        turm(bild, TX, ty, f, True)
        dreieck(bild, TX, ty - 9, f)
        for k in range(3):
            bild.rechteck(TX - 1 + (f // 2 + k) % 2, ty + 1 + k, 2, 1, ((255, 230, 120), (255, 150, 40), (230, 80, 40))[k])
    elif f >= ZURUECK:                                  # und sie kommt wieder heil herunter
        p = 1 - min(1, (f - ZURUECK) / (DA - ZURUECK))
        ty = round(13 - 22 * p * p)
        turm(bild, TX, ty, f, True)
        dreieck(bild, TX, ty - 9, f, froh=f > DA)
        if p > 0:
            for k in range(2):
                bild.rechteck(TX - 1 + (f // 2 + k) % 2, ty + 1 + k, 2, 1, ((255, 230, 120), (255, 150, 40))[k])
    # das Dreieck wandert
    if f < AUF1:
        dreieck(bild, 23, 13, f)
    elif f < DACH:
        dreieck(bild, *hoch_dann_rueber((f - AUF1) / (DACH - AUF1), 23, 13, HX, 5), f)
    elif f < NEIN:
        dreieck(bild, HX, 5, f)
    elif f < NEIN + DAUER:
        dreieck(bild, *rueber_dann_tief((f - NEIN) / DAUER, HX, 5, 23, 13), f)
    elif f < AUF2:
        dreieck(bild, 23, 13, f)
    elif f < HUT:
        dreieck(bild, *hoch_dann_rueber((f - AUF2) / (HUT - AUF2), 23, 13, KX, 6), f)
    elif f < WIRFT:
        dreieck(bild, KX + s, 6, f)
    elif f < WIRFT + DAUER:
        dreieck(bild, *rueber_dann_tief((f - WIRFT) / DAUER, KX, 6, 41, 13), f)
    elif f < AUF3:
        dreieck(bild, 41, 13, f)
    elif f < SITZT:
        dreieck(bild, *hoch_dann_rueber((f - AUF3) / (SITZT - AUF3), 41, 13, TX, 4, 0), f)
    elif f < LOS:
        dreieck(bild, TX + (zittern(f) if f >= LOS - 12 else 0), 4, f)
    if 10 <= f < AUF1 - 2:
        frage(bild, 23, 2)
    if SITZT + 6 <= f < SITZT + 20:
        ausruf(bild, TX + 8, 1)
    for t, x, y, c, r in ((OBEN + 4, 43, 5, (90, 200, 255), 4), (OBEN + 12, 58, 4, GELB, 4), (OBEN + 26, 23, 4, (255, 120, 220), 4), (DA + 2, 41, 4, (120, 235, 130), 3)):
        feuerblume(bild, f - t, x, y, c, r, 26)
    if f >= DA + 9:
        herzchen(bild, 23, 2 + (f // 10) % 2)


def turm(b, x, y, f, lebt):
    """Schmaler Turm, 5 breit und 9 hoch; lebt = er bekommt ein Bullauge und Flossen."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 8, 5, 9, (226, 232, 250))
    b.rechteck(x + 2, y - 8, 1, 9, (170, 184, 226))
    if lebt:
        b.rechteck(x - 1, y - 6, 3, 2, (60, 130, 240))
        for s in (-1, 1):
            b.rechteck(x + 3 * s, y - 2, 1, 3, ROT)
            b.rechteck(x + 4 * s, y - 1, 1, 2, ROT)
    else:
        b.rechteck(x - 1, y - 6, 1, 2, (24, 14, 50))
        b.rechteck(x + 1, y - 6, 1, 2, (24, 14, 50))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
