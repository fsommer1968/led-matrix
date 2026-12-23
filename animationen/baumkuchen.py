"""Im Winterwald steht eine riesige Tanne mit einem goldenen Stamm, die Maus schnuppert daran, beißt hinein und strahlt, denn es ist Baumkuchen. Der kleine Bär kommt dazu, und sie futtern einen Ring nach dem anderen weg, die Tanne sinkt tiefer und tiefer, bis nur noch ein kleines Bäumchen im Schnee steht, genau richtig zum Schmücken."""
from szene import szene
from _beiwerk import herz
from _buehne import SCHATTEN, SCHNEE, draussen, weich
from _figurinen import stern
from _form import mal
from _gestalten import MF, huepft, maus
from _manege import funkeln
from _raffen import gerafft
from _sammelsurium import baerchen

NAME = "baumkuchen"
TITEL = "Der Baumkuchen im Wald"
MODELL = "Opus 5.6"

HIMMEL = (84, 156, 232)
TX = 32
RINGE, RINGE_D, GLASUR = (255, 208, 110), (200, 116, 56), (255, 240, 200)
GRUEN, GRUEN_H = (0, 130, 56), (190, 240, 220)
KRONE = (0, 1, 2, 3, 2, 4, 5)                              # halbe Breite je Zeile
KOMMT, BISS, FRISST, TAKT, SATT, SCHMUCK, ENDE = 10, 34, 62, 18, 172, 190, 254
DICK = ["..aa....", "..bbbb..", "..bbkba.", ".bbbbbb.", ".bccccb.", "abccccb."]


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, SCHNEE, SCHATTEN)


def extra(bild, f, leer):
    # so viele Ringe sind schon aufgegessen; der unterste ist gerade dran
    u = f - FRISST
    weg = min(6, max(0, u // TAKT)) if u >= 0 else 0
    p = (u % TAKT) / TAKT if 0 <= u and weg < 6 else 0
    oben = weg - (1 - weich(p * TAKT, 0, 4) if weg and p * TAKT < 4 and weg < 6 else 0)     # ruckt weich nach
    if weg == 6:
        oben = 6 - (1 - weich(f, FRISST + 6 * TAKT, FRISST + 6 * TAKT + 4))
    s = round(oben)
    for k, halb in enumerate(KRONE):
        y = k + s
        bild.rechteck(TX - halb, y, 2 * halb + 1, 1, GRUEN)
        if k in (3, 6):
            bild.setze(TX - halb, y, GRUEN_H)
            bild.setze(TX + halb, y, GRUEN_H)
    for k in range(7 - weg):                            # der Stamm aus Baumkuchen
        y = 7 + s + k
        if y > 13:
            continue
        c = (RINGE, RINGE_D)[(k + weg) % 2] if weg < 6 else RINGE
        l, r = TX - 2, TX + 2
        if weg == 6:
            l, r = TX - 1, TX + 1
        elif y == 13 and u >= 0:                        # angebissen, abwechselnd von links und rechts
            biss = min(5, int(p * 7))
            if weg % 2:
                r -= biss
            else:
                l += biss
        elif y == 13 and f >= BISS:
            l += 1
        if r >= l:
            bild.rechteck(l, y, r - l + 1, 1, c)
            if weg < 6 and c == RINGE:
                bild.setze(r, y, GLASUR)
    satt = weich(f, FRISST + 20, SATT)
    dran = weg % 2 if 0 <= u and weg < 6 else None
    nah = weg < 2                                       # später hängen die Zweige tief, da futtern sie mit Abstand
    # die Maus links
    schnuppert = KOMMT + 14 <= f < BISS
    mx = -6 + 32 * weich(f, 0, KOMMT + 14) - 4 * weich(f, FRISST + 26, FRISST + 32) + (1 if schnuppert and (f // 3) % 2 else 0)
    if BISS <= f < BISS + 8:
        mx += 1
    if dran == 0:
        mx += (f // 3) % 2 + (1 if nah else 0)
    freut = BISS + 8 <= f < FRISST - 4 or f >= SCHMUCK + 10
    kaut = dran == 0 or f >= SATT
    blinzelt = freut and (f // 8) % 2 or kaut and (f // 4) % 3 == 0
    if satt < 0.6:
        maus(bild, mx, 13 - (huepft(f, 2, 8) if BISS + 8 <= f < FRISST - 4 else 0), f, zu_=blinzelt)
    else:                                               # ihr Bauch wird kugelrund
        z = [r.replace("k", "b") if blinzelt else r for r in DICK]
        mal(bild, mx - 1, 13, z, {**MF, "c": (224, 228, 246)})
    if BISS + 6 <= f < FRISST - 4:
        herz(bild, 16, 5 - (f // 9) % 2)
    # der kleine Bär rechts
    bx = 70 - 29 * weich(f, BISS + 6, FRISST + 6) + 2 * weich(f, FRISST + 26, FRISST + 32)
    if dran == 1:
        bx -= (f // 3) % 2 + (1 if nah else 0)
    baerchen(bild, bx, 13, f, geht=BISS + 6 <= f < FRISST + 6, froh=f >= SCHMUCK + 10, zu_=dran == 1 and (f // 4) % 3 == 0)
    if satt > 0.5:                                      # auch er bekommt einen Kugelbauch
        q = round(bx)
        bild.rechteck(q - 4, 11, 9, 2, (190, 114, 54))
        bild.rechteck(q - 2, 11, 5, 2, (235, 180, 115))
    if u >= 0 and weg < 6:                              # Krümel
        for k in range(2):
            q = TX - 3 - k if dran == 0 else TX + 3 + k
            bild.setze(q, 12 - (f // 2 + k) % 3, RINGE)
    # zum Schluss wird das Bäumchen geschmückt
    if f >= SCHMUCK:
        for k, (dx, y, c) in enumerate(((0, 8, (255, 70, 80)), (-2, 9, (255, 215, 60)), (2, 11, (90, 190, 255)), (-3, 12, (255, 120, 220)), (1, 12, (255, 70, 80)))):
            if f >= SCHMUCK + 5 * k:
                bild.setze(TX + dx, y, c if (f // 12 + k) % 3 else (255, 255, 255))
        p = weich(f, SCHMUCK + 10, SCHMUCK + 26)
        stern(bild, TX, 7 * p - 3)
        if p >= 1:
            funkeln(bild, f, TX, 4, weit=6)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
