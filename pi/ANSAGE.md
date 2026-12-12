# Ansage am Anrufbeantworter

Wer die Wunschnummer anruft, hört zuerst, was die Matrix gerade zeigt, und dann, wie man sich etwas wünscht:

> Die Anzeige zeigt jetzt: *Beschreibung aus `gifs/README.md`* – Formulier deinen Wunsch an eine Animation,
> wie „Adventskranz“ oder „spielende Kinder im Schnee“.

```
Matrix-Wächter → /var/lib/matrix-waechter/laeuft → matrix_ansage.py (alle 10 s) → Sprachausgabe → FRITZ!Box
```

- Der Wächter schreibt den Kurznamen der Animation, die wirklich auf der Matrix ist (nach dem Upload).
- Ändert er sich, spricht die Sprachausgabe die Ansage Stück für Stück und setzt Pausen dazwischen: 0,4 s
  nach „Die Anzeige zeigt jetzt:“, 0,5 s vor dem Schluss, 0,35 s nach einem Satz, 0,2 s nach Komma oder Gedankenstrich (Piper selbst macht dort
  kaum Pausen). Tempo 0,88 (Piper spricht mit 1,0 zu schnell). Alles einstellbar: `ANSAGE_TEMPO`,
  `ANSAGE_PAUSE_EINLEITUNG`, `ANSAGE_PAUSE`, `ANSAGE_PAUSE_SATZ`, `ANSAGE_PAUSE_KOMMA`, Stimme `ANSAGE_MODELL`/`ANSAGE_STIMME`.
- Die Seite mit der Rufnummer und die Fragezeichen ändern die Ansage nicht.
- Ist die Matrix nach Zeitplan aus: „Die Anzeige ist gerade aus. Sie geht heute um 16 Uhr 4 wieder an.“
  Nach dem Saisonende: „Die Anzeige ist für diese Saison ausgeschaltet.“
- Höchstens alle 30 s ein Upload; eine Ansage über 55 s wird einmal schneller gesprochen (die Box nimmt 60 s).
  Die längste Beschreibung (`rentier_schmiede`) ergibt 42 s.

## Sprachausgabe

Derselbe Container wie die Spracherkennung: [speaches](https://github.com/speaches-ai/speaches)
(`ghcr.io/speaches-ai/speaches:0.8.3-cpu`, faster-whisper und Piper, OpenAI-artige Schnittstelle).
Er ersetzt seit 12.12.2026 `hwdsl2/whisper-server`; Schlüssel, Adresse und Port 9000 sind gleich geblieben,
neu ist nur `WHISPER_MODELL=deepdml/faster-whisper-large-v3-turbo-ct2` (dasselbe Modell wie vorher).
Stimme: `speaches-ai/piper-de_DE-thorsten-high`. Modelle laden: `POST /v1/models/<name>`.

## FRITZ!Box

Eine Schnittstelle für Ansagen gibt es nicht (TR-064 kennt nur Nachrichten). Die Ansage geht deshalb wie in
der Weboberfläche: Anmelden über `login_sid.lua` (PBKDF2), dann `POST /cgi-bin/firmwarecfg` mit dem Kopf
`AUTHORIZATION: AVM-SID …` und den Feldern `TAMIndex`, `TAMAnnounceType=0` (Ansage beim Aufnehmen) und
`TAMAnnounceFile` (WAV). Gemessen an FRITZ!OS 8.51 (FRITZ!Box 5690).

Dafür braucht der Benutzer das Recht **„FRITZ!Box Einstellungen“**. Ohne das Recht antwortet die Box nur mit
einem leeren „200“ und verwirft die Datei (genauso wie bei einer ungültigen Sitzung). Der Dienst nimmt den
Benutzer des Wunsch-Dienstes (seit 12.12.2026 mit diesem Recht); ein eigener Zugang in `/etc/matrix-ansage.env`
(`ANSAGE_BENUTZER`, `ANSAGE_PASSWORT`, liest nur `matrix-ansage.service`) geht vor.

Die gespeicherte Ansage ist im internen Speicher sichtbar (FTP/SMB): `FRITZ/voicebox/uvp.<AB-Nummer>.000` im
Format G.722 (HD-Telefonie, 16 kHz, 64 kbit/s = 8 KB je Sekunde, ohne Kopf; dekodieren z. B. mit
`ffmpeg -f g722 -i uvp.1.000 x.wav`). Hochgeladen wird trotzdem über die Weboberfläche,
weil die Box dort die WAV selbst umwandelt; an Größe und Zeitstempel der Datei sieht man, ob es geklappt hat.

## Einrichten

1. FRITZ!Box: dem Benutzer des Wunsch-Dienstes das Recht „FRITZ!Box Einstellungen“ geben (oder eigenen
   Benutzer anlegen und `werkzeug/ansage_einspielen.sh zugang`).
2. `werkzeug/ansage_einspielen.sh`.

Mitlesen: `journalctl -u matrix-ansage -f`. Von Hand: `matrix_ansage.py text [NAME]`,
`matrix_ansage.py datei NAME x.wav`, `matrix_ansage.py jetzt [NAME]`. Aus: `werkzeug/ansage_einspielen.sh zurueck`.
Tests: `python3 -m unittest pi/test_ansage.py`.
