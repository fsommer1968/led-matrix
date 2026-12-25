"""Auf dem Tisch liegen drei Kekse, und an der Wand hängt das Bild von einem Kater. Immer wenn die Maus hinausgeht, fehlt danach einer, und sie wundert sich. Beim dritten Mal dreht sie sich schnell um, und da beugt sich der Kater gerade aus seinem Rahmen und hat den letzten Keks im Maul."""
from szene import szene
from _form import zeichen
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import stube
from _wunderbeutel import katerkopf

NAME = "bild_hat_kruemel_am_mund"
TITEL = "Das Bild hat Krümel am Mund"
MODELL = "Opus 5.6"

WAND, GOLD, GOLD_D, INNEN = (70, 84, 170), (255, 206, 70), (206, 140, 40), (120, 210, 190)
KEKS, KEKS_D, WEISS, TISCH, TISCH_D = (236, 172, 90), (120, 60, 40), (255, 255, 255), (206, 128, 76), (150, 86, 56)
FELL = (255, 140, 40)
BX, Y = 32, 11                                          # Mitte vom Bild, Kinn vom Kater
KEKSE = (49, 54, 59)
GEHT1, KLAUT1, DA1, GEHT2, KLAUT2, DA2, GEHT3, KLAUT3, DREHT, LACHT, ENDE = 26, 46, 88, 112, 132, 172, 196, 208, 228, 258, 300


def keks(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 3, 2, 4, KEKS)
    b.rechteck(x - 2, y - 2, 4, 2, KEKS)
    b.setze(x - 1, y - 2, KEKS_D)
    b.setze(x, y - 1, KEKS_D)


def raus(f, t, weit, ende=True):
    """So weit beugt sich der Kater aus dem Rahmen: hinaus, zubeißen, wieder zurück."""
    return wegpunkt(f, ((t, 0), (t + 10, weit), (t + 14, weit), (t + 24, 0))) if ende else wegpunkt(f, ((t, 0), (t + 12, weit)))


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    bild.rechteck(BX - 9, 0, 19, 13, GOLD)              # Rahmen
    bild.rechteck(BX - 9, 12, 19, 1, GOLD_D)
    bild.rechteck(BX - 8, 1, 17, 11, INNEN)
    weit = raus(f, KLAUT1, 9) + raus(f, KLAUT2, 14)
    if f >= KLAUT3:
        weit = raus(f, KLAUT3, 19, False) if f < LACHT else wegpunkt(f, ((LACHT, 19), (LACHT + 16, 0)))
    weit = round(weit)
    gegessen = (f >= KLAUT1 + 12) + (f >= KLAUT2 + 12) + (f >= KLAUT3 + 13)
    # Tisch mit Teller
    bild.rechteck(45, 10, 19, 1, TISCH)
    bild.rechteck(47, 11, 2, 3, TISCH_D)
    bild.rechteck(60, 11, 2, 3, TISCH_D)
    bild.rechteck(46, 9, 17, 1, WEISS)
    for k, x in enumerate(KEKSE):
        if k >= gegessen:
            keks(bild, x, 8)
    if weit > 0:                                        # der lange Hals aus dem Bild
        bild.rechteck(BX - 3, 6, weit + 3, 5, FELL)
        bild.rechteck(BX - 3, 10, weit + 3, 1, (206, 92, 24))
        for x in range(BX, BX + weit - 5, 4):
            bild.rechteck(x, 6, 1, 3, (206, 92, 24))
    ertappt = DREHT <= f < LACHT
    kaut = KLAUT1 + 14 <= f < KLAUT1 + 38 or KLAUT2 + 14 <= f < KLAUT2 + 38
    lauert = KLAUT1 - 14 <= f < KLAUT1 or KLAUT2 - 14 <= f < KLAUT2 or KLAUT3 - 8 <= f < KLAUT3
    augen = "weit" if ertappt else "froh" if f >= LACHT + 16 and (f // 9) % 2 else "zu" if kaut and (f // 6) % 2 else "auf"
    katerkopf(bild, BX + weit, Y + (1 if kaut and (f // 3) % 2 else 0), 30 if not kaut else f, augen=augen, blick=1 if lauert or weit > 3 and not ertappt else -1 if ertappt else 0)
    if gegessen and f < KLAUT3 or f >= LACHT + 16:      # Krümel am Mund
        for dx, dy in ((-4, -1), (-3, 0), (3, -1), (4, 0)):
            bild.setze(BX + weit + dx, Y - 1 + dy, KEKS_D)
    if f >= KLAUT3 + 13 and f < LACHT + 16:
        keks(bild, BX + weit, Y + 1)
    # die Maus geht hinaus und kommt wieder
    x = wegpunkt(f, ((GEHT1, 14), (GEHT1 + 18, -6), (DA1 - 18, -6), (DA1, 14), (GEHT2, 14), (GEHT2 + 18, -6), (DA2 - 18, -6), (DA2, 14), (GEHT3, 14), (GEHT3 + 16, 6)))
    links = GEHT1 <= f < GEHT1 + 20 or GEHT2 <= f < GEHT2 + 20 or GEHT3 <= f < DREHT
    geht = any(t <= f < t + 18 for t in (GEHT1, DA1 - 18, GEHT2, DA2 - 18)) or GEHT3 <= f < GEHT3 + 16
    hop = (f // 3) % 2 if geht else huepft(f - DREHT, 3, 12) if DREHT <= f < DREHT + 12 else huepft(f, 2, 10) if f >= LACHT + 8 else 0
    maus(bild, x, 13 - hop, f, links=links, schal=(255, 100, 150))
    zeichen(bild, f, "frage", DA1, 22, 13, 2, (255, 230, 90))
    zeichen(bild, f, "frage", DA2, 22, 13, 2, (255, 230, 90))
    zeichen(bild, f, "ausruf", DREHT + 2, 28, 6, 1, (255, 230, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
