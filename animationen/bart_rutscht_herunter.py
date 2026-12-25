"""Der Weihnachtsmann bringt der Maus ein Paket, doch unter seiner Mütze schauen zwei runde braune Ohren heraus. Sie wundert sich, da rutscht ihm der Bart herunter, und es ist der Bär. Er wird ganz verlegen, da setzt sie sich selbst den Bart auf, und beide lachen."""
from szene import szene
from _beiwerk import ausruf, frage
from _form import anteil, mal, tannenbaum
from _gestalten import huepft
from _knopfdose import mausvorne
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import stube
from _rumpelkammer import lampen, spitzenstern
from _setzkasten import herzchen
from _stell import zu
from _zettelkasten import paeckchen

NAME = "bart_rutscht_herunter"
TITEL = "Der Bart sitzt nicht fest"
MODELL = "Opus 5.6"

WAND = (70, 66, 140)
BAER = ["......ww....", "....rrrr....", "bb.rrrrrr.bb", "bobwwwwwwbob", ".bbbbbbbbbb.", ".bbkbbbbkbb.", ".bbbnnnnbbb.", ".bbnnkknnbb.", "rrbnnnnnnbrr", "rrrbnmmnbrrr", "rrrryyyyrrrr", ".rrrrrrrrrr.", ".kkk....kkk."]
BF = {"w": (255, 255, 255), "r": (236, 40, 58), "b": (190, 114, 54), "o": (240, 180, 130), "n": (245, 208, 155), "k": (30, 16, 40), "m": (190, 40, 80), "y": (255, 205, 50)}
BART = ["wwwd..dwww", "wwwwwwwwww", ".wwwwwwww.", "..wwwwww..", "...wwww..."]
BARTKLEIN = ["dwwwwwd", "dwwwwwd", ".dwwwd."]
BARTF = {"w": (250, 251, 255), "d": (170, 184, 232)}
KOMMT, DA, STAUNT, RUTSCHT, LIEGT, HIN, HEBT, TRAEGT, LACHT, ENDE = 6, 62, 78, 108, 122, 152, 170, 182, 194, 270


def baer(b, x, y, f, geht=False, froh=False, blick=0, schreck=False, rot=False):
    """Bär als Weihnachtsmann von vorn, 12 breit und 13 hoch."""
    z = list(BAER)
    if zu(f, 50, 16) or froh and (f // 9) % 2:
        z[5] = ".boobbbboob."
    elif blick < 0:
        z[5] = ".bkbbbbkbbb."
    if not froh and not schreck:
        z[9] = "rrrbnnnnbrrr"
    if geht and (f // 4) % 2:
        z[-1] = "...kkkkkk..."
    mal(b, x, y, z, {**BF, "k": BF["k"]})
    x0 = round(x) - 6
    b.rechteck(x0 + 1, round(y), 3, 1, (120, 84, 130))   # die Stiefel, hell genug für den Boden
    b.rechteck(x0 + 8, round(y), 3, 1, (120, 84, 130))
    if rot:                                             # verlegene rote Backen
        b.setze(x0 + 2, round(y) - 6, (255, 110, 110))
        b.setze(x0 + 9, round(y) - 6, (255, 110, 110))


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    for b in (bild, leer):
        tannenbaum(b, 8, 4, 12)
        spitzenstern(b, 8, 0)
    lampen(bild, ((7, 7), (10, 9), (5, 10), (8, 11), (12, 12), (3, 12)), f, takt=16)
    # der Bär kommt mit dem Paket
    bx = wegpunkt(f, ((KOMMT, 71), (DA, 48)))
    geht = KOMMT < f < DA
    schritt = (f // 4) % 2 if geht else 0
    froh = f >= LACHT
    hop = huepft(f, 1, 9) if froh else 0
    baer(bild, bx, 13 - schritt - hop, f, geht, froh=froh, blick=-1 if f >= LIEGT else 0, schreck=RUTSCHT + 4 <= f < HIN, rot=RUTSCHT + 6 <= f < LACHT)
    px = bx - 12
    if f < DA + 8:
        q = anteil(f, DA, DA + 8)
        paeckchen(bild, px, 13 - round(2 * (1 - q)), 6, 5, (90, 180, 255), (255, 230, 110))
    else:
        paeckchen(bild, px, 13, 6, 5, (90, 180, 255), (255, 230, 110))
    # die Maus und der Bart
    mx = wegpunkt(f, ((HIN - 16, 23), (HIN, 26)))
    mhop = huepft(f, 2, 9) if froh else huepft(f, 1, 6) if HIN - 16 <= f < HIN else 0
    mausvorne(bild, mx, 13 - mhop, f, staunt=DA + 10 <= f < HIN - 16, froh=HIN <= f < HEBT)
    if f < RUTSCHT:
        by = 11 - schritt
        mal(bild, bx, by, BART, BARTF)
        bild.rechteck(round(bx) - 1, by - 4, 2, 1, BF["n"])
        bild.rechteck(round(bx) - 1, by - 3, 2, 1, BF["k"])
    elif f < LIEGT:                                     # er rutscht herunter, erst ein Stück, dann ganz
        p = anteil(f, RUTSCHT, LIEGT)
        mal(bild, bx, round(11 + 2 * p * p), BART, BARTF)
    elif f < HIN:
        mal(bild, bx, 13, BART, BARTF)
    else:                                               # sie nimmt ihn und setzt ihn sich auf
        p = anteil(f, HIN, TRAEGT)
        x = bx + (mx + 0.5 - bx) * p
        y = 13 - 16 * p * (1 - p) * 0.9
        mal(bild, x, round(y) - (mhop if p >= 1 else 0), BARTKLEIN if p > 0.7 else BART, BARTF)   # Augen und Nase bleiben frei
    if STAUNT <= f < RUTSCHT:
        frage(bild, 23, 0)
    if RUTSCHT + 8 <= f < HIN - 14:
        ausruf(bild, 23, 0)
    if f >= LACHT + 12:
        herzchen(bild, 33, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 200)
