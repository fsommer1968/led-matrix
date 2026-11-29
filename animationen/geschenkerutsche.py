"""Geschenkerutsche (beim Weihnachtsmann): Oben links fallen bunte Pakete mit Schleife durch eine
Klappe auf das Podest, der Wichtel schubst sie an, und sie sausen über die lange, geschwungene
Rutsche (silbern mit roter Wange) ins Lager, hüpfen über die Schanze am Ende und landen auf dem
wachsenden Stapel. Nach dem fünften Paket springt der Wichtel jubelnd selbst auf die Rutsche,
landet oben auf dem Stapel und winkt – da kommt das letzte Paket hinterher und landet auf ihm
(Sternchen, die Beine zappeln darunter hervor). Er schaut oben heraus, blinzelt, und der Aufzug fährt Stapel samt Wichtel nach unten ins Lager;
die leere Bühne kommt wieder herauf, ein neuer Wichtel stapft herein. Die Runde geht ohne Sprung
in sich über – 255 Bilder.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum einfarbige dunkle Lagerwand, die Rutsche als Stufenlinie (zwei
Zeilen: silberne Bahn, rote Wange) auf zwei schlanken Stützen, eine kleine Lampe, Pakete mit nur
einem senkrechten Band und flacher Schleife (je zwei gleiche Nachbarspalten; die Schleife mit zwei
getrennten Schlaufen kostete 5000 Bytes mehr). Holz sehr dunkles Braun (leuchtet sonst orange), Gesicht blass.
"""
import math

from basis import B, BRAUN, GELB, GOLD, GRAU, HAUT, HELLBRAUN, LILA, PINK, ROT, WEISS, Bild

NAME = "geschenkerutsche"
TITEL = "Die Geschenkerutsche"
MODELL = "Opus 5.5 hoch"

WAND = (8, 0, 24)
SILBER = (175, 180, 210)
WANGE = (190, 0, 20)
STUETZE = (70, 70, 90)
BODEN = BRAUN
PODEST = HELLBRAUN
BUEHNE = (120, 120, 145)                       # Aufzugsbühne
KLAPPE = GRAU
MUETZE = (0, 180, 40)
JACKE = ROT
HOSE = (0, 110, 30)
AUGE = (0, 0, 0)

PODEST_Y = 7                                   # Oberkante des Podests oben links (x 0..9)
RUTSCHE_VON, RUTSCHE_BIS = 10, 46
STUETZEN = (21, 36)
AUFZUG_X = 47                                  # ab hier Aufzugsbühne bis zum rechten Rand

# Pakete: Papier, Band (5 breit, 4 hoch mit Schleife)
PAKET = ["bb.bb",
         "ppbpp",
         "ppbpp",
         "ppbpp"]
PAPIER = [(ROT, GOLD), ((0, 80, 255), WEISS), ((0, 190, 40), ROT), (PINK, WEISS), (LILA, GELB),
          (GOLD, ROT)]
# Plätze auf dem Stapel (x links, y unten): drei unten, zwei darüber
PLAETZE = [(58, 14), (53, 14), (48, 14), (56, 10), (50, 10)]
WICHTEL_PLATZ = (51, 6)                        # hier landet der Wichtel (links, unten)
LETZTES = (52, 6)                              # … und hier das letzte Paket auf ihm

# Wichtel (Blick nach rechts): w Bommel, m Mütze, h Haut, k Auge, j Jacke, b Hose
STEHT = ["....w",
         ".mmm.",
         "mmmmm",
         ".hhk.",
         ".hhh.",
         "jjjjj",
         ".b.b."]
SCHIEBT = ["....w.",
           ".mmm..",
           "mmmmm.",
           ".hhk..",
           ".hhh..",
           "jjjjjh",
           "b...b."]
GEHT = [STEHT, ["....w", ".mmm.", "mmmmm", ".hhk.", ".hhh.", "jjjjj", "b...b"]]
RUTSCHT = ["h..w..h",
           "j.mmm.j",
           "jmmmmmj",
           "j.hhk.j",
           ".jjjjj.",
           "..jjbbb"]
SITZT = ["...w...",
         "..mmm..",
         ".mmmmm.",
         "..hhk..",
         ".jjjjj.",
         "h.jjbbh"]
GUCKT = [".mmm.",
         "mmmmm",
         ".khk."]
WICHTEL_F = {"w": WEISS, "m": MUETZE, "h": HAUT, "k": AUGE, "j": JACKE, "b": HOSE}

TAKT = 24
SCHUB = [16 + TAKT * i for i in range(5)]      # Wichtel schubst Paket i an (Bild)
FALL, SCHIEBEN, RUTSCHEN, FLUG = 8, 4, 24, 8
WICHTEL_RUTSCHT = 130                          # springt selbst auf die Rutsche
HUPF = 6                                       # Sprung vom Podest auf die Bahn
LETZTES_FAELLT = 150                           # das letzte Paket fällt auf das Podest …
LETZTES_GLEITET = 162                          # … und kippt von selbst auf die Rutsche
GUCKEN, SINKEN, HOCH = 208, 224, 250           # schaut heraus, Aufzug sinkt, leere Bühne kommt
LAMPE_X = 28


def rutsche_y(x):
    """Oberkante der Bahn: steil los, eine Welle in der Mitte, unten eine kleine Schanze."""
    x = min(max(x, RUTSCHE_VON), RUTSCHE_BIS)
    s = (x - RUTSCHE_VON) / (RUTSCHE_BIS - RUTSCHE_VON)
    y = round(PODEST_Y + 6 * s + 2.2 * math.sin(2 * math.pi * s))
    return 11 if x >= RUTSCHE_BIS - 1 else y


def auf_rutsche(x, breite=5):
    """Unterkante einer Figur mit linkem Rand x: sitzt mit der Mitte auf der Bahn."""
    return rutsche_y(round(x) + breite // 2) - 1


def paket(bild, x, y_unten, nr):
    papier, band = PAPIER[nr]
    bild.figur(round(x), round(y_unten) - 3, PAKET, {"p": papier, "b": band})


def raum(bild, tief):
    """Lagerwand mit Lampe, Podest, Rutsche, Boden; Aufzugsbühne nur, wenn sie oben ist."""
    bild.rechteck(0, 15, AUFZUG_X, 1, BODEN)
    bild.rechteck(0, PODEST_Y, RUTSCHE_VON, 1, PODEST)
    bild.rechteck(3, PODEST_Y + 1, 2, 15 - PODEST_Y - 1, STUETZE)
    bild.rechteck(LAMPE_X, 0, 1, 2, STUETZE)
    bild.rechteck(LAMPE_X - 1, 2, 3, 1, GOLD)
    for x in STUETZEN:
        y = rutsche_y(x) + 2
        bild.rechteck(x, y, 2, 15 - y, STUETZE)
    for x in range(RUTSCHE_VON, RUTSCHE_BIS + 1):
        y = rutsche_y(x)
        bild.setze(x, y, SILBER)
        bild.setze(x, y + 1, WANGE)
    if tief <= 0:
        bild.rechteck(AUFZUG_X, 15, B - AUFZUG_X, 1, BUEHNE)


def rutschen(t, ziel, breite=5):
    """(x, y_unten) einer Figur t Bilder, nachdem sie oben auf die Bahn kam; danach Flug zum Ziel."""
    zx, zy = ziel
    x0, x1 = RUTSCHE_VON - 1, RUTSCHE_BIS - breite + 2
    if t < RUTSCHEN:                                 # immer schneller hinunter
        x = x0 + (x1 - x0) * (t / RUTSCHEN) ** 1.6
        return x, auf_rutsche(x, breite)
    t -= RUTSCHEN
    y0 = auf_rutsche(x1, breite)
    if t < FLUG:                                     # über die Schanze im Bogen auf den Stapel
        a = t / FLUG
        return x1 + (zx - x1) * a, y0 + (zy - y0) * a - 12 * a * (1 - a)
    t -= FLUG
    return zx, zy - (1 if t in (1, 2) else 0)        # federt kurz nach


def paket_weg(t, ziel, schieben=SCHIEBEN):
    """Paket auf dem Podest t Bilder nach dem Anschub."""
    if t < schieben:
        return 5 + (RUTSCHE_VON - 1 - 5) * t / schieben, PODEST_Y - 1
    return rutschen(t - schieben, ziel)


def pakete(bild, f, tief, nummern):
    """Pakete fallen durch die Klappe aufs Podest, werden angeschubst und sausen hinunter;
    das letzte (Nr. 5) fällt, als der Wichtel schon fort ist, und kippt allein über die Kante."""
    for i in nummern:
        start = SCHUB[i] if i < 5 else LETZTES_GLEITET
        faellt = start - FALL - 2 if i < 5 else LETZTES_FAELLT
        if f < faellt or f >= HOCH:
            continue
        if f < start:
            paket(bild, 5, min(PODEST_Y - 1, (f - faellt) * 1.1), i)
            continue
        if i < 5:
            x, y = paket_weg(f - start, PLAETZE[i])
        else:
            x, y = paket_weg(f - start, LETZTES, schieben=6)
        paket(bild, x, y + tief, i)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        tief = round(max(0, f - SINKEN) * 0.8) if f < HOCH else 0
        raum(bild, tief)

        pakete(bild, f, tief, range(5))

        # Wichtel
        if f < 14:                                   # stapft herein
            x = round(-6 + f * 0.45)
            bild.figur(x, PODEST_Y - 7, GEHT[(f // 3) % 2], WICHTEL_F)
        elif f < WICHTEL_RUTSCHT:
            schiebt = any(0 <= f - s < SCHIEBEN + 1 for s in SCHUB)
            figur = SCHIEBT if schiebt else STEHT
            if f % 40 in (30, 31):                   # blinzelt
                figur = [z.replace("k", "h") for z in figur]
            bild.figur(0, PODEST_Y - 7, figur, WICHTEL_F)
        else:
            t = f - WICHTEL_RUTSCHT
            ende = LETZTES_GLEITET + 6 + RUTSCHEN + FLUG     # das letzte Paket landet auf ihm
            if t < HUPF:                             # hüpft vom Podest auf die Bahn
                a = t / HUPF
                x = a * (RUTSCHE_VON - 1)
                y = PODEST_Y - 1 - 4 * a * (1 - a) * 1.2
                bild.figur(round(x), round(y) - 5, RUTSCHT, WICHTEL_F)
            elif t < HUPF + RUTSCHEN + FLUG + 3:
                x, y = rutschen(t - HUPF, WICHTEL_PLATZ, breite=7)
                bild.figur(round(x), round(y) - 5, RUTSCHT if (f // 3) % 2 or t > HUPF + RUTSCHEN else SITZT,
                           WICHTEL_F)
            elif f < ende:                           # sitzt oben und winkt
                wx, wy = WICHTEL_PLATZ
                bild.figur(wx, wy - 5, RUTSCHT if (f // 5) % 2 else SITZT, WICHTEL_F)
            elif f < HOCH:                           # liegt unter dem Paket, dann schaut er heraus
                wx, wy = WICHTEL_PLATZ
                if f < GUCKEN:                       # Beine zappeln unter dem Paket hervor
                    bild.rechteck(wx + 6, wy + tief - (f // 3) % 2, 2, 1, HOSE)
                    bild.setze(wx, wy - 1 + tief, HAUT)
                else:
                    lx, ly = LETZTES
                    y = ly - 6 + tief
                    blinzeln = (f - GUCKEN) % 14 in (9, 10)
                    bild.figur(lx, y, GUCKT[:2] + [".hhh."] if blinzeln else GUCKT, WICHTEL_F)
                    bild.setze(lx - 1, y + 3, HAUT)
                    bild.setze(lx + 5, y + 3, HAUT)
                    bild.setze(wx + 7, wy + tief, HOSE)
        pakete(bild, f, tief, [5])                   # das letzte Paket fliegt vor dem Wichtel
        aufprall = f - (LETZTES_GLEITET + 6 + RUTSCHEN + FLUG)
        if 0 <= aufprall < 4:                        # Sternchen beim Aufprall
            for dx, dy in ((-2, 2), (6, 1), (-1, 5), (7, 4)):
                if (dx + aufprall) % 2:
                    bild.setze(LETZTES[0] + dx, dy, GELB)
        bild.rechteck(5, 0, 6, 1, KLAPPE)            # Klappe, aus der die Pakete fallen
        liste.append(bild)
    return liste
