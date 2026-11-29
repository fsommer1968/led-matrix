"""Schlitten ziehen: An einem klaren Wintertag zieht Papa seine beiden Kinder am roten Seil auf dem
Holzschlitten über den ebenen Weg am Waldrand. Die Kinder winken und treiben ihn an, er wird immer
langsamer, beugt sich vor, schnauft Atemwolken, Schweißtropfen fliegen. Schließlich bleibt er stehen,
stützt die Hände auf die Knie; die Kinder springen ab, Papa stapft zurück und lässt sich erschöpft
auf den Schlitten fallen – und die Kinder schieben ihn lachend (eins schiebt den Schlitten, das andere
schiebt das eine) rechts aus dem Bild. Kein Text – 255 Bilder.

0–118    Papa zieht von links herein, immer langsamer
118–144  er steht und schnauft, die Hände auf den Knien
128–150  die Kinder springen nach hinten ab
144–174  Papa stapft zurück und setzt sich auf den Schlitten
174–247  die Kinder schieben, der Schlitten fährt schneller werdend rechts hinaus
247–254  der Weg ist leer

Die Runde schließt ohne Sprung: In Bild 0 ist die Familie noch links außerhalb, am Schluss rechts
hinaus; dazwischen ändert sich am Hintergrund nichts.

Anders als rodeln.py und nachtrodeln.py (Hang, Abfahrt, Nacht) und spaziergang.py (Familie zu Fuß,
Abend): ebener Weg am Tag, der Schlitten wird gezogen und geschoben, die Rollen tauschen.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel, Waldsaum und Schnee als waagerechte Bänder
(gleiche Spalten), vier gleiche Fichten über dem Saum, Figuren drei Spalten breit, waagerechtes Seil,
kein Schneefall. Holz des Schlittens nach der Braun-Regel sehr dunkel, aber vor hellem Schnee.
"""
from basis import B, BRAUN, GELB, HAUT, HELLBRAUN, PINK, ROT, WEISS, Bild, dimmen

NAME = "schlitten_ziehen"
TITEL = "Papa zieht den Schlitten"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
HIMMEL = (40, 105, 185)                        # klarer Wintertag, gedämpft (große Fläche)
SONNE = (255, 230, 150)
WALD = (0, 60, 28)                             # Waldsaum hinten
KANTE = (215, 225, 250)                        # Oberkante des Schnees
SCHNEE = (140, 152, 200)                       # heller Schnee vorn, das dunkle Holz hebt sich ab
SEIL = (220, 20, 20)
HOSE = (20, 25, 70)
AUGE = (0, 0, 0)
TROPFEN = (0, 200, 255)
ATEM = (235, 240, 255)

SAUM, KANTE_Y, GRUND = 7, 10, 13               # Waldsaum ab Zeile 7, Schneekante, Fußzeile
FICHTEN = [6, 22, 38, 54]                      # gleicher Abstand: Kopien kosten fast nichts

# ── Schlitten (Kufe vorn rechts hochgebogen), 12 breit, Zeilen 11–13 ──
SCHLITTEN = [".ssssssssss.", ".w..w..w..ww", "wwwwwwwwwww."]
SCHLITTEN_FARBEN = {"s": HELLBRAUN, "w": BRAUN}
HORN = 11                                      # hier ist das Seil angebunden (Zeile 11)

# ── Figuren (Blick nach rechts) ── m Mütze, o Bommel, h Gesicht, a Auge, s Schal, j Jacke, b Beine
PAPA = {"m": ROT, "s": GELB, "j": (0, 80, 255), "h": HAUT, "a": AUGE, "b": HOSE}
KIND1 = {"m": PINK, "o": WEISS, "s": ROT, "j": (40, 220, 60), "h": HAUT, "a": AUGE, "b": HOSE}
KIND2 = {"m": GELB, "o": WEISS, "s": (0, 220, 220), "j": (190, 0, 255), "h": HAUT, "a": AUGE, "b": HOSE}

PAPA_GEHT = ["mmm", "mmm", "hha", "sss", "jjj", "jjj", "jjj"]
PAPA_MUEDE = [".mmm", ".mmm", ".hha", ".sss", "jjj.", "jjj."]            # vorgebeugt, eine Zeile tiefer
BEINE = [["b.b", "b.."], ["b.b", "b.b"], ["b.b", "..b"], ["b.b", "b.b"]]
PAPA_SCHNAUFT = [["..mmm", "..hha", ".jsss", "jjjj.", "jj.j.", "b.bj.", "b.b.."],
                 ["..mmm", "..mmm", "..hha", ".jsss", "jjjj.", "jj.j.", "b.bj.", "b.b.."]]
PAPA_SITZT = [["mmm....", "mmm....", "hha....", "sss....", "jjj....", "jjbbbbb"],
              ["mmm....", "mmm..h.", "hhaj...", "sss....", "jjj....", "jjbbbbb"]]     # winkt
KIND_SITZT = [[".o.", "mmm", "hha", "jjj"], [".o..", "mmmh", "hhaj", "jjj."]]
KIND_STEHT = [".o.", "mmm", "hha", "sss", "jjj", "b.b", "b.b"]
KIND_SPRUNG = [".o.", "mmm", "hha", "sss", "jjj", "bb."]
KIND_SCHIEBT = [["..o..", ".mmm.", ".hha.", "jjjjh", "jjj..", "b.b..", "b..b."],
                ["..o..", ".mmm.", ".hha.", "jjjjh", "jjj..", ".b.b.", "b..b."]]

# ── Ablauf ────────────────────────────────────────────────────────
ZIEHT_BIS, START, HALT = 118, -20, 28          # linke Schlittenkante: von START bis HALT
SCHNAUFT_BIS = 144
ZURUECK_BIS = 168                              # Papa stapft zurück …
SITZT_AB = 174                                 # … und plumpst auf den Schlitten
SCHIEBT_AB, ENDE, RAUS = 178, 247, 74          # die Kinder schieben, bis der Schlitten bei RAUS ist
SPRUNG = [(128, 140, 2, -10), (138, 150, 6, -5)]                       # (von, bis, Sitz x, Ziel x) Kind 2, Kind 1
SCHWEISS = [60, 74, 86, 96, 104, 111, 117, 123, 129, 135, 141, 160]
ATEM_TAKT = [(0, 14), (60, 9), (100, 6), (118, 4), (150, 8), (178, 12)]  # ab Bild: alle n Bilder ein Hauch


def schlitten_x(f):
    """Linke Kante des Schlittens."""
    if f < ZIEHT_BIS:                                                 # erst flott, dann zäh
        t = f / ZIEHT_BIS
        return START + (HALT - START) * (1 - (1 - t) ** 1.5)
    if f < SCHIEBT_AB:
        return HALT
    t = f - SCHIEBT_AB                                                # die Kinder kommen in Fahrt
    v = (RAUS - HALT) / (ENDE - SCHIEBT_AB - 7)
    return HALT + (v * t * t / 28 if t < 14 else v * (t - 7))


def papa_x(f, sx):
    if f < SCHNAUFT_BIS:
        return round(sx) + 16
    if f < ZURUECK_BIS:
        t = (f - SCHNAUFT_BIS) / (ZURUECK_BIS - SCHNAUFT_BIS)
        return round(HALT + 16 - 11 * t)
    return None


def atem(bild, f, x, y, ab, rechts=True):
    """Atemwolke aus dem Mund: steigt schräg auf und verblasst in sechs Bildern."""
    alter = f - ab
    if 0 <= alter < 6:
        d = 1 if rechts else -1
        bild.setze(x + d * (1 + alter // 2), y - alter // 3, dimmen(ATEM, 1 - alter * 0.13))
        if alter >= 2:
            bild.setze(x + d * (2 + alter // 2), y - alter // 3, dimmen(ATEM, 0.8 - alter * 0.12))


def letzter_hauch(f):
    """Bild des letzten Atemzugs vor f (oder None)."""
    takt = 14
    for ab, n in ATEM_TAKT:
        if f >= ab:
            takt, start = n, ab
    k = (f - start) // takt * takt + start
    return k


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        bild.kreis(50, 3, 2.2, SONNE)
        bild.rechteck(0, SAUM, B, KANTE_Y - SAUM, WALD)
        for x in FICHTEN:
            for k in range(3):
                bild.rechteck(x - k, SAUM - 3 + k, 2 * k + 1, 1, WALD)
        bild.rechteck(0, KANTE_Y, B, 1, KANTE)
        bild.rechteck(0, KANTE_Y + 1, B, 16 - KANTE_Y - 1, SCHNEE)

        sx = schlitten_x(f)
        s = round(sx)
        bild.figur(s, 11, SCHLITTEN, SCHLITTEN_FARBEN)

        # Kinder
        for nr, (von, bis, sitz, ziel) in enumerate(SPRUNG):
            farben = KIND2 if nr == 0 else KIND1
            if f < von:                                               # sitzen und winken
                winkt = f < ZIEHT_BIS and (f // 6 + nr) % 3 == 0 or f >= ZIEHT_BIS and (f // 3 + nr) % 2
                bild.figur(s + sitz, 7, KIND_SITZT[1 if winkt else 0], farben)
            elif f < bis:                                             # Sprung nach hinten
                t = (f - von) / (bis - von)
                x = round(s + sitz + (ziel - sitz) * t)
                hoch = round(4 * t * (1 - t) * 3)
                bild.figur(x, 8 - hoch, KIND_SPRUNG, farben)
            elif f < SCHIEBT_AB:                                      # stehen und hüpfen vor Freude
                hops = (f // 3 + nr) % 2 if f > SITZT_AB - 10 else 0
                bild.figur(s + ziel, 7 - hops, KIND_STEHT, farben)
            else:                                                     # schieben und lachen
                x = s + ziel
                lacht = (f // 2 + nr) % 2
                k = (f // 3 + nr) % 2
                bild.figur(x, 7 - lacht, KIND_SCHIEBT[k], farben)
                if f < ENDE - 8:                                      # kichern: kurze Atemwölkchen
                    atem(bild, f, x + 3, 9 - lacht, f - (f + 4 * nr) % 7)

        # Papa
        px = papa_x(f, sx)
        if f < ZIEHT_BIS:                                             # zieht am Seil
            weg = sx - START
            beine = BEINE[int(weg / 1.2) % 4]
            muede = f > 70
            rumpf = PAPA_MUEDE if muede else PAPA_GEHT
            zeilen = rumpf + beine
            oben = GRUND + 1 - len(zeilen)
            bild.figur(px, oben, zeilen, PAPA)
            hand_y = 11 if muede else 10
            bild.linie(px - 1, hand_y, s + HORN, 11, SEIL)
            bild.setze(px - 1, hand_y, PAPA["j"])
            mund = (px + (4 if muede else 3), oben + 2)
        elif f < SCHNAUFT_BIS:                                        # steht und schnauft
            zeilen = PAPA_SCHNAUFT[(f // 4) % 2]
            bild.figur(px - 1, GRUND + 1 - len(zeilen), zeilen, PAPA)
            for k in range(3):                                        # Seil liegt im Schnee
                bild.setze(s + HORN + 1 + k, 12 + (k > 0), SEIL)
            mund = (px + 3, GRUND + 1 - len(zeilen) + (1 if len(zeilen) == 7 else 2))
        elif f < SITZT_AB:                                            # stapft zurück (Blick nach links)
            x = px if px is not None else HALT + 5
            weg = f - SCHNAUFT_BIS
            beine = BEINE[(weg // 3) % 4] if f < ZURUECK_BIS else BEINE[1]
            zeilen = PAPA_MUEDE + beine
            bild.figur(x - 1, GRUND + 1 - len(zeilen), zeilen, PAPA, spiegeln=True)
            for k in range(3):
                bild.setze(s + HORN + 1 + k, 12 + (k > 0), SEIL)
            mund = (x - 2, GRUND - 6)
        else:                                                         # sitzt auf dem Schlitten
            winkt = f >= SCHIEBT_AB + 8 and (f // 5) % 2
            bild.figur(s + 2, 5, PAPA_SITZT[1 if winkt else 0], PAPA)
            bild.setze(s + HORN + 1, 12, SEIL)                         # Seil hängt vorn herab
            bild.setze(s + HORN + 1, 13, SEIL)
            mund = (s + 5, 7)

        # Atemwolken und Schweißtropfen
        if 0 <= mund[0] < B + 2:
            hauch = letzter_hauch(f)
            atem(bild, f, mund[0] - (1 if ZIEHT_BIS <= f < SITZT_AB and f >= SCHNAUFT_BIS else 0), mund[1],
                 hauch, rechts=not (SCHNAUFT_BIS <= f < SITZT_AB))
        kopf = (mund[0] - 3, mund[1] - 2)
        for ab in SCHWEISS:
            alter = f - ab
            if 0 <= alter < 6:
                bild.setze(kopf[0] - alter // 2, kopf[1] + alter * alter // 6, TROPFEN)
        liste.append(bild)
    return liste
