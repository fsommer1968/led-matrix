#!/usr/bin/env python3
"""Lädt ein GIF als Animation in die Surplife-Matrix 64×16; die Matrix spielt es dann selbst ab.

Ermittelt am 23.11.2026 aus einem Mitschnitt der iPhone-App (PacketLogger, Test-GIF
led/test_app_64x16.gif). Ablauf wie bei der App:

  ea 01 KOPF        38 Bytes; Byte 0 = 01, Byte 3 = 0x18, Bytes 21–22 = Bildanzahl
  ea 02 TAB         je Bild Position (4 Bytes) und Länge (2 Bytes), big-endian
  ea 03 NNNN DATEN  je Bild (NNNN ab 1), a2pl-komprimiert (siehe a2pl.py)
  ea 04 00          Ende                 (höchstens 255 Bilder, ab 256 bricht die Matrix ab)
  e2 09 01 TT HH 00 Tempo TT (App: 0x4b = 75) und Helligkeit HH (0–100)

Die Matrix quittiert mit 15 ea 01 00 / 15 ea 02 00 / 15 ea 03 00 NN / 15 ea 04 00.
Ein Bild sind 1024 Pixel à 2 Bytes (16-Bit-Farbe wie in matrix_spieler.hsv16, big-endian),
**spaltenweise**: Spalte für Spalte von links, in der Spalte von oben nach unten.

Befehle über 509 Bytes werden in Stücke geteilt (Paketkopf 41 statt 01):
  erstes Stück  [41][seq][00 00][Gesamtlänge-1 BE16][Stücklänge BE16] + 501 Bytes
  weitere       [41][seq][Nr BE16, beim letzten | 0x8000][Stücklänge BE16] + bis 503 Bytes

Pipelining: bis zu MATRIX_FENSTER Bilder (Standard 1) gehen raus, bevor die Quittung des ersten da
ist; scheitert es, lädt hochladen() sofort noch einmal ohne (siehe fenster_lesen).

Aufruf:  matrix_upload.py [-n NAME] [--tempo 75] [--hell 100] [--fenster 2] GIF
"""
import argparse
import asyncio
import collections
import hashlib
import logging
import os
import struct
import sys
import time

import a2pl
from matrix_spieler import BREITE, HOEHE, SCHREIBEN, STATUS, ZEITLIMIT, Matrix, antwort, hsv16

log = logging.getLogger("matrix-upload")
STUECK = 509          # MTU 512 - 3
MAX_BILDER = 255      # gemessen 23.11.2026: 255 gehen, ab 256 bricht die Matrix bei ea 02 ab


# ── reine Funktionen (testbar) ─────────────────────────────────────
def bild_spaltenweise(pixel_rgb):
    """1024 RGB-Pixel (zeilenweise) → 2048 Bytes spaltenweise für die Matrix."""
    out = bytearray()
    for x in range(BREITE):
        for y in range(HOEHE):
            out += hsv16(*pixel_rgb[y * BREITE + x]).to_bytes(2, "big")
    return bytes(out)


def kopf(anzahl):
    k = bytearray(38)
    k[0], k[3] = 0x01, 0x18
    k[21:23] = anzahl.to_bytes(2, "big")
    return b"\xea\x01" + bytes(k)


def tabelle(laengen):
    t = bytearray(b"\xea\x02")
    pos = 0
    for n in laengen:
        t += pos.to_bytes(4, "big") + n.to_bytes(2, "big")
        pos += n
    return bytes(t)


def upload_befehle(bilder_a2pl):
    """Alle Befehle (ohne 0a-Vorsatz) für den Upload der komprimierten Bilder."""
    if not 1 <= len(bilder_a2pl) <= MAX_BILDER:
        raise ValueError(f"{len(bilder_a2pl)} Bilder – die Matrix nimmt 1 bis {MAX_BILDER}")
    bf = [kopf(len(bilder_a2pl)), tabelle([len(b) for b in bilder_a2pl])]
    bf += [b"\xea\x03" + i.to_bytes(2, "big") + b for i, b in enumerate(bilder_a2pl, 1)]
    bf.append(b"\xea\x04\x00")
    return bf


def pakete(seq, inner, stueck=STUECK):
    """inner (mit 0a) → Liste von Schreibpaketen, bei Bedarf in Stücke geteilt."""
    n = len(inner)
    if n + 8 <= stueck:
        return [bytes([0x01, seq & 0xFF, 0x80, 0x00]) + (n - 1).to_bytes(2, "big")
                + n.to_bytes(2, "big") + inner]
    erst = stueck - 8
    teile = [inner[:erst]] + [inner[i:i + stueck - 6] for i in range(erst, n, stueck - 6)]
    out = [bytes([0x41, seq & 0xFF, 0x00, 0x00]) + (n - 1).to_bytes(2, "big")
           + len(teile[0]).to_bytes(2, "big") + teile[0]]
    for nr, t in enumerate(teile[1:], 1):
        kennung = nr | (0x8000 if nr == len(teile) - 1 else 0)
        out.append(bytes([0x41, seq & 0xFF]) + kennung.to_bytes(2, "big")
                   + len(t).to_bytes(2, "big") + t)
    return out


def gif_bilder(pfad):
    """GIF → Liste von 2048-Byte-Bildern (spaltenweise) und Bilddauern in s."""
    from PIL import Image, ImageSequence
    bilder, dauern = [], []
    with Image.open(pfad) as im:
        for frame in ImageSequence.Iterator(im):
            rgb = frame.convert("RGB")
            if rgb.size != (BREITE, HOEHE):
                rgb = rgb.resize((BREITE, HOEHE))
            px = [rgb.getpixel((x, y)) for y in range(HOEHE) for x in range(BREITE)]
            bilder.append(bild_spaltenweise(px))
            dauern.append((frame.info.get("duration") or 100) / 1000)
    return bilder, dauern


# ── Bluetooth ──────────────────────────────────────────────────────
async def senden_gross(m, befehl):
    """Befehl senden, große in Stücken, alle ohne Schreibbestätigung: Den Takt gibt die Quittung
    der Matrix je Befehl vor (gemessen 29.11.2026: 4,2 statt 3,4 KB/s; ein kürzeres
    Verbindungsintervall brachte nichts – die Matrix braucht ~65 ms je Bild)."""
    m.seq += 1
    for p in pakete(m.seq, b"\x0a" + befehl):
        await asyncio.wait_for(m.client.write_gatt_char(SCHREIBEN, p, response=False), ZEITLIMIT)


async def quittung(m, praefix, zeit=10):
    """Wartet auf eine Quittung, deren Inhalt mit praefix beginnt. Die Antwort auf die Statusabfrage
    (15 ea 81) ist keine: Seit dem Verbinden ohne feste Pause kann sie mitten im Upload eintreffen."""
    return await antwort(m.rx, praefix, zeit, ohne=STATUS)


# Höchstens so viele komprimierte Bytes je Animation (23.11.2026): Die Matrix speichert nur
# 80 KB (81920 Bytes); was darüber liegt, fehlt am Ende der Runde (zuerst links). Gemessen:
# 78444 Bytes fehlerfrei, 84788 kurz am Schluss kaputt, 94346 und mehr deutlich. Früher: nach 254 KB
# (Polarlicht) war die Animation kaputt und die Matrix per Bluetooth unsichtbar, bis über die
# App eine andere geladen wurde. Mit Abstand darunter bleiben.
MAX_BYTES = int(os.environ.get("MATRIX_MAX_BYTES", "78000"))


# ── Vorrat: komprimierte Bilder im Voraus (spart ~20 s je Upload auf dem Pi) ──
VORRAT = os.environ.get("MATRIX_VORRAT", "/var/lib/matrix-waechter/vorrat")


def vorrat_pfad(gif_bytes, ordner=None):
    return os.path.join(ordner or VORRAT, hashlib.sha256(gif_bytes).hexdigest()[:16] + ".a2pl")


def vorrat_lesen(gif_bytes, ordner=None):
    """Liste der komprimierten Bilder aus dem Vorrat oder None."""
    try:
        with open(vorrat_pfad(gif_bytes, ordner), "rb") as f:
            daten = f.read()
    except OSError:
        return None
    anzahl, pos, liste = struct.unpack_from(">H", daten, 0)[0], 2, []
    for _ in range(anzahl):
        n = struct.unpack_from(">I", daten, pos)[0]
        liste.append(daten[pos + 4:pos + 4 + n])
        pos += 4 + n
    return liste if pos == len(daten) else None


def vorrat_schreiben(gif_bytes, komprimiert, ordner=None):
    pfad = vorrat_pfad(gif_bytes, ordner)
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    teile = [struct.pack(">H", len(komprimiert))]
    for k in komprimiert:
        teile += [struct.pack(">I", len(k)), k]
    with open(pfad + ".neu", "wb") as f:
        f.write(b"".join(teile))
    os.replace(pfad + ".neu", pfad)


def vorrat_anlegen(gif, ordner=None):
    """GIF komprimieren und im Vorrat ablegen, falls noch nicht da. True = neu angelegt."""
    with open(gif, "rb") as f:
        gif_bytes = f.read()
    if vorrat_lesen(gif_bytes, ordner) is not None:
        return False
    bilder, _ = gif_bilder(gif)
    vorrat_schreiben(gif_bytes, [a2pl.compress(b) for b in bilder], ordner)
    return True


# Pipelining (04.12.2026 gemessen, Krippe 75 KB): Fenster 1 = auf jede Quittung warten 16,5 s,
# Fenster 2 = 9,7 s, Fenster 3 = 9,1 s, alle Quittungen richtig; seit 10.12.2026 läuft Fenster 3.
# Kopf, Tabelle, Bild 1 (dort löscht
# die Matrix ihren Speicher) und Ende bleiben einzeln. Zurücknehmen sofort, ohne Neustart:
# echo 1 > /var/lib/matrix-waechter/fenster  (Datei löschen = wieder MATRIX_FENSTER)
FENSTER = os.environ.get("MATRIX_FENSTER", "1")
FENSTER_DATEI = os.environ.get("MATRIX_FENSTER_DATEI", "/var/lib/matrix-waechter/fenster")
FENSTER_MAX = 4


def fenster_lesen(datei=None, standard=None):
    """Bilder gleichzeitig unterwegs (1–4): Datei vor MATRIX_FENSTER, Unsinn → 1."""
    for quelle in (datei or FENSTER_DATEI, None):
        try:
            if quelle:
                with open(quelle, encoding="utf-8") as f:
                    wert = f.read().strip()
            else:
                wert = FENSTER if standard is None else standard
            return max(1, min(FENSTER_MAX, int(wert)))
        except (OSError, ValueError):
            continue
    return 1


async def _uebertragen(m, komprimiert, fenster):
    """Alle Befehle senden; bis zu fenster Bilder ohne Quittung unterwegs. Liefert je Bild die Zeit
    vom Senden bis zur Quittung. Bei Fenster > 1 muss jede Quittung genau die erwartete sein."""
    while not m.rx.empty():
        m.rx.get_nowait()
    offen = collections.deque()                 # (erwartete Quittung, Sendezeit, ist Bild)
    je_bild = []

    async def eine():
        erwartet, ts, bild = offen.popleft()
        if fenster == 1:
            await quittung(m, erwartet)         # wie bis 04.12.2026
        else:
            q = await quittung(m, b"\x15\xea")
            if not q.startswith(erwartet):
                raise RuntimeError(f"Quittung {q.hex()} statt {erwartet.hex()}")
        if bild:
            je_bild.append(time.monotonic() - ts)

    for b in upload_befehle(komprimiert):
        bild = b[1] == 0x03
        einzeln = not bild or b[2:4] == b"\x00\x01"
        if einzeln:
            while offen:
                await eine()
        ts = time.monotonic()
        await senden_gross(m, b)
        offen.append((b"\x15" + b[:2] + (b"\x00" + b[3:4] if bild else b""), ts, bild))
        while offen and (einzeln or len(offen) >= fenster):
            await eine()
    while offen:
        await eine()
    return je_bild


async def hochladen(m, bilder, tempo=75, hell=100, komprimiert=None, fenster=None):
    if not 1 <= len(bilder) <= MAX_BILDER:
        raise ValueError(f"{len(bilder)} Bilder – die Matrix nimmt 1 bis {MAX_BILDER}")
    t0 = time.monotonic()
    if komprimiert is None or len(komprimiert) != len(bilder):
        komprimiert = [a2pl.compress(b) for b in bilder]
        log.debug("%d Bilder, komprimiert %d Bytes (%.1f s)", len(bilder), sum(map(len, komprimiert)),
                  time.monotonic() - t0)
    else:
        log.debug("%d Bilder aus dem Vorrat, %d Bytes", len(bilder), sum(map(len, komprimiert)))
    if sum(map(len, komprimiert)) > MAX_BYTES:
        raise ValueError(f"{sum(map(len, komprimiert))} Bytes – die Matrix verkraftet höchstens "
                         f"etwa {MAX_BYTES} (sonst ist die Animation kaputt)")
    fenster = fenster_lesen() if fenster is None else max(1, min(FENSTER_MAX, fenster))
    t1 = time.monotonic()                       # ab hier nur Übertragung (ohne Komprimieren)
    try:
        je_bild = await _uebertragen(m, komprimiert, fenster)
    except (TimeoutError, asyncio.TimeoutError, RuntimeError) as e:
        if fenster == 1:
            raise
        log.warning("Pipelining mit Fenster %d gescheitert (%s) – noch einmal ohne", fenster, e)
        await asyncio.sleep(2)
        fenster, t1 = 1, time.monotonic()
        je_bild = await _uebertragen(m, komprimiert, 1)
    await m.senden(bytes([0xE2, 0x09, 0x01, tempo, hell, 0x00]))
    log.info("Hochgeladen in %.1f s: %s", time.monotonic() - t0,
             upload_zeile(len(bilder), sum(map(len, komprimiert)), time.monotonic() - t1, je_bild,
                          getattr(m, "rssi", None), tempo, hell, fenster))


LAHM = 0.2      # s: Bilder, die länger brauchen, werden mit Nummer im Journal genannt


def upload_zeile(bilder, n, dauer, je_bild, rssi, tempo, hell, fenster=1):
    """Rest der Journalzeile: Rate, Zeit je Bild (Ø/max; gleichbleibend ~65–70 ms = Grenze der
    Matrix, stark schwankend = eher Funk) und RSSI – nur eine Momentaufnahme beim Suchen."""
    langsam = max(range(len(je_bild)), key=je_bild.__getitem__) if je_bild else 0
    zeit = (f"je Bild Ø {1000 * sum(je_bild) / len(je_bild):.0f} ms / max {1000 * je_bild[langsam]:.0f} ms "
            f"(Bild {langsam + 1}), " if je_bild else "")
    lahm = [str(i + 1) for i, t in enumerate(je_bild) if t > LAHM]
    if lahm:                                    # regelmäßige Stellen → wohl Flash-Löschen in der Matrix
        zeit += f"über {LAHM * 1000:.0f} ms: Bild {' '.join(lahm)}, "
    if len(je_bild) > 1:                        # die fünf langsamsten mit Zeit
        top = sorted(range(len(je_bild)), key=je_bild.__getitem__, reverse=True)[:5]
        zeit += "langsamste: " + ", ".join(f"Bild {i + 1} {1000 * je_bild[i]:.0f} ms" for i in top) + ", "
    return (f"{bilder} Bilder, {n} Bytes, {n / max(dauer, 0.001) / 1000:.1f} KB/s, {zeit}"
            f"RSSI beim Suchen {f'{rssi} dBm' if rssi is not None else 'unbekannt'}, "
            f"Tempo {tempo}, Helligkeit {hell}, Fenster {fenster}")


async def _main():
    if len(sys.argv) > 1 and sys.argv[1] == "--vorrat":         # matrix_upload.py --vorrat GIF …
        logging.basicConfig(level=logging.INFO, format="%(message)s")
        for gif in sys.argv[2:]:
            t0 = time.monotonic()
            neu = vorrat_anlegen(gif)
            log.info("%s: %s (%.1f s)", os.path.basename(gif), "angelegt" if neu else "schon da",
                     time.monotonic() - t0)
        return
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("gif")
    p.add_argument("-n", "--name", default=os.environ.get("MATRIX_NAME", ""))
    p.add_argument("--tempo", type=int, default=75)
    p.add_argument("--hell", type=int, default=100)
    p.add_argument("--fenster", type=int, help="Bilder gleichzeitig unterwegs (Standard: MATRIX_FENSTER)")
    p.add_argument("-v", "--verbose", action="store_true")
    a = p.parse_args()
    logging.basicConfig(level=logging.DEBUG if a.verbose else logging.INFO,
                        format="%(asctime)s %(message)s")
    bilder, dauern = gif_bilder(a.gif)
    m = Matrix(a.name)
    await m.verbinden()
    try:
        await hochladen(m, bilder, a.tempo, a.hell, fenster=a.fenster)
        await asyncio.sleep(2)
    finally:
        await m.trennen()


if __name__ == "__main__":
    asyncio.run(_main())
