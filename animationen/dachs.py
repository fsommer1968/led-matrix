"""Dachs im Bau: Winternacht am verschneiten Hang, links der Bau – ein dunkles Loch mit Erdrand.
Im Dunkeln glimmt ein Auge, dann schiebt sich der Dachs langsam heraus: der große weiße Kopf mit dem
schwarzen Streifen von der Nase über das Auge bis zum Ohr, dahinter der graue Rücken. Er döst im
Stehen, gähnt weit und nickt kurz ein. Eine dicke Flocke trudelt vom Himmel und setzt sich ihm genau
auf die Nase: Er reißt das Auge auf, schnuppert, holt Luft und niest, dass der Schnee stiebt,
schüttelt den Kopf und zieht sich in den Bau zurück. Das Auge glimmt noch einmal, dann ist das Loch
wieder leer wie am Anfang – 255 Bilder.

Sparsam gezeichnet (09.12.2026, Neubau): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein Hang in einer gedämpften Farbe mit heller Kante in
wenigen breiten Stufen (jede Stufe kostet in jedem Bild rund zehn Bytes), ein Loch mit zwölf
gleichen Spalten, eine Tanne, eine Mondsichel, zwei Sterne und nur fünf kleine Flocken. Der Rücken
hat überall dieselbe Spalte. Die Bytes gehen an die Hauptfigur: Der Kopf ist 15 Pixel breit und 9 hoch
und steht im Profil vor dem gedämpften Schnee, damit Weiß und Schwarz beide zu sehen sind (das Loch
dahinter ist schwarz, dort zeigt sich der graue Rücken).
"""
import math

from basis import B, H, HELLBRAUN, NACHTBLAU, SCHWARZ, WEISS, Bild, dimmen

NAME = "dachs"
TITEL = "Dachs schaut aus dem Bau"
MODELL = "Fable xhigh"

HIMMEL = NACHTBLAU
KANTE = (215, 225, 250)                        # Oberkante des Schnees
SCHNEE = (56, 66, 110)                         # Hang, gedämpft und eher dunkel (große Fläche)
ERDE = HELLBRAUN                               # Rand des Baus
FLOCKE = (150, 160, 200)
STERN = (255, 240, 200)
MOND = (240, 230, 170)
TANNE = (0, 95, 35)
FELL_HELL = (150, 150, 168)                    # Rücken: oben hell, zum Bauch hin dunkel
FELL = (95, 95, 108)
FELL_DUNKEL = (50, 50, 60)
MAUL = (255, 50, 80)
AUGE_HALB = (150, 100, 30)                     # verschlafen
AUGE_AUF = (255, 210, 60)
AUGE_WEIT = (255, 255, 170)                    # erschrocken

STERNE = [(22, 0, 0, 32), (44, 2, 13, 40)]     # x, y, Phase, Periode
FLOCKEN = [(3, 3, 2.0, 1), (31, 4, 11.0, 2), (43, 3, 6.0, 1), (54, 4, 15.0, 2), (62, 3, 18.0, 1)]   # x, Runden, Phase, Schwanken
MOND_X, TANNE_X = 50, 59

# Bau: Erdrand Spalten 9–26, innen 10–25, reicht bis zum unteren Bildrand
LOCH_L, LOCH_R, LOCH_OBEN = 10, 25, 5
KOPF_Y = 6                                     # oberste Zeile des Kopfes (Ohr)
X_DRIN, X_HALB, X_DRAUSSEN = 9, 17, 25         # linke Spalte des Kopfes: im Dunkeln, halb, ganz heraus

# Dachs im Profil, Blick nach rechts: 20 Spalten Rücken (füllt den Gang auch beim Niesen), 15 Spalten Kopf.
# h, g, d Fell (hell, mittel, dunkel), k schwarz, w weiß, a Auge, n Nase, r Maul
RUECKEN = ["....................",
           "hhhhhhhhhhhhhhhhhh..",
           "gggggggggggggggggggg",
           "gggggggggggggggggggg",
           "gggggggggggggggggggg",
           "dddddddddddddddddddd",
           "kkkkkkkkkkkkkkkkkkkk",
           "kkkkkkkkkkkkkkkkkkkk",
           "kkkkkkkkkkkkkkkkkkkk",
           "...................."]
KOPF = ["..kw...........",
        ".kkkwwww.......",
        "wwkkkkwwwww....",
        "wwwkkakkkwwww..",
        "wwwwwkkkkkkwwnn",
        "wwwwwwwwkkkwwnn",
        "wwwwwwwwwwwww..",
        "kkwwwwwww......",
        "kkkkkkk........",
        ".kkkkk........."]
# Maul halb und weit offen (Zeilen 6 bis 8 des Kopfes)
KOPF_HALB = KOPF[:6] + ["wwwwwwwwwrrrr..",
                        "kkwwwwwwwwwww..",
                        "kkkkkkk........"] + KOPF[9:]
KOPF_WEIT = KOPF[:6] + ["wwwwwwwwrrrrr..",
                        "kkwwwwwwwrrrw..",
                        "kkkkkkwwwwww..."] + KOPF[9:]
KOEPFE = {"zu": KOPF, "halb": KOPF_HALB, "weit": KOPF_WEIT}

# Ablauf (Bildnummern)
AUGE_AN, RAUS, HALT, WEITER, DRAUSSEN = 12, 32, 46, 54, 66
GAEHNEN, GAEHNEN_ENDE = 76, 100
FLOCKE_AB, LANDET = 104, 150
SCHNUPPERN, LUFT, NIESEN, SCHUETTELN, SCHAUT = 158, 172, 180, 184, 200
ZURUECK, WEG, AUGE_NOCHMAL, AUGE_AUS = 207, 221, 227, 237
# die dicke Flocke: Kreuz und Stern im Wechsel (sie trudelt), auf der Nase ein Kreuz
KREUZ = [(0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)]
STERNCHEN = [(0, 0), (-1, -1), (1, -1), (-1, 1), (1, 1)]
# Schnee, der beim Niesen von der Nase stiebt: Tempo nach rechts und nach unten
STAUB = [(2.0, -0.9), (1.6, -0.3), (2.4, -0.1), (1.3, 0.4), (2.1, 0.5), (1.0, -0.7), (2.8, -0.5)]


def kante_y(x):
    """Oberkante des Hangs: links die Kuppe über dem Bau, nach rechts in breiten Stufen hinunter."""
    return 1 if x < 26 else min(8, 2 + (x - 26) // 5)


def im_loch(x, y):
    """Innenraum des Baus (die oberen Ecken sind abgerundet)."""
    if not LOCH_L <= x <= LOCH_R:
        return False
    return y >= LOCH_OBEN + (1 if x < LOCH_L + 2 or x > LOCH_R - 2 else 0)


def weich(t):
    """0 → 1, langsam an und aus."""
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def zustand(f):
    """Dachs im Bild f → (x, dy, auge, maul); x = linke Spalte des Kopfes, None = nicht zu sehen."""
    if f < RAUS:                                                     # im Dunkeln, das Auge glimmt
        return (None, 0, "halb" if f >= AUGE_AN and not 18 <= f <= 20 else "zu", "zu")
    if f < HALT:                                                     # erstes Stück heraus
        return (X_DRIN + round((X_HALB - X_DRIN) * weich((f - RAUS) / (HALT - 1 - RAUS))), 0, "halb", "zu")
    if f < WEITER:                                                   # bleibt stehen und döst
        return (X_HALB, 0, "zu", "zu")
    if f < DRAUSSEN:                                                 # ganz heraus
        return (X_HALB + round((X_DRAUSSEN - X_HALB) * weich((f - WEITER) / (DRAUSSEN - 1 - WEITER))),
                0, "halb", "zu")
    if f < GAEHNEN:
        return (X_DRAUSSEN, 0, "halb" if f < 70 else "zu", "zu")
    if f < GAEHNEN_ENDE:                                             # gähnt: Kopf hoch, Maul weit auf
        t = f - GAEHNEN
        if t < 3 or 18 <= t < 21:
            return (X_DRAUSSEN, 0, "zu", "halb")
        if t < 18:
            return (X_DRAUSSEN, -1, "zu", "weit")
        return (X_DRAUSSEN, 0, "zu", "zu")
    if f < 108:
        return (X_DRAUSSEN, 0, "halb", "zu")
    if f < 118:                                                      # nickt ein
        return (X_DRAUSSEN, 1 if f >= 110 else 0, "zu", "zu")
    if f < 132:
        return (X_DRAUSSEN, 0, "halb", "zu")
    if f < SCHNUPPERN:                                               # sieht die Flocke kommen, sie landet
        return (X_DRAUSSEN, 0, "auf" if f < LANDET else "weit", "zu")
    if f < LUFT:                                                     # die Nase zuckt
        return (X_DRAUSSEN, -1 if (f - SCHNUPPERN) % 6 < 2 else 0, "weit", "zu")
    if f < NIESEN:                                                   # holt Luft: Kopf zurück und hoch
        t = f - LUFT
        return (X_DRAUSSEN - min(3, t // 2 + 1), -1, "weit", "halb" if t < 4 else "weit")
    if f < SCHUETTELN:                                               # niest: Kopf nach vorn und unten
        return (X_DRAUSSEN + 3, 1, "zu", "halb")
    if f < SCHAUT:                                                   # schüttelt sich
        t = f - SCHUETTELN
        return (X_DRAUSSEN + ((1 if (t // 2) % 2 == 0 else -1) if t < 10 else 0), 0, "zu", "zu")
    if f < ZURUECK:
        return (X_DRAUSSEN, 0, "halb", "zu")
    if f < WEG:                                                      # taucht ab
        return (X_DRAUSSEN - round((X_DRAUSSEN - X_DRIN) * weich((f - ZURUECK) / (WEG - 1 - ZURUECK))),
                0, "halb", "zu")
    glimmt = AUGE_NOCHMAL <= f < AUGE_AUS and not 231 <= f <= 232
    return (None, 0, "halb" if glimmt else "zu", "zu")


def dachs(bild, x0, dy, auge, maul):
    """Zeichnet Rücken und Kopf; sichtbar ist nur, was im Loch steckt oder rechts davon herausschaut.
    Tief im Bau ist der Dachs noch dunkel."""
    hell = 0.3 if x0 <= X_DRIN + 1 else 0.6 if x0 <= X_DRIN + 4 else 1.0
    farben = {"h": dimmen(FELL_HELL, hell), "g": dimmen(FELL, hell), "d": dimmen(FELL_DUNKEL, hell),
              "k": SCHWARZ, "w": dimmen(WEISS, hell), "n": SCHWARZ, "r": MAUL,
              "a": {"zu": SCHWARZ, "halb": AUGE_HALB, "auf": AUGE_AUF, "weit": AUGE_WEIT}[auge]}
    kopf = KOEPFE[maul]
    for zeile in range(len(kopf)):
        for dx, c in enumerate(RUECKEN[zeile] + kopf[zeile]):
            x, y = x0 - len(RUECKEN[0]) + dx, KOPF_Y + dy + zeile
            if c != "." and x >= LOCH_L and (x > LOCH_R or im_loch(x, y)):
                bild.setze(x, y, farben[c])


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        for x, y, phase, periode in STERNE:                          # zwei Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(MOND_X, 2, 2.2, MOND)                             # Mondsichel
        bild.kreis(MOND_X + 1.3, 1.4, 1.9, HIMMEL)
        for k, halb in enumerate((0, 0, 1, 1, 2, 2)):                # Tanne am Hang mit Schneespitze
            bild.rechteck(TANNE_X - halb, kante_y(TANNE_X) - 6 + k, 2 * halb + 1, 1, TANNE if k else KANTE)
        for x in range(B):                                           # Hang
            y0 = kante_y(x)
            bild.setze(x, y0, KANTE)
            bild.rechteck(x, y0 + 1, 1, H - y0 - 1, SCHNEE)
        for x in range(LOCH_L - 1, LOCH_R + 2):                      # Bau: Erdrand, innen schwarz
            for y in range(LOCH_OBEN - 1, H):
                if im_loch(x, y):
                    bild.setze(x, y, SCHWARZ)
                elif im_loch(x, y + 1) or im_loch(x - 1, y) or im_loch(x + 1, y):
                    bild.setze(x, y, ERDE)
        for x, runden, phase, schwanken in FLOCKEN:                  # wenige kleine Flocken
            y = (phase + f * runden * 20 / 255) % 20 - 2
            fx = x + round(math.sin(2 * math.pi * f * schwanken / 255 + phase))
            if bild.hole(fx, y) in (HIMMEL, SCHNEE):
                bild.setze(fx, y, FLOCKE)

        x0, dy, auge, maul = zustand(f)
        if x0 is None:                                               # nur das Auge im Dunkeln
            if auge != "zu":
                bild.setze(X_DRIN + 5, KOPF_Y + 3, AUGE_HALB)
        else:
            dachs(bild, x0, dy, auge, maul)

        if FLOCKE_AB <= f < LANDET:                                  # die dicke Flocke trudelt herab
            t = (f - FLOCKE_AB) / (LANDET - FLOCKE_AB)
            fx = X_DRAUSSEN + 14 + round(1.4 * math.sin(t * 3 * math.pi))
            for dx, dy2 in (KREUZ if (f // 4) % 2 or f >= LANDET - 4 else STERNCHEN):
                bild.setze(fx + dx, round(-2 + 10 * t) + dy2, WEISS)
        elif LANDET <= f < NIESEN:                                   # und sitzt auf der Nase
            for dx, dy2 in KREUZ:
                bild.setze(x0 + 14 + dx, KOPF_Y + dy + 2 + dy2, WEISS)
        elif NIESEN <= f < NIESEN + 13:                              # der Schnee stiebt davon
            a = f - NIESEN
            for vx, vy in STAUB:
                bild.setze(X_DRAUSSEN + 17 + vx * a, KOPF_Y + 5 + vy * a + 0.05 * a * a,
                           WEISS if a < 7 else FLOCKE)
        liste.append(bild)
    return liste
