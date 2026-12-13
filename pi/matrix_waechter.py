#!/usr/bin/env python3
"""Matrix-Wächter für den Matrix-Pi: sorgt dafür, dass das gewünschte GIF in der Matrix steckt.

Die Matrix 64×16 (Name IOTBT…) speichert eine hochgeladene Animation und spielt sie selbst ab,
auch nach einem Stromausfall (geprüft am 23.11.2026). Der Wächter lädt deshalb nur hoch,
wenn sich etwas geändert hat (GIF, Tempo oder Helligkeit), und merkt sich das in STAND.
Mit MATRIX_HELL_TAG/NACHT wechselt die Helligkeit nach Tageslicht (siehe matrix_zeitplan);
das ist ein neuer Upload, also zwei Schreibvorgänge am Tag:

  suchen (ohne Verbindung) → Stand anders? → verbinden, hochladen (matrix_upload) → merken

Scheitert das Hochladen, wird die Pause länger (bis PAUSE_MAX). Nach NEUSTART_NACH
Fehlschlägen in Folge schaltet er die Matrix über die Schaltsteckdose kurz stromlos
(höchstens einmal je NEUSTART_ABSTAND Sekunden).

Wurde über die iPhone-App etwas anderes hochgeladen: `rm /var/lib/matrix-waechter/stand`
und `systemctl restart matrix-waechter` – dann lädt er das GIF wieder.

Einstellungen in /etc/default/matrix-waechter (siehe matrix-waechter.default).
"""
import asyncio
import hashlib
import io
import json
import logging
import os
import re
import subprocess
import sys
import time
import urllib.request

from matrix_spieler import Matrix
import a2pl
from matrix_upload import (MAX_BILDER, MAX_BYTES, gif_bilder, hochladen, vorrat_lesen, vorrat_pfad,
                           vorrat_schreiben)
import matrix_zeitplan

MATRIX_NAME = os.environ.get("MATRIX_NAME", "")          # leer = erste IOTBT*
GIF = os.environ.get("MATRIX_GIF", "/opt/matrix/gifs/weihnachtsmann_rentier_64x16.gif")
TEMPO = int(os.environ.get("MATRIX_TEMPO", "75"))         # 1–75 (App: 75)
HELL = int(os.environ.get("MATRIX_HELL", "100"))          # 0–100
STAND = os.environ.get("MATRIX_STAND", "/var/lib/matrix-waechter/stand")
SCAN_ABSTAND = int(os.environ.get("MATRIX_SCAN_ABSTAND", "30"))
SCAN_DAUER = float(os.environ.get("MATRIX_SCAN_DAUER", "8"))
PAUSE_MAX = int(os.environ.get("MATRIX_PAUSE_MAX", "600"))
STECKDOSE = os.environ.get("MATRIX_STECKDOSE", "").rstrip("/")   # leer = keine
AUS_SEKUNDEN = int(os.environ.get("MATRIX_AUS_SEKUNDEN", "10"))
NEUSTART_NACH = int(os.environ.get("MATRIX_NEUSTART_NACH", "3"))
NEUSTART_ABSTAND = int(os.environ.get("MATRIX_NEUSTART_ABSTAND", "900"))
# Täglicher Wechsel (23.11.2026): MATRIX_GIFS = Liste (Leerzeichen; ohne Pfad →
# /opt/matrix/gifs/), gewechselt zu jeder Uhrzeit in MATRIX_GIF_WECHSEL (z. B. "15:00" oder
# "05:30 15:00"); ab MATRIX_GIFS_START läuft das erste. Leer = nur MATRIX_GIF.
GIFS = os.environ.get("MATRIX_GIFS", "").split()
GIF_ORDNER = os.environ.get("MATRIX_GIF_ORDNER", "/opt/matrix/gifs")
GIF_WECHSEL = os.environ.get("MATRIX_GIF_WECHSEL", "15:00").split()
# Takt, aus dem plan_erzeugen.py MATRIX_GIF_WECHSEL und die Listen gerechnet hat (13.12.2026); passt er
# nicht zu MATRIX_GIF_WECHSEL, wurde er nur hier geändert – dann meldet der Wächter das beim Start.
WECHSEL_MINUTEN = os.environ.get("MATRIX_WECHSEL_MINUTEN", "").strip().strip('"')
GIFS_START = os.environ.get("MATRIX_GIFS_START", "2026-11-23 15:00")
# Weitere Phasen: MATRIX_GIFS_2 ab MATRIX_GIFS_2_AB, MATRIX_GIFS_3 ab MATRIX_GIFS_3_AB … (z. B.
# Silvester ab 27.12., Neujahrsgruß ab 31.12. 23:58:40). Ein Phasenbeginn wird sekundengenau
# abgepasst. Nach MATRIX_ENDE (matrix_zeitplan.ENDE) tut der Wächter nichts mehr.
PHASEN = [(GIFS_START, GIFS)] + [
    (os.environ[f"MATRIX_GIFS_{i}_AB"], os.environ[f"MATRIX_GIFS_{i}"].split())
    for i in range(2, 10) if os.environ.get(f"MATRIX_GIFS_{i}") and os.environ.get(f"MATRIX_GIFS_{i}_AB")]
# Ohne Schaltsteckdose schaltet der Wächter die Anzeige nach dem Zeitplan per Bluetooth
# (71 23 = an, 71 24 = aus); der gemerkte Zustand steht in ANZEIGE.
ANZEIGE = os.environ.get("MATRIX_ANZEIGE_STAND", "/var/lib/matrix-waechter/anzeige")
HOCHLADEN_MAX = int(os.environ.get("MATRIX_HOCHLADEN_MAX", "150"))   # s je Versuch

# Seite zwischendurch (10.12.2026, Lauftext mit der Rufnummer für Wünsche): alle HINWEIS_ALLE min
# HINWEIS_DAUER s lang, und zwar so, dass sie zur vollen/halben Stunde endet: Dann wechselt der Plan
# ohnehin, es kostet also nur einen Upload mehr. MATRIX_HINWEIS leer = aus.
HINWEIS = os.environ.get("MATRIX_HINWEIS", "")
HINWEIS_ALLE = int(os.environ.get("MATRIX_HINWEIS_ALLE", "30"))
HINWEIS_DAUER = int(os.environ.get("MATRIX_HINWEIS_DAUER", "120"))
HINWEIS_VORLAUF = 10            # s früher anfangen: so lange dauern Verbinden und Hochladen

log = logging.getLogger("matrix-waechter")


# ── reine Funktionen (testbar) ─────────────────────────────────────
def soll_stand(gif_bytes, name, tempo, hell):
    """Kennung für "dieses GIF mit diesen Einstellungen auf dieser Matrix"."""
    return f"{name} {hashlib.sha256(gif_bytes).hexdigest()[:16]} tempo={tempo} hell={hell}"


# Helligkeit allein per Befehl e2 09 setzen statt neu hochzuladen (25.11.2026: spart zwei
# Uploads am Tag). Erst nach dem Versuch an der Matrix einschalten (MATRIX_HELL_OHNE_UPLOAD=1).
HELL_OHNE_UPLOAD = os.environ.get("MATRIX_HELL_OHNE_UPLOAD", "0") == "1"


def nur_helligkeit_anders(stand, soll):
    """True, wenn sich Stand und Soll nur in hell=… unterscheiden (gleiches GIF, gleiches Tempo)."""
    a, b = re.match(r"^(.*) hell=(\d+)$", stand or ""), re.match(r"^(.*) hell=(\d+)$", soll or "")
    return bool(a and b) and a.group(1) == b.group(1) and a.group(2) != b.group(2)


def stand_lesen(pfad=STAND):
    try:
        with open(pfad) as f:
            return f.read().strip()
    except OSError:
        return ""


def stand_schreiben(text, pfad=STAND):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    tmp = pfad + ".neu"
    with open(tmp, "w") as f:
        f.write(text + "\n")
    os.replace(tmp, pfad)


# Für die Ansage am Anrufbeantworter (matrix_ansage.py): was gerade wirklich auf der Matrix ist (Kurzname),
# was gerade hochgeladen wird (damit die Ansage schon parallel entsteht) und was als Nächstes im Plan steht.
LAEUFT = os.environ.get("MATRIX_LAEUFT", "/var/lib/matrix-waechter/laeuft")
KOMMT = os.environ.get("MATRIX_KOMMT", "/var/lib/matrix-waechter/kommt")
VORSCHAU = os.environ.get("MATRIX_VORSCHAU", "/var/lib/matrix-waechter/vorschau.json")


def laeuft_schreiben(pfad, ziel=None):
    """Kurznamen des GIFs `pfad` ablegen, wenn er sich geändert hat. Nur eine Auskunft für die Ansage:
    ein Fehler hier darf den Wächter nie aufhalten."""
    name = kurzname(pfad)
    try:
        if stand_lesen(ziel or LAEUFT) != name:
            stand_schreiben(name, ziel or LAEUFT)
    except OSError as e:
        log.warning("%s nicht geschrieben: %s", ziel or LAEUFT, e)


def kurzname(pfad):
    return re.sub(r"(_64x16)?\.gif$", "", os.path.basename(pfad))


def vorschau(jetzt=None, anzahl=2, wechsel=None):
    """Die nächsten `anzahl` Plätze des Plans, an denen die Matrix an ist: [(Zeitpunkt, Kurzname), …]."""
    import datetime
    jetzt = jetzt or datetime.datetime.now(matrix_zeitplan.ZONE)
    aus = []
    for tag in range(2):
        d = jetzt.date() + datetime.timedelta(days=tag)
        zeiten = {datetime.datetime.combine(d, z, tzinfo=jetzt.tzinfo) for z in _uhrzeiten(wechsel or GIF_WECHSEL)}
        zeiten |= {von for von, _bis in matrix_zeitplan.fenster(d)}     # Einschalten zwischen zwei Wechseln
        for t in sorted(zeiten):
            if t > jetzt and matrix_zeitplan.soll_an(t):
                aus.append((t, kurzname(regie_gif(t, wechsel) or gif_jetzt(t, wechsel=wechsel))))
                if len(aus) >= anzahl:
                    return aus
    return aus


def vorschau_schreiben(jetzt=None, ziel=None):
    """vorschau() als JSON ablegen, wenn sie sich geändert hat; Fehler halten den Wächter nie auf."""
    ziel = ziel or VORSCHAU
    try:
        inhalt = json.dumps([{"ab": t.isoformat(timespec="seconds"), "name": n} for t, n in vorschau(jetzt)])
        if stand_lesen(ziel) != inhalt:
            stand_schreiben(inhalt, ziel)
    except Exception as e:                      # nur eine Auskunft: nie den Wächter anhalten
        log.warning("%s nicht geschrieben: %s", ziel, text(e))


def naechste_pause(fehlversuche, grund=SCAN_ABSTAND, hoechstens=PAUSE_MAX):
    """Wartezeit nach Fehlschlägen: 30 s, 60 s, 120 s … bis `hoechstens`."""
    return min(grund * 2 ** max(fehlversuche - 1, 0), hoechstens) if fehlversuche else grund


def neustart_noetig(fehlversuche, seit_letztem, nach=NEUSTART_NACH, abstand=NEUSTART_ABSTAND):
    """Grund für einen Strom-Neustart oder None. seit_letztem: s seit dem letzten (None = keiner)."""
    if seit_letztem is not None and seit_letztem < abstand:
        return None
    if fehlversuche >= nach:
        return f"{fehlversuche} Upload-Versuche gescheitert"
    return None


def passt(name, gesucht=MATRIX_NAME):
    return name.startswith("IOTBT") and (not gesucht or name == gesucht or name.endswith(gesucht))


def helligkeit(jetzt=None):
    """Aktuelle Soll-Helligkeit: nach Tageslicht (MATRIX_HELL_TAG/NACHT) oder fest HELL."""
    import datetime
    jetzt = jetzt or datetime.datetime.now(matrix_zeitplan.ZONE)
    h = matrix_zeitplan.hell_soll(jetzt)
    return HELL if h is None else h


def _uhrzeiten(texte):
    import datetime
    return sorted(datetime.time(*map(int, t.split(":"))) for t in texte)


def wechsel_nummer(jetzt, start, wechsel):
    """Wie viele Wechselzeitpunkte seit `start` (beide naiv oder beide mit Zone) vergangen sind."""
    zeiten = _uhrzeiten(wechsel)
    vorbei = lambda t: sum(1 for w in zeiten if t.time() >= w)  # noqa: E731
    tage = (jetzt.date() - start.date()).days
    return tage * len(zeiten) + vorbei(jetzt) - vorbei(start)


def gif_pfad(name):
    """Name aus der Liste → Pfad; Kurzname ohne .gif bekommt _64x16.gif angehängt."""
    if not name.endswith(".gif"):
        name += "_64x16.gif"
    return name if os.path.isabs(name) else os.path.join(GIF_ORDNER, name)


def _zeit(text, zone):
    import datetime
    return datetime.datetime.fromisoformat(text).replace(tzinfo=zone)


def phase_jetzt(jetzt, phasen):
    """(start, liste) der Phase, die zu `jetzt` gilt (die letzte, die schon begonnen hat)."""
    gueltig = [(_zeit(a, jetzt.tzinfo), liste) for a, liste in phasen if liste]
    gueltig.sort(key=lambda p: p[0])
    aktuell = gueltig[0]
    for start, liste in gueltig:
        if start <= jetzt:
            aktuell = (start, liste)
    return aktuell


def naechster_phasenbeginn(jetzt, phasen=None):
    starts = sorted(_zeit(a, jetzt.tzinfo) for a, liste in (phasen or PHASEN)[1:] if liste)
    return next((t for t in starts if t > jetzt), None)


def gif_jetzt(jetzt=None, gifs=None, start=None, wechsel=None, phasen=None):
    """Pfad des GIFs, das jetzt laufen soll."""
    import datetime
    if gifs is not None:                        # eine Liste ab `start` (für Tests)
        phasen = [(start.strftime("%Y-%m-%d %H:%M:%S") if start else GIFS_START, gifs)]
    phasen = phasen or PHASEN
    if not any(liste for _a, liste in phasen):
        return GIF
    jetzt = jetzt or datetime.datetime.now(matrix_zeitplan.ZONE)
    beginn, liste = phase_jetzt(jetzt, phasen)
    n = max(0, wechsel_nummer(jetzt, beginn, wechsel or GIF_WECHSEL)) if jetzt >= beginn else 0
    return gif_pfad(liste[n % len(liste)])


# Programm des Tages (matrix_regie.py): {"tag": "2026-12-12", "plan": {"16:15": Kurzname, …}}. Gilt nur an
# diesem Tag und nur für die Plätze, die darin stehen; sonst der Wechselplan.
REGIE = os.environ.get("MATRIX_REGIE", "/var/lib/matrix-waechter/regie.json")


def regie_gif(jetzt=None, wechsel=None, pfad=None):
    """Pfad der Animation aus dem Programm des Tages für den laufenden Platz oder None."""
    import datetime
    jetzt = jetzt or datetime.datetime.now(matrix_zeitplan.ZONE)
    vorbei = [z for z in _uhrzeiten(wechsel or GIF_WECHSEL) if z <= jetzt.time()]
    try:
        with open(pfad or REGIE, encoding="utf-8") as f:
            programm = json.load(f)
        if not vorbei or programm["tag"] != jetzt.date().isoformat():
            return None
        if not set(programm["plan"]) <= {z.strftime("%H:%M") for z in _uhrzeiten(wechsel or GIF_WECHSEL)}:
            return None                         # Programm aus einem anderen Takt: bis zur neuen Regie gilt der Plan
        name = programm["plan"].get(vorbei[-1].strftime("%H:%M"))
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9_]+", name) or phase_geht_vor(jetzt):
        return None
    ziel = gif_pfad(name)
    return ziel if os.path.exists(ziel) else None


WUNSCH_VOR_PHASE = 120          # s vor einem Phasenbeginn gehört die Matrix wieder dem Plan …
WUNSCH_NACH_PHASE = 900         # … und so lange danach (der Neujahrsgruß geht vor)


def phase_geht_vor(jetzt, phasen=None):
    """True um einen Phasenbeginn herum: dann gilt nur der Plan."""
    return any(-WUNSCH_VOR_PHASE <= (jetzt - _zeit(ab, jetzt.tzinfo)).total_seconds() < WUNSCH_NACH_PHASE
               for ab, liste in (PHASEN if phasen is None else phasen)[1:] if liste)


def wunsch_gif(jetzt=None, phasen=None):
    """Pfad der per Anruf gewünschten Animation (matrix_wunsch.py), die jetzt laufen soll, oder None."""
    import datetime
    jetzt = jetzt or datetime.datetime.now(matrix_zeitplan.ZONE)
    name = matrix_zeitplan.wunsch_lesen(jetzt)
    if not name or not matrix_zeitplan.soll_an(jetzt) or phase_geht_vor(jetzt, phasen):
        return None
    pfad = gif_pfad(name)
    return pfad if os.path.exists(pfad) else None


def hinweis_gif(jetzt=None, phasen=None):
    """Pfad der Seite zwischendurch (MATRIX_HINWEIS), wenn sie jetzt laufen soll, sonst None."""
    import datetime
    if not HINWEIS:
        return None
    jetzt = jetzt or datetime.datetime.now(matrix_zeitplan.ZONE)
    takt = HINWEIS_ALLE * 60
    noch = takt - (jetzt.hour * 3600 + jetzt.minute * 60 + jetzt.second) % takt
    if noch > HINWEIS_DAUER + HINWEIS_VORLAUF or not matrix_zeitplan.soll_an(jetzt) or phase_geht_vor(jetzt, phasen):
        return None
    pfad = gif_pfad(HINWEIS)
    return pfad if os.path.exists(pfad) else None


def sonder_gif(jetzt=None):
    """Was jetzt statt des Plans laufen soll: ein Wunsch, sonst die Seite zwischendurch, sonst None."""
    return wunsch_gif(jetzt) or hinweis_gif(jetzt)


async def schlafen(sekunden, sonder):
    """Wie asyncio.sleep, endet aber sofort, wenn ein Wunsch oder die Seite zwischendurch kommt,
    wechselt oder ausläuft (sonder: Ergebnis von sonder_gif() zu Beginn der Runde)."""
    ende = time.monotonic() + sekunden
    while (rest := ende - time.monotonic()) > 0:
        if sonder_gif() != sonder:
            return
        await asyncio.sleep(min(1.0, rest))


def takt_minuten(zeiten):
    """Gleichmäßiger Abstand der Wechselzeiten in Minuten oder None."""
    minuten = sorted(int(z[:2]) * 60 + int(z[3:5]) for z in zeiten)
    abstaende = {b - a for a, b in zip(minuten, minuten[1:] + [minuten[0] + 24 * 60])} if minuten else set()
    return abstaende.pop() if len(abstaende) == 1 else None


def takt_warnung(zeiten=None, minuten=None):
    """Text, wenn MATRIX_WECHSEL_MINUTEN nicht zum erzeugten Plan passt, sonst None."""
    zeiten, minuten = zeiten or GIF_WECHSEL, WECHSEL_MINUTEN if minuten is None else minuten
    if not minuten or takt_minuten(zeiten) == (int(minuten) if minuten.isdigit() else minuten):
        return None
    return (f"MATRIX_WECHSEL_MINUTEN={minuten}, der Wechselplan wechselt aber {wechsel_text(zeiten)}: "
            "Plan neu erzeugen (werkzeug/einspielen.sh)")


def wechsel_text(zeiten):
    """Für die Startzeile: wenige Zeiten einzeln, gleichmäßige als Abstand ("alle 15 min"),
    sonst zusammengefasst. Gewechselt (hochgeladen) wird nur, solange die Matrix an ist."""
    if len(zeiten) <= 4:
        return "um " + " und ".join(zeiten)
    minuten = [int(z[:2]) * 60 + int(z[3:5]) for z in zeiten]
    abstaende = {b - a for a, b in zip(minuten, minuten[1:])}
    if len(abstaende) == 1:
        return f"alle {abstaende.pop()} min"
    return f"{len(zeiten)}-mal am Tag ({zeiten[0]} … {zeiten[-1]})"


def stromlos_nach_zeitplan(jetzt, steckdose=None):
    """True, wenn die Steckdose die Matrix jetzt ausschaltet (oder schon aus hat): dann nicht
    suchen und nicht hochladen. Sonst begann um 08:30 ein Upload in derselben Sekunde, in der
    der Zeitplan die Steckdose ausschaltete, und scheiterte jeden Tag (24.11.2026)."""
    return bool(STECKDOSE if steckdose is None else steckdose) and not matrix_zeitplan.soll_an(jetzt)


def anzeige_soll(jetzt=None, steckdose=None):
    """'an'/'aus' nach Zeitplan, wenn KEINE Steckdose da ist; sonst None (Steckdose schaltet)."""
    import datetime
    if (STECKDOSE if steckdose is None else steckdose):
        return None
    jetzt = jetzt or datetime.datetime.now(matrix_zeitplan.ZONE)
    return "an" if matrix_zeitplan.soll_an(jetzt) else "aus"


async def anzeige_setzen(m, soll):
    """Anzeige ein- oder ausschalten (Verbindung steht schon)."""
    await m.senden(bytes([0x71, 0x23 if soll == "an" else 0x24]))


async def anzeige_schalten(name, soll):
    """Verbinden (schaltet die Anzeige an), bei 'aus' wieder ausschalten, trennen. True = geklappt."""
    m = Matrix(name)
    try:
        await asyncio.wait_for(m.verbinden(), 60)
        await anzeige_setzen(m, soll)
        return True
    except Exception as e:
        log.warning("Anzeige %s auf %s fehlgeschlagen: %s", soll, name, text(e))
        return False
    finally:
        try:
            await m.trennen()
        except Exception:
            pass


def text(e):
    return str(e) or type(e).__name__


# ── Steckdose und Bluetooth ────────────────────────────────────────
def steckdose(befehl, basis=STECKDOSE):
    """GET <basis>/<befehl> (ein|aus). True = Antwort 200."""
    try:
        with urllib.request.urlopen(f"{basis}/{befehl}", timeout=10) as r:
            return r.status == 200
    except OSError as e:
        log.warning("Steckdose %s/%s nicht erreichbar: %s", basis, befehl, e)
        return False


async def strom_neustart(grund):
    log.warning("Matrix-Neustart über die Steckdose: %s", grund)
    aus = steckdose("aus")
    await asyncio.sleep(AUS_SEKUNDEN)
    ein = steckdose("ein")
    if not ein:                                 # nie aus lassen
        await asyncio.sleep(5)
        ein = steckdose("ein")
    log.info("Steckdose aus=%s ein=%s, warte 20 s auf die Matrix", aus, ein)
    await asyncio.sleep(20)
    return ein


def haengende_trennen():
    """Trennt IOTBT-Verbindungen, die BlueZ offen hält (sonst taucht die Matrix nicht auf)."""
    try:
        out = subprocess.run(["bluetoothctl", "devices", "Connected"], capture_output=True,
                             text=True, timeout=10).stdout
    except (OSError, subprocess.SubprocessError) as e:
        log.warning("bluetoothctl nicht nutzbar: %s", e)
        return []
    getrennt = []
    for adresse, name in re.findall(r"Device\s+([0-9A-F:]{17})\s+(\S+)", out, re.I):
        if passt(name):
            subprocess.run(["bluetoothctl", "disconnect", adresse], capture_output=True, timeout=15)
            log.info("Hängende Verbindung zu %s (%s) getrennt", name, adresse)
            getrennt.append(adresse)
    return getrennt


async def matrix_suchen():
    """Name der Matrix oder None. Endet beim ersten Treffer, sonst nach SCAN_DAUER – bis 10.12.2026
    wurde immer die ganzen 8 s gesucht, auch wenn die Matrix sofort da war."""
    from bleak import BleakScanner
    name = None

    def treffer(geraet, werbung):
        nonlocal name
        n = geraet.name or werbung.local_name or ""
        if not passt(n):
            return False
        name = n
        return True
    await BleakScanner.find_device_by_filter(treffer, timeout=SCAN_DAUER)
    return name


def gifs_pruefen(pfade):
    """Beim Start: gibt es jedes GIF, und ist es schon im Vorrat? Meldet, was fehlt; zurück kommt
    die Zahl der vorhandenen. Gelesen wird ein GIF erst, wenn es dran ist – bis 10.12.2026 wurden
    hier alle zerlegt (2 s je GIF, zuletzt 8 min), obwohl der Upload nur den Vorrat braucht."""
    da, ohne = 0, []
    for pfad in pfade:
        try:
            with open(pfad, "rb") as f:
                gif_bytes = f.read()
        except OSError:
            log.error("GIF nicht gefunden: %s", pfad)
            continue
        da += 1
        if not os.path.exists(vorrat_pfad(gif_bytes)):
            ohne.append(os.path.basename(pfad))
    if ohne:
        log.info("%d GIFs noch ohne Vorrat (werden komprimiert, wenn sie dran sind): %s",
                 len(ohne), " ".join(ohne))
    return da


def gif_komprimiert(gif_bytes, name):
    """Komprimierte Bilder: aus dem Vorrat, sonst jetzt komprimiert und dort abgelegt;
    None bei zu vielen Bildern."""
    komprimiert = vorrat_lesen(gif_bytes)
    if komprimiert is None:
        log.info("GIF %s ist nicht im Vorrat, wird komprimiert", name)
        bilder, _dauern = gif_bilder(io.BytesIO(gif_bytes))
        if len(bilder) <= MAX_BILDER:           # sonst nicht erst lange komprimieren
            komprimiert = [a2pl.compress(b) for b in bilder]
            try:
                vorrat_schreiben(gif_bytes, komprimiert)
            except OSError as e:
                log.warning("Vorrat für %s nicht geschrieben: %s", name, e)
    anzahl = len(bilder) if komprimiert is None else len(komprimiert)
    if anzahl > MAX_BILDER:
        log.error("GIF %s hat %d Bilder, die Matrix nimmt höchstens %d – übersprungen",
                  name, anzahl, MAX_BILDER)
        return None
    return komprimiert


def gif_holen(pfad, cache):
    """(GIF-Bytes, komprimierte Bilder) für `pfad`; None bei fehlender, kaputter oder zu großer
    Datei (einmal gemeldet). cache: Pfad → (mtime, daten), hält nur das zuletzt geholte GIF;
    neu gelesen wird es, wenn sich die Datei geändert hat."""
    alt = cache.get(pfad)
    try:
        mtime = os.path.getmtime(pfad)
        if alt and alt[0] == mtime:
            return alt[1]
        with open(pfad, "rb") as f:
            gif_bytes = f.read()
    except OSError:
        if not alt or alt[0] != "fehlt":
            log.error("GIF nicht gefunden: %s", pfad)
        cache.clear()
        cache[pfad] = ("fehlt", None)
        return None
    name = os.path.basename(pfad)
    if alt and alt[0] != "fehlt":
        log.info("GIF %s hat sich geändert, neu gelesen", name)
    try:
        komprimiert = gif_komprimiert(gif_bytes, name)
    except Exception as e:                      # halb kopiert o. ä.: nicht den Dienst mitreißen
        log.error("GIF %s nicht lesbar: %s", name, text(e))
        komprimiert = None
    daten = (gif_bytes, komprimiert) if komprimiert else None
    cache.clear()
    cache[pfad] = (mtime, daten)
    return daten


async def _verbinden_hochladen(m, komprimiert, hell):
    await m.verbinden()
    await hochladen(m, komprimiert, TEMPO, hell, komprimiert)
    if anzeige_soll() == "aus":                 # Verbinden hat die Anzeige eingeschaltet
        await anzeige_setzen(m, "aus")


async def helligkeit_schicken(name, hell):
    """Nur Tempo und Helligkeit setzen (kein Upload). True = geklappt."""
    m = Matrix(name)
    try:
        await asyncio.wait_for(m.verbinden(), 90)
        await m.senden(bytes([0xE2, 0x09, 0x01, TEMPO, hell, 0x00]))
        if anzeige_soll() == "aus":                 # Verbinden hat die Anzeige eingeschaltet
            await anzeige_setzen(m, "aus")
        return True
    except Exception as e:
        log.warning("Helligkeit auf %s fehlgeschlagen: %s", name, text(e))
        return False
    finally:
        try:
            await m.trennen()
        except Exception:
            pass


async def einmal_hochladen(name, komprimiert, hell=HELL):
    """Verbinden, hochladen, trennen. True = geklappt."""
    m = Matrix(name)
    try:
        # Obergrenze für alles: bei schwachem Signal hing bleak hier schon > 3 min
        # (23.11.2026); 255 Bilder brauchen ~40 s, dazu bis 45 s Verbindungsaufbau.
        await asyncio.wait_for(_verbinden_hochladen(m, komprimiert, hell), HOCHLADEN_MAX)
        return True
    except Exception as e:
        log.warning("Hochladen auf %s fehlgeschlagen: %s", name, text(e))
        return False
    finally:
        try:
            await m.trennen()
        except Exception:
            pass


async def main():
    matrix_zeitplan.log_einrichten()
    namen = [g for _a, liste in PHASEN for g in liste]
    alle = list(dict.fromkeys(gif_pfad(g) for g in namen)) or [GIF]
    if HINWEIS:
        alle = list(dict.fromkeys(alle + [gif_pfad(HINWEIS)]))
    cache = {}                                  # nur das aktuelle GIF, siehe gif_holen
    da = gifs_pruefen(alle)
    if not da:
        log.error("Kein brauchbares GIF")
        sys.exit(2)                             # Dienst startet dann nicht endlos neu
    if matrix_zeitplan.HELL_TAG is None:
        hell_text = str(HELL)
    else:
        hell_text = (f"{matrix_zeitplan.HELL_TAG} ab Sonnenaufgang, {matrix_zeitplan.HELL_NACHT} ab "
                     f"{matrix_zeitplan.HELL_NACH_UNTERGANG} min nach Sonnenuntergang")
    if GIFS:
        gif_text = (f"{da} von {len(alle)} GIFs in {len(PHASEN)} "
                    f"Phasen, Wechsel {wechsel_text(GIF_WECHSEL)}, jetzt {os.path.basename(regie_gif() or gif_jetzt())}")
    else:
        gif_text = GIF
    if HINWEIS:
        gif_text += f", alle {HINWEIS_ALLE} min {HINWEIS_DAUER} s lang {os.path.basename(gif_pfad(HINWEIS))}"
    import datetime
    an = matrix_zeitplan.an_text(datetime.datetime.now(matrix_zeitplan.ZONE).date())
    log.info("Matrix-Wächter gestartet, Matrix heute an %s (nur dann Uploads), %s, Tempo %d, "
             "Helligkeit %s, Steckdose %s", an, gif_text, TEMPO, hell_text, STECKDOSE or "keine")
    if GIFS and (warnung := takt_warnung()):
        log.warning("%s", warnung)
    haengende_trennen()
    fehlversuche, letzter_neustart, gemeldet, letzter_wunsch = 0, None, None, None
    import datetime
    zone = matrix_zeitplan.ZONE
    while True:
        jetzt = datetime.datetime.now(zone)
        if matrix_zeitplan.ende_erreicht(jetzt):   # Saison vorbei: nichts mehr tun
            if gemeldet != "ende":
                log.info("Ende erreicht (%s) – keine Uploads und kein Einschalten mehr", matrix_zeitplan.ENDE)
                gemeldet = "ende"
            await asyncio.sleep(600)
            continue
        wunsch = wunsch_gif(jetzt)
        if wunsch != letzter_wunsch:
            log.info("Wunsch: %s", os.path.basename(wunsch) if wunsch else "vorbei, weiter nach Plan")
            letzter_wunsch = wunsch
        sonder = sonder_gif(jetzt)
        name = None
        if not stromlos_nach_zeitplan(jetzt):
            try:
                name = await matrix_suchen()
            except Exception as e:              # Bluetooth kurz weg o. ä.
                log.warning("Suche fehlgeschlagen: %s", e)
        jetzt = datetime.datetime.now(zone)
        beginn = naechster_phasenbeginn(jetzt)
        if beginn and (beginn - jetzt).total_seconds() <= 20:   # Phasenbeginn sekundengenau
            await asyncio.sleep(max(0.0, (beginn - datetime.datetime.now(zone)).total_seconds()))
            log.info("Phasenbeginn %s", beginn.strftime("%d.%m.%Y %H:%M:%S"))
        pfad = sonder_gif() or regie_gif() or gif_jetzt()
        vorschau_schreiben()
        daten = gif_holen(pfad, cache)          # liest neu, wenn sich die Datei geändert hat
        if name and daten is None:              # fehlt/zu groß: nichts hochladen
            name = None
        if name:
            gif_bytes, komprimiert = daten
            hell = helligkeit()
            soll = soll_stand(gif_bytes, name, TEMPO, hell)
            if stand_lesen() == soll:
                laeuft_schreiben(pfad)
                if gemeldet != soll:
                    log.info("%s hat das GIF schon (%s), nichts zu tun", name, soll)
                    gemeldet = soll
            elif HELL_OHNE_UPLOAD and nur_helligkeit_anders(stand_lesen(), soll):
                if await helligkeit_schicken(name, hell):
                    stand_schreiben(soll)
                    laeuft_schreiben(pfad)
                    log.info("%s: Helligkeit %d gesetzt, ohne Upload", name, hell)
                    fehlversuche, gemeldet = 0, soll
                else:
                    fehlversuche += 1
            else:
                if sum(map(len, komprimiert)) > MAX_BYTES:          # zu groß: Matrix würde hängen
                    if gemeldet != "gross " + pfad:
                        log.error("%s ist komprimiert %d Bytes, zu groß (höchstens %d) – übersprungen",
                                  os.path.basename(pfad), sum(map(len, komprimiert)), MAX_BYTES)
                        gemeldet = "gross " + pfad
                    await schlafen(naechste_pause(0), sonder)
                    continue
                log.info("%s: lade %s hoch (%s)", name, os.path.basename(pfad), soll)
                laeuft_schreiben(pfad, KOMMT)   # die Ansage entsteht schon, während hochgeladen wird
                if await einmal_hochladen(name, komprimiert, hell):
                    stand_schreiben(soll)
                    laeuft_schreiben(pfad)
                    fehlversuche, gemeldet = 0, soll
                    if anzeige_soll():
                        stand_schreiben(anzeige_soll(), ANZEIGE)
                else:
                    fehlversuche += 1
            anzeige = anzeige_soll()                # ohne Steckdose: Anzeige nach Zeitplan
            if anzeige and stand_lesen(ANZEIGE) != anzeige:
                if await anzeige_schalten(name, anzeige):
                    stand_schreiben(anzeige, ANZEIGE)
                    log.info("Anzeige %s (Zeitplan, ohne Steckdose)", anzeige)
        if STECKDOSE:
            seit = None if letzter_neustart is None else time.monotonic() - letzter_neustart
            grund = neustart_noetig(fehlversuche, seit)
            if grund:
                await strom_neustart(grund)
                letzter_neustart, fehlversuche = time.monotonic(), 0
                continue
        pause = naechste_pause(fehlversuche)
        if sonder and not name:                 # Matrix nicht gefunden: bald noch einmal versuchen
            pause = min(pause, 5)
        jetzt = datetime.datetime.now(zone)
        beginn = naechster_phasenbeginn(jetzt)
        if beginn:                              # rechtzeitig vorher suchen
            pause = min(pause, max(1.0, (beginn - jetzt).total_seconds() - SCAN_DAUER - 6))
        await schlafen(pause, sonder)


if __name__ == "__main__":
    asyncio.run(main())
