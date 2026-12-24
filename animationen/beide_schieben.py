"""Der Bär schiebt von links an der riesigen Schneekugel, doch sie rollt immer wieder zurück, denn auf der anderen Seite schiebt der Pinguin. Beide laufen gleichzeitig herum, um nachzuschauen, und schieben wieder gegeneinander. Erst beim nächsten Mal treffen sie sich, lachen und schieben zusammen, und die Kugel saust davon."""
import math

from szene import szene
from _beiwerk import ausruf, frage, tropfen
from _gestalten import huepft
from _krabbelkiste import schneekugel
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import herzchen, pingu
from _wunderkammer import schaubaer

NAME = "beide_schieben"
TITEL = "Wer schiebt denn da?"
MODELL = "Opus 5.6"

S1, STOPP1, TAUSCH1, S2, STOPP2, TAUSCH2, TREFFEN, ZUSAMMEN, WEG, FROH, ENDE = 12, 66, 78, 104, 150, 160, 186, 204, 226, 232, 276
R = 5.6


def hinten(bild, f, leer):
    winternacht(bild, leer, ((4, 2), (60, 3)))


def extra(bild, f, leer):
    froh = f >= FROH
    # die Kugel rollt hin und her
    if S1 <= f < STOPP1:
        off = 5 * math.sin((f - S1) * 2 * math.pi / 27)
    elif S2 <= f < STOPP2:
        off = -5 * math.sin((f - S2) * 2 * math.pi / 23)
    elif f >= ZUSAMMEN:
        u = f - ZUSAMMEN
        off = 0.075 * u * u
    else:
        off = 0
    kx = 32 + off
    # während sie herumlaufen, sind beide hinter der Kugel
    b_weg = ((TAUSCH1, -10), (S2 - 2, 10), (TAUSCH2, 10), (TREFFEN, -10))
    p_weg = ((TAUSCH1, 10), (S2 - 2, -10), (TAUSCH2, -10), (TREFFEN - 10, -10))
    bd, pd = wegpunkt(f, b_weg), wegpunkt(f, p_weg)
    if f >= TREFFEN - 10:                               # diesmal bleibt der Pinguin einfach stehen
        pd = wegpunkt(f, ((TREFFEN - 10, -10), (TREFFEN + 2, -18)))
    laeuft_b = TAUSCH1 <= f < S2 - 2 or TAUSCH2 <= f < TREFFEN
    laeuft_p = TAUSCH1 <= f < S2 - 2
    halt = min(off, 9)                                  # beim letzten Mal bleiben sie zurück und plumpsen hin
    bx, px = 32 + halt + bd, 32 + halt + pd
    drueckt = S1 <= f < STOPP1 or S2 <= f < STOPP2 or ZUSAMMEN <= f < WEG
    links_b = bd > 0
    zitt = (f // 3) % 2 if drueckt else 0
    hop_b = huepft(f, 2, 9) if froh else (f // 3) % 2 if laeuft_b else 0
    hop_p = huepft(f + 4, 2, 9) if froh else (f // 3) % 2 if laeuft_p else 0
    vorne = f >= TREFFEN
    if not vorne:
        schaubaer(bild, bx + (zitt if not links_b else -zitt), 13 - hop_b, f, blick=-1 if links_b else 1)
        pingu(bild, px + (-zitt if pd > 0 else zitt), 13 - hop_p, f, links=pd > 0, schal=(255, 90, 110))
    # die Kugel mit Dellen, damit man sie rollen sieht
    if kx < 74:
        schneekugel(bild, kx, 8, R)
        w = off / R
        for a, r, c in ((0.4, 3.4, (150, 172, 230)), (2.3, 3.6, (150, 172, 230)), (4.2, 3.0, (150, 172, 230)), (5.4, 1.2, (190, 206, 246))):
            x, y = kx + r * math.cos(a + w), 8 + r * math.sin(a + w)
            bild.rechteck(round(x), round(y), 2, 1, c)
    if vorne:
        pingu(bild, px, 13 - hop_p, f, schal=(255, 90, 110), froh=froh)
        schaubaer(bild, bx, 13 - hop_b, f, blick=1 if f >= ZUSAMMEN and not froh else 0 if froh else -1, froh=froh or TREFFEN + 6 <= f < ZUSAMMEN - 4)
    # Schweißtropfen, Fragezeichen und endlich ein Lachen
    if drueckt and f < STOPP2:
        tropfen(bild, f, round(bx) - (4 if not links_b else -4), 5, weit=-1 if not links_b else 1)
        tropfen(bild, f + 4, round(px) + (4 if pd > 0 else -4), 4, weit=1 if pd > 0 else -1)
    for a, e in ((STOPP1, TAUSCH1), (STOPP2, TAUSCH2)):
        if a + 1 <= f < e + 2:
            frage(bild, round(32 + bd) - 1, 0, (255, 214, 0))
            frage(bild, round(32 + pd) - 1, 0, (255, 214, 0))
    if TREFFEN <= f < ZUSAMMEN - 6:
        ausruf(bild, 23, 0)
        ausruf(bild, 14, 0)
    if f >= ZUSAMMEN:
        for k in range(3):                              # Schnee stiebt hinter der Kugel auf, nie auf dem Bären
            if kx - 7 - 2 * k > bx + 4:
                bild.setze(kx - 7 - 2 * k, 13 - (f + k) % 3, (240, 246, 255))
    if froh and f > FROH + 6:
        herzchen(bild, 27, (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
