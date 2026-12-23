"""Die Maus pumpt und pumpt, und aus einem roten Lappen im Schnee wächst ein großer Weihnachtsmann zum Aufblasen, da kommt der echte und umarmt ihn vor Freude ein bisschen zu fest. Pfff, saust der andere kreuz und quer über den Himmel und liegt am Ende wieder als Lappen da, und so stellt sich der echte selbst auf den Platz und winkt."""
from szene import szene
from _buehne import draussen, huepft, weich
from _flohmarkt import tanne
from _form import mal, strich
from _gestalten import maus
from _pfad import pfad
from _raffen import gerafft
from _requisiten import santa
from _truhe import gross
from _werkbank import gedreht

NAME = "aufblasmann"
TITEL = "Der Weihnachtsmann zum Aufblasen"
MODELL = "Opus 5.6"

HIMMEL = (36, 44, 130)
VORN = ["....ww.....", "...rrrr....", "..rrrrrrr..", "..wwwwwww..", "..hkhhhkh..", "..hhhnhhh..", ".wwwwwwwww.", "rrwwwwwwwrr", "rrrwwwwwrrr", "rryyyyyyyrr", ".rrrrrrrrr.", "..rrrrrrr..", "..kk...kk.."]
VF = {"w": (255, 255, 255), "r": (240, 40, 60), "h": (250, 206, 170), "k": (40, 28, 70), "n": (255, 130, 120), "y": (255, 210, 60)}
KLEIN = ["..ww..", ".rrrr.", ".hhhh.", ".wwww.", "rrwwrr", ".yyyy.", ".rrrr."]
CX = 31
PUMPT, FERTIG, KOMMT, UMARMT, PFFF, LANDET, STELLT, WINKT, ENDE = 12, 82, 88, 110, 122, 176, 186, 204, 254
FLUG = [(PFFF, CX, 8), (PFFF + 7, 37, 5), (PFFF + 15, 22, 5), (PFFF + 21, 15, 8), (PFFF + 28, 24, 10), (PFFF + 35, 37, 5), (PFFF + 43, 26, 5), (PFFF + 48, 21, 6), (LANDET, CX, 12)]


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x in (19, 59):
            tanne(b, x, 13, (24, 104, 110), (90, 70, 110))


def lappen(b, y=13):
    b.rechteck(CX - 5, y, 11, 1, VF["r"])
    b.rechteck(CX - 3, y - 1, 6, 1, VF["r"])
    b.setze(CX + 5, y, VF["w"])
    b.setze(CX + 3, y - 1, VF["w"])


def extra(bild, f, leer):
    # Pumpe mit Maus und Schlauch
    stoss = (f - PUMPT) % 10 if PUMPT <= f < FERTIG else 0
    ph = round(3 * (1 - weich(stoss, 0, 4)) + 3 * weich(stoss, 5, 10)) if PUMPT <= f < FERTIG else 0
    if f >= PUMPT:
        for x in range(9, CX - 4):
            bild.setze(x, 13, (255, 170, 50))
    if PUMPT <= f < FERTIG and stoss < 9:               # die Luft läuft durch den Schlauch
        bild.rechteck(9 + 2 * stoss, 12, 2, 1, (255, 215, 120))
    bild.rechteck(5, 11, 4, 3, (70, 200, 250))
    bild.rechteck(6, 10 - ph, 2, ph + 1, (220, 230, 250))
    bild.rechteck(4, 9 - ph, 6, 1, (255, 215, 80))
    hops = huepft(f, 2, 8) if f >= WINKT else 0
    maus(bild, 7, 8 - ph - hops, f, zu_=f > WINKT and (f // 10) % 2 == 0)
    # der Aufblasbare
    if f < PFFF:
        stufe = 0 if f < PUMPT else min(7, (f - PUMPT) // 10 + weich(stoss, 1, 6))
        if stufe < 0.8:
            lappen(bild)
        else:
            gross(bild, CX + 0.5, 13, VORN, VF, 0.28 + 0.72 * stufe / 7)
    elif f < LANDET:
        x, y = pfad(f, FLUG)
        gedreht(bild, x, y, KLEIN if f < LANDET - 10 else KLEIN[1:5], VF, (f - PFFF) * 0.45)
        for k in range(1, 5):                           # die Luft pfeift hinterher
            px, py = pfad(max(PFFF, f - 2 * k - 2), FLUG)
            if (f + k) % 2:
                bild.setze(px, py, (200, 220, 255))
    else:
        lappen(bild)
    # der echte Weihnachtsmann
    if f >= KOMMT and f < STELLT + 12:
        x = 72 - 31 * weich(f, KOMMT, UMARMT) + 7 * weich(f, PFFF, PFFF + 6)
        geht = f < UMARMT
        links = True
        if f >= STELLT:
            x += (CX - x) * weich(f, STELLT, STELLT + 12)
            geht = True
        santa(bild, x, 13 - (1 if f >= STELLT else 0), f, links=links, geht=geht, froh=f < PFFF)
        if UMARMT <= f < PFFF:                          # er drückt ihn
            bild.rechteck(CX + 3, 7, 6, 2, (176, 20, 50))
            bild.rechteck(CX + 2, 7, 2, 2, (250, 206, 170))
    if f >= STELLT + 12:                                # jetzt steht er selbst da und winkt
        z = list(VORN)
        z[4] = z[4] if (f // 11) % 3 else "..hhhhhhh.."
        if f >= WINKT:
            z[7], z[8] = "..wwwwwwwrr", ".rrwwwwwrrr"
        mal(bild, CX + 0.5, 12, z, VF)
        if f >= WINKT:
            s = (f // 5) % 2
            strich(bild, [(CX - 4, 7), (CX - 6 - s, 4)], VF["r"], 2)
            bild.rechteck(CX - 6 - 2 * s, 2, 2, 2, VF["h"])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
