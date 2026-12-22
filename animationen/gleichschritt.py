"""Drei große Zinnsoldaten marschieren stolz mit der Nase in der Luft über den Tisch, nur der kleine vierte kommt immer aus dem Takt, da ist der Tisch zu Ende. Die drei marschieren einfach weiter und purzeln einer nach dem anderen hinunter, der kleine hat aufgepasst, hilft ihnen auf, und nun marschiert er vorneweg."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft
from _form import mal
from _gestalten import wurf
from _raffen import gerafft
from _stell import zimmer, zu
from _werkbank import gedreht

NAME = "gleichschritt"
TITEL = "Links, zwo, drei, plumps"
MODELL = "Opus 5.6"

WAND = (54, 30, 84)
TISCH, TISCH_D = (226, 150, 84), (150, 92, 60)
GROSS = [".kkk.", ".kkk.", ".kyk.", ".hhhn", ".hhh.", "rrrrr", "rywyr", "rrrrr", ".bbb.", ".b.b."]
KLEIN = [".kkk.", ".kyk.", ".hhk.", ".hhh.", "rrwrr", ".rrr.", ".b.b."]
FARBEN = {"k": (96, 130, 250), "y": (255, 215, 70), "h": (250, 210, 175), "n": (250, 170, 140), "r": (235, 45, 60), "w": (255, 255, 255), "b": (96, 130, 250), "a": (20, 14, 40)}
OBEN, UNTEN, KANTE = 10, 14, 40                         # Tischplatte (Zeile darunter), Boden, Tischkante
HALT, SPRINGT, UNTEN_AN, TATA, FORT, NEU, STEHT, ENDE = 84, 108, 126, 130, 152, 178, 222, 254
FAELLT = (62, 74, 86)                                   # hier tritt jeder der drei ins Leere
LIEGT = (55, 49, 43)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (120, 70, 90), (70, 40, 70), 15)
    for b in (bild, leer):
        b.rechteck(0, OBEN, KANTE + 1, 1, TISCH)
        b.rechteck(0, OBEN + 1, KANTE, 1, TISCH_D)
        b.rechteck(KANTE - 5, OBEN + 2, 2, 3, TISCH_D)
        b.rechteck(3, OBEN + 2, 2, 3, TISCH_D)


def soldat(b, x, y, f, klein=False, takt=0, geht=False, augen=True):
    """Zinnsoldat, 5 breit; groß 9 hoch (Nase in der Luft), klein 7 hoch."""
    z = list(KLEIN if klein else GROSS[1:])
    if klein and zu(f, 40, 15):
        z[2] = ".hhh."
    if geht:
        z[-1] = ".b..b" if (f // 6 + takt) % 2 else "..bb."
        if not klein:
            z[-2] = ".bbb."
    mal(b, x, y, z, FARBEN)
    if not klein and augen:                             # die großen haben die Augen stolz geschlossen
        b.setze(round(x - 2.5) + 2, round(y) - 6, (150, 90, 90))


def trompete(b, x, y, links=False):
    s = -1 if links else 1
    b.rechteck(min(x + 3 * s, x + 5 * s), y - 4, 3, 1, (255, 215, 70))
    b.rechteck(x + 6 * s, y - 5, 1, 3, (255, 215, 70))


def extra(bild, f, leer):
    # die drei Großen
    for k in range(3):
        t = FAELLT[k]
        auf = TATA + 6 * k                              # auf das Signal springen sie wieder auf
        if f < t:
            x = KANTE + 3 - 0.8 * (t - f)
            soldat(bild, x, OBEN - 1 - ((f // 6) % 2), f, geht=True)          # alle im gleichen Takt
        elif f < t + 14:                                # hinunter mit einem Purzelbaum
            p = (f - t) / 14
            x, y = wurf(p, KANTE + 3, OBEN - 5, LIEGT[k], UNTEN - 3, 1)
            gedreht(bild, x, y, GROSS[1:], FARBEN, 3.14 * p)
        elif f < auf:                                   # die Beine in der Luft
            z = [r for r in reversed(GROSS[1:])]
            if (f // 5 + k) % 2:
                z[0] = "b...b"
            mal(bild, LIEGT[k], UNTEN, z, FARBEN)
        elif f < FORT:
            soldat(bild, LIEGT[k], UNTEN - (huepft(f - auf, 2, 8) if f < auf + 8 else 0), f)
        elif f < NEU + 6:
            soldat(bild, LIEGT[k] + 0.9 * (f - FORT), UNTEN - ((f // 6) % 2), f, geht=True)
        else:                                           # noch einmal über den Tisch, jetzt hinter dem Kleinen her
            x = min(29 - 6 * k, 29 - 6 * k - 0.9 * (STEHT - f))
            soldat(bild, x, OBEN - 1 - ((f // 6) % 2 if f < STEHT else huepft(f, 1, 8)), f, geht=f < STEHT)
    # der Kleine, immer aus dem Takt
    if f < HALT:
        x = KANTE - 5 - 0.8 * (HALT - f)
        soldat(bild, x, OBEN - 1 - (((f + 3) // 4) % 2) * 2, f, klein=True, takt=1, geht=True)
    elif f < SPRINGT:
        soldat(bild, KANTE - 5, OBEN - 1 - (huepft(f, 1, 6) if f > HALT + 14 else 0), f, klein=True)
        ausruf(bild, KANTE - 10, 1)
    elif f < UNTEN_AN:                                  # mit einem Satz über alle drei hinweg
        p = (f - SPRINGT) / (UNTEN_AN - SPRINGT)
        x = KANTE - 5 + (61 - KANTE + 5) * p
        y = OBEN - 1 - 3 * min(1, p * 5) if p < 0.78 else 6 + 8 * ((p - 0.78) / 0.22) ** 1.5
        soldat(bild, x, y, f, klein=True)
    elif f < FORT:
        z = list(KLEIN)
        mal(bild, 61, UNTEN, z, FARBEN, links=True)
        if f >= TATA - 2:                               # tatü – die Trompete schräg nach oben
            for k in range(4):
                bild.setze(59 - k // 2, UNTEN - 5 - k, (255, 215, 70))
            bild.rechteck(56, UNTEN - 9, 3, 1, (255, 215, 70))
            if (f // 4) % 2:
                bild.setze(55, UNTEN - 11, (255, 250, 200))
                bild.setze(58, UNTEN - 12, (255, 250, 200))
    elif f < NEU:
        x = 61 + 0.9 * (f - FORT)
        soldat(bild, x, UNTEN - ((f // 6) % 2) * 2, f, klein=True, geht=True)
        trompete(bild, round(x), UNTEN - ((f // 6) % 2) * 2)
    else:                                               # jetzt geht er voran und bleibt vor der Kante stehen
        x = min(KANTE - 5, KANTE - 5 - 0.9 * (STEHT - f))
        y = OBEN - 1 - (((f // 6) % 2) if f < STEHT else huepft(f, 1, 8))
        soldat(bild, x, y, f, klein=True, geht=f < STEHT)
        trompete(bild, round(x - 0.5), y)
        if f > STEHT:
            herz(bild, 54, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 212)
