"""Opa, Oma und eine große Platte mit Keulen, und neben dem Tisch bettelt der Hund. Oma sagt nein, doch kaum schaut sie weg, lässt Opa heimlich eine Keule fallen, und kaum schläft Opa ein, macht Oma auf der anderen Seite genau dasselbe."""
from szene import szene
from _form import mal, strich, zeichen
from _gestalten import huepft
from _kramkiste import schlafz5
from _krimskrams import wegpunkt
from _neubau import HAUT, WEISS, alter_kopf, hund
from _raffen import gerafft
from _rappelkiste import stube
from _setzkasten import herzchen

NAME = "heimlich_fuettern"
TITEL = "Heimlich gefüttert"
MODELL = "Opus 5.6"

WAND, TUCH, TUCH_D = (70, 96, 176), (250, 250, 255), (206, 60, 84)
OPA_J, OMA_J = (40, 160, 90), (190, 80, 200)
KEULE = [".hb...", "hbbb.w", "bbbbww", ".bb..w"]
KEULE_STEHT = ["ww", "ww", ".w", "hbb", "bbb", "bbb"]
KF = {"b": (214, 104, 46), "h": (255, 176, 96), "w": (255, 250, 236)}
OX, MX, PX = 23, 41, 32
NEIN, WEG, GREIFT, FAELLT, SATT, FRAGT, RENNT, DA, GREIFT2, FAELLT2, SATT2, ENDE = 14, 40, 48, 70, 96, 98, 116, 134, 140, 160, 186, 206


def keule(b, x, y, links=False):
    mal(b, x, y, KEULE, KF, links)


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    opa_schlaeft = DA - 8 <= f < SATT2 - 2
    alles_gut = f >= SATT2
    oma_blick = -1 if f < WEG or FRAGT <= f < FRAGT + 16 else 1 if f < DA else 0
    kopf = ((0, 1, 0, -1)[(f // 4) % 4]) if NEIN <= f < WEG - 6 else 0    # „nein, nein“
    if RENNT <= f < DA:                                 # der Hund läuft hinter dem Tisch vorbei
        hund(bild, wegpunkt(f, ((RENNT, 8), (DA, 57))), 13, f, laeuft=True)
    for x, c in ((OX, OPA_J), (MX, OMA_J)):             # Schultern
        bild.rechteck(x - 4, 9, 9, 1, c)
        bild.rechteck(x - 6, 10, 13, 2, c)
        bild.setze(x, 10, WEISS)
    alter_kopf(bild, "opa", OX, 8, f, blick=1 if f < FAELLT or alles_gut else 1 if FRAGT <= f < FRAGT + 16 else 0, augen="zu" if opa_schlaeft else "auf")
    alter_kopf(bild, "oma", MX + kopf, 8, f, blick=-1 if alles_gut else oma_blick, augen="auf")
    # Tisch mit Decke und Platte
    bild.rechteck(15, 12, 34, 1, TUCH)
    bild.rechteck(15, 13, 34, 1, TUCH_D)
    bild.rechteck(PX - 4, 11, 9, 1, (255, 206, 60))
    bild.rechteck(PX, 7, 1, 4, (240, 50, 70))           # eine Kerze steht zwischen den beiden Keulen
    bild.setze(PX, 6, (255, 150, 40))
    bild.setze(PX, 5 + (f // 8) % 2, (255, 230, 100))
    if f < GREIFT + 5:
        mal(bild, PX - 2.5, 10, KEULE_STEHT, KF)
    if f < GREIFT2 + 5:
        mal(bild, PX + 3.5, 10, KEULE_STEHT, KF)
    # die heimliche Hand, erst links bei Opa, dann rechts bei Oma
    for t, faellt, x0, seite, c in ((GREIFT, FAELLT, OX, -1, OPA_J), (GREIFT2, FAELLT2, MX, 1, OMA_J)):
        if t <= f < faellt + 8:
            ziel = 13 if seite < 0 else 51
            hx = wegpunkt(f, ((t, x0), (t + 5, PX + 3 * seite), (t + 14, ziel)))
            hy = wegpunkt(f, ((t + 5, 8), (t + 14, 7), (faellt, 8)))
            strich(bild, [(x0 + 4 * seite, 9), (hx, hy)], c, 1)
            bild.rechteck(round(hx) - (seite < 0), round(hy), 2, 1, HAUT)
            if t + 4 <= f < faellt:
                keule(bild, hx + 1.5 * seite, hy + 2, seite < 0)
    # der Hund bettelt, schnappt zu und läuft auf die andere Seite
    if f < RENNT:
        isst = FAELLT + 3 <= f < SATT
        if FAELLT <= f < FAELLT + 3:
            keule(bild, 12, 9 + (f - FAELLT))
        hund(bild, 5, 13 - (1 if FAELLT <= f < FAELLT + 4 else 0), f, zunge=f < FAELLT, kaut=isst, froh=isst)
        if FAELLT + 3 <= f < FAELLT + 18:
            keule(bild, 12, 9 + (f // 3) % 2)
        if SATT - 10 <= f < RENNT - 6:
            herzchen(bild, 6, 0)
    elif f >= DA:
        isst = FAELLT2 + 3 <= f < SATT2
        if FAELLT2 <= f < FAELLT2 + 3:
            keule(bild, 52, 9 + (f - FAELLT2), True)
        hop = huepft(f, 1, 7) if f >= SATT2 else 1 if FAELLT2 <= f < FAELLT2 + 4 else 0
        hund(bild, 58, 13 - hop, f, links=True, zunge=f < FAELLT2 or f >= SATT2, kaut=isst, froh=isst)
        if FAELLT2 + 3 <= f < FAELLT2 + 16:
            keule(bild, 51, 9 + (f // 3) % 2, True)
        if f >= SATT2 - 8:
            herzchen(bild, 57, 0)
    if FRAGT <= f < FRAGT + 16:
        zeichen(bild, f, "frage", FRAGT, 16, 49, 1, (255, 226, 80))
    if opa_schlaeft:
        schlafz5(bild, f - DA + 8, 10, 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 186)
