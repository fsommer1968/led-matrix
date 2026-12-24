"""Am langen Tisch sitzen Bär, Hase und Maus beim Weihnachtsessen, und ein Stuhl ist noch frei. Draußen steht der kleine Pinguin ganz allein im Schnee und schaut durch das Fenster herein, und eine Träne kullert. Da sieht ihn die Maus, macht ihm die Tür auf, und nun ist kein Stuhl mehr leer."""
from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import baerchen
from _setzkasten import herzchen, pingu
from _spielkiste import haeschen
from _stoeberkiste import flaemmchen
from _zettelkasten import tropfen_rollt

NAME = "freier_stuhl"
TITEL = "Ein Stuhl ist noch frei"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D, NACHT = (150, 60, 90), (206, 128, 76), (134, 80, 60), (14, 22, 84)
SCHNEE, SCHATTEN, HOLZ, STUHL = (238, 242, 255), (150, 168, 226), (120, 60, 60), (255, 190, 80)
TUER = 45                                               # Hauswand von Spalte 45 bis 47
SIEHT, LAEUFT, AUF, REIN, SITZT, ENDE = 76, 90, 116, 130, 178, 264
FLOCKEN = ((50, 3), (61, 1), (59, 9))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 45, 14, WAND)
        b.rechteck(0, 14, 48, 1, BODEN)
        b.rechteck(0, 15, 48, 1, BODEN_D)
        b.rechteck(48, 0, 16, 14, NACHT)
        b.rechteck(48, 14, 16, 1, SCHNEE)
        b.rechteck(48, 15, 16, 1, SCHATTEN)
        b.rechteck(TUER, 0, 3, 14, HOLZ)
        b.rechteck(TUER, 3, 3, 4, (150, 210, 255))      # das Fenster


def stuhl(b, x):
    """Bauernstuhl von vorn: hohe hölzerne Lehne mit einem ausgesägten Herz."""
    b.rechteck(x - 3, 2, 7, 8, STUHL)
    b.setze(x - 3, 2, WAND)
    b.setze(x + 3, 2, WAND)
    for dx, dy, w in ((-2, 4, 2), (1, 4, 2), (-2, 5, 5), (-1, 6, 3), (0, 7, 1)):
        b.rechteck(x + dx, dy, w, 1, WAND)


def extra(bild, f, leer):
    offen = AUF <= f < REIN + 30
    for k, (x, y) in enumerate(FLOCKEN):
        yy = (y + f // 5 + k) % 15
        if yy < 14:
            bild.setze(x, yy, (226, 234, 255))
    if offen:                                           # die Tür steht offen, warmes Licht fällt hinaus
        bild.rechteck(TUER, 3, 3, 11, NACHT)
        bild.rechteck(48, 14, 9, 1, (255, 226, 150))
    froh = f >= SITZT + 6
    hop = (lambda v: huepft(f, 1, 9 + v)) if froh else (lambda v: 0)
    stuhl(bild, 36)
    baerchen(bild, 6, 9 - hop(0), f, froh=froh)
    haeschen(bild, 16, 10 - hop(1), f, froh=froh)
    px = wegpunkt(f, ((0, 56), (REIN - 6, 56), (SITZT - 10, 36), (ENDE, 36)))
    py = wegpunkt(f, ((SITZT - 24, 13), (SITZT - 10, 10)))
    geht = REIN - 6 <= f < SITZT - 10
    pingu(bild, px, py - (f // 3) % 2 * geht - hop(2), f, links=True, froh=froh, schal=(90, 220, 255), staunt=SIEHT <= f < REIN)
    if 20 <= f < SIEHT:
        tropfen_rollt(bild, 53, 9, f - 20)
    # der Tisch mit Tuch und Kerze
    bild.rechteck(1, 10, 39, 1, (246, 248, 255))
    bild.rechteck(1, 11, 39, 1, (206, 214, 246))
    for x in (3, 37):
        bild.rechteck(x, 12, 1, 2, (214, 132, 78))
    bild.rechteck(21, 7, 2, 3, (250, 250, 255))
    flaemmchen(bild, 21, 6, f // 2 * 2)
    # die Maus läuft über den Tisch zur Tür und kommt wieder zurück
    mx = wegpunkt(f, ((LAEUFT, 28), (LAEUFT + 10, 36), (AUF - 6, 42), (AUF + 2, 42), (REIN, 36), (REIN + 10, 28)))
    my = wegpunkt(f, ((LAEUFT + 10, 9), (AUF - 6, 13), (AUF + 2, 13), (REIN, 9)))
    maus(bild, mx, my - (huepft(f, 2, 9) if froh else 0), f, links=AUF + 2 <= f < REIN + 10 or f < SIEHT, schal=(90, 220, 120))
    if SIEHT <= f < LAEUFT:
        ausruf(bild, 28, 0)
    if f >= SITZT + 12:
        herzchen(bild, 28, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 196)
