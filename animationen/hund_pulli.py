"""Der Hund bekommt einen Weihnachtspulli und legt sich beschämt hin, die Katze lacht ihn aus. Dann bekommt auch die Katze einen Pulli, und der Hund ist wieder froh."""
from basis import WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "hund_pulli"
TITEL = "Der Hund im Weihnachtspulli"
MODELL = "Opus 5.5"

WURF1, LIEGT, KATZE, WURF2, FROH = 44, 70, 100, 158, 176
PULLI = {"p": (220, 20, 40), "q": (0, 160, 60)}


def anziehen(zeilen, zeilen_nr, spalten):
    out = []
    for y, z in enumerate(zeilen):
        if y in zeilen_nr:
            z = "".join(("p" if y % 2 else "q") if x in spalten and c not in ".bcd" else c for x, c in enumerate(z))
        out.append(z)
    return out


def hund(bild, f, x, haltung, pulli):
    z, farben = gestalt("hund", haltung, f // 4 % len(__import__("baukasten").FIGUREN["hund"]["haltungen"][haltung]))
    if pulli:
        z = anziehen(z, (2, 3) if haltung != "liegt" else (1, 2, 3), range(2, 10))
    bild.figur(x - 6, 14 - len(z), z, {**farben, **PULLI})


def katze(bild, f, x, haltung, pulli, wackelt):
    z, farben = gestalt("katze", haltung)
    if pulli:
        z = anziehen(z, (3, 4, 5) if haltung == "steht" else (4, 5, 6), range(1, 9))
    bild.figur(x - 6 + (f // 3 % 2 if wackelt else 0), 14 - len(z), z, {**farben, **PULLI}, spiegeln=True)


def extra(bild, f, leer):
    # der Hund
    if f < 40:
        hx = round(zwischen(f, 0, 38, -8, 20))
        hund(bild, f, hx, "geht" if f < 38 else "steht", False)
    elif f < FROH:
        hund(bild, f, 20, "liegt" if LIEGT <= f else "steht", f >= WURF1 + 10)
    else:
        hund(bild, f, 20, "steht", True)
    if WURF1 <= f < WURF1 + 10:                         # der Pulli fliegt
        px = round(zwischen(f, WURF1, WURF1 + 10, 31, 20))
        py = round(zwischen(f, WURF1, WURF1 + 10, 6, 9)) - (2 if f < WURF1 + 5 else 0)
        bild.rechteck(px - 2, py, 5, 2, PULLI["p"])
        bild.rechteck(px - 2, py + 1, 5, 1, PULLI["q"])
    # die Katze
    if f >= KATZE:
        kx = round(zwischen(f, KATZE, KATZE + 20, 72, 46))
        lacht = KATZE + 26 <= f < WURF2 + 8
        katze(bild, f, kx, "geht" if f < KATZE + 20 else "steht", f >= WURF2 + 8, lacht)
    if WURF2 <= f < WURF2 + 8:
        px = round(zwischen(f, WURF2, WURF2 + 8, 38, 46))
        bild.rechteck(px - 2, 7, 4, 2, PULLI["p"])
        bild.rechteck(px - 2, 8, 4, 1, PULLI["q"])
    if FROH <= f < FROH + 40 and f // 6 % 2:            # der Hund wedelt
        bild.setze(14, 9, (235, 225, 205))


bilder = szene("kammer", [
    fig("tannenbaum", P(0, 58), P(250, 58)),
    fig("kind_pink", P(0, 34, **L), P(WURF1 - 4, 34, **L), P(WURF1, 34, haltung="winkt", **L), P(WURF1 + 8, 34, **L), P(WURF2, 34, haltung="winkt", **R), P(WURF2 + 8, 34, **R), P(FROH, 34, haltung="jubelt", bewegung="huepfen"), P(250, 34, haltung="jubelt"))],
    [eff("ausruf", WURF1 + 14, 16, 20, 2), eff("frage", LIEGT + 10, 24, 20, 4), eff("note", KATZE + 30, 20, 46, 2), eff("note", KATZE + 44, 20, 48, 2), eff("ausruf", WURF2 + 9, 16, 46, 2), eff("herz", FROH + 4, 24, 20, 3), eff("herz", FROH + 16, 24, 46, 3)], ende=250, extra=extra)
