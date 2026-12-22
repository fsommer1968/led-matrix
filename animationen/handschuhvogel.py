"""Das Kind verliert seine roten Handschuhe, die an einer Schnur hängen, verlassen liegen sie im Schnee, da flattert erst der eine und dann der andere. Und wie ein roter Vogel fliegen sie über die Tannen dem Kind nach und schlüpfen ihm auf die kalten Hände."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft, weich
from _figurinen import kind
from _form import mal, strich
from _pfad import pfad
from _raffen import gerafft

NAME = "handschuhvogel"
TITEL = "Die fliegenden Handschuhe"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCH_D = (50, 96, 190), (236, 243, 255), (158, 180, 232)
ROT, WEISS, SCHNUR = (240, 40, 60), (255, 255, 255), (255, 236, 170)
HAND = ["...r..", "wrrrrr", "wrrrrr", "wrrrr."]        # Handschuh nach rechts, Daumen oben
TANNE = ["...w...", "..ggg..", ".ggggg.", "..ggg..", ".wgggw.", "ggggggg", "...b..."]
TF = {"g": (0, 120, 60), "w": (240, 246, 255), "b": (120, 72, 40)}
FAELLT, LINKS, RECHTS, HEBT, FLIEGT, ANKUNFT, SITZT, ENDE = 36, 74, 90, 104, 122, 178, 206, 254
LX = 22                                                 # hier bleiben sie liegen


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, SCHNEE, SCH_D)
    for k in range(5):
        y = (f // 3 + 7 * k) % 18 - 2
        if y < 14:
            bild.setze((k * 13 + 4 + (f // 12 + k) % 2) % 64, y, (190, 210, 250))
    if FLIEGT - 14 < f < SITZT:                         # Tannen ziehen vorbei: sie fliegen weit
        for k in range(5):
            x = 78 + 19 * k - 2.2 * (f - FLIEGT)
            if -6 < x < 70:
                mal(bild, x, 13, TANNE, TF)


def vogel(bild, x, y, w, still=False):
    """Zwei Handschuhe als Flügel, die Schnur als Leib; w = Flügelschlag von -1 (unten) bis 1 (oben)."""
    dy = -2.6 * w
    for s in (-1, 1):
        mal(bild, x + s * 6.5, y + dy + 1, HAND, {"r": ROT, "w": WEISS}, links=s < 0)
    strich(bild, [(x - 4, y + dy - 1), (x - 1, y + 1), (x + 1, y + 1), (x + 4, y + dy - 1)], SCHNUR)


def extra(bild, f, leer):
    # das Kind läuft durch den Schnee und verliert die Handschuhe
    if f < FAELLT + 34:
        x = -6 + 0.85 * f + (0.5 * (f - FAELLT) if f > FAELLT else 0)
        hopp = (f // 4) % 2
        kind(bild, x, 13 - hopp, f, geht=True, farben={"r": (255, 200, 50), "b": (60, 60, 190)})
        if f < FAELLT:                                  # sie baumeln links und rechts an der Schnur
            for s in (-1, 1):
                bild.rechteck(round(x) + (3 if s > 0 else -5), 11 - hopp + (f // 5) % 2, 2, 2, ROT)
                bild.setze(round(x) + (3 if s > 0 else -4), 10 - hopp, SCHNUR)
    if FAELLT <= f < HEBT:
        fall = weich(f, FAELLT, FAELLT + 8)
        x, y = LX, 7 + 6 * fall
        zl = f >= LINKS and (f // 3) % 2                # erst zuckt der eine, dann der andere
        zr = f >= RECHTS and (f // 3) % 2
        mal(bild, x - 6.5, y - (2 if zl else 0), HAND, {"r": ROT, "w": WEISS}, links=True)
        mal(bild, x + 6.5, y - (2 if zr else 0), HAND, {"r": ROT, "w": WEISS})
        strich(bild, [(x - 4, y - (2 if zl else 0)), (x - 1, y), (x + 1, y), (x + 4, y - (2 if zr else 0))], SCHNUR)
        if FAELLT + 12 <= f < LINKS:                    # es schneit auf sie
            for k in range(min(4, (f - FAELLT) // 7)):
                bild.setze(x - 8 + 5 * k, y - 3, WEISS)
    elif f >= HEBT and f < SITZT:
        w = math.sin(f * 0.75)
        x, y = pfad(f, [(HEBT, LX, 11), (FLIEGT, 28, 5), (FLIEGT + 20, 33, 6), (ANKUNFT - 14, 28, 5), (ANKUNFT + 8, 42, 4), (SITZT, 50, 8)])
        vogel(bild, x, y + 0.8 * w, w)
    # das frierende Kind weiter vorn
    if f >= ANKUNFT - 22:
        x = 50 + 24 * (1 - weich(f, ANKUNFT - 22, ANKUNFT))
        froh = f >= SITZT
        zittert = (f // 2) % 2 if not froh else 0
        hopp = huepft(f, 2, 8) if froh else 0
        kind(bild, x + zittert, 13 - hopp, f, links=f < SITZT, froh=froh, farben={"r": (255, 200, 50), "b": (60, 60, 190), "h": (245, 200, 165)})
        kx = round(x) + zittert
        if not froh:                                    # blaue Finger, weißer Atem
            bild.setze(kx - 3, 12, (130, 200, 255))
            bild.setze(kx + 2, 12, (130, 200, 255))
            if (f // 6) % 2:
                bild.rechteck(kx - 7, 9, 2, 1, (230, 240, 255))
            if ANKUNFT + 4 <= f:
                ausruf(bild, 60, 1)
        else:                                           # jetzt sitzen sie, und das Kind winkt damit
            hoch = (f // 7) % 2
            for s in (-1, 1):
                bild.rechteck(kx + (3 if s > 0 else -6), 9 - hopp - (3 if hoch else 0) + (0 if hoch else 1), 3, 3, ROT)
                bild.rechteck(kx + (3 if s > 0 else -4), 11 - hopp - (3 if hoch else 0) + (0 if hoch else 1), 1, 1, WEISS)
    if f >= SITZT + 6:
        herz(bild, 36, 4 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
