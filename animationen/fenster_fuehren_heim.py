"""Die kleine Maus hat sich in der dunklen Nacht verlaufen und weint. Da geht im ersten Haus das Licht an und dann im nächsten und wieder im nächsten, und so führen die hellen Fenster sie Schritt für Schritt durch das Dorf. Vor dem letzten steht ihre Mama im Schnee und nimmt sie in den Arm."""
from szene import szene
from _beiwerk import ausruf
from _form import mal
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _zettelkasten import tropfen_rollt

NAME = "fenster_fuehren_heim"
TITEL = "Die Fenster zeigen den Weg"
MODELL = "Opus 5.6"

DUNKEL, DUNKEL_D, WEISS, LICHT, SCHEIN, AUS = (44, 54, 126), (34, 42, 104), (214, 222, 250), (255, 226, 110), (255, 238, 180), (24, 30, 78)
FARBEN = ((214, 84, 80), (70, 130, 214), (60, 160, 110), (226, 130, 60))
HAEUSER = (22, 52, 82, 116)                             # linke Spalte jedes Hauses auf der langen Straße
LICHTER = (44, 82, 120, 158)                            # hier geht jeweils das Licht an
SIEHT, HEIM, ENDE = 188, 204, 268


def hinten(bild, f, leer):
    winternacht(bild, leer, ((8, 2), (21, 4), (37, 1), (49, 3), (60, 5)))


def haus(b, x, k, an):
    """Kleines Haus, 19 breit: dunkel, bis das Licht angeht, dann bunt und mit hellem Schein im Schnee."""
    c = FARBEN[k] if an else DUNKEL
    b.rechteck(x, 5, 19, 9, c)
    for r in range(4):
        b.rechteck(x - 1 + 2 * (3 - r) - 1, 1 + r, 23 - 4 * (3 - r), 1, WEISS if r < 3 else (255, 255, 255) if an else WEISS)
    b.rechteck(x + 3, 6, 6, 5, LICHT if an else AUS)
    b.rechteck(x + 12, 7, 4, 7, (120, 66, 70) if an else DUNKEL_D)
    if an:
        b.rechteck(x + 5, 6, 1, 5, SCHEIN)
        b.rechteck(x + 3, 8, 6, 1, SCHEIN)
        b.rechteck(x, 14, 13, 1, (255, 232, 150))


def mama(b, x, y, f, froh):
    """Die große Maus von der Seite im rosa Kleid, 9 breit und 9 hoch, schaut nach links."""
    z = ["....aa...", "..bbaab..", ".bbbbbb..", "nbkbbbb..", ".bbbbbb..", "..ppppp..", ".bpppppb.", ".ppppppp.", "..bb.bb.a"]
    if f % 50 in (6, 7, 8) or froh and (f // 9) % 2:
        z[3] = "nbbbbbb.."
    mal(b, x + 0.5, y, z, {"a": (255, 120, 160), "b": (190, 194, 220), "k": (10, 10, 24), "n": (255, 120, 160), "p": (255, 90, 170)})


def extra(bild, f, leer):
    # sie geht immer erst los, wenn das nächste Fenster leuchtet
    mx = wegpunkt(f, ((LICHTER[0] + 10, 10), (LICHTER[1] - 8, 41), (LICHTER[1] + 8, 43), (LICHTER[2] - 6, 72), (LICHTER[2] + 8, 74), (LICHTER[3] - 6, 102), (SIEHT - 10, 102), (HEIM, 104)))
    cam = round(wegpunkt(f, ((LICHTER[0] + 10, 0), (LICHTER[1] - 8, 22), (LICHTER[1] + 8, 24), (LICHTER[2] - 6, 52), (LICHTER[2] + 8, 54), (LICHTER[3] + 4, 74))))
    for k, x in enumerate(HAEUSER):
        if -24 < x - cam < 66:
            haus(bild, x - cam, k, f >= LICHTER[k])
    x = mx - cam
    laeuft = LICHTER[0] + 10 < f < LICHTER[3] - 6
    froh = f >= HEIM
    # vor dem letzten Haus wartet die Mama
    if f >= LICHTER[3]:
        m = wegpunkt(f, ((SIEHT - 8, 110), (HEIM, 111)))
        mama(bild, m - cam, 13 - (huepft(f, 1, 9) if froh else 0), f, froh)
    weint = f < LICHTER[0] + 8
    maus(bild, x + ((f // 2) % 2 if weint and f > 8 else 0), 13 - (huepft(f + 4, 2, 9) if froh else (f // 3) % 2 if laeuft else 0), f, schal=(90, 210, 255))
    if weint and f >= 6:
        tropfen_rollt(bild, round(x) + 3, 11, f)
    if LICHTER[0] + 2 <= f < LICHTER[0] + 14 or LICHTER[3] + 4 <= f < SIEHT - 10:
        ausruf(bild, round(x) + (0 if f < LICHTER[1] else 3), 3)
    if froh and f > HEIM + 6:
        herzchen(bild, 30, 0 + (f // 10) % 2)


bilder = sparblende(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208))
