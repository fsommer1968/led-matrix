#!/usr/bin/env python3
"""Ansage am Anrufbeantworter für Wünsche: sagt, was die Matrix gerade zeigt.

  Matrix-Wächter → /var/lib/matrix-waechter/laeuft (Kurzname) → Beschreibung aus gifs/README.md
  → Sprachausgabe (speaches, OpenAI-artig, /audio/speech) → WAV → FRITZ!Box (Ansage des Anrufbeantworters)

Die Ansage hat drei Teile mit kurzer Pause dazwischen:
  „Die Anzeige zeigt jetzt:“ – Beschreibung der Animation – „Formulier deinen Wunsch …“
Ist die Matrix nach Zeitplan aus, sagt die Ansage das und nennt die nächste Einschaltzeit.
Die Seite mit der Rufnummer und die Fragezeichen ändern die Ansage nicht. Geht die Matrix an, bleibt die
Ansage „gerade aus“, bis der Wächter die erste Animation geladen hat (höchstens ANSAGE_EINSCHALT_WARTEN s):
bis dahin steht in laeuft noch, was am Vorabend lief.

Die Sprachausgabe dauert etwa so lange wie die Ansage selbst (12–33 s), das Hochladen auf die Box unter 1 s.
Deshalb entsteht die Ansage vorher: für die nächsten Plätze des Wechselplans (vorschau.json vom Wächter) und,
sobald der Wächter mit dem Hochladen auf die Matrix beginnt, für das, was gerade kommt (kommt). Fertige
Ansagen liegen in ANSAGE_SPEICHER; wechselt die Matrix, geht die Ansage in unter einer Sekunde auf die Box.

Hochgeladen wird wie in der Weboberfläche (POST /cgi-bin/firmwarecfg). Dafür braucht der Benutzer das
Recht „FRITZ!Box Einstellungen“. Ohne das Recht antwortet die Box nur mit einem leeren „200“ und verwirft
die Datei. Benutzer: ANSAGE_BENUTZER/ANSAGE_PASSWORT (/etc/matrix-ansage.env), sonst der Benutzer des
Wunsch-Dienstes (FRITZ_BENUTZER/FRITZ_PASSWORT).

Aufruf:  matrix_ansage.py                Dienst (alle ANSAGE_TAKT s nachsehen)
         matrix_ansage.py pruefen        Anmeldung, Recht, Anrufbeantworter, Sprachausgabe prüfen
         matrix_ansage.py text [NAME]    Text der Ansage zeigen (ohne NAME: was gerade läuft)
         matrix_ansage.py datei NAME X.wav   Ansage nur als Datei erzeugen
         matrix_ansage.py jetzt [NAME]   Ansage sofort erzeugen und hochladen

Nur Python-Standardbibliothek.
"""
import datetime
import hashlib
import io
import json
import logging
import os
import re
import sys
import time
import urllib.parse
import uuid
import wave
import xml.etree.ElementTree as ET

import matrix_wunsch as mw
import matrix_zeitplan

E = os.environ.get
BOX = E("ANSAGE_BOX", re.sub(r":\d+$", "", mw.FRITZ_URL))        # Weboberfläche, ohne :49000
AB_NAME = E("ANSAGE_AB", mw.AB_NAME)
TTS_URL = E("ANSAGE_URL", mw.WHISPER_URL).rstrip("/")             # derselbe Container wie die Spracherkennung
TTS_MODELL = E("ANSAGE_MODELL", "speaches-ai/piper-de_DE-thorsten-high")
TTS_STIMME = E("ANSAGE_STIMME", "thorsten")
TEMPO = float(E("ANSAGE_TEMPO", "0.88"))                         # Piper spricht mit 1.0 zu schnell (12.12.2026)
# Piper macht zwischen Sätzen kaum eine Pause (~0,1 s) und an Kommas keine: deshalb wird jedes Stück einzeln
# gesprochen und Stille eingefügt – zwischen den Teilen der Ansage, nach einem Satz, nach Komma oder Gedankenstrich.
PAUSE = float(E("ANSAGE_PAUSE", "0.5"))
PAUSE_EINLEITUNG = float(E("ANSAGE_PAUSE_EINLEITUNG", "0.4"))     # nach „Die Anzeige zeigt jetzt:“ (12.12.2026)
PAUSE_SATZ = float(E("ANSAGE_PAUSE_SATZ", "0.35"))
PAUSE_KOMMA = float(E("ANSAGE_PAUSE_KOMMA", "0.2"))
TAKT = float(E("ANSAGE_TAKT", "2"))                               # s: liest dabei nur lokale Dateien
ABSTAND = int(E("ANSAGE_ABSTAND", "10"))                          # s: höchstens so oft hochladen
EINSCHALT_WARTEN = int(E("ANSAGE_EINSCHALT_WARTEN", "120"))       # s: nach dem Einschalten auf den Wächter warten
LAEUFT = E("MATRIX_LAEUFT", "/var/lib/matrix-waechter/laeuft")
KOMMT = E("MATRIX_KOMMT", "/var/lib/matrix-waechter/kommt")
VORSCHAU = E("MATRIX_VORSCHAU", "/var/lib/matrix-waechter/vorschau.json")
SPEICHER = E("ANSAGE_SPEICHER", "/var/lib/matrix-waechter/ansagen")
SPEICHER_MAX = int(E("ANSAGE_SPEICHER_MAX", "40"))                # fertige Ansagen (je 0,5–2 MB)
GEMERKT = E("ANSAGE_GEMERKT", "/var/lib/matrix-waechter/ansage.json")
GIF_ORDNER = E("MATRIX_GIF_ORDNER", "/opt/matrix/gifs")
BESCHREIBUNG = E("WUNSCH_BESCHREIBUNG", os.path.join(GIF_ORDNER, "README.md"))
NICHT_ANSAGEN = {mw.FRAGE, "test_app", E("MATRIX_HINWEIS", "wunschnummer")}
EINLEITUNG = E("ANSAGE_EINLEITUNG", "Die Anzeige zeigt jetzt:")
SCHLUSS = E("ANSAGE_SCHLUSS", "Formulier deinen Wunsch an eine Animation, wie „Adventskranz“ "
                              "oder „spielende Kinder im Schnee“.")
LAENGE_MAX = 55         # s: die FRITZ!Box nimmt höchstens 60 s
PAUSE_ZUGANG = 1800     # s nach abgelehnter Anmeldung: die Box sperrt nach Fehlversuchen

log = logging.getLogger("matrix-ansage")


class AnsageFehler(Exception):
    """Sprachausgabe oder FRITZ!Box machen nicht mit."""


class ZugangFehler(AnsageFehler):
    """Anmeldung abgelehnt oder Recht fehlt: nicht gleich wieder versuchen."""


# ── reine Funktionen (testbar) ─────────────────────────────────────
def beschreibungen(pfad=None):
    """{Kurzname: deutsche Beschreibung} aus gifs/README.md (die Zeile nach der Überschrift)."""
    with open(pfad or BESCHREIBUNG, encoding="utf-8") as f:
        zeilen = f.read().splitlines()
    return {m.group(1): danach.strip() for z, danach in zip(zeilen, zeilen[1:])
            if (m := re.match(r"\*\*\[`([a-z0-9_]+)`\]", z)) and danach.strip()}


def naechstes_an(jetzt, tage=3):
    """Beginn des nächsten Einschaltfensters nach `jetzt` oder None (Saison vorbei)."""
    for t in range(tage):
        for von, _bis in matrix_zeitplan.fenster(jetzt.date() + datetime.timedelta(days=t)):
            if von > jetzt and not matrix_zeitplan.ende_erreicht(von, matrix_zeitplan.ENDE):
                return von
    return None


def uhrzeit_sprechen(t):
    """16:04 → „16 Uhr 4“, 06:30 → „6 Uhr 30“, 07:00 → „7 Uhr“ (so liest Piper es richtig vor)."""
    return f"{t.hour} Uhr" + (f" {t.minute}" if t.minute else "")


def texte(name, beschr, jetzt, an=None):
    """Die drei Teile der Ansage. `name` = was läuft (oder None), `an` = Matrix nach Zeitplan an."""
    an = matrix_zeitplan.soll_an(jetzt) if an is None else an
    if an and name and beschr.get(name):
        return [EINLEITUNG, beschr[name], SCHLUSS]
    if matrix_zeitplan.ende_erreicht(jetzt, matrix_zeitplan.ENDE):
        return ["Die Anzeige ist für diese Saison ausgeschaltet.", "Danke für deine Wünsche!"]
    naechst = naechstes_an(jetzt)
    if not an and naechst:
        tag = "heute" if naechst.date() == jetzt.date() else "morgen" if naechst.date() == jetzt.date() + \
            datetime.timedelta(days=1) else f"am {naechst.day}.{naechst.month}."
        return ["Die Anzeige ist gerade aus.", f"Sie geht {tag} um {uhrzeit_sprechen(naechst)} wieder an.",
                "Dann kannst du dir hier eine Animation wünschen."]
    return [EINLEITUNG.rstrip(":") + " eine Animation.", SCHLUSS]      # Beschreibung fehlt


_TRENNER = re.compile(r"(?P<komma>(?<=[,;])\s+|\s+[–—-]\s+)|(?P<satz>(?<=[.!?…:])\s+)")


def stuecke(teile):
    """Teile der Ansage → [(Text, Pause danach in s), …]: getrennt an Satzende, Komma und Gedankenstrich."""
    aus = []
    for i, teil in enumerate(teile):
        pos = 0
        for m in _TRENNER.finditer(teil):
            if teil[pos:m.start()].strip():
                aus.append((teil[pos:m.start()].strip(), PAUSE_KOMMA if m.group("komma") else PAUSE_SATZ))
            pos = m.end()
        if teil[pos:].strip():
            aus.append((teil[pos:].strip(), PAUSE_EINLEITUNG if i == 0 else PAUSE))
    return aus


def wav_zusammen(stuecke, pause=None):
    """WAV-Dateien (gleiches Format) zu einer WAV verbinden; dazwischen `pause` s Stille (eine Zahl oder
    eine Liste mit einer Zahl je Lücke)."""
    pause = PAUSE if pause is None else pause
    pausen = pause if isinstance(pause, (list, tuple)) else [pause] * len(stuecke)
    daten, form = [], None
    for i, s in enumerate(stuecke):
        with wave.open(io.BytesIO(s)) as w:
            f = (w.getnchannels(), w.getsampwidth(), w.getframerate())
            if form and f != form:
                raise AnsageFehler(f"Sprachausgabe liefert verschiedene Formate: {form} / {f}")
            form = f
            if i:
                daten.append(b"\0" * (int(f[2] * pausen[i - 1]) * f[0] * f[1]))
            daten.append(w.readframes(w.getnframes()))
    aus = io.BytesIO()
    with wave.open(aus, "wb") as w:
        w.setnchannels(form[0])
        w.setsampwidth(form[1])
        w.setframerate(form[2])
        w.writeframes(b"".join(daten))
    return aus.getvalue()


def wav_sekunden(wav):
    with wave.open(io.BytesIO(wav)) as w:
        return w.getnframes() / w.getframerate()


def login_antwort(challenge, passwort):
    """Antwort auf die Anmelde-Aufforderung der FRITZ!Box (login_sid.lua, Version 2: PBKDF2)."""
    if not challenge.startswith("2$"):
        raise ZugangFehler("FRITZ!Box bietet nur die alte MD5-Anmeldung an")
    _v, i1, s1, i2, s2 = challenge.split("$")
    h1 = hashlib.pbkdf2_hmac("sha256", passwort.encode(), bytes.fromhex(s1), int(i1))
    h2 = hashlib.pbkdf2_hmac("sha256", h1, bytes.fromhex(s2), int(i2))
    return f"{s2}${h2.hex()}"


def multipart(felder, datei):
    """(Content-Type, Inhalt) für das Formular der Ansage; `datei` = (Feldname, Dateiname, Bytes)."""
    g = uuid.uuid4().hex
    teile = [f'--{g}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in felder]
    feld, dateiname, inhalt = datei
    teile.append(f'--{g}\r\nContent-Disposition: form-data; name="{feld}"; filename="{dateiname}"\r\n'
                 f'Content-Type: audio/wav\r\n\r\n'.encode() + inhalt + f"\r\n--{g}--\r\n".encode())
    return f"multipart/form-data; boundary={g}", b"".join(teile)


def upload_ergebnis(status, inhalt):
    """Antwort von firmwarecfg bewerten: None = gespeichert, sonst Fehlertext."""
    if status == 200 and not inhalt.strip():
        return "leere Antwort – dem Benutzer fehlt das Recht „FRITZ!Box Einstellungen“"
    try:
        d = json.loads(inhalt)
    except ValueError:
        return f"HTTP {status}, Antwort ist kein JSON"
    fehler = d.get("errors") if isinstance(d, dict) else None
    if status == 200 and not fehler:
        return None
    f = (fehler or [{}])[0]
    return f"HTTP {status}, Fehler {f.get('code', '?')}: {f.get('message', '')}"


# ── Sprachausgabe und FRITZ!Box ────────────────────────────────────
def sprechen(text, tempo=None):
    daten = json.dumps({"model": TTS_MODELL, "voice": TTS_STIMME, "input": text, "response_format": "wav",
                        "speed": TEMPO if tempo is None else tempo}).encode()
    kopf = {"Content-Type": "application/json", "Authorization": f"Bearer {E('ANSAGE_SCHLUESSEL', E('WHISPER_SCHLUESSEL', ''))}"}
    try:
        status, _k, wav = mw.abrufen(TTS_URL + "/audio/speech", daten, kopf, 120)
    except OSError as e:
        raise AnsageFehler(f"Sprachausgabe nicht erreichbar: {e}")
    if status != 200 or wav[:4] != b"RIFF":
        raise AnsageFehler(f"Sprachausgabe: HTTP {status}, {len(wav)} Bytes")
    return wav


def ansage_wav(teile, sprecher=None):
    """Teile sprechen und mit Pausen verbinden; zu lang für die Box → einmal schneller sprechen."""
    sprecher = sprecher or sprechen
    st = stuecke(teile)

    def sprich(tempo):
        return wav_zusammen([sprecher(t, tempo) for t, _p in st], [p for _t, p in st[:-1]])
    wav = sprich(TEMPO)
    if wav_sekunden(wav) > LAENGE_MAX:
        wav = sprich(TEMPO * wav_sekunden(wav) / (LAENGE_MAX - 2))
    if wav_sekunden(wav) > LAENGE_MAX:
        raise AnsageFehler(f"Ansage zu lang ({wav_sekunden(wav):.0f} s, höchstens {LAENGE_MAX} s)")
    return wav


class Box:
    """Weboberfläche der FRITZ!Box: anmelden, Ansage hochladen, abmelden."""

    def __init__(self, basis=None, benutzer=None, passwort=None, ab_name=None, tr064=None):
        self.basis = (basis or BOX).rstrip("/")
        self.tr064 = tr064 or mw.FRITZ_URL
        eigener = bool(E("ANSAGE_BENUTZER"))   # sonst der Benutzer des Wunsch-Dienstes
        self.benutzer = (E("ANSAGE_BENUTZER") if eigener else E("FRITZ_BENUTZER", "")) if benutzer is None else benutzer
        self.passwort = (E("ANSAGE_PASSWORT", "") if eigener else E("FRITZ_PASSWORT", "")) if passwort is None else passwort
        self.ab_name = ab_name or AB_NAME
        self.index = None

    def _anmelden(self):
        status, _k, x = mw.abrufen(self.basis + "/login_sid.lua?version=2")
        ch = ET.fromstring(x).findtext("Challenge") or ""
        daten = urllib.parse.urlencode({"username": self.benutzer,
                                        "response": login_antwort(ch, self.passwort)}).encode()
        status, _k, x = mw.abrufen(self.basis + "/login_sid.lua?version=2", daten,
                                   {"Content-Type": "application/x-www-form-urlencoded"})
        t = ET.fromstring(x)
        sid = t.findtext("SID") or ""
        if not sid.strip("0"):
            raise ZugangFehler("FRITZ!Box lehnt Benutzer oder Passwort für die Ansage ab")
        rechte = [e.text for e in t.iter("Name")]
        if "BoxAdmin" not in rechte:
            self._abmelden(sid)
            raise ZugangFehler(f"dem Benutzer „{self.benutzer}“ fehlt das Recht „FRITZ!Box Einstellungen“ "
                               f"(hat: {', '.join(rechte) or 'keine'})")
        return sid

    def _abmelden(self, sid):
        try:
            mw.abrufen(self.basis + "/login_sid.lua?version=2", urllib.parse.urlencode({"logout": 1, "sid": sid}).encode(),
                       {"Content-Type": "application/x-www-form-urlencoded"})
        except OSError:
            pass

    def _index(self):
        """Nummer des Anrufbeantworters über TR-064 (mit denselben Zugangsdaten)."""
        if self.index is None:
            tr = mw.Box(self.tr064, benutzer=self.benutzer, passwort=self.passwort, ab_name=self.ab_name)
            try:
                self.index = tr._index()
            except mw.ZugangFehler as e:
                raise ZugangFehler(str(e))
            except (mw.BoxFehler, ET.ParseError) as e:
                raise AnsageFehler(str(e))
        return self.index

    def hochladen(self, wav):
        index = self._index()
        sid = self._anmelden()
        try:
            art, daten = multipart([("TAMIndex", index), ("TAMAnnounceType", 0)], ("TAMAnnounceFile", "ansage.wav", wav))
            status, _k, inhalt = mw.abrufen(self.basis + "/cgi-bin/firmwarecfg", daten,
                                            {"Content-Type": art, "AUTHORIZATION": f"AVM-SID {sid}",
                                             "Accept": "application/json"}, 60)
        finally:
            self._abmelden(sid)
        fehler = upload_ergebnis(status, inhalt)
        if fehler:
            raise (ZugangFehler if "Recht" in fehler else AnsageFehler)(f"Ansage nicht gespeichert: {fehler}")


# ── Speicher fertiger Ansagen ──────────────────────────────────────
def speicher_pfad(teile):
    """Datei für genau diesen Text mit genau dieser Stimme, diesem Tempo und diesen Pausen."""
    kennung = json.dumps([teile, TTS_MODELL, TTS_STIMME, TEMPO, PAUSE_EINLEITUNG, PAUSE, PAUSE_SATZ, PAUSE_KOMMA],
                         ensure_ascii=False)
    return os.path.join(SPEICHER, hashlib.sha256(kennung.encode()).hexdigest()[:24] + ".wav")


def ansage_holen(teile, erzeugen=None):
    """(WAV, schon fertig?) – aus dem Speicher oder neu erzeugt und abgelegt."""
    pfad = speicher_pfad(teile)
    try:
        with open(pfad, "rb") as f:
            wav = f.read()
        os.utime(pfad)                          # zuletzt gebraucht: bleibt beim Aufräumen
        return wav, True
    except OSError:
        pass
    wav = (erzeugen or ansage_wav)(teile)
    os.makedirs(SPEICHER, exist_ok=True)
    with open(pfad + ".neu", "wb") as f:
        f.write(wav)
    os.replace(pfad + ".neu", pfad)
    aufraeumen()
    return wav, False


def aufraeumen(behalten=None):
    """Nur die zuletzt gebrauchten SPEICHER_MAX Ansagen behalten."""
    dateien = sorted((os.path.join(SPEICHER, n) for n in os.listdir(SPEICHER) if n.endswith(".wav")),
                     key=os.path.getmtime, reverse=True)
    for p in dateien[SPEICHER_MAX if behalten is None else behalten:]:
        os.remove(p)


# ── Dienst ─────────────────────────────────────────────────────────
def name_lesen(pfad):
    try:
        with open(pfad, encoding="utf-8") as f:
            name = f.read().strip()
    except OSError:
        return None
    return name if re.fullmatch(r"[a-z0-9_]+", name) else None


def laeuft_lesen():
    return name_lesen(LAEUFT)


def vorschau_lesen():
    """Kurznamen der nächsten Plätze im Plan (vom Wächter)."""
    try:
        with open(VORSCHAU, encoding="utf-8") as f:
            return [e["name"] for e in json.load(f) if re.fullmatch(r"[a-z0-9_]+", str(e.get("name", "")))]
    except (OSError, ValueError, TypeError, AttributeError):
        return []


def gemerkt_lesen():
    try:
        with open(GEMERKT, encoding="utf-8") as f:
            return json.load(f).get("text")
    except (OSError, ValueError, AttributeError):
        return None


def gemerkt_schreiben(teile):
    mw._schreiben(GEMERKT, {"text": teile, "zeit": datetime.datetime.now(matrix_zeitplan.ZONE).isoformat(timespec="seconds")})


class Dienst:
    def __init__(self, box=None):
        self.box = box or Box()
        self.name = None                        # zuletzt angesagte Animation
        self.letzter = 0.0
        self.war_an = None                      # Matrix beim letzten Blick nach Zeitplan an? None = noch nie
        self.eingeschaltet = None               # wann sie angegangen ist, solange laeuft noch vom Vortag ist

    def soll(self, jetzt=None):
        """Die Teile der Ansage, die jetzt gelten sollte; None = die bisherige bleibt."""
        jetzt = jetzt or datetime.datetime.now(matrix_zeitplan.ZONE)
        an = matrix_zeitplan.soll_an(jetzt)
        if not an:                              # aus: was vorher lief, zählt nicht mehr
            self.name, self.war_an, self.eingeschaltet = None, False, None
            return texte(None, beschreibungen(), jetzt, an=False)
        if self.war_an is False:
            self.eingeschaltet = jetzt
        self.war_an = True
        if self.eingeschaltet is not None:
            # Gerade eingeschaltet: laeuft nennt noch, was am Vorabend zuletzt auf der Matrix war. Warten,
            # bis der Wächter die erste Animation geladen hat (laeuft neu geschrieben). Hat die Matrix das
            # GIF schon, schreibt er nichts – dann gilt laeuft nach EINSCHALT_WARTEN s doch.
            try:
                neu = os.path.getmtime(LAEUFT) >= self.eingeschaltet.timestamp()
            except OSError:
                neu = False
            if neu or (jetzt - self.eingeschaltet).total_seconds() >= EINSCHALT_WARTEN:
                self.eingeschaltet = None
            else:
                return None
        name = laeuft_lesen()
        if name in NICHT_ANSAGEN:               # Rufnummer, Fragezeichen: Ansage bleibt
            if self.name is None:
                return None
            name = self.name
        self.name = name
        return texte(name, beschreibungen(), jetzt, an=True)

    def runde(self, jetzt=None):
        """Ansage hochladen, wenn sich etwas geändert hat; sonst eine kommende vorbereiten.
        → "hochgeladen", "vorbereitet" oder None."""
        jetzt = jetzt or datetime.datetime.now(matrix_zeitplan.ZONE)
        teile = self.soll(jetzt)
        if teile is None or teile == gemerkt_lesen():
            return "vorbereitet" if self.vorbereiten(jetzt) else None
        if time.monotonic() - self.letzter < ABSTAND:
            return None
        self.letzter = time.monotonic()
        t0 = time.monotonic()
        wav, fertig = ansage_holen(teile)
        t1 = time.monotonic()
        self.box.hochladen(wav)
        gemerkt_schreiben(teile)
        log.info("Ansage hochgeladen nach %.1f s (%s, Box %.1f s, Ansage %.0f s): %s", time.monotonic() - t0,
                 "war vorbereitet" if fertig else f"Sprachausgabe {t1 - t0:.0f} s", time.monotonic() - t1,
                 wav_sekunden(wav), " / ".join(teile)[:160])
        return "hochgeladen"

    def vorbereiten(self, jetzt):
        """Eine Ansage für das, was gleich kommt (Upload läuft) oder als Nächstes im Plan steht, erzeugen und
        ablegen; höchstens eine je Runde, damit ein Wechsel nie lange warten muss. True = etwas erzeugt."""
        beschr = beschreibungen()
        for name in [name_lesen(KOMMT)] + vorschau_lesen():
            if name in NICHT_ANSAGEN or not beschr.get(name):
                continue
            teile = texte(name, beschr, jetzt, an=True)
            if os.path.exists(speicher_pfad(teile)):
                continue
            t0 = time.monotonic()
            ansage_holen(teile)
            log.info("Ansage für %s vorbereitet (%.0f s)", name, time.monotonic() - t0)
            return True
        return False

    def lauf(self):
        log.info("Ansage-Dienst gestartet: Anrufbeantworter „%s“, Stimme %s, alle %g s, Vorrat in %s",
                 self.box.ab_name, TTS_MODELL.rsplit("/", 1)[-1], TAKT, SPEICHER)
        gemeldet = None
        while True:
            pause = TAKT
            try:
                self.runde()
                gemeldet = None
            except (AnsageFehler, mw.DienstFehler, OSError, ET.ParseError, ValueError) as e:
                if isinstance(e, ZugangFehler):
                    pause = PAUSE_ZUGANG
                if str(e) != gemeldet:
                    log.warning("%s", e)
                    gemeldet = str(e)
                pause = max(pause, 60)
            time.sleep(pause)


def pruefen():
    ok = True
    try:
        print(f"Sprachausgabe: {wav_sekunden(sprechen('Probe.')):.1f} s, {TTS_MODELL}")
    except AnsageFehler as e:
        ok = print("Sprachausgabe:", e)
    try:
        box = Box()
        print(f"Anrufbeantworter „{box.ab_name}“: Nummer {box._index()}")
        box._abmelden(box._anmelden())
        print(f"Anmeldung „{box.benutzer}“ mit Recht „FRITZ!Box Einstellungen“: in Ordnung")
    except (AnsageFehler, OSError, ET.ParseError) as e:
        ok = print("FRITZ!Box:", e)
    print("Läuft gerade:", laeuft_lesen() or "unbekannt")
    return 0 if ok else 1


def main(a):
    matrix_zeitplan.log_einrichten()
    befehl = a[0] if a else ""
    jetzt = datetime.datetime.now(matrix_zeitplan.ZONE)
    if not a:
        Dienst().lauf()
    elif befehl == "pruefen":
        return pruefen()
    elif befehl == "text" and len(a) <= 2:
        print("\n".join(texte(a[1] if len(a) == 2 else laeuft_lesen(), beschreibungen(), jetzt, an=len(a) == 2 or None)))
    elif befehl == "datei" and len(a) == 3:
        wav = ansage_wav(texte(a[1], beschreibungen(), jetzt, an=True))
        with open(a[2], "wb") as f:
            f.write(wav)
        print(f"{a[2]}: {wav_sekunden(wav):.1f} s")
    elif befehl == "jetzt" and len(a) <= 2:
        teile = texte(a[1], beschreibungen(), jetzt, an=True) if len(a) == 2 else Dienst().soll(jetzt)
        if not teile:
            print("gerade läuft die Rufnummer oder ein Fragezeichen – später noch einmal")
            return 1
        Box().hochladen(ansage_holen(teile)[0])
        gemerkt_schreiben(teile)
        print("hochgeladen:", " / ".join(teile))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
