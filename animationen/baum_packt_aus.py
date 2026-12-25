"""Maus, Pinguin und Bär haben zu Weihnachten neue Mützen bekommen, nur der Christbaum hat nichts bekommen und schaut traurig. Da schieben ihm die drei zusammen ein großes Paket hin. Der Deckel fliegt hoch, und heraus schaut ein winziges Bäumchen mit einem Stern, und die beiden Bäume strahlen sich an."""
from szene import szene
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _naehkaestchen import kistendeckel
from _raffen import gerafft
from _rappelkiste import gesichtsbaum, splitter, stube
from _rumpelkammer import lampen
from _schublade import kleiner_spitzenstern
from _setzkasten import herzchen, pingu
from _truhe import Ausschnitt
from _wunderkammer import schaubaer

NAME = "baum_packt_aus"
TITEL = "Ein Geschenk für den Baum"
MODELL = "Opus 5.6"

WAND = (104, 66, 138)
ROT, GOLD, INNEN = (236, 48, 72), (255, 214, 60), (120, 20, 50)
BAUM, PAKET, OBEN = 10, 29, 10
BAEUMCHEN = ["....h....", "...ggg...", "..ggggg..", "..wgggw..", ".gkgggkg.", ".ggmmmgg.", "ggggggggg"]
LAMPEN = ((10, 3), (8, 5), (12, 5), (4, 8), (16, 8), (3, 11), (8, 12), (13, 12), (18, 12))
SCHAUT, WEG, SCHIEBT, DA, AUF, KIND, ENDE = 34, 58, 82, 128, 146, 158, 256
ORTE = (41, 50, 59)                                     # Maus, Pinguin, Bär
MUETZEN = ((255, 90, 120), (90, 190, 255), (120, 220, 110))


def bunthut(b, x, y, farbe):
    """Bommelmütze, 5 breit und 3 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y, 5, 1, (255, 255, 255))
    b.rechteck(x - 1, y - 1, 3, 1, farbe)
    b.setze(x, y - 2, (255, 255, 255))


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    froh = f >= KIND + 10
    gesichtsbaum(bild, BAUM, 1, 12, f, augen="auf", mund="froh" if froh else "o" if AUF <= f else "traurig", blick=1 if f >= SCHAUT else 0,
                 )
    if froh:                                            # vor Freude gehen alle Lämpchen an
        lampen(bild, LAMPEN, f, takt=16)
    # wo stehen die drei?
    raus = wegpunkt(f, ((WEG, 0), (WEG + 20, 32)))
    if f >= SCHIEBT - 2:
        raus = wegpunkt(f, ((SCHIEBT - 2, 40), (DA, 0)))
    geht = WEG <= f < DA
    # das Paket
    if f >= SCHIEBT - 2:
        px = PAKET + raus
        bild.rechteck(round(px) - 6, OBEN, 12, 14 - OBEN, ROT)
        if f >= KIND - 8:                               # das Bäumchen steigt heraus
            tief = wegpunkt(f, ((KIND - 8, 10), (KIND + 6, 0)))
            innen = Ausschnitt(bild, 0, 0, 63, OBEN)
            blinzelt = f % 44 in (30, 31, 32) or froh and (f // 9) % 3 == 1
            mal(innen, px + 0.5, OBEN - 1 + tief, BAEUMCHEN, {"g": (0, 160, 74), "h": (70, 210, 110), "w": (0, 160, 74) if blinzelt else (255, 255, 255), "k": (30, 14, 36), "m": (255, 120, 140)})
            kleiner_spitzenstern(innen, px, OBEN - 10 + tief)
            bild.rechteck(round(px) - 6, OBEN, 12, 14 - OBEN, ROT)
        bild.rechteck(round(px) - 1, OBEN, 2, 14 - OBEN, GOLD)
        if f >= AUF:
            bild.rechteck(round(px) - 6, OBEN, 12, 1, INNEN)
        if f < AUF + 12:                                # der Deckel fliegt gerade nach oben davon
            kistendeckel(bild, px, OBEN - (max(0, f - AUF) * 1.1), 12, ROT, GOLD)
        splitter(bild, f, AUF, PAKET, 6, GOLD, 9, 12)
    # Maus, Pinguin und Bär mit ihren neuen Mützen
    for k, x in enumerate(ORTE):
        if f < SCHAUT:
            hop = huepft(f + 5 * k, 1, 9)
        elif geht:
            hop = (f // 4 + k) % 2
        else:
            hop = huepft(f + 5 * k, 1, 9) if froh else 0
        mx = x + raus
        links = not WEG <= f < WEG + 20
        if k == 0:
            maus(bild, mx, 13 - hop, f, links=links, schal=(255, 200, 60))
            bunthut(bild, mx, 8 - hop, MUETZEN[0])
        elif k == 1:
            pingu(bild, mx, 13 - hop, f, links=links, versatz=20)
            bunthut(bild, mx - (1 if links else 0), 5 - hop, MUETZEN[1])
        else:
            schaubaer(bild, mx, 13 - hop, f, blick=-1 if links else 1, froh=froh)
            bunthut(bild, mx, 6 - hop, MUETZEN[2])
    if froh and f > KIND + 16:
        herzchen(bild, 20, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 190)
