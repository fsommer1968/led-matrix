"""Der Wichtel reicht nicht bis zu den oberen Zweigen, da nimmt das Lama die bunten Kugeln ins Maul und spuckt eine nach der anderen genau an den Christbaum. Zuletzt fliegt der Stern und landet dem Wichtel auf der Mütze."""
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import kugel, stern, wichtel
from _form import mal, tannenbaum
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "lamabaum"
TITEL = "Der Lamabaum"
MODELL = "Opus 5.6"

WAND = (20, 44, 104)
LAMA = [".........w.w..", ".........w.w..", "........wwwww.", "........wwkwpp", "........wwwwpp", "........www...", "........www...", ".wwwwwwwwww...", "wwrrrywwwww...", "wwrryyrwwww...", ".wwwwwwwww....", ".ww....ww.....", ".w.w...w.w...."]
BACKEN = [".........w.w..", ".........w.w..", "........wwwww.", ".......wwwkwww", ".......wwwwwww", "........wwwww.", "........www...", ".wwwwwwwwww...", "wwrrrywwwww...", "wwrryyrwwww...", ".wwwwwwwww....", ".ww....ww.....", ".w.w...w.w...."]
FRISST = ["..............", "..............", "..............", "..........w.w.", "..........w.w.", ".........wwwww", ".wwwwwwwwwwkww", ".wwwwwwwwwwwww", "wwrrrywwww..pp", "wwrryyrwww..pp", ".wwwwwwwww....", ".ww....ww.....", ".w.w...w.w...."]
LF = {"w": (255, 244, 225), "k": (30, 18, 40), "p": (255, 150, 160), "r": (240, 50, 80), "y": (255, 205, 50)}
FARBEN = ((245, 45, 60), (70, 160, 255), (255, 210, 50), (255, 90, 200))
ZIELE = ((52, 5), (49, 8), (55, 8), (51, 11))           # hier bleiben die Kugeln hängen
BX, WX, LX, KISTE = 52, 38, 10, 22
HOLT, MUND, SPUCKT, TAKT = 46, 10, 18, 28               # je Kugel: holen, dicke Backen, spucken
STERN_T, LANDET, ENDE = HOLT + 4 * TAKT, HOLT + 4 * TAKT + 36, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(170, 98, 50), dunkel=(104, 56, 28))


def extra(bild, f, leer):
    tannenbaum(bild, BX, 2, 12, hell=(0, 125, 50))
    fertig = f >= LANDET
    # Kiste mit Kugeln, obenauf der Stern
    if f < STERN_T + MUND:
        stern(bild, KISTE + 1, 8, gross=False)
    rest = 4 - sum(f >= HOLT + n * TAKT + MUND for n in range(4))
    for n in range(4 - rest, 4):
        bild.rechteck(KISTE - 4 + 2 * n, 10 - (n % 2), 2, 2, FARBEN[n])
    bild.rechteck(KISTE - 5, 11, 10, 3, (190, 110, 50))
    # der Wichtel hüpft vergeblich, dann staunt er
    hopp = 0
    if 10 <= f < 40:
        hopp = huepft(f, 3, 7)
    wx = WX + 4 * weich(f, 4, 10) - 4 * weich(f, 40, 50)
    wichtel(bild, wx, 13 - hopp, f, links=f >= 50 and f < LANDET - 14 and (f // 14) % 3 != 1, froh=fertig)
    if f < 42:                                          # er hält eine Kugel hoch und kommt nicht hinauf
        kugel(bild, wx + 4, 8 - hopp, (240, 240, 255), kappe=False)
    else:
        kugel(bild, 47, 11, (240, 240, 255), kappe=False)
    # die Kugeln fliegen
    for n, (zx, zy) in enumerate(ZIELE):
        t = HOLT + n * TAKT + SPUCKT
        if f < t:
            continue
        p = min(1, (f - t) / 12)
        x = LX + 9 + (zx - LX - 9) * p
        y = 4 + (zy - 4) * p - 4 * (2.4 + 0.6 * (zy > 6)) * p * (1 - p)
        kugel(bild, x, max(1, y), FARBEN[n], kappe=False)
        if t + 12 <= f < t + 17:
            for s in (-1, 1):
                bild.setze(zx + 3 * s, zy - 2, (255, 255, 255))
                bild.setze(zx + 3 * s, zy + 2, (255, 255, 255))
    # der Stern: ganz weit nach oben – und dann auf die Mütze
    t = STERN_T + SPUCKT
    if f >= t:
        p = min(1, (f - t) / (LANDET - t))
        zy = 13 - 9 - 2 - hopp
        x = LX + 9 + (WX - 1 - LX - 9) * p
        y = 4 + (zy - 4) * p - 4 * 2.2 * p * (1 - p)
        stern(bild, x + 1, max(2, y) if p < 1 else zy, gross=True)
        if p >= 1 and (f // 6) % 2:
            for s in (-1, 1):
                bild.setze(WX + 4 * s, zy, (255, 255, 230))
    # das Lama
    z, x = LAMA, LX
    for n in range(5):
        u = f - (HOLT + n * TAKT if n < 4 else STERN_T)
        if 0 <= u < MUND:
            z = FRISST
        elif MUND <= u < SPUCKT:
            z, x = BACKEN, LX - (u > MUND + 4)
        elif SPUCKT <= u < SPUCKT + 4:
            x = LX + 1
    x = x - 20 * (1 - weich(f, 0, 24))
    geht = f < 24
    z = list(z)
    if geht and (f // 4) % 2:
        z[-1] = "..ww....ww...."
    if zu(f, 58, 30) or fertig and (f // 12) % 2:
        z = [r.replace("k", "w") for r in z]
    mal(bild, x, 13 - (huepft(f, 1, 9) if fertig else 0), z, LF)


bilder = gerafft(szene("kammer", [], [eff("frage", 28, 18, 30, 0), eff("ausruf", HOLT + SPUCKT + 8, 12, 32, 0), eff("herz", LANDET + 10, 24, 28, 4)], ende=ENDE, hinten=hinten, extra=extra), 196)
