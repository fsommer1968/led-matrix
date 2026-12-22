"""Neben dem Christbaum steht ein riesiges Paket mit Ohren und Rüssel, das Kind hüpft vor Freude und zieht an der Schleife, da steht wirklich ein Elefant da. Doch er ist nur der Bote und überreicht mit dem Rüssel ein winziges Päckchen."""
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import kind, paket
from _form import strich, tannenbaum
from _stell import zu

NAME = "elefantenpaket"
TITEL = "Das Elefantenpaket"
MODELL = "Opus 5.6"

WAND = (40, 44, 116)
PAPIER, PAPIER_H, GOLD = (232, 46, 76), (255, 120, 140), (255, 210, 70)
HAUT, OHR, DUNKEL = (150, 170, 222), (190, 160, 215), (104, 122, 184)
# der Elefant, Blick nach links; der Rüssel wird eigens gezeichnet
ELE = [".........bbbbbbbb...", ".bbbbb.bbbbbbbbbbbb.", "bbbbbbbbbbbbbbbbbbbb", "bkbbeeeebbbbbbbbbbbb", "bbbbeeeeebbbbbbbbbbb", "bbbbeeeeebbbbbbbbbbb", "bbbbeeeebbbbbbbbbbbb", ".zbbbeebbbbbbbbbbbbb", "zz.bbbbbbbbbbbbbbbb.", "...bbbb.bbbb..bbbbb.", "...bbb...bbb..bbbbb.", "...ddd...ddd..ddddd."]
EX, EY = 26, 2                                          # linke obere Ecke
KOMMT, FREUT, ZIEHT, REISST, NACKT, RUESSEL, GIBT, NIMMT, ENDE = 0, 22, 52, 68, 92, 116, 144, 158, 224


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, (190, 110, 50))
        b.rechteck(0, 15, 64, 1, (110, 60, 26))
    tannenbaum(bild, 57, 3, 12, hell=(0, 125, 50))
    for n, (dx, y) in enumerate(((0, 6), (2, 9), (4, 11))):
        bild.rechteck(57 + dx, y, 2, 2, ((255, 90, 90), (255, 210, 70), (90, 190, 255))[n])


def ruessel(bild, punkte, farbe):
    strich(bild, punkte, farbe, 2)


def elefant(bild, f):
    """Erst Papier in Elefantenform, dann rutscht es von oben nach unten ab."""
    ab = 13 * weich(f, REISST, NACKT)                   # so viele Zeilen sind schon frei
    wackelt = (f // 2) % 2 if REISST - 6 <= f < REISST else 0
    for dy, zeile in enumerate(ELE):
        frei = dy < ab
        for dx, c in enumerate(zeile):
            if c == ".":
                continue
            x, y = EX + dx + wackelt, EY + dy
            if frei:
                farbe = {"b": HAUT, "e": OHR, "d": DUNKEL, "k": (15, 15, 40), "z": (255, 255, 245)}[c]
                if c == "k" and zu(f, 46, 12):
                    farbe = DUNKEL
                bild.setze(x, y, farbe)
            else:                                       # Papier mit Punkten und Band
                farbe = PAPIER_H if dx % 5 == 2 and dy % 3 == 1 else PAPIER
                if dx in (11, 12) or dy == 6:
                    farbe = GOLD
                bild.setze(x, y, farbe)
    if ab < 1:                                          # die große Schleife oben
        for dx, dy in ((-3, -1), (-2, -1), (-3, -2), (-1, 0), (0, 0), (1, 0), (2, -1), (3, -1), (3, -2)):
            bild.setze(EX + 11 + dx + wackelt, EY + dy, GOLD)
    x0, y0 = EX, EY + 5
    if ab < 4:
        ruessel(bild, [(x0 - 1, y0), (x0 - 2, y0 + 4), (x0 - 2, y0 + 6)], PAPIER)
        bild.rechteck(x0 - 2, y0 + 4, 2, 1, GOLD)
    if REISST <= f < NACKT + 24:                        # das Papier liegt am Boden und verschwindet
        q = 1 - weich(f, NACKT + 8, NACKT + 24)
        breite = round(22 * q)
        hoch = 2 if ab > 8 else 1
        if ab > 4:
            bild.rechteck(EX + 10 - breite // 2, 14 - hoch, breite, hoch, PAPIER)
            for k in range(0, breite, 5):
                bild.setze(EX + 10 - breite // 2 + k, 14 - hoch, GOLD)
    if ab >= 4:                                         # der echte Rüssel
        runter = [(x0 - 1, y0), (x0 - 2, y0 + 4), (x0 - 2, y0 + 6)]
        if f < RUESSEL:
            p = runter
            geschenk = None
        else:
            q = weich(f, RUESSEL, RUESSEL + 14)         # holt es hinter dem Rücken hervor
            r = weich(f, GIBT - 8, GIBT + 6)
            hoch = [(x0 - 1, y0), (x0 - 4, y0 - 2), (x0 - 4, y0 - 6)]
            vorn = [(x0 - 1, y0), (x0 - 4, y0 + 2), (x0 - 8, y0 + 1)]
            p = [(a + (b - a) * q, c + (d - c) * q) for (a, c), (b, d) in zip(runter, hoch)]
            p = [(a + (b - a) * r, c + (d - c) * r) for (a, c), (b, d) in zip(p, vorn)]
            if f > NIMMT + 6:
                r = weich(f, NIMMT + 6, NIMMT + 20)
                p = [(a + (b - a) * r, c + (d - c) * r) for (a, c), (b, d) in zip(p, runter)]
            geschenk = p[-1]
        ruessel(bild, p, HAUT)
        if geschenk and RUESSEL + 6 <= f < NIMMT:
            paket(bild, geschenk[0] + (1 if f < GIBT - 4 else -1), geschenk[1] + (0 if f < GIBT - 4 else 3), 3, 3, (90, 230, 120), (255, 255, 255))
    if f > NIMMT + 20:                                  # zufrieden mit den Ohren wackeln
        if (f // 8) % 2:
            bild.rechteck(EX + 3, EY + 4, 1, 3, OHR)


def extra(bild, f, leer):
    elefant(bild, f)
    x = -6 + 16 * weich(f, KOMMT, FREUT - 4)
    if f >= ZIEHT - 12:
        x = 10 + 7 * weich(f, ZIEHT - 12, ZIEHT) - 9 * weich(f, REISST - 2, REISST + 10)
    if f >= RUESSEL + 8:
        x = 8 + 5 * weich(f, RUESSEL + 8, RUESSEL + 22)
    geht = f < FREUT - 6 or ZIEHT - 12 < f < ZIEHT or RUESSEL + 8 < f < RUESSEL + 20
    hoch = huepft(f, 3, 8) if FREUT <= f < ZIEHT - 14 else 0
    if f > NIMMT + 10:
        hoch = huepft(f, 2)
    if ZIEHT <= f < REISST:                             # am goldenen Band ziehen
        bild.linie(round(x) + 3, 10, EX + 11, 8, GOLD)
    kind(bild, x, 13 - hoch, f, False, geht, f > NIMMT + 10)
    if f >= NIMMT:                                      # es drückt das winzige Päckchen an sich
        paket(bild, round(x) + 3, 12 - hoch, 3, 3, (90, 230, 120), (255, 255, 255))


bilder = szene("kammer", [], [eff("ausruf", NACKT - 6, 16, 9, 0), eff("frage", RUESSEL - 14, 14, 9, 0), eff("herz", NIMMT + 14, 24, 13, 2), eff("herz", NIMMT + 42, 24, 21, 1)], ende=ENDE, hinten=hinten, extra=extra)
