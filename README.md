# led-matrix – Surplife-LED-Matrix 64×16 ohne App

🇬🇧 [English version](README.en.md)

Eine Alternative zur **Surplife-App**: Ein Raspberry Pi lädt eigene Animationen per Bluetooth
in eine Surplife-LED-Matrix (64×16 Pixel, Gerätename `IOTBT…`), wechselt sie nach Plan, schaltet
die Anzeige nach Zeitplan ein und aus und passt die Helligkeit dem Tageslicht an. Dazu gehören
rund 260 selbst gezeichnete Weihnachts-, Winter- und Silvester-Animationen.

**Verwandte Projekte**, ohne die das hier nicht entstanden wäre:

- [ge0rg/surplife-curtain](https://codeberg.org/ge0rg/surplife-curtain) – Protokoll des
  Surplife-LED-Vorhangs; diese Matrix spricht dasselbe Protokoll.
- [lambdafu/surplife](https://github.com/lambdafu/surplife) – die Bildkompression „a2pl“
  (`pi/a2pl.py` stammt von dort, MIT-Lizenz).
- [dsalaj/surplife-matrix-ble](https://github.com/dsalaj/surplife-matrix-ble) – Steuerung der
  90×12-Panels; deren Upload-Befehle versteht die 64×16-Matrix allerdings nicht.

![Beispiel](vorschau/winter/kamin_64x16_vorschau.gif)

---

## Inhalt

1. [Was es kann](#was-es-kann)
2. [Hardware](#hardware)
3. [Schnellstart](#schnellstart)
4. [Wie es arbeitet](#wie-es-arbeitet)
5. [Parameter anpassen](#parameter-anpassen)
6. [Wechselplan](#wechselplan)
7. [Animationen](#animationen)
8. [Eigene Animationen](#eigene-animationen)
9. [Nächste Saison vorbereiten](#nächste-saison-vorbereiten)
10. [Protokoll der Matrix](#protokoll-der-matrix)
11. [Grenzen und Stolperfallen](#grenzen-und-stolperfallen)
12. [Fehlersuche](#fehlersuche)
13. [Programme im Überblick](#programme-im-überblick)
14. [Tests](#tests)
15. [Lizenz](#lizenz)

---

## Was es kann

- **Upload ohne App** – GIF (64×16) → Matrix. Die Matrix speichert die Animation und spielt sie
  selbst ab, auch nach einem Stromausfall.
- **Wächter-Dienst** (`matrix-waechter`) – sucht die Matrix alle 30 s, lädt nur hoch, wenn sich
  etwas geändert hat (Animation, Tempo, Helligkeit), wiederholt bei Fehlern mit wachsender Pause.
- **Wechsel nach Plan** – Animationen in Phasen (vor dem Advent, Adventswochen, Weihnachten,
  Silvester), Wechsel alle 10 Minuten (`MATRIX_WECHSEL_MINUTEN`); ein Planer verteilt sie nur auf Zeiten, in denen die Matrix
  an ist. Die Animationen laufen als kleine Geschichten nacheinander (z. B. „Weihnachtsmarkt“,
  „Tiere im Winterwald“, „Silvesternacht“; `GESCHICHTEN` in `pi/plan_erzeugen.py`). Ein Phasenbeginn kann sekundengenau sein (Neujahrsgruß kurz vor 0 Uhr).
- **Zeitplan** – morgens und ab einer halben Stunde vor Sonnenuntergang (für den eigenen Ort
  berechnet), Zusatzfenster (Silvester bis 1 Uhr) und ein Saisonende. Geschaltet wird über eine
  **Schaltsteckdose (optional)** oder, ohne Steckdose, **per Bluetooth** (Anzeige an/aus).
- **Helligkeit nach Tageslicht** – hell zwischen Sonnenaufgang und kurz nach Sonnenuntergang,
  sonst gedimmt.
- **Adventskalender** – wird jede Nacht neu erzeugt („NOCH 31 TAGE BIS WEIHNACHTEN“).
- **Jahreszahlen und Termine automatisch** – Adventssonntage, Silvester, Neujahrsgruß mit der
  richtigen Jahreszahl.
- **Vorrat** – Animationen werden im Voraus komprimiert; ein Upload ist dann nur Verbinden +
  Übertragen (je nach Größe 15–40 s).
- **Demo-Modus** – viele Animationen nacheinander über eine Verbindung.

## Hardware

| Teil | Hinweis |
|---|---|
| Surplife-LED-Matrix 64×16 | Bluetooth-Name `IOTBT…`, Steuerkästchen mit Taster |
| Raspberry Pi | getestet: Pi 4 mit Raspberry Pi OS (Debian 12), BlueZ, Python 3.11 |
| Schaltsteckdose (**optional**) | per HTTP schaltbar: `GET http://<ip>/ein` und `/aus`; die Startseite enthält eine Zeile `PIN Status : … ein|aus` |

**Bluetooth-Empfang** – beim Pi 4 teilen sich WLAN und Bluetooth Chip und Antenne:

- WLAN auf **5 GHz** stellen (auf 2,4 GHz scheiterte der Verbindungsaufbau dutzendfach):
  `nmcli con modify <verbindung> 802-11-wireless.band a`
- Die Antenne liegt an der Platinenkante beim USB-C-Anschluss – diese Kante zur Matrix bzw. zu
  ihrem Steuerkästchen drehen (brachte im Test 6 dB). Nicht hinter Metall stellen.
- Signal besser als etwa −90 dBm anstreben; −85 dBm und besser ist entspannt.

## Schnellstart

1. Raspberry Pi OS installieren, SSH einschalten, WLAN möglichst auf 5 GHz.
2. Repository auf den Pi kopieren und einrichten:
   ```bash
   git clone https://github.com/<konto>/led-matrix.git
   cd led-matrix/pi && sudo ./installieren.sh
   ```
   Das Skript aktualisiert die Pakete, legt `/opt/matrix` mit Python-Umgebung (bleak, Pillow)
   an, installiert Programme, Animationen und systemd-Dienste, erzeugt den Adventskalender und
   sucht nach der Matrix. Bericht: `/opt/matrix/einrichtung.log`.
3. **Surplife-App schließen** – die Matrix nimmt nur eine Verbindung an.
4. Einstellungen anpassen: `sudo nano /etc/default/matrix-waechter` (mindestens den Ort, siehe
   [Parameter anpassen](#parameter-anpassen); Steckdose nur, wenn vorhanden).
5. Test-Upload:
   ```bash
   cd /opt/matrix && .venv/bin/python matrix_upload.py gifs/schneemann_64x16.gif
   ```
6. Dienste einschalten:
   ```bash
   sudo systemctl enable --now matrix-waechter
   sudo systemctl enable --now matrix-zeitplan.timer   # nur mit Schaltsteckdose nötig
   ```
   Mitlesen: `journalctl -u matrix-waechter -f`

## Wie es arbeitet

```
            alle 30 s                    bei Änderung
 Wächter ──────────────► Matrix suchen ──────────────► verbinden → hochladen → merken
    │                         │
    │  Plan: welches GIF?     │  ohne Steckdose: Anzeige an/aus nach Zeitplan (Bluetooth)
    │  Helligkeit: Tag/Nacht  │
    ▼                         ▼
 /etc/default/matrix-waechter      /var/lib/matrix-waechter/stand (was ist drin)

 Zeitplan-Timer (jede Minute, nur mit Steckdose): Soll-Zustand → Steckdose ein/aus
 Adventskalender-Timer (00:05): Kalender für heute erzeugen und komprimieren
```

- Der **Stand** (`/var/lib/matrix-waechter/stand`) enthält Name der Matrix, Prüfsumme des GIFs,
  Tempo und Helligkeit. Weicht der Soll-Stand ab, wird hochgeladen – sonst nicht. So wird der
  Speicher der Matrix nur bei echten Änderungen beschrieben.
- **Neustart über die Steckdose** (falls vorhanden): nach drei gescheiterten Uploads in Folge
  schaltet der Wächter die Matrix 10 s stromlos, höchstens einmal je 15 Minuten.
- **Phasenbeginn** mit Sekunden: Der Wächter wacht rechtzeitig auf, sucht die Matrix und wartet
  bis zur Sekunde, dann lädt er hoch.

## Parameter anpassen

Fast alles steht in `/etc/default/matrix-waechter` (Vorlage: `pi/matrix-waechter.default`).
Nach Änderungen gilt:

- **Zeitplan-Werte** (`MATRIX_ZEITPLAN_…`, Ort, Ende): der Zeitplan-Timer liest sie jede Minute
  neu; den Wächter trotzdem neu starten, damit auch die Bluetooth-Schaltung sie übernimmt.
- **Alles andere**: `sudo systemctl restart matrix-waechter`.

| Was | Variable(n) | Beispiel / Bedeutung |
|---|---|---|
| Name der Matrix | `MATRIX_NAME` | `IOTBT1A2`; leer = erste gefundene Matrix |
| **Betriebszeit morgens** | `MATRIX_ZEITPLAN_MORGEN` | `06:30-08:30`; leer = morgens aus |
| **Betriebszeit abends** | `MATRIX_ZEITPLAN_ABEND_VOR`, `MATRIX_ZEITPLAN_ABEND_BIS` | `30` (Minuten vor Sonnenuntergang) bis `21:30`; `ABEND_BIS` leer = abends aus |
| Sondertage | `MATRIX_ZEITPLAN_EXTRA` | `2026-12-31T21:30/2027-01-01T01:00` – zusätzlich an; mehrere mit Leerzeichen trennen |
| Saisonende | `MATRIX_ENDE` | `2027-01-01 01:00` – danach bleibt die Anzeige aus, der Wächter ruht |
| **Ort** | `MATRIX_BREITE`, `MATRIX_LAENGE`, `MATRIX_ZEITZONE` | Breite/Länge in Grad, z. B. `47.995` / `7.849`, `Europe/Berlin` |
| Helligkeit nach Tageslicht | `MATRIX_HELL_TAG`, `MATRIX_HELL_NACHT`, `MATRIX_HELL_NACH_UNTERGANG` | `100` / `67` / `30` (Minuten nach Sonnenuntergang wird gedimmt) |
| feste Helligkeit | `MATRIX_HELL` | `67` – gilt, wenn `MATRIX_HELL_TAG` leer ist |
| Tempo | `MATRIX_TEMPO` | `75` (1–75, Wert der App) |
| Schaltsteckdose (optional) | `MATRIX_STECKDOSE` | `http://192.0.2.10`; leer = keine (dann Bluetooth-Schaltung) |
| Neustart über Steckdose | `MATRIX_NEUSTART_NACH`, `MATRIX_AUS_SEKUNDEN`, `MATRIX_NEUSTART_ABSTAND` | `3` Fehlschläge, `10` s aus, höchstens alle `900` s |
| Größengrenze | `MATRIX_MAX_BYTES` | `78000` – größere Animationen werden nicht hochgeladen (siehe [Grenzen](#grenzen-und-stolperfallen)) |
| Pipelining | `MATRIX_FENSTER` | `3` – so viele Bilder gehen raus, bevor die Quittung des ersten da ist (1–4; 1 = einzeln). Sofort zurück ohne Neustart: `echo 1 > /var/lib/matrix-waechter/fenster` |
| Suche | `MATRIX_SCAN_ABSTAND`, `MATRIX_PAUSE_MAX` | `30` s zwischen Suchen, bei Fehlern bis `600` s |
| Seite zwischendurch | `MATRIX_HINWEIS`, `MATRIX_HINWEIS_ALLE`, `MATRIX_HINWEIS_DAUER` | leer = aus; sonst Name eines GIFs, das alle `30` min `120` s lang läuft (z. B. Lauftext mit der Rufnummer für [Wünsche](pi/WUNSCH.md)) |
| Takt des Wechsels | `MATRIX_WECHSEL_MINUTEN` | `15` – alle so viele Minuten eine andere Animation (5, 6, 10, 15 oder 30); nach einer Änderung den Plan neu erzeugen, siehe [Wechselplan](#wechselplan) |
| Wechselplan | `MATRIX_GIF_WECHSEL`, `MATRIX_GIFS…` | vom Planer erzeugt, siehe [Wechselplan](#wechselplan) |

**Zeitplan prüfen** (zeigt Sonnenzeiten, Ein-Zeiten und Helligkeit der nächsten Tage):

```bash
set -a; . /etc/default/matrix-waechter; set +a
python3 /opt/matrix/matrix_zeitplan.py plan 7
```

**Beispiele**

- Abends länger an, bis 22:30: `MATRIX_ZEITPLAN_ABEND_BIS=22:30`
- Morgens gar nicht: `MATRIX_ZEITPLAN_MORGEN=`
- Immer mit voller Helligkeit: `MATRIX_HELL_TAG=` und `MATRIX_HELL=100`
- Silvester bis 2 Uhr: `MATRIX_ZEITPLAN_EXTRA="2026-12-31T21:30/2027-01-01T02:00"` und
  `MATRIX_ENDE="2027-01-01 02:00"`

Ändert man die Betriebszeiten deutlich, auch den [Wechselplan](#wechselplan) neu erzeugen – er
legt Animationen nur auf Zeiten, in denen die Matrix an ist.

### Ohne Schaltsteckdose

Die Steckdose ist **optional**. Ohne sie (`MATRIX_STECKDOSE=` leer):

- Hochladen, Wechsel nach Plan und Helligkeit funktionieren genauso.
- Der Wächter schaltet die **Anzeige per Bluetooth** nach demselben Zeitplan ein und aus
  (`71 23` / `71 24`). Die Animation bleibt gespeichert, nur die LEDs gehen aus. Weil schon das
  Verbinden die Anzeige einschaltet, schaltet er sie nach einem Upload außerhalb der
  Betriebszeit gleich wieder aus. Von Hand: `matrix_anzeige.py an|aus` (Wächter vorher anhalten).
- Es fehlt nur der Strom-Neustart bei hängender Matrix.
- `matrix-zeitplan.timer` braucht man nicht (er tut ohne Steckdose nichts).

## Wechselplan

Welche Animation wann läuft, erzeugt `pi/plan_erzeugen.py`:

- ein Platz je `MATRIX_WECHSEL_MINUTEN` Minuten (Standard 10), Phasen mit eigenem Beginn:
  1. eine Woche vor dem 1. Advent – allgemeine Winter-Animationen,
  2. bis 5. vier Adventswochen – jeweils mit dem passenden Adventskranz (Sonntag früh und
     Sonntagabend zu jeder vollen Stunde, Mittwoch und Freitag 18 Uhr), Adventskalender täglich
     17 Uhr, Nikolaus am 6.12.,
  6. ab 25.12. – Animationen mit Weihnachtsgrüßen,
  7. ab 27.12. – Silvester- und Winter-Animationen im Wechsel,
  8. am 31.12. – nur Silvester (um 23 Uhr Feuerwerk, 23:30 Countdown),
  9. am 31.12. um 23:59:18 – Neujahrsgruß, sekundengenau, damit er um Mitternacht läuft;
- Animationen nur auf Plätze, in denen die Matrix an ist; nie zweimal hintereinander;
- Adventssonntage, Silvester, Saisonende und Zusatzfenster werden aus dem Jahr berechnet.

```bash
python3 pi/plan_erzeugen.py            # schreibt den Plan in pi/matrix-waechter.default
python3 pi/plan_erzeugen.py --zeigen   # zeigt, was wann läuft
```

Danach in `/etc/default/matrix-waechter` die Zeilen `MATRIX_WECHSEL_MINUTEN`, `MATRIX_GIF_WECHSEL`, `MATRIX_GIFS…`,
`MATRIX_ZEITPLAN_EXTRA` und `MATRIX_ENDE` durch die neuen ersetzen und den Wächter neu starten
(`werkzeug/einspielen.sh` erledigt das und lässt bei geändertem Takt auch die Tagesregie das Programm
für heute neu zusammenstellen).
Listen und feste Plätze stehen am Anfang von `plan_erzeugen.py` (`ALLGEMEIN`,
`ADVENT_EXTRA`, `WEIHNACHTEN`, `SILVESTER`, `fest()`).

**Takt ändern:** `MATRIX_WECHSEL_MINUTEN` in `pi/matrix-waechter.default` (oder in der eigenen
Einstellungsdatei, die geht vor) setzen und den Plan neu erzeugen. Erlaubt sind Teiler von 30
(5, 6, 10, 15, 30), damit volle und halbe Stunden immer Plätze sind: Kranz, Kalender, Nikolaus,
Bescherung und Feuerwerk liegen auf festen Uhrzeiten und dauern je einen Platz, der Countdown
füllt alle Plätze ab 23:30, die Seite zwischendurch endet zur vollen und halben Stunde. Mit dem
Takt ändern sich die Zahl der Plätze, die Verteilung auf Silvester und die Vorgaben der
Tagesregie (wie oft je Welt). Ein Programm der Tagesregie aus dem alten Takt übergeht der
Wächter, und passt `MATRIX_WECHSEL_MINUTEN` nicht zum Plan, meldet er das beim Start.

## Animationen

Alle 64×16, je 255 Bilder, komprimiert höchstens 76 KB; 8-fach vergrößerte Vorschau in
`vorschau/` (ein Klick auf den Namen zeigt sie). Kurzübersicht aller GIFs: [`gifs/README.md`](gifs/README.md).

| Animation | Gruppe | Inhalt | KB |
|---|---|---|---|
| [`kamin`](vorschau/winter/kamin_64x16_vorschau.gif) | Winter | Kaminfeuer, Strümpfe, Fenster mit Schnee, Tannenbaum | 71.7 |
| [`schlittenflug`](vorschau/advent/schlittenflug_64x16_vorschau.gif) | Winter | Weihnachtsmann mit Rentieren über dem Dorf, Geschenke fallen in die Kamine | 73.5 |
| [`polarlicht`](vorschau/winter/polarlicht_64x16_vorschau.gif) | Winter | Nordlicht über Bergen und Hütte | 72.6 |
| [`lebkuchen`](vorschau/advent/lebkuchen_64x16_vorschau.gif) | Winter | Lebkuchenhaus, Eiszapfen, Lebkuchenmann, Zuckerstangen | 74.0 |
| [`zug`](vorschau/advent/zug_64x16_vorschau.gif) | Winter | Weihnachtszug mit Dampflok, Baum, Geschenken und Schneemann, „TUUT“ | 73.7 |
| [`glocken`](vorschau/advent/glocken_64x16_vorschau.gif) | Winter | schwingende Glocken, Noten, „KLING“ und „KLANG“ im Takt | 74.2 |
| [`pinguine`](vorschau/winter/pinguine_64x16_vorschau.gif) | Winter | Pinguine mit Mützen, Bauchrutscher, Schneeball | 73.5 |
| [`rentier`](vorschau/advent/rentier_64x16_vorschau.gif) | Winter | Rentier mit leuchtender Nase | 73.7 |
| [`schneeflocken`](vorschau/winter/schneeflocken_64x16_vorschau.gif) | Winter | wachsende, drehende Eiskristalle | 73.6 |
| [`eislaufen`](vorschau/winter/eislaufen_64x16_vorschau.gif) | Winter | Eisläufer auf dem See, Laternen, Lichterkette | 73.5 |
| [`weihnachtsmarkt`](vorschau/advent/weihnachtsmarkt_64x16_vorschau.gif) | Winter | Buden, Karussell, Glühweinkessel, Leute | 73.1 |
| [`lichterhaus`](vorschau/winter/lichterhaus_64x16_vorschau.gif) | Winter | Haus wird Licht für Licht geschmückt, Leucht-Rentier | 72.5 |
| [`baum_schmuecken`](vorschau/advent/baum_schmuecken_64x16_vorschau.gif) | Winter | Lichterkette, Kugeln, Lametta, Stern, Geschenke | 73.3 |
| [`schneeballschlacht`](vorschau/winter/schneeballschlacht_64x16_vorschau.gif) | Winter | Schneeballschlacht, Schneeengel | 67.4 |
| [`rodeln`](vorschau/winter/rodeln_64x16_vorschau.gif) | Winter | Kinder rodeln und stapfen wieder hinauf | 73.1 |
| [`futterhaus`](vorschau/winter/futterhaus_64x16_vorschau.gif) | Winter | Meise, Rotkehlchen, Gimpel, Kohlmeise am Vogelhaus | 73.2 |
| [`winterwald`](vorschau/winter/winterwald_64x16_vorschau.gif) | Winter | Reh und Fuchs im Winterwald | 72.9 |
| [`bratapfel`](vorschau/advent/bratapfel_64x16_vorschau.gif) | Winter | Bratapfel im Ofen, Kakao mit Sahne und Marshmallows | 73.2 |
| [`stadt_schnee`](vorschau/winter/stadt_schnee_64x16_vorschau.gif) | Winter | Stadt wird weiß, Fenster gehen an, Kirche, Baum | 73.5 |
| [`skifahrer`](vorschau/winter/skifahrer_64x16_vorschau.gif) | Winter | Skifahrer im Slalom, Sessellift fährt hinauf | 70.1 |
| [`schneepflug`](vorschau/winter/schneepflug_64x16_vorschau.gif) | Winter | Schneepflug räumt nachts die Straße | 73.4 |
| [`schneekugel`](vorschau/winter/schneekugel_64x16_vorschau.gif) | Winter | Schneekugel wird geschüttelt | 72.7 |
| [`hundeschlitten`](vorschau/winter/hundeschlitten_64x16_vorschau.gif) | Winter | Huskygespann zieht den Schlitten durch den Schnee | 73.6 |
| [`eisbaer`](vorschau/winter/eisbaer_64x16_vorschau.gif) | Winter | Eisbärin mit Jungem auf der Eisscholle | 65.4 |
| [`iglu`](vorschau/winter/iglu_64x16_vorschau.gif) | Winter | Iglu wird gebaut, drinnen geht das Licht an | 54.9 |
| [`eule`](vorschau/winter/eule_64x16_vorschau.gif) | Winter | Schneeeule gleitet durch die Winternacht | 73.7 |
| [`schneemann_bauen`](vorschau/winter/schneemann_bauen_64x16_vorschau.gif) | Winter | Kinder bauen einen Schneemann | 73.1 |
| [`kuckucksuhr`](vorschau/heimat/kuckucksuhr_64x16_vorschau.gif) | Winter | Schwarzwälder Kuckucksuhr | 70.8 |
| [`schwibbogen`](vorschau/heimat/schwibbogen_64x16_vorschau.gif) | Winter | Schwibbogen im Fenster, die Lichter gehen an | 72.5 |
| [`nussknacker`](vorschau/heimat/nussknacker_64x16_vorschau.gif) | Winter | Nussknacker knackt Nüsse | 71.7 |
| [`schwarzwald`](vorschau/heimat/schwarzwald_64x16_vorschau.gif) | Winter | Winter im Schwarzwald (mit Schriftzug) | 73.5 |
| [`katze_baum`](vorschau/heimat/katze_baum_64x16_vorschau.gif) | Winter | Katze spielt mit dem Christbaum | 71.1 |
| [`pyramide`](vorschau/heimat/pyramide_64x16_vorschau.gif) | Winter | Weihnachtspyramide dreht sich im Kerzenschein | 71.5 |
| [`raeuchermann`](vorschau/heimat/raeuchermann_64x16_vorschau.gif) | Winter | Räuchermännchen pafft Rauchkringel | 73.8 |
| [`gluecksschwein`](vorschau/silvester/gluecksschwein_64x16_vorschau.gif) | Silvester | Glücksschwein tanzt im Konfetti | 70.6 |
| [`rakete`](vorschau/silvester/rakete_64x16_vorschau.gif) | Silvester | Raketen starten aus der Flasche | 53.9 |
| [`kirchturm`](vorschau/silvester/kirchturm_64x16_vorschau.gif) | Silvester | Kirchturmuhr schlägt Mitternacht | 72.3 |
| [`wunderkerzen`](vorschau/silvester/wunderkerzen_64x16_vorschau.gif) | Silvester | Wunderkerzen zeichnen in die Nacht | 57.4 |
| [`kirschtorte`](vorschau/winter/kirschtorte_64x16_vorschau.gif) | Winter | Schwarzwälder Kirschtorte | 54.4 |
| [`hermelin`](vorschau/winter/hermelin_64x16_vorschau.gif) | Winter | Das Hermelin und der Fuchs | 58.0 |
| [`muehle`](vorschau/winter/muehle_64x16_vorschau.gif) | Winter | Schwarzwaldmühle im Winter | 73.9 |
| [`holzfaeller`](vorschau/winter/holzfaeller_64x16_vorschau.gif) | Winter | Holzfäller und Flößer im Schwarzwald | 73.9 |
| [`pistenraupe`](vorschau/winter/pistenraupe_64x16_vorschau.gif) | Winter | Pistenraupe präpariert nachts den Hang | 69.7 |
| [`wasserfall`](vorschau/winter/wasserfall_64x16_vorschau.gif) | Winter | Wasserfall im Winter | 73.6 |
| [`eishockey`](vorschau/winter/eishockey_64x16_vorschau.gif) | Winter | Eishockey auf dem Dorfteich | 72.7 |
| [`kerze`](vorschau/advent/kerze_64x16_vorschau.gif) | Winter | Kerzenlicht | 71.5 |
| [`bescherung`](vorschau/weihnachten/bescherung_64x16_vorschau.gif) | Weihnachten | Bescherung | 71.9 |
| [`festessen`](vorschau/weihnachten/festessen_64x16_vorschau.gif) | Weihnachten | Weihnachtliches Festessen | 71.7 |
| [`christmette`](vorschau/weihnachten/christmette_64x16_vorschau.gif) | Weihnachten | Zur Christmette | 72.6 |
| [`wachsgiessen`](vorschau/silvester/wachsgiessen_64x16_vorschau.gif) | Silvester | Wachsgießen an Silvester | 53.9 |
| [`spaziergang`](vorschau/silvester/spaziergang_64x16_vorschau.gif) | Silvester | Winterspaziergang zwischen den Jahren | 72.8 |
| [`raclette`](vorschau/silvester/raclette_64x16_vorschau.gif) | Silvester | Raclette-Abend | 73.3 |
| [`weihnachtsmann_rentier`](vorschau/advent/weihnachtsmann_rentier_64x16_vorschau.gif) | Winter | Weihnachtsmann und Rentier: die geklaute Mütze | 55.3 |
| [`auspacken`](vorschau/advent/auspacken_64x16_vorschau.gif) | Geschenke | Geschenk auspacken: Teddy, Spielzeugzug, Stern | 47.7 |
| [`werkstatt`](vorschau/advent/werkstatt_64x16_vorschau.gif) | Geschenke | Wichtel am Fließband, Stempel | 71.5 |
| [`geschenkeberg`](vorschau/advent/geschenkeberg_64x16_vorschau.gif) | Geschenke | Pakete stapeln sich unter dem Baum | 70.1 |
| [`wunschzettel`](vorschau/advent/wunschzettel_64x16_vorschau.gif) | Geschenke | Briefe fliegen zum Nordpol-Briefkasten | 70.5 |
| [`plaetzchen`](vorschau/advent/plaetzchen_64x16_vorschau.gif) | Geschenke | Plätzchen ausrollen, ausstechen, backen, verzieren | 68.9 |
| [`advent1`](vorschau/advent/advent1_64x16_vorschau.gif) | Advent | Adventskranz 1. Advent: Kerzen fallen ein, eine wird angezündet | 63.2 |
| [`advent2`](vorschau/advent/advent2_64x16_vorschau.gif) | Advent | Adventskranz 2. Advent (zwei Kerzen) | 67.7 |
| [`advent3`](vorschau/advent/advent3_64x16_vorschau.gif) | Advent | Adventskranz 3. Advent (drei Kerzen) | 69.3 |
| [`advent4`](vorschau/advent/advent4_64x16_vorschau.gif) | Advent | Adventskranz 4. Advent (vier Kerzen) | 65.9 |
| [`adventskalender`](vorschau/advent/adventskalender_64x16_vorschau.gif) | Advent | Türchen mit Tagen bis Heiligabend, Motiv, Laufschrift – täglich neu | 65.5 |
| [`nikolaus`](vorschau/advent/nikolaus_64x16_vorschau.gif) | Advent | Nikolaus winkt und füllt die Stiefel (6.12.) | 73.1 |
| [`krippe`](vorschau/weihnachten/krippe_64x16_vorschau.gif) | Weihnachten | Stern von Bethlehem, Stall, drei Könige | 73.4 |
| [`hirten`](vorschau/weihnachten/hirten_64x16_vorschau.gif) | Weihnachten | Hirten, Engel im Licht, Stern | 72.1 |
| [`stille_nacht`](vorschau/weihnachten/stille_nacht_64x16_vorschau.gif) | Weihnachten | Kind in der Krippe, Kerzen, „STILLE“ / „NACHT“ | 71.8 |
| [`weihnacht_bunt`](vorschau/weihnachten/weihnacht_bunt_64x16_vorschau.gif) | Weihnachten | Tannen, „FROHE WEIHNACHTEN“, Geschenke, Lichterkette (ab 25.12.) | 66.1 |
| [`hohoho`](vorschau/weihnachten/hohoho_64x16_vorschau.gif) | Weihnachten | HO HO HO, Zuckerstangen-Rahmen, „FROHE WEIHNACHTEN“ (ab 25.12.) | 69.7 |
| [`schneemann`](vorschau/weihnachten/schneemann_64x16_vorschau.gif) | Weihnachten | Schneemann wird gebaut, Rotkehlchen, „FROHES FEST“ (ab 25.12.) | 72.8 |
| [`feuerwerk`](vorschau/silvester/feuerwerk_64x16_vorschau.gif) | Silvester | Feuerwerk über der Stadt, Jahreszahl aus Funken | 69.5 |
| [`countdown`](vorschau/silvester/countdown_64x16_vorschau.gif) | Silvester | 10 … 0, „PROSIT NEUJAHR“ | 44.0 |
| [`sekt`](vorschau/silvester/sekt_64x16_vorschau.gif) | Silvester | Korken knallt, Gläser stoßen an, „PROST“ | 44.0 |
| [`gluecksbringer`](vorschau/silvester/gluecksbringer_64x16_vorschau.gif) | Silvester | Kleeblatt, Hufeisen, Glücksschwein, Schornsteinfeger, „VIEL GLÜCK“ | 71.9 |
| [`jahreswechsel`](vorschau/silvester/jahreswechsel_64x16_vorschau.gif) | Silvester | alte Jahreszahl rollt auf die neue | 68.2 |
| [`neujahr_2027`](vorschau/silvester/neujahr_2027_64x16_vorschau.gif) | Silvester | „ALLES GUTE“ / „FÜR“ / Jahreszahl mit Feuerwerk (31.12. um 0 Uhr) | 68.2 |
| [`christkind`](vorschau/advent/christkind_64x16_vorschau.gif) | Advent | Das Christkind kommt | 72.0 |
| [`feuerzangenbowle`](vorschau/silvester/feuerzangenbowle_64x16_vorschau.gif) | Silvester | Feuerzangenbowle | 52.4 |
| [`glasblaeser`](vorschau/heimat/glasblaeser_64x16_vorschau.gif) | Winter | Schwarzwälder Glasbläser | 69.5 |
| [`neujahrsbrezel`](vorschau/silvester/neujahrsbrezel_64x16_vorschau.gif) | Silvester | Neujahrsbrezel | 56.3 |
| [`barbarazweig`](vorschau/advent/barbarazweig_64x16_vorschau.gif) | Advent | Barbarazweig blüht auf | 72.7 |
| [`orgel`](vorschau/weihnachten/orgel_64x16_vorschau.gif) | Weihnachten | Kirchenorgel an Weihnachten | 71.4 |
| [`krippenspiel`](vorschau/weihnachten/krippenspiel_64x16_vorschau.gif) | Weihnachten | Krippenspiel der Kinder | 73.1 |
| [`schornsteinfeger`](vorschau/silvester/schornsteinfeger_64x16_vorschau.gif) | Silvester | Schornsteinfeger bringt Glück | 67.5 |
| [`eichhoernchen`](vorschau/winter/eichhoernchen_64x16_vorschau.gif) | Winter | Eichhörnchen sucht seine Nüsse | 49.7 |
| [`rentier_flugschule`](vorschau/advent/rentier_flugschule_64x16_vorschau.gif) | Winter | Rentier-Flugschule | 70.5 |
| [`wichtel_teig`](vorschau/advent/wichtel_teig_64x16_vorschau.gif) | Advent | Wichtel im Plätzchenteig | 70.5 |
| [`schneesturm`](vorschau/heimat/schneesturm_64x16_vorschau.gif) | Winter | Schwarzwaldhaus im Schneesturm | 72.9 |
| [`christbaumkauf`](vorschau/advent/christbaumkauf_64x16_vorschau.gif) | Advent | Christbaumkauf | 72.9 |
| [`gluehwein`](vorschau/advent/gluehwein_64x16_vorschau.gif) | Advent | Glühweinstand | 72.8 |
| [`maronen`](vorschau/winter/maronen_64x16_vorschau.gif) | Winter | Heiße Maronen | 73.1 |
| [`postbote`](vorschau/advent/postbote_64x16_vorschau.gif) | Advent | Der Postbote bringt Weihnachtspost | 72.4 |
| [`strohsterne`](vorschau/advent/strohsterne_64x16_vorschau.gif) | Advent | Strohsterne basteln | 51.7 |
| [`igel`](vorschau/winter/igel_64x16_vorschau.gif) | Winter | Igel im Winterschlaf | 73.1 |
| [`rotkehlchen`](vorschau/winter/rotkehlchen_64x16_vorschau.gif) | Winter | Rotkehlchen im Schnee | 63.3 |
| [`schneehase`](vorschau/winter/schneehase_64x16_vorschau.gif) | Winter | Schneehasen im Mondschein | 72.0 |
| [`eisstock`](vorschau/winter/eisstock_64x16_vorschau.gif) | Winter | Eisstockschießen | 67.9 |
| [`schneeschuh`](vorschau/winter/schneeschuh_64x16_vorschau.gif) | Winter | Schneeschuhwanderung zum Gipfel | 68.0 |
| [`tischfeuerwerk`](vorschau/silvester/tischfeuerwerk_64x16_vorschau.gif) | Silvester | Tischfeuerwerk | 72.8 |
| [`silvesterparty`](vorschau/silvester/silvesterparty_64x16_vorschau.gif) | Silvester | Silvesterparty hinter dem Fenster | 73.4 |
| [`windlichter`](vorschau/advent/windlichter_64x16_vorschau.gif) | Advent | Der Weg der Windlichter | 73.8 |
| [`sternschnuppen`](vorschau/winter/sternschnuppen_64x16_vorschau.gif) | Winter | Sternschnuppen über dem Winterwald | 69.4 |
| [`nachtwaechter`](vorschau/heimat/nachtwaechter_64x16_vorschau.gif) | Winter | Der Nachtwächter macht seine Runde | 73.4 |
| [`eiszapfen`](vorschau/winter/eiszapfen_64x16_vorschau.gif) | Winter | Eiszapfen in der Morgensonne | 71.4 |
| [`schneeschippen`](vorschau/winter/schneeschippen_64x16_vorschau.gif) | Winter | Opa schippt Schnee und rutscht selbst | 66.0 |
| [`pferdeschlitten`](vorschau/winter/pferdeschlitten_64x16_vorschau.gif) | Winter | Pferdeschlitten fährt durchs verschneite Dorf | 75.3 |
| [`turmblasen`](vorschau/heimat/turmblasen_64x16_vorschau.gif) | Winter | Turmblasen über dem Weihnachtsmarkt | 75.5 |
| [`christstollen`](vorschau/advent/christstollen_64x16_vorschau.gif) | Advent | Christstollen mit Butter und Puderzucker | 67.7 |
| [`riesenrad`](vorschau/advent/riesenrad_64x16_vorschau.gif) | Advent | Riesenrad auf dem Weihnachtsmarkt | 75.5 |
| [`keksdieb`](vorschau/advent/keksdieb_64x16_vorschau.gif) | Advent | Der Hund stibitzt ein Plätzchen | 72.5 |
| [`rentierfutter`](vorschau/advent/rentierfutter_64x16_vorschau.gif) | Winter | Wichtel füttern die Rentiere | 72.8 |
| [`schlitten_beladen`](vorschau/advent/schlitten_beladen_64x16_vorschau.gif) | Advent | Wichtel beladen den Schlitten | 70.6 |
| [`skispringen`](vorschau/heimat/skispringen_64x16_vorschau.gif) | Winter | Skispringen im Schwarzwald | 74.4 |
| [`schneeburg`](vorschau/winter/schneeburg_64x16_vorschau.gif) | Winter | Kinder bauen und verteidigen eine Schneeburg | 75.2 |
| [`langlauf`](vorschau/winter/langlauf_64x16_vorschau.gif) | Winter | Langläufer in der Loipe, einer überholt | 74.8 |
| [`futterkrippe`](vorschau/winter/futterkrippe_64x16_vorschau.gif) | Winter | Rehe an der Futterkrippe | 73.2 |
| [`fuchs_mausen`](vorschau/winter/fuchs_mausen_64x16_vorschau.gif) | Winter | Fuchs beim Mäusesprung | 69.5 |
| [`schwarzwaldbahn`](vorschau/heimat/schwarzwaldbahn_64x16_vorschau.gif) | Winter | Schwarzwaldbahn: Dampfzug auf dem Viadukt | 75.0 |
| [`uhrentraeger`](vorschau/heimat/uhrentraeger_64x16_vorschau.gif) | Winter | Uhrenträger wandert über den Berg | 75.2 |
| [`spieluhr`](vorschau/advent/spieluhr_64x16_vorschau.gif) | Advent | Spieluhr mit Drehteller wird aufgezogen | 72.4 |
| [`modellbahn`](vorschau/advent/modellbahn_64x16_vorschau.gif) | Advent | Spielzeug-Eisenbahn fährt um den Christbaum | 75.5 |
| [`weihnachtskarte`](vorschau/advent/weihnachtskarte_64x16_vorschau.gif) | Advent | Kind schreibt eine Weihnachtskarte | 69.8 |
| [`eisangeln`](vorschau/winter/eisangeln_64x16_vorschau.gif) | Winter | Eisangler und die diebische Möwe | 71.0 |
| [`robbe`](vorschau/winter/robbe_64x16_vorschau.gif) | Winter | Robbenbaby am Eisloch | 61.1 |
| [`lichterbaum`](vorschau/weihnachten/lichterbaum_64x16_vorschau.gif) | Weihnachten | Der Christbaum leuchtet auf | 74.4 |
| [`brettspiel`](vorschau/silvester/brettspiel_64x16_vorschau.gif) | Silvester | Spieleabend: rausgeworfen! | 74.2 |
| [`feuerwerk_tal`](vorschau/silvester/feuerwerk_tal_64x16_vorschau.gif) | Silvester | Silvester im Schwarzwaldtal | 75.5 |
| [`baeckerei`](vorschau/heimat/baeckerei_64x16_vorschau.gif) | Winter | Die Dorfbäckerei öffnet | 70.9 |
| [`flockenfaenger`](vorschau/winter/flockenfaenger_64x16_vorschau.gif) | Winter | Kind fängt Schneeflocken mit der Zunge | 72.7 |
| [`drehorgel`](vorschau/advent/drehorgel_64x16_vorschau.gif) | Advent | Drehorgel auf dem Weihnachtsmarkt | 74.9 |
| [`spekulatius`](vorschau/advent/spekulatius_64x16_vorschau.gif) | Advent | Spekulatius aus dem Holzmodel | 57.7 |
| [`geschenkband`](vorschau/advent/geschenkband_64x16_vorschau.gif) | Advent | Wichtel verheddert sich im Geschenkband | 59.7 |
| [`schlitten_test`](vorschau/advent/schlitten_test_64x16_vorschau.gif) | Winter | Wichtel testet den neuen Schlitten | 71.5 |
| [`bobfahren`](vorschau/winter/bobfahren_64x16_vorschau.gif) | Winter | Zweierbob im Eiskanal | 73.6 |
| [`schneeengel`](vorschau/winter/schneeengel_64x16_vorschau.gif) | Winter | Kind macht einen Schneeengel | 68.7 |
| [`wildschweine`](vorschau/winter/wildschweine_64x16_vorschau.gif) | Winter | Wildschweine wühlen nach Eicheln | 70.4 |
| [`schneemaus`](vorschau/winter/schneemaus_64x16_vorschau.gif) | Winter | Maus unter der Schneedecke | 65.7 |
| [`kuhstall`](vorschau/heimat/kuhstall_64x16_vorschau.gif) | Winter | Melkzeit im Kuhstall | 75.0 |
| [`schlepplift`](vorschau/heimat/schlepplift_64x16_vorschau.gif) | Winter | Schlepplift, einer fällt aus dem Bügel | 74.2 |
| [`kranz_binden`](vorschau/advent/kranz_binden_64x16_vorschau.gif) | Advent | Hände binden den Adventskranz | 66.6 |
| [`vorlesen`](vorschau/advent/vorlesen_64x16_vorschau.gif) | Advent | Oma liest vor | 75.1 |
| [`wal`](vorschau/winter/wal_64x16_vorschau.gif) | Winter | Wal zwischen Eisbergen | 71.7 |
| [`engelchor`](vorschau/weihnachten/engelchor_64x16_vorschau.gif) | Weihnachten | Engelchor in der Heiligen Nacht | 75.2 |
| [`baumkerzen`](vorschau/weihnachten/baumkerzen_64x16_vorschau.gif) | Weihnachten | Opa zündet die Baumkerzen an | 72.4 |
| [`nachtrodeln`](vorschau/silvester/nachtrodeln_64x16_vorschau.gif) | Silvester | Nachtrodeln im Fackelschein | 72.9 |
| [`sauna`](vorschau/silvester/sauna_64x16_vorschau.gif) | Silvester | Aus der Sauna in den Schnee | 71.4 |
| [`geschenk_testen`](vorschau/silvester/geschenk_testen_64x16_vorschau.gif) | Silvester | Der Hund jagt das neue Rennauto | 65.9 |
| [`raketenbatterie`](vorschau/silvester/raketenbatterie_64x16_vorschau.gif) | Silvester | Batteriefeuerwerk im Schnee | 58.2 |
| [`glueckspilz`](vorschau/silvester/glueckspilz_64x16_vorschau.gif) | Silvester | Glückspilz wächst aus dem Schnee | 59.2 |
| [`bollenhut`](vorschau/heimat/bollenhut_64x16_vorschau.gif) | Winter | Mit dem Bollenhut zur Kirche | 73.8 |
| [`holzschnitzer`](vorschau/heimat/holzschnitzer_64x16_vorschau.gif) | Winter | Der Holzschnitzer | 74.6 |
| [`auerhahn`](vorschau/winter/auerhahn_64x16_vorschau.gif) | Winter | Auerhahnbalz im Morgenrot | 75.4 |
| [`schwarzwaldhof`](vorschau/heimat/schwarzwaldhof_64x16_vorschau.gif) | Winter | Hofhund am Schwarzwaldhof | 75.0 |
| [`feldbergturm`](vorschau/heimat/feldbergturm_64x16_vorschau.gif) | Winter | Aufstieg zum Feldbergturm | 73.9 |
| [`dachlawine`](vorschau/winter/dachlawine_64x16_vorschau.gif) | Winter | Dachlawine trifft Passanten | 69.3 |
| [`glatteis`](vorschau/winter/glatteis_64x16_vorschau.gif) | Winter | Glatteis im Dorf | 69.9 |
| [`lichterkette_entwirren`](vorschau/advent/lichterkette_entwirren_64x16_vorschau.gif) | Advent | Papa entwirrt die Lichterkette | 75.8 |
| [`lichterduell`](vorschau/advent/lichterduell_64x16_vorschau.gif) | Advent | Lichterduell der Nachbarn | 75.3 |
| [`eisblumen`](vorschau/winter/eisblumen_64x16_vorschau.gif) | Winter | Guckloch in die Eisblumen | 74.7 |
| [`stiefel_putzen`](vorschau/advent/stiefel_putzen_64x16_vorschau.gif) | Advent | Stiefel putzen für den Nikolaus | 67.5 |
| [`plattenspieler`](vorschau/advent/plattenspieler_64x16_vorschau.gif) | Advent | Plattenspieler und tanzende Katze | 72.3 |
| [`kaminholz`](vorschau/winter/kaminholz_64x16_vorschau.gif) | Winter | Opa legt Holz nach | 73.9 |
| [`kerzenziehen`](vorschau/advent/kerzenziehen_64x16_vorschau.gif) | Advent | Kerzenziehen am Markt | 65.9 |
| [`gebrannte_mandeln`](vorschau/advent/gebrannte_mandeln_64x16_vorschau.gif) | Advent | Gebrannte Mandeln | 75.6 |
| [`kinderkarussell`](vorschau/advent/kinderkarussell_64x16_vorschau.gif) | Advent | Kinderkarussell | 75.2 |
| [`kasperle`](vorschau/advent/kasperle_64x16_vorschau.gif) | Advent | Puppentheater am Markt | 70.1 |
| [`lebkuchenherz`](vorschau/advent/lebkuchenherz_64x16_vorschau.gif) | Advent | Lebkuchenherz verzieren | 73.6 |
| [`zimtsterne`](vorschau/advent/zimtsterne_64x16_vorschau.gif) | Advent | Zimtsterne ausstechen | 52.6 |
| [`lebkuchenhaus_bauen`](vorschau/advent/lebkuchenhaus_bauen_64x16_vorschau.gif) | Advent | Kinder bauen ein Lebkuchenhaus | 69.1 |
| [`vanillekipferl`](vorschau/advent/vanillekipferl_64x16_vorschau.gif) | Advent | Vanillekipferl wälzen | 73.7 |
| [`spielzeugband`](vorschau/advent/spielzeugband_64x16_vorschau.gif) | Advent | Spielzeug vom Fließband | 75.3 |
| [`weihnachtsmann_anziehen`](vorschau/advent/weihnachtsmann_anziehen_64x16_vorschau.gif) | Advent | Der Weihnachtsmann zieht sich an | 62.9 |
| [`wichtelpost`](vorschau/advent/wichtelpost_64x16_vorschau.gif) | Advent | Wichtelpost per Rohrpost | 72.5 |
| [`sternkarte`](vorschau/advent/sternkarte_64x16_vorschau.gif) | Advent | Der Weihnachtsmann plant die Route | 71.7 |
| [`rentier_training`](vorschau/advent/rentier_training_64x16_vorschau.gif) | Winter | Rentier-Morgensport | 71.8 |
| [`schlitten_ziehen`](vorschau/winter/schlitten_ziehen_64x16_vorschau.gif) | Winter | Papa zieht den Schlitten | 74.7 |
| [`schneetunnel`](vorschau/winter/schneetunnel_64x16_vorschau.gif) | Winter | Kinder graben einen Schneetunnel | 50.2 |
| [`schlittschuh_lernen`](vorschau/winter/schlittschuh_lernen_64x16_vorschau.gif) | Winter | Schlittschuh lernen | 55.3 |
| [`po_rutscher`](vorschau/winter/po_rutscher_64x16_vorschau.gif) | Winter | Po-Rutscher-Knäuel | 68.9 |
| [`gaemse`](vorschau/winter/gaemse_64x16_vorschau.gif) | Winter | Gämsen im Fels | 72.6 |
| [`hirsch`](vorschau/winter/hirsch_64x16_vorschau.gif) | Winter | Hirsch auf der Lichtung | 71.7 |
| [`eisvogel`](vorschau/winter/eisvogel_64x16_vorschau.gif) | Winter | Eisvogel am Eisloch | 66.1 |
| [`raben`](vorschau/winter/raben_64x16_vorschau.gif) | Winter | Raben streiten um die Nuss | 63.7 |
| [`dachs`](vorschau/winter/dachs_64x16_vorschau.gif) | Winter | Dachs schaut aus dem Bau | 71.9 |
| [`eisbrecher`](vorschau/winter/eisbrecher_64x16_vorschau.gif) | Winter | Eisbrecher im Packeis | 75.4 |
| [`polarfuchs`](vorschau/winter/polarfuchs_64x16_vorschau.gif) | Winter | Polarfuchs im Schneesturm | 56.7 |
| [`walross`](vorschau/winter/walross_64x16_vorschau.gif) | Winter | Gedränge auf der Scholle | 74.5 |
| [`rentierherde`](vorschau/winter/rentierherde_64x16_vorschau.gif) | Winter | Rentierherde im hohen Norden | 75.7 |
| [`sternsinger`](vorschau/silvester/sternsinger_64x16_vorschau.gif) | Silvester | Sternsinger ziehen von Tür zu Tür | 75.5 |
| [`drei_koenige`](vorschau/silvester/drei_koenige_64x16_vorschau.gif) | Silvester | Drei Könige folgen dem Stern | 75.1 |
| [`hund_versteckt`](vorschau/silvester/hund_versteckt_64x16_vorschau.gif) | Silvester | Der Hund fürchtet das Feuerwerk | 73.7 |
| [`berliner_senf`](vorschau/silvester/berliner_senf_64x16_vorschau.gif) | Silvester | Berliner mit Senf | 73.9 |
| [`konfetti`](vorschau/silvester/konfetti_64x16_vorschau.gif) | Silvester | Konfettikanone | 75.5 |
| [`neujahrsschwimmen`](vorschau/silvester/neujahrsschwimmen_64x16_vorschau.gif) | Silvester | Neujahrsschwimmen im eisigen See | 74.7 |
| [`christbaum_nadelt`](vorschau/silvester/christbaum_nadelt_64x16_vorschau.gif) | Silvester | Der Christbaum nadelt | 73.7 |
| [`fondue`](vorschau/silvester/fondue_64x16_vorschau.gif) | Silvester | Fondue-Abend | 74.9 |
| [`puzzle`](vorschau/silvester/puzzle_64x16_vorschau.gif) | Silvester | Das letzte Puzzleteil | 73.2 |
| [`tauwetter`](vorschau/winter/tauwetter_64x16_vorschau.gif) | Winter | Schirm für den Schneemann | 69.8 |
| [`schneemann_frost`](vorschau/winter/schneemann_frost_64x16_vorschau.gif) | Winter | Nachtfrost am Schneemann | 75.9 |
| [`trachtenkapelle`](vorschau/heimat/trachtenkapelle_64x16_vorschau.gif) | Winter | Trachtenkapelle im Schnee | 74.0 |
| [`uhrmacher`](vorschau/heimat/uhrmacher_64x16_vorschau.gif) | Winter | Der Uhrmacher | 74.2 |
| [`hornschlitten`](vorschau/heimat/hornschlitten_64x16_vorschau.gif) | Winter | Hornschlittenrennen | 71.7 |
| [`schinken_raeuchern`](vorschau/heimat/schinken_raeuchern_64x16_vorschau.gif) | Winter | Schinken im Rauch | 74.9 |
| [`bergwacht`](vorschau/heimat/bergwacht_64x16_vorschau.gif) | Winter | Bergwacht bringt Skifahrer ins Tal | 75.1 |
| [`thermalbad`](vorschau/silvester/thermalbad_64x16_vorschau.gif) | Silvester | Abends im Thermalbad | 74.8 |
| [`specht`](vorschau/winter/specht_64x16_vorschau.gif) | Winter | Buntspecht findet eine Larve | 71.2 |
| [`fischotter`](vorschau/winter/fischotter_64x16_vorschau.gif) | Winter | Otter auf der Schneerutsche | 73.8 |
| [`schwaene`](vorschau/winter/schwaene_64x16_vorschau.gif) | Winter | Schwan auf dem Eis | 73.4 |
| [`spatzenbad`](vorschau/winter/spatzenbad_64x16_vorschau.gif) | Winter | Spatzen baden im Schnee | 73.2 |
| [`elch`](vorschau/winter/elch_64x16_vorschau.gif) | Winter | Elch im tiefen Schnee | 74.7 |
| [`orca`](vorschau/winter/orca_64x16_vorschau.gif) | Winter | Orcas zwischen den Schollen | 59.5 |
| [`schneemobil`](vorschau/winter/schneemobil_64x16_vorschau.gif) | Winter | Schneemobil im hohen Norden | 75.4 |
| [`huskywelpen`](vorschau/winter/huskywelpen_64x16_vorschau.gif) | Winter | Huskywelpen toben im Schnee | 71.4 |
| [`schmied`](vorschau/advent/schmied_64x16_vorschau.gif) | Advent | Der Hufschmied | 74.0 |
| [`flammkuchen`](vorschau/advent/flammkuchen_64x16_vorschau.gif) | Advent | Flammkuchen aus dem Holzofen | 73.7 |
| [`bratwurststand`](vorschau/advent/bratwurststand_64x16_vorschau.gif) | Advent | Bratwurst für den Dackel | 75.0 |
| [`zauberer`](vorschau/advent/zauberer_64x16_vorschau.gif) | Advent | Der Zauberer und das Kaninchen | 72.1 |
| [`springerle`](vorschau/advent/springerle_64x16_vorschau.gif) | Advent | Springerle aus dem Model | 45.8 |
| [`linzer_augen`](vorschau/advent/linzer_augen_64x16_vorschau.gif) | Advent | Linzer Augen leuchten | 47.7 |
| [`teig_naschen`](vorschau/advent/teig_naschen_64x16_vorschau.gif) | Advent | Heimlich Teig naschen | 75.7 |
| [`geschenkerutsche`](vorschau/advent/geschenkerutsche_64x16_vorschau.gif) | Advent | Die Geschenkerutsche | 70.7 |
| [`schlitten_waschanlage`](vorschau/advent/schlitten_waschanlage_64x16_vorschau.gif) | Advent | Schlitten in der Waschanlage | 73.0 |
| [`rentier_schmiede`](vorschau/advent/rentier_schmiede_64x16_vorschau.gif) | Advent | Neue Hufeisen fürs Rentier | 73.4 |
| [`schneeballkanone`](vorschau/winter/schneeballkanone_64x16_vorschau.gif) | Winter | Die Schneeballkanone | 75.6 |
| [`schneefrau`](vorschau/winter/schneefrau_64x16_vorschau.gif) | Winter | Schneemann bekommt eine Schneefrau | 74.1 |
| [`lupe_schneeflocke`](vorschau/winter/lupe_schneeflocke_64x16_vorschau.gif) | Winter | Schneeflocke unter der Lupe | 74.4 |
| [`geschenke_verstecken`](vorschau/advent/geschenke_verstecken_64x16_vorschau.gif) | Advent | Geschenke verstecken | 74.8 |
| [`christbaumkugel_spiegel`](vorschau/advent/christbaumkugel_spiegel_64x16_vorschau.gif) | Advent | Spiegelbild in der Kugel | 74.3 |
| [`katze_im_karton`](vorschau/advent/katze_im_karton_64x16_vorschau.gif) | Advent | Die Katze will lieber den Karton | 70.2 |
| [`glocke_bescherung`](vorschau/weihnachten/glocke_bescherung_64x16_vorschau.gif) | Weihnachten | Das Glöckchen klingelt | 75.1 |
| [`familie_singt`](vorschau/weihnachten/familie_singt_64x16_vorschau.gif) | Weihnachten | Familie singt am Christbaum | 75.3 |
| [`papierberg`](vorschau/weihnachten/papierberg_64x16_vorschau.gif) | Weihnachten | Papa im Papierberg | 75.7 |
| [`ochs_und_esel`](vorschau/weihnachten/ochs_und_esel_64x16_vorschau.gif) | Weihnachten | Ochs und Esel an der Krippe | 74.9 |
| [`hirtenfeuer`](vorschau/weihnachten/hirtenfeuer_64x16_vorschau.gif) | Weihnachten | Hirten am Feuer sehen den Stern | 75.1 |
| [`kinoabend`](vorschau/silvester/kinoabend_64x16_vorschau.gif) | Silvester | Kinoabend auf dem Sofa | 75.9 |
| [`reste_essen`](vorschau/silvester/reste_essen_64x16_vorschau.gif) | Silvester | Reste essen | 66.2 |
| [`silvesterlauf`](vorschau/silvester/silvesterlauf_64x16_vorschau.gif) | Silvester | Silvesterlauf mit Stirnlampen | 74.5 |
| [`rakete_kippt`](vorschau/silvester/rakete_kippt_64x16_vorschau.gif) | Silvester | Rakete geht daneben | 71.1 |
| [`mitternachtsglocke`](vorschau/silvester/mitternachtsglocke_64x16_vorschau.gif) | Silvester | Mitternachtsglocke | 74.9 |
| [`geschenke_vertauscht`](vorschau/weihnachten/geschenke_vertauscht_64x16_vorschau.gif) | Weihnachten | Vertauschte Geschenke | 74.3 |
| [`oma_strickt`](vorschau/advent/oma_strickt_64x16_vorschau.gif) | Advent | Omas langer Schal | 74.1 |
| [`maus_lebkuchenhaus`](vorschau/advent/maus_lebkuchenhaus_64x16_vorschau.gif) | Advent | Maus im Lebkuchenhaus | 68.6 |
| [`rentier_tankstelle`](vorschau/advent/rentier_tankstelle_64x16_vorschau.gif) | Advent | Rentiere tanken Karotten | 75.7 |
| [`troete`](vorschau/silvester/troete_64x16_vorschau.gif) | Silvester | Tröte auf die Nase | 74.3 |
| [`luchs`](vorschau/winter/luchs_64x16_vorschau.gif) | Winter | Luchs und Schneehase | 67.2 |
| [`lametta`](vorschau/weihnachten/lametta_64x16_vorschau.gif) | Weihnachten | Zu viel Lametta | 74.7 |
| [`bausatz_puff`](vorschau/weihnachten/bausatz_puff_64x16_vorschau.gif) | Weihnachten | Papas Bausatz macht Puff | 74.3 |
| [`gedicht_aufsagen`](vorschau/weihnachten/gedicht_aufsagen_64x16_vorschau.gif) | Weihnachten | Das Gedicht | 74.4 |
| [`opa_marschmusik`](vorschau/weihnachten/opa_marschmusik_64x16_vorschau.gif) | Weihnachten | Opas Marschmusik | 74.8 |
| [`riesenschneeball`](vorschau/winter/riesenschneeball_64x16_vorschau.gif) | Winter | Der Riesenschneeball | 69.8 |
| [`koehler`](vorschau/heimat/koehler_64x16_vorschau.gif) | Winter | Der Köhler am Meiler | 74.4 |
| [`herbergssuche`](vorschau/weihnachten/herbergssuche_64x16_vorschau.gif) | Weihnachten | Herbergssuche in Bethlehem | 74.8 |
| [`weihnachtsmann_urlaub`](vorschau/silvester/weihnachtsmann_urlaub_64x16_vorschau.gif) | Silvester | Weihnachtsmann am Strand | 75.4 |
| [`szene_baumspitze`](vorschau/szenen/szene_baumspitze_64x16_vorschau.gif) | Weihnachten | Der Stern kommt auf die Baumspitze | 61.2 |
| [`szene_drache`](vorschau/szenen/szene_drache_64x16_vorschau.gif) | Advent | Der kleine Drache macht Licht | 55.6 |
| [`szene_eisbaerball`](vorschau/szenen/szene_eisbaerball_64x16_vorschau.gif) | Winter | Vorsicht, schlafender Eisbär! | 75.2 |
| [`szene_eisenbahn`](vorschau/szenen/szene_eisenbahn_64x16_vorschau.gif) | Weihnachten | Die Geschenke-Eisenbahn | 72.5 |
| [`szene_glueckskleeblatt`](vorschau/szenen/szene_glueckskleeblatt_64x16_vorschau.gif) | Silvester | Es regnet Glücksklee | 61.5 |
| [`szene_grosser_freund`](vorschau/szenen/szene_grosser_freund_64x16_vorschau.gif) | Weihnachten | Der Teddy beschützt die Maus | 70.8 |
| [`szene_herzrakete`](vorschau/szenen/szene_herzrakete_64x16_vorschau.gif) | Silvester | Die Herzrakete | 58.1 |
| [`szene_rote_nase`](vorschau/szenen/szene_rote_nase_64x16_vorschau.gif) | Weihnachten | Die rote Nase leuchtet heim | 74.0 |
| [`szene_rutschpartie`](vorschau/szenen/szene_rutschpartie_64x16_vorschau.gif) | Winter | Pinguin und Eisbär rutschen übers Eis | 61.6 |
| [`szene_schlittentausch`](vorschau/szenen/szene_schlittentausch_64x16_vorschau.gif) | Winter | Jetzt zieht der Hund | 62.5 |
| [`szene_schneemann`](vorschau/szenen/szene_schneemann_64x16_vorschau.gif) | Winter | Aus drei Kugeln wird ein Schneemann | 47.4 |
| [`szene_schneemann_wirft`](vorschau/szenen/szene_schneemann_wirft_64x16_vorschau.gif) | Winter | Der Schneemann wirft zurück | 68.7 |
| [`szene_schneemuetze`](vorschau/szenen/szene_schneemuetze_64x16_vorschau.gif) | Winter | Der Fuchs bekommt eine Schneemütze | 71.9 |
| [`szene_schornstein`](vorschau/szenen/szene_schornstein_64x16_vorschau.gif) | Weihnachten | Der Schornstein spuckt die Pakete aus | 49.6 |
| [`szene_sternenengel`](vorschau/szenen/szene_sternenengel_64x16_vorschau.gif) | Weihnachten | Ein Engel zündet die Sterne an | 44.9 |
| [`szene_teddy`](vorschau/szenen/szene_teddy_64x16_vorschau.gif) | Weihnachten | Was wackelt da im Geschenk? | 67.5 |
| [`szene_treffer`](vorschau/szenen/szene_treffer_64x16_vorschau.gif) | Weihnachten | Ein Schneeball trifft den Weihnachtsmann | 62.3 |
| [`szene_versteckt`](vorschau/szenen/szene_versteckt_64x16_vorschau.gif) | Winter | Der Hase versteckt sich vor dem Fuchs | 52.4 |
| [`szene_angelglueck`](vorschau/szenen/szene_angelglueck_64x16_vorschau.gif) | Winter | Ein Stiefel am Haken | 73.7 |
| [`szene_falscher_pinguin`](vorschau/szenen/szene_falscher_pinguin_64x16_vorschau.gif) | Winter | Einer gehört nicht dazu | 65.7 |
| [`szene_halbes_plaetzchen`](vorschau/szenen/szene_halbes_plaetzchen_64x16_vorschau.gif) | Weihnachten | Das geteilte Plätzchen | 57.2 |
| [`szene_paket_verloren`](vorschau/szenen/szene_paket_verloren_64x16_vorschau.gif) | Weihnachten | Das verlorene Paket | 48.3 |
| [`szene_punktlandung`](vorschau/szenen/szene_punktlandung_64x16_vorschau.gif) | Winter | Die Punktlandung | 73.7 |
| [`szene_raketenschwein`](vorschau/szenen/szene_raketenschwein_64x16_vorschau.gif) | Silvester | Das Schwein mit der Rakete | 47.7 |
| [`szene_schaefchen`](vorschau/szenen/szene_schaefchen_64x16_vorschau.gif) | Winter | Schäfchen zählen | 74.5 |
| [`szene_schatten`](vorschau/szenen/szene_schatten_64x16_vorschau.gif) | Winter | Der große Schatten | 46.3 |
| [`szene_verzaubert`](vorschau/szenen/szene_verzaubert_64x16_vorschau.gif) | Winter | Der Zauberer verwandelt zu viel | 64.2 |
| [`szene_wer_jagt_wen`](vorschau/szenen/szene_wer_jagt_wen_64x16_vorschau.gif) | Winter | Wer jagt hier wen? | 38.4 |
| [`wolf`](vorschau/winter/wolf_64x16_vorschau.gif) | Winter | Der Wolf und der Mond | 63.1 |
| [`sternenputzer`](vorschau/advent/sternenputzer_64x16_vorschau.gif) | Advent | Der Sternenputzer | 65.2 |
| [`himmelsampel`](vorschau/advent/himmelsampel_64x16_vorschau.gif) | Advent | Rote Ampel am Himmel | 61.4 |
| [`polonaise`](vorschau/silvester/polonaise_64x16_vorschau.gif) | Silvester | Die Polonaise | 61.9 |
| [`muetze_weg`](vorschau/winter/muetze_weg_64x16_vorschau.gif) | Winter | Die Mütze ist weg | 58.7 |
| [`verflogen`](vorschau/advent/verflogen_64x16_vorschau.gif) | Advent | Verflogen | 68.8 |
| [`hund_schneeball`](vorschau/winter/hund_schneeball_64x16_vorschau.gif) | Winter | Wo ist der Schneeball? | 53.0 |
| [`schaf_verirrt`](vorschau/weihnachten/schaf_verirrt_64x16_vorschau.gif) | Weihnachten | Das verirrte Schaf | 65.9 |
| [`wildgaense`](vorschau/winter/wildgaense_64x16_vorschau.gif) | Winter | Die Wildgänse | 75.5 |
| [`geschenk_zu_gross`](vorschau/advent/geschenk_zu_gross_64x16_vorschau.gif) | Advent | Das Geschenk ist zu groß | 60.5 |
| [`familienfoto`](vorschau/weihnachten/familienfoto_64x16_vorschau.gif) | Weihnachten | Das Familienfoto | 75.1 |
| [`maulwurf`](vorschau/winter/maulwurf_64x16_vorschau.gif) | Winter | Dem Maulwurf ist kalt | 51.4 |
| [`eisberg`](vorschau/winter/eisberg_64x16_vorschau.gif) | Winter | Der Surfer | 71.5 |
| [`laternenumzug`](vorschau/winter/laternenumzug_64x16_vorschau.gif) | Winter | Der Laternenumzug | 74.7 |
| [`baum_schief`](vorschau/advent/baum_schief_64x16_vorschau.gif) | Advent | Der Baum steht schief | 66.2 |
| [`sack_loch`](vorschau/advent/sack_loch_64x16_vorschau.gif) | Advent | Loch im Sack | 68.9 |
| [`spuren`](vorschau/winter/spuren_64x16_vorschau.gif) | Winter | Spuren im Schnee | 52.9 |
| [`waschbaer`](vorschau/winter/waschbaer_64x16_vorschau.gif) | Winter | Der Waschbär | 67.5 |
| [`yeti`](vorschau/winter/yeti_64x16_vorschau.gif) | Winter | Der schüchterne Yeti | 74.1 |
| [`stromausfall`](vorschau/advent/stromausfall_64x16_vorschau.gif) | Advent | Stromausfall | 74.7 |
| [`blockfloete`](vorschau/advent/blockfloete_64x16_vorschau.gif) | Advent | Blockflöte | 73.8 |
| [`skikurs`](vorschau/winter/skikurs_64x16_vorschau.gif) | Winter | Der Skikurs | 61.1 |
| [`holzruecken`](vorschau/heimat/holzruecken_64x16_vorschau.gif) | Winter | Das Rückepferd | 73.8 |
| [`sterntaler`](vorschau/advent/sterntaler_64x16_vorschau.gif) | Advent | Sterntaler | 70.7 |
| [`schlittenschanze`](vorschau/winter/schlittenschanze_64x16_vorschau.gif) | Winter | Die Schanze | 73.9 |
| [`warten_aufs_christkind`](vorschau/weihnachten/warten_aufs_christkind_64x16_vorschau.gif) | Weihnachten | Warten am Fenster | 47.2 |
| [`katze_schnee`](vorschau/winter/katze_schnee_64x16_vorschau.gif) | Winter | Viel zu kalt | 49.2 |
| [`losbude`](vorschau/advent/losbude_64x16_vorschau.gif) | Advent | Hauptgewinn! | 70.7 |
| [`mistelzweig`](vorschau/advent/mistelzweig_64x16_vorschau.gif) | Advent | Unter dem Mistelzweig | 68.8 |
| [`weihnachtsmann_waage`](vorschau/advent/weihnachtsmann_waage_64x16_vorschau.gif) | Advent | Auf der Waage | 72.7 |
| [`mehlwolke`](vorschau/advent/mehlwolke_64x16_vorschau.gif) | Advent | Hatschi! | 57.6 |
| [`wichteltuer`](vorschau/advent/wichteltuer_64x16_vorschau.gif) | Advent | Die Wichteltür | 65.3 |
| [`handschuh`](vorschau/winter/handschuh_64x16_vorschau.gif) | Winter | Haus aus Wolle | 67.2 |
| [`roboter`](vorschau/weihnachten/roboter_64x16_vorschau.gif) | Weihnachten | Batterien fehlen | 68.6 |
| [`malerwichtel`](vorschau/advent/malerwichtel_64x16_vorschau.gif) | Advent | Frisch gestrichen | 57.3 |
| [`knallbonbon`](vorschau/silvester/knallbonbon_64x16_vorschau.gif) | Silvester | Das Knallbonbon | 55.2 |
| [`schneelaterne`](vorschau/winter/schneelaterne_64x16_vorschau.gif) | Winter | Die Schneelaterne | 68.4 |
| [`schneefraese`](vorschau/winter/schneefraese_64x16_vorschau.gif) | Winter | Die Schneefräse | 74.2 |
| [`bernhardiner`](vorschau/winter/bernhardiner_64x16_vorschau.gif) | Winter | Der Bernhardiner | 59.1 |
| [`heissluftballon`](vorschau/heimat/heissluftballon_64x16_vorschau.gif) | Winter | Der Heißluftballon | 57.0 |
| [`leuchtturm`](vorschau/winter/leuchtturm_64x16_vorschau.gif) | Winter | Der Leuchtturm | 72.4 |
| [`kaminstruempfe`](vorschau/advent/kaminstruempfe_64x16_vorschau.gif) | Advent | Strümpfe am Kamin | 67.2 |
| [`sternwarte`](vorschau/advent/sternwarte_64x16_vorschau.gif) | Winter | Die Sternwarte | 75.7 |
| [`pirouette`](vorschau/winter/pirouette_64x16_vorschau.gif) | Winter | Die Pirouette | 71.0 |
| [`snowboard`](vorschau/winter/snowboard_64x16_vorschau.gif) | Winter | Der große Sprung | 70.8 |
| [`rehe`](vorschau/winter/rehe_64x16_vorschau.gif) | Winter | Die Rehe am Waldrand | 69.0 |
| [`meisenknoedel`](vorschau/winter/meisenknoedel_64x16_vorschau.gif) | Winter | Der Meisenknödel | 75.4 |
| [`narwal`](vorschau/winter/narwal_64x16_vorschau.gif) | Winter | Das Duell der Narwale | 74.6 |
| [`zuckerwatte`](vorschau/advent/zuckerwatte_64x16_vorschau.gif) | Advent | Zuckerwatte | 66.7 |
| [`dominosteine`](vorschau/advent/dominosteine_64x16_vorschau.gif) | Advent | Die Dominosteine | 63.5 |
| [`kakao`](vorschau/advent/kakao_64x16_vorschau.gif) | Advent | Bad im Kakao | 60.8 |
| [`weihnachtsmann_friseur`](vorschau/advent/weihnachtsmann_friseur_64x16_vorschau.gif) | Advent | Beim Friseur | 68.8 |
| [`unter_dem_eis`](vorschau/winter/unter_dem_eis_64x16_vorschau.gif) | Winter | Unter dem Eis | 57.2 |
| [`biber`](vorschau/winter/biber_64x16_vorschau.gif) | Winter | Der Biber | 73.1 |
| [`glockenspiel`](vorschau/advent/glockenspiel_64x16_vorschau.gif) | Advent | Das Glockenspiel | 72.8 |
| [`siebenschlaefer`](vorschau/winter/siebenschlaefer_64x16_vorschau.gif) | Winter | Der Siebenschläfer | 61.5 |
| [`auto_freikratzen`](vorschau/winter/auto_freikratzen_64x16_vorschau.gif) | Winter | Das falsche Auto | 67.7 |
| [`eisschnitzer`](vorschau/winter/eisschnitzer_64x16_vorschau.gif) | Winter | Der Eisschnitzer | 61.5 |
| [`fackelabfahrt`](vorschau/heimat/fackelabfahrt_64x16_vorschau.gif) | Winter | Die Fackelabfahrt | 63.0 |
| [`baumabholung`](vorschau/silvester/baumabholung_64x16_vorschau.gif) | Silvester | Baumabholung | 55.4 |
| [`schaukelpferd`](vorschau/advent/schaukelpferd_64x16_vorschau.gif) | Advent | Das Schaukelpferd | 53.8 |
| [`zinnsoldaten`](vorschau/advent/zinnsoldaten_64x16_vorschau.gif) | Advent | Die Zinnsoldaten | 42.4 |
| [`polarstation`](vorschau/winter/polarstation_64x16_vorschau.gif) | Winter | Die Polarstation | 59.8 |
| [`eismaschine`](vorschau/winter/eismaschine_64x16_vorschau.gif) | Winter | Die Eismaschine | 65.7 |
| [`frau_holle`](vorschau/winter/frau_holle_64x16_vorschau.gif) | Winter | Frau Holle | 74.9 |
| [`teddy_naehen`](vorschau/advent/teddy_naehen_64x16_vorschau.gif) | Advent | Der Teddy wird genäht | 74.7 |
| [`sessellift`](vorschau/heimat/sessellift_64x16_vorschau.gif) | Winter | Der Sessellift | 67.8 |
| [`wetterhaeuschen`](vorschau/heimat/wetterhaeuschen_64x16_vorschau.gif) | Winter | Das Wetterhäuschen | 75.4 |
| [`neujahrsmorgen`](vorschau/silvester/neujahrsmorgen_64x16_vorschau.gif) | Silvester | Neujahrsmorgen | 70.1 |
| [`umtausch`](vorschau/silvester/umtausch_64x16_vorschau.gif) | Silvester | Der Umtausch | 49.2 |
| [`fledermaus`](vorschau/winter/fledermaus_64x16_vorschau.gif) | Winter | Zu früh aufgewacht | 70.8 |
| [`crepes`](vorschau/advent/crepes_64x16_vorschau.gif) | Advent | Der fliegende Crêpe | 67.3 |
| [`skiurlaub_stau`](vorschau/silvester/skiurlaub_stau_64x16_vorschau.gif) | Silvester | Stau | 75.4 |
| [`strassenbahn`](vorschau/advent/strassenbahn_64x16_vorschau.gif) | Winter | Die Straßenbahn | 59.2 |
| [`schokobrunnen`](vorschau/advent/schokobrunnen_64x16_vorschau.gif) | Advent | Der Schokoladenbrunnen | 66.9 |
| [`bienenstock`](vorschau/winter/bienenstock_64x16_vorschau.gif) | Winter | Im Bienenstock | 75.3 |
| [`dorfbrunnen`](vorschau/heimat/dorfbrunnen_64x16_vorschau.gif) | Winter | Der gefrorene Brunnen | 63.6 |
| [`nebelmeer`](vorschau/heimat/nebelmeer_64x16_vorschau.gif) | Winter | Das Nebelmeer | 64.0 |
| [`kachelofen`](vorschau/heimat/kachelofen_64x16_vorschau.gif) | Winter | Am Kachelofen | 66.4 |
| [`schneegloeckchen`](vorschau/winter/schneegloeckchen_64x16_vorschau.gif) | Winter | Das Schneeglöckchen | 61.5 |
| [`himmelsbaeckerei`](vorschau/advent/himmelsbaeckerei_64x16_vorschau.gif) | Advent | Die Himmelsbäckerei | 63.8 |
| [`berghuette`](vorschau/heimat/berghuette_64x16_vorschau.gif) | Winter | Die Berghütte | 62.6 |
| [`puppenhaus`](vorschau/weihnachten/puppenhaus_64x16_vorschau.gif) | Weihnachten | Das Puppenhaus | 44.6 |
| [`spritzgebaeck`](vorschau/advent/spritzgebaeck_64x16_vorschau.gif) | Advent | Spritzgebäck | 62.8 |
| [`eispalast`](vorschau/winter/eispalast_64x16_vorschau.gif) | Winter | Der Eispalast | 50.2 |
| [`eichelhaeher`](vorschau/winter/eichelhaeher_64x16_vorschau.gif) | Winter | Der Eichelhäher | 60.0 |
| [`schaufenster`](vorschau/advent/schaufenster_64x16_vorschau.gif) | Advent | Am Schaufenster | 62.0 |
| [`duftorange`](vorschau/advent/duftorange_64x16_vorschau.gif) | Advent | Die Duftorange | 59.5 |
| [`zuckerstangen`](vorschau/advent/zuckerstangen_64x16_vorschau.gif) | Advent | Die Zuckerstangen | 48.9 |
| [`dreikoenigskuchen`](vorschau/silvester/dreikoenigskuchen_64x16_vorschau.gif) | Silvester | Der Dreikönigskuchen | 54.3 |
| [`waffeleisen`](vorschau/advent/waffeleisen_64x16_vorschau.gif) | Advent | Das Waffeleisen | 49.4 |
| [`schnapsbrenner`](vorschau/heimat/schnapsbrenner_64x16_vorschau.gif) | Winter | Der Schnapsbrenner | 62.7 |
| [`altes_neues_jahr`](vorschau/silvester/altes_neues_jahr_64x16_vorschau.gif) | Silvester | Altes Jahr, neues Jahr | 65.2 |
| [`zwoelf_trauben`](vorschau/silvester/zwoelf_trauben_64x16_vorschau.gif) | Silvester | Zwölf Trauben | 74.7 |
| [`drohnenshow`](vorschau/silvester/drohnenshow_64x16_vorschau.gif) | Silvester | Die Drohnenshow | 57.8 |
| [`feuerwerk_all`](vorschau/silvester/feuerwerk_all_64x16_vorschau.gif) | Silvester | Feuerwerk aus dem All | 73.8 |
| [`fast_geschafft`](vorschau/silvester/fast_geschafft_64x16_vorschau.gif) | Silvester | Fast geschafft | 63.4 |
| [`vorsaetze`](vorschau/silvester/vorsaetze_64x16_vorschau.gif) | Silvester | Die guten Vorsätze | 44.7 |
| [`butler_tiger`](vorschau/silvester/butler_tiger_64x16_vorschau.gif) | Silvester | Der Butler und das Tigerfell | 44.5 |
| [`korken_mond`](vorschau/silvester/korken_mond_64x16_vorschau.gif) | Silvester | Korken zum Mond | 70.0 |
| [`fotobox`](vorschau/silvester/fotobox_64x16_vorschau.gif) | Silvester | Die Fotobox | 70.7 |
| [`walzer`](vorschau/silvester/walzer_64x16_vorschau.gif) | Silvester | Walzer um Mitternacht | 55.8 |
| [`karaoke`](vorschau/silvester/karaoke_64x16_vorschau.gif) | Silvester | Opa singt Karaoke | 66.8 |
| [`glueckskeks`](vorschau/silvester/glueckskeks_64x16_vorschau.gif) | Silvester | Der Glückskeks | 74.1 |
| [`ballonregen`](vorschau/silvester/ballonregen_64x16_vorschau.gif) | Silvester | Der Ballonregen | 71.1 |
| [`zunge_laterne`](vorschau/winter/zunge_laterne_64x16_vorschau.gif) | Winter | Zunge an der Laterne | 56.2 |
| [`mammut`](vorschau/winter/mammut_64x16_vorschau.gif) | Winter | Das Mammut | 74.5 |
| [`endlos_schal`](vorschau/winter/endlos_schal_64x16_vorschau.gif) | Winter | Der endlose Schal | 60.1 |
| [`bus_verschneit`](vorschau/winter/bus_verschneit_64x16_vorschau.gif) | Winter | Wo bleibt der Bus? | 65.8 |
| [`thermometer`](vorschau/winter/thermometer_64x16_vorschau.gif) | Winter | Das Thermometer friert | 70.0 |
| [`schneekanone`](vorschau/winter/schneekanone_64x16_vorschau.gif) | Winter | Die Schneekanone | 71.9 |
| [`biathlon`](vorschau/winter/biathlon_64x16_vorschau.gif) | Winter | Biathlon | 54.2 |
| [`eisklettern`](vorschau/winter/eisklettern_64x16_vorschau.gif) | Winter | Am gefrorenen Wasserfall | 75.1 |
| [`eissegeln`](vorschau/winter/eissegeln_64x16_vorschau.gif) | Winter | Der Eissegler | 62.5 |
| [`skijoering`](vorschau/winter/skijoering_64x16_vorschau.gif) | Winter | Skijöring | 51.2 |
| [`lawinenhund`](vorschau/winter/lawinenhund_64x16_vorschau.gif) | Winter | Der Lawinenhund | 63.5 |
| [`steinboecke`](vorschau/winter/steinboecke_64x16_vorschau.gif) | Winter | Die Steinböcke | 53.4 |
| [`murmeltiere`](vorschau/winter/murmeltiere_64x16_vorschau.gif) | Winter | Die Murmeltiere | 65.4 |
| [`schneeeule`](vorschau/winter/schneeeule_64x16_vorschau.gif) | Winter | Die Schnee-Eule | 49.7 |
| [`alphorn`](vorschau/winter/alphorn_64x16_vorschau.gif) | Winter | Das Alphorn | 75.3 |
| [`stromzaehler`](vorschau/advent/stromzaehler_64x16_vorschau.gif) | Advent | Der Stromzähler dreht durch | 72.7 |
| [`pv_schnee`](vorschau/winter/pv_schnee_64x16_vorschau.gif) | Winter | Schnee auf dem Solardach | 74.0 |
| [`geschenkpapier_zu_kurz`](vorschau/advent/geschenkpapier_zu_kurz_64x16_vorschau.gif) | Advent | Das Geschenkpapier ist zu kurz | 37.2 |
| [`gans_flieht`](vorschau/advent/gans_flieht_64x16_vorschau.gif) | Advent | Die Weihnachtsgans flieht | 49.3 |
| [`lebkuchenmann`](vorschau/advent/lebkuchenmann_64x16_vorschau.gif) | Advent | Der Lebkuchenmann haut ab | 57.1 |
| [`saugroboter`](vorschau/advent/saugroboter_64x16_vorschau.gif) | Advent | Der Saugroboter und der Christbaum | 49.4 |
| [`hund_pulli`](vorschau/advent/hund_pulli_64x16_vorschau.gif) | Advent | Der Hund im Weihnachtspulli | 66.8 |
| [`weihnachtsmann_navi`](vorschau/advent/weihnachtsmann_navi_64x16_vorschau.gif) | Advent | Der Weihnachtsmann fliegt nach Navi | 46.5 |
| [`tanne_waechst`](vorschau/advent/tanne_waechst_64x16_vorschau.gif) | Advent | Die Tanne wächst | 29.7 |
| [`socken_wichtel`](vorschau/advent/socken_wichtel_64x16_vorschau.gif) | Advent | Der Sockenwichtel | 58.0 |
| [`paketnachbar`](vorschau/advent/paketnachbar_64x16_vorschau.gif) | Advent | Der Paketnachbar | 61.7 |
| [`raumstation`](vorschau/advent/raumstation_64x16_vorschau.gif) | Advent | Weihnachten auf der Raumstation | 70.3 |
| [`flockenfabrik`](vorschau/advent/flockenfabrik_64x16_vorschau.gif) | Advent | Die Schneeflockenfabrik | 60.7 |
| [`keksdose_naehzeug`](vorschau/advent/keksdose_naehzeug_64x16_vorschau.gif) | Advent | Die Keksdose | 61.7 |
| [`lichterkette_birne`](vorschau/advent/lichterkette_birne_64x16_vorschau.gif) | Advent | Die eine kaputte Birne | 41.6 |
| [`lastenrad_baum`](vorschau/advent/lastenrad_baum_64x16_vorschau.gif) | Advent | Der Baum auf dem Lastenrad | 63.8 |
| [`krippe_dino`](vorschau/weihnachten/krippe_dino_64x16_vorschau.gif) | Weihnachten | Der Dino in der Krippe | 73.6 |
| [`rauchmelder`](vorschau/advent/rauchmelder_64x16_vorschau.gif) | Advent | Der Rauchmelder | 49.3 |
| [`stiefel_riesig`](vorschau/advent/stiefel_riesig_64x16_vorschau.gif) | Advent | Der Riesenstiefel | 65.3 |
| [`paketdrohne`](vorschau/advent/paketdrohne_64x16_vorschau.gif) | Advent | Die Paketdrohne | 60.3 |
| [`videoanruf`](vorschau/weihnachten/videoanruf_64x16_vorschau.gif) | Weihnachten | Videoanruf mit Oma | 61.7 |
| [`wunschflieger`](vorschau/advent/wunschflieger_64x16_vorschau.gif) | Advent | Der Wunschflieger | 45.2 |
| [`pauker`](vorschau/weihnachten/pauker_64x16_vorschau.gif) | Weihnachten | Der Pauker | 73.4 |
| [`tassenpfand`](vorschau/advent/tassenpfand_64x16_vorschau.gif) | Advent | Der Tassenturm | 65.4 |
| [`strafzettel`](vorschau/advent/strafzettel_64x16_vorschau.gif) | Advent | Der Strafzettel | 59.5 |
| [`baum_treppenhaus`](vorschau/advent/baum_treppenhaus_64x16_vorschau.gif) | Advent | Der Baum am Seil | 72.9 |
| [`tv_kamin`](vorschau/advent/tv_kamin_64x16_vorschau.gif) | Advent | Das Fernsehfeuer | 39.2 |
| [`ausziehtisch`](vorschau/weihnachten/ausziehtisch_64x16_vorschau.gif) | Weihnachten | Der Ausziehtisch | 29.4 |
| [`milch_kekse`](vorschau/weihnachten/milch_kekse_64x16_vorschau.gif) | Weihnachten | Milch und Kekse | 61.2 |
| [`landebahn`](vorschau/advent/landebahn_64x16_vorschau.gif) | Advent | Die Landebahn | 70.9 |
| [`selfie`](vorschau/advent/selfie_64x16_vorschau.gif) | Advent | Das Selfie | 59.0 |
| [`hausakku_licht`](vorschau/advent/hausakku_licht_64x16_vorschau.gif) | Advent | Der Hausakku in der Nacht | 54.3 |
| [`waermepumpe`](vorschau/winter/waermepumpe_64x16_vorschau.gif) | Winter | Die Wärmepumpe taut ab | 58.1 |
| [`wallbox_schnee`](vorschau/winter/wallbox_schnee_64x16_vorschau.gif) | Winter | Laden im Schnee | 70.5 |
| [`karottendieb`](vorschau/winter/karottendieb_64x16_vorschau.gif) | Winter | Der Karottendieb | 57.2 |
| [`eis_peitsche`](vorschau/winter/eis_peitsche_64x16_vorschau.gif) | Winter | Die Peitsche | 67.7 |
| [`laufhilfe_pinguin`](vorschau/winter/laufhilfe_pinguin_64x16_vorschau.gif) | Winter | Der Laufpinguin | 66.3 |
| [`streusalz`](vorschau/winter/streusalz_64x16_vorschau.gif) | Winter | Das Streusalz | 44.1 |
| [`eiszapfen_xylophon`](vorschau/winter/eiszapfen_xylophon_64x16_vorschau.gif) | Winter | Das Eiszapfen-Xylophon | 44.7 |
| [`rodeln_badewanne`](vorschau/winter/rodeln_badewanne_64x16_vorschau.gif) | Winter | Rodeln in der Badewanne | 49.2 |
| [`curling`](vorschau/winter/curling_64x16_vorschau.gif) | Winter | Curling | 73.2 |
| [`heizung_entlueften`](vorschau/winter/heizung_entlueften_64x16_vorschau.gif) | Winter | Heizung entlüften | 30.7 |
| [`hund_ohrenschuetzer`](vorschau/silvester/hund_ohrenschuetzer_64x16_vorschau.gif) | Silvester | Ohrenschützer für den Hund | 60.2 |
| [`gym_januar`](vorschau/silvester/gym_januar_64x16_vorschau.gif) | Silvester | Gute Vorsätze im Januar | 72.5 |
| [`luftschlangen`](vorschau/silvester/luftschlangen_64x16_vorschau.gif) | Silvester | Luftschlangen | 70.8 |
| [`welcher_tag`](vorschau/silvester/welcher_tag_64x16_vorschau.gif) | Silvester | Welcher Tag ist heute? | 45.8 |
| [`sekt_schnee`](vorschau/silvester/sekt_schnee_64x16_vorschau.gif) | Silvester | Der vergessene Sekt | 23.3 |
| [`abreisskalender`](vorschau/silvester/abreisskalender_64x16_vorschau.gif) | Silvester | Das letzte Blatt | 39.8 |
| [`kerze_trick`](vorschau/advent/kerze_trick_64x16_vorschau.gif) | Advent | Die Scherzkerze | 36.1 |
| [`paket_welpe`](vorschau/weihnachten/paket_welpe_64x16_vorschau.gif) | Weihnachten | Das wackelnde Paket | 69.3 |
| [`schneemann_lichter`](vorschau/advent/schneemann_lichter_64x16_vorschau.gif) | Advent | Der leuchtende Schneemann | 69.2 |
| [`wm_training`](vorschau/advent/wm_training_64x16_vorschau.gif) | Advent | Training für den Schornstein | 42.4 |
| [`leiter_stern`](vorschau/advent/leiter_stern_64x16_vorschau.gif) | Advent | Der Stern im Fenster | 56.5 |
| [`geschenk_rollt`](vorschau/advent/geschenk_rollt_64x16_vorschau.gif) | Advent | Das rollende Geschenk | 51.7 |
| [`glitzer`](vorschau/advent/glitzer_64x16_vorschau.gif) | Advent | Glitzer überall | 65.2 |
| [`papierflocke`](vorschau/advent/papierflocke_64x16_vorschau.gif) | Advent | Die Papierschneeflocke | 42.8 |
| [`wichtel_teelicht`](vorschau/advent/wichtel_teelicht_64x16_vorschau.gif) | Advent | Das Wichtel-Lagerfeuer | 42.2 |
| [`nachtschicht`](vorschau/advent/nachtschicht_64x16_vorschau.gif) | Advent | Die Nachtschicht | 55.2 |
| [`papierrolle`](vorschau/advent/papierrolle_64x16_vorschau.gif) | Advent | Die Papierrolle | 52.1 |
| [`fenstersingen`](vorschau/advent/fenstersingen_64x16_vorschau.gif) | Advent | Das singende Haus | 43.6 |
| [`dose_versteckt`](vorschau/advent/dose_versteckt_64x16_vorschau.gif) | Advent | Die versteckte Dose | 48.0 |
| [`baeuchlings`](vorschau/winter/baeuchlings_64x16_vorschau.gif) | Winter | Bäuchlings | 63.8 |
| [`hirsch_lichter`](vorschau/winter/hirsch_lichter_64x16_vorschau.gif) | Winter | Das festliche Reh | 72.8 |
| [`schneemann_kuehlschrank`](vorschau/winter/schneemann_kuehlschrank_64x16_vorschau.gif) | Winter | Der Kühlschrank | 45.6 |
| [`angel_stiefel`](vorschau/winter/angel_stiefel_64x16_vorschau.gif) | Winter | Der große Fang | 41.5 |
| [`tarnung`](vorschau/winter/tarnung_64x16_vorschau.gif) | Winter | Perfekt getarnt | 35.6 |
| [`rauf_und_runter`](vorschau/winter/rauf_und_runter_64x16_vorschau.gif) | Winter | Rauf und runter | 39.2 |
| [`eingeschneit_schlafen`](vorschau/winter/eingeschneit_schlafen_64x16_vorschau.gif) | Winter | Eingeschneit | 41.4 |
| [`katze_feuerwerk`](vorschau/silvester/katze_feuerwerk_64x16_vorschau.gif) | Silvester | Die Feuerwerkskatze | 45.1 |
| [`ziffern_tausch`](vorschau/silvester/ziffern_tausch_64x16_vorschau.gif) | Silvester | Die neue Ziffer | 57.6 |
| [`sektpyramide`](vorschau/silvester/sektpyramide_64x16_vorschau.gif) | Silvester | Die Sektpyramide | 68.1 |
| [`wecker_mitternacht`](vorschau/silvester/wecker_mitternacht_64x16_vorschau.gif) | Silvester | Der Hund feiert | 69.3 |
| [`atemwolken`](vorschau/winter/atemwolken_64x16_vorschau.gif) | Winter | Atemwolken | 36.5 |
| [`pinguin_haltestelle`](vorschau/winter/pinguin_haltestelle_64x16_vorschau.gif) | Winter | Die Haltestelle | 43.4 |
| [`fisch_im_eis`](vorschau/winter/fisch_im_eis_64x16_vorschau.gif) | Winter | Der Fisch im Eis | 38.4 |
| [`konfetti_ueberall`](vorschau/silvester/konfetti_ueberall_64x16_vorschau.gif) | Silvester | Konfetti überall | 70.4 |
| [`spielzeug_nacht`](vorschau/advent/spielzeug_nacht_64x16_vorschau.gif) | Advent | Wenn alle schlafen | 75.3 |
| [`engel_schneeball`](vorschau/advent/engel_schneeball_64x16_vorschau.gif) | Advent | Schneebälle von oben | 62.5 |
| [`wichtel_verstecken`](vorschau/advent/wichtel_verstecken_64x16_vorschau.gif) | Advent | Verstecken in der Werkstatt | 52.7 |
| [`schneemannchor`](vorschau/advent/schneemannchor_64x16_vorschau.gif) | Advent | Der Schneemannchor | 66.6 |
| [`stern_verloren`](vorschau/advent/stern_verloren_64x16_vorschau.gif) | Advent | Der verlorene Stern | 53.1 |
| [`mondschaukel`](vorschau/advent/mondschaukel_64x16_vorschau.gif) | Advent | Die Mondschaukel | 43.8 |
| [`geschenk_schuetteln`](vorschau/advent/geschenk_schuetteln_64x16_vorschau.gif) | Advent | Nur mal schütteln | 64.0 |
| [`paketturm`](vorschau/advent/paketturm_64x16_vorschau.gif) | Advent | Der Paketturm | 36.3 |
| [`stiefel_bett`](vorschau/advent/stiefel_bett_64x16_vorschau.gif) | Advent | Das Stiefelbett | 34.5 |
| [`lebkuchen_tanz`](vorschau/advent/lebkuchen_tanz_64x16_vorschau.gif) | Advent | Frisch aus dem Ofen | 35.4 |
| [`mini_schneemann`](vorschau/advent/mini_schneemann_64x16_vorschau.gif) | Advent | Ein Freund für den Schneemann | 50.5 |
| [`kugel_katze`](vorschau/advent/kugel_katze_64x16_vorschau.gif) | Advent | Die Kugel muss weg | 41.9 |
| [`springteufel`](vorschau/advent/springteufel_64x16_vorschau.gif) | Advent | Der Springteufel | 42.7 |
| [`stecker_katze`](vorschau/advent/stecker_katze_64x16_vorschau.gif) | Advent | Wer zieht den Stecker? | 61.6 |
| [`drache_kerzen`](vorschau/advent/drache_kerzen_64x16_vorschau.gif) | Advent | Feuer frei im Advent | 36.7 |
| [`hund_bestochen`](vorschau/advent/hund_bestochen_64x16_vorschau.gif) | Advent | Der bestochene Wachhund | 57.6 |
| [`briefregen`](vorschau/advent/briefregen_64x16_vorschau.gif) | Advent | Wunschzettel-Regen | 46.8 |
| [`lange_liste`](vorschau/advent/lange_liste_64x16_vorschau.gif) | Advent | Die lange Liste | 58.2 |
| [`rentier_abschlepp`](vorschau/advent/rentier_abschlepp_64x16_vorschau.gif) | Advent | Abschleppdienst Rentier | 59.7 |
| [`sterne_aufhaengen`](vorschau/advent/sterne_aufhaengen_64x16_vorschau.gif) | Advent | Wer hängt die Sterne auf? | 35.5 |
| [`gloeckner`](vorschau/advent/gloeckner_64x16_vorschau.gif) | Advent | Der Wichtel-Klöppel | 46.1 |
| [`schneemann_besuch`](vorschau/advent/schneemann_besuch_64x16_vorschau.gif) | Advent | Zu Besuch am Kamin | 45.0 |
| [`robbe_ball`](vorschau/winter/robbe_ball_64x16_vorschau.gif) | Winter | Die Ballkünstlerin | 53.6 |
| [`spatzen_plustern`](vorschau/winter/spatzen_plustern_64x16_vorschau.gif) | Winter | Aufgeplustert | 56.9 |
| [`pinguin_kette`](vorschau/winter/pinguin_kette_64x16_vorschau.gif) | Winter | Wer traut sich? | 52.2 |
| [`schwan_landung`](vorschau/winter/schwan_landung_64x16_vorschau.gif) | Winter | Landung auf dem Eis | 42.9 |
| [`hase_haken`](vorschau/winter/hase_haken_64x16_vorschau.gif) | Winter | Der Haken | 42.4 |
| [`scholle_kippt`](vorschau/winter/scholle_kippt_64x16_vorschau.gif) | Winter | Die kippelige Scholle | 47.7 |
| [`hund_buddelt`](vorschau/winter/hund_buddelt_64x16_vorschau.gif) | Winter | Der Sommerball | 43.0 |
| [`mond_heulen`](vorschau/winter/mond_heulen_64x16_vorschau.gif) | Winter | Antwort vom Hügel | 55.2 |
| [`baerchen_nachmachen`](vorschau/winter/baerchen_nachmachen_64x16_vorschau.gif) | Winter | Genau wie Mama | 34.8 |
| [`heuler_mama`](vorschau/winter/heuler_mama_64x16_vorschau.gif) | Winter | Warten am Eisloch | 36.1 |
| [`pflughaufen`](vorschau/winter/pflughaufen_64x16_vorschau.gif) | Winter | Der Riesenhaufen | 74.2 |
| [`auto_schieben`](vorschau/winter/auto_schieben_64x16_vorschau.gif) | Winter | Alle schieben | 71.0 |
| [`drache_taut`](vorschau/winter/drache_taut_64x16_vorschau.gif) | Winter | Streudienst Drache | 52.8 |
| [`schlittenzug`](vorschau/winter/schlittenzug_64x16_vorschau.gif) | Winter | Der Schlittenzug | 68.6 |
| [`gipfelglueck`](vorschau/winter/gipfelglueck_64x16_vorschau.gif) | Winter | Über dem Nebelmeer | 58.7 |
| [`tierbaum`](vorschau/advent/tierbaum_64x16_vorschau.gif) | Advent | Ein Baum für die Tiere | 48.0 |
| [`eisbaer_muetze`](vorschau/advent/eisbaer_muetze_64x16_vorschau.gif) | Advent | Der Eisbär mit Mütze | 36.7 |
| [`wm_eislauf`](vorschau/advent/wm_eislauf_64x16_vorschau.gif) | Advent | Pirouette mit Plumps | 56.4 |
| [`maeusebaum`](vorschau/advent/maeusebaum_64x16_vorschau.gif) | Advent | Der Mäuse-Christbaum | 44.9 |
| [`nuss_schmuck`](vorschau/advent/nuss_schmuck_64x16_vorschau.gif) | Advent | Der Nussdieb | 44.5 |
| [`rentierstall`](vorschau/advent/rentierstall_64x16_vorschau.gif) | Advent | Der Schnarcher | 55.5 |
| [`baum_tanzt`](vorschau/advent/baum_tanzt_64x16_vorschau.gif) | Advent | Der tanzende Christbaum | 66.0 |
| [`muensterturm`](vorschau/heimat/muensterturm_64x16_vorschau.gif) | Winter | Der Münsterturm | 61.4 |
| [`fasnet_abstauben`](vorschau/heimat/fasnet_abstauben_64x16_vorschau.gif) | Winter | Das Häs wird abgestaubt | 51.6 |
| [`ravennaschlucht`](vorschau/heimat/ravennaschlucht_64x16_vorschau.gif) | Winter | Weihnachtsmarkt in der Schlucht | 70.9 |
| [`vesperbrett`](vorschau/heimat/vesperbrett_64x16_vorschau.gif) | Winter | Das Vesperbrett | 49.7 |
| [`hirschsprung`](vorschau/heimat/hirschsprung_64x16_vorschau.gif) | Winter | Der Hirschsprung | 42.9 |
| [`badnerlied`](vorschau/heimat/badnerlied_64x16_vorschau.gif) | Winter | Das Badnerlied | 61.9 |
| [`christbaum_schlagen`](vorschau/heimat/christbaum_schlagen_64x16_vorschau.gif) | Winter | Den Christbaum selbst schlagen | 71.7 |
| [`kastelburg`](vorschau/heimat/kastelburg_64x16_vorschau.gif) | Winter | Fackelzug zur Burgruine | 61.7 |
| [`kandelhexe`](vorschau/heimat/kandelhexe_64x16_vorschau.gif) | Winter | Die Hexe über dem Kandel | 60.2 |
| [`edelsteinschleifer`](vorschau/heimat/edelsteinschleifer_64x16_vorschau.gif) | Winter | Der Edelsteinschleifer | 42.0 |
| [`elztalbahn`](vorschau/heimat/elztalbahn_64x16_vorschau.gif) | Winter | Der Zug im Tal | 54.5 |
| [`elz_enten`](vorschau/heimat/elz_enten_64x16_vorschau.gif) | Winter | Enten auf dem Fluss | 40.9 |
| [`raureif`](vorschau/winter/raureif_64x16_vorschau.gif) | Winter | Raureif wächst über Nacht, ein Rotkehlchen schüttelt ihn ab | 51.8 |
| [`baer_winterschlaf`](vorschau/winter/baer_winterschlaf_64x16_vorschau.gif) | Winter | Der Bär wirft den Wecker aus der Höhle und schläft weiter | 69.2 |
| [`schneemann_urlaub`](vorschau/winter/schneemann_urlaub_64x16_vorschau.gif) | Winter | Der Schneemann fährt im Kühlwagen an den Strand | 39.3 |
| [`schindelmacher`](vorschau/winter/schindelmacher_64x16_vorschau.gif) | Winter | Schindeln spalten und das Dach decken, bevor der Schnee kommt | 71.4 |
| [`smarthome_licht`](vorschau/advent/smarthome_licht_64x16_vorschau.gif) | Silvester | Die Lichterkette per App blinkt um Mitternacht falsch | 61.0 |
| [`mitternachtskuss`](vorschau/silvester/mitternachtskuss_64x16_vorschau.gif) | Silvester | Zwei Schneemänner küssen sich, die Möhrennasen fliegen | 53.0 |
| [`weihnachtsschnee`](vorschau/weihnachten/weihnachtsschnee_64x16_vorschau.gif) | Weihnachten | Am ersten Feiertag fällt endlich Schnee, die Kinder tanzen | 73.8 |
| [`schneemann_wunderkerze`](vorschau/silvester/schneemann_wunderkerze_64x16_vorschau.gif) | Silvester | Die Wunderkerze brennt herunter, die Möhrennase taut | 51.2 |
| [`feuerwerk_eis`](vorschau/silvester/feuerwerk_eis_64x16_vorschau.gif) | Silvester | Schlittschuhlaufen um Mitternacht, das Feuerwerk spiegelt sich im Eis | 68.0 |
| [`tischbombe`](vorschau/silvester/tischbombe_64x16_vorschau.gif) | Silvester | Die Tischbombe knallt, alle tragen Hütchen – auch die Katze | 66.2 |
| [`silvesterschnee`](vorschau/silvester/silvesterschnee_64x16_vorschau.gif) | Silvester | Um Mitternacht beginnt es zu schneien, das Feuerwerk leuchtet durch die Flocken | 68.9 |
| [`neujahrskonzert`](vorschau/silvester/neujahrskonzert_64x16_vorschau.gif) | Silvester | Die Familie klatscht beim Neujahrskonzert im Takt, der Hund wedelt | 74.9 |
| [`letzte_sonne`](vorschau/silvester/letzte_sonne_64x16_vorschau.gif) | Silvester | Die letzte Sonne des Jahres sinkt hinter die Berge | 10.9 |
| [`raketenkiste`](vorschau/silvester/raketenkiste_64x16_vorschau.gif) | Silvester | Opa stolpert mit der Raketenkiste, der Hund apportiert die Raketen | 48.6 |
| [`nordlicht_neujahr`](vorschau/silvester/nordlicht_neujahr_64x16_vorschau.gif) | Silvester | Eisbären sehen Nordlicht und Feuerwerk zugleich | 73.4 |
| [`wunderkerzen_welle`](vorschau/silvester/wunderkerzen_welle_64x16_vorschau.gif) | Silvester | Eine Funkenwelle läuft durch die Reihe der Wunderkerzen | 61.4 |
| [`boeller_faehnchen`](vorschau/silvester/boeller_faehnchen_64x16_vorschau.gif) | Silvester | Der größte Kracher der Straße – heraus kommt ein Fähnchen | 63.6 |
| [`jahreskerze`](vorschau/silvester/jahreskerze_64x16_vorschau.gif) | Silvester | Die Kerze des alten Jahres geht aus, die fürs neue Jahr an | 65.5 |
| [`schneewipfel`](vorschau/winter/schneewipfel_64x16_vorschau.gif) | Winter | Das Eichhörnchen springt, der Schnee fällt auf den Fuchs | 72.4 |
| [`baum_schuetteln`](vorschau/winter/baum_schuetteln_64x16_vorschau.gif) | Winter | Das Kind schüttelt den Baum, der Schnee landet auf Papa | 48.1 |
| [`vogeltraenke`](vorschau/winter/vogeltraenke_64x16_vorschau.gif) | Winter | Der Spatz will baden und schlittert über die gefrorene Tränke | 53.2 |
| [`welpe_versinkt`](vorschau/winter/welpe_versinkt_64x16_vorschau.gif) | Winter | Der Welpe springt in den Schneehaufen, nur der Schwanz wedelt | 35.4 |
| [`eishockey_teich`](vorschau/winter/eishockey_teich_64x16_vorschau.gif) | Winter | Eishockey auf dem Teich, der Hund holt den Puck | 40.2 |
| [`hase_schneehoehle`](vorschau/winter/hase_schneehoehle_64x16_vorschau.gif) | Winter | Der Hase gräbt eine Schneehöhle, der Fuchs zieht vorbei | 39.8 |
| [`hundegespann`](vorschau/winter/hundegespann_64x16_vorschau.gif) | Winter | Das Hundegespann startet, der Fahrer fällt hinten herunter | 46.4 |
| [`schneemann_schatten`](vorschau/winter/schneemann_schatten_64x16_vorschau.gif) | Winter | Der Schneemann hüpft vor der Sonne in den Schatten | 43.7 |
| [`rehkitz_spiel`](vorschau/winter/rehkitz_spiel_64x16_vorschau.gif) | Winter | Zwei junge Rehe tollen im Schnee, bis die Mutter ruft | 57.0 |
| [`schneemann_hut`](vorschau/winter/schneemann_hut_64x16_vorschau.gif) | Winter | Der Wind weht dem Schneemann den Hut auf den Hund | 42.3 |
| [`wichtel_kufen`](vorschau/advent/wichtel_kufen_64x16_vorschau.gif) | Advent | Frisch gewachst saust der Schlitten ohne den Weihnachtsmann davon | 54.2 |
| [`nikolaus_opa`](vorschau/advent/nikolaus_opa_64x16_vorschau.gif) | Advent | Der Nikolaus verliert den Bart, das Kind erkennt Opa | 65.7 |
| [`sterne_putzen`](vorschau/advent/sterne_putzen_64x16_vorschau.gif) | Advent | Ein Engel poliert die Sterne, der letzte funkelt am hellsten | 31.5 |
| [`zapfenwichtel`](vorschau/advent/zapfenwichtel_64x16_vorschau.gif) | Advent | Ein gebastelter Zapfenwichtel wird lebendig und hüpft davon | 67.4 |
| [`schneeflocke_einzeln`](vorschau/advent/schneeflocke_einzeln_64x16_vorschau.gif) | Advent | Eine einzelne Schneeflocke landet auf der Nase des Kindes | 30.8 |
| [`adventskranz_wind`](vorschau/advent/adventskranz_wind_64x16_vorschau.gif) | Advent | Der Wind bläst die Adventskerzen aus, dann pustet die Katze | 59.8 |
| [`pyramide_hebt_ab`](vorschau/advent/pyramide_hebt_ab_64x16_vorschau.gif) | Advent | Die Weihnachtspyramide dreht so schnell, dass sie abhebt | 66.4 |
| [`pfotenkeks`](vorschau/advent/pfotenkeks_64x16_vorschau.gif) | Advent | Die Katze läuft über den Teig, der schönste Keks hat eine Pfote | 54.9 |
| [`sack_zu_schwer`](vorschau/advent/sack_zu_schwer_64x16_vorschau.gif) | Advent | Der Sack ist zu schwer und hebt alle Helfer mit in die Luft | 54.7 |
| [`kerzenrennen`](vorschau/advent/kerzenrennen_64x16_vorschau.gif) | Advent | Vier Kerzen brennen um die Wette, die kleinste hält am längsten | 22.1 |
| [`vogelscheuche`](vorschau/winter/vogelscheuche_64x16_vorschau.gif) | Winter | Die Vogelscheuche bekommt eine Mütze, drei Krähen setzen sich drauf | 41.3 |
| [`rauchtiere`](vorschau/winter/rauchtiere_64x16_vorschau.gif) | Winter | Der Rauch aus dem Schornstein wird zu Hase, Fisch und Vogel | 42.8 |
| [`fuchs_eingerollt`](vorschau/winter/fuchs_eingerollt_64x16_vorschau.gif) | Winter | Der Fuchs rollt sich ein und wird langsam eingeschneit | 41.8 |
| [`schattenspiel`](vorschau/winter/schattenspiel_64x16_vorschau.gif) | Winter | Im Kerzenschein tanzen Hase, Vogel und Hund als Schatten | 43.7 |
| [`bergecho`](vorschau/winter/bergecho_64x16_vorschau.gif) | Winter | Das Echo kommt zweimal zurück, beim dritten Mal ruft ein Steinbock | 49.9 |
| [`marshmallows`](vorschau/winter/marshmallows_64x16_vorschau.gif) | Winter | Ein Marshmallow fängt Feuer und schmeckt trotzdem am besten | 59.7 |
| [`dick_eingepackt`](vorschau/winter/dick_eingepackt_64x16_vorschau.gif) | Winter | Das dick eingepackte Kind kullert den Hang hinunter | 31.9 |
| [`katze_fenster`](vorschau/winter/katze_fenster_64x16_vorschau.gif) | Winter | Die Katze tatzt am Fenster nach den Schneeflocken draußen | 62.5 |
| [`hamster_backen`](vorschau/winter/hamster_backen_64x16_vorschau.gif) | Winter | Die Maus stopft die Backen so voll, dass sie nicht ins Loch passt | 30.3 |
| [`feuerwerk_see`](vorschau/silvester/feuerwerk_see_64x16_vorschau.gif) | Silvester | Das Feuerwerk spiegelt sich im See, die Ente schaut hin und her | 26.2 |
| [`zeiger_schieben`](vorschau/silvester/zeiger_schieben_64x16_vorschau.gif) | Silvester | Das Kind schiebt die Uhr vor, Opa schiebt zurück, dann ist zwölf | 63.6 |
| [`himmelsschrift`](vorschau/silvester/himmelsschrift_64x16_vorschau.gif) | Silvester | Raketen schreiben „Prosit“ in Funken an den Himmel | 40.1 |
| [`partyhuetchen`](vorschau/silvester/partyhuetchen_64x16_vorschau.gif) | Silvester | Alle tragen Partyhütchen, der Hund frisst seines auf | 60.7 |
| [`neujahrspost`](vorschau/silvester/neujahrspost_64x16_vorschau.gif) | Silvester | Eine Taube bringt eine Neujahrskarte mit Herz und Klee | 57.7 |
| [`wunderkerzen_herz`](vorschau/silvester/wunderkerzen_herz_64x16_vorschau.gif) | Silvester | Zwei Kinder malen mit Wunderkerzen ein Herz in die Nacht | 57.9 |
| [`jahreszeiten_rueckblick`](vorschau/silvester/jahreszeiten_rueckblick_64x16_vorschau.gif) | Silvester | Die vier Jahreszeiten ziehen noch einmal am Fenster vorbei | 69.1 |
| [`maus_rakete`](vorschau/silvester/maus_rakete_64x16_vorschau.gif) | Silvester | Die Maus zählt den Countdown für ihre winzige Rakete | 31.0 |
| [`eisbaer_feuerwerk`](vorschau/silvester/eisbaer_feuerwerk_64x16_vorschau.gif) | Silvester | Eisbärin und Junges sehen ein Feuerwerk über dem Packeis | 48.3 |
| [`geschenk_lasso`](vorschau/advent/geschenk_lasso_64x16_vorschau.gif) | Advent | Ein Geschenk läuft davon, der Wichtel fängt es mit dem Lasso | 40.1 |
| [`wolkenbus`](vorschau/advent/wolkenbus_64x16_vorschau.gif) | Advent | Zwei Engel steigen an der Wolkenhaltestelle in den Wolkenbus | 32.9 |
| [`wichtel_inventur`](vorschau/advent/wichtel_inventur_64x16_vorschau.gif) | Advent | Bei der Inventur fehlt immer ein Teddy, er versteckt sich hinterm Regal | 48.2 |
| [`flaschenpost`](vorschau/advent/flaschenpost_64x16_vorschau.gif) | Advent | Eine Robbe bringt die Wunschzettel-Flaschenpost zum Nordpol | 29.2 |
| [`waldchor`](vorschau/advent/waldchor_64x16_vorschau.gif) | Advent | Die Waldtiere singen an der Laterne, der Uhu gibt den Ton an | 74.1 |
| [`holzhacken`](vorschau/winter/holzhacken_64x16_vorschau.gif) | Winter | Opa hackt Holz, der Hund bringt jedes Scheit zurück | 40.3 |
| [`dosenwerfen`](vorschau/winter/dosenwerfen_64x16_vorschau.gif) | Winter | Schneebälle auf den Dosenturm, der letzte trifft den Schneemann | 47.5 |
| [`schirm_schnee`](vorschau/winter/schirm_schnee_64x16_vorschau.gif) | Winter | Auf dem Regenschirm türmt sich Schnee, bis er zuklappt | 46.3 |
| [`schneemann_wettbau`](vorschau/winter/schneemann_wettbau_64x16_vorschau.gif) | Winter | Ein riesiger und ein winziger Schneemann im Wettbau | 42.0 |
| [`zaunkoenig`](vorschau/winter/zaunkoenig_64x16_vorschau.gif) | Winter | Der Zaunkönig singt so laut, dass der Schnee vom Zaun rieselt | 27.1 |
| [`nachtzug`](vorschau/winter/nachtzug_64x16_vorschau.gif) | Winter | Der Nachtzug fährt durch den Schnee, ein Kind winkt | 39.5 |
| [`thermoskanne`](vorschau/winter/thermoskanne_64x16_vorschau.gif) | Winter | Rast mit Tee, ein Eichhörnchen wärmt sich am Becher | 46.2 |
| [`ast_balance`](vorschau/winter/ast_balance_64x16_vorschau.gif) | Winter | Die Katze balanciert über den Ast, der Schnee fällt auf den Hund | 41.8 |
| [`bagger_schnee`](vorschau/winter/bagger_schnee_64x16_vorschau.gif) | Winter | der Schneepflug schiebt einen Haufen zusammen, die Kinder bauen daraus eine Burg mit Fahne | 41.0 |
| [`baumhaus`](vorschau/winter/baumhaus_64x16_vorschau.gif) | Winter | aus dem Baumhaus mit Laterne kommt ein Korb mit Keksen am Seil herunter | 42.0 |
| [`fontaene`](vorschau/silvester/fontaene_64x16_vorschau.gif) | Silvester | drei Kinder tanzen im Kreis um eine sprühende Feuerwerksfontäne | 52.6 |
| [`hufeisen`](vorschau/silvester/hufeisen_64x16_vorschau.gif) | Silvester | das Pferd verliert ein Hufeisen, das Kind hängt es als Glücksbringer über die Stalltür | 41.1 |
| [`linsensuppe`](vorschau/silvester/linsensuppe_64x16_vorschau.gif) | Silvester | jede Linse im Löffel wird zum Taler, neben dem Teller wächst ein goldener Stapel | 39.0 |
| [`schneeball_mitternacht`](vorschau/silvester/schneeball_mitternacht_64x16_vorschau.gif) | Silvester | um Mitternacht werfen die Kinder Schneebälle hoch, die wie Feuerwerk platzen | 51.5 |
| [`knicklichter`](vorschau/silvester/knicklichter_64x16_vorschau.gif) | Silvester | drei Kinder knicken Leuchtstäbe, die bunt aufleuchten, und tanzen hüpfend mit schwingenden Lichtern | 53.0 |
| [`wolke_im_weg`](vorschau/silvester/wolke_im_weg_64x16_vorschau.gif) | Silvester | eine Wolke verschluckt das Feuerwerk, der Wind pustet sie weg, gerade rechtzeitig zum größten Feuerwerk | 69.3 |
| [`kuchen_wunderkerze`](vorschau/silvester/kuchen_wunderkerze_64x16_vorschau.gif) | Silvester | auf der Silvestertorte sprühen Wunderkerzen, der Kater schaut gebannt zu und tappt nach einem Funken | 43.3 |
| [`kuckuck_mitternacht`](vorschau/silvester/kuckuck_mitternacht_64x16_vorschau.gif) | Silvester | die Kuckucksuhr schlägt Mitternacht, beim letzten Ruf trägt der Kuckuck ein Partyhütchen und wirft Konfetti | 59.8 |
| [`glueckspfennig`](vorschau/silvester/glueckspfennig_64x16_vorschau.gif) | Silvester | ein Rabe schnappt dem Kind den Glückspfennig weg, krächzt vor Freude und lässt ihn zurück in seine Hände fallen | 31.8 |
| [`feuerkorb`](vorschau/silvester/feuerkorb_64x16_vorschau.gif) | Silvester | Nachbarn stehen am Feuerkorb, der Hund wärmt sich davor, bis ihn ein Funke an der Nase kitzelt | 68.1 |
| [`sternputzer`](vorschau/advent/sternputzer_64x16_vorschau.gif) | Advent | ein Engel poliert die Sterne, der größte wird so blank, dass er davonhüpft | 36.1 |
| [`rentier_niesen`](vorschau/advent/rentier_niesen_64x16_vorschau.gif) | Advent | das Rentier niest beim Abflug, die Geschenke purzeln in den Schnee und ein Wichtel wirft sie zurück | 52.2 |
| [`krippe_schaf`](vorschau/advent/krippe_schaf_64x16_vorschau.gif) | Advent | Schaf läuft der Krippe davon und schläft am Ende unterm Stern | 44.1 |
| [`rutschkette`](vorschau/winter/rutschkette_64x16_vorschau.gif) | Winter | Eisbär rutscht den Hang hinunter, zwei Pinguine landen auf ihm | 52.8 |
| [`spatzenkugel`](vorschau/winter/spatzenkugel_64x16_vorschau.gif) | Winter | ein frierender Spatz plustert sich zur Federkugel auf, kullert vom Ast in die Schneewehe und fliegt zurück | 46.2 |
| [`schattenspender`](vorschau/winter/schattenspender_64x16_vorschau.gif) | Winter | die Sonne bringt den Schneemann zum Tropfen, bis ihm ein Kind einen Schirm als Schatten hält | 45.3 |
| [`schneewehe_welpe`](vorschau/winter/schneewehe_welpe_64x16_vorschau.gif) | Winter | der Welpe macht dem Husky das Wälzen nach, springt in die Schneewehe und verschwindet darin | 58.9 |
| [`eisloch_otter`](vorschau/winter/eisloch_otter_64x16_vorschau.gif) | Winter | der Eisvogel wartet am Eisloch, doch der Otter schnappt ihm den springenden Fisch weg | 39.9 |
| [`spuren_im_kreis`](vorschau/winter/spuren_im_kreis_64x16_vorschau.gif) | Winter | das Kind folgt Fußspuren bis zur Tanne und merkt, dass es die eigenen sind | 38.3 |
| [`hund_rodelt`](vorschau/winter/hund_rodelt_64x16_vorschau.gif) | Winter | der Hund zieht den Schlitten den Hang hinauf und rodelt dann selbst am verdutzten Kind vorbei | 62.1 |
| [`zickzackrakete`](vorschau/silvester/zickzackrakete_64x16_vorschau.gif) | Silvester | eine Rakete fliegt im Zickzack in den Schneehaufen und zischt als Schneefontäne wieder heraus | 52.5 |
| [`sprung_ins_neue_jahr`](vorschau/silvester/sprung_ins_neue_jahr_64x16_vorschau.gif) | Silvester | um Mitternacht springen alle von der Bank ins neue Jahr, nur der Hund zu spät | 75.6 |
| [`funkenschnee`](vorschau/silvester/funkenschnee_64x16_vorschau.gif) | Silvester | eine Rakete platzt in Schneeflocken, die auf die staunenden Kinder rieseln | 47.3 |
| [`katze_luftschlange`](vorschau/silvester/katze_luftschlange_64x16_vorschau.gif) | Silvester | die Katze jagt eine Luftschlange und sitzt am Ende eingewickelt wie ein Geschenk da | 35.0 |
| [`schneemann_zylinder`](vorschau/silvester/schneemann_zylinder_64x16_vorschau.gif) | Silvester | Schneemann bekommt Zylinder und Wunderkerze und lüftet zum Feuerwerk den Hut | 62.7 |
| [`wunderkerzenherz`](vorschau/silvester/wunderkerzenherz_64x16_vorschau.gif) | Silvester | zwei Kinder malen mit Wunderkerzen ein Herz, das pochend in der Luft stehen bleibt | 58.8 |
| [`uhr_vorgestellt`](vorschau/silvester/uhr_vorgestellt_64x16_vorschau.gif) | Silvester | Opa stellt heimlich die Uhr vor, die Kinder feiern zu früh und gehen glücklich ins Bett | 62.8 |
| [`kleeblatt_jagd`](vorschau/silvester/kleeblatt_jagd_64x16_vorschau.gif) | Silvester | Hund und Kind jagen einem Glücksklee nach, doch das Schwein frisst ihn | 67.7 |
| [`ohren_zuhalten`](vorschau/silvester/ohren_zuhalten_64x16_vorschau.gif) | Silvester | das große Rentier legt dem erschrockenen Kleinen beim Feuerwerk das Geweih über die Ohren | 54.1 |
| [`rodeln_feuerwerk`](vorschau/silvester/rodeln_feuerwerk_64x16_vorschau.gif) | Silvester | zwei Kinder rodeln unterm Feuerwerk, fliegen über eine Schanze und landen im Schneehaufen | 62.7 |
| [`pudel_luki`](vorschau/winter/pudel_luki_64x16_vorschau.gif) | Winter | schwarzer Pudel Luki fängt einen Schneeball, springt in eine Schneewehe, schüttelt sein Frauchen mit türkiser Mütze nass und lässt sich kraulen | 68.7 |
| [`sternhebe`](vorschau/advent/sternhebe_64x16_vorschau.gif) | Advent | der Wichtel reitet auf dem Rentier zum Baum und setzt den Stern auf die Spitze | 69.7 |
| [`engel_wecker`](vorschau/advent/engel_wecker_64x16_vorschau.gif) | Advent | ein Stern hüpft dem schlafenden Engel auf der Mondsichel auf den Kopf, und er singt los | 36.7 |
| [`schlittenschub`](vorschau/advent/schlittenschub_64x16_vorschau.gif) | Advent | Wichtel und Kinder schieben den festgefahrenen Schlitten an, er fliegt los, und sie purzeln in den Schnee | 65.0 |
| [`pinguinkegeln`](vorschau/winter/pinguinkegeln_64x16_vorschau.gif) | Winter | die Robbe rollt einen Schneeball, drei Pinguine fallen wie Kegel um und jubeln | 45.9 |
| [`schwan_schlittert`](vorschau/winter/schwan_schlittert_64x16_vorschau.gif) | Winter | der Schwan landet auf dem zugefrorenen Teich und schlittert in den Schneehaufen | 38.9 |
| [`flockenfang_husky`](vorschau/winter/flockenfang_husky_64x16_vorschau.gif) | Winter | der Husky schnappt nach Schneeflocken, fängt eine und schaut verdutzt ins leere Maul | 35.6 |
| [`schneekugel_rollt`](vorschau/winter/schneekugel_rollt_64x16_vorschau.gif) | Winter | zwei Kinder rollen eine Schneekugel, die größer wird als sie und allein den Hang hinabrollt | 41.7 |
| [`otterzug`](vorschau/winter/otterzug_64x16_vorschau.gif) | Winter | drei Otter rutschen wie ein Zug den Hang hinab und schieben den steckengebliebenen an | 48.3 |
| [`spatz_hut`](vorschau/winter/spatz_hut_64x16_vorschau.gif) | Winter | ein Spatz sitzt auf der Mütze des Wanderers, der ihn überall sucht, nur nicht auf dem eigenen Kopf | 44.9 |
| [`luchs_schwanzmaus`](vorschau/winter/luchs_schwanzmaus_64x16_vorschau.gif) | Winter | der Luchs folgt einer Mausspur, die Maus reitet die ganze Zeit auf seinem Rücken | 53.8 |
| [`schafe_wachbleiben`](vorschau/silvester/schafe_wachbleiben_64x16_vorschau.gif) | Silvester | die Schafe nicken vor Mitternacht nacheinander ein, das Feuerwerk weckt alle | 60.4 |
| [`glocke_weckt`](vorschau/silvester/glocke_weckt_64x16_vorschau.gif) | Silvester | Opa läutet die Glocke, die eingeschlafenen Kinder springen jubelnd ins neue Jahr | 72.4 |
| [`funkenfaenger`](vorschau/silvester/funkenfaenger_64x16_vorschau.gif) | Silvester | der Kater schlägt mit der Tatze nach den Funken der Wunderkerze und fängt doch keinen | 49.3 |
| [`luftschlangenschal`](vorschau/silvester/luftschlangenschal_64x16_vorschau.gif) | Silvester | der Wichtel wirft eine Luftschlange, sie wird dem Schneemann zum bunten Schal | 54.1 |
| [`laolapinguine`](vorschau/silvester/laolapinguine_64x16_vorschau.gif) | Silvester | die Pinguine machen unter dem Feuerwerk eine Welle, nur der letzte verschläft sie | 62.1 |
| [`drachenfeuerwerk`](vorschau/silvester/drachenfeuerwerk_64x16_vorschau.gif) | Silvester | der kleine Drache pustet erst nur Rauch, dann einen bunten Feuerwerksstern | 56.1 |
| [`konfettischuettler`](vorschau/silvester/konfettischuettler_64x16_vorschau.gif) | Silvester | der Hund wird von Konfetti getroffen, schüttelt sich, und Katze und Schneemann sind bunt | 73.6 |
| [`hasensprung_feuerwerk`](vorschau/silvester/hasensprung_feuerwerk_64x16_vorschau.gif) | Silvester | der Hase springt bei jeder Rakete hoch, beim großen Knall am höchsten | 38.9 |
| [`verschlafener_waechter`](vorschau/silvester/verschlafener_waechter_64x16_vorschau.gif) | Silvester | der Nachtwächter verschläft Mitternacht, das Feuerwerk weckt ihn, und er läutet hastig | 66.9 |
| [`waldtiere_feuerwerk`](vorschau/silvester/waldtiere_feuerwerk_64x16_vorschau.gif) | Silvester | Reh, Fuchs und Hase schauen vom Hügel dem Feuerwerk zu | 73.8 |
| [`engel_feierabend`](vorschau/weihnachten/engel_feierabend_64x16_vorschau.gif) | Weihnachten | Drei müde Engel schlafen auf einer Wolke, einer schnarcht Sternchen | 45.9 |
| [`krippenbesuch`](vorschau/weihnachten/krippenbesuch_64x16_vorschau.gif) | Weihnachten | Hase, Fuchs und Schaf legen sich friedlich zur Krippe | 61.2 |
| [`schneemann_moehre`](vorschau/weihnachten/schneemann_moehre_64x16_vorschau.gif) | Weihnachten | Das Geschenk für den Schneemann: eine prächtige neue Möhre | 43.9 |
| [`neue_ski`](vorschau/weihnachten/neue_ski_64x16_vorschau.gif) | Weihnachten | Die neuen Ski: zwei Meter vor, zwei zurück, dann zieht der Hund | 42.4 |
| [`schlitten_einweihen`](vorschau/weihnachten/schlitten_einweihen_64x16_vorschau.gif) | Weihnachten | Papa weiht den Schlitten ein und landet im Schneehaufen | 63.3 |
| [`verdauungsspaziergang`](vorschau/weihnachten/verdauungsspaziergang_64x16_vorschau.gif) | Weihnachten | Der Hund zieht die Familie durch den Wald, Opa trottet hinterher | 73.1 |
| [`katze_schleife`](vorschau/weihnachten/katze_schleife_64x16_vorschau.gif) | Weihnachten | Die Katze wickelt sich ins Geschenkband und wird selbst zum Paket | 48.2 |
| [`bratenduft`](vorschau/weihnachten/bratenduft_64x16_vorschau.gif) | Weihnachten | Hund und Katze schweben dem Bratenduft nach in die Küche | 53.9 |
| [`strickpullis`](vorschau/weihnachten/strickpullis_64x16_vorschau.gif) | Weihnachten | Omas Strickpullis für alle – auch für den Hund | 66.3 |
| [`teddy_adoptiert`](vorschau/weihnachten/teddy_adoptiert_64x16_vorschau.gif) | Weihnachten | Der Hund holt sich den neuen Teddy ins Körbchen | 74.7 |
| [`opa_eisenbahn`](vorschau/weihnachten/opa_eisenbahn_64x16_vorschau.gif) | Weihnachten | Opa spielt nachts heimlich mit der Eisenbahn, bis das Licht angeht | 48.8 |
| [`lebendiger_advent`](vorschau/advent/lebendiger_advent_64x16_vorschau.gif) | Advent | Jeden Abend leuchtet ein Fenster mehr, die Nachbarn singen | 67.5 |
| [`geschenk_im_geschenk`](vorschau/weihnachten/geschenk_im_geschenk_64x16_vorschau.gif) | Weihnachten | Im Geschenk steckt ein Geschenk, ganz innen ein Bonbon | 48.5 |
| [`brille_auf_dem_kopf`](vorschau/weihnachten/brille_auf_dem_kopf_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann sucht die Brille auf seinem Kopf | 62.9 |
| [`komet_stall`](vorschau/weihnachten/komet_stall_64x16_vorschau.gif) | Weihnachten | Ein Komet bleibt über dem Stall stehen, die Hirten folgen | 45.8 |
| [`baumspitze_engel`](vorschau/weihnachten/baumspitze_engel_64x16_vorschau.gif) | Weihnachten | Die Baumspitze fehlt, ein echter Engel setzt sich oben drauf | 75.6 |
| [`schlittenstau`](vorschau/weihnachten/schlittenstau_64x16_vorschau.gif) | Weihnachten | Stau der Schlitten über den Dächern, ein Engel regelt den Verkehr | 61.0 |
| [`gelaenderrutsche`](vorschau/weihnachten/gelaenderrutsche_64x16_vorschau.gif) | Weihnachten | Ein Wichtel rutscht das Treppengeländer hinunter in die Geschenke | 60.7 |
| [`eule_im_baum`](vorschau/weihnachten/eule_im_baum_64x16_vorschau.gif) | Weihnachten | Eine Eule setzt sich als Schmuck in den Christbaum | 60.4 |
| [`geschenk_fallschirm`](vorschau/weihnachten/geschenk_fallschirm_64x16_vorschau.gif) | Weihnachten | Geschenke schweben am Fallschirm in die Schornsteine | 46.2 |
| [`lichterboot`](vorschau/advent/lichterboot_64x16_vorschau.gif) | Advent | Ein Boot mit Lichterkette gleitet über den dunklen See | 33.1 |
| [`adventskerze_maus`](vorschau/weihnachten/adventskerze_maus_64x16_vorschau.gif) | Weihnachten | eine Maus wärmt sich an der Adventskerze, der Kater tut, als schliefe er, und rückt dann mit ans Licht | 51.3 |
| [`wunschzettel_wind`](vorschau/advent/wunschzettel_wind_64x16_vorschau.gif) | Advent | der Wind reißt dem Kind den Wunschzettel weg, ein Rotkehlchen bringt ihn zum Weihnachtsmann | 32.6 |
| [`schneemann_geschenk`](vorschau/weihnachten/schneemann_geschenk_64x16_vorschau.gif) | Weihnachten | die Kinder schenken dem frierenden Schneemann einen Schal, und er strahlt | 46.4 |
| [`lebkuchen_flucht`](vorschau/weihnachten/lebkuchen_flucht_64x16_vorschau.gif) | Weihnachten | Lebkuchenmann flieht vor dem Hund und versteckt sich im Christbaum | 58.6 |
| [`riesenstiefel`](vorschau/weihnachten/riesenstiefel_64x16_vorschau.gif) | Weihnachten | Kind stellt einen Riesenstiefel hin, der Nikolaus klettert selbst hinein | 43.3 |
| [`stiefelbote`](vorschau/weihnachten/stiefelbote_64x16_vorschau.gif) | Weihnachten | der Hund trägt den gefüllten Nikolausstiefel fort und bringt ihn dem Kind zurück | 50.2 |
| [`paketwelpe`](vorschau/weihnachten/paketwelpe_64x16_vorschau.gif) | Weihnachten | ein wackelndes Paket unterm Baum, heraus springt ein Welpe | 62.4 |
| [`baumglocke_katze`](vorschau/weihnachten/baumglocke_katze_64x16_vorschau.gif) | Weihnachten | der Kater klingelt am Baumglöckchen, das Rotkehlchen am Fenster singt zurück | 73.1 |
| [`teddy_waermt`](vorschau/weihnachten/teddy_waermt_64x16_vorschau.gif) | Weihnachten | eine frierende Maus kuschelt sich an den Teddy, der sie zudeckt | 73.6 |
| [`schiefer_stern`](vorschau/weihnachten/schiefer_stern_64x16_vorschau.gif) | Weihnachten | der Wichtel rückt den schiefen Stern immer wieder gerade, bis der schief am hellsten strahlt | 44.2 |
| [`drache_kerze`](vorschau/weihnachten/drache_kerze_64x16_vorschau.gif) | Weihnachten | der kleine Drache haucht die ausgewehte Kerze wieder an und schützt sie vor dem Wind | 40.0 |
| [`luftschlangenseil`](vorschau/silvester/luftschlangenseil_64x16_vorschau.gif) | Silvester | zwei Kinder schwingen eine Luftschlange als Springseil, der Hase hüpft mit und springt beim großen Knall so hoch, dass sie zweimal unter ihm durchschwingt | 71.4 |
| [`pendelkatze`](vorschau/silvester/pendelkatze_64x16_vorschau.gif) | Silvester | die Katze tatzt nach dem Pendel der Standuhr, um Mitternacht schlägt die Uhr los und die Katze springt mit Buckel aufs Sofa | 63.2 |
| [`kinderturm`](vorschau/silvester/kinderturm_64x16_vorschau.gif) | Silvester | das kleine Kind klettert dem großen auf die Schultern, um über die Hecke das Feuerwerk zu sehen, beide kippen in den Schnee und sehen liegend die größte Rakete | 64.0 |
| [`guten_rutsch`](vorschau/silvester/guten_rutsch_64x16_vorschau.gif) | Silvester | um Mitternacht nimmt das Glücksschwein Anlauf und rutscht auf dem Bauch über den zugefrorenen Teich, drüben zischt das Feuerwerk los | 63.3 |
| [`leuchtball`](vorschau/silvester/leuchtball_64x16_vorschau.gif) | Silvester | zwei Kinder werfen sich einen leuchtenden Ball zu, um Mitternacht fliegt er zu hoch und platzt als Feuerwerk | 51.5 |
| [`moehrenrakete`](vorschau/silvester/moehrenrakete_64x16_vorschau.gif) | Silvester | dem Schneemann zischt die Möhrennase wie eine Rakete davon und platzt als goldener Stern, dann fällt eine neue Möhre genau an ihren Platz | 41.6 |
| [`schneemann_rodelt`](vorschau/winter/schneemann_rodelt_64x16_vorschau.gif) | Winter | zwei Kinder setzen den Schneemann auf den Schlitten, er saust allein den Hang hinunter, verliert den Kopf, der hinterherrollt und wieder obenauf hüpft | 58.3 |
| [`geweihfang`](vorschau/winter/geweihfang_64x16_vorschau.gif) | Winter | das Rentier fängt jeden Schneeball des Kindes mit dem Geweih, bis es wie eine verschneite Baumkrone aussieht und sich ein Rotkehlchen hineinsetzt | 47.3 |
| [`huskytauziehen`](vorschau/winter/huskytauziehen_64x16_vorschau.gif) | Winter | zwei Huskys ziehen den Schlitten in entgegengesetzte Richtungen, bis ein Hase über sie hinweghoppelt und beide gemeinsam hinterhersausen | 49.0 |
| [`tiefschnee_hut`](vorschau/winter/tiefschnee_hut_64x16_vorschau.gif) | Winter | der Wanderer sinkt im Tiefschnee Schritt für Schritt ein, bis nur noch seine Mütze wandert, und ein Hase hoppelt leicht obenauf vorbei | 20.8 |
| [`knaeuelsprung`](vorschau/winter/knaeuelsprung_64x16_vorschau.gif) | Winter | der Welpe springt mitten ins Knäuel der schlafenden Huskys, sie stieben auseinander und rollen sich dann mit ihm in der Mitte wieder zusammen | 45.2 |
| [`pflugsurfer`](vorschau/winter/pflugsurfer_64x16_vorschau.gif) | Winter | der Schneepflug schiebt einen Schneeberg vor sich her, auf dem ein Hase wie auf einer Welle reitet und am Ende abspringt | 58.3 |
| [`rehsprung_rodel`](vorschau/winter/rehsprung_rodel_64x16_vorschau.gif) | Winter | ein Reh springt über das rodelnde Kind, das sich staunend umdreht und kopfüber im Schneehaufen landet | 57.3 |
| [`dachlawine_katze`](vorschau/winter/dachlawine_katze_64x16_vorschau.gif) | Winter | die dösende Katze rutscht mit der Dachlawine in den Schneehaufen und schläft einfach weiter | 72.6 |
| [`funkentreppe`](vorschau/silvester/funkentreppe_64x16_vorschau.gif) | Silvester | der Wichtel hüpft über immer höhere Funkensterne bis in die Mondsichel und jubelt | 38.3 |
| [`tunnel_neujahr`](vorschau/silvester/tunnel_neujahr_64x16_vorschau.gif) | Silvester | die verschneite Lok fährt vor Mitternacht in den Tunnel und kommt bunt geschmückt unterm Feuerwerk heraus | 73.0 |
| [`iglu_knall`](vorschau/silvester/iglu_knall_64x16_vorschau.gif) | Silvester | die Iglu-Kuppel fliegt um Mitternacht wie ein Sektkorken ab und die feiernden Pinguine springen heraus | 67.0 |
| [`mitternachtsfrieden`](vorschau/silvester/mitternachtsfrieden_64x16_vorschau.gif) | Silvester | Kater und Maus unterbrechen ihre Jagd und schauen Seite an Seite dem Feuerwerk zu | 42.0 |
| [`geschenkwippe`](vorschau/advent/geschenkwippe_64x16_vorschau.gif) | Advent | ein Wichtel springt auf die Wippe und das Geschenk fliegt in den Sack auf dem Schlitten, beim letzten fliegt der zweite Wichtel gleich mit | 70.0 |
| [`wolkentrampolin`](vorschau/advent/wolkentrampolin_64x16_vorschau.gif) | Advent | der kleine Engel hüpft auf der Wolke immer höher, bis er einen blassen Stern anstupst, der hell aufleuchtet | 40.6 |
| [`stubenrodeln`](vorschau/weihnachten/stubenrodeln_64x16_vorschau.gif) | Weihnachten | das Kind zieht den neuen Schlitten unter dem Baum hervor, der Hund schiebt an, und es saust durch die Stube zur Tür hinaus in den Schnee | 71.4 |
| [`falscher_schneemann`](vorschau/winter/falscher_schneemann_64x16_vorschau.gif) | Winter | das Kind steht still, bis es eingeschneit ist, Opa legt ihm den Schal um, und der falsche Schneemann läuft davon | 56.4 |
| [`drache_niest`](vorschau/winter/drache_niest_64x16_vorschau.gif) | Winter | der kleine Drache niest den Schneemann zur Pfütze und rollt schuldbewusst drei neue Kugeln | 62.0 |
| [`nordlichtwelpe`](vorschau/winter/nordlichtwelpe_64x16_vorschau.gif) | Winter | der Huskywelpe jagt einen grünen Lichtfleck aus dem Nordlicht, springt hinein und wird selbst grün | 42.0 |
| [`walfontaene`](vorschau/winter/walfontaene_64x16_vorschau.gif) | Winter | der Wal bläst den neugierigen Pinguin aus dem Eisloch auf den Eisberg, und schon stellt sich der nächste an | 60.5 |
| [`geweihgarderobe`](vorschau/winter/geweihgarderobe_64x16_vorschau.gif) | Winter | der Wanderer hängt Mütze und Schal an kahle Äste hinter der Schneewehe, doch es ist ein Rentier und trottet damit davon | 41.3 |
| [`schneemann_hundekopf`](vorschau/winter/schneemann_hundekopf_64x16_vorschau.gif) | Winter | der Hund schnappt dem Schneemann den Kopf weg, schubst ihn kaputt und setzt sich dann selbst als Kopf obendrauf | 47.6 |
| [`rentier_bocksprung`](vorschau/advent/rentier_bocksprung_64x16_vorschau.gif) | Advent | zwei Rentiere spielen Bockspringen und landen auf den Ruf des Weihnachtsmanns genau an ihren Plätzen vor dem Schlitten | 59.4 |
| [`sternjongleur`](vorschau/advent/sternjongleur_64x16_vorschau.gif) | Advent | der kleine Engel jongliert mit drei Sternen und fängt den davonsausenden mit einem Hechtsprung wieder ein | 46.3 |
| [`flummi`](vorschau/weihnachten/flummi_64x16_vorschau.gif) | Weihnachten | ein ausgepackter Flummi hüpft durch die Stube, der Hund jagt ihm nach, und zuletzt springt er genau zurück in seine Schachtel | 73.7 |
| [`hase_hilft`](vorschau/winter/hase_hilft_64x16_vorschau.gif) | Winter | der Fuchs steckt kopfüber in der Schneewehe fest, ausgerechnet der Hase zieht ihn am Schwanz heraus, und beide purzeln in den Schnee | 63.5 |
| [`schneebremse`](vorschau/winter/schneebremse_64x16_vorschau.gif) | Winter | das Kind bremst den Schlitten mit den Stiefeln, wird von einer Schneewelle zugedeckt und springt jubelnd aus dem Haufen | 39.2 |
| [`frostblase`](vorschau/winter/frostblase_64x16_vorschau.gif) | Winter | das Kind pustet eine Seifenblase, die zur Eiskugel gefriert, vor den Schneemann rollt und in Flocken zerspringt | 59.5 |
| [`ballonpinguin`](vorschau/silvester/ballonpinguin_64x16_vorschau.gif) | Silvester | das Pinguinkind schwebt mit drei Ballons ins Feuerwerk, die Ballons platzen, und es flattert zurück zu den Großen | 69.4 |
| [`zauberwurf`](vorschau/silvester/zauberwurf_64x16_vorschau.gif) | Silvester | zu jedem Schneeball des Kindes platzt eine Rakete, bis der letzte ihm auf die Mütze fällt | 38.4 |
| [`zylinderzauber`](vorschau/silvester/zylinderzauber_64x16_vorschau.gif) | Silvester | aus dem Zylinder des Zauberers zischt statt des Hasen eine Rakete, erst danach hüpft der Hase heraus und schaut mit zu | 59.6 |
| [`funkenblumen`](vorschau/silvester/funkenblumen_64x16_vorschau.gif) | Silvester | Feuerwerksfunken fallen in den Schnee und treiben aus, am Neujahrsmorgen steht das Kind staunend in einer bunten Blumenwiese | 53.2 |
| [`himmelsmaler`](vorschau/silvester/himmelsmaler_64x16_vorschau.gif) | Silvester | der Engel malt eine Feuerwerksblüte an den Himmel, eine Wolke wischt sie weg, und er malt eine noch größere | 46.8 |
| [`korkenschub`](vorschau/silvester/korkenschub_64x16_vorschau.gif) | Silvester | der Eisbär lässt den Sektkorken knallen und saust vom Rückstoß kreiselnd über das Eis | 46.9 |
| [`zirkuskugel`](vorschau/winter/zirkuskugel_64x16_vorschau.gif) | Winter | der Hund trippelt wie ein Zirkushund auf der wachsenden Schneekugel der Kinder, bis er hinunterpurzelt | 54.5 |
| [`iglu_ohne_tuer`](vorschau/winter/iglu_ohne_tuer_64x16_vorschau.gif) | Winter | der Eisbär mauert sich beim Iglubauen selbst ein, bricht heraus, und die Pinguine ziehen durch das Loch ein | 65.6 |
| [`schneemann_domino`](vorschau/winter/schneemann_domino_64x16_vorschau.gif) | Winter | der Hund stupst den ersten kleinen Schneemann an, alle kippen wie Dominosteine, nur der große bleibt stehen | 64.7 |
| [`kitz_sprung`](vorschau/winter/kitz_sprung_64x16_vorschau.gif) | Winter | das Rehkitz bleibt zweimal auf dem Baumstamm hängen und springt beim dritten Mal sogar über die Mutter | 44.4 |
| [`robbenaufzug`](vorschau/winter/robbenaufzug_64x16_vorschau.gif) | Winter | der kleine Pinguin plumpst immer wieder ins Wasser, bis die Robbe ihn wie ein Aufzug auf die Scholle hebt | 44.4 |
| [`neugieriger_mond`](vorschau/silvester/neugieriger_mond_64x16_vorschau.gif) | Silvester | der Mond sinkt dem Feuerwerk entgegen bis in den Schnee, und drei Kinder schieben ihn zurück an den Himmel | 66.6 |
| [`pinguinraketen`](vorschau/silvester/pinguinraketen_64x16_vorschau.gif) | Silvester | drei Pinguine tauchen ins Eisloch und schießen beim letzten Glockenschlag wie Raketen heraus, genau unters Feuerwerk | 62.4 |
| [`knall_lawine`](vorschau/silvester/knall_lawine_64x16_vorschau.gif) | Silvester | beim großen Knall begräbt die Dachlawine den Schneemann, und die Kinder graben einen doppelt so dicken aus | 75.4 |
| [`raketenslalom`](vorschau/silvester/raketenslalom_64x16_vorschau.gif) | Silvester | die Rentiere ziehen den leeren Schlitten im Zickzack durchs Feuerwerk, und die letzte Rakete wird ihr bunter Schweif | 48.6 |
| [`pinguin_fliegt`](vorschau/winter/pinguin_fliegt_64x16_vorschau.gif) | Winter | der Pinguin rutscht bäuchlings über die Schneekuppe, flattert durch die Luft und landet jubelnd auf dem Kopf des Eisbären | 59.1 |
| [`schneefussball`](vorschau/winter/schneefussball_64x16_vorschau.gif) | Winter | zwei Kinder kicken einen Schneeball, der bei jedem Schuss dicker wird, bis er nicht mehr ins Tor passt und zum Schneemann wird | 45.1 |
| [`lok_schneeschieber`](vorschau/winter/lok_schneeschieber_64x16_vorschau.gif) | Winter | die kleine Lok steckt in der aufgetürmten Schneewehe fest, pfeift, und der Schneeberg zerstiebt in einer Dampfwolke | 44.2 |
| [`astbruch`](vorschau/winter/astbruch_64x16_vorschau.gif) | Winter | der Ast unter dem lauernden Luchs bricht, er plumpst vor das Reh, und beide fliehen in entgegengesetzte Richtungen | 37.1 |
| [`zeigerfahrt`](vorschau/silvester/zeigerfahrt_64x16_vorschau.gif) | Silvester | der Wichtel fährt auf dem Minutenzeiger der Turmuhr bis Mitternacht nach oben und rutscht nach dem Feuerwerk wieder hinunter | 51.2 |
| [`huskyspurt`](vorschau/silvester/huskyspurt_64x16_vorschau.gif) | Silvester | zwei Huskys ziehen das Kind im Schlitten den Hügel hinauf, oben ist das Feuerwerk vorbei, da steigt eine letzte riesige Rakete nur für sie | 67.9 |
| [`turm_huepft`](vorschau/silvester/turm_huepft_64x16_vorschau.gif) | Silvester | der kleine Kirchturm hüpft bei jedem Glockenschlag mit, wirft seine Schneemütze in die Luft und fängt sie beim letzten Schlag wieder auf | 37.9 |
| [`sackhuepfen`](vorschau/advent/sackhuepfen_64x16_vorschau.gif) | Advent | die Wichtel hüpfen in Säcken um die Wette, der Weihnachtsmann überholt mit riesigen Sätzen und plumpst im Ziel kopfüber in den Schnee | 60.6 |
| [`sternangler`](vorschau/advent/sternangler_64x16_vorschau.gif) | Advent | der kleine Engel angelt vom Mond aus einen Stern, der ihn quer über den Himmel zieht, bis beide auf einer Wolke landen | 52.7 |
| [`schulterwurf`](vorschau/winter/schulterwurf_64x16_vorschau.gif) | Winter | das Kind schippt Schnee über die Schulter, hinter ihm wächst ein riesiger Schneemann, beim Umdrehen plumpst es vor Schreck in den Schnee | 41.4 |
| [`nordlichtrutsche`](vorschau/winter/nordlichtrutsche_64x16_vorschau.gif) | Winter | ein Pinguin lässt sich vom Nordlicht hinauftragen und rutscht auf dem Bauch den Lichtbogen hinunter | 75.2 |
| [`abgehaengt`](vorschau/winter/abgehaengt_64x16_vorschau.gif) | Winter | der Schlitten löst sich, das Pferd trabt allein weiter, merkt es und holt Opa wieder ab | 72.1 |
| [`baer_wacht_auf`](vorschau/silvester/baer_wacht_auf_64x16_vorschau.gif) | Silvester | der Bär tappt beim ersten Knall aus der Höhle, staunt, gähnt und schläft auf der Schwelle wieder ein | 61.1 |
| [`mausesprung`](vorschau/winter/mausesprung_64x16_vorschau.gif) | Winter | der Fuchs springt kopfüber in den Schnee, die Maus schaut aus einem anderen Loch | 29.9 |
| [`futterraufe`](vorschau/winter/futterraufe_64x16_vorschau.gif) | Winter | Reh, Hase und Eichhörnchen fressen an der Futterraufe und erstarren, als Opa zurückschaut | 55.9 |
| [`knallerbse`](vorschau/silvester/knallerbse_64x16_vorschau.gif) | Silvester | der Eisbär verschläft das Feuerwerk, erst die winzige Knallerbse der Maus weckt ihn | 46.9 |
| [`ohren_im_schnee`](vorschau/winter/ohren_im_schnee_64x16_vorschau.gif) | Winter | Der Fuchs schleicht sich an zwei weiße Öhrchen im Schnee an, da erhebt sich darunter ein riesiger Eisbär | 43.9 |
| [`sternball`](vorschau/winter/sternball_64x16_vorschau.gif) | Winter | Ein Stern fällt vom Himmel, die Robbe balanciert ihn auf der Nase und wirft ihn zurück an seinen Platz | 61.8 |
| [`schneekatze`](vorschau/winter/schneekatze_64x16_vorschau.gif) | Winter | Die Kinder bauen eine Katze aus Schnee, der Kater erschrickt erst und schmiegt sich dann an seine neue Freundin | 45.4 |
| [`wanderhuegel`](vorschau/winter/wanderhuegel_64x16_vorschau.gif) | Winter | Der Hund verfolgt einen wandernden Schneehügel, darin steckt ein Maulwurf und setzt ihm ein Schneehäubchen auf die Nase | 43.4 |
| [`blasenfeuerwerk`](vorschau/silvester/blasenfeuerwerk_64x16_vorschau.gif) | Silvester | Das Kind pustet Seifenblasen, die als kleines Feuerwerk zerplatzen, und die letzte schnappt sich der Hund | 48.6 |
| [`lichtgruss`](vorschau/silvester/lichtgruss_64x16_vorschau.gif) | Silvester | Ein Kind blinkt mit der Lampe über das Tal, immer mehr Fenster antworten, bis die Lichter am Hang ein großes Herz bilden | 75.0 |
| [`hasenherz`](vorschau/winter/hasenherz_64x16_vorschau.gif) | Winter | zwei Hasen hoppeln beleidigt in weiten Bögen auseinander, unten treffen sie sich Nase an Nase, und ihre Spuren ergeben ein großes Herz | 70.2 |
| [`ochs_am_berg`](vorschau/winter/ochs_am_berg_64x16_vorschau.gif) | Winter | das Kind zählt an der Tanne, der Hase schleicht heran und erstarrt bei jedem Umdrehen, doch der Schneemann tippt es als Erster an | 75.6 |
| [`eiswippe`](vorschau/winter/eiswippe_64x16_vorschau.gif) | Winter | links sitzt der dicke Eisbär auf der Wippe, drei Mäuse richten nichts aus, erst ein winziges Rotkehlchen hebt ihn in die Höhe | 71.3 |
| [`sparschwein`](vorschau/silvester/sparschwein_64x16_vorschau.gif) | Silvester | um Mitternacht hüpft das Sparschwein vor Freude, bei jedem Satz springt ein goldener Taler heraus und platzt oben als Feuerwerk, dann sammelt es hastig alle Taler wieder ein | 61.1 |
| [`berg_niest`](vorschau/winter/berg_niest_64x16_vorschau.gif) | Winter | eine Schneeflocke kitzelt den großen Berg an der Nase, er niest, und sein ganzer Schnee landet als viel zu hohe Mütze auf dem kleinen Berg gegenüber | 72.4 |
| [`eisschwan`](vorschau/winter/eisschwan_64x16_vorschau.gif) | Winter | das Kind klopft aus einem Eisblock einen Schwan, da landet ein echter daneben, verneigt sich, und die beiden Hälse bilden ein leuchtendes Herz | 66.5 |
| [`schafpulli`](vorschau/winter/schafpulli_64x16_vorschau.gif) | Winter | Oma strickt mit dem Faden geradewegs vom Schaf, das mit jeder Reihe dünner wird, bis es nackt bibbert und den Ringelpullover angezogen bekommt | 74.7 |
| [`mondtroete`](vorschau/silvester/mondtroete_64x16_vorschau.gif) | Silvester | das Kind grüßt den Mond mit der Papiertröte, da rollt der Mond seine eigene quer über den Himmel aus und kitzelt es damit an der Nase | 75.4 |
| [`hauchherz`](vorschau/winter/hauchherz_64x16_vorschau.gif) | Winter | das Kind malt ein halbes Herz in den Hauch auf der Fensterscheibe, und der Schneemann draußen malt mit seinem Zweigarm die andere Hälfte dazu | 74.9 |
| [`igelbommel`](vorschau/winter/igelbommel_64x16_vorschau.gif) | Winter | an den Stacheln des Igels zerreißt jede Mütze, da steckt ihm das Kind auf jeden Stachel einen bunten Bommel, und er kugelt davon | 70.8 |
| [`kissenschlacht`](vorschau/winter/kissenschlacht_64x16_vorschau.gif) | Winter | zwei Wolken machen eine Kissenschlacht, die Federn fallen als dicker Schnee aufs Dorf, bis beide auf ihren Kissen einschlafen | 75.7 |
| [`funkenglas`](vorschau/silvester/funkenglas_64x16_vorschau.gif) | Silvester | das Kind fängt die letzten Funken des Feuerwerks in einem Einmachglas, das zu Hause die ganze Nacht neben seinem Bett leuchtet | 51.9 |
| [`schildkroete_spaet`](vorschau/silvester/schildkroete_spaet_64x16_vorschau.gif) | Silvester | alle überholen die Schildkröte, sie kommt zu spät zum Feuerwerk, doch der Hase hat ihr die allerschönste Rakete aufgehoben | 74.2 |
| [`pirouettenbohrer`](vorschau/winter/pirouettenbohrer_64x16_vorschau.gif) | Winter | der Pinguin dreht eine Pirouette, schneller und schneller, bis er sich durch das Eis bohrt, und taucht daneben ganz schwindelig mit einem Fisch im Schnabel wieder auf | 28.6 |
| [`affenbad`](vorschau/winter/affenbad_64x16_vorschau.gif) | Winter | der Affe sitzt im dampfenden Bad, der Schnee auf seinem Kopf wächst zu einem Turm, und als sich noch ein Vogel daraufsetzt, geht er unter | 47.2 |
| [`riesenspur`](vorschau/winter/riesenspur_64x16_vorschau.gif) | Winter | der Wanderer folgt mit schlotternden Knien riesigen Fußspuren um den Felsen, dort stapft eine winzige Maus in viel zu großen Schneeschuhen | 63.7 |
| [`stinktierfeuerwerk`](vorschau/silvester/stinktierfeuerwerk_64x16_vorschau.gif) | Silvester | das Stinktier hebt den Schwanz, und alle Tiere rennen davon, doch heraus sprüht ein buntes Feuerwerk, und einer nach dem anderen kommt staunend zurück | 74.1 |
| [`eulenschal`](vorschau/winter/eulenschal_64x16_vorschau.gif) | Winter | die Eule dreht einfach den Kopf rundherum und wickelt sich so den langen Schal um, bis auch die Maus mit drinsteckt | 53.0 |
| [`schollenklavier`](vorschau/winter/schollenklavier_64x16_vorschau.gif) | Winter | der Pinguin spielt auf fünf Eisschollen Klavier, und den tiefsten Ton bläst der Wal | 55.9 |
| [`schwarzweiss`](vorschau/silvester/schwarzweiss_64x16_vorschau.gif) | Silvester | der schwarze Schornsteinfeger und der weiße Schneemann umarmen sich, danach ist der eine vorne weiß und der andere vorne schwarz | 70.7 |
| [`schneehai`](vorschau/winter/schneehai_64x16_vorschau.gif) | Winter | Eine Haifischflosse zieht Kreise im tiefen Schnee, doch darunter steckt nur der kleine Hund | 41.3 |
| [`kuehlschrankparty`](vorschau/winter/kuehlschrankparty_64x16_vorschau.gif) | Winter | Im Kühlschrank feiern Pinguine und ein Eisbär, und das Kind steigt einfach zu ihnen hinein | 54.9 |
| [`schneewand`](vorschau/winter/schneewand_64x16_vorschau.gif) | Winter | Hund, Kind, Hase und Bär springen durch die Schneewand und hinterlassen Löcher in ihrer eigenen Form | 48.5 |
| [`maulwurfbrille`](vorschau/silvester/maulwurfbrille_64x16_vorschau.gif) | Silvester | Der Maulwurf sieht vom Feuerwerk nur bunte Kleckse, bis ihm die Maus eine Brille aufsetzt | 69.6 |
| [`schalwurm`](vorschau/winter/schalwurm_64x16_vorschau.gif) | Winter | Das Rotkehlchen zieht und zieht an einem roten Wurm, doch der ist der Schal des verschlafenen Bären | 52.2 |
| [`sonnenschnur`](vorschau/winter/sonnenschnur_64x16_vorschau.gif) | Winter | Der müde Eisbär knipst die Sonne an ihrer Schnur aus, der Pinguin knipst sie wieder an, bis sie selbst einschläft | 71.5 |
| [`spurenbild`](vorschau/winter/spurenbild_64x16_vorschau.gif) | Winter | Maus, Hase und Hund malen mit ihren Spuren ein riesiges lachendes Gesicht in den Schnee | 37.4 |
| [`wuerfelkaefer`](vorschau/silvester/wuerfelkaefer_64x16_vorschau.gif) | Silvester | Die Maus würfelt immer nur eine Eins, da setzen sich Marienkäfer auf den Würfel und machen eine Sechs daraus | 45.5 |
| [`kettenreaktion`](vorschau/silvester/kettenreaktion_64x16_vorschau.gif) | Silvester | Dominosteine, Kugel und Wippe bringen die Glocke zum Klingen, und mit dem Ton platzt das Feuerwerk | 76.0 |
| [`faultierschaukel`](vorschau/winter/faultierschaukel_64x16_vorschau.gif) | Winter | Das Faultier wird zur Hängematte für zwei Mäuse und deckt sie mit seinen langen Armen zu | 72.5 |
| [`regenbogenrutsche`](vorschau/winter/regenbogenrutsche_64x16_vorschau.gif) | Winter | Weiße Schafe rutschen den Regenbogen hinunter und werden bunt, das schwarze wird geringelt | 72.2 |
| [`tukannase`](vorschau/winter/tukannase_64x16_vorschau.gif) | Winter | Der Hase frisst die Möhrennase, da leiht der Tukan dem Schneemann seinen bunten Schnabel | 48.2 |
| [`kaleidoskop`](vorschau/silvester/kaleidoskop_64x16_vorschau.gif) | Silvester | Der Nebel verdeckt das Feuerwerk, da zeigt Opas buntes Rohr dem Kind ein viel schöneres | 51.6 |
| [`reissverschluss`](vorschau/winter/reissverschluss_64x16_vorschau.gif) | Winter | Die Maus zieht einen Reißverschluss im Schnee auf, und darunter schläft der Bär schon im grünen Frühling | 66.3 |
| [`wanderloch`](vorschau/winter/wanderloch_64x16_vorschau.gif) | Winter | Der Pinguin klemmt sich sein Eisloch unter den Flügel, legt es woanders hin und zieht es hinter sich zu | 56.7 |
| [`windhose`](vorschau/winter/windhose_64x16_vorschau.gif) | Winter | Ein kleiner Wirbelwind leiht sich Hose und Hut von der Wäscheleine und tanzt damit durch den Schnee | 71.8 |
| [`himmelsvorhang`](vorschau/silvester/himmelsvorhang_64x16_vorschau.gif) | Silvester | Die Maus zieht an der goldenen Kordel, der Nachthimmel öffnet sich wie ein Vorhang, und dahinter tanzen die Raketen | 67.4 |
| [`riesenhut`](vorschau/silvester/riesenhut_64x16_vorschau.gif) | Silvester | Der Riese hinter den Bergen setzt sich den Berg mit dem Schneegipfel als Partyhut auf | 75.0 |
| [`gaensepfeil`](vorschau/winter/gaensepfeil_64x16_vorschau.gif) | Winter | Die Wildgänse bilden am Himmel einen Pfeil, der auf die verlorene Kleine zeigt, und mit ihr zusammen ein Herz | 44.3 |
| [`sonnenangler`](vorschau/winter/sonnenangler_64x16_vorschau.gif) | Winter | Der Pinguin wirft in der Polarnacht seine Angel hinter den Horizont und zieht die verdutzte Sonne herauf | 66.1 |
| [`wahrsagekugel`](vorschau/silvester/wahrsagekugel_64x16_vorschau.gif) | Silvester | In der Kristallkugel sieht die Maus einen Käse und der Kater einen Fisch, und zusammen sehen sie ein Herz | 69.6 |
| [`igelkuschel`](vorschau/winter/igelkuschel_64x16_vorschau.gif) | Winter | Zwei frierende Igel piksen sich beim Kuscheln, bis ihnen die Maus dicke Bommelmützen über die Stacheln wirft | 56.3 |
| [`schneeraupe`](vorschau/winter/schneeraupe_64x16_vorschau.gif) | Winter | Die Schneekugeln sind zu schwer zum Stapeln, also legt das Kind sie in eine Reihe und reitet auf der Schneeraupe davon | 58.6 |
| [`wolkenleine`](vorschau/winter/wolkenleine_64x16_vorschau.gif) | Winter | Eine kleine Schneewolke an der Leine hält wie ein Hund an jedem Pfosten und schneit am Ende den echten Hund ein | 65.6 |
| [`rauchzeichen`](vorschau/winter/rauchzeichen_64x16_vorschau.gif) | Winter | Zwei Häuser schicken sich Kringel und Sterne aus dem Schornstein, bis aus zwei Hälften ein großes Herz wird | 65.2 |
| [`zahnklavier`](vorschau/silvester/zahnklavier_64x16_vorschau.gif) | Silvester | Die Maus hüpft über die Zähne des Krokodils wie über Klaviertasten, und jeder Ton wird zum bunten Funkenstern | 72.3 |
| [`aufziehmaus`](vorschau/silvester/aufziehmaus_64x16_vorschau.gif) | Silvester | Die echte Maus zieht die Blechmaus am Schlüssel auf, und als sie selbst müde wird, dreht die Blechmaus an ihrem Schwanz | 68.8 |
| [`roentgenbild`](vorschau/winter/roentgenbild_64x16_vorschau.gif) | Winter | Dem Schneemann rumpelt der Bauch, der Röntgenschirm der Eule zeigt darin ein schlafendes Mäuschen im Bett | 64.6 |
| [`zweigarme`](vorschau/winter/zweigarme_64x16_vorschau.gif) | Winter | Die Zweigarme des Schneemanns treiben Blätter und Blüten, er schmilzt lächelnd, und zwei blühende Bäumchen bleiben zurück | 74.1 |
| [`pfannkuchenmond`](vorschau/winter/pfannkuchenmond_64x16_vorschau.gif) | Winter | Bär wirft den Pfannkuchen so hoch, dass er am Himmel hängen bleibt und dafür der Mond in der Pfanne liegt | 74.0 |
| [`tablettpinguin`](vorschau/silvester/tablettpinguin_64x16_vorschau.gif) | Silvester | Pinguin rutscht als Kellner aus, schlittert den fliegenden Gläsern hinterher und fängt alle auf dem Tablett wieder auf | 74.2 |
| [`schwarmfisch`](vorschau/winter/schwarmfisch_64x16_vorschau.gif) | Winter | Kleine Fische werden gejagt und bilden zusammen einen riesigen Fisch, vor dem der große flieht | 71.5 |
| [`bettmonster`](vorschau/winter/bettmonster_64x16_vorschau.gif) | Winter | Unter dem Bett leuchten zwei Augen, doch das Monster friert nur, das Kind hebt die Decke, und beide schlafen ein | 66.6 |
| [`eisbogen`](vorschau/winter/eisbogen_64x16_vorschau.gif) | Winter | Der Wasserstrahl des Elefanten gefriert in der Luft zum Bogen, und die Mäuse rutschen darauf hinunter | 70.2 |
| [`hochrad`](vorschau/silvester/hochrad_64x16_vorschau.gif) | Silvester | Maus fährt Hochrad, das große Rad löst sich, rollt in den Himmel und platzt als riesiges Feuerrad | 51.6 |
| [`drachenobst`](vorschau/silvester/drachenobst_64x16_vorschau.gif) | Silvester | Drache speit nach Paprika rot, nach Zitrone gelb, nach Blaubeere blau und nach dem ganzen Korb ein Feuerwerk | 59.8 |
| [`baumrunde`](vorschau/winter/baumrunde_64x16_vorschau.gif) | Winter | Der Fuchs jagt den Hasen um den Baum, der Hase setzt sich hin, und der Fuchs beißt in den eigenen Schwanz | 62.3 |
| [`fiebermond`](vorschau/winter/fiebermond_64x16_vorschau.gif) | Winter | Der Mond hat Fieber, das Kind legt ihm einen Schneeball auf die Stirn, und er strahlt wieder | 56.9 |
| [`ruesselkanne`](vorschau/winter/ruesselkanne_64x16_vorschau.gif) | Winter | Im Dampf schenkt eine riesige Teekanne den Mäusen ein, dann zeigt sich, dass sie ein Elefant ist | 75.4 |
| [`tanzschuhe`](vorschau/silvester/tanzschuhe_64x16_vorschau.gif) | Silvester | Zwei rote Schuhe tanzen allein, dann mit dem Hund und zuletzt mit zwei kleinen Mäusen | 44.3 |
| [`huehnerfuchs`](vorschau/winter/huehnerfuchs_64x16_vorschau.gif) | Winter | Der Fuchs schleicht in den Hühnerstall, doch die frierenden Hennen kuscheln sich an seinen warmen Pelz | 66.7 |
| [`schneeballfresser`](vorschau/winter/schneeballfresser_64x16_vorschau.gif) | Winter | Der Schneemann schluckt jeden Schneeball und wird immer dicker, bis alles auf einmal wieder herauskommt | 60.1 |
| [`schneekraehe`](vorschau/winter/schneekraehe_64x16_vorschau.gif) | Winter | Drei Krähen stibitzen Hut, Möhre und Schal, bauen sich eine Schneekrähe und bringen dem Schneemann zum Dank eine Feder | 53.0 |
| [`stuhltanz`](vorschau/silvester/stuhltanz_64x16_vorschau.gif) | Silvester | Beim Stuhltanz kracht der letzte Stuhl unter dem Bären zusammen, und die Maus gewinnt auf seinem Bauch | 72.5 |
| [`wegweiser`](vorschau/silvester/wegweiser_64x16_vorschau.gif) | Silvester | Der Wegweiser streitet mit sich selbst, wo es zum Fest geht, und hüpft am Ende einfach mit | 57.9 |
| [`eiswuerfelhenne`](vorschau/winter/eiswuerfelhenne_64x16_vorschau.gif) | Winter | Vor lauter Kälte legt die Henne Eiswürfel statt Eier, und die Küken bauen daraus ein Iglu | 53.6 |
| [`handschuhvogel`](vorschau/winter/handschuhvogel_64x16_vorschau.gif) | Winter | Die verlorenen roten Handschuhe flattern wie ein Vogel über die Tannen dem frierenden Kind nach | 37.8 |
| [`gugelhupfmann`](vorschau/winter/gugelhupfmann_64x16_vorschau.gif) | Winter | Der Schneemann schmilzt in eine Kuchenform, friert über Nacht wieder fest und ist nun ein Gugelhupf | 62.0 |
| [`wolfspuste`](vorschau/winter/wolfspuste_64x16_vorschau.gif) | Winter | Der Wolf pustet zwei Häuser weg, doch vor dem Iglu friert er selbst fest | 74.4 |
| [`schrankenmaus`](vorschau/winter/schrankenmaus_64x16_vorschau.gif) | Winter | Alle warten an der Bahnschranke auf den großen Zug, und es kommt die Maus mit ihrer Spielzeuglok | 74.3 |
| [`blindekuh`](vorschau/winter/blindekuh_64x16_vorschau.gif) | Winter | Die Kuh sucht mit verbundenen Augen die drei Mäuse, die längst auf ihrem Rücken sitzen | 74.9 |
| [`partyeinhorn`](vorschau/silvester/partyeinhorn_64x16_vorschau.gif) | Silvester | Das weiße Pony wird mit einem Partyhütchen zum Einhorn, und ein Regenbogen sprüht daraus hervor | 57.3 |
| [`vampirpunsch`](vorschau/silvester/vampirpunsch_64x16_vorschau.gif) | Silvester | Alle Mäuse fürchten sich vor dem kleinen Vampir, doch er will nur Kirschsaft trinken | 65.3 |
| [`zauberfass`](vorschau/winter/zauberfass_64x16_vorschau.gif) | Winter | Der Bernhardiner zieht aus seinem Fässchen Tasse, Lehnstuhl, Lampe und einen ganzen Kaminofen | 66.6 |
| [`puderzuckerberg`](vorschau/winter/puderzuckerberg_64x16_vorschau.gif) | Winter | Der Schnee schmeckt süß, denn die Maus sitzt auf einem Kuchen unter einem riesigen Sieb | 35.5 |
| [`fernbedienung`](vorschau/winter/fernbedienung_64x16_vorschau.gif) | Winter | Mit der Fernbedienung hält das Kind den Winter an und spult ihn zurück, bis der Hund sie sich schnappt | 74.1 |
| [`schnickschnack`](vorschau/silvester/schnickschnack_64x16_vorschau.gif) | Silvester | Maus und Kater spielen Schere, Stein, Papier um den letzten Krapfen, da zeigt der Krake alles zugleich | 66.9 |
| [`ufokuh`](vorschau/silvester/ufokuh_64x16_vorschau.gif) | Silvester | Das Ufo holt Maus und Huhn, doch die dicke Kuh zieht es zu sich herunter | 70.4 |
| [`igluofen`](vorschau/winter/igluofen_64x16_vorschau.gif) | Winter | Der Ofen im Iglu ist so warm, dass das Iglu schmilzt, und die Pinguine sitzen mit der Robbe im warmen Schmelzwasser wie in der Badewanne | 64.8 |
| [`zaubertafel`](vorschau/winter/zaubertafel_64x16_vorschau.gif) | Winter | Auf der Zaubertafel schmilzt der gezeichnete Schneemann unter der gezeichneten Sonne, nach dem Schütteln bekommt er einen Sonnenschirm | 45.3 |
| [`hoehenangst`](vorschau/silvester/hoehenangst_64x16_vorschau.gif) | Silvester | Die kleine Rakete hat Höhenangst, die Maus lässt sie an einem Luftballon hinaufschweben, und oben platzt sie als größtes Herz von allen | 40.2 |
| [`himmelswippe`](vorschau/winter/himmelswippe_64x16_vorschau.gif) | Winter | Sonne und Mond wippen Tag und Nacht herbei, immer schneller, bis die Maus sich in die Mitte stellt und der Himmel rosa leuchtet | 61.5 |
| [`haengematte`](vorschau/winter/haengematte_64x16_vorschau.gif) | Winter | Hase, Bär und Elefant liegen in der Hängematte, und sie hält, bis sich eine einzige winzige Schneeflocke dazusetzt | 75.6 |
| [`radiergummi`](vorschau/winter/radiergummi_64x16_vorschau.gif) | Winter | Der Bleistift malt, der Radiergummi rubbelt alles weg, bis aus der wütend dunkel gekritzelten Seite eine weiße Winternacht wird | 37.2 |
| [`trapezmaus`](vorschau/silvester/trapezmaus_64x16_vorschau.gif) | Silvester | Die Trapezmaus fliegt mit einem Salto genau auf das offene Maul des Katers zu, doch er fängt sie mit den Pfoten auf | 64.7 |
| [`kajakrolle`](vorschau/winter/kajakrolle_64x16_vorschau.gif) | Winter | Der Pinguin kentert dreimal mit dem Kajak, erst kommt er mit einem Fisch wieder hoch, dann mit einem Krebs auf dem Kopf, und beim dritten Mal sitzt die Robbe darin | 42.7 |
| [`eulenschraube`](vorschau/winter/eulenschraube_64x16_vorschau.gif) | Winter | Die Maus läuft rund um die Eule, bis deren Hals verdreht ist wie eine Schraube, da wirbelt der Kopf zurück, und die Eule hebt ab wie ein Hubschrauber | 38.2 |
| [`flacher_teller`](vorschau/winter/flacher_teller_64x16_vorschau.gif) | Winter | Aus dem flachen Teller kann der Storch nicht trinken und aus der hohen Vase nicht der Fuchs, da bringt die Maus zwei Strohhalme | 64.2 |
| [`kleine_stimme`](vorschau/silvester/kleine_stimme_64x16_vorschau.gif) | Silvester | Aus dem riesigen Nilpferd kommt nur ein winziges Nötchen, aus der kleinen Maus aber eine Note, die es umwirft und alle Raketen zündet | 53.8 |
| [`tuecherzauber`](vorschau/silvester/tuecherzauber_64x16_vorschau.gif) | Silvester | Die Maus zieht eine endlose Kette bunter Tücher aus dem Zylinder, während der Mond am Himmel versinkt, denn er hängt am anderen Ende | 69.1 |
| [`plattkater`](vorschau/winter/plattkater_64x16_vorschau.gif) | Winter | Ein riesiger Schneeball rollt den Kater platt wie Papier, die Maus pumpt ihn wieder auf, aber zu weit, und er saust wie ein Luftballon durch die Gegend | 40.2 |
| [`chilinase`](vorschau/winter/chilinase_64x16_vorschau.gif) | Winter | Der Hase klaut dem Schneemann immer wieder die Möhrennase, da steckt der sich eine Chilischote ins Gesicht, und der Hase springt feuerrot kopfüber in den Schnee | 39.4 |
| [`zitronengesicht`](vorschau/winter/zitronengesicht_64x16_vorschau.gif) | Winter | Der Kater beißt in die Zitrone, und sein ganzer Kopf schrumpft zusammen, die Maus isst sie seelenruhig auf, und vom Zuschauen zieht es ihm das Gesicht noch einmal zusammen | 47.1 |
| [`rabenkrug`](vorschau/winter/rabenkrug_64x16_vorschau.gif) | Winter | Der durstige Rabe wirft Steine in den Krug, bis das Wasser oben steht, da springt ein Frosch im Schwimmring hinein und trinkt ihm alles mit dem Strohhalm weg | 49.7 |
| [`tickkrokodil`](vorschau/silvester/tickkrokodil_64x16_vorschau.gif) | Silvester | Die Maus sucht ihren Wecker, da tickt es im Bauch des Krokodils, um Mitternacht klingelt es gewaltig, und der Wecker springt heraus | 71.2 |
| [`schnarchballon`](vorschau/silvester/schnarchballon_64x16_vorschau.gif) | Silvester | Der schlafende Bär bläst mit jedem Schnarcher einen Luftballon auf, die Maus schwebt damit zum Feuerwerk und landet weich auf seinem Bauch | 48.5 |
| [`laufgondel`](vorschau/winter/laufgondel_64x16_vorschau.gif) | Winter | der Bär ist so schwer, dass seine Gondel aufsitzt, da streckt er die Beine unten heraus und läuft mit ihr los | 67.1 |
| [`loewennetz`](vorschau/winter/loewennetz_64x16_vorschau.gif) | Winter | der Löwe lässt die Maus laufen, fährt auf Skiern ins Fangnetz, und sie nagt ihn wieder frei | 45.9 |
| [`gluckstausch`](vorschau/silvester/gluckstausch_64x16_vorschau.gif) | Silvester | der Hase tauscht Gold gegen Schwein, Gans und Luftballon und schwebt glücklich ins Feuerwerk | 44.5 |
| [`paarlauf`](vorschau/winter/paarlauf_64x16_vorschau.gif) | Winter | beim Paarlauf auf dem Eis stemmt auf einmal die Maus den Elefanten, und die Preisrichter fallen um | 55.5 |
| [`schneemannliebe`](vorschau/winter/schneemannliebe_64x16_vorschau.gif) | Winter | zwei verliebte Schneemänner hüpfen Nacht für Nacht aufeinander zu, bis das Kind ihnen einen gemeinsamen Schal umlegt | 47.8 |
| [`gute_nacht`](vorschau/winter/gute_nacht_64x16_vorschau.gif) | Winter | Fuchs und Hase winken sich abwechselnd gute Nacht, bis sie in der Mitte zusammen unter einer Decke einschlafen | 60.8 |
| [`haare_zu_berge`](vorschau/winter/haare_zu_berge_64x16_vorschau.gif) | Winter | vor Schreck stehen dem alten Mann die weißen Haare zu Berge, und schon sausen winzige Skifahrer die Gipfel hinunter | 68.4 |
| [`haubentaucher`](vorschau/winter/haubentaucher_64x16_vorschau.gif) | Winter | der Haubentaucher kommt jedes Mal mit einer anderen Kopfbedeckung aus dem Eisloch, denn unter dem Eis tauschen die Fische mit ihm | 46.4 |
| [`hinterm_mond`](vorschau/silvester/hinterm_mond_64x16_vorschau.gif) | Silvester | hinterm Mond sitzt ein kleiner Bär im Sessel und weiß von nichts, bis ihn eine Rakete antippt und er auf dem Mond das Feuerwerk bestaunt | 63.6 |
| [`frueher_vogel`](vorschau/winter/frueher_vogel_64x16_vorschau.gif) | Winter | der frühe Vogel wartet vor dem Wurmloch, doch der Wurm dreht sich im Bett einfach noch einmal um | 40.7 |
| [`birkenzebra`](vorschau/winter/birkenzebra_64x16_vorschau.gif) | Winter | beim Versteckspiel im Birkenwald findet die Maus alle, nur das Zebra zwischen den schwarz-weißen Stämmen nicht | 72.8 |
| [`blitzwolke`](vorschau/silvester/blitzwolke_64x16_vorschau.gif) | Silvester | die traurige Gewitterwolke löscht mit einer Träne die einzige Rakete und schenkt dafür allen ein buntes Blitzfeuerwerk | 58.4 |
| [`eis_brechen`](vorschau/winter/eis_brechen_64x16_vorschau.gif) | Winter | zwischen zwei schüchternen Bären wächst eine Wand aus Eis, bis die Maus sie mit dem Hämmerchen zerklopft | 54.6 |
| [`stille_wasser`](vorschau/winter/stille_wasser_64x16_vorschau.gif) | Winter | der Elefant springt in eine kleine Pfütze und ist verschwunden, denn darunter liegt ein tiefer See | 47.8 |
| [`seilschlange`](vorschau/winter/seilschlange_64x16_vorschau.gif) | Winter | der Hase hüpft über das Springseil, bis dem Seil schwindelig wird, denn es ist eine Schlange | 54.0 |
| [`aus_dem_haeuschen`](vorschau/silvester/aus_dem_haeuschen_64x16_vorschau.gif) | Silvester | die Schnecke springt vor Freude über das Feuerwerk aus ihrem Häuschen, und als sie zurückkommt, wohnt die Maus darin | 43.5 |
| [`loch_im_eimer`](vorschau/winter/loch_im_eimer_64x16_vorschau.gif) | Winter | der Eimer des Bären tropft den ganzen Weg entlang, über Nacht wird die Spur zu Eis, und am Morgen saust er auf dem Bauch darüber | 48.6 |
| [`schichtwechsel`](vorschau/silvester/schichtwechsel_64x16_vorschau.gif) | Silvester | Eule und Hahn teilen sich ein Bett und begegnen sich nie, bis das Feuerwerk in der Silvesternacht den Hahn weckt | 67.9 |
| [`computermaus`](vorschau/silvester/computermaus_64x16_vorschau.gif) | Silvester | die Maus verliebt sich in eine Computermaus, die rührt sich nicht, doch bei jedem Hüpfer platzt ein Feuerwerk auf dem Bildschirm | 61.5 |
| [`gras_wachsen`](vorschau/winter/gras_wachsen_64x16_vorschau.gif) | Winter | Der Hase legt das Ohr in den Schnee und hört das Gras wachsen, bis ihn der grüne Halm im Ohr kitzelt und als blaue Blume aufgeht | 46.7 |
| [`blaues_vom_himmel`](vorschau/winter/blaues_vom_himmel_64x16_vorschau.gif) | Winter | Der Kater holt der frierenden Maus das Blaue vom Himmel herunter und wickelt sie darin ein, dahinter kommt die Sternennacht zum Vorschein | 51.5 |
| [`huetchen_eis`](vorschau/silvester/huetchen_eis_64x16_vorschau.gif) | Silvester | Pinguin, Bär und Maus drehen ihre Partyhütchen um, ein Schneeball plumpst hinein, das Konfetti wird zu Streuseln, und fertig ist das Eis | 71.5 |
| [`schneetoepfer`](vorschau/winter/schneetoepfer_64x16_vorschau.gif) | Winter | Die Maus töpfert eine Vase aus Schnee, der Bär stupst sie zweimal kaputt, da setzt sie ihn auf die Scheibe und dreht ihn lang und schmal, mit einer Blume obendrauf | 49.1 |
| [`jahreskurbel`](vorschau/winter/jahreskurbel_64x16_vorschau.gif) | Winter | Die Maus dreht an der Kurbel der Jahreszeiten, und kaum schläft der Bär, ist schon wieder Frühling, bis er die Kurbel herauszieht und mit ins Bett nimmt | 57.5 |
| [`hamsterbacken`](vorschau/winter/hamsterbacken_64x16_vorschau.gif) | Winter | Der Hamster stopft sich die Backen so voll, dass er nicht mehr durch seine Tür passt, zwei Mäuse drücken, und es regnet Nüsse | 66.8 |
| [`sonnenblume`](vorschau/winter/sonnenblume_64x16_vorschau.gif) | Winter | Mitten im dunklen Winter wächst eine Sonnenblume, die wirklich eine kleine Sonne ist, und der Bär legt sich mit der Sonnenbrille darunter | 41.5 |
| [`tapetenwechsel`](vorschau/silvester/tapetenwechsel_64x16_vorschau.gif) | Silvester | Unter der alten Tapete sind lauter Fische, an denen sich der Kater die Nase stößt, und unter der nächsten ein Nachthimmel mit echtem Feuerwerk | 59.1 |
| [`aus_allen_wolken`](vorschau/winter/aus_allen_wolken_64x16_vorschau.gif) | Winter | Der kleine Bär fällt von einer Wolke auf die nächste, und die allerletzte ist ein Schaf, das ihn davonträgt | 29.1 |
| [`regenbogenschal`](vorschau/winter/regenbogenschal_64x16_vorschau.gif) | Winter | Die Maus wirft dem frierenden Bären das Ende des Regenbogens zu, und der wickelt sich ihm als bunter Schal um den Hals | 50.6 |
| [`holzweg`](vorschau/winter/holzweg_64x16_vorschau.gif) | Winter | Der Bär will über das Wasser und hat nur drei Bretter, der Otter legt ihm immer das hinterste wieder vorn an, und das Päckchen war für ihn | 49.3 |
| [`kalenderflieger`](vorschau/silvester/kalenderflieger_64x16_vorschau.gif) | Silvester | Aus dem letzten Kalenderblatt faltet die Maus einen Flieger, segelt durch das Feuerwerk, und daheim hängt schon der neue Kalender | 42.2 |
| [`eiskugelmann`](vorschau/winter/eiskugelmann_64x16_vorschau.gif) | Winter | Der Schneemann schmilzt, da bauen Maus und Bär aus drei Eiskugeln und einer Waffeltüte einen neuen | 53.2 |
| [`gassi_gehen`](vorschau/winter/gassi_gehen_64x16_vorschau.gif) | Winter | Die Maus führt den Kater, der Kater den Hund, der Hund den Elefanten, und der muss auf seine Schnecke warten | 56.0 |
| [`fischpendel`](vorschau/winter/fischpendel_64x16_vorschau.gif) | Winter | Der Pinguin pendelt auf dem Bauch durch die Schneerinne, schnappt drüben den Fisch der Robbe und schwingt damit zu seinem Kind zurück | 61.4 |
| [`quietscheente`](vorschau/winter/quietscheente_64x16_vorschau.gif) | Winter | Ein einsames Küken kuschelt sich an eine große Quietscheente, hüpft auf ihr herum und nimmt sie an der Schnur mit, als die Mama kommt | 49.1 |
| [`schreibmaschine`](vorschau/silvester/schreibmaschine_64x16_vorschau.gif) | Silvester | Die Maus hüpft über die Tasten und tippt bunte Sterne aufs Papier, nach dem letzten Sprung platzen sie am Himmel als Feuerwerk auf | 65.6 |
| [`leuchtboden`](vorschau/silvester/leuchtboden_64x16_vorschau.gif) | Silvester | Unter Maus und Hase leuchten die Platten nur kurz auf, erst hinter der langsamen Schnecke bleibt die ganze Tanzfläche hell | 56.2 |
| [`scheibenwischer`](vorschau/winter/scheibenwischer_64x16_vorschau.gif) | Winter | Die Windschutzscheibe schneit ganz zu, da wedelt ein Katzenschwanz vom Dach herunter sie wieder blank, und der Kater springt auf die Haube und lacht herein | 64.2 |
| [`pinguinladung`](vorschau/winter/pinguinladung_64x16_vorschau.gif) | Winter | Der Bär hat eine Ladung Schnee bestellt, doch der weiße Haufen vom Kipplaster besteht aus Pinguinen, und er rutscht jubelnd über ihre Rücken | 39.9 |
| [`eisbaerfell`](vorschau/winter/eisbaerfell_64x16_vorschau.gif) | Winter | Dem Eisbären ist zu warm, er zieht sein Fell am Reißverschluss aus und geht baden, und als er zurückkommt, schlafen drei kleine Pinguine darin | 58.5 |
| [`kuchenberg`](vorschau/silvester/kuchenberg_64x16_vorschau.gif) | Silvester | Die Maus rodelt den weißen Berg hinunter, da fallen bunte Streusel, denn der Berg ist ein großer Kuchen, und der Bär trägt ihn mitsamt der Maus zum Fest | 64.9 |
| [`kippberg`](vorschau/winter/kippberg_64x16_vorschau.gif) | Winter | Der Rodelberg macht die Augen auf und kippt freundlich zur anderen Seite, so muss die Maus nie wieder hinauflaufen | 45.7 |
| [`zeltschatten`](vorschau/winter/zeltschatten_64x16_vorschau.gif) | Winter | Auf der Zeltwand wächst der Schatten eines Ungeheuers, doch heraus kommt nur die Maus mit zwei Zweigen | 72.7 |
| [`sternenschirm`](vorschau/silvester/sternenschirm_64x16_vorschau.gif) | Silvester | Die Maus dreht im Sternenregen den Schirm um, fängt die Sterne auf, und er leuchtet wie eine große Lampe | 46.1 |
| [`fragehaken`](vorschau/winter/fragehaken_64x16_vorschau.gif) | Winter | Der Pinguin macht aus einem großen Fragezeichen einen Hockeyschläger, der Punkt ist der Puck, und Tor | 45.3 |
| [`ohrenwaermer`](vorschau/winter/ohrenwaermer_64x16_vorschau.gif) | Winter | Zwei Mäuse knabbern dem Bären die Ohrenschützer aus Krapfen weg und wärmen ihm danach selbst die kalten Ohren | 51.5 |
| [`wachskater`](vorschau/silvester/wachskater_64x16_vorschau.gif) | Silvester | Die Maus gießt Wachs ins Wasser, es wird ein Fisch, dann ein Herz und dann ein Kater, und der macht die Augen auf | 43.6 |
| [`moehrensteg`](vorschau/winter/moehrensteg_64x16_vorschau.gif) | Winter | Die Maus spaziert über einen langen orangefarbenen Steg, und von weitem ist er die Möhre im Gesicht eines riesigen Schneemanns, der niesen muss | 33.7 |
| [`hosensegel`](vorschau/winter/hosensegel_64x16_vorschau.gif) | Winter | Der Wind reißt das Segel ab, da zieht der Bär seine riesige gepunktete Unterhose aus und hängt sie an den Mast, und der Eisschlitten saust schneller davon als je zuvor | 59.0 |
| [`schneemannsaat`](vorschau/winter/schneemannsaat_64x16_vorschau.gif) | Winter | Die Maus steckt eine Möhre in den Schnee und gießt sie, da wächst ein ganzer Schneemann aus dem Boden, und aus der winzigen Möhre daneben ein ganz kleiner | 42.6 |
| [`punktpunktkomma`](vorschau/silvester/punktpunktkomma_64x16_vorschau.gif) | Silvester | Raketen malen an den Himmel: Punkt, Punkt, Komma, Strich, und die letzte saust im Kreis, fertig ist das Mondgesicht | 45.2 |
| [`viererbob`](vorschau/winter/viererbob_64x16_vorschau.gif) | Winter | Der vierte Pinguin verpasst den Bob und überholt ihn auf dem Bauch | 70.5 |
| [`mond_am_haken`](vorschau/winter/mond_am_haken_64x16_vorschau.gif) | Winter | Der Pinguin angelt das Spiegelbild und zieht den echten Mond aufs Eis | 55.7 |
| [`minus_geklaut`](vorschau/winter/minus_geklaut_64x16_vorschau.gif) | Winter | Die Maus nimmt das Minus von der Anzeige als Schlitten, und aus minus 8 Grad wird Frühling | 49.5 |
| [`comicstreifen`](vorschau/winter/comicstreifen_64x16_vorschau.gif) | Winter | Ein Schneeball fliegt durch alle vier Felder eines Bilderstreifens, und ein riesiger kommt zurück | 66.9 |
| [`kleiner_planet`](vorschau/winter/kleiner_planet_64x16_vorschau.gif) | Winter | Die Maus wandert einmal um die kleine Erde und steht wieder vor ihrem Schneemann | 61.4 |
| [`das_dreieck`](vorschau/silvester/das_dreieck_64x16_vorschau.gif) | Silvester | Ein rotes Dreieck ist erst ein Dach, dann ein Hut und zuletzt die Spitze einer Rakete | 46.4 |
| [`schielkater`](vorschau/winter/schielkater_64x16_vorschau.gif) | Winter | Eine Schneeflocke setzt sich dem Kater auf die Nase, er schielt, niest und bekommt sie genau dorthin zurück | 56.9 |
| [`ball_kommt_wieder`](vorschau/winter/ball_kommt_wieder_64x16_vorschau.gif) | Winter | Der Schneeball fliegt rechts hinaus und kommt links wieder herein, bis das Kind ihn endlich fängt | 42.8 |
| [`weiss_auf_weiss`](vorschau/winter/weiss_auf_weiss_64x16_vorschau.gif) | Winter | Drei schwarze Punkte im Weiß blinzeln, und als es Nacht wird, gehören sie dem riesigen Eisbären | 35.0 |
| [`schreck_im_fernglas`](vorschau/winter/schreck_im_fernglas_64x16_vorschau.gif) | Winter | Durchs Fernglas sieht die Maus Mond, Stern und plötzlich ein riesiges grünes Auge | 46.8 |
| [`nullen_schauen`](vorschau/silvester/nullen_schauen_64x16_vorschau.gif) | Silvester | Um Mitternacht werden die vier Nullen der Uhr zu Augen und der Doppelpunkt zu zwei Nasen, und zwei Gesichter lachen sich an | 32.1 |
| [`farblichtbaer`](vorschau/silvester/farblichtbaer_64x16_vorschau.gif) | Silvester | Bei jeder Rakete leuchtet der Eisbär in ihrer Farbe, und am Ende bleiben ihm die bunten Streifen | 38.8 |
| [`tag_gegen_nacht`](vorschau/winter/tag_gegen_nacht_64x16_vorschau.gif) | Winter | Sonne und Mond schieben die Grenze zwischen Tag und Nacht hin und her, bis sie sich vertragen und der Himmel rosa wird | 42.2 |
| [`wer_wirft_da`](vorschau/winter/wer_wirft_da_64x16_vorschau.gif) | Winter | Dreimal bekommt der kleine Bär einen Schneeball auf den Kopf, und hinter der Wolke kichert der Mond | 67.2 |
| [`zwei_winde`](vorschau/winter/zwei_winde_64x16_vorschau.gif) | Winter | Zwei Wolken pusten die Maus hin und her, bis sie beide zugleich blasen und sie bis hinauf zum Mond saust | 51.0 |
| [`feuerwerk_im_auge`](vorschau/silvester/feuerwerk_im_auge_64x16_vorschau.gif) | Silvester | In zwei grünen Kreisen platzen winzige Raketen, da blinzeln die Kreise, und es sind die Augen vom riesigen Kater, in denen sich das Feuerwerk spiegelt | 44.5 |
| [`null_per_schnecke`](vorschau/silvester/null_per_schnecke_64x16_vorschau.gif) | Silvester | Die 3, die 2 und die 1 sind schon da, doch die Null kommt ganz langsam, denn sie ist das Haus einer Schnecke | 65.3 |
| [`wer_baut_wen`](vorschau/winter/wer_baut_wen_64x16_vorschau.gif) | Winter | Der Bär baut einen Schneemann, und in der Nacht baut der Schneemann den Bären aus Schnee | 43.5 |
| [`zug_kommt_zurueck`](vorschau/winter/zug_kommt_zurueck_64x16_vorschau.gif) | Winter | Der kleine Pinguin hat den Zug verpasst, da fährt der Zug rückwärts wieder herein und holt ihn ab | 73.2 |
| [`eine_geht_nach_unten`](vorschau/silvester/eine_geht_nach_unten_64x16_vorschau.gif) | Silvester | Zwei Raketen fliegen hinauf, die dritte verschwindet nach unten im Schnee, denn sie war eine Möhre, und der Hase hat sie geholt | 54.5 |
| [`pfuetzen_finden_sich`](vorschau/winter/pfuetzen_finden_sich_64x16_vorschau.gif) | Winter | Zwei Schneemänner können nicht zueinander, da schmelzen sie, fließen zusammen und stehen am Morgen Arm in Arm | 38.0 |
| [`drei_kekse_bis_null`](vorschau/silvester/drei_kekse_bis_null_64x16_vorschau.gif) | Silvester | Mit jedem Keks, den der Bär isst, springt die große Zahl eins herunter, und beim letzten ist Mitternacht | 53.7 |
| [`minus_wird_plus`](vorschau/winter/minus_wird_plus_64x16_vorschau.gif) | Winter | Maus plus Bär ist gleich Herz, bis der Spatz einen Strich stibitzt und eine Möhre hilft | 52.2 |
| [`hals_hoert_nicht_auf`](vorschau/winter/hals_hoert_nicht_auf_64x16_vorschau.gif) | Winter | Der kleine Kopf hinter dem Hügel gehört einer Giraffe | 37.1 |
| [`zweite_sonne`](vorschau/winter/zweite_sonne_64x16_vorschau.gif) | Winter | Die zweite Sonne am Morgen ist ein gähnender Löwe | 47.3 |
| [`zwei_monde_am_fenster`](vorschau/silvester/zwei_monde_am_fenster_64x16_vorschau.gif) | Silvester | zwei Monde blinzeln durchs Fenster, und im Licht des Feuerwerks sind es die Augen einer riesigen Eule | 48.7 |
| [`kugel_nimmt_alles_mit`](vorschau/winter/kugel_nimmt_alles_mit_64x16_vorschau.gif) | Winter | Eine rollende Schneekugel sammelt Steine, Möhre und Hut auf, und am Ende sitzt alles genau am richtigen Platz | 41.6 |
| [`eins_wird_null`](vorschau/silvester/eins_wird_null_64x16_vorschau.gif) | Silvester | Nach der 3, der 2 und der 1 fehlt die Null, da stupst die Maus die 1 an, und es war die Null von der Seite | 44.8 |
| [`schafe_decken_zu`](vorschau/winter/schafe_decken_zu_64x16_vorschau.gif) | Winter | Der kleine Bär zittert in der Winternacht, da kuscheln sich zwei Schafe an ihn, und ein ganz kleines springt ihm als Pelzmütze auf den Kopf, und er schläft selig ein | 44.0 |
| [`schneemann_als_wolke`](vorschau/winter/schneemann_als_wolke_64x16_vorschau.gif) | Winter | Der Schneemann schmilzt, steigt mit Hut und Möhre als Wolke auf, schneit sich einen neuen Bauch und setzt sich darauf | 50.7 |
| [`schornstein_wird_haustuer`](vorschau/winter/schornstein_wird_haustuer_64x16_vorschau.gif) | Winter | Es schneit, bis nur noch die Schornsteine herausschauen, da klettert die Maus oben heraus und besucht den Bären | 39.0 |
| [`torte_zaehlt_mit`](vorschau/silvester/torte_zaehlt_mit_64x16_vorschau.gif) | Silvester | Der Bär pustet auf der Torte zwei Kerzen aus, die letzte schafft erst die Maus mit einem winzigen Pff | 70.5 |
| [`schirm_wird_schlitten`](vorschau/winter/schirm_wird_schlitten_64x16_vorschau.gif) | Winter | Der Wind klappt Bär und Maus den Schirm um, da stellen sie ihn in den Schnee, steigen hinein und sausen den Hang hinunter | 62.8 |
| [`igel_ist_der_besen`](vorschau/silvester/igel_ist_der_besen_64x16_vorschau.gif) | Silvester | Der Bär wird mit dem Fegen vom Konfetti nicht fertig, da kugelt der Igel einmal quer durch, und alles bleibt an seinen Stacheln stecken | 65.0 |
| [`schnecke_nimmt_sie_mit`](vorschau/winter/schnecke_nimmt_sie_mit_64x16_vorschau.gif) | Winter | Die Maus friert auf einem Schneehügel, da kommt die Schnecke, hat im Haus ein Fenster mit Licht und nimmt sie mit | 56.1 |
| [`flamingo_wird_wieder_rosa`](vorschau/winter/flamingo_wird_wieder_rosa_64x16_vorschau.gif) | Winter | Der Flamingo wird im Schnee vor Kälte ganz weiß, da bringt ihm die Maus Himbeersaft, und mit jedem Schluck wird er wieder rosa | 45.9 |
| [`pinguin_vertritt_den_kuckuck`](vorschau/winter/pinguin_vertritt_den_kuckuck_64x16_vorschau.gif) | Winter | Dem Kuckuck in der Uhr ist es zu kalt, er fliegt mit seinem Koffer zur Sonne, und beim nächsten Ruf steht ein Pinguin im Türchen | 69.7 |
| [`schnee_wandert_weiter`](vorschau/winter/schnee_wandert_weiter_64x16_vorschau.gif) | Winter | Eine Tanne schüttelt ihren Schnee auf die nächste, die auf die dritte und die auf den Bären, und der schüttelt ihn allen dreien zurück | 58.0 |
| [`ruessel_zaehlt_herunter`](vorschau/silvester/ruessel_zaehlt_herunter_64x16_vorschau.gif) | Silvester | Der Elefant biegt seinen Rüssel zur 3, zur 2 und zur 1, und durch die große Null platzt das Feuerwerk | 61.1 |
| [`huegel_sind_ein_kamel`](vorschau/winter/huegel_sind_ein_kamel_64x16_vorschau.gif) | Winter | Die Maus rodelt über zwei verschneite Hügel, da heben sie sich in die Höhe, und sie sitzt zwischen den Höckern eines Kamels | 49.7 |
| [`kleiner_kopf_grosser_hals`](vorschau/winter/kleiner_kopf_grosser_hals_64x16_vorschau.gif) | Winter | Hinter dem Hügel schaut ein kleiner Kopf hervor, doch darunter kommt eine ganze Giraffe zum Vorschein | 53.3 |
| [`vier_berge_ein_dino`](vorschau/winter/vier_berge_ein_dino_64x16_vorschau.gif) | Winter | Vier verschneite Berge laufen davon, denn sie sind die Zacken auf dem Rücken von einem Dino | 63.4 |
| [`wolke_bringt_die_piste`](vorschau/winter/wolke_bringt_die_piste_64x16_vorschau.gif) | Winter | Die kleine Schneewolke der Maus macht die grüne Wiese weiß, und nun kann der Bär rodeln | 47.5 |
| [`schneegesicht_zaehlt_herunter`](vorschau/silvester/schneegesicht_zaehlt_herunter_64x16_vorschau.gif) | Silvester | Ein Schneemann bekommt beim Herunterzählen drei Haare, zwei Augen, eine Nase und die Null als Mund | 63.9 |
| [`test_app`](gifs/sonstiges/test_app_64x16.gif) | Test | Test-GIF aus dem Mitschnitt der App (für die Tests, keine Weihnachtsanimation) | – |


| | | |
|---|---|---|
| ![](vorschau/winter/kamin_64x16_vorschau.gif) | ![](vorschau/advent/zug_64x16_vorschau.gif) | ![](vorschau/advent/advent4_64x16_vorschau.gif) |
| ![](vorschau/winter/winterwald_64x16_vorschau.gif) | ![](vorschau/advent/nikolaus_64x16_vorschau.gif) | ![](vorschau/silvester/feuerwerk_64x16_vorschau.gif) |

## Eigene Animationen

Jede Animation ist ein Python-Modul in `animationen/` mit `NAME`, `TITEL` und `bilder()`, das
eine Liste von `Bild`-Objekten liefert. Bausteine in `basis.py`: `setze`, `rechteck`, `linie`,
`kreis`, `figur` (Pixel-Figuren aus Zeichenketten), `text` (5×7-Schrift, vergrößerbar), Schnee,
Sterne, Farben, `NEUES_JAHR`.

```python
from basis import B, ROT, Bild, Schnee

NAME = "mein_motiv"
TITEL = "Roter Ball im Schnee"
SCHNEE = Schnee()

def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        SCHNEE.zeichnen(bild, f)
        bild.kreis(f % B, 8, 2, ROT)
        liste.append(bild)
    return liste
```

```bash
python3 animationen/erzeugen.py mein_motiv --bogen   # GIF (gifs/THEMA/), Vorschau (vorschau/THEMA/) und Bildbogen zum Ansehen
python3 animationen/groesse.py mein_motiv            # komprimierte Größe prüfen
```

Neue Module in `ANIMATIONEN` in `erzeugen.py` und in eine Liste in `plan_erzeugen.py` eintragen.

**Kleine Geschichten** lassen sich aus fertigen Figuren zusammensetzen: `szene.py` zeichnet sie nach Wegen und
Haltungen. Beispiele sind die Module `szene_*.py`, die Figuren stehen in `figuren.py` und `szene_figuren.py`.

**Worauf achten**

- **Größe**: komprimiert höchstens ~76 KB (die Matrix speichert nur 80 KB). Jedes Bild wird
  einzeln komprimiert – ein detailreicher, stillstehender Hintergrund kostet in allen 255 Bildern.
  Günstig sind große einfarbige Flächen, lange senkrechte Läufe gleicher Farbe und ruhiger dunkler
  Hintergrund; teuer sind Rauschen, Funkeln überall, Schnee über die ganze Fläche, Verläufe und
  viele Einzelpixel. Im Mittel bleiben etwa 300 Bytes je Bild.
- **Farben**: nur 32 Helligkeitsstufen – sehr dunkle Töne sind auf den LEDs aus, Schwarz-Grau
  verschwindet. Kräftige Farben und klare Umrisse wirken am besten.
- **Bildzahl**: höchstens 255. `basis.speichern` sorgt dafür, dass gleiche aufeinanderfolgende
  Bilder nicht zusammengelegt werden (die Matrix spielt im festen Takt, Standbilder würden sonst
  zu kurz).

## Nächste Saison vorbereiten

Alle Termine und Jahreszahlen entstehen aus dem Jahr (ab Juli gilt die kommende Saison;
`MATRIX_JAHR=2028` erzwingt ein Jahr):

1. Silvester-Animationen mit neuer Jahreszahl erzeugen und prüfen:
   ```bash
   python3 animationen/erzeugen.py feuerwerk jahreswechsel neujahr_2027
   python3 animationen/groesse.py
   ```
   (Das Modul heißt `neujahr_2027.py`, das GIF heißt dann `neujahr_<Jahr>_64x16.gif`.)
2. Plan erzeugen: `python3 pi/plan_erzeugen.py`.
3. GIFs nach `/opt/matrix/gifs` kopieren, Vorrat anlegen
   (`/opt/matrix/.venv/bin/python /opt/matrix/matrix_upload.py --vorrat /opt/matrix/gifs/*_64x16.gif`),
   Plan-Zeilen in `/etc/default/matrix-waechter` ersetzen, Dienste einschalten.


**Schon fertig für die nächste Saison** (Modul, GIF und Vorschau liegen bereit, in dieser Saison nicht im
Wechselplan; aufnehmen wie in `ideen/IDEEN.md` beschrieben, mit `werkzeug/eintragen.py NAME`):

| Animation | Gruppe | Inhalt |
|---|---|---|
| [`schaukelschnee`](vorschau/winter/schaukelschnee_64x16_vorschau.gif) | Winter | das Kind schaukelt unter dem verschneiten Ast, bis es ganz weiß ist, springt aus seiner Schneehülle, und ein kleiner Schneemann schaukelt allein weiter |
| [`mitfahrer`](vorschau/winter/mitfahrer_64x16_vorschau.gif) | Winter | das Kind zieht den Schlitten, und bei jedem Umdrehen sitzt jemand anderes darauf: Hund, Katze, zuletzt ein Schneemann |
| [`hasenwette`](vorschau/winter/hasenwette_64x16_vorschau.gif) | Winter | der Fuchs rennt mit dem Hasen um die Tanne, doch an beiden Enden sitzt schon ein Hase, denn es sind zwei |
| [`eisberg_versteck`](vorschau/winter/eisberg_versteck_64x16_vorschau.gif) | Winter | der Pinguin versteckt sich hinter einem Eisberg, der davontreibt, bis die Robbe ihn findet |
| [`pinguinwaerme`](vorschau/winter/pinguinwaerme_64x16_vorschau.gif) | Winter | drei Pinguine wärmen sich im Schneesturm, der äußerste wechselt immer auf die windstille Seite |
| [`welcher_haufen`](vorschau/winter/welcher_haufen_64x16_vorschau.gif) | Winter | Opa gräbt drei Schneehügel auf: Schneemann, Hund und endlich sein Auto |
| [`dampfwerk`](vorschau/silvester/dampfwerk_64x16_vorschau.gif) | Silvester | die kleine Lok pfeift um Mitternacht bunte Kringel aus dem Schlot, die als Feuerwerk platzen |
| [`pinguindirigent`](vorschau/silvester/pinguindirigent_64x16_vorschau.gif) | Silvester | der Pinguin dirigiert das Feuerwerk im Takt und kippt bei der Verbeugung ins Wasser |
| [`bunter_schwan`](vorschau/silvester/bunter_schwan_64x16_vorschau.gif) | Silvester | der Schwan fliegt durchs Feuerwerk und landet mit schimmernd buntem Gefieder |
| [`echorakete`](vorschau/silvester/echorakete_64x16_vorschau.gif) | Silvester | über dem Berg gegenüber platzt jede Rakete noch einmal, zuletzt doppelt so groß |
| [`sternlaterne`](vorschau/silvester/sternlaterne_64x16_vorschau.gif) | Silvester | eine Sternschnuppe fällt in die Laterne des Nachtwächters, die nun bunt Sterne sprüht |
| [`rentier_verpackt`](vorschau/advent/rentier_verpackt_64x16_vorschau.gif) | Advent | das frisch verpackte Riesengeschenk steht auf und läuft davon, oben schaut das Rentier heraus |
| [`weihnachtsmann_ski`](vorschau/advent/weihnachtsmann_ski_64x16_vorschau.gif) | Advent | der Weihnachtsmann springt auf Ski genau in den Schornstein, nur der Sack bleibt auf dem Dach |
| [`keksrueckgabe`](vorschau/weihnachten/keksrueckgabe_64x16_vorschau.gif) | Weihnachten | die Maus legt den Keks schnell zurück, als die Katze blinzelt, und holt sich danach gleich zwei |
| [`geschenkstapel_katze`](vorschau/weihnachten/geschenkstapel_katze_64x16_vorschau.gif) | Weihnachten | das Kind packt den Geschenkestapel von unten aus, die Katze obendrauf schläft einfach weiter |
| [`kugelspiegel`](vorschau/weihnachten/kugelspiegel_64x16_vorschau.gif) | Weihnachten | der Kater macht vor seinem Spiegelbild in der Christbaumkugel einen Buckel und flitzt davon |
| [`briefretter`](vorschau/advent/briefretter_64x16_vorschau.gif) | Advent | das Rotkehlchen fängt den weggewehten Wunschzettel und bringt ihn dem Weihnachtsmann |
| [`nikolausstiefel`](vorschau/advent/nikolausstiefel_64x16_vorschau.gif) | Advent | der Nikolaus wirft Gaben in die Stiefel, im letzten sitzt schon der Welpe |
| [`paketberg`](vorschau/advent/paketberg_64x16_vorschau.gif) | Advent | das Rentier zieht an, die Pakete purzeln vom Schlitten, das oberste landet auf dem Wichtel |
| [`wichtel_fleiss`](vorschau/advent/wichtel_fleiss_64x16_vorschau.gif) | Advent | der Weihnachtsmann schläft im Sessel, die Wichtel packen derweil den ganzen Schlitten |
| [`schaf_stern`](vorschau/advent/schaf_stern_64x16_vorschau.gif) | Advent | ein Schaf folgt dem leuchtenden Stern, bis er über dem Stall stehen bleibt |
| [`baumtraeger`](vorschau/advent/baumtraeger_64x16_vorschau.gif) | Advent | Opa, Kind und Hund tragen den Tannenbaum heim, der Hund hält die Spitze |
| [`bauchrutsche`](vorschau/winter/bauchrutsche_64x16_vorschau.gif) | Winter | Robbe und Pinguine rutschen auf dem Bauch ins Wasser, der letzte muss angeschubst werden |
| [`lawinenball`](vorschau/winter/lawinenball_64x16_vorschau.gif) | Winter | ein rollender Schneeball wirft den Schneemann um, neu gebaut ist er doppelt so dick |
| [`nussversteck`](vorschau/winter/nussversteck_64x16_vorschau.gif) | Winter | das Eichhörnchen gräbt vergeblich nach seiner Nuss, bis der Hase die Stelle zeigt |
| [`schattenjagd`](vorschau/winter/schattenjagd_64x16_vorschau.gif) | Winter | der Welpe jagt im Mondschein seinen Schatten, bis eine Wolke ihn verschluckt |
| [`schirm_fuer_schneemann`](vorschau/winter/schirm_fuer_schneemann_64x16_vorschau.gif) | Winter | der Schneemann tropft in der Sonne, bis das Kind ihm einen bunten Schirm aufspannt |
| [`muetzenflug`](vorschau/winter/muetzenflug_64x16_vorschau.gif) | Winter | beim Rodeln fliegt die Mütze des Kindes genau auf den Kopf des Schneemanns |
| [`bonbonkrone`](vorschau/silvester/bonbonkrone_64x16_vorschau.gif) | Silvester | zwei Wichtel ziehen am Knallbonbon, beide purzeln um, die Papierkrone landet auf der Katze |
| [`fensterschlag`](vorschau/silvester/fensterschlag_64x16_vorschau.gif) | Silvester | bei jedem dritten Glockenschlag öffnet sich ein Fenster mit einem Tier, beim zwölften beginnt das Feuerwerk |
| [`konfettipuff`](vorschau/silvester/konfettipuff_64x16_vorschau.gif) | Silvester | der Welpe schaut in die Konfettikanone, puff, und ist über und über bunt |
| [`neujahrsbad`](vorschau/silvester/neujahrsbad_64x16_vorschau.gif) | Silvester | die Pinguine springen um Mitternacht ins Eiswasser, den letzten stupst die Robbe an |
| [`jahreszug`](vorschau/silvester/jahreszug_64x16_vorschau.gif) | Silvester | um Mitternacht fährt die Lok mit winkenden Tieren durchs Bild, hinten steigen Raketen auf |
| [`kleeregen`](vorschau/silvester/kleeregen_64x16_vorschau.gif) | Silvester | aus der letzten Rakete regnen Kleeblätter, der Hase fängt eines und hüpft im Kreis |
| [`nordlicht_zugabe`](vorschau/silvester/nordlicht_zugabe_64x16_vorschau.gif) | Silvester | nach dem Feuerwerk wenden sich Fuchs und Hase ab, da tanzt das Nordlicht als Zugabe |
| [`kalendermaus`](vorschau/advent/kalendermaus_64x16_vorschau.gif) | Advent | Die dünne Maus schlüpft ins erste Türchen des Adventskalenders, futtert sich durch alle durch und kommt aus dem letzten kugelrund wieder heraus |
| [`muetze_laeuft`](vorschau/advent/muetze_laeuft_64x16_vorschau.gif) | Advent | Der Wind weht dem Weihnachtsmann die Mütze auf eine kleine Maus, und nun läuft die Mütze ganz allein davon |
| [`lichterkettenhund`](vorschau/advent/lichterkettenhund_64x16_vorschau.gif) | Advent | Der Hund verfängt sich in der Lichterkette und rennt so lange um den Christbaum, bis der fertig geschmückt ist |
| [`wolkenschub`](vorschau/advent/wolkenschub_64x16_vorschau.gif) | Advent | Der kleine Engel schiebt eine Schneewolke über das Dorf, Dach für Dach wird weiß, und den Rest setzt er sich als Mütze auf |
| [`moehrenantrieb`](vorschau/advent/moehrenantrieb_64x16_vorschau.gif) | Advent | Das dösende Rentier zieht den Schlitten erst, als der Wichtel ihm eine Möhre an der Angel vor die Nase hält |
| [`kugelbrueter`](vorschau/advent/kugelbrueter_64x16_vorschau.gif) | Advent | Der Pinguin brütet neben einem echten Ei eine rote Christbaumkugel aus, bis die Robbe ein Bäumchen dafür bringt |
| [`wandergeschenk`](vorschau/weihnachten/wandergeschenk_64x16_vorschau.gif) | Weihnachten | Ein Päckchen wandert vom Kind zu Opa, zu Mama, zum Hund und wieder zum Kind, da springt ein großes Herz heraus |
| [`keksangel`](vorschau/weihnachten/keksangel_64x16_vorschau.gif) | Weihnachten | Die Maus angelt mit einer Zuckerstange Kekse vom Teller, direkt an der Nase der schlafenden Katze vorbei |
| [`mausezug`](vorschau/weihnachten/mausezug_64x16_vorschau.gif) | Weihnachten | Der Kater springt der Maus in die Spielzeugeisenbahn hinterher und fährt dann ganz friedlich im letzten Wagen mit |
| [`geschenk_schnarcht`](vorschau/weihnachten/geschenk_schnarcht_64x16_vorschau.gif) | Weihnachten | Unter dem Christbaum schnarcht ein Geschenk, das Kind lüpft den Deckel, und darin schläft die Katze |
| [`riesenmoehre`](vorschau/winter/riesenmoehre_64x16_vorschau.gif) | Winter | Hase und Fuchs ziehen vergeblich an der Möhre, erst mit der kleinen Maus flutscht eine riesige heraus |
| [`schneeball_zurueck`](vorschau/winter/schneeball_zurueck_64x16_vorschau.gif) | Winter | Jeder Schneeball kommt größer über den Hügel zurück, bis das Kind zur Mütze im Schnee steckt, und dahinter schaut ein winziges Bärchen hervor |
| [`schirmflug`](vorschau/winter/schirmflug_64x16_vorschau.gif) | Winter | Der Schneesturm trägt den Pinguin mit seinem roten Schirm über das Wasser zu den anderen Pinguinen |
| [`muetze_taucht`](vorschau/winter/muetze_taucht_64x16_vorschau.gif) | Winter | Dem Pinguin fällt die Mütze ins Eisloch, da taucht die Robbe damit auf dem Kopf auf und wirft sie ihm zurück |
| [`opa_schlittert`](vorschau/winter/opa_schlittert_64x16_vorschau.gif) | Winter | Opa schüttelt über die schlitternden Kinder den Kopf, und kaum sind sie weg, schlittert er selbst jubelnd über das Eis |
| [`kugelhund`](vorschau/winter/kugelhund_64x16_vorschau.gif) | Winter | Das Kind rollt aus Versehen den kleinen Hund in die Schneekugel ein, bis die Kugel plötzlich mit dem Schwanz wedelt |
| [`fischfeuerwerk`](vorschau/silvester/fischfeuerwerk_64x16_vorschau.gif) | Silvester | Die Fische unter dem Eis pusten Blasen, die im gleichen Takt so bunt zerplatzen wie die Raketen darüber |
| [`huettenplatz`](vorschau/silvester/huettenplatz_64x16_vorschau.gif) | Silvester | Hund und Katze verkriechen sich vor dem Knallen in der Hütte, und zusammen trauen sie sich, dem Feuerwerk zuzuschauen |
| [`monddecke`](vorschau/silvester/monddecke_64x16_vorschau.gif) | Silvester | Der Mond zieht sich vor jedem Knall die Wolke wie eine Bettdecke über den Kopf und strahlt erst bei der letzten Rakete |
| [`schornsteinkonfetti`](vorschau/silvester/schornsteinkonfetti_64x16_vorschau.gif) | Silvester | Der Wichtel schüttet einen Sack Konfetti in den Schornstein, es rumpelt, und um Mitternacht sprüht ein buntes Feuerwerk heraus |
| [`kleespur`](vorschau/silvester/kleespur_64x16_vorschau.gif) | Silvester | In den Spuren des Glücksschweins wächst Klee, der Hase knabbert alles auf und hebt nur das letzte Blatt für das Schwein auf |
| [`raketenbrief`](vorschau/silvester/raketenbrief_64x16_vorschau.gif) | Silvester | Der Pinguin schickt der Robbe sein Herz mit einer kleinen Rakete, und die Robbe antwortet mit einem riesigen Herz am Himmel |
| [`hut_hopst`](vorschau/silvester/hut_hopst_64x16_vorschau.gif) | Silvester | Bei jedem Knall hüpft dem Schneemann der Zylinder vom Kopf, beim größten landet er auf dem Hasen, und nur die Ohren schauen heraus |
| [`robbe_duckt_sich`](vorschau/silvester/robbe_duckt_sich_64x16_vorschau.gif) | Silvester | Die neugierige Robbe taucht bei jedem Knall blitzschnell ab, erst bei der leisen Herzrakete bleibt sie oben und staunt |
| [`sternpuster`](vorschau/advent/sternpuster_64x16_vorschau.gif) | Advent | der kleine Engel muss niesen und pustet alle Sterne aus, da holt er sich Licht beim Mond und zündet einen nach dem anderen wieder an |
| [`kugelwetter`](vorschau/advent/kugelwetter_64x16_vorschau.gif) | Advent | das Kind schüttelt die Schneekugel, und draußen vor dem Fenster schneit es im selben Augenblick mit, bis alles zugeschneit ist und der Hase aus dem Schnee hereinschaut |
| [`baumgiesser`](vorschau/advent/baumgiesser_64x16_vorschau.gif) | Advent | das Kind gießt ein winziges Bäumchen, das mit jedem Guss höher schießt, bis die Spitze an den Stern stößt und der ganze Baum aufleuchtet |
| [`nusshelfer`](vorschau/advent/nusshelfer_64x16_vorschau.gif) | Advent | das Eichhörnchen bekommt seine Nuss nicht auf und wirft sie dem Nussknacker in den Mund, knack, der Kern fällt ihm vor die Pfoten |
| [`mausschatten`](vorschau/advent/mausschatten_64x16_vorschau.gif) | Advent | ein riesiger Schatten mit runden Ohren erschreckt die Katze, doch er wird immer kleiner, und vor ihr steht nur das winzige Mäuschen und winkt |
| [`keksversteck`](vorschau/advent/keksversteck_64x16_vorschau.gif) | Advent | die Maus futtert einen Lebkuchen aus der Reihe und stellt sich starr in die Lücke, als die Katze kommt, die schnuppert, schüttelt den Kopf und geht |
| [`stiefelkitzel`](vorschau/weihnachten/stiefelkitzel_64x16_vorschau.gif) | Weihnachten | der Weihnachtsmann steckt im Schornstein fest, bis ihn der Kater unten an den Stiefeln kitzelt und er lachend herausschießt, zum Dank fällt ein Päckchen herunter |
| [`bartmaus`](vorschau/weihnachten/bartmaus_64x16_vorschau.gif) | Weihnachten | den Weihnachtsmann kitzelt es im Bart, er schaut nach links und nach rechts, und heraus schauen zwei Mäuschen |
| [`bandtanz`](vorschau/weihnachten/bandtanz_64x16_vorschau.gif) | Weihnachten | der Wichtel bekommt das Paket nicht zugebunden, da spielt er Flöte, und das rote Band tanzt wie eine Schlange und bindet sich selbst zur Schleife |
| [`wackelpudding`](vorschau/weihnachten/wackelpudding_64x16_vorschau.gif) | Weihnachten | der Kater stupst den grünen Wackelpudding an und wackelt mit dem Kopf mit, beim dritten Mal schwingt der Pudding zurück und wirft ihn um |
| [`sonnenmuetze`](vorschau/winter/sonnenmuetze_64x16_vorschau.gif) | Winter | die Wintersonne bibbert, taucht hinter dem Berg unter und kommt mit Bommelmütze und Schal zurück, um über das ganze Tal zu strahlen |
| [`gaehnkette`](vorschau/winter/gaehnkette_64x16_vorschau.gif) | Winter | der Eisbär gähnt, davon gähnen Robbe und Pinguin und schlafen ein, und zuletzt gähnt sogar der Mond und macht das Licht aus |
| [`mondkaese`](vorschau/winter/mondkaese_64x16_vorschau.gif) | Winter | die Maus hält den Vollmond für einen Käse, klettert auf das höchste Dach, knabbert ihn bis auf eine Sichel ab und schläft kugelrund darin ein |
| [`badewelle`](vorschau/winter/badewelle_64x16_vorschau.gif) | Winter | Hase und Fuchs baden gemütlich, da plumpst der dicke Bär dazu, das ganze Wasser schwappt hinaus, und alle drei sitzen verdutzt im Trockenen |
| [`muetzentausch`](vorschau/winter/muetzentausch_64x16_vorschau.gif) | Winter | zwei Pinguine rutschen zusammen, ihre Mützen fliegen hoch und landen vertauscht, beide lachen und watscheln mit der fremden Mütze weiter |
| [`wolkenschaf`](vorschau/winter/wolkenschaf_64x16_vorschau.gif) | Winter | eine kleine Wolke bekommt Kopf und Beine, macht dem Schaf am Himmel alles nach und verabschiedet sich mit ein paar Schneeflocken |
| [`augen_im_wald`](vorschau/winter/augen_im_wald_64x16_vorschau.gif) | Winter | im dunklen Wald leuchten immer mehr Augen auf, der Hase zittert, da geht der Mond auf, und es sind nur Eule, Fuchs und Eichhörnchen |
| [`zeigerkuss`](vorschau/silvester/zeigerkuss_64x16_vorschau.gif) | Silvester | der große Zeiger der Uhr läuft dem kleinen hinterher, um Mitternacht küssen sie sich ganz oben, und rundherum platzt das Feuerwerk |
| [`sonne_feiert_mit`](vorschau/silvester/sonne_feiert_mit_64x16_vorschau.gif) | Silvester | der Mond feiert Silvester ganz allein, da schaut die Sonne mit der Schlafmütze vorbei, stößt mit ihm an und geht gähnend wieder schlafen |
| [`konfettiruessel`](vorschau/silvester/konfettiruessel_64x16_vorschau.gif) | Silvester | der Elefant saugt das ganze Konfetti auf, es kitzelt, und er niest ein riesiges buntes Feuerwerk in die Luft |
| [`feuerwerkknaeuel`](vorschau/silvester/feuerwerkknaeuel_64x16_vorschau.gif) | Silvester | der Kater zieht am leuchtenden Faden der Feuerwerksblüte, sie ribbelt sich Ring für Ring auf, und er spielt mit einem bunten Wollknäuel |
| [`funkenhund`](vorschau/silvester/funkenhund_64x16_vorschau.gif) | Silvester | das Kind malt mit der Wunderkerze einen Hund in die Nachtluft, er wird lebendig, tollt mit ihm durch den Schnee und zerspringt um Mitternacht in lauter Sterne, die als Sternbild am Himmel stehen bleiben |
| [`kuerbiskutsche`](vorschau/silvester/kuerbiskutsche_64x16_vorschau.gif) | Silvester | eine goldene Kutsche mit einem Schimmel fährt durch die Nacht, beim Glockenschlag um Mitternacht macht es puff, da liegt ein Kürbis im Schnee, und ein Mäuschen zuckt mit den Achseln und rollt ihn nach Hause |
| [`rakete_verschlaeft`](vorschau/silvester/rakete_verschlaeft_64x16_vorschau.gif) | Silvester | zwei Raketen zischen los, die dritte schnarcht unter ihrer Schlafmütze weiter, erst der letzte Knall weckt sie, sie saust hastig hinterher und platzt am allergrößten |
| [`netzfeuerwerk`](vorschau/silvester/netzfeuerwerk_64x16_vorschau.gif) | Silvester | die kleine Spinne schaut staunend das Feuerwerk an und spinnt es Faden für Faden nach, bis der Raureif ihr Netz genauso bunt glitzern lässt |
| [`winkekatze`](vorschau/silvester/winkekatze_64x16_vorschau.gif) | Silvester | der Kater winkt der goldenen Winkekatze zurück, erst zaghaft, dann im gleichen Takt, und um Mitternacht klatschen beide die Pfoten aneinander, dass es Glückstaler regnet |
| [`stollenrodeln`](vorschau/advent/stollenrodeln_64x16_vorschau.gif) | Advent | Puderzucker rieselt auf den Christstollen, die Maus hält das für Schnee, rodelt in einer Nussschale hinunter und taucht schneeweiß aus dem Zuckerhaufen auf |
| [`zipfelbaum`](vorschau/advent/zipfelbaum_64x16_vorschau.gif) | Advent | zwei Mäuse halten die grüne Zipfelmütze des schlafenden Wichtels für einen Christbaum und schmücken sie, als er aufwacht, lacht er und lässt sie leuchten |
| [`gluehnase`](vorschau/advent/gluehnase_64x16_vorschau.gif) | Advent | dem Rentier geht die rote Nase aus, der Wichtel schraubt wie bei einer Glühbirne erst eine grüne, dann eine blaue ein, und erst mit der roten strahlt es wieder |
| [`kugelpendel`](vorschau/advent/kugelpendel_64x16_vorschau.gif) | Advent | Kater und Hund stupsen abwechselnd fünf Christbaumkugeln an, klick klack schwingt immer nur die letzte hinaus und zurück |
| [`lebkuchenarzt`](vorschau/advent/lebkuchenarzt_64x16_vorschau.gif) | Advent | dem Lebkuchenmann bricht beim Winken der Arm ab, der Wichtel klebt ihn mit Zuckerguss wieder an und wird zum Dank fest gedrückt |
| [`orgelmaeuse`](vorschau/advent/orgelmaeuse_64x16_vorschau.gif) | Advent | der Wichtel spielt Orgel, bei jedem Ton schaut hinter ihm ein Mäuschen aus einer Pfeife, und beim Schlussakkord singen alle mit |
| [`spiegeltrick`](vorschau/weihnachten/spiegeltrick_64x16_vorschau.gif) | Weihnachten | das Spiegelbild macht dem Weihnachtsmann alles nach, bis ihm der falsche Bart herunterrutscht und im leeren Rahmen der Wichtel steht |
| [`mondteig`](vorschau/weihnachten/mondteig_64x16_vorschau.gif) | Weihnachten | der kleine Engel sticht aus dem Vollmond Sterne aus wie Plätzchen, hängt sie an den Himmel und schläft in der übrigen Sichel ein |
| [`nickduell`](vorschau/weihnachten/nickduell_64x16_vorschau.gif) | Weihnachten | das Rentier nickt dem Schaukelpferd zum Gruß zu, das nickt zurück und hört nicht mehr auf, bis das Rentier schwindelig auf dem Po sitzt |
| [`muetzenfaden`](vorschau/weihnachten/muetzenfaden_64x16_vorschau.gif) | Weihnachten | der Kater zieht am Faden und ribbelt dem Weihnachtsmann die Mütze auf, dann legt er sich selbst als neue Mütze auf den kalten Kopf |
| [`ohrensocken`](vorschau/winter/ohrensocken_64x16_vorschau.gif) | Winter | das Kind zieht dem frierenden Hasen bunte Socken über die Ohren, und sofort kommen zwei weitere Hasen und halten ihm die Ohren hin |
| [`nase_zu`](vorschau/winter/nase_zu_64x16_vorschau.gif) | Winter | beim Versteckspiel hält sich der Eisbär im Schnee die schwarze Nase zu und ist verschwunden, bis ihn der Bommel des Pinguins zum Niesen bringt |
| [`schwanzschal`](vorschau/winter/schwanzschal_64x16_vorschau.gif) | Winter | das Eichhörnchen rutscht zum frierenden Rotkehlchen, legt ihm den buschigen Schwanz um wie einen Schal, und beide schlafen im Schneefall ein |
| [`robbe_am_haken`](vorschau/winter/robbe_am_haken_64x16_vorschau.gif) | Winter | unter dem Eis hängt die Robbe dem angelnden Pinguin erst einen Gummistiefel, dann einen Seestern an den Haken, und zuletzt zieht sie ihn selbst zu sich ins Wasser |
| [`mondkonzert`](vorschau/winter/mondkonzert_64x16_vorschau.gif) | Winter | der Hund heult so schief, dass der Mond sich Ohrenschützer aufsetzt, doch beim zweiten, ganz leisen Lied nimmt er sie ab und wiegt sich im Takt |
| [`kopftausch`](vorschau/winter/kopftausch_64x16_vorschau.gif) | Winter | zwei Schneemänner verbeugen sich so tief, dass die Köpfe herunterkullern, und hastig setzt sich jeder den falschen auf |
| [`eisgesicht`](vorschau/winter/eisgesicht_64x16_vorschau.gif) | Winter | von oben sieht man, wie das Kind mit den Schlittschuhen ein Gesicht aufs Eis malt, das ihm plötzlich zuzwinkert, da plumpst es vor Staunen auf den Po |
| [`funkenstrauss`](vorschau/silvester/funkenstrauss_64x16_vorschau.gif) | Silvester | der Wichtel pflückt von der Leiter aus die Feuerwerksblüten vom Himmel und schenkt Oma den Strauß, der in der Vase weiterfunkelt |
| [`sanduhrwende`](vorschau/silvester/sanduhrwende_64x16_vorschau.gif) | Silvester | nach dem letzten Sandkorn des Jahres drehen Kater und Maus gemeinsam die große Sanduhr um, und nun rieseln bunte Funken |
| [`viertes_blatt`](vorschau/silvester/viertes_blatt_64x16_vorschau.gif) | Silvester | das Glücksschwein findet nur ein dreiblättriges Kleeblatt und lässt die Ohren hängen, bis um Mitternacht ein grüner Funke als viertes Blatt daran landet |
| [`geweihballon`](vorschau/silvester/geweihballon_64x16_vorschau.gif) | Silvester | jeder Luftballon platzt dem Rentier am Geweih, bis die Freunde um Mitternacht ihre Ballons bringen und es bei jedem Peng buntes Konfetti regnet |
| [`kopfkreisel`](vorschau/silvester/kopfkreisel_64x16_vorschau.gif) | Silvester | der Schneemann dreht den Kopf den Raketen nach, bis sein Gesicht hinten feststeckt, und der Hase schiebt ihn an der Möhrennase wieder nach vorn |
| [`mitternachtskueken`](vorschau/silvester/mitternachtskueken_64x16_vorschau.gif) | Silvester | bei jeder Rakete wackelt das Ei auf den Füßen des Pinguins ein bisschen mehr, um Mitternacht springt es auf, und heraus hüpft ein winziges Küken mit Partyhütchen |
| [`falsche_luftschlange`](vorschau/silvester/falsche_luftschlange_64x16_vorschau.gif) | Silvester | die Maus zieht eine Luftschlange nach der anderen vom Sofa, doch die dritte ist der Schwanz der schlafenden Tigerkatze, und sie deckt ihn ganz leise zu |
| [`drachenballon`](vorschau/silvester/drachenballon_64x16_vorschau.gif) | Silvester | der heiße Atem des kleinen Drachen macht den Luftballon immer größer, der hebt ihn über das Dorf bis ins Feuerwerk, dann zischt er im Zickzack zurück |
| [`glaeserklang`](vorschau/silvester/glaeserklang_64x16_vorschau.gif) | Silvester | die Maus tippt fünf Gläser mit dem Löffel an, aus jedem steigt eine bunte Blase, und zuletzt zerplatzen alle zugleich als Feuerwerk |
| [`kaugummi_nuss`](vorschau/advent/kaugummi_nuss_64x16_vorschau.gif) | Advent | der Nussknacker knackt Nuss um Nuss, bis ihm die Maus eine rosa Kugel zuwirft und eine riesige Kaugummiblase in seinem Gesicht zerplatzt |
| [`kerzenhocker`](vorschau/advent/kerzenhocker_64x16_vorschau.gif) | Advent | die erste Adventskerze ist schon ganz heruntergebrannt, da schiebt ihr der Wichtel ein Päckchen unter, und alle vier strahlen auf gleicher Höhe |
| [`kugelschirm`](vorschau/advent/kugelschirm_64x16_vorschau.gif) | Advent | der Kater schüttelt die Schneekugel, bis der kleine Schneemann darin rechtzeitig einen Schirm aufspannt und ihm die Zunge herausstreckt |
| [`bartleine`](vorschau/advent/bartleine_64x16_vorschau.gif) | Advent | die Maus spannt den langen Bart des schlafenden Weihnachtsmanns als Wäscheleine quer durch die Stube, und als er lacht, tanzen alle Socken mit |
| [`ersatzstern`](vorschau/advent/ersatzstern_64x16_vorschau.gif) | Advent | ein Lämpchen der Lichterkette bleibt dunkel, da klettert ein kleiner Stern vom Himmel und setzt sich strahlend in die Lücke |
| [`baumschal`](vorschau/advent/baumschal_64x16_vorschau.gif) | Advent | das Kind wickelt die frierende Tanne in einen langen roten Schal, bis sie wie ein geschmückter Christbaum aussieht und mit den Zweigen winkt |
| [`mausesocke`](vorschau/weihnachten/mausesocke_64x16_vorschau.gif) | Weihnachten | der Weihnachtsmann füllt die großen Socken am Kamin, und in die winzige der Maus steckt er einen riesigen Käse, bis sie sich zum Boden dehnt |
| [`hirten_zaehlen`](vorschau/weihnachten/hirten_zaehlen_64x16_vorschau.gif) | Weihnachten | das Schaf kann nicht einschlafen und zählt in Gedanken Hirten, die über den Zaun springen, bis sich der vierte gleich dazulegt |
| [`mondgarderobe`](vorschau/weihnachten/mondgarderobe_64x16_vorschau.gif) | Weihnachten | der Weihnachtsmann hängt seine Mütze für ein Nickerchen an die Mondsichel, die mit ihr weiterzieht und sie so stolz trägt, dass er sie ihr schenkt |
| [`zuckerski`](vorschau/weihnachten/zuckerski_64x16_vorschau.gif) | Weihnachten | die Maus fährt auf zwei Zuckerstangen das Lebkuchendach hinunter bis vor den Hund, und der schleckt ihr die Ski unter den Füßen weg |
| [`kakao_eis`](vorschau/winter/kakao_eis_64x16_vorschau.gif) | Winter | dem Schneemann ist der Kakao viel zu heiß, da steckt er ein Zweiglein hinein, pustet eiskalt und zieht ein Schokoladeneis am Stiel heraus |
| [`walinsel`](vorschau/winter/walinsel_64x16_vorschau.gif) | Winter | zwei Pinguine stecken ihre Fahne in eine kleine dunkle Insel, da öffnet sie ein Auge, bläst eine Fontäne und schwimmt mit ihnen davon |
| [`kurze_decke`](vorschau/winter/kurze_decke_64x16_vorschau.gif) | Winter | die Decke des Bären reicht nur bis zur Nase oder bis zu den Füßen, bis ihn der Schnee sanft von oben bis unten zudeckt |
| [`hundeengel`](vorschau/winter/hundeengel_64x16_vorschau.gif) | Winter | von oben sieht man, wie der Hund neben dem Kind auch einen Schneeengel macht, mit einem großen Fächer vom wedelnden Schwanz |
| [`dackelpulli`](vorschau/winter/dackelpulli_64x16_vorschau.gif) | Winter | Oma strickt dem frierenden Dackel einen Pullover, doch der ist so lang, dass sie Streifen um Streifen anfügen muss bis zur Schwanzspitze |
| [`russspatzen`](vorschau/winter/russspatzen_64x16_vorschau.gif) | Winter | drei Spatzen wärmen sich auf dem Schornstein, eine Rußwolke färbt sie rabenschwarz, und der Rabe setzt sich erfreut dazu |
| [`robbenschneemann`](vorschau/winter/robbenschneemann_64x16_vorschau.gif) | Winter | die Robbe fängt die Schneekugeln des Pinguins mit der Nase, und mit seiner Mütze obenauf ist der Schneemann auf der Nase fertig |
| [`fliege_fliegt`](vorschau/silvester/fliege_fliegt_64x16_vorschau.gif) | Silvester | die bunte Fliege des Pinguins schlägt mit den Flügeln und flattert davon, bis sie der Robbe stolz am Hals sitzt |
| [`gaehnuhr`](vorschau/silvester/gaehnuhr_64x16_vorschau.gif) | Silvester | kurz vor Mitternacht schläft die große Uhr ein, und die Maus schiebt den Zeiger mit aller Kraft wieder hinauf, bis sie funkensprühend läutet |
| [`krakenfeuerwerk`](vorschau/silvester/krakenfeuerwerk_64x16_vorschau.gif) | Silvester | aus dem Eisloch taucht ein Krake mit einer Wunderkerze in jedem Arm auf und schwingt sie zu einem bunten Feuerrad |
| [`pusteblume`](vorschau/silvester/pusteblume_64x16_vorschau.gif) | Silvester | das Kind bläst eine riesige Pusteblume an, und die Schirmchen steigen in den Nachthimmel und platzen als kleine bunte Feuerwerke |
| [`pfauenrad`](vorschau/silvester/pfauenrad_64x16_vorschau.gif) | Silvester | der Pfau ist neidisch auf das Feuerwerk und schlägt sein Rad auf, so bunt, dass sich alle umdrehen und ihm zujubeln |
| [`chamaeleon`](vorschau/silvester/chamaeleon_64x16_vorschau.gif) | Silvester | das Chamäleon nimmt die Farbe jeder Rakete an, beim großen bunten Knall kommt es durcheinander und ist auf einmal kunterbunt gestreift |
| [`discomond`](vorschau/silvester/discomond_64x16_vorschau.gif) | Silvester | um Mitternacht wird der Mond zur glitzernden Discokugel, bunte Lichter wandern über den Schnee, und zwei Schneemänner tanzen |
| [`konfettihaufen`](vorschau/silvester/konfettihaufen_64x16_vorschau.gif) | Silvester | der Wichtel fegt das Konfetti zusammen, zweimal springt ihm der Welpe in den Haufen, beim dritten Mal springt er selbst |
| [`aquariumbaum`](vorschau/advent/aquariumbaum_64x16_vorschau.gif) | Advent | der Goldfisch pustet bunte Blasen als Kugeln an seine Wasserpflanze, und der Seestern klettert als Spitze ganz nach oben |
| [`zuckerfrisur`](vorschau/advent/zuckerfrisur_64x16_vorschau.gif) | Advent | der Wichtel spritzt dem kahlen Lebkuchenmann eine Zuckerfrisur nach der anderen, bis der Turm umkippt und ihm seine Glatze am besten gefällt |
| [`sternschluckauf`](vorschau/advent/sternschluckauf_64x16_vorschau.gif) | Advent | der Stern auf dem Christbaum hat Schluckauf, die Maus erschreckt ihn mit einem lauten Buh, und nun hat sie ihn selbst |
| [`schaumbart`](vorschau/advent/schaumbart_64x16_vorschau.gif) | Advent | das Rentier putzt sich so gründlich die Zähne, dass ihm der Schaum als weißer Bart herunterhängt wie beim Weihnachtsmann |
| [`kloeppelmuetze`](vorschau/advent/kloeppelmuetze_64x16_vorschau.gif) | Advent | die laute Glocke wirft den Welpen aus dem Körbchen, bis der Wichtel dem Klöppel eine Wollmütze überzieht und es nur noch leise plopp macht |
| [`baum_klopft`](vorschau/advent/baum_klopft_64x16_vorschau.gif) | Advent | das Kind träumt von einem Christbaum, da klopft es, und eine kleine Tanne hüpft herein und knipst ihre Lichter selbst an |
| [`fluegelwaesche`](vorschau/weihnachten/fluegelwaesche_64x16_vorschau.gif) | Weihnachten | dem kleinen Engel sind beim Waschen die Flügel eingelaufen, nun flattert er wie eine Hummel und ist schneller als der große |
| [`kamelrutsche`](vorschau/weihnachten/kamelrutsche_64x16_vorschau.gif) | Weihnachten | das Lamm rutscht jauchzend über die Höcker des liegenden Kamels, und das macht sich extra lang, damit die Rutsche noch schöner wird |
| [`kranzufo`](vorschau/weihnachten/kranzufo_64x16_vorschau.gif) | Weihnachten | ein kleiner grüner Außerirdischer hält den Adventskranz für ein Raumschiff, grüßt höflich und fliegt mit vier eigenen Kerzen davon |
| [`mondnase`](vorschau/winter/mondnase_64x16_vorschau.gif) | Winter | der Junge wirft einen Schneeball in den Himmel, der Mond bekommt ihn genau auf die Nase und schickt lachend eine ganze Schneehaube zurück |
| [`maulwurfbesuch`](vorschau/winter/maulwurfbesuch_64x16_vorschau.gif) | Winter | der Hase trinkt gemütlich Tee in seinem Bau, da bricht der Maulwurf mit gelbem Helm durch die Wand, wird rot vor Verlegenheit und bekommt auch eine Tasse |
| [`schwindelhahn`](vorschau/winter/schwindelhahn_64x16_vorschau.gif) | Winter | der Wind pustet den goldenen Wetterhahn im Kreis, bis ihm schwindelig ist, da kräht der Hahn so laut, dass der Wind erschrocken davonweht |
| [`kuhatem`](vorschau/winter/kuhatem_64x16_vorschau.gif) | Winter | auf dem Pfosten sitzt ein Spatz, vor Kälte ganz blau, die Kuh schnauft ihn dreimal mit warmem Atem an, da wird er wieder braun und kuschelt sich zwischen ihre Hörner |
| [`tausendfuessler`](vorschau/winter/tausendfuessler_64x16_vorschau.gif) | Winter | der Tausendfüßler schlüpft in einen Schlittschuh nach dem anderen, bis die Sonne untergegangen ist, und saust dann im Mondschein über das Eis |
| [`drachenofen`](vorschau/winter/drachenofen_64x16_vorschau.gif) | Winter | zwei durchgefrorene Kinder kommen in die Stube, der kleine Drache legt sich hin, sie hängen ihre Handschuhe an seine Zacken und lehnen sich an seinen warmen Bauch |
| [`zebrastreifen`](vorschau/winter/zebrastreifen_64x16_vorschau.gif) | Winter | kein Auto lässt die Igel über die Straße, da legt sich das Zebra quer über die Fahrbahn, und sie spazieren über den Zebrastreifen |
| [`kopfueberfest`](vorschau/silvester/kopfueberfest_64x16_vorschau.gif) | Silvester | die Häuser hängen von oben herunter, und die Raketen fallen nach unten, da dreht sich das ganze Bild, und man sieht: Die Fledermaus hängt kopfüber am Ast |
| [`leuchtkaefer`](vorschau/silvester/leuchtkaefer_64x16_vorschau.gif) | Silvester | die Rakete macht nur pft und fällt um, da steigen aus der Laterne lauter Leuchtkäfer auf und fliegen dem Kind eine Blume, ein Herz und einen Stern |
| [`giraffenhals`](vorschau/silvester/giraffenhals_64x16_vorschau.gif) | Silvester | hinter der Mauer platzt das Feuerwerk, die Giraffe beugt ihren langen Hals herunter, die kleinen Tiere klettern hinauf, schauen hinüber und rutschen danach wieder herunter |
| [`erdkugel_feiert`](vorschau/silvester/erdkugel_feiert_64x16_vorschau.gif) | Silvester | an der kleinen Erdkugel platzt rundherum ein winziges Feuerwerk nach dem anderen, und der Mond setzt ihr ein Partyhütchen auf |
| [`bauchtrommel`](vorschau/silvester/bauchtrommel_64x16_vorschau.gif) | Silvester | der dicke Bär trommelt sich auf den Bauch, bei jedem Bumm steigt eine Rakete auf, und beim letzten hüpft ihm ein Sternchen aus dem Mund |
| [`laternentanz`](vorschau/silvester/laternentanz_64x16_vorschau.gif) | Silvester | um Mitternacht verneigen sich zwei Straßenlaternen und tanzen, bis der Hund aufwacht, da stehen sie wieder still, nur ihre Mützen haben sie vertauscht |
| [`popcornfeuerwerk`](vorschau/silvester/popcornfeuerwerk_64x16_vorschau.gif) | Silvester | der Topf rumpelt, die Maus setzt sich ein Sieb auf den Kopf, da springt das Popcorn heraus und platzt in der Luft wie ein kleines Feuerwerk |
| [`drachentanz`](vorschau/silvester/drachentanz_64x16_vorschau.gif) | Silvester | ein langer bunter Drache tanzt durch die Neujahrsnacht, da reißt ihm der Wind das Tuch vom Leib, und darunter stehen fünf kleine Mäuse und winken verlegen |
| [`uhrenhamster`](vorschau/silvester/uhrenhamster_64x16_vorschau.gif) | Silvester | ein Hamster treibt im Rad die große Uhr an und schläft kurz vor Mitternacht ein, da hält ihm die Maus eine Möhre hin, er spurtet los, und die Uhr schlägt zwölf |
| [`flammenherz`](vorschau/advent/flammenherz_64x16_vorschau.gif) | Advent | die große Kerze zündet die ausgeblasene kleine wieder an, und wo sich die Flammen berühren, entsteht ein Herz |
| [`kranzschwimmer`](vorschau/advent/kranzschwimmer_64x16_vorschau.gif) | Advent | der Pinguin hält den Adventskranz für einen Schwimmreifen und treibt mit vier Kerzen um den Bauch übers Wasser |
| [`baumfriseur`](vorschau/advent/baumfriseur_64x16_vorschau.gif) | Advent | der Wichtel stutzt den struppigen Christbaum so lange zurecht, bis nur ein winziges Bäumchen mit einer riesigen Kugel übrig ist |
| [`kalendergesicht`](vorschau/advent/kalendergesicht_64x16_vorschau.gif) | Advent | hinter jedem Türchen steckt nur ein rätselhaftes Stück, bis der ganze Weihnachtsmann aus dem Adventskalender zwinkert |
| [`marshmallowmann`](vorschau/advent/marshmallowmann_64x16_vorschau.gif) | Advent | ein Schneemann aus Marshmallows badet im Kakao und schmilzt selig, bis nur sein Lächeln im Schaum schwimmt |
| [`schneckenpost`](vorschau/advent/schneckenpost_64x16_vorschau.gif) | Advent | die Schnecke bringt das Weihnachtspäckchen, doch bis sie beim Hasen ankommt, blühen schon die Blumen |
| [`heiligenschein`](vorschau/weihnachten/heiligenschein_64x16_vorschau.gif) | Weihnachten | der Heiligenschein des Engels rollt davon und landet auf dem Hund, dem prompt Flügel wachsen |
| [`chef_vergessen`](vorschau/weihnachten/chef_vergessen_64x16_vorschau.gif) | Weihnachten | der Schlitten zieht ohne den Weihnachtsmann am Vollmond vorbei und muss im Rückwärtsgang zurück |
| [`eselsohren`](vorschau/weihnachten/eselsohren_64x16_vorschau.gif) | Weihnachten | der Stern blendet das Kind in der Krippe, da legt der Esel sein langes Ohr als Vorhang davor |
| [`stern_laedt`](vorschau/weihnachten/stern_laedt_64x16_vorschau.gif) | Weihnachten | dem Stern geht das Licht aus, er steckt sein Kabel in die Steckdose, lädt sich auf und hüpft zurück auf den Baum |
| [`froschmond`](vorschau/winter/froschmond_64x16_vorschau.gif) | Winter | der Frosch schnappt mit der Zunge erst Schneeflocken, dann den Mond, es wird stockdunkel, und nur sein Bauch leuchtet |
| [`pinguinfrack`](vorschau/winter/pinguinfrack_64x16_vorschau.gif) | Winter | der Pinguin hängt seinen Frack an den Haken und geht baden, da schlüpft die Robbe hinein und stolziert davon |
| [`storchenstiefel`](vorschau/winter/storchenstiefel_64x16_vorschau.gif) | Winter | dem Storch frieren im Schnee die Beine, das Kind bringt ihm einen einzigen Gummistiefel, denn er steht ja immer nur auf einem Bein |
| [`kaengurubeutel`](vorschau/winter/kaengurubeutel_64x16_vorschau.gif) | Winter | das Kind wirft dem Känguru einen Schneeball an die Nase, da kommt aus dem Beutel eine ganze Salve zurück |
| [`strausskopf`](vorschau/winter/strausskopf_64x16_vorschau.gif) | Winter | der Strauß steckt vor Schreck den Kopf in den Schnee und kommt genau hinter der Maus wieder heraus |
| [`rosa_baer`](vorschau/winter/rosa_baer_64x16_vorschau.gif) | Winter | der Eisbär badet mit seiner roten Mütze, kommt rosarot wieder heraus und schüttelt sich, bis auch der Pinguin rosa ist |
| [`waeschetanz`](vorschau/winter/waeschetanz_64x16_vorschau.gif) | Winter | Schlafanzug und Nachthemd frieren auf der Leine steif, springen herunter und tanzen, bis die Sonne sie wieder weich macht |
| [`eisblumenbiene`](vorschau/winter/eisblumenbiene_64x16_vorschau.gif) | Winter | die Biene hält die Eisblumen am Fenster für echte Blüten und friert, bis das Kind ihr eine rote Blume auf den Sims stellt |
| [`baumrakete`](vorschau/silvester/baumrakete_64x16_vorschau.gif) | Silvester | der alte Christbaum hebt wie eine Rakete ab und platzt am Himmel als riesiger Baum aus Lichtern, und wo er stand, wächst ein neues Bäumchen |
| [`loewenmaehne`](vorschau/silvester/loewenmaehne_64x16_vorschau.gif) | Silvester | der kleine Löwe hat noch keine Mähne, da platzt die größte Rakete genau hinter seinem Kopf |
| [`kraftprobe`](vorschau/silvester/kraftprobe_64x16_vorschau.gif) | Silvester | am Hammerspiel scheitern Hase und Bär, erst der Sprung der winzigen Maus lässt die Glocke läuten und das Feuerwerk losgehen |
| [`punktekaefer`](vorschau/silvester/punktekaefer_64x16_vorschau.gif) | Silvester | dem Marienkäfer ohne Punkte fallen um Mitternacht die Funken auf den Rücken, und jeder wird ein Punkt |
| [`feuerwerk_rueckwaerts`](vorschau/silvester/feuerwerk_rueckwaerts_64x16_vorschau.gif) | Silvester | die Maus schiebt den Uhrzeiger zurück, das ganze Feuerwerk läuft rückwärts und geht dann noch einmal los, nur größer |
| [`walfeuerwerk`](vorschau/silvester/walfeuerwerk_64x16_vorschau.gif) | Silvester | der Wal verschluckt eine Rakete, sein Bauch leuchtet immer bunter, und aus dem Blasloch sprüht ein Feuerwerk |
| [`vulkanfest`](vorschau/silvester/vulkanfest_64x16_vorschau.gif) | Silvester | die Raketen wecken den kleinen Vulkan mit der Schneemütze, und er speit lauter bunte Sterne |
| [`tortenmaus`](vorschau/silvester/tortenmaus_64x16_vorschau.gif) | Silvester | eine Kerze nach der anderen verschwindet in der Silvestertorte, dann klappt der Deckel auf, und drei Mäuse feiern darin |
| [`staubsaugerknall`](vorschau/silvester/staubsaugerknall_64x16_vorschau.gif) | Silvester | der Wichtel saugt das Konfetti auf, bis der Beutel riesig wird und platzt, und alles ist bunter als vorher |
| [`krokokerzen`](vorschau/advent/krokokerzen_64x16_vorschau.gif) | Advent | Zwischen den Rückenzacken des Krokodils finden die vier umgekippten Adventskerzen festen Halt |
| [`lebkuchenschnecke`](vorschau/advent/lebkuchenschnecke_64x16_vorschau.gif) | Advent | Die Schnecke trägt ein Lebkuchenhaus, die Mäuse knabbern es heimlich weg und schenken ihr dafür eine rote Christbaumkugel |
| [`kaktusbaum`](vorschau/advent/kaktusbaum_64x16_vorschau.gif) | Advent | Am kleinen Kaktus zerplatzt jede Christbaumkugel, da lässt er aus eigener Kraft bunte Blüten springen |
| [`teig_geht`](vorschau/advent/teig_geht_64x16_vorschau.gif) | Advent | Der Hefeteig geht nicht nur auf, sondern auf zwei Beinen davon, und der Wichtel rennt mit dem Nudelholz hinterher |
| [`fernrohrmaus`](vorschau/advent/fernrohrmaus_64x16_vorschau.gif) | Advent | Im Fernrohr erscheint ein riesiges Ungeheuer, dabei sitzt nur die kleine Maus vor der Linse |
| [`bartspende`](vorschau/advent/bartspende_64x16_vorschau.gif) | Advent | Der Weihnachtsmann schneidet sich den Bart ab und wärmt damit das frisch geschorene Schaf, und ihm wächst mit einem Plopp ein neuer |
| [`kronentausch`](vorschau/weihnachten/kronentausch_64x16_vorschau.gif) | Weihnachten | Die drei Könige verneigen sich so tief, dass ihre Kronen auf Esel, Ochse und Schaf landen |
| [`posaunenmaus`](vorschau/weihnachten/posaunenmaus_64x16_vorschau.gif) | Weihnachten | Aus der stummen Posaune des kleinen Engels purzeln eine Socke, ein Keks und eine verschlafene Maus |
| [`schluesselloch`](vorschau/weihnachten/schluesselloch_64x16_vorschau.gif) | Weihnachten | Durch das Schlüsselloch sieht man den Christbaum und eine rote Mütze, bis ein riesiges Auge zurückschaut |
| [`nilpferdhoehle`](vorschau/winter/nilpferdhoehle_64x16_vorschau.gif) | Winter | Drei Pinguine kuscheln sich im Schneesturm in eine rosa Höhle, die sich als Maul eines gähnenden Nilpferds entpuppt |
| [`panzerkarussell`](vorschau/winter/panzerkarussell_64x16_vorschau.gif) | Winter | Die Schildkröte liegt auf dem Rücken und dreht sich, da wird ihr Panzer zum Karussell für die Mäuse |
| [`schnarchwind`](vorschau/winter/schnarchwind_64x16_vorschau.gif) | Winter | Der schnarchende Bär zieht den Hasen übers Eis hin und her, bis er ihm eine Wäscheklammer auf die Nase setzt |
| [`entenparade`](vorschau/winter/entenparade_64x16_vorschau.gif) | Winter | Die Entenmutter rutscht aus, und alle fünf Küken machen ihr jedes Missgeschick der Reihe nach nach |
| [`yetifoehn`](vorschau/winter/yetifoehn_64x16_vorschau.gif) | Winter | Der nasse Yeti wird geföhnt und bauscht sich zu einer riesigen Fellkugel auf, in der der Wichtel verschwindet |
| [`schneepunkte`](vorschau/winter/schneepunkte_64x16_vorschau.gif) | Winter | Schwarze Punkte im Schnee fangen an zu wandern, und auf einmal steht ein großer Dalmatiner da |
| [`pantoffelrodeln`](vorschau/winter/pantoffelrodeln_64x16_vorschau.gif) | Winter | Zwei Mäuse rodeln in den Pantoffeln des Bären davon, und er saust ihnen in der Badewanne nach |
| [`sterntausch`](vorschau/silvester/sterntausch_64x16_vorschau.gif) | Silvester | Ein müder Stern plumpst ins Meer und schläft, und der Seestern leuchtet an seiner Stelle am Himmel |
| [`flohfest`](vorschau/silvester/flohfest_64x16_vorschau.gif) | Silvester | Unter der Lupe sieht die Maus, wie die Flöhe auf dem schlafenden Hund ihr eigenes Feuerwerk feiern |
| [`ballonhund`](vorschau/silvester/ballonhund_64x16_vorschau.gif) | Silvester | Der Luftballonhund tollt mit dem Welpen, verliert vor Aufregung seine Luft und wird wieder aufgeblasen |
| [`fernsehrakete`](vorschau/silvester/fernsehrakete_64x16_vorschau.gif) | Silvester | Eine Rakete fliegt aus dem Fernseher in die Stube, und der Kater winkt zum Schluss selbst vom Bildschirm |
| [`schirmfeuerwerk`](vorschau/silvester/schirmfeuerwerk_64x16_vorschau.gif) | Silvester | Im Silvesterregen gehen von oben gesehen lauter bunte Schirme auf wie ein großes Feuerwerk |
| [`fensterfeuerwerk`](vorschau/silvester/fensterfeuerwerk_64x16_vorschau.gif) | Silvester | Die Nachbarn zaubern mit ihren Fensterlichtern Raketen, Blumen und ein Herz auf die Hauswand |
| [`kaesefenster`](vorschau/silvester/kaesefenster_64x16_vorschau.gif) | Silvester | Der Flaschengeist zaubert einen so großen Käse, dass sich die Maus ein Fenster zum Feuerwerk hineinnagt |
| [`buntmilch`](vorschau/silvester/buntmilch_64x16_vorschau.gif) | Silvester | Die Kuh frisst das Konfetti auf und gibt bunte Milch, und der weiße Kater wird davon zum Regenbogen |
| [`schreckeier`](vorschau/silvester/schreckeier_64x16_vorschau.gif) | Silvester | Bei jedem Knall legt die Henne vor Schreck ein buntes Ei, und zum Schluss schlüpfen lauter bunte Küken |
| [`spinnenlametta`](vorschau/advent/spinnenlametta_64x16_vorschau.gif) | Advent | Die große Spinne spinnt den kahlen Christbaum ringsum mit silbernen Fäden ein, bis er wie mit Lametta glitzert |
| [`katzenkeks`](vorschau/advent/katzenkeks_64x16_vorschau.gif) | Advent | Der Kater schläft auf dem weichen Teig ein, und aus seinem Abdruck wird ein Keks, der genauso aussieht wie er |
| [`wurmapfel`](vorschau/advent/wurmapfel_64x16_vorschau.gif) | Advent | Im roten Apfel am Christbaum richtet sich ein Wurm mit Zipfelmütze ein Haus mit Fenster, Tür und Schornstein ein |
| [`schlangenstrumpf`](vorschau/advent/schlangenstrumpf_64x16_vorschau.gif) | Advent | Handschuhe und Stiefel passen der frierenden Schlange nicht, da strickt ihr die Maus den längsten Ringelstrumpf der Welt |
| [`flamingostange`](vorschau/advent/flamingostange_64x16_vorschau.gif) | Advent | Die Maus schleckt eine Zuckerstange nach der anderen weg, doch die letzte ist der Hals eines Flamingos |
| [`zitteraal`](vorschau/advent/zitteraal_64x16_vorschau.gif) | Advent | Im Dorf gehen die Lichter aus, da wickelt sich der Zitteraal um den Christbaum und leuchtet in allen Farben |
| [`engelshaar`](vorschau/weihnachten/engelshaar_64x16_vorschau.gif) | Weihnachten | Der kleine Engel kämmt sein langes Haar, und Strähne um Strähne schmückt den Christbaum unten auf der Erde |
| [`sternschlepper`](vorschau/weihnachten/sternschlepper_64x16_vorschau.gif) | Weihnachten | Das Kamel streikt, da werfen die drei Könige ein Seil um den Stern, und der zieht sie alle bis zum Stall |
| [`mondschlitten`](vorschau/weihnachten/mondschlitten_64x16_vorschau.gif) | Weihnachten | Dem Weihnachtsmann bricht der Schlitten entzwei, da nimmt ihn die Mondsichel wie ein Boot auf und fährt mit ihm weiter |
| [`pelikansack`](vorschau/weihnachten/pelikansack_64x16_vorschau.gif) | Weihnachten | Der Sack des Weihnachtsmanns reißt, da trägt der Pelikan alle Geschenke in seinem riesigen Schnabel zum Christbaum |
| [`flockenrad`](vorschau/winter/flockenrad_64x16_vorschau.gif) | Winter | Eine riesige Schneeflocke bleibt aufrecht im Schnee stehen und dreht sich mit drei Mäusen als Riesenrad |
| [`wanderiglu`](vorschau/winter/wanderiglu_64x16_vorschau.gif) | Winter | Die Pinguine bauen ihr Iglu auf einem Hügel, der am Morgen als Schildkröte mit ihnen davonspaziert |
| [`nashornringe`](vorschau/winter/nashornringe_64x16_vorschau.gif) | Winter | Die Mäuse werfen dem schlafenden Nashorn bunte Ringe aufs Horn, und es schleudert jeder genau einen zurück |
| [`keksschuhe`](vorschau/winter/keksschuhe_64x16_vorschau.gif) | Winter | Auf zwei großen Keksen stapft die Maus über den tiefen Schnee, bis sie Hunger bekommt und ihre Schuhe aufisst |
| [`froschkuss`](vorschau/winter/froschkuss_64x16_vorschau.gif) | Winter | Die Prinzessin küsst den eingefrorenen Frosch frei, er küsst sie zurück, und schon ist sie selbst ein Frosch mit Krone |
| [`vogelkoffer`](vorschau/winter/vogelkoffer_64x16_vorschau.gif) | Winter | Der Koffer ist dem kleinen Vogel viel zu schwer, denn darin sitzt die Maus mit der Sonnenbrille |
| [`fledermausglocke`](vorschau/silvester/fledermausglocke_64x16_vorschau.gif) | Silvester | Die Fledermaus schläft in der großen Glocke und wird um Mitternacht zum Klöppel, danach trägt sie Ohrenschützer |
| [`kugelfisch`](vorschau/silvester/kugelfisch_64x16_vorschau.gif) | Silvester | Beim ersten Knall bläst sich der winzige Kugelfisch zur Stachelkugel auf, und der große Hai flieht entsetzt |
| [`feuerwehrfontaene`](vorschau/silvester/feuerwehrfontaene_64x16_vorschau.gif) | Silvester | Die kleine Feuerwehr löscht versehentlich das Feuerwerk und spritzt zur Wiedergutmachung einen Regenbogen |
| [`himmelswischer`](vorschau/silvester/himmelswischer_64x16_vorschau.gif) | Silvester | Nach dem Feuerwerk wischt der Wichtel den verrauchten Himmel mit dem Fensterwischer blank, bis Mond und Sterne strahlen |
| [`klapperschlange`](vorschau/silvester/klapperschlange_64x16_vorschau.gif) | Silvester | Vor der Klapperschlange verstecken sich alle Mäuse, doch sie rasselt nur den besten Takt der Silvesternacht |
| [`funkenigel`](vorschau/silvester/funkenigel_64x16_vorschau.gif) | Silvester | Auf jedem Stachel des Igels bleibt ein Funke sitzen, bis er selbst wie eine riesige Wunderkerze glitzert |
| [`karussellpferd`](vorschau/silvester/karussellpferd_64x16_vorschau.gif) | Silvester | Um Mitternacht springt das weiße Karussellpferd von seiner Stange und galoppiert mitten durch das Feuerwerk |
| [`stelzenmaus`](vorschau/silvester/stelzenmaus_64x16_vorschau.gif) | Silvester | Hinter den großen Bären sieht die Maus nichts vom Feuerwerk, da holt sie Stelzen und landet auf dem besten Platz |
| [`zahnwehnuss`](vorschau/advent/zahnwehnuss_64x16_vorschau.gif) | Advent | Dem Nussknacker tut ein Zahn weh, da holt ihm die Maus eine riesige Nuss aus dem Mund |
| [`wanderkugel`](vorschau/advent/wanderkugel_64x16_vorschau.gif) | Advent | Die schönste Kugel am Christbaum wandert heimlich immer höher, denn sie ist eine Schnecke |
| [`raupenakkordeon`](vorschau/advent/raupenakkordeon_64x16_vorschau.gif) | Advent | Zwei Mäuse zerren an einer dicken Raupe, da klingt sie wie eine Ziehharmonika |
| [`zuckerzaehne`](vorschau/advent/zuckerzaehne_64x16_vorschau.gif) | Advent | Dem kleinen Walross fehlen die Zähne, da bekommt es zwei Zuckerstangen und schleckt sie auf |
| [`elefantenversteck`](vorschau/advent/elefantenversteck_64x16_vorschau.gif) | Advent | Der große Elefant versteckt sich hinter dem winzigen Christbaum, und die Maus findet ihn nicht |
| [`krebsgirlande`](vorschau/advent/krebsgirlande_64x16_vorschau.gif) | Advent | Der Krebs schnippelt ein Papier krumm und zieht es zu einer Girlande aus tanzenden Krebsen auseinander |
| [`matroschka`](vorschau/advent/matroschka_64x16_vorschau.gif) | Advent | In der Puppe steckt eine kleinere und noch eine kleinere, und aus der winzigsten springt ein riesiger Bär |
| [`dampferschornstein`](vorschau/weihnachten/dampferschornstein_64x16_vorschau.gif) | Weihnachten | Im Nebel steigt der Weihnachtsmann in den falschen Schornstein, er gehört einem Dampfer auf hoher See |
| [`glockenkleid`](vorschau/weihnachten/glockenkleid_64x16_vorschau.gif) | Weihnachten | Die Maus hat kein Kleid für den Tanz, da schlüpft sie in ein goldenes Glöckchen |
| [`heuperuecke`](vorschau/weihnachten/heuperuecke_64x16_vorschau.gif) | Weihnachten | Das Kind in der Krippe weint, bis der Esel niest und das Heu als Frisur auf dem Ochsen landet |
| [`giraffeniglu`](vorschau/winter/giraffeniglu_64x16_vorschau.gif) | Winter | Die frierende Giraffe kriecht zu den Pinguinen ins Iglu, da ragt ihr Hals oben aus dem Dach |
| [`gemalte_tuer`](vorschau/winter/gemalte_tuer_64x16_vorschau.gif) | Winter | Der Hase malt eine Tür auf die Schneewand und schlüpft hindurch, der Fuchs stößt sich die Nase |
| [`flockenschirme`](vorschau/winter/flockenschirme_64x16_vorschau.gif) | Winter | Drei Mäuse segeln mit Schneeflocken als Fallschirm vom Ast, der dicke Bär plumpst tief in den Schnee |
| [`netztrampolin`](vorschau/winter/netztrampolin_64x16_vorschau.gif) | Winter | Die Mäuse hüpfen im Spinnennetz Trampolin, und der Bär fliegt bis hinauf auf die Mondsichel |
| [`zugvoegel`](vorschau/winter/zugvoegel_64x16_vorschau.gif) | Winter | Drei frierende Vögel nehmen einfach den Zug in den Süden und steigen am Strand wieder aus |
| [`wolfspelz`](vorschau/winter/wolfspelz_64x16_vorschau.gif) | Winter | Der Wolf schleicht sich im Schafspelz in die Herde, doch darunter stecken lauter Wölfe |
| [`kuhflecken`](vorschau/winter/kuhflecken_64x16_vorschau.gif) | Winter | Die Kuh niest dem Schneemann ihre Flecken an den Bauch und bekommt lauter Herzen zurück |
| [`ampelmaennchen`](vorschau/silvester/ampelmaennchen_64x16_vorschau.gif) | Silvester | Um Mitternacht leuchten das rote und das grüne Ampelmännchen zugleich, steigen heraus und tanzen |
| [`kokonmitternacht`](vorschau/silvester/kokonmitternacht_64x16_vorschau.gif) | Silvester | Die Raupe wickelt sich ein, und um Mitternacht schlüpft ein Schmetterling so bunt wie das Feuerwerk |
| [`sternbildbaer`](vorschau/silvester/sternbildbaer_64x16_vorschau.gif) | Silvester | Der große Sternenbär steigt vom Himmel und tanzt mit dem kleinen Bären durch den Schnee |
| [`froschklee`](vorschau/silvester/froschklee_64x16_vorschau.gif) | Silvester | Das riesige vierblättrige Kleeblatt sind in Wahrheit vier Frösche, die mit dem Glücksschwein feiern |
| [`hasenzauber`](vorschau/silvester/hasenzauber_64x16_vorschau.gif) | Silvester | Der Hase zaubert den Zauberer weg und zieht ihn am Bart wieder aus dem Zylinder |
| [`turmgorilla`](vorschau/silvester/turmgorilla_64x16_vorschau.gif) | Silvester | Der riesige Gorilla klettert am Turm hinauf, will nur das Feuerwerk sehen, und es regnet Bananen |
| [`schattenfest`](vorschau/silvester/schattenfest_64x16_vorschau.gif) | Silvester | Kater, Hund und Maus schlafen, da feiern ihre Schatten an der Wand ein eigenes Fest |
| [`kuhsprung`](vorschau/silvester/kuhsprung_64x16_vorschau.gif) | Silvester | Zweimal scheitert die Kuh, da macht sich der Mond klein, und sie springt über ihn hinweg |
| [`sehrohr`](vorschau/silvester/sehrohr_64x16_vorschau.gif) | Silvester | Das Sehrohr der Maus neckt den Pinguin und hebt ihn dann zum besten Platz für das Feuerwerk hinauf |
| [`golfmaus`](vorschau/advent/golfmaus_64x16_vorschau.gif) | Advent | Die Maus schlägt mit der Zuckerstange drei Christbaumkugeln ins Loch, und der Maulwurf hebt ein fertig geschmücktes Bäumchen heraus |
| [`packmaschine`](vorschau/advent/packmaschine_64x16_vorschau.gif) | Advent | Der Kater schläft auf dem Band der Packmaschine ein und kommt als Päckchen mit Ohren und wedelndem Schwanz wieder heraus |
| [`lebkuchenlang`](vorschau/advent/lebkuchenlang_64x16_vorschau.gif) | Advent | Die Maus rollt den kleinen Lebkuchenmann mit dem Nudelholz so lang, dass er an den Stern reicht und sich dann zur Rutsche biegt |
| [`laternenfisch`](vorschau/advent/laternenfisch_64x16_vorschau.gif) | Advent | Der furchterregende Laternenfisch hängt sein Licht auf die Koralle, die wie ein Christbaum aufleuchtet |
| [`goldigel`](vorschau/advent/goldigel_64x16_vorschau.gif) | Advent | Der Igel kugelt durch den Goldglitzer und landet als stachliger Stern auf der Spitze des Christbaums |
| [`kranstern`](vorschau/advent/kranstern_64x16_vorschau.gif) | Advent | Der Arm des kleinen Krans ist zu kurz, da verbeugt sich der Christbaum und lässt sich den Stern aufsetzen |
| [`drei_hoecker`](vorschau/weihnachten/drei_hoecker_64x16_vorschau.gif) | Weihnachten | Für den dritten König ist kein Platz mehr auf dem Kamel, da wächst ihm mit einem Plopp ein dritter Höcker |
| [`deckenbeine`](vorschau/weihnachten/deckenbeine_64x16_vorschau.gif) | Weihnachten | Vier Rentierbeine brechen durch die Stubendecke, das Kind zieht ihnen bunte Socken an, und zum Dank fallen vier Päckchen herunter |
| [`sternstoeckchen`](vorschau/weihnachten/sternstoeckchen_64x16_vorschau.gif) | Weihnachten | Der Hund bringt dem Hirten statt des Stöckchens einen leuchtenden Stern, und der findet seinen Platz über dem Stall |
| [`elefantenpaket`](vorschau/weihnachten/elefantenpaket_64x16_vorschau.gif) | Weihnachten | Im Paket mit Ohren und Rüssel steckt wirklich ein Elefant, doch er ist nur der Bote für ein winziges Päckchen |
| [`mammutpony`](vorschau/winter/mammutpony_64x16_vorschau.gif) | Winter | Das Mammut läuft überall dagegen, bis ihm die Maus die Haare mit einer roten Schleife aus den Augen bindet |
| [`schalnudel`](vorschau/winter/schalnudel_64x16_vorschau.gif) | Winter | Die Ziege schlürft den Schal des Schneemanns auf wie eine Nudel, bis sich beide an der Nase berühren |
| [`gefrorene_noten`](vorschau/winter/gefrorene_noten_64x16_vorschau.gif) | Winter | Die Noten des Vogels gefrieren in der Luft zu Eisklötzen, bis die Sonne kommt und alle auf einmal klingen |
| [`eiswagen`](vorschau/winter/eiswagen_64x16_vorschau.gif) | Winter | Der schmelzende Schneemann steigt in den Eiswagen und fährt vergnügt durch die Blumenwiese |
| [`ameisenbett`](vorschau/winter/ameisenbett_64x16_vorschau.gif) | Winter | Winzige Ameisen tragen den schnarchenden Bären aus dem Schnee in seine warme Höhle und decken ihn zu |
| [`kugelschnecke`](vorschau/winter/kugelschnecke_64x16_vorschau.gif) | Winter | Die Schnecke rollt als Schneeball über den schlafenden Hasen hinweg und gewinnt das Rennen |
| [`hausmuetze`](vorschau/winter/hausmuetze_64x16_vorschau.gif) | Winter | Das kleine Haus bibbert im Schneesturm, bis Kind und Hund ihm eine riesige Bommelmütze aufsetzen |
| [`tintennacht`](vorschau/silvester/tintennacht_64x16_vorschau.gif) | Silvester | Die Sonne will nicht untergehen, da spritzt der Tintenfisch den Himmel dunkel, und das Feuerwerk kann beginnen |
| [`glueckmagnet`](vorschau/silvester/glueckmagnet_64x16_vorschau.gif) | Silvester | Der Magnet der Maus zieht Taler, Kleeblatt und Hufeisen an, und zuletzt kommt das Glücksschwein selbst geflogen |
| [`pilzpunkte`](vorschau/silvester/pilzpunkte_64x16_vorschau.gif) | Silvester | Die weißen Punkte des Fliegenpilzes steigen als Raketen auf und kehren als bunte Punkte zurück |
| [`schatzkiste`](vorschau/silvester/schatzkiste_64x16_vorschau.gif) | Silvester | Die Piratenmaus gräbt eine Truhe aus, in der ein ganzes Feuerwerk und ein Stück Käse stecken |
| [`flaschenschiff`](vorschau/silvester/flaschenschiff_64x16_vorschau.gif) | Silvester | Um Mitternacht springt der Korken heraus, und das Schiff segelt aus seiner Flasche mitten ins Feuerwerk |
| [`quallenfeuerwerk`](vorschau/silvester/quallenfeuerwerk_64x16_vorschau.gif) | Silvester | Für das traurige Seepferdchen steigen die Quallen vom Meeresgrund auf und leuchten wie Raketen |
| [`eulenuhr`](vorschau/silvester/eulenuhr_64x16_vorschau.gif) | Silvester | In den Augen der großen Eule drehen sich Uhrzeiger, und um Mitternacht sprüht darin das Feuerwerk |
| [`wunschbrunnen`](vorschau/silvester/wunschbrunnen_64x16_vorschau.gif) | Silvester | Nach dem dritten Taler der Maus sprüht der Wunschbrunnen eine goldene Fontäne in den Himmel |
| [`knabberherz`](vorschau/advent/knabberherz_64x16_vorschau.gif) | Advent | Die Maus knabbert aus drei runden Lebkuchen eine Mondsichel, einen Stern und ein Herz, und das Herz schenkt sie der anderen Maus |
| [`muetzenzwiebel`](vorschau/advent/muetzenzwiebel_64x16_vorschau.gif) | Advent | Unter der Mütze des Weihnachtsmanns sitzt eine kleinere und darunter noch eine, bis zuletzt ein Mäuschen zurückgrüßt |
| [`zimtschnecken`](vorschau/advent/zimtschnecken_64x16_vorschau.gif) | Advent | Vier Zimtschnecken strecken auf dem Backblech Fühler aus und kriechen davon, und die Maus reitet auf der letzten mit |
| [`sockentheater`](vorschau/advent/sockentheater_64x16_vorschau.gif) | Advent | Eine rote und eine grüne Socke streiten sich hinter der Kiste und küssen sich, dann verbeugen sich die zwei Mäuse, die darin stecken |
| [`pfotenpapier`](vorschau/advent/pfotenpapier_64x16_vorschau.gif) | Advent | Kater und Maus tappen mit bunten Pfoten über das weiße Geschenkpapier, und das Geschenk wird das schönste von allen |
| [`paketbaum`](vorschau/advent/paketbaum_64x16_vorschau.gif) | Advent | Die Maus gießt ein eingepflanztes Päckchen, daraus wächst ein Baum voller Geschenke, und für jedes Tier fällt eines herunter |
| [`igelbuerste`](vorschau/advent/igelbuerste_64x16_vorschau.gif) | Advent | Der Weihnachtsmann kämmt sich verschlafen den Bart, bis die Bürste kichert, denn es ist der Igel |
| [`schirmbaum`](vorschau/advent/schirmbaum_64x16_vorschau.gif) | Advent | Der Wichtel steckt drei grüne Regenschirme übereinander auf eine Stange, und fertig ist der leuchtende Christbaum |
| [`atemwiege`](vorschau/weihnachten/atemwiege_64x16_vorschau.gif) | Weihnachten | Ochse und Esel pusten abwechselnd gegen die Krippe, die schaukelt wie eine Wiege, und das Kind schläft ein |
| [`glaskugelmaus`](vorschau/weihnachten/glaskugelmaus_64x16_vorschau.gif) | Weihnachten | Die Maus rollt in einer Glaskugel durch die Stube und über den Kater hinweg, bis sie winkend am Christbaum hängt |
| [`ohrenpropeller`](vorschau/winter/ohrenpropeller_64x16_vorschau.gif) | Winter | Der Hase lässt seine langen Ohren kreisen wie einen Propeller und hebt vor der Nase des Fuchses ab |
| [`erdmaennchen`](vorschau/winter/erdmaennchen_64x16_vorschau.gif) | Winter | Fünf Erdmännchen schauen im Takt nach links und rechts, nur das kleinste schaut falsch und sieht als Einziges den Schneeball kommen |
| [`spatzenhotel`](vorschau/winter/spatzenhotel_64x16_vorschau.gif) | Winter | In das winzige Vogelhaus schlüpfen immer mehr Vögel, und als auch die dicke Eule hineinwill, schießen alle oben heraus |
| [`farbrolle`](vorschau/winter/farbrolle_64x16_vorschau.gif) | Winter | Der Wichtel streicht mit der Farbrolle den Herbst weiß und den Hasen gleich mit, da streicht der Hase ihn zum Schneemann |
| [`dackelbruecke`](vorschau/winter/dackelbruecke_64x16_vorschau.gif) | Winter | Die Eisschollen treiben auseinander, und der Dackel wird länger und länger, bis die Maus über ihn hinüberlaufen kann |
| [`spiegelfleck`](vorschau/winter/spiegelfleck_64x16_vorschau.gif) | Winter | Der Kater jagt einem Lichtfleck nach, bis ihm der Schneemannkopf auf den Ohren sitzt, und am Zaun kichert die Maus mit dem Spiegel |
| [`yetifoto`](vorschau/winter/yetifoto_64x16_vorschau.gif) | Winter | Das Kind sucht den Yeti vergeblich und knipst sich selbst, doch auf dem Bild macht ihm der Yeti Hasenohren |
| [`uhrstriche`](vorschau/silvester/uhrstriche_64x16_vorschau.gif) | Silvester | Die Leuchtstriche der Digitaluhr legen sich zu Haus, Fisch und Rakete und rieseln nach dem Knall als vier Nullen herunter |
| [`ringelkorken`](vorschau/silvester/ringelkorken_64x16_vorschau.gif) | Silvester | Das Glücksschwein zieht mit seinem Ringelschwanz den Korken aus der großen Flasche, und es sprüht bunt über alle |
| [`zweiter_mond`](vorschau/silvester/zweiter_mond_64x16_vorschau.gif) | Silvester | Der gelbe Luftballon steht wie ein zweiter Mond am Himmel, der echte schielt verdutzt hinüber, bis eine Rakete ihn in Sterne zerplatzen lässt |
| [`konfettischneemann`](vorschau/silvester/konfettischneemann_64x16_vorschau.gif) | Silvester | Die Kinder rollen am Neujahrsmorgen einen Schneemann aus Konfettischnee, er muss niesen, und nun sind sie selbst bunt |
| [`froschfontaene`](vorschau/silvester/froschfontaene_64x16_vorschau.gif) | Silvester | Der Springbrunnen ist zugefroren, da spritzen fünf Frösche bunte Wasserbögen und zuletzt einen Regenbogen in die Nacht |
| [`teppichflug`](vorschau/silvester/teppichflug_64x16_vorschau.gif) | Silvester | Der ausgeklopfte Teppich muss niesen, reißt sich los und fliegt mit der Maus durch das Feuerwerk |
| [`gluecksrad`](vorschau/silvester/gluecksrad_64x16_vorschau.gif) | Silvester | Dreimal bleibt das Glücksrad auf Schwarz stehen, um Mitternacht sprüht es alle Farben davon und ist ganz aus Gold |
| [`nilpferdwalzer`](vorschau/silvester/nilpferdwalzer_64x16_vorschau.gif) | Silvester | Das Nilpferd im rosa Röckchen tanzt federleicht, doch nach dem letzten Sprung hüpfen alle Mäuse, und die Sterne purzeln herunter |
| [`knallfrisur`](vorschau/silvester/knallfrisur_64x16_vorschau.gif) | Silvester | Bei jedem Knall trägt das Schaf eine neue bunte Frisur, und die letzte landet auf der Maus |
| [`zuckerlimbo`](vorschau/advent/zuckerlimbo_64x16_vorschau.gif) | Advent | Hase und Kater tanzen Limbo unter der Zuckerstange, bis sie zu tief hängt, da knabbert die Maus ein Stück heraus und spaziert hindurch |
| [`wolkenmilch`](vorschau/advent/wolkenmilch_64x16_vorschau.gif) | Advent | Der kleine Engel drückt eine Wolke über dem dunklen Kakao des Weihnachtsmanns aus, und das letzte Wölkchen wird zur Sahnehaube |
| [`lochsocke`](vorschau/advent/lochsocke_64x16_vorschau.gif) | Advent | Die große Socke wird einfach nicht voll, denn vorn ist ein Loch, und dort lädt die Maus alle Päckchen auf ihr Wägelchen |
| [`ofenkino`](vorschau/advent/ofenkino_64x16_vorschau.gif) | Advent | Kater, Maus und Hase sitzen vor dem Backofen wie im Kino, bis der tanzende Lebkuchenmann herauskommt und sich verbeugt |
| [`zuckerbart`](vorschau/advent/zuckerbart_64x16_vorschau.gif) | Advent | Der Wichtel dreht dem Weihnachtsmann einen neuen Bart aus rosa Zuckerwatte, doch das Rentier schleckt ihn bis auf den Schnurrbart weg |
| [`keksturm`](vorschau/advent/keksturm_64x16_vorschau.gif) | Advent | Die Maus reicht vom Keksturm nicht an den Stern, isst vor Kummer alle Kekse auf und hüpft dann kugelrund bis zu ihm hinauf |
| [`bandachterbahn`](vorschau/advent/bandachterbahn_64x16_vorschau.gif) | Advent | Das rote Geschenkband legt Hügel und Looping durch die Stube, und zwei Mäuse fahren in der Nussschale darauf Achterbahn |
| [`rollkeks`](vorschau/advent/rollkeks_64x16_vorschau.gif) | Advent | Maus, Hase und Kater jagen einem rollenden Keks nach, bis er sich umdreht, grinst und nun sie verfolgt |
| [`sternbesen`](vorschau/weihnachten/sternbesen_64x16_vorschau.gif) | Weihnachten | Der große Stern fegt mit seinem goldenen Schweif den zugeschneiten Stall frei, und das Schaf findet zur Krippe |
| [`strohkitzel`](vorschau/weihnachten/strohkitzel_64x16_vorschau.gif) | Weihnachten | Die Gaben der drei Könige trösten das weinende Kind nicht, erst die Maus bringt es mit einem Strohhalm zum Lachen |
| [`schneeballei`](vorschau/winter/schneeballei_64x16_vorschau.gif) | Winter | Der Pinguin brütet geduldig auf einem Schneeball, und heraus schlüpft ein winziger Schneemann |
| [`eisspiegel`](vorschau/winter/eisspiegel_64x16_vorschau.gif) | Winter | Das Spiegelbild des tanzenden Pinguins tanzt einfach allein weiter, denn unter dem Eis schwimmt ein zweiter Pinguin kopfunter |
| [`ruessellift`](vorschau/winter/ruessellift_64x16_vorschau.gif) | Winter | Der Elefant hebt die Maus mit dem Rüssel immer wieder auf den Rodelhügel, bis er selbst hinuntersaust |
| [`maulwurfbahn`](vorschau/winter/maulwurfbahn_64x16_vorschau.gif) | Winter | Der Maulwurf holt Hase und Maus aus dem Schneesturm ab und bringt sie mit seiner Untergrundbahn in die Sonne |
| [`fuchsfeuer`](vorschau/winter/fuchsfeuer_64x16_vorschau.gif) | Winter | Der Schwanz des laufenden Fuchses zaubert grünes Nordlicht an den Himmel, und das Fuchskind malt ein rosa Herz dazu |
| [`walfaehre`](vorschau/winter/walfaehre_64x16_vorschau.gif) | Winter | Drei Pinguine fahren im Maul des Wals über das Meer, zwei steigen brav aus, der dritte kommt mit der Fontäne heraus |
| [`mondseil`](vorschau/silvester/mondseil_64x16_vorschau.gif) | Silvester | Der dicke Mond hüpft über eine Luftschlange, die zwei Sterne schwingen, verheddert sich und landet lachend auf dem Dach |
| [`himmelspuzzle`](vorschau/silvester/himmelspuzzle_64x16_vorschau.gif) | Silvester | Der Nachthimmel ist ein Puzzle, das letzte Teil liegt unter dem schlafenden Hund, und mit ihm wird das Feuerwerk lebendig |
| [`schneckentroete`](vorschau/silvester/schneckentroete_64x16_vorschau.gif) | Silvester | Die Schnecke hat keine Papiertröte, da rollt sich um Mitternacht ihr Schneckenhaus als riesige Tröte aus |
| [`raketenmama`](vorschau/silvester/raketenmama_64x16_vorschau.gif) | Silvester | Die kleinste Rakete macht nur pft, da nimmt die Mutter sie mit, und zusammen werden sie die größte Blume mit Herz |
| [`kaeseuhr`](vorschau/silvester/kaeseuhr_64x16_vorschau.gif) | Silvester | Bei jedem Glockenschlag frisst die Maus ein Stück der Käseuhr, bis sie kugelrund im Rahmen sitzt und selbst die Uhr ist |
| [`farbwippe`](vorschau/silvester/farbwippe_64x16_vorschau.gif) | Silvester | Der Bär springt auf die Wippe, Farbe klatscht als Feuerwerk an den Himmel, und zuletzt fliegt die Maus kunterbunt hinterher |
| [`dinotanz`](vorschau/silvester/dinotanz_64x16_vorschau.gif) | Silvester | Um Mitternacht tanzt das Dinosaurierskelett im Museum, und als die Maus nachschaut, verrät es nur das Partyhütchen |
| [`waschtrommel`](vorschau/silvester/waschtrommel_64x16_vorschau.gif) | Silvester | Die bunten Socken kreisen immer schneller, bis hinter dem Fenster der Waschmaschine ein Feuerwerk sprüht und der Kater Socken auf den Ohren hat |
| [`zuckerzebra`](vorschau/advent/zuckerzebra_64x16_vorschau.gif) | Advent | Zebra schleckt an der großen Zuckerstange, bei jedem Schleck wandert ein roter Streifen auf sein Fell, am Ende schleckt die Maus am Zebra |
| [`geweihgirlande`](vorschau/advent/geweihgirlande_64x16_vorschau.gif) | Advent | Rentier hat nur zwei winzige Stummel, die Maus hängt Kugeln daran, und das Geweih wächst vor Freude voller Kugeln über das ganze Bild |
| [`mondbaum`](vorschau/advent/mondbaum_64x16_vorschau.gif) | Advent | Astronaut stellt auf dem Mond einen Christbaum auf, und die aufgehende Erde setzt sich als Kugel auf die Spitze |
| [`sternbergwerk`](vorschau/advent/sternbergwerk_64x16_vorschau.gif) | Advent | Wichtel hackt goldene Sterne aus dem Berg in seinen Wagen, draußen kippt der Wagen um, und die Sterne fliegen an den leeren Himmel |
| [`wandrentier`](vorschau/advent/wandrentier_64x16_vorschau.gif) | Advent | Rentierkopf an der Stubenwand stibitzt Kekse, und draußen im Schnee steht das ganze Rentier, das nur den Kopf durch die Wand gesteckt hat |
| [`kehrseite`](vorschau/weihnachten/kehrseite_64x16_vorschau.gif) | Weihnachten | Stolzer Christbaum dreht sich um und ist hinten ganz kahl, da schmückt ihm die Maus auch die Rückseite |
| [`katzenkopie`](vorschau/weihnachten/katzenkopie_64x16_vorschau.gif) | Weihnachten | Wichtel kopiert sein einziges Geschenk, da springt der Kater auf den Kopierer, und lauter Kater laufen heraus |
| [`schleifenwichtel`](vorschau/weihnachten/schleifenwichtel_64x16_vorschau.gif) | Weihnachten | Der letzte Karton bekommt Arme und Beine, wickelt den Wichtel in rotes Papier und stellt ihn mit Schleife unter den Christbaum |
| [`kranzkarussell`](vorschau/weihnachten/kranzkarussell_64x16_vorschau.gif) | Weihnachten | Drei Mäuse hängen am Adventskranz, der Kater stupst ihn an, und sie fliegen im Kreis wie im Kettenkarussell, bis dem Kater schwindelig ist |
| [`schattenbaum`](vorschau/weihnachten/schattenbaum_64x16_vorschau.gif) | Weihnachten | Maus mit winzigem Zweiglein holt die Laterne, und an der Wand wächst sein Schatten zu einem riesigen Christbaum voller Glühwürmchen |
| [`eiswuerfelbaer`](vorschau/winter/eiswuerfelbaer_64x16_vorschau.gif) | Winter | Eisbär treibt auf seiner Scholle, das Meer sinkt und sinkt, denn es ist ein Glas Limonade, aus dem ein Kind trinkt |
| [`sommerpumpe`](vorschau/winter/sommerpumpe_64x16_vorschau.gif) | Winter | Maus pumpt das Thermometer auf Sommer, der Schneemann schmilzt, sie lässt die Luft wieder heraus und bekommt seinen Schal |
| [`muetzenangel`](vorschau/winter/muetzenangel_64x16_vorschau.gif) | Winter | Pinguin hängt Mützen statt Köder an die Angel und wärmt damit die Fische und zuletzt sogar den Wal |
| [`schneestorch`](vorschau/winter/schneestorch_64x16_vorschau.gif) | Winter | Storch bringt Schneemann und Schneefrau ein Bündel, und heraus schaut ein winziger Schneemann |
| [`mondjojo`](vorschau/winter/mondjojo_64x16_vorschau.gif) | Winter | Yeti spielt mit dem Mond Jo-Jo, bis dem ganz schwindelig ist und er lachend an den Himmel zurückspringt |
| [`schneesumo`](vorschau/winter/schneesumo_64x16_vorschau.gif) | Winter | Zwei dicke Schneemänner ringen Sumo, und aus der Schneewolke kommt ein einziger mit zwei Köpfen heraus |
| [`nordpolstange`](vorschau/winter/nordpolstange_64x16_vorschau.gif) | Winter | Die Stange am Nordpol ist eine Zuckerstange, der Eisbär schleckt sie auf und ist mit der goldenen Kugel auf dem Kopf selbst der Nordpol |
| [`papageienlicht`](vorschau/silvester/papageienlicht_64x16_vorschau.gif) | Silvester | Papagei spannt vor der Lampe des Leuchtturms die Flügel auf, und statt des weißen Strahls streicht ein Regenbogen über das Meer |
| [`wetterfrosch`](vorschau/silvester/wetterfrosch_64x16_vorschau.gif) | Silvester | Frosch im Glas klettert die Leiter hinauf, Sprosse für Sprosse wechselt draußen das Wetter, und ganz oben platzt das Feuerwerk |
| [`huetchenspiel`](vorschau/silvester/huetchenspiel_64x16_vorschau.gif) | Silvester | Kater sucht die Maus unter drei Partyhüten, dabei sitzt sie längst unter dem Hut auf seinem Kopf |
| [`kleinwagen`](vorschau/silvester/kleinwagen_64x16_vorschau.gif) | Silvester | Aus einem winzigen Auto steigen Maus, Hase, Bär und zuletzt der Elefant, der das Auto auf dem Rüssel trägt |
| [`hulasaturn`](vorschau/silvester/hulasaturn_64x16_vorschau.gif) | Silvester | Saturn schwingt seinen Ring als Hula-Hoop-Reifen und schenkt dem kleinen Mond einen passenden |
| [`schneckenplatte`](vorschau/silvester/schneckenplatte_64x16_vorschau.gif) | Silvester | Die Schallplatte zerbricht, da legt sich die Schnecke mit ihrem runden Haus auf den Plattenspieler, und alle tanzen weiter |
| [`brummkreisel`](vorschau/silvester/brummkreisel_64x16_vorschau.gif) | Silvester | Maus pumpt den bunten Kreisel an, dem Kater wird schwindelig, und um Mitternacht hebt der Kreisel mit ihr ab |
| [`besenblume`](vorschau/silvester/besenblume_64x16_vorschau.gif) | Silvester | Schornsteinfeger zieht seinen Besen als Feuerwerksblume aus drei Schornsteinen, aus dem vierten kommt die verschlafene Eule |
| [`aufklappbuch`](vorschau/silvester/aufklappbuch_64x16_vorschau.gif) | Silvester | Maus blättert im Klappbuch, erst steht ein Haus auf, dann ein Schiff, dann eine Rakete, die aus dem Buch heraus in den Himmel fliegt |
| [`briefvoegel`](vorschau/advent/briefvoegel_64x16_vorschau.gif) | Advent | Der volle Briefkasten lässt seine Wunschzettel frei, sie bekommen Flügel und lassen sich beim Weihnachtsmann auf Mütze und Armen nieder |
| [`kugelschlange`](vorschau/advent/kugelschlange_64x16_vorschau.gif) | Advent | Lange gelbe Schlange verschluckt vier Christbaumkugeln, ringelt sich um den kahlen Baum und leuchtet als Lichterkette |
| [`greifautomat`](vorschau/advent/greifautomat_64x16_vorschau.gif) | Advent | Die Klaue des Greifautomaten verliert den Teddy zweimal, beim dritten Mal hält er sich selbst fest und kommt zum Kind |
| [`langer_baum`](vorschau/advent/langer_baum_64x16_vorschau.gif) | Advent | Kleine Lok zieht einen Christbaum, der nicht aufhören will, aufgestellt reicht er bis zum Mond, der sich als Kugel daran hängt |
| [`faltvogel`](vorschau/advent/faltvogel_64x16_vorschau.gif) | Advent | Maus faltet Goldpapier zu Hut, Schiff und Vogel, der Vogel fliegt los und setzt sich als Spitze auf den Christbaum |
| [`lamabaum`](vorschau/weihnachten/lamabaum_64x16_vorschau.gif) | Weihnachten | Lama spuckt die bunten Kugeln genau an den Christbaum, der Stern landet dem Wichtel auf der Mütze |
| [`wuermchenstern`](vorschau/weihnachten/wuermchenstern_64x16_vorschau.gif) | Weihnachten | Eine Wolke verdeckt den Stern, da bilden Glühwürmchen einen neuen und führen die drei Könige zum Stall |
| [`kreiderentier`](vorschau/weihnachten/kreiderentier_64x16_vorschau.gif) | Weihnachten | Kind malt ein Rentier an die Tafel und vergisst ein Bein, es kippt um, bekommt das vierte und springt aus der Tafel |
| [`kugelbahn`](vorschau/weihnachten/kugelbahn_64x16_vorschau.gif) | Weihnachten | Goldene Kugel rollt die Girlande am Christbaum hinunter, knipst die Lichter an und fliegt von der Schanze auf die Spitze |
| [`dosentelefon`](vorschau/weihnachten/dosentelefon_64x16_vorschau.gif) | Weihnachten | Kind spricht seinen Wunsch ins Dosentelefon, an derselben Schnur kommt vom Weihnachtsmann ein Päckchen zurück |
| [`spechttopf`](vorschau/winter/spechttopf_64x16_vorschau.gif) | Winter | Der Specht klopft dem Hasen dreimal Schnee auf den Kopf, da setzt sich der Hase einen Topf auf, und der Specht trommelt darauf |
| [`postkartenstrand`](vorschau/winter/postkartenstrand_64x16_vorschau.gif) | Winter | Pinguin springt in eine Postkarte mit Palme und Sonne, wird rot und rettet sich dampfend zurück in den Schnee |
| [`koalabaum`](vorschau/winter/koalabaum_64x16_vorschau.gif) | Winter | Koala sucht etwas zum Umarmen, Tanne, Laterne und Schneemann taugen nicht, da nimmt ihn das Kind auf den Arm |
| [`drachentausch`](vorschau/winter/drachentausch_64x16_vorschau.gif) | Winter | Kind lässt den Papierdrachen steigen, eine Böe dreht alles um, nun hält der Drache die Schnur und das Kind fliegt |
| [`schneewaffel`](vorschau/winter/schneewaffel_64x16_vorschau.gif) | Winter | Kind fängt Schnee in der Eiswaffel, das Nordlicht färbt die Kugeln bunt, und der Hund schleckt als Erster |
| [`maulwurfjagd`](vorschau/winter/maulwurfjagd_64x16_vorschau.gif) | Winter | Der Maulwurf schaut immer aus dem falschen Schneehügel, bis er den schwindeligen Hund auf dem Kopf trägt |
| [`drahtnoten`](vorschau/winter/drahtnoten_64x16_vorschau.gif) | Winter | Vögel sitzen wie Noten auf fünf Drähten, die Maus spielt sie auf der Flöte, bis die dicke Eule landet |
| [`hahnensonne`](vorschau/silvester/hahnensonne_64x16_vorschau.gif) | Silvester | Der Hahn kräht zu früh und weckt mitten in der Nacht die Sonne, verlegen schiebt er sie wieder hinunter |
| [`kartenpaar`](vorschau/silvester/kartenpaar_64x16_vorschau.gif) | Silvester | Herzkönig und Herzdame springen aus ihren Karten und tanzen, dann landen beide in derselben Karte |
| [`mondpumpe`](vorschau/silvester/mondpumpe_64x16_vorschau.gif) | Silvester | Maus pumpt die Mondsichel zum Vollmond auf, ein Stoß zu viel, und er saust pfeifend über den Himmel |
| [`roter_knopf`](vorschau/silvester/roter_knopf_64x16_vorschau.gif) | Silvester | Bei jedem Druck auf den roten Knopf ändert sich die Welt, grüner Mond, rosa Schnee, Dunkelheit, zuletzt das ganze Feuerwerk |
| [`siebsterne`](vorschau/silvester/siebsterne_64x16_vorschau.gif) | Silvester | Im Keller ohne Fenster stülpt die große Maus ein Nudelsieb über die Lampe, und bunte Sterne wandern über die Wand |
| [`haeusertanz`](vorschau/silvester/haeusertanz_64x16_vorschau.gif) | Silvester | Um Mitternacht tanzen die Häuser, am Morgen steht das kleinste auf dem Dach |
| [`luftschlangenmumie`](vorschau/silvester/luftschlangenmumie_64x16_vorschau.gif) | Silvester | Eine Mumie aus Luftschlangen erschreckt die Mäuse, die kleinste zieht am Ende, und heraus kommt der schwindelige Hund |
| [`zerrspiegel`](vorschau/silvester/zerrspiegel_64x16_vorschau.gif) | Silvester | Vor den Zerrspiegeln wird der Kater erst dünn, dann dick, und vor der riesigen Spiegelmaus läuft er davon |
| [`nasenampel`](vorschau/advent/nasenampel_64x16_vorschau.gif) | Advent | Auto, Bus und Schneepflug warten im Dunkeln vor einem roten Licht, bis der Mond zeigt, dass es die Nase eines Rentiers ist |
| [`sockenreihe`](vorschau/advent/sockenreihe_64x16_vorschau.gif) | Advent | Der Weihnachtsmann füllt Socke um Socke, die Reihe hört nicht auf, und am Ende winkt der Tausendfüßler, dem sie alle gehören |
| [`papageienbaum`](vorschau/advent/papageienbaum_64x16_vorschau.gif) | Advent | Ein Schwarm grüner Papageien landet auf dem kahlen Baum und macht ihn zum Christbaum, ein goldener Vogel ist der Stern |
| [`tunnelbaum`](vorschau/advent/tunnelbaum_64x16_vorschau.gif) | Advent | Lok und Kater kommen geschmückt aus dem Tunnel im Christbaum, dann läuft der ganze Baum auf Bärenbeinen davon |
| [`geweihantenne`](vorschau/advent/geweihantenne_64x16_vorschau.gif) | Advent | Der Fernseher flimmert nur, bis das Rentier sein Geweih danebenhält, für einen Teller Kekse bleibt es da |
| [`schmalhans`](vorschau/weihnachten/schmalhans_64x16_vorschau.gif) | Weihnachten | Im engen Schornstein wird der Weihnachtsmann dünn wie eine Bohnenstange, mit jedem Keks der Maus wird er wieder runder |
| [`bartharfe`](vorschau/weihnachten/bartharfe_64x16_vorschau.gif) | Weihnachten | Die Maus spielt auf dem gefrorenen Bart des Weihnachtsmanns wie auf einer Harfe, bis er lachen muss |
| [`engelsfeder`](vorschau/weihnachten/engelsfeder_64x16_vorschau.gif) | Weihnachten | Was die einsame Maus mit der goldenen Engelsfeder malt, wird echt, zuletzt malt sie eine zweite Maus |
| [`falscher_stern`](vorschau/weihnachten/falscher_stern_64x16_vorschau.gif) | Weihnachten | Die drei Könige folgen einem Licht, das nur die Laterne der Maus auf dem Weg zum Häuschen ist, da geht hinter ihnen der richtige Stern auf |
| [`bauchtrampolin`](vorschau/weihnachten/bauchtrampolin_64x16_vorschau.gif) | Weihnachten | Auf dem Bauch des schlafenden Weihnachtsmanns hüpft die Maus immer höher, bis sie den Stern auf den Baum setzt |
| [`rundumball`](vorschau/winter/rundumball_64x16_vorschau.gif) | Winter | Der Schneeball fliegt rechts aus dem Bild und trifft das Kind von links am Hinterkopf, zuletzt schnappt ihn der Hund |
| [`saegefisch`](vorschau/winter/saegefisch_64x16_vorschau.gif) | Winter | Der Sägefisch sägt rund um den schlafenden Pinguin, doch ins Wasser fällt das ganze Eis mit dem Eisbären |
| [`wolkenschnitt`](vorschau/winter/wolkenschnitt_64x16_vorschau.gif) | Winter | Maus und Kind schneiden der struppigen Wolke die Haare, die Schnipsel werden Schnee und die Wolke ein rosa Herz |
| [`angelfisch`](vorschau/winter/angelfisch_64x16_vorschau.gif) | Winter | Ein Fisch mit Hut angelt den Pinguin ins Wasser, misst ihn und wirft ihn zurück, viel zu klein |
| [`schwarzes_schaf`](vorschau/winter/schwarzes_schaf_64x16_vorschau.gif) | Winter | Im Schnee wird das schwarze Schaf immer zuerst gefunden, doch in der Nacht sieht man von ihm nur noch die Augen |
| [`kopfroller`](vorschau/winter/kopfroller_64x16_vorschau.gif) | Winter | Ein winziger Käfer rollt dem Schneemann ohne Kopf eine Kugel hinauf, beim dritten Mal hilft die Maus |
| [`eimermond`](vorschau/winter/eimermond_64x16_vorschau.gif) | Winter | Der Hase will den Mond aus dem Eimer holen, erst als das Wasser gefriert, kann er ihn nach Hause tragen |
| [`elefantenangst`](vorschau/silvester/elefantenangst_64x16_vorschau.gif) | Silvester | Vor lauter Angst vor den Raketen springt der große Elefant der kleinen Maus auf den Arm |
| [`gespensterstunde`](vorschau/silvester/gespensterstunde_64x16_vorschau.gif) | Silvester | Vor dem kleinen Gespenst erschrickt niemand, bis die Raketen sein Tuch in allen Farben leuchten lassen |
| [`tonleiter`](vorschau/silvester/tonleiter_64x16_vorschau.gif) | Silvester | Jeder Flötenton der Maus wird eine bunte Stufe, so steigt sie bis zum Mond und rutscht wieder hinunter |
| [`wackelzahn`](vorschau/silvester/wackelzahn_64x16_vorschau.gif) | Silvester | Der Wackelzahn des Nilpferds sitzt fest, bis der Mitternachtsknall ihn als Stern an den Himmel schickt |
| [`weisse_flagge`](vorschau/silvester/weisse_flagge_64x16_vorschau.gif) | Silvester | Ein kleiner Außerirdischer hisst im Feuerwerk die weiße Fahne, bis das Kind ihm ein Herz zeigt |
| [`schlafwandelbaer`](vorschau/silvester/schlafwandelbaer_64x16_vorschau.gif) | Silvester | Der Bär schlafwandelt durch das Silvesterfest und wundert sich beim Aufwachen über sein Hütchen |
| [`wischmopp`](vorschau/silvester/wischmopp_64x16_vorschau.gif) | Silvester | Der Wichtel wischt das Konfetti mit einem Mopp auf, der sich als Zottelhund entpuppt und alles wieder verteilt |
| [`jahrestor`](vorschau/silvester/jahrestor_64x16_vorschau.gif) | Silvester | Kein Schlüssel passt ins Tor zum neuen Jahr, nur der geringelte Schwanz der Maus öffnet es |
| [`hampelmann`](vorschau/advent/hampelmann_64x16_vorschau.gif) | Advent | Die Maus zieht am Hampelmann, bis er sie am Schwanz packt und nun selbst hüpfen lässt |
| [`baummantel`](vorschau/advent/baummantel_64x16_vorschau.gif) | Advent | Dem Christbaum ist zu warm, er zieht sein grünes Kleid aus und schlüpft vor Schreck verkehrt herum wieder hinein |
| [`einsame_socke`](vorschau/advent/einsame_socke_64x16_vorschau.gif) | Advent | Eine einzelne Ringelsocke sucht ihr Gegenstück und findet es am Fuß des schlafenden Bären |
| [`tapetenhirsche`](vorschau/advent/tapetenhirsche_64x16_vorschau.gif) | Advent | Im Dunkeln laufen die Hirsche von der Tapete zum Keksteller, danach steht einer kopf, und einer ist kugelrund |
| [`goldfischglas`](vorschau/advent/goldfischglas_64x16_vorschau.gif) | Advent | Der Goldfisch wächst mit jedem größeren Glas, bis er sich das Maul leckt und der Kater davonschleicht |
| [`krippenmobile`](vorschau/weihnachten/krippenmobile_64x16_vorschau.gif) | Weihnachten | Der Stern hängt Mond, Engel, Schaf und Herz an Fäden und wiegt das Kind in der Krippe als Mobile in den Schlaf |
| [`delfinschlitten`](vorschau/weihnachten/delfinschlitten_64x16_vorschau.gif) | Weihnachten | Ein Delfin zieht den Weihnachtsmann im Schlitten übers Meer zur Maus auf ihrer einsamen Insel |
| [`schachfrieden`](vorschau/weihnachten/schachfrieden_64x16_vorschau.gif) | Weihnachten | Das weiße Schachpferd schenkt dem violetten eine Möhre, und alle Figuren tanzen bunt gemischt |
| [`mondsocken`](vorschau/weihnachten/mondsocken_64x16_vorschau.gif) | Weihnachten | Der Mond bekommt Ringelsocken geschenkt, zieht sie über seine Spitzen und spaziert über den Himmel |
| [`teppichbaer`](vorschau/weihnachten/teppichbaer_64x16_vorschau.gif) | Weihnachten | Das Bärenfell am Kamin nascht heimlich Kekse, gähnt, steht auf und ist ein echter Eisbär |
| [`schaufelelch`](vorschau/winter/schaufelelch_64x16_vorschau.gif) | Winter | Der Elch schiebt mit seinem Geweih den ganzen Schnee weg und steckt am Ende selbst bis zum Geweih darin |
| [`gefrorener_sprung`](vorschau/winter/gefrorener_sprung_64x16_vorschau.gif) | Winter | Der Lachs gefriert mitten im Sprung vor dem offenen Bärenmaul und fliegt nach dem Tauen über den Bären hinweg |
| [`froschflug`](vorschau/winter/froschflug_64x16_vorschau.gif) | Winter | Zwei Wildgänse tragen den Frosch am Stock, bis er zum Gruß das Maul aufmacht und auf dem Schlitten des Hasen landet |
| [`brueckenziegen`](vorschau/winter/brueckenziegen_64x16_vorschau.gif) | Winter | Zwei Ziegen schieben sich auf der schmalen Brücke hin und her, bis sich die kleine hinlegt und die große über sie steigt |
| [`schneeballeulen`](vorschau/winter/schneeballeulen_64x16_vorschau.gif) | Winter | Der geworfene Schneeball schlägt die Augen auf, und der ganze Haufen fliegt als Schar kleiner Schneeeulen davon |
| [`maehnennest`](vorschau/winter/maehnennest_64x16_vorschau.gif) | Winter | Drei frierende Vögel schlüpfen in die Mähne des Löwen, er brüllt sie erst fort und holt sie dann wieder herein |
| [`waschbaerball`](vorschau/winter/waschbaerball_64x16_vorschau.gif) | Winter | Der Waschbär wäscht Schneebälle, bis nichts mehr da ist, und dann dem Schneemann die Möhre blitzblank |
| [`drehtuer`](vorschau/silvester/drehtuer_64x16_vorschau.gif) | Silvester | Durch die Drehtür ins neue Jahr wird Opa zum Jungen, der Hund zum Welpen und die Henne zum Ei |
| [`knallfrosch`](vorschau/silvester/knallfrosch_64x16_vorschau.gif) | Silvester | Unter dem großen Frosch knallt es bei jedem Satz, beim kleinen macht es nur pff, bis er Schluckauf bekommt |
| [`maskenball`](vorschau/silvester/maskenball_64x16_vorschau.gif) | Silvester | Der Kater mit Mausmaske flieht vor der Maus mit Katzenmaske, bis beide um Mitternacht die Masken abnehmen |
| [`gedankenblase`](vorschau/silvester/gedankenblase_64x16_vorschau.gif) | Silvester | Die Maus holt die Rakete aus ihrer Gedankenblase, der Kater einen Fisch und der Hund ein großes Herz |
| [`knallpapagei`](vorschau/silvester/knallpapagei_64x16_vorschau.gif) | Silvester | Der Papagei ahmt das Knallen nach und erschreckt den Hund, bis es wirklich knallt und er selbst unter die Decke flieht |
| [`himmelsflicken`](vorschau/silvester/himmelsflicken_64x16_vorschau.gif) | Silvester | Eine Rakete reißt ein Loch in den Nachthimmel, und die Maus näht einen karierten Flicken darüber |
| [`pfuetzenfeuerwerk`](vorschau/silvester/pfuetzenfeuerwerk_64x16_vorschau.gif) | Silvester | Im Regen springen Maus, Kind und Bär in die Pfützen, und jeder Spritzer wird ein größeres Feuerwerk |
| [`zittergong`](vorschau/silvester/zittergong_64x16_vorschau.gif) | Silvester | Der Bär schlägt auf den Gong und zittert, die Maus zittert, der Mond zittert, und die Sterne purzeln vom Himmel |
| [`memoryspiel`](vorschau/advent/memoryspiel_64x16_vorschau.gif) | Advent | Die Maus spielt Memory, und hinter der letzten Karte mit dem Katergesicht schaut der echte Kater heraus |
| [`lebkuchenlabyrinth`](vorschau/advent/lebkuchenlabyrinth_64x16_vorschau.gif) | Advent | Die Maus verläuft sich im Lebkuchenlabyrinth, frisst sich geradewegs durch alle Wände und braucht den Käse am Ziel nur noch als Kopfkissen |
| [`briefmarkenhund`](vorschau/advent/briefmarkenhund_64x16_vorschau.gif) | Advent | Der Hund leckt dem Wichtel die Briefmarken an, muss niesen und schaut am Ende voller Marken selbst aus dem Briefkasten |
| [`eingelaufen`](vorschau/advent/eingelaufen_64x16_vorschau.gif) | Advent | Der Mantel des Weihnachtsmanns ist in der Waschmaschine winzig klein geworden, doch der Maus passt er genau |
| [`igelwald`](vorschau/advent/igelwald_64x16_vorschau.gif) | Advent | Die Maus schmückt lauter kahle Bäumchen auf einem Hügel, da macht der Hügel ein Auge auf und ist ein riesiger Igel |
| [`fahrstuhl`](vorschau/weihnachten/fahrstuhl_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann nimmt den Fahrstuhl, hinter der Tür liegt erst ein Strand, dann das Meer und endlich die Stube mit dem Christbaum |
| [`sonnenbrillen`](vorschau/weihnachten/sonnenbrillen_64x16_vorschau.gif) | Weihnachten | Der Stern über dem Stall ist so hell, dass Ochse, Esel und Schaf Sonnenbrillen aufsetzen, bis er sich selbst eine Schlafmütze überzieht |
| [`weihnachtsgurke`](vorschau/weihnachten/weihnachtsgurke_64x16_vorschau.gif) | Weihnachten | Das Kind sucht die Gurke im Christbaum und merkt als Einziges nicht, dass sie längst auf seiner Mütze sitzt |
| [`rolltreppe`](vorschau/weihnachten/rolltreppe_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann rennt die abwärts fahrende Rolltreppe hinauf, bis die Maus den Knopf drückt und er oben hinaussaust |
| [`nasentausch`](vorschau/weihnachten/nasentausch_64x16_vorschau.gif) | Weihnachten | Rentier und Schneemann prallen zusammen und tauschen dabei die Nasen, nun zieht der Schneemann den Schlitten |
| [`ohrenberge`](vorschau/winter/ohrenberge_64x16_vorschau.gif) | Winter | Die Maus fährt Ski auf zwei spitzen Bergen, die sich als Ohren einer riesigen Katze entpuppen |
| [`pandaflecken`](vorschau/winter/pandaflecken_64x16_vorschau.gif) | Winter | Die Maus hüpft im Schnee von einem schwarzen Fleck zum anderen, da steht daraus ein dicker Panda auf |
| [`krakenball`](vorschau/winter/krakenball_64x16_vorschau.gif) | Winter | Das Kind wirft einen Schneeball ins Eisloch, und der Krake wirft mit allen Armen zugleich zurück |
| [`turmzelt`](vorschau/winter/turmzelt_64x16_vorschau.gif) | Winter | Die Maus zeltet auf der hohen Schneedecke, und nach dem Tauwetter steht ihr Zelt auf dem Kirchendach |
| [`seeflug`](vorschau/winter/seeflug_64x16_vorschau.gif) | Winter | Vier festgefrorene Enten fliegen mitsamt dem ganzen See davon, und der Hase fährt darauf weiter Schlittschuh |
| [`schlafsackraupe`](vorschau/winter/schlafsackraupe_64x16_vorschau.gif) | Winter | Die kleine Raupe hält das Kind im grünen Schlafsack für eine große Raupe und darf mit hineinschlüpfen |
| [`angelduell`](vorschau/winter/angelduell_64x16_vorschau.gif) | Winter | Zwei Pinguine angeln Rücken an Rücken und ziehen mit aller Kraft, dabei hängen nur ihre Haken aneinander |
| [`billardfeuerwerk`](vorschau/silvester/billardfeuerwerk_64x16_vorschau.gif) | Silvester | Auf dem Billardtisch platzt in jedem Loch ein Feuerwerk in der Farbe der Kugel, und die weiße wird der Mond |
| [`wunderlampe`](vorschau/silvester/wunderlampe_64x16_vorschau.gif) | Silvester | Die Maus schenkt dem Geist aus der Lampe ihren dritten Wunsch, und er bekommt Beine mit roten Stiefeln zum Tanzen |
| [`pantomime`](vorschau/silvester/pantomime_64x16_vorschau.gif) | Silvester | Die Maus tastet als Pantomime eine unsichtbare Wand ab, der Kater lacht und rennt mit der Nase dagegen |
| [`marionetten`](vorschau/silvester/marionetten_64x16_vorschau.gif) | Silvester | Die Maus hält den Hampelmann an Fäden, der Kater die Maus und der Mond den Kater, bis er vor Schreck loslässt |
| [`zauberbowle`](vorschau/silvester/zauberbowle_64x16_vorschau.gif) | Silvester | Mit jedem Schluck wird die Maus größer und der Kater kleiner, und nach Mitternacht bleibt nur ihr Hütchen riesig |
| [`geisterbahn`](vorschau/silvester/geisterbahn_64x16_vorschau.gif) | Silvester | Maus und Kater kommen mit gesträubten Haaren aus der Geisterbahn, und hinter ihnen sitzt das kleine Gespenst |
| [`erdfeuerwerk`](vorschau/silvester/erdfeuerwerk_64x16_vorschau.gif) | Silvester | Die Rakete startet verkehrt herum in die Erde, Maulwurf und Regenwurm feiern, und oben sprießen Blumen |
| [`brillenfeuerwerk`](vorschau/silvester/brillenfeuerwerk_64x16_vorschau.gif) | Silvester | In der riesigen Brille des Katers spiegelt sich das Feuerwerk, und dahinter hat er selbst Sterne in den Augen |
| [`kartenhaus`](vorschau/silvester/kartenhaus_64x16_vorschau.gif) | Silvester | Zweimal fällt das Kartenhaus der Maus beim Knall zusammen, beim dritten Mal landen die Karten von selbst als Schloss |
| [`tischdecke`](vorschau/silvester/tischdecke_64x16_vorschau.gif) | Silvester | Die Maus zieht die Decke unter dem Geschirr weg, der Kater macht es nach und trägt am Ende die Torte auf dem Kopf |
| [`schlittentetris`](vorschau/advent/schlittentetris_64x16_vorschau.gif) | Advent | Pakete fallen wie Bausteine auf den Schlitten, und genau in die letzte Lücke passt nur der Kater |
| [`paketpfeifer`](vorschau/advent/paketpfeifer_64x16_vorschau.gif) | Advent | Der müde Wichtel spielt Flöte, und die Pakete hüpfen von selbst in den Sack, zuletzt sogar der Kater |
| [`sandmann`](vorschau/advent/sandmann_64x16_vorschau.gif) | Advent | Der Sandmann schläfert alle ein, bis die Maus niesen muss und er selbst den ganzen Sand abbekommt |
| [`luegennase`](vorschau/advent/luegennase_64x16_vorschau.gif) | Advent | Dem kleinen Holzjungen wächst beim Schwindeln die Nase, bis die Maus sie als Christbaum schmückt |
| [`kabelende`](vorschau/advent/kabelende_64x16_vorschau.gif) | Advent | Die Maus folgt dem Kabel des dunklen Christbaums bis zum müden Hasen auf dem Fahrrad |
| [`rapunzelbart`](vorschau/weihnachten/rapunzelbart_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann lässt seinen langen Bart vom Turm herunter, und die Maus bringt ihm eine Strickleiter |
| [`kamelski`](vorschau/weihnachten/kamelski_64x16_vorschau.gif) | Weihnachten | Das Kamel mit den drei Königen bekommt Skier und saust über die Schanze genau vor die Krippe |
| [`rollschuhe`](vorschau/weihnachten/rollschuhe_64x16_vorschau.gif) | Weihnachten | Ohne Schnee geht es auf Rollschuhen weiter, und am Ende zieht der Weihnachtsmann das Rentier |
| [`volles_bett`](vorschau/weihnachten/volles_bett_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann schiebt alle Tiere aus dem Bett und kann dann allein nicht schlafen |
| [`schneetennis`](vorschau/winter/schneetennis_64x16_vorschau.gif) | Winter | Zwei Pinguine spielen Tennis mit einem Schneeball, der bei jedem Schlag dicker wird |
| [`siebenmeilenstiefel`](vorschau/winter/siebenmeilenstiefel_64x16_vorschau.gif) | Winter | Die Maus springt in riesigen Stiefeln durch Wüste, Meer und Mond, bis der Riese sie zurückhaben will |
| [`broetchendackel`](vorschau/winter/broetchendackel_64x16_vorschau.gif) | Winter | Der frierende Dackel schläft im Brötchen, und der Kater hält ihn für eine Wurst |
| [`matratzenigel`](vorschau/winter/matratzenigel_64x16_vorschau.gif) | Winter | Den Bären pikst etwas unter seinen vielen Matratzen, und ganz unten schläft ein Igel |
| [`spurenfreund`](vorschau/winter/spurenfreund_64x16_vorschau.gif) | Winter | Fußspuren entstehen von allein, bis der Schnee einen unsichtbaren Freund sichtbar macht |
| [`gummibaeren`](vorschau/winter/gummibaeren_64x16_vorschau.gif) | Winter | Aus der Tüte purzeln fünf bunte Gummibärchen, und der Bär nimmt sie mit wie Küken |
| [`bilderski`](vorschau/winter/bilderski_64x16_vorschau.gif) | Winter | Der Skifahrer saust durch drei Gemälde und landet auf dem Kopf der feinen Dame |
| [`windmuehle`](vorschau/silvester/windmuehle_64x16_vorschau.gif) | Silvester | Eine dicke Wolke pustet die Windmühle an, bis sie als buntes Feuerrad davonfliegt |
| [`supermaus`](vorschau/silvester/supermaus_64x16_vorschau.gif) | Silvester | Die Maus wird in der Telefonzelle zur Heldin und bringt einen gefallenen Stern zurück an den Himmel |
| [`besengitarre`](vorschau/silvester/besengitarre_64x16_vorschau.gif) | Silvester | Der Wichtel spielt auf dem Besen Gitarre und merkt erst zum Schluss, wie viele Mäuse zuschauen |
| [`topfschlagen`](vorschau/silvester/topfschlagen_64x16_vorschau.gif) | Silvester | Der Kater sucht mit verbundenen Augen den Topf, und darunter platzt das Feuerwerk hervor |
| [`zauberwuerfel`](vorschau/silvester/zauberwuerfel_64x16_vorschau.gif) | Silvester | Die Maus verdreht den Zauberwürfel immer mehr, bis ein Stups vom Kater alles richtig macht |
| [`hypnosekater`](vorschau/silvester/hypnosekater_64x16_vorschau.gif) | Silvester | Die Maus hypnotisiert den Kater, der flattert wie ein Huhn und legt ein Ei |
| [`blasenhund`](vorschau/silvester/blasenhund_64x16_vorschau.gif) | Silvester | Eine Seifenblase trägt den Hund bis ins Feuerwerk, und er landet mit Zylinder auf dem Schneemann |
| [`treppenkater`](vorschau/advent/treppenkater_64x16_vorschau.gif) | Advent | Der Kater steigt wie eine Sprungfeder in lauter Bögen die Treppe hinunter |
| [`toaststern`](vorschau/advent/toaststern_64x16_vorschau.gif) | Advent | Die Maus knabbert eine Brotscheibe zum Stern, und der Toaster schießt ihn auf die Baumspitze |
| [`maeusemantel`](vorschau/advent/maeusemantel_64x16_vorschau.gif) | Advent | Ein dünner Weihnachtsmann holt sich beim Kater Kekse, und im Mantel stecken drei Mäuse |
| [`keksscanner`](vorschau/advent/keksscanner_64x16_vorschau.gif) | Advent | Am Leuchtschirm für die Pakete sieht man, wer die Kekse gegessen hat: der Wichtel |
| [`stehaufmann`](vorschau/advent/stehaufmann_64x16_vorschau.gif) | Advent | Der Kater wirft sich auf das Stehaufmännchen, das schwingt zurück, und er fliegt in die Geschenke |
| [`kofferband`](vorschau/weihnachten/kofferband_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann verschläft seinen Sack am Gepäckband und kommt darauf sitzend zurück |
| [`verkehrte_tannen`](vorschau/weihnachten/verkehrte_tannen_64x16_vorschau.gif) | Weihnachten | Zwei kleine Tannen schmücken den schlafenden Weihnachtsmann, und als er aufwacht, leuchtet er |
| [`schnarchlied`](vorschau/weihnachten/schnarchlied_64x16_vorschau.gif) | Weihnachten | Weder Harfe noch Eselsgesang helfen, erst das Schnarchen des Ochsen wiegt das Kind in der Krippe in den Schlaf |
| [`schrumpfstock`](vorschau/weihnachten/schrumpfstock_64x16_vorschau.gif) | Weihnachten | Der Hund schleckt an Opas Zuckerstangenstock, und Opa geht immer gebückter |
| [`steinzeitrad`](vorschau/weihnachten/steinzeitrad_64x16_vorschau.gif) | Weihnachten | In der Steinzeit bringt der Weihnachtsmann das Rad, und der Höhlenmann hält es erst für einen Hut |
| [`stoepsel`](vorschau/winter/stoepsel_64x16_vorschau.gif) | Winter | Der Pinguin zieht den Stöpsel aus dem See, und die Fische sitzen auf dem Trockenen |
| [`durchhaenger`](vorschau/winter/durchhaenger_64x16_vorschau.gif) | Winter | Der Bär setzt sich in den Sessellift, das Seil hängt durch, und Maus und Hase rutschen zu ihm |
| [`elchkostuem`](vorschau/winter/elchkostuem_64x16_vorschau.gif) | Winter | Zwei Elche verlieben sich, doch in dem einen stecken zwei Mäuse und in dem anderen zwei Hasen |
| [`knochenfreund`](vorschau/winter/knochenfreund_64x16_vorschau.gif) | Winter | Der Hund gräbt Knochen um Knochen aus, hinter ihm wird ein Gerippe daraus, das spielen will |
| [`bettrodeln`](vorschau/winter/bettrodeln_64x16_vorschau.gif) | Winter | Das Bett saust mit dem schlafenden Kind den Hang hinunter, über den Schneemann und zurück in die Stube |
| [`kopfjongleur`](vorschau/winter/kopfjongleur_64x16_vorschau.gif) | Winter | Der Schneemann jongliert mit Schneebällen, bis der eigene Kopf mitfliegt |
| [`luftspiegelung`](vorschau/winter/luftspiegelung_64x16_vorschau.gif) | Winter | Palme und Badewanne sind nur Luftspiegelungen, doch der Eisbär mit dem Kakao ist echt |
| [`mauerball`](vorschau/silvester/mauerball_64x16_vorschau.gif) | Silvester | Maus und Bär sitzen allein auf beiden Seiten der Mauer, bis der Ball ein Loch hineinschlägt |
| [`tandem`](vorschau/silvester/tandem_64x16_vorschau.gif) | Silvester | Die Maus strampelt, der Bär schläft auf dem Tandem, bis ihn eine Rakete weckt und sie abheben |
| [`zauberkasten`](vorschau/silvester/zauberkasten_64x16_vorschau.gif) | Silvester | Die beiden Hälften des Katers laufen davon und werden falsch herum zusammengeschoben |
| [`krakenkarussell`](vorschau/silvester/krakenkarussell_64x16_vorschau.gif) | Silvester | Der Krake ersetzt das kaputte Karussell und wirbelt die Mäuse an seinen Armen herum |
| [`rauchkatze`](vorschau/silvester/rauchkatze_64x16_vorschau.gif) | Silvester | Die Maus malt mit dem Flugzeug eine Katze aus Rauch, und die schnappt nach ihr |
| [`liegestuhl`](vorschau/silvester/liegestuhl_64x16_vorschau.gif) | Silvester | Der Bär kämpft mit dem Liegestuhl, und am Ende liegt die Maus darin |
| [`baggerballett`](vorschau/silvester/baggerballett_64x16_vorschau.gif) | Silvester | Zwei Bagger verneigen sich, tanzen um Mitternacht Ballett und reichen sich die Arme über einem Herz |
| [`gabelstapler`](vorschau/advent/gabelstapler_64x16_vorschau.gif) | Advent | Statt des riesigen Pakets hebt sich hinten der Gabelstapler, erst zwei Mäuse als Gegengewicht helfen, und als sie herunterhüpfen, fliegt der Wichtel oben auf das Paket |
| [`stabsprung`](vorschau/advent/stabsprung_64x16_vorschau.gif) | Advent | Die Maus springt mit einer Zuckerstange als Stab über den Christbaum, steckt den Stern auf die Spitze und landet auf dem schlafenden Kater |
| [`eierbaum`](vorschau/advent/eierbaum_64x16_vorschau.gif) | Advent | Der Osterhase kommt aus Versehen zu Weihnachten und schämt sich, doch seine bunten Eier hüpfen als Schmuck an den kahlen Christbaum |
| [`dachboden`](vorschau/advent/dachboden_64x16_vorschau.gif) | Advent | Im Licht der Taschenlampe steht auf dem dunklen Dachboden ein Gespenst, der Kater zieht am Tuch, und darunter leuchtet der vergessene Christbaum |
| [`drei_wuensche`](vorschau/advent/drei_wuensche_64x16_vorschau.gif) | Advent | Auf den Wunschzettel des Kindes malen nachts heimlich auch Kater und Maus ihren Wunsch, und am Morgen liegen Ball, Fisch und Käse unter dem Baum |
| [`stockwerkbaum`](vorschau/weihnachten/stockwerkbaum_64x16_vorschau.gif) | Weihnachten | Zwei Mäuse stecken ihren Christbaum so hoch zusammen, dass er durch die Decke stößt, und die einsame Maus darüber bekommt die Spitze mit dem Stern |
| [`zahnfee`](vorschau/weihnachten/zahnfee_64x16_vorschau.gif) | Weihnachten | Weihnachtsmann und Zahnfee treffen sich nachts im Kinderzimmer, und als das Kind sich aufsetzt, tarnt er sich als Stehlampe und sie sich als Baumspitze |
| [`doppelpulli`](vorschau/weihnachten/doppelpulli_64x16_vorschau.gif) | Weihnachten | Kater und Hund stecken zusammen in einem Pullover und ziehen ihn in die Länge, bis sie mit den Köpfen zusammenstoßen und merken, wie warm es zu zweit ist |
| [`spieldosenliebe`](vorschau/weihnachten/spieldosenliebe_64x16_vorschau.gif) | Weihnachten | Der Zinnsoldat hält der Tänzerin auf der Spieldose eine Blume hin, doch sie schaut immer gerade weg, bis die Maus die Kurbel anhält |
| [`huetehund`](vorschau/weihnachten/huetehund_64x16_vorschau.gif) | Weihnachten | Der kleine Hirtenhund treibt erst die Schafe, dann die drei Könige und zuletzt sogar den Stern zum Stall |
| [`nasenlauf`](vorschau/winter/nasenlauf_64x16_vorschau.gif) | Winter | Beim Niesen fliegt dem Schneemann die Möhrennase davon und läuft auf zwei Beinen weg, bis sie vor dem hungrigen Hasen freiwillig umkehrt |
| [`weckerjagd`](vorschau/winter/weckerjagd_64x16_vorschau.gif) | Winter | Der Wecker läuft dem Bären mitten im Winterschlaf klingelnd davon, und unter der übergestülpten Schlafmütze schläft er zuletzt selbst ein |
| [`kuh_vom_eis`](vorschau/winter/kuh_vom_eis_64x16_vorschau.gif) | Winter | Hund und Hase bekommen die Kuh nicht vom Eis, doch mit vier roten Schlittschuhen will sie gar nicht mehr herunter |
| [`zwillingsflocke`](vorschau/winter/zwillingsflocke_64x16_vorschau.gif) | Winter | Die kleine rosa Schneeflocke sucht eine, die genauso aussieht, findet erst nur ihr Spiegelbild und dann wirklich ihren Zwilling |
| [`guertelball`](vorschau/winter/guertelball_64x16_vorschau.gif) | Winter | Der gestreifte Ball rollt sich vor dem Tor auf, ist ein Gürteltier und spaziert am verdutzten Kater vorbei ins Tor |
| [`kuehlrucksack`](vorschau/winter/kuehlrucksack_64x16_vorschau.gif) | Winter | Der Pinguin trägt einen Kühlschrank durch die Wüste und macht daraus einen Schneesturm, damit das erschöpfte Kamel die weiße Düne hinunterrutschen kann |
| [`tassenbad`](vorschau/winter/tassenbad_64x16_vorschau.gif) | Winter | Die Maus badet in der Teetasse, der Weihnachtsmann hebt sie beim Zeitunglesen bis vor seinen Mund, und beide erschrecken |
| [`zahnstocher`](vorschau/winter/zahnstocher_64x16_vorschau.gif) | Winter | Der Biber nagt einen ganzen Baumstamm bis auf ein winziges Hölzchen ab und putzt sich damit die Zähne, die Mäuse rodeln den Späneberg hinunter |
| [`flipperkugel`](vorschau/silvester/flipperkugel_64x16_vorschau.gif) | Silvester | Bei jedem Treffer der Flipperkugel platzt ein Feuerwerk, und als sie in die Lücke rollt, rettet sie der Kater mit seiner langen Pfote |
| [`autoscooter`](vorschau/silvester/autoscooter_64x16_vorschau.gif) | Silvester | Bär und Kater stoßen im Autoscooter zusammen, dass es funkelt, die kleine Maus fliegt in hohem Bogen auf den Kopf des Bären und lenkt ihn von dort |
| [`bassgeige`](vorschau/silvester/bassgeige_64x16_vorschau.gif) | Silvester | Die winzige Maus am Kontrabass und der dicke Bär an der winzigen Geige klingen schief, bis sie die Instrumente tauschen |
| [`knallfolie`](vorschau/silvester/knallfolie_64x16_vorschau.gif) | Silvester | Bei jedem Hüpfer der Maus auf der Luftpolsterfolie platzt ein kleines Feuerwerk, dann plumpst der Elefant auf alle Blasen zugleich |
| [`erdpflaster`](vorschau/silvester/erdpflaster_64x16_vorschau.gif) | Silvester | Der kleine Außerirdische hält das Feuerwerk auf der Erde für Schmerzen und klebt ihr Pflaster auf, bis sie lachen muss |
| [`mondkitzel`](vorschau/silvester/mondkitzel_64x16_vorschau.gif) | Silvester | Der Astronaut kitzelt den Mond bei jedem Schritt, bis der niest und ihn mitten durch das Feuerwerk wirbelt |
| [`kuckucksmaus`](vorschau/silvester/kuckucksmaus_64x16_vorschau.gif) | Silvester | Der Kuckuck ist heiser, und so ruft um Mitternacht die Maus mit einem gelben Papierschnabel aus der Uhr |
| [`gipsbein`](vorschau/silvester/gipsbein_64x16_vorschau.gif) | Silvester | Der Bär kann mit seinem Gipsbein das Feuerwerk nicht sehen, da malen ihm die Mäuse eines auf den Gips, und um Mitternacht sprüht es wirklich |
| [`schweineflug`](vorschau/silvester/schweineflug_64x16_vorschau.gif) | Silvester | Das Glücksschwein bindet sich Kleeblätter als Flügel um und plumpst zweimal auf den Bauch, doch um Mitternacht fliegt es wirklich durch das Feuerwerk |
| [`kranzschlange`](vorschau/advent/kranzschlange_64x16_vorschau.gif) | Advent | Die Schlange verschluckt rote Kerzen, die auf ihrem Rücken weiterbrennen, beißt sich in den eigenen Schwanz und liegt als Adventskranz da |
| [`angsttanne`](vorschau/advent/angsttanne_64x16_vorschau.gif) | Advent | Die kleine Tanne versteckt sich zitternd vor dem Wichtel mit der großen Kiste, doch darin sind nur bunte Kugeln, und sie lässt sich schmücken |
| [`gleichschritt`](vorschau/advent/gleichschritt_64x16_vorschau.gif) | Advent | Drei stolze Zinnsoldaten marschieren mit der Nase in der Luft über die Tischkante, der kleine aus dem Takt passt auf, hilft ihnen und führt sie an |
| [`feuerwehrkater`](vorschau/advent/feuerwehrkater_64x16_vorschau.gif) | Advent | Die Feuerwehrmaus will den Kater von der Tanne retten, doch er fährt mit dem Feuerwehrauto davon, und sie leuchtet nun selbst als Baumspitze |
| [`stiefelhaus`](vorschau/advent/stiefelhaus_64x16_vorschau.gif) | Advent | Der Nikolaus wirft eine Nuss in den großen roten Stiefel, doch darin wohnt die Maus, wirft sie zurück und bekommt dafür ein winziges Päckchen |
| [`auspusten`](vorschau/weihnachten/auspusten_64x16_vorschau.gif) | Weihnachten | Die Maus pustet ihre Kerze so kräftig aus, dass auch Fenster, Laterne, Sterne und Mond erlöschen, und saugt alles schnell wieder ein |
| [`tarnkappe`](vorschau/weihnachten/tarnkappe_64x16_vorschau.gif) | Weihnachten | Mit der Sternenmütze wird das Kind unsichtbar, und ein Keks schwebt vom Teller, bis der Hund die Mütze klaut und alle Kekse verschwinden |
| [`beide_verschlafen`](vorschau/weihnachten/beide_verschlafen_64x16_vorschau.gif) | Weihnachten | Kind und Weihnachtsmann schlafen beide im Sessel ein, decken sich nacheinander gegenseitig zu, und zum Schluss trägt das Kind seine Mütze |
| [`kamelkuss`](vorschau/weihnachten/kamelkuss_64x16_vorschau.gif) | Weihnachten | Das Kind in der Krippe weint trotz aller Geschenke der drei Könige, bis ihm das Kamel quer übers Gesicht schleckt und es lachen muss |
| [`skikreuz`](vorschau/winter/skikreuz_64x16_vorschau.gif) | Winter | Die Piratenmaus gräbt am großen roten Kreuz ihrer Schatzkarte, doch das sind die Skier des Bären, der kopfüber im Schnee steckt |
| [`blechritter`](vorschau/winter/blechritter_64x16_vorschau.gif) | Winter | Vor dem scheppernden Blechritter verstecken sich die Hasen, da fällt er auseinander, und darin steckt nur eine winzige frierende Maus |
| [`stoeckchen`](vorschau/winter/stoeckchen_64x16_vorschau.gif) | Winter | Der Hund bringt statt des Stöckchens erst einen Baumstamm, dann eine ganze Tanne und zuletzt ein Mammut, das dem Kind das Stöckchen reicht |
| [`zauberlehrling`](vorschau/winter/zauberlehrling_64x16_vorschau.gif) | Winter | Die Maus verzaubert den Besen zum Schneefegen und wird ihn nicht mehr los, bald fegen vier Besen sie bis zum Hut ein |
| [`klingelstreich`](vorschau/winter/klingelstreich_64x16_vorschau.gif) | Winter | Drei Mäuse klingeln beim Bären und verstecken sich, doch beim dritten Mal steht er riesengroß mit einem Teller Kekse hinter ihnen |
| [`schneeportraet`](vorschau/winter/schneeportraet_64x16_vorschau.gif) | Winter | Die winzige Maus baut heimlich einen riesigen Schneebären, der große Bär eine winzige Schneemaus, und beide fallen sich in die Arme |
| [`schneeteppich`](vorschau/winter/schneeteppich_64x16_vorschau.gif) | Winter | Der Wichtel rollt den Winter wie einen Teppich aus, darunter wandert eine Beule, und heraus kommt der braune Hase ganz weiß |
| [`bananenmond`](vorschau/silvester/bananenmond_64x16_vorschau.gif) | Silvester | Der Affe hält die Mondsichel für eine Banane und isst sie auf, da hängt er im Stockdunkeln seine eigene an den Himmel |
| [`kinderwagen`](vorschau/silvester/kinderwagen_64x16_vorschau.gif) | Silvester | Das alte Jahr schiebt das neue im Kinderwagen, doch um Mitternacht setzt das Baby den müden Alten hinein und saust mit ihm davon |
| [`deckenklopfer`](vorschau/silvester/deckenklopfer_64x16_vorschau.gif) | Silvester | Der müde Bär klopft an die Decke, die Mäuse oben halten es für den Takt und tanzen, bis sie auf seinen weichen Bauch durchbrechen |
| [`konfettifresser`](vorschau/silvester/konfettifresser_64x16_vorschau.gif) | Silvester | Ein runder Käse frisst das Konfetti auf und jagt nach der goldenen Kugel sogar die Gespenster, doch vor einer winzigen Maus nimmt er Reißaus |
| [`lampenhuete`](vorschau/silvester/lampenhuete_64x16_vorschau.gif) | Silvester | Damit man das Feuerwerk sieht, setzt die Maus allen hellen Laternen Partyhüte auf und zuletzt sogar dem Mond |
| [`roboterherz`](vorschau/silvester/roboterherz_64x16_vorschau.gif) | Silvester | Der graue Roboter kann sich nicht freuen, bis ihm die Maus ein rotes Herz in die leere Brust legt und er bunt wird und tanzt |
| [`ballonhaus`](vorschau/silvester/ballonhaus_64x16_vorschau.gif) | Silvester | Im dichten Nebel sieht die Maus kein Feuerwerk, da bindet sie Luftballons an ihr Häuschen und schwebt damit hinauf in den klaren Himmel |
| [`radiomaus`](vorschau/silvester/radiomaus_64x16_vorschau.gif) | Silvester | Das alte Radio verstummt, und als der Bär hineinschaut, sitzen darin drei hungrige Mäuse mit Instrumenten, die für Käse weiterspielen |
| [`goldgans`](vorschau/advent/goldgans_64x16_vorschau.gif) | Advent | Eine goldene Gans watschelt durchs Dorf, und wer sie berührt, klebt fest, bis Kind, Hund und Kater eine lange Kette bilden und der traurige Schneemann so lachen muss, dass alle freikommen |
| [`winzigpaket`](vorschau/advent/winzigpaket_64x16_vorschau.gif) | Advent | Der Bär trägt mühelos ein riesiges Paket, doch das winzige bekommt er nicht vom Fleck, bis die Maus die Schleife aufzieht und ein ganzer Elefant dasteht |
| [`rentierrodeo`](vorschau/advent/rentierrodeo_64x16_vorschau.gif) | Advent | Das wilde Rentier wirft Wichtel und Weihnachtsmann in den Schnee, erst als die Maus es hinter dem Ohr krault, bekommt es weiche Knie und trägt sie davon |
| [`sahnemaus`](vorschau/advent/sahnemaus_64x16_vorschau.gif) | Advent | Die Maus fällt in die flüssige Sahne und strampelt so lange, bis sie auf einem steifen weißen Berg steht, der samt ihr auf dem Kuchen landet |
| [`rotkaeppchen`](vorschau/advent/rotkaeppchen_64x16_vorschau.gif) | Advent | Der Wolf wartet mit Omas Haube im Bett auf Rotkäppchen, doch herein kommt der Weihnachtsmann und schenkt ihm ein eigenes rotes Käppchen |
| [`stille_post`](vorschau/weihnachten/stille_post_64x16_vorschau.gif) | Weihnachten | Das Kind flüstert der Maus den Wunsch nach einem winzigen Ball ins Ohr, von Ohr zu Ohr wird er größer, und am Ende thront es auf einem Ball, der fast bis zur Decke reicht |
| [`ideenlicht`](vorschau/weihnachten/ideenlicht_64x16_vorschau.gif) | Weihnachten | Dem Christbaum fehlen die Lichter, da pflücken Maus, Kater und Kind einfach die Glühbirnen herunter, die bei jeder Idee über ihren Köpfen angehen |
| [`holzpferd`](vorschau/weihnachten/holzpferd_64x16_vorschau.gif) | Weihnachten | Der Kater freut sich über ein großes Holzpferd mit Schleife und schläft davor ein, da klettern drei Mäuse aus dem Bauch und rollen mit seinem Käse davon |
| [`rueckwaertsesel`](vorschau/weihnachten/rueckwaertsesel_64x16_vorschau.gif) | Weihnachten | Der Esel geht immer nur rückwärts, da dreht ihn der Hirte einfach um und zieht ihn vom Stall weg, und so kommt er rückwärts genau an der Krippe an |
| [`tischlein`](vorschau/weihnachten/tischlein_64x16_vorschau.gif) | Weihnachten | Auf Klatschen deckt sich der kleine Tisch von selbst, doch der gierige Kater klatscht zu oft, da rennt der Tisch mitsamt den Leckereien und der schmausenden Maus davon |
| [`schon_da`](vorschau/winter/schon_da_64x16_vorschau.gif) | Winter | Sooft der Hase am Ziel ankommt, winkt dort schon der Igel, bis er erschöpft umfällt und zwei ganz gleiche Igel ihm eine Möhre bringen |
| [`ohrenzieher`](vorschau/winter/ohrenzieher_64x16_vorschau.gif) | Winter | Der Hase zieht sich an den eigenen Ohren aus dem tiefen Schnee und schwebt auf einmal in der Luft, da packt sich die Maus am eigenen Schwanz und schwebt mit |
| [`schafslawine`](vorschau/winter/schafslawine_64x16_vorschau.gif) | Winter | Eine weiße Lawine holt Kind und Hund ein, doch überall schauen schwarze Köpfchen heraus, denn sie ist eine Herde Schafe |
| [`rabenkaese`](vorschau/winter/rabenkaese_64x16_vorschau.gif) | Winter | Der Fuchs schmeichelt dem Raben, bis der singt und den Käse fallen lässt, doch da saust die Maus auf dem Schlitten vorbei und fängt ihn |
| [`eisfernsehen`](vorschau/winter/eisfernsehen_64x16_vorschau.gif) | Winter | Zwei Pinguine schauen durch ein Fenster im Eis den Fischen zu wie im Fernsehen, und auf der anderen Seite sitzen die Fische mit Popcorn und schauen den Pinguinen zu |
| [`beinballett`](vorschau/winter/beinballett_64x16_vorschau.gif) | Winter | Drei Paar Pinguinfüße tanzen kopfüber Wasserballett, da strampelt ein viertes Paar in Ringelsocken dazwischen, und das gehört dem Bären mit der Badekappe |
| [`seeungeheuer`](vorschau/winter/seeungeheuer_64x16_vorschau.gif) | Winter | Das Ungeheuer im Nebel ist nur der badende Elefant mit drei Nilpferden, und als alle lachen, schaut hinter ihnen ein echtes heraus und winkt |
| [`gestiefelt`](vorschau/silvester/gestiefelt_64x16_vorschau.gif) | Silvester | Der Kater singt so schaurig, dass aus den Fenstern Stiefel und ein Hut geflogen kommen, da zieht er alles an und tanzt als gestiefelter Kater unter dem Feuerwerk |
| [`loewentutu`](vorschau/silvester/loewentutu_64x16_vorschau.gif) | Silvester | Der große Löwe bleibt beim Sprung durch den Reifen mit dem Bauch darin stecken, und weil er aussieht wie eine Ballerina, tanzt er eben Ballett |
| [`fischhelm`](vorschau/silvester/fischhelm_64x16_vorschau.gif) | Silvester | Der kleine Fisch möchte das Feuerwerk sehen, da bringt ihm die Maus ein Glas voll Wasser, und er spaziert mit dem Taucherhelm aus dem Eisloch |
| [`drei_affen`](vorschau/silvester/drei_affen_64x16_vorschau.gif) | Silvester | Drei Affen halten sich Augen, Ohren und Mund zu, doch beim größten Feuerwerk vergessen sie ihre Hände und jubeln laut |
| [`schneckensaal`](vorschau/silvester/schneckensaal_64x16_vorschau.gif) | Silvester | Im winzigen Schneckenhaus findet die Maus einen riesigen Festsaal, in dem alle Tiere tanzen |
| [`kratzkater`](vorschau/silvester/kratzkater_64x16_vorschau.gif) | Silvester | Der Kater wetzt seine Krallen am Plattenteller, alle erstarren, doch er kratzt genau im Takt, und dann tanzen sie wilder als zuvor |
| [`kitzelesel`](vorschau/silvester/kitzelesel_64x16_vorschau.gif) | Silvester | Der bunte Papieresel gibt seine Bonbons weder beim Ziehen noch beim Schütteln her, erst als ihn die Feder am Bauch kitzelt, lacht er sie alle heraus |
| [`zuckerschwert`](vorschau/advent/zuckerschwert_64x16_vorschau.gif) | Advent | In einem Eisblock steckt eine Zuckerstange fest, der Bär und der Weihnachtsmann ziehen vergeblich, die kleine Maus zieht sie mit einer Pfote heraus und bekommt eine goldene Krone |
| [`kruemelspur`](vorschau/advent/kruemelspur_64x16_vorschau.gif) | Advent | Das Kind streut Kekskrümel für den Heimweg, die Vögel picken alle auf und werden davon so kugelrund, dass sie zu Fuß vor ihm her nach Hause watscheln |
| [`geblitzt`](vorschau/advent/geblitzt_64x16_vorschau.gif) | Advent | Der Weihnachtsschlitten saust zu schnell am Blitzer vorbei, beim nächsten Mal schleicht er so brav, dass ihn eine Schnecke überholt und stolz auf dem Blitzerfoto strahlt |
| [`himmelsteig`](vorschau/advent/himmelsteig_64x16_vorschau.gif) | Advent | Der Wichtel sticht Sterne und Mond aus dem Abendhimmel aus wie aus Teig, zuletzt einen Hirsch, der golden herunterspringt und ihn davonträgt |
| [`einsiedler`](vorschau/weihnachten/einsiedler_64x16_vorschau.gif) | Weihnachten | Der kleine Krebs sucht ein neues Haus, die Nuss ist zu klein, der Stiefel zu groß, die Christbaumkugel passt genau, und damit hängt er sich an den Zweig |
| [`acht_handschuhe`](vorschau/weihnachten/acht_handschuhe_64x16_vorschau.gif) | Weihnachten | Die Maus strickt dem frierenden Kraken einen Handschuh nach dem anderen, für den achten Arm reicht die Wolle nicht, da kuschelt sie sich selbst darum |
| [`falscher_bart`](vorschau/weihnachten/falscher_bart_64x16_vorschau.gif) | Weihnachten | Zwei Weihnachtsmänner sehen genau gleich aus, die Maus zupft beide am Bart, und unter dem falschen steckt verlegen der Fuchs |
| [`kleinste_kerze`](vorschau/weihnachten/kleinste_kerze_64x16_vorschau.gif) | Weihnachten | Der Wind bläst eine Kerze nach der anderen aus, nur die kleinste brennt im Schutz der Großen weiter und gibt allen das Licht zurück |
| [`graues_entlein`](vorschau/winter/graues_entlein_64x16_vorschau.gif) | Winter | Das graue Entlein bleibt traurig zurück und wird zugeschneit, aus dem Schneehaufen bricht ein Schwan hervor und wärmt die frierenden Küken unter seinen Flügeln |
| [`lupenmaus`](vorschau/winter/lupenmaus_64x16_vorschau.gif) | Winter | Die Maus hält sich eine Lupe vors Gesicht, der Kater flieht vor dem riesigen Mausgebiss, und danach wird auch der winzige Käse ganz groß |
| [`schildhirsch`](vorschau/winter/schildhirsch_64x16_vorschau.gif) | Winter | Der Hirsch springt aus dem Verkehrsschild und galoppiert davon, das Schwein nimmt seinen Platz ein, und am Ende rücken beide zusammen |
| [`guckpinguine`](vorschau/winter/guckpinguine_64x16_vorschau.gif) | Winter | Vier Pinguine schauen dem Flugzeug so lange nach, bis sie auf den Rücken fallen, beim dritten Mal liegen sie schon in Liegestühlen bereit |
| [`anzug_am_haken`](vorschau/winter/anzug_am_haken_64x16_vorschau.gif) | Winter | Der Bär angelt Stiefel, Hut und Schal aus dem Eisloch, bis das Walross im geringelten Badeanzug auftaucht und seine Sachen zurückhaben will |
| [`dackeltrick`](vorschau/silvester/dackeltrick_64x16_vorschau.gif) | Silvester | Die Maus zaubert den langen Dackel in zwei Hälften, das Hinterteil läuft allein davon, und nach dem zweiten Zauber wedeln zwei kleine Dackel |
| [`grinsemond`](vorschau/silvester/grinsemond_64x16_vorschau.gif) | Silvester | Der geringelte Kater wird unsichtbar bis auf sein Grinsen, das steigt zum Himmel und bleibt dort als Mondsichel stehen, und um Mitternacht zwinkern darüber zwei grüne Augen |
| [`zungentroete`](vorschau/silvester/zungentroete_64x16_vorschau.gif) | Silvester | Die Maus mit der Papiertröte und der Frosch mit der Zunge rollen um die Wette aus, bis er die Tröte verschluckt und sie bei jedem Quaken bunt aus seinem Maul kommt |
| [`leiserakete`](vorschau/silvester/leiserakete_64x16_vorschau.gif) | Silvester | Die Rakete schleicht auf Zehenspitzen am schlafenden Bären davon und blüht ganz leise auf, da schnarcht er so laut, dass sie in lauter Sterne zerspringt |
| [`tortenfang`](vorschau/silvester/tortenfang_64x16_vorschau.gif) | Silvester | Der Kater wirft mit Sahnetorten, der Bär fängt jede mit dem Maul und wird immer runder, bis er aufstößt und die letzte im Katergesicht landet |
| [`taktstock`](vorschau/silvester/taktstock_64x16_vorschau.gif) | Silvester | Die Maus dirigiert das Feuerwerk mit dem Taktstock, da ärgert sie eine Biene, sie schlägt wild um sich, und am Himmel geht alles auf einmal los |
| [`fuchstrauben`](vorschau/silvester/fuchstrauben_64x16_vorschau.gif) | Silvester | Der Fuchs kommt nicht an die Trauben heran und tut beleidigt, da drückt der Schnee den Ast hinunter, und sie hängen ihm genau vor der Nase |
| [`trommelbein`](vorschau/silvester/trommelbein_64x16_vorschau.gif) | Silvester | Die Maus krault den Hund hinter dem Ohr, sein Hinterbein zappelt und schlägt die große Trommel, und zu jedem Schlag platzt eine Rakete |
| [`flaschenzug`](vorschau/advent/flaschenzug_64x16_vorschau.gif) | Advent | Der Wichtel saust am Seil hinauf, als das schwere Paket hinuntersaust, zwei Teddys fallen heraus, und zum Schluss stülpt sich die leere Schachtel über ihn |
| [`briefhunger`](vorschau/advent/briefhunger_64x16_vorschau.gif) | Advent | Der hungrige Briefkasten verschlingt den Wunschzettel und die Mütze des Kindes, wird grün im Gesicht und spuckt die Mütze zurück, und der Brief fliegt dem Weihnachtsmann in die Hand |
| [`riesenschleife`](vorschau/advent/riesenschleife_64x16_vorschau.gif) | Advent | Winzige Mäuse binden den schlafenden Riesenbären mit rotem Band fest, er steht einfach auf, sieht aus wie ein Geschenk und stellt sich stolz unter den Christbaum |
| [`kitzelbaum`](vorschau/weihnachten/kitzelbaum_64x16_vorschau.gif) | Weihnachten | Der kitzlige Christbaum schüttelt jede Kugel lachend wieder ab, erst als ihn die Maus in den Schlaf streichelt, lässt er sich schmücken und strahlt beim Aufwachen |
| [`marzipanschwein`](vorschau/weihnachten/marzipanschwein_64x16_vorschau.gif) | Weihnachten | Kater und Bär wollen das Marzipanschwein fressen, doch es schaut sie mit großen Augen an, und am Ende liegt es mit Mütze und Decke im Tellerbett, und beide singen es in den Schlaf |
| [`walbauch`](vorschau/weihnachten/walbauch_64x16_vorschau.gif) | Weihnachten | Der Wal verschluckt die Maus mitsamt Boot und Christbäumchen, doch als sie die Lichter anmacht, feiern in seinem Bauch schon Pinguin, Krebs und Fisch |
| [`laterne_friert`](vorschau/winter/laterne_friert_64x16_vorschau.gif) | Winter | Die Maus wickelt der frierenden Straßenlaterne einen langen Ringelschal um, und zum Dank beugt sich die Laterne herunter und wärmt sie mit ihrem Licht |
| [`zweispurig`](vorschau/winter/zweispurig_64x16_vorschau.gif) | Winter | Eine Skispur läuft rätselhaft auf beiden Seiten um den Baum, der Bär staunt, bis der lange Mantel am nächsten Zweig hängen bleibt und zwei Mäuse auf je einem Ski zeigt |
| [`thermolift`](vorschau/winter/thermolift_64x16_vorschau.gif) | Winter | Die Maus fährt auf der roten Säule im Thermometer wie im Aufzug, und als der Bär die kalte Kugel umarmt, schießt sie hinaus und landet auf der Wolke in der Sonne |
| [`schollenriss`](vorschau/winter/schollenriss_64x16_vorschau.gif) | Winter | Das Eis reißt genau zwischen zwei verliebten Pinguinen, sie treiben auseinander, da macht sich der Wal zur Brücke, und auf seinem Rücken geben sie sich einen Kuss |
| [`discoei`](vorschau/silvester/discoei_64x16_vorschau.gif) | Silvester | Die Henne brütet auf einem glitzernden Disco-Ei, um Mitternacht schlüpft ein Küken mit Sonnenbrille und tanzt, bis die Henne mittanzt |
| [`zauberschluckauf`](vorschau/silvester/zauberschluckauf_64x16_vorschau.gif) | Silvester | Die Zaubermaus hat Schluckauf und verwandelt den Bären mit jedem Hicks, in Frosch, Kaktus und Schwein, und der letzte Funke trifft sie selbst |
| [`clownsblume`](vorschau/silvester/clownsblume_64x16_vorschau.gif) | Silvester | Der Clown bespritzt Kater und Hund mit seiner Blume, doch der Elefant saugt das Wasser heraus und spritzt zurück |
| [`mondei`](vorschau/silvester/mondei_64x16_vorschau.gif) | Silvester | Ein kleiner Vogel hält den Mond im Nest für sein Ei und brütet, um Mitternacht schlüpfen lauter Sterne heraus und fliegen in einer Reihe hinter ihm her |
| [`konfettiwolke`](vorschau/silvester/konfettiwolke_64x16_vorschau.gif) | Silvester | Alle laufen vor der traurigen Regenwolke davon, bis ihr die Maus Konfetti in den Bauch schießt, da wird sie rosa und lässt es bunt regnen |
| [`bauchredner`](vorschau/silvester/bauchredner_64x16_vorschau.gif) | Silvester | Der Bär führt auf der Bühne eine Mauspuppe vor, doch am Schluss verbeugt sich die Maus allein, packt den Bären in den Koffer und trägt ihn davon |
| [`papiermaeuse`](vorschau/weihnachten/papiermaeuse_64x16_vorschau.gif) | Weihnachten | die einsame Maus schneidet aus gefaltetem Papier vier weiße Mäuse, die lebendig werden und mit ihr tanzen |
| [`porzellanelefant`](vorschau/advent/porzellanelefant_64x16_vorschau.gif) | Advent | der Elefant schleicht auf Zehenspitzen durch den Laden voller Glaskugeln, da niest die Maus, und nur eine Kugel rettet er mit dem Rüssel |
| [`krakenleuchter`](vorschau/weihnachten/krakenleuchter_64x16_vorschau.gif) | Weihnachten | bei Stromausfall hängt der Krake als Kerzenleuchter an der Decke, doch als das Licht wieder angeht, sind alle Teller leer |
| [`nasenpunkt`](vorschau/advent/nasenpunkt_64x16_vorschau.gif) | Advent | der Kater jagt einen roten Lichtpunkt, bis das Rentier mit der leuchtenden Nase zum Fenster hereinschaut |
| [`bartvogel`](vorschau/advent/bartvogel_64x16_vorschau.gif) | Advent | der Schnurrbart des Nussknackers flattert wie ein Vogel von Gesicht zu Gesicht, und in seinem Nest warten drei kleine Bärtchen |
| [`steckenpferd`](vorschau/advent/steckenpferd_64x16_vorschau.gif) | Advent | das Rentier hat Schnupfen, da fliegt der Weihnachtsmann auf dem Steckenpferd über die Dächer, und die Maus hängt am Stiel |
| [`karpfenwanne`](vorschau/weihnachten/karpfenwanne_64x16_vorschau.gif) | Weihnachten | der Karpfen in der Badewanne spritzt den Kater nass, bis ihn alle liebhaben und am Teich freilassen |
| [`augenzimmer`](vorschau/weihnachten/augenzimmer_64x16_vorschau.gif) | Weihnachten | im dunklen Zimmer leuchten immer mehr Augen, und beim letzten Lichtanmachen steht ertappt der Weihnachtsmann da |
| [`schiefes_bild`](vorschau/weihnachten/schiefes_bild_64x16_vorschau.gif) | Weihnachten | der Bär rückt das schiefe Bild gerade, da kippt das ganze Zimmer schief, und alle rutschen in die Ecke |
| [`kirchturmesel`](vorschau/winter/kirchturmesel_64x16_vorschau.gif) | Winter | der Wichtel bindet den Esel im tiefen Schnee an einen Pfosten, und als es taut, hängt er an der Kirchturmspitze |
| [`springtannen`](vorschau/winter/springtannen_64x16_vorschau.gif) | Winter | dem Kind rutscht beim Skifahren die Mütze über die Augen, und alle Tannen springen rechtzeitig über es hinweg |
| [`siebenbetten`](vorschau/winter/siebenbetten_64x16_vorschau.gif) | Winter | der müde Bär legt sich quer über sieben kleine Betten, und die Wichtel schlafen einfach auf seinem Bauch |
| [`kalenderziege`](vorschau/winter/kalenderziege_64x16_vorschau.gif) | Winter | die Ziege frisst die Kalenderblätter, und mit jedem Blatt springt draußen die Jahreszeit weiter |
| [`korkenigel`](vorschau/silvester/korkenigel_64x16_vorschau.gif) | Silvester | dem Igel platzt jeder Luftballon, bis ihm die Maus Korken auf die Stacheln steckt und er davonschwebt |
| [`tellerdreher`](vorschau/silvester/tellerdreher_64x16_vorschau.gif) | Silvester | die Maus dreht bunte Teller auf Stäben, bis sie als kleine Untertassen mit grünen Gästen abheben |
| [`ringdrache`](vorschau/silvester/ringdrache_64x16_vorschau.gif) | Silvester | die Maus springt durch die Rauchringe des Drachen, dann bekommt er Schluckauf und pustet ein Herz |
| [`zeitstopp`](vorschau/silvester/zeitstopp_64x16_vorschau.gif) | Silvester | die Maus bindet den Uhrzeiger fest, die Welt steht still, und sie malt dem Kater einen Schnurrbart |
| [`schirmfledermaus`](vorschau/silvester/schirmfledermaus_64x16_vorschau.gif) | Silvester | der lila Schirm der Maus reißt zwei Augen auf, denn er ist eine schlafende Fledermaus, und fliegt mit ihr davon |
| [`sprungtuch`](vorschau/silvester/sprungtuch_64x16_vorschau.gif) | Silvester | Bär und Hase fangen den gefallenen Stern mit dem Sprungtuch auf und federn ihn zurück an den Himmel |
| [`mitternachtslauf`](vorschau/silvester/mitternachtslauf_64x16_vorschau.gif) | Silvester | die Maus rennt auf der Erdkugel immer der Mitternacht nach, bis die Erde niest und sie auf dem Mond landet |
| [`nebelmaschine`](vorschau/silvester/nebelmaschine_64x16_vorschau.gif) | Silvester | nach jeder Nebelwolke sind auf der Bühne Hüte und Köpfe vertauscht, und zuletzt sitzen alle drei im Publikum |
| [`herzwaage`](vorschau/weihnachten/herzwaage_64x16_vorschau.gif) | Weihnachten | auf der großen Waage wiegt ein winziges Herz mehr als das dicke Paket, das hochfliegt, aufspringt und lauter Herzen regnen lässt |
| [`fadenspiel`](vorschau/weihnachten/fadenspiel_64x16_vorschau.gif) | Weihnachten | Maus und Kater ziehen aus einem Wollfaden Stern, Christbaum und Haus, bis der Kater selbst eingewickelt dasitzt |
| [`kesselliebe`](vorschau/weihnachten/kesselliebe_64x16_vorschau.gif) | Weihnachten | die Spielzeuglok pfeift, der rote Teekessel pfeift verliebt zurück, und beide dampfen zusammen davon |
| [`kranzreifen`](vorschau/advent/kranzreifen_64x16_vorschau.gif) | Advent | dem Weihnachtsmann platzt der Reifen, und der Wichtel steckt seinen Türkranz als neues Rad an das Auto |
| [`tuerloewe`](vorschau/advent/tuerloewe_64x16_vorschau.gif) | Advent | dem Türklopfer-Löwen brummt bei jedem Klopfen der Schädel, bis ihm die Maus ein weiches Kissen unter den Ring bindet |
| [`keksrad`](vorschau/weihnachten/keksrad_64x16_vorschau.gif) | Weihnachten | die Maus flickt die Spieluhr mit einem Zackenkeks als Zahnrad und isst ihn im Drehen auf |
| [`rohrpost`](vorschau/advent/rohrpost_64x16_vorschau.gif) | Advent | das Paket steckt im Glasrohr fest, da saust der Weihnachtsmann selbst als rote Beule hindurch und purzelt vor die Maus |
| [`glockenkater`](vorschau/weihnachten/glockenkater_64x16_vorschau.gif) | Weihnachten | das Glöckchen verrät den Kater bei jedem Schleichen, bis die Mäuse dazu tanzen |
| [`baumdurst`](vorschau/weihnachten/baumdurst_64x16_vorschau.gif) | Weihnachten | der Christbaum trinkt heimlich Milchnapf und Goldfischglas leer, bekommt Schluckauf und sprudelt alles zurück |
| [`windkleid`](vorschau/winter/windkleid_64x16_vorschau.gif) | Winter | der unsichtbare Wind zieht Hut, Schal und Handschuhe an, weil er friert, und erst der Schnee macht ihn sichtbar |
| [`schneckenbahn`](vorschau/winter/schneckenbahn_64x16_vorschau.gif) | Winter | die Spur der Schnecke gefriert zur Rutschbahn für alle, und am Ende saust sie selbst am schnellsten hinunter |
| [`eisberg_taucht`](vorschau/winter/eisberg_taucht_64x16_vorschau.gif) | Winter | der kleine Eisberg hält unter dem endlos langen Schiff die Luft an und taucht mit einem Pinguin im Gummiboot auf dem Kopf wieder auf |
| [`dackeltunnel`](vorschau/winter/dackeltunnel_64x16_vorschau.gif) | Winter | aus dem Schneehügel kommt ein endlos langer Dackel im Ringelpulli, und darunter stecken vier kleine |
| [`schlangenslalom`](vorschau/winter/schlangenslalom_64x16_vorschau.gif) | Winter | Hase und Bär reißen alle Slalomstangen mit, nur die Schlange schlängelt sich fehlerfrei hindurch und gewinnt Gold |
| [`curlingkroete`](vorschau/winter/curlingkroete_64x16_vorschau.gif) | Winter | der Curlingstein bleibt kurz vor dem Ziel liegen, bekommt Beine und geht als Schildkröte den Rest zu Fuß |
| [`purzelbaum`](vorschau/winter/purzelbaum_64x16_vorschau.gif) | Winter | die kleine Tanne macht den Kindern einen Purzelbaum nach und bleibt kopfüber im Schnee stecken |
| [`altersuhr`](vorschau/silvester/altersuhr_64x16_vorschau.gif) | Silvester | die Maus dreht am Uhrzeiger, und der Bär wird zum Baby und dann zum Greis, bis es genau Mitternacht ist |
| [`ruesselknoten`](vorschau/silvester/ruesselknoten_64x16_vorschau.gif) | Silvester | der Elefant hat einen Knoten im Rüssel, und als die Maus ihn löst, trompetet er das ganze Feuerwerk heraus |
| [`wurmtanz`](vorschau/silvester/wurmtanz_64x16_vorschau.gif) | Silvester | der Wurm tanzt versehentlich mit seinem eigenen Schwanz, bis eine echte Wurmdame auftaucht |
| [`tresormaus`](vorschau/silvester/tresormaus_64x16_vorschau.gif) | Silvester | die Maus mit der Augenmaske knackt den Tresor, und drinnen warten ihre Freunde mit einer Torte |
| [`froschimhals`](vorschau/silvester/froschimhals_64x16_vorschau.gif) | Silvester | der Bär kann nicht singen, weil er einen Frosch im Hals hat, den die Maus mit einer Fliege herauslockt |
| [`baumschule`](vorschau/advent/baumschule_64x16_vorschau.gif) | Advent | in der Baumschule bekommt eine kleine Tanne nach der anderen ihren Stern, nur die kleinste nicht, da hüpft ihr der gemalte Stern von der Tafel auf die Spitze |
| [`spitzbuben`](vorschau/weihnachten/spitzbuben_64x16_vorschau.gif) | Weihnachten | zwei Kekse mit Räubermasken stehlen das Marmeladenglas, rutschen vor der Polizeimaus aus und kleben als echter Spitzbub aufeinander |
| [`rosinenmine`](vorschau/weihnachten/rosinenmine_64x16_vorschau.gif) | Weihnachten | zwei Mäuse graben im riesigen Christstollen nach Rosinen und stoßen auf eine Ader aus Marzipan, da sackt der hohle Stollen zusammen |
| [`kugelplanet`](vorschau/weihnachten/kugelplanet_64x16_vorschau.gif) | Weihnachten | die Maus landet mit ihrer Rakete auf einem roten Planeten, da blinzeln am Horizont zwei grüne Monde, denn es ist eine Christbaumkugel, und davor sitzt der Kater |
| [`katzenfaenger`](vorschau/weihnachten/katzenfaenger_64x16_vorschau.gif) | Weihnachten | die Maus lockt mit ihrer Flöte drei lauernde Kater in den großen Geschenkkarton, Schleife darum, und die Mäuse feiern |
| [`knusperhaus`](vorschau/weihnachten/knusperhaus_64x16_vorschau.gif) | Weihnachten | zwei Kinder knabbern das Lebkuchenhaus von beiden Seiten auf, der Bäckerwichtel stellt drinnen immer neue Wände auf und beißt am Ende selbst hinein |
| [`katzenbuckel`](vorschau/winter/katzenbuckel_64x16_vorschau.gif) | Winter | weit und breit kein Rodelhügel, da macht der Kater einen riesigen Katzenbuckel, und die Mäuse sausen darüber |
| [`schneebesen`](vorschau/winter/schneebesen_64x16_vorschau.gif) | Winter | die Maus fegt mit dem Schneebesen, da wird der Schnee zu einem Berg aus Schlagsahne, und der Bär holt statt des Besens einen Löffel |
| [`skiwachs`](vorschau/winter/skiwachs_64x16_vorschau.gif) | Winter | mit dem Skiwachs wachsen dem Hasen die Skier bis über die Schlucht, und alle spazieren darauf zur warmen Hütte |
| [`wintermantel`](vorschau/winter/wintermantel_64x16_vorschau.gif) | Winter | der alte Mann knöpft seinen Mantel auf, und heraus wirbelt der ganze Winter, und als er ihn wieder zuknöpft, fliegt sogar der Schneemann hinein |
| [`schneckenschloss`](vorschau/winter/schneckenschloss_64x16_vorschau.gif) | Winter | die frierende Maus schlüpft in das winzige Schneckenhaus, und drinnen ist ein riesiger Festsaal mit Kronleuchter und Kamin |
| [`mueckenelefant`](vorschau/silvester/mueckenelefant_64x16_vorschau.gif) | Silvester | die Maus pumpt aus einer Mücke erst einen Vogel, dann ein Schwein und dann einen Elefanten auf, der mit Mückenflügeln durch die Manege schwebt |
| [`wolke_sieben`](vorschau/silvester/wolke_sieben_64x16_vorschau.gif) | Silvester | zwei Mäuse hüpfen von Wolke zu Wolke aufeinander zu und landen auf der rosa Wolke sieben, die zum Herzen wird |
| [`feuerwerkskoerper`](vorschau/silvester/feuerwerkskoerper_64x16_vorschau.gif) | Silvester | die dicke kleine Rakete kommt nicht hoch, trainiert mit Hantel und Springseil und platzt zum größten Feuerwerk von allen |
| [`grosser_wagen`](vorschau/silvester/grosser_wagen_64x16_vorschau.gif) | Silvester | sieben Sterne verbinden sich zum großen Wagen, der vom Himmel rollt und Maus und Hase zum Feuerwerk hinaufzieht |
| [`katzenmusik`](vorschau/silvester/katzenmusik_64x16_vorschau.gif) | Silvester | der Kater singt so schauerlich, dass ihm der Nachbar einen Pantoffel zuwirft, da singt er weiter, bis er auch den zweiten hat |
| [`umkleide`](vorschau/advent/umkleide_64x16_vorschau.gif) | Advent | die kahle Tanne probiert in der Umkleidekabine Badesachen und Zylinder an, bis sie im Lichterkleid herauskommt |
| [`topfstern`](vorschau/weihnachten/topfstern_64x16_vorschau.gif) | Weihnachten | der rote Weihnachtsstern hebt mit seinen Blättern wie mit einem Propeller aus dem Topf ab und hängt nun zwischen den goldenen Sternen |
| [`fuenftes_rad`](vorschau/advent/fuenftes_rad_64x16_vorschau.gif) | Advent | ein kleines rotes Rad rollt überflüssig hinter dem Wagen her, bis ein Rad zerbricht und es einspringen darf |
| [`breiflut`](vorschau/weihnachten/breiflut_64x16_vorschau.gif) | Weihnachten | der Zaubertopf hört nicht auf zu kochen, die Mäuse rudern durch den süßen Brei, bis der Bär alles aufschlürft |
| [`unter_einer_decke`](vorschau/weihnachten/unter_einer_decke_64x16_vorschau.gif) | Weihnachten | aus der Decke mit den drei Buckeln holt sich eine Pfote nach der anderen einen Keks, und am Ende sind es vier Buckel |
| [`schlauchsteher`](vorschau/winter/schlauchsteher_64x16_vorschau.gif) | Winter | der Wichtel wartet vergeblich auf Wasser für die Eisbahn, denn der Elefant steht auf dem Schlauch |
| [`kopf_durch_wand`](vorschau/winter/kopf_durch_wand_64x16_vorschau.gif) | Winter | der Widder will mit dem Kopf durch die Wand, bis die Maus einfach die Tür aufmacht und er im Schneehaufen landet |
| [`brillenschlange`](vorschau/winter/brillenschlange_64x16_vorschau.gif) | Winter | die kurzsichtige Schlange verliebt sich in den Ringelschal des Schneemanns, bis ihr die Maus eine Brille aufsetzt |
| [`heisser_brei`](vorschau/winter/heisser_brei_64x16_vorschau.gif) | Winter | der Kater schleicht um den heißen Brei herum, und währenddessen löffelt die Maus die Schüssel leer |
| [`buecherwurm`](vorschau/winter/buecherwurm_64x16_vorschau.gif) | Winter | der Bücherwurm frisst sich durch drei Bücher und kommt als Pirat, als König und als Raumfahrer wieder heraus |
| [`katzenklappe`](vorschau/winter/katzenklappe_64x16_vorschau.gif) | Winter | der Bär will auch durch die Katzenklappe und trägt danach die ganze Tür um den Hals |
| [`korbballon`](vorschau/silvester/korbballon_64x16_vorschau.gif) | Silvester | der Mäuserich bekommt einen Korb, doch mit einem roten Ballon daran wird daraus eine Fahrt durch das Feuerwerk zu zweit |
| [`morgenstund`](vorschau/silvester/morgenstund_64x16_vorschau.gif) | Silvester | am Neujahrsmorgen kräht der Hahn lauter Goldstücke, und darin steckt Schokolade |
| [`palmenbaer`](vorschau/silvester/palmenbaer_64x16_vorschau.gif) | Silvester | die Maus trötet den müden Bären auf die Palme, und von dort oben sieht er das ganze Feuerwerk |
| [`zeigerschere`](vorschau/silvester/zeigerschere_64x16_vorschau.gif) | Silvester | keiner hat eine Schere für das rote Band, da springen um Mitternacht die Zeiger aus der Uhr und schneiden es durch |
| [`loewenanteil`](vorschau/silvester/loewenanteil_64x16_vorschau.gif) | Silvester | der Löwe frisst vier Stücke der Torte, doch das Feuerwerk steckt im kleinsten, das für die Mäuse übrig bleibt |
| [`halber_dackel`](vorschau/silvester/halber_dackel_64x16_vorschau.gif) | Silvester | die Zaubermaus teilt den langen Dackel in zwei Hälften, und beim zweiten Zauber werden zwei kurze Dackel daraus |
| [`katze_im_sack`](vorschau/weihnachten/katze_im_sack_64x16_vorschau.gif) | Weihnachten | die Maus kauft auf dem Markt einen wackelnden Sack, unter dem Christbaum schaut der Kater heraus und schenkt ihr einen Käse |
| [`bart_in_der_suppe`](vorschau/weihnachten/bart_in_der_suppe_64x16_vorschau.gif) | Weihnachten | der Bär findet ein langes Haar in der Suppe und zieht daran, bis der Weihnachtsmann mit seinem Bart am Topf hängt |
| [`lampenfieber`](vorschau/advent/lampenfieber_64x16_vorschau.gif) | Advent | die kleine Stehlampe zittert vor ihrem Auftritt und wird ganz rot, die Maus hält sie fest, und sie strahlt über die ganze Bühne |
| [`laufband`](vorschau/advent/laufband_64x16_vorschau.gif) | Advent | der dicke Weihnachtsmann rennt auf dem Laufband einem Keks an der Angel hinterher und wird ganz schlank, bis er ihn erwischt |
| [`wandteufel`](vorschau/weihnachten/wandteufel_64x16_vorschau.gif) | Weihnachten | der Kater malt einen kleinen Teufel an die Wand, der die Kekse stibitzt, da malt die Maus einen Engel dazu, und beide tanzen |
| [`nur_bahnhof`](vorschau/weihnachten/nur_bahnhof_64x16_vorschau.gif) | Weihnachten | die Maus erzählt vom Christbaum und von der Torte, der Bär denkt nur an die Eisenbahn, und die kommt wirklich mitten durch die Stube |
| [`mikadostern`](vorschau/weihnachten/mikadostern_64x16_vorschau.gif) | Weihnachten | beim Mikado muss der Bär niesen, alle Stäbe wirbeln hoch und bleiben als bunter Stern in der Luft hängen |
| [`stehendes_ei`](vorschau/winter/stehendes_ei_64x16_vorschau.gif) | Winter | Bär und Hase bekommen das Ei nicht zum Stehen, da klopft die Maus an, und es wachsen ihm zwei Füßchen |
| [`wenn_zwei_streiten`](vorschau/winter/wenn_zwei_streiten_64x16_vorschau.gif) | Winter | zwei Hunde streiten um eine Wurst, und währenddessen zieht die Maus sie in ihr Loch |
| [`grosses_gebell`](vorschau/winter/grosses_gebell_64x16_vorschau.gif) | Winter | hinter dem Zaun bellt es gewaltig, doch dort sitzt nur ein winziges Hündchen vor einem großen Trichter |
| [`teebeutel`](vorschau/winter/teebeutel_64x16_vorschau.gif) | Winter | der kleine Bär hängt einen riesigen Teebeutel in die heiße Quelle, und alle schlürfen mit Strohhalmen |
| [`knetkugel`](vorschau/winter/knetkugel_64x16_vorschau.gif) | Winter | die grüne Knetkugel verwandelt sich in Kater und Tanne, um einen Freund zu finden, bis die Maus zwei Kugeln aus ihr macht |
| [`steinloewe`](vorschau/winter/steinloewe_64x16_vorschau.gif) | Winter | der steinerne Löwe stibitzt der Maus die Kekse, sobald sie wegschaut, bis sie ihn mit dem Keks im Maul ertappt |
| [`nasentanz`](vorschau/silvester/nasentanz_64x16_vorschau.gif) | Silvester | die Mäuse tanzen dem schlafenden Eisbären auf der Nase herum, bis er niesen muss |
| [`geisterwaesche`](vorschau/silvester/geisterwaesche_64x16_vorschau.gif) | Silvester | das kleine Gespenst gerät mit einer roten Socke in die Waschmaschine und kommt rosa heraus, da wollen die anderen auch bunt werden |
| [`fensterputzer`](vorschau/silvester/fensterputzer_64x16_vorschau.gif) | Silvester | die Maus putzt das graue Fenster blank, und dahinter strahlt das Feuerwerk, und der Kater drückt sich die Nase platt |
| [`lange_bank`](vorschau/silvester/lange_bank_64x16_vorschau.gif) | Silvester | der Bär schiebt alle Päckchen auf die lange Bank, bis sie wie eine Wippe kippt und ihn mitten in den Haufen wirft |
| [`zwei_stuehle`](vorschau/silvester/zwei_stuehle_64x16_vorschau.gif) | Silvester | der Bär kann sich zwischen zwei Stühlen nicht entscheiden und plumpst auf den Boden, da schieben die Mäuse sie zusammen |
| [`dampf_ablassen`](vorschau/silvester/dampf_ablassen_64x16_vorschau.gif) | Silvester | der wütende Stier bläst mit seinem Dampf Luftballons auf und wird mit jedem friedlicher |
| [`honigglocke`](vorschau/weihnachten/honigglocke_64x16_vorschau.gif) | Weihnachten | der Bär steckt mit dem Kopf im Honigtopf fest, die Maus klopft darauf wie auf eine Glocke, und die Mäuse tanzen, bis er zerspringt |
| [`aufblasmann`](vorschau/advent/aufblasmann_64x16_vorschau.gif) | Advent | die Maus pumpt einen Weihnachtsmann zum Aufblasen auf, der echte drückt ihn zu fest, und pfff, saust er über den Himmel davon |
| [`glasschuh`](vorschau/weihnachten/glasschuh_64x16_vorschau.gif) | Weihnachten | der gläserne Schuh passt weder Elefant noch Ente noch Storch, da springt die Maus hinein und fährt damit Schlitten |
| [`wollmaus`](vorschau/advent/wollmaus_64x16_vorschau.gif) | Advent | unter dem Sofa rollt eine Wollmaus aus Staub hervor, niest sich in drei Teile und wird zum weichsten Bett der Welt |
| [`strickleiter`](vorschau/weihnachten/strickleiter_64x16_vorschau.gif) | Weihnachten | die Maus strickt eine Leiter bis zum Stern, der Kater zieht am Wollfaden, und sie plumpst auf seinen weichen Bauch |
| [`nadeloehr`](vorschau/weihnachten/nadeloehr_64x16_vorschau.gif) | Weihnachten | das Kamel macht sich dünn wie ein Faden und schlüpft durch das Nadelöhr, nur die beiden Höcker bleiben zurück und fliegen hinterher |
| [`waermflasche`](vorschau/winter/waermflasche_64x16_vorschau.gif) | Winter | die rote Wärmflasche wärmt Maus, Kater und Bär, bis sie selbst ganz blau ist, und dann wärmen die drei sie |
| [`eiertanz`](vorschau/winter/eiertanz_64x16_vorschau.gif) | Winter | der kleine Bär tanzt über die Eier zum Honigtopf, keines geht kaputt, dann schlüpfen drei Küken und tanzen es ihm nach |
| [`magnetliebe`](vorschau/winter/magnetliebe_64x16_vorschau.gif) | Winter | zwei verliebte Magnete schieben sich immer wieder auseinander, bis die Maus den einen umdreht, und klack, kleben sie zusammen |
| [`flaschendrehen`](vorschau/silvester/flaschendrehen_64x16_vorschau.gif) | Silvester | die Flasche zeigt auf den Bären, der macht Kopfstand, dann auf die Maus, die schlägt ein Rad, und zuletzt senkrecht in den Himmel |
| [`kaltes_buffet`](vorschau/silvester/kaltes_buffet_64x16_vorschau.gif) | Silvester | Käse, Törtchen, Würstchen und Pudding bibbern auf dem kalten Buffet, bis die Maus ihnen Mützen aufsetzt und alle tanzen |
| [`brezelbrille`](vorschau/silvester/brezelbrille_64x16_vorschau.gif) | Silvester | die Eule sieht das Feuerwerk nur verschwommen, eine Brezel auf der Nase macht es scharf, bis sie die eine Hälfte aufisst |
| [`bauklotz_staunen`](vorschau/silvester/bauklotz_staunen_64x16_vorschau.gif) | Silvester | der Bär staunt bei jeder Rakete einen Bauklotz aus dem Mund, und die Maus baut ein Schloss daraus |
| [`mauerbluemchen`](vorschau/silvester/mauerbluemchen_64x16_vorschau.gif) | Silvester | niemand tanzt mit dem Mauerblümchen, da nimmt der Frosch seinen Blumentopf-Hut ab, topft es ein und wirbelt mit ihm los |
| [`katzenaugen`](vorschau/silvester/katzenaugen_64x16_vorschau.gif) | Silvester | mitten im Tanz geht die Lampe kaputt, da leuchten die Augen des Katers wie zwei Scheinwerfer über die Tanzfläche |
| [`mondschnuller`](vorschau/silvester/mondschnuller_64x16_vorschau.gif) | Silvester | der kleine Mond weint wegen der Raketen, bis die Maus am Luftballon hinaufschwebt und ihm den Schnuller bringt |
| [`zaunpfahl`](vorschau/weihnachten/zaunpfahl_64x16_vorschau.gif) | Weihnachten | Der Wink mit dem Zaunpfahl: Die Maus will unter dem Mistelzweig einen Kuss, doch der kleine Bär winkt immer nur freundlich zurück, bis sie mit dem halben Zaun winkt |
| [`schneekoenig`](vorschau/weihnachten/schneekoenig_64x16_vorschau.gif) | Weihnachten | Der Schneemann freut sich über seine Krone wie ein Schneekönig und hüpft aus dem Bild hinaus, drei Kugeln plumpsen herunter, und jede wird ein kleiner König |
| [`baumkrone`](vorschau/weihnachten/baumkrone_64x16_vorschau.gif) | Weihnachten | Der Wind weht dem König die Krone auf die kleinste Tanne, die großen verneigen sich vor ihr, und als sie sich selbst verneigt, rutscht ihm die Krone wieder auf den Kopf |
| [`gaensehaut`](vorschau/weihnachten/gaensehaut_64x16_vorschau.gif) | Weihnachten | Die Maus geigt so schön, dass Kater und Bär eine Gänsehaut bekommen und zu zwei schnatternden Gänsen mit Katzen- und Bärenohren werden |
| [`schleifenfalter`](vorschau/weihnachten/schleifenfalter_64x16_vorschau.gif) | Weihnachten | Die Schleifen flattern wie Schmetterlinge von den Geschenken auf den Christbaum, und die dritte trägt die Maus bis auf die Spitze |
| [`birnenlicht`](vorschau/advent/birnenlicht_64x16_vorschau.gif) | Advent | Die Maus wirft eine gelbe Birne in die kaputte Lampe, und sie leuchtet, der Kater frisst sie, und nun leuchtet sein Bauch, und er bekommt den Lampenschirm auf |
| [`beine_im_bauch`](vorschau/winter/beine_im_bauch_64x16_vorschau.gif) | Winter | Der Storch wartet so lange auf den Bus, dass er sich die Beine in den Bauch steht, und als der Bus vorbeifährt, springen sie wieder heraus, und er rennt hinterher |
| [`hinter_den_ohren`](vorschau/winter/hinter_den_ohren_64x16_vorschau.gif) | Winter | Der Elefant ist noch grün hinter den Ohren: Hinter dem einen findet die frierende Maus eine Blumenwiese, hinter dem anderen sitzt der Hase mit der Sonnenbrille |
| [`loch_in_den_bauch`](vorschau/winter/loch_in_den_bauch_64x16_vorschau.gif) | Winter | Die Maus fragt dem dicken Bären ein Loch in den Bauch, der Keks fällt hindurch, und am Ende rollt sie sich darin zusammen und schläft |
| [`konzertfluegel`](vorschau/silvester/konzertfluegel_64x16_vorschau.gif) | Silvester | Die Maus spielt auf dem großen weißen Flügel, da schlägt der Deckel wie ein Flügel und trägt sie hinauf zwischen die Raketen |
| [`zwei_feste`](vorschau/silvester/zwei_feste_64x16_vorschau.gif) | Silvester | Der kleine Bär rennt zwischen zwei Silvesterfesten hin und her, bis die Wand umfällt und daraus ein einziges großes Fest wird |
| [`zwei_linke_fuesse`](vorschau/silvester/zwei_linke_fuesse_64x16_vorschau.gif) | Silvester | Der Bär mit den zwei linken Füßen tanzt der Maus links zum Bild hinaus davon und kommt rechts hinter ihr wieder herein |
| [`boxenstopp`](vorschau/silvester/boxenstopp_64x16_vorschau.gif) | Silvester | Kurz vor Mitternacht hält die müde Uhr zum Boxenstopp, zwei Mäuse wechseln ihr die Räder, und auf bunten Feuerrädern saust sie ins neue Jahr |
| [`dicke_luft`](vorschau/silvester/dicke_luft_64x16_vorschau.gif) | Silvester | Zwischen Bär und Kater herrscht dicke Luft, ein lila Klotz mitten im Zimmer, die Maus schneidet ihn in Würfel, die als Sterne zerplatzen, und die beiden vertragen sich |
| [`stempelkater`](vorschau/weihnachten/stempelkater_64x16_vorschau.gif) | Weihnachten | Der gestempelte Kater: Die Maus stempelt jedem Päckchen auf dem Band einen Stern auf, da fährt der schlafende Kater unter den Stempel und landet mit Stern im Fell auf dem vollen Sack |
| [`zahnpastatube`](vorschau/advent/zahnpastatube_64x16_vorschau.gif) | Advent | Die Maus hüpft auf die große Tube, und heraus kommt eine Zuckerstange, der Kater schleckt daran, schäumt und strahlt danach mit blitzweißen Zähnen |
| [`schubladenkater`](vorschau/weihnachten/schubladenkater_64x16_vorschau.gif) | Weihnachten | Die Maus zieht die Schubladen als Treppe heraus und steigt zu den Keksen hinauf, da schaut aus der untersten der Kater heraus und bekommt auch einen |
| [`duftfahne`](vorschau/advent/duftfahne_64x16_vorschau.gif) | Advent | Immer der Nase nach: Der kleine Bär und die Maus schweben an einer rosa Duftfahne entlang zu den Keksen, plumpsen in den Schnee, sobald der Hase die Haube aufsetzt, und schweben danach weiter |
| [`lockenwickler`](vorschau/weihnachten/lockenwickler_64x16_vorschau.gif) | Weihnachten | Zwei Mäuse ziehen dem Weihnachtsmann die Lockenwickler aus dem Bart, jede Strähne springt als Locke auf, bis die eine Maus in dem krausen Bart schläft wie in einem Nest |
| [`paketschlagzeug`](vorschau/weihnachten/paketschlagzeug_64x16_vorschau.gif) | Weihnachten | Die Maus trommelt auf ihren Päckchen, da trommelt das größte von innen zurück, und heraus schaut der kleine Bär mit zwei Topfdeckeln |
| [`wolkenreibe`](vorschau/advent/wolkenreibe_64x16_vorschau.gif) | Advent | Kein Schnee zum Fest, da reibt die Maus eine Wolke auf der Küchenreibe, bis alles weiß ist, und der Bär päppelt die winzige Wolke mit heißer Suppe wieder auf |
| [`kugelfaenger`](vorschau/weihnachten/kugelfaenger_64x16_vorschau.gif) | Weihnachten | Der Kater fängt der Maus alle Christbaumkugeln weg, mit Ohren, Schwanz und Pfoten, bekommt den Stern auf den Kopf und ist nun selbst der Christbaum |
| [`haengebruecke`](vorschau/winter/haengebruecke_64x16_vorschau.gif) | Winter | Unter dem kleinen Bären sackt die Hängebrücke tief durch, da hüpft er immer höher, bis sie ihn genau neben die Maus wirft |
| [`ufoscheibe`](vorschau/winter/ufoscheibe_64x16_vorschau.gif) | Winter | Der Hund bringt die Wurfscheibe jedes Mal zurück, doch beim dritten Mal ist es ein kleines Ufo, aus dem ein grüner Kerl herausschaut |
| [`baerenhunger`](vorschau/winter/baerenhunger_64x16_vorschau.gif) | Winter | Bär und Maus tauschen die Teller, da verdrückt die kleine Maus den ganzen Turm Pfannkuchen, bis sie kugelrund ist, und der Bär ist nach einem Krümel satt |
| [`flamingotrick`](vorschau/winter/flamingotrick_64x16_vorschau.gif) | Winter | Maus und Bär stehen wie der Flamingo auf einem Bein, da zieht er auch noch das andere hoch und schwebt, und als sie es nachmachen, plumpsen sie in den Schnee |
| [`schneeschieber_streit`](vorschau/winter/schneeschieber_streit_64x16_vorschau.gif) | Winter | Kater und Hund schaufeln sich den Schnee über den Zaun zu, bis er an der Maus hängen bleibt und sie ein kleiner Schneemann ist, sie niest, und alle lachen |
| [`igel_im_tor`](vorschau/winter/igel_im_tor_64x16_vorschau.gif) | Winter | Der Igel hält jeden Schneeball mit seinen Stacheln, bis er so weiß und flauschig ist, dass sich ein Schaf in ihn verliebt |
| [`huepfball`](vorschau/winter/huepfball_64x16_vorschau.gif) | Winter | Unter dem Igel macht der Hüpfball pfft und saust mit ihm durch die Luft, da rollt ihm die Maus einen Schneeball hin, der platzt nicht |
| [`fotoautomat`](vorschau/silvester/fotoautomat_64x16_vorschau.gif) | Silvester | Erst die Maus, dann der Kater, dann der dicke Bär quetschen sich in den Fotoautomaten, und auf dem letzten Bild sieht man nur noch Bärenbauch |
| [`lautsprecher`](vorschau/silvester/lautsprecher_64x16_vorschau.gif) | Silvester | Die Maus piepst ins Mikrofon, und die Box bläst den kleinen Bären davon, da dreht er sie heimlich um, und beim nächsten Lied fliegt die Maus selbst |
| [`raketenbeet`](vorschau/silvester/raketenbeet_64x16_vorschau.gif) | Silvester | Der Hase sät und gießt, da wachsen kleine Raketen auf den Stängeln, sie blühen am Himmel als riesige Blumen auf, und aus ihren Funken werden echte |
| [`elefantenhaus`](vorschau/silvester/elefantenhaus_64x16_vorschau.gif) | Silvester | Der Elefant zwängt sich ins kleine Haus der Maus, da wachsen dem Haus vier dicke Füße und ein Rüssel, und es spaziert dem Feuerwerk entgegen |
| [`strohhalm`](vorschau/silvester/strohhalm_64x16_vorschau.gif) | Silvester | Der Elefant trinkt so kräftig am Strohhalm, dass er die Maus durch ihren Halm ins leere Glas saugt, dann pustet er alles zurück, und sie schwimmt auf der Zitronenscheibe |
| [`hirschkaefer`](vorschau/advent/hirschkaefer_64x16_vorschau.gif) | Advent | Das Rentier ist krank, da spannt sich ein winziger Hirschkäfer mit prächtigem Geweih vor den Schlitten und fliegt mit dem Weihnachtsmann zwischen die Sterne |
| [`an_die_decke`](vorschau/weihnachten/an_die_decke_64x16_vorschau.gif) | Weihnachten | Die Maus schnappt dem Kater den Keks weg, er geht vor Wut an die Decke, und da dreht sich einfach das ganze Zimmer, bis er wieder unten sitzt |
| [`klangtreppe`](vorschau/weihnachten/klangtreppe_64x16_vorschau.gif) | Weihnachten | Jede Stufe zum Keksteller klingt wie ein Glöckchen, und weil der Kater davon aufwacht, hüpft die Maus ihm auf der Treppe ein Schlaflied |
| [`bienenkerze`](vorschau/advent/bienenkerze_64x16_vorschau.gif) | Advent | Drei Bienen bauen aus Wachs eine dicke Kerze, und weil ihnen das Licht fehlt, setzt sich ein Glühwürmchen als Flamme auf den Docht |
| [`zwei_schornsteine`](vorschau/advent/zwei_schornsteine_64x16_vorschau.gif) | Advent | Der Weihnachtsmann springt in den einen Schornstein und kommt aus dem anderen wieder heraus, bis die Maus einen Topfdeckel darauflegt |
| [`schaefchen_trocken`](vorschau/winter/schaefchen_trocken_64x16_vorschau.gif) | Winter | Die Maus bringt ihre nassen Schäfchen ins Trockene, dort plustern sie sich so auf, dass sie selbst im Regen steht, da zieht das letzte sie in seine Wolle |
| [`seifenrennen`](vorschau/winter/seifenrennen_64x16_vorschau.gif) | Winter | Der Kater braust im Rennwagen davon, doch die Maus holt ihn auf ihrem Stück Seife ein, er dreht sich auf der Schaumspur, und sie gewinnt |
| [`lichtschalter`](vorschau/winter/lichtschalter_64x16_vorschau.gif) | Winter | Der Hase schaltet den Tag an und der Bär wieder aus, da schiebt die Maus den großen Schalter genau in die Mitte, und es wird Sonnenuntergang |
| [`jahresring`](vorschau/silvester/jahresring_64x16_vorschau.gif) | Silvester | Um Mitternacht wirft der Mond dem alten Baum seinen neuen Jahresring zu, und der lässt ihn wie einen Hula-Reifen um den Stamm kreisen |
| [`spiegelei`](vorschau/silvester/spiegelei_64x16_vorschau.gif) | Silvester | Das kleine Ei schaut in den Spiegel, und ein Spiegelei streckt ihm die Zunge heraus, da flüchtet es unter die Henne und kommt als Küken wieder |
| [`floetenzauber`](vorschau/silvester/floetenzauber_64x16_vorschau.gif) | Silvester | Zur Flöte der Maus tanzen erst die Schlange im Korb, dann der Schwanz des Katers und der Schal des Bären, und zuletzt schlängeln sich sogar die Raketen |
| [`anspitzer`](vorschau/advent/anspitzer_64x16_vorschau.gif) | Advent | Die Tanne ist oben ganz stumpf, da steckt der kleine Bär sie in einen riesigen Bleistiftspitzer, bis der Stern genau obendrauf sitzt |
| [`unter_dem_teppich`](vorschau/weihnachten/unter_dem_teppich_64x16_vorschau.gif) | Weihnachten | Die Maus fegt Nadeln und Kugeln einfach unter den Teppich, bis sich die Beule bewegt und darunter der Kater sitzt, geschmückt wie ein Christbaum |
| [`hase_im_pfeffer`](vorschau/advent/hase_im_pfeffer_64x16_vorschau.gif) | Advent | Die Maus mahlt Pfeffer für die Pfefferkuchen, da schaut der Hase aus dem Berg, einer niest nach dem anderen, und der Bär niest alles davon |
| [`pralinenmaus`](vorschau/weihnachten/pralinenmaus_64x16_vorschau.gif) | Weihnachten | Der Kater nascht eine Praline nach der anderen aus der Schachtel, die letzte blinzelt und gibt ihm einen Kuss |
| [`zuckerseilbahn`](vorschau/weihnachten/zuckerseilbahn_64x16_vorschau.gif) | Weihnachten | Die Maus saust an ihrer Zuckerstange die Lichterkette entlang zum Keksteller, unter dem Kater aber sackt sie bis auf den Boden durch |
| [`baumkuchen`](vorschau/advent/baumkuchen_64x16_vorschau.gif) | Advent | Die riesige Tanne hat einen Stamm aus Baumkuchen, Maus und Bär futtern Ring um Ring, bis ein kleines Bäumchen zum Schmücken übrig bleibt |
| [`kartonreise`](vorschau/weihnachten/kartonreise_64x16_vorschau.gif) | Weihnachten | Maus und Bär sitzen im leeren Karton und reisen über das Meer und durch das Weltall, bis der dicke Kater auch mitfahren will |
| [`buegeleisen`](vorschau/winter/buegeleisen_64x16_vorschau.gif) | Winter | Die Maus bügelt die buckelige Schneewiese glatt und dem Maulwurf gleich noch seinen zerknitterten Schal |
| [`von_allein`](vorschau/winter/von_allein_64x16_vorschau.gif) | Winter | Zwei Schneekugeln rollen ins Tal und hüpfen übereinander, der Rabe lässt seine Möhre fliegen, und da steht ein Schneemann, den niemand gebaut hat |
| [`sonne_im_sack`](vorschau/winter/sonne_im_sack_64x16_vorschau.gif) | Winter | Die Maus füllt einen Sack mit Sonnenschein und trägt ihn in die stockdunkle Höhle zum kleinen Bären |
| [`nebelsuppe`](vorschau/winter/nebelsuppe_64x16_vorschau.gif) | Winter | Der Nebel ist dick wie Suppe, da löffelt der Bär ihn einfach auf, bis Tannen, Haus und Maus wieder da sind |
| [`flockenspinne`](vorschau/winter/flockenspinne_64x16_vorschau.gif) | Winter | Es will nicht schneien, da webt die Spinne große Schneeflocken, bis die Wiese weiß ist, und die letzte wird das Häubchen der Maus |
| [`katzensprung`](vorschau/winter/katzensprung_64x16_vorschau.gif) | Winter | Die Maus stapft mit ihrem Kuchen mühsam über die Berge, für den Kater ist es nur ein Katzensprung |
| [`spechtschlag`](vorschau/silvester/spechtschlag_64x16_vorschau.gif) | Silvester | Der Glocke fällt um Mitternacht der Klöppel heraus, da hämmert der Specht die zwölf Schläge mit dem Schnabel |
| [`lichterschiffe`](vorschau/silvester/lichterschiffe_64x16_vorschau.gif) | Silvester | Drei Papierschiffchen mit Lichtern treiben auf dem dunklen Fluss, das der Maus sinkt, und der Frosch trägt es auf dem Kopf weiter |
| [`himmelswatte`](vorschau/silvester/himmelswatte_64x16_vorschau.gif) | Silvester | Aus dem bunten Rauch des Feuerwerks dreht die Maus eine Zuckerwatte, und nun funkelt es in den Bäuchen |
| [`sternenstreuer`](vorschau/silvester/sternenstreuer_64x16_vorschau.gif) | Silvester | Dem kleinen Bären fällt der Deckel vom Sternenstreuer, die Maus pustet den Haufen auseinander, und es wird die Milchstraße daraus |
| [`zwoelf_kueken`](vorschau/silvester/zwoelf_kueken_64x16_vorschau.gif) | Silvester | Bei jedem Glockenschlag schlüpft ein Küken, nur das zwölfte lässt auf sich warten und kommt mit Partyhütchen |
| [`gurkenglas`](vorschau/weihnachten/gurkenglas_64x16_vorschau.gif) | Weihnachten | Bär und Elefant bekommen das Gurkenglas nicht auf, die Maus tippt einmal dagegen, und der Deckel landet dem Bären auf dem Kopf |
| [`tannenruecken`](vorschau/advent/tannenruecken_64x16_vorschau.gif) | Advent | Die Maus schmückt fünf Tannen auf einem Schneehügel, da wacht er auf, denn er ist ein Drache, und die Tannen sind seine Zacken |
| [`nudelkuss`](vorschau/weihnachten/nudelkuss_64x16_vorschau.gif) | Weihnachten | Zwei Mäuse schlürfen am selben Nudelberg, bis nur noch eine Nudel übrig ist und sie sich küssen |
| [`himmelsleiter`](vorschau/advent/himmelsleiter_64x16_vorschau.gif) | Advent | Die Maus trägt den gefallenen Stern auf dem Strahl einer großen Lampe zurück an den Himmel, und auf seinem goldenen Licht rutscht sie wieder herunter |
| [`schubkarre`](vorschau/advent/schubkarre_64x16_vorschau.gif) | Advent | Der Wichtel schiebt das Geschenk, bis er umfällt, da steigt ein Bär daraus und schiebt nun ihn |
| [`geheimpost`](vorschau/advent/geheimpost_64x16_vorschau.gif) | Advent | Die Karte ist ganz leer, erst als die Maus ihre Laterne dahinterhält, erscheint das geheime Bild mit dem Herzen |
| [`lamettadusche`](vorschau/weihnachten/lamettadusche_64x16_vorschau.gif) | Weihnachten | Die Maus kippt Lametta in das Duschrohr, und unter der Brause wird aus dem Bären ein glitzernder Christbär |
| [`rueckenkratzer`](vorschau/weihnachten/rueckenkratzer_64x16_vorschau.gif) | Weihnachten | Der Bär kratzt sich den Rücken am Christbaum, und danach hängen alle Kugeln an ihm |
| [`engelsgeduld`](vorschau/weihnachten/engelsgeduld_64x16_vorschau.gif) | Weihnachten | Dreimal hängt der Engel die Kugel wieder auf, dann bindet er sie dem Kater an den eigenen Schwanz |
| [`eigenfang`](vorschau/winter/eigenfang_64x16_vorschau.gif) | Winter | Der Fisch hängt den Haken von hinten an den Schal des Pinguins, und der angelt sich selbst |
| [`starke_maus`](vorschau/winter/starke_maus_64x16_vorschau.gif) | Winter | Die Maus zieht den Schlitten mit dem Elefanten und merkt nicht, dass er heimlich mit dem Rüssel anschiebt |
| [`huerdenlauf`](vorschau/winter/huerdenlauf_64x16_vorschau.gif) | Winter | Der Hase springt über jede Hürde, bis er an der letzten hängen bleibt, die Maus läuft einfach unten durch und gewinnt |
| [`letzte_flocke`](vorschau/winter/letzte_flocke_64x16_vorschau.gif) | Winter | Die Bank hält Schwein, Bär und Elefant aus, doch eine einzige Schneeflocke ist zu viel |
| [`kopf_im_wind`](vorschau/winter/kopf_im_wind_64x16_vorschau.gif) | Winter | Der Hund hält im Auto den Kopf aus dem Dach, bis er eine Schneekugel ist, und schüttelt alles auf den Kater |
| [`halber_schlitten`](vorschau/winter/halber_schlitten_64x16_vorschau.gif) | Winter | Maus und Bär haben jeder nur einen halben Schlitten, zusammen sausen sie den Hang hinunter |
| [`nachtkoenigin`](vorschau/silvester/nachtkoenigin_64x16_vorschau.gif) | Silvester | Alle warten auf die Kaktusblüte und schlafen ein, um Mitternacht geht sie auf und sprüht goldene Funken |
| [`schwein_gehabt`](vorschau/silvester/schwein_gehabt_64x16_vorschau.gif) | Silvester | Schnee und Schneebälle verfehlen das Schwein ganz knapp, und am Ende regnet es genau dort Gold |
| [`kaugummimond`](vorschau/silvester/kaugummimond_64x16_vorschau.gif) | Silvester | Die Maus schwebt an ihrer Kaugummiblase zum Mond, sie platzt, und nun macht der Mond eine viel größere |
| [`elefantensprung`](vorschau/silvester/elefantensprung_64x16_vorschau.gif) | Silvester | Um Mitternacht springt auch der Elefant, und als er landet, fliegen die anderen bis zwischen die Raketen |
| [`sternentaxi`](vorschau/silvester/sternentaxi_64x16_vorschau.gif) | Silvester | Eine Sternschnuppe nimmt Maus, Hase und Bär auf ihrem Schweif mit zum Fest |
| [`haus_vom_nikolaus`](vorschau/advent/haus_vom_nikolaus_64x16_vorschau.gif) | Advent | Ein Sternchen zeichnet der Maus mit acht Strichen das Haus vom Nikolaus, da geht das Licht an, und er kommt mit einem Päckchen heraus |
| [`tangram`](vorschau/weihnachten/tangram_64x16_vorschau.gif) | Weihnachten | Die Maus legt dem Bären aus vier Steinen erst einen Fisch, dann ein Segelschiff und endlich den gewünschten Christbaum |
| [`klecksbild`](vorschau/weihnachten/klecksbild_64x16_vorschau.gif) | Weihnachten | Dem Bären kippt der Farbtopf auf die Weihnachtskarte, die Maus klappt sie zu, stampft darauf, und aus dem Klecks wird ein Christbaum |
| [`rechenrahmen`](vorschau/weihnachten/rechenrahmen_64x16_vorschau.gif) | Weihnachten | Der Bär rechnet am Rechenrahmen und kommt zu keinem Ergebnis, die Maus schiebt die Perlen in die Mitte, und es ist ein Christbaum |
| [`paternoster`](vorschau/weihnachten/paternoster_64x16_vorschau.gif) | Weihnachten | Links fahren Maus, kahle Tanne und ein alter Mann im Schlafanzug hinauf, rechts kommen sie mit Mütze, geschmückt und als Weihnachtsmann herunter |
| [`naehmaschine`](vorschau/advent/naehmaschine_64x16_vorschau.gif) | Advent | Die Maus näht Sterne auf ein blaues Tuch, der Bär wirft es über den leeren Himmel, und ein goldener Knopf wird zum Mond |
| [`lichterranke`](vorschau/weihnachten/lichterranke_64x16_vorschau.gif) | Weihnachten | Die Maus pflanzt und gießt ein Lämpchen, und eine Ranke voller Lichter wächst um den kahlen Baum bis hinauf zum Stern |
| [`rollo`](vorschau/weihnachten/rollo_64x16_vorschau.gif) | Weihnachten | Der Bär zieht das Rollo hoch und erschrickt vor einer platten roten Nase, beim zweiten Mal steht das Rentier längst mit einem Geschenk hinter ihm |
| [`zauberstrumpf`](vorschau/weihnachten/zauberstrumpf_64x16_vorschau.gif) | Weihnachten | Der Bär greift in den linken Strumpf, und seine Tatze kommt aus dem rechten heraus und stibitzt der Maus den Keks, beim zweiten Mal bekommt er ein Päckchen |
| [`haferflocken`](vorschau/advent/haferflocken_64x16_vorschau.gif) | Advent | Dem Rentier schmeckt der Schnee so gut, dass es kugelrund wird, denn auf der Wolke schüttet die Maus Haferflocken aus |
| [`windsack`](vorschau/winter/windsack_64x16_vorschau.gif) | Winter | Die Maus schläft im Windsack, da bläst der Wind sie hindurch bis in den Schneehaufen, und sie klettert gleich noch einmal hinein |
| [`spatzenpulli`](vorschau/winter/spatzenpulli_64x16_vorschau.gif) | Winter | Der frierende Bär bekommt einen Pullover aus bunten Vögeln, der so kitzelt, dass er lachen muss |
| [`bauchklatscher`](vorschau/winter/bauchklatscher_64x16_vorschau.gif) | Winter | Zwei Pinguine springen elegant ins Wasserloch, dann kommt der Elefant, und danach ist das Loch leer und ein Fisch zappelt auf seinem Kopf |
| [`flockenwaage`](vorschau/winter/flockenwaage_64x16_vorschau.gif) | Winter | Der kleine Elefant wartet auf der Wippe, bis so viele Schneeflocken auf der anderen Seite liegen, dass sie ihn hochheben |
| [`wattepusten`](vorschau/winter/wattepusten_64x16_vorschau.gif) | Winter | Beim Wattepusten holt der Bär zu tief Luft, die Watte klebt ihm am Kinn, die rote Mütze fliegt ihm auf den Kopf, und er sieht aus wie der Weihnachtsmann |
| [`stiefelauto`](vorschau/winter/stiefelauto_64x16_vorschau.gif) | Winter | Das kleine Auto steckt im Schnee fest, die Maus zieht ihm rote Stiefel an, und es stapft und hüpft davon |
| [`mondwechsel`](vorschau/silvester/mondwechsel_64x16_vorschau.gif) | Silvester | Der Elefant hebt die Maus hinauf, sie schraubt den alten flackernden Mond heraus und einen nagelneuen hinein |
| [`kaffeemuehle`](vorschau/silvester/kaffeemuehle_64x16_vorschau.gif) | Silvester | Drei alte Sterne wandern in die Kaffeemühle, der Bär kurbelt, und die Maus pustet den bunten Staub als Feuerwerk in den Himmel |
| [`maisharmonika`](vorschau/silvester/maisharmonika_64x16_vorschau.gif) | Silvester | Die Maus knabbert am Maiskolben hin und her wie auf einer Mundharmonika, Bär und Hase tanzen, und das Popcorn blüht am Himmel |
| [`erste_seite`](vorschau/silvester/erste_seite_64x16_vorschau.gif) | Silvester | Das alte Buch ist voll, im neuen sind alle Seiten leer, bis die Maus mit bunten Pfoten darüberläuft und ein Feuerwerk daraus wird |
| [`pinselschwanz`](vorschau/silvester/pinselschwanz_64x16_vorschau.gif) | Silvester | Der Kater wartet auf das Feuerwerk und merkt nicht, dass er es hinter sich mit dem Schwanz selbst an den Himmel malt |
| [`kaugummiautomat`](vorschau/silvester/kaugummiautomat_64x16_vorschau.gif) | Silvester | Zwei Kugeln aus dem Kaugummiautomaten zerplatzen als Feuerwerk, die dritte steigt auf, macht die Augen auf und ist der Mond |
| [`eimerkette`](vorschau/silvester/eimerkette_64x16_vorschau.gif) | Silvester | Die Sterne sind vom Himmel gefallen, und in einer Eimerkette wandern sie zum Elefanten, der sie wieder hinaufschleudert |
| [`lavalampe`](vorschau/silvester/lavalampe_64x16_vorschau.gif) | Silvester | Der Kater schaut müde den Blasen in der Lampe zu, da springt die Maus auf den Knopf, und sie schweben hinaus und werden zu Feuerwerk |
| [`laterne_geht_mit`](vorschau/advent/laterne_geht_mit_64x16_vorschau.gif) | Advent | Die Maus traut sich im Dunkeln nicht nach Hause, da zieht die Straßenlaterne ihren Fuß aus dem Schnee und hüpft leuchtend neben ihr her bis vor ihre Tür |
| [`waeschespinne`](vorschau/weihnachten/waeschespinne_64x16_vorschau.gif) | Weihnachten | Die Maus weiß nicht, wohin mit den nassen Socken, da seilt sich eine Spinne ab, nimmt an jedes Bein eine Socke und dreht sich wie eine Wäschespinne |
| [`sternenangst`](vorschau/advent/sternenangst_64x16_vorschau.gif) | Advent | Der kleine Stern fürchtet sich im Dunkeln, bis er ein Auge aufmacht und merkt, dass er selbst leuchtet, und sein Licht reicht bis zu Maus, Hase und Bär |
| [`strampelbaum`](vorschau/weihnachten/strampelbaum_64x16_vorschau.gif) | Weihnachten | Die Lichter am Christbaum leuchten nur, solange der kleine Bär strampelt, und als er einschläft, hängt ihm die Maus einen Honigtopf vor die Nase |
| [`kaese_mit_hunger`](vorschau/weihnachten/kaese_mit_hunger_64x16_vorschau.gif) | Weihnachten | Die Maus schneidet ein Stück aus dem runden Käse, da hat er ein Maul, rollt los und frisst alle Plätzchen, bis sie ihm das Stück wieder in den Mund steckt |
| [`schnappblume`](vorschau/weihnachten/schnappblume_64x16_vorschau.gif) | Weihnachten | Die hungrige Blume im Topf schnappt dem Christbaum alle Kugeln und den Stern weg, da rumpelt es, und sie wächst selbst zum geschmückten Christbaum |
| [`kassenzebra`](vorschau/advent/kassenzebra_64x16_vorschau.gif) | Advent | Päckchen, Kugel und Zuckerstange fahren piepsend über das Kassenband, doch beim gestreiften Zebra spielt die Kasse verrückt und spuckt lauter Sterne aus |
| [`flockenbesuch`](vorschau/weihnachten/flockenbesuch_64x16_vorschau.gif) | Weihnachten | Eine kleine Schneeflocke will den Christbaum sehen und schmilzt in der warmen Stube, da trägt die Maus sie schnell wieder hinaus in die Kälte |
| [`fuenfte_zacke`](vorschau/advent/fuenfte_zacke_64x16_vorschau.gif) | Advent | Dem Stern im Schnee fehlt eine Zacke, Möhre und Tannenzweig schüttelt er ab, doch die Käseecke der Maus passt genau, und er steigt wieder an den Himmel |
| [`mauseloch`](vorschau/weihnachten/mauseloch_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann passt nicht ins Mauseloch, da kommt drinnen eine riesige Hand durch die Tür, stellt der schlafenden Maus ihr Päckchen hin und winkt |
| [`wettergrenze`](vorschau/winter/wettergrenze_64x16_vorschau.gif) | Winter | Links ist heißer Sommer mit der Maus, rechts tiefer Winter mit dem Pinguin, sie treffen sich an der Grenze, und darüber geht ein Regenbogen auf |
| [`eckige_raeder`](vorschau/winter/eckige_raeder_64x16_vorschau.gif) | Winter | Das Wägelchen der Maus rumpelt auf Rädern aus Eiswürfeln, bis alle Ecken abgesplittert sind, und dann saust sie auf runden Rädern davon |
| [`schlittschuhpaar`](vorschau/winter/schlittschuhpaar_64x16_vorschau.gif) | Winter | Zwei Flamingos streiten um ein einziges Paar Schlittschuhe, bis ihnen einfällt, dass sie ohnehin auf einem Bein stehen, und jeder nimmt sich einen |
| [`luftmatratze`](vorschau/winter/luftmatratze_64x16_vorschau.gif) | Winter | Die Maus zieht den Stöpsel aus der Luftmatratze, und der Bär mit der Sonnenbrille saust damit über den Himmel, bis er im Schneehaufen landet |
| [`wolkenhund`](vorschau/winter/wolkenhund_64x16_vorschau.gif) | Winter | Die Maus pfeift, und die kleine Wolke wird ein Hund, holt das Stöckchen aus der Luft, schüttelt Schnee aus dem Fell und schläft als weiße Bergspitze ein |
| [`falsch_gelandet`](vorschau/winter/falsch_gelandet_64x16_vorschau.gif) | Winter | Der Schneemann springt auf Skiern über die Schanze, fliegt in drei Kugeln auseinander und landet falsch herum, und die Pinguine geben die volle Punktzahl |
| [`schmales_bild`](vorschau/silvester/schmales_bild_64x16_vorschau.gif) | Silvester | Zwei schüchterne Bären stehen weit auseinander, da wird das Bild immer schmaler und schiebt sie zusammen, und nach dem Kuss geht es mit Feuerwerk wieder auf |
| [`klangsaeulen`](vorschau/silvester/klangsaeulen_64x16_vorschau.gif) | Silvester | Bunte Säulen hüpfen im Takt der Musik und werfen drei Mäuse in die Luft, und beim letzten großen Ton holt sich jede einen Stern vom Himmel |
| [`ampelfeuerwerk`](vorschau/silvester/ampelfeuerwerk_64x16_vorschau.gif) | Silvester | Der Bär wartet in der Silvesternacht vor der roten Ampel, da hüpfen die drei Lichter heraus und platzen als Feuerwerk, und drei Vögel ziehen in die Ampel ein |
| [`bommelraketen`](vorschau/silvester/bommelraketen_64x16_vorschau.gif) | Silvester | Aus drei Wollknäueln zischen Fäden in den Himmel und platzen leise als dicke Bommel, die auf die Mützen von Maus, Pinguin und Bär schweben |
| [`bonbonlicht`](vorschau/silvester/bonbonlicht_64x16_vorschau.gif) | Silvester | Die Maus hält buntes Bonbonpapier vor die Lampe, bis die Wand rot, grün und blau leuchtet, und Bär und Hase tanzen dazu wie in der Disco |
| [`raketenpaar`](vorschau/silvester/raketenpaar_64x16_vorschau.gif) | Silvester | Zwei verliebte Raketen steigen gemeinsam auf, tanzen umeinander und malen zusammen ein einziges großes Herz an den Himmel |
| [`zuckergleis`](vorschau/weihnachten/zuckergleis_64x16_vorschau.gif) | Weihnachten | Vor der kleinen Lok hören die Schienen auf, da legt ihr die Maus im letzten Augenblick eine Zuckerstange nach der anderen vor die Räder, bis zum Christbaum |
| [`karton_im_karton`](vorschau/weihnachten/karton_im_karton_64x16_vorschau.gif) | Weihnachten | Im großen Paket steckt ein kleineres und darin noch ein kleineres, und aus dem winzigsten springt die Maus mit einer Schleife auf dem Kopf dem Bären entgegen |
| [`lichterlasso`](vorschau/advent/lichterlasso_64x16_vorschau.gif) | Advent | Die Maus schwingt die Lichterkette wie ein Lasso um die Baumspitze und rennt so lange um die Tanne, bis sie von oben bis unten leuchtet |
| [`tuerchenpaket`](vorschau/weihnachten/tuerchenpaket_64x16_vorschau.gif) | Weihnachten | Der Kater zieht ein Päckchen aus dem winzigen Türchen, es wird lang wie Gummi, und plopp, ist es größer als er selbst |
| [`abgeschleppt`](vorschau/advent/abgeschleppt_64x16_vorschau.gif) | Advent | Der Abschleppwagen will den Schlitten aus dem Halteverbot ziehen, da wacht das Rentier auf und fliegt davon, und der Wagen baumelt hinten mit |
| [`rutschstange`](vorschau/advent/rutschstange_64x16_vorschau.gif) | Advent | Das rote Licht blinkt, drei Mäuse sausen an der Stange hinunter ins Feuerwehrauto und bringen dem Christbaum seinen Stern |
| [`dachbaum`](vorschau/advent/dachbaum_64x16_vorschau.gif) | Advent | Das Bäumchen im Haus der Maus wächst und wächst, bis es das ganze Dach wie einen Hut auf der Spitze trägt |
| [`mehlgespenst`](vorschau/weihnachten/mehlgespenst_64x16_vorschau.gif) | Weihnachten | Der Maus fällt die Mehltüte auf den Kopf, der Kater hält sie für ein Gespenst, da niest sie, und nun ist er weiß |
| [`garderobenhirsch`](vorschau/advent/garderobenhirsch_64x16_vorschau.gif) | Advent | Die Gäste halten das Rentier im Flur für den Kleiderständer und werfen ihm Hut, Mütze und Schal zu, da spaziert es mit allem davon |
| [`atembilder`](vorschau/winter/atembilder_64x16_vorschau.gif) | Winter | In der Kälte haucht die Maus einen Käse, der Hase eine Möhre und der Kater eine Maus, da haucht er schnell noch ein Herz hinterher |
| [`heizpilz`](vorschau/winter/heizpilz_64x16_vorschau.gif) | Winter | Die Maus klopft an den großen roten Pilz, da glüht er und taut die Wiese auf, und alle wärmen sich an ihrem Heizpilz |
| [`hosenschlitten`](vorschau/winter/hosenschlitten_64x16_vorschau.gif) | Winter | Die Hose auf der Leine ist steif gefroren, da nimmt die Maus sie als Schlitten |
| [`glockenbluemchen`](vorschau/winter/glockenbluemchen_64x16_vorschau.gif) | Winter | Das Schneeglöckchen läutet wirklich, und Bär, Igel und Hase schauen unter ihren Schneedeckeln hervor, denn es wird Frühling |
| [`eisblume_verschenkt`](vorschau/winter/eisblume_verschenkt_64x16_vorschau.gif) | Winter | Die Maus schenkt dem Bären eine Eisblume, sie schmilzt in seinen Tatzen, und aus dem Tropfen im Blumentopf wächst eine echte |
| [`fruehes_winterfell`](vorschau/winter/fruehes_winterfell_64x16_vorschau.gif) | Winter | Der Hase hat sein weißes Winterfell zu früh und versteckt sich vor dem Fuchs als Kugel zwischen den Schafen, bis es endlich schneit |
| [`abrissball`](vorschau/silvester/abrissball_64x16_vorschau.gif) | Silvester | Alle ducken sich vor der großen grauen Kugel am Kran, da geht das Licht an, und es ist eine Discokugel |
| [`sardinenfest`](vorschau/silvester/sardinenfest_64x16_vorschau.gif) | Silvester | Der Kater rollt hungrig die Fischdose auf, da feiern darin vier Fische Silvester und schenken ihm ein Hütchen |
| [`zettfeuerwerk`](vorschau/silvester/zettfeuerwerk_64x16_vorschau.gif) | Silvester | Der Bär verschläft Silvester, doch jedes Z, das er schnarcht, platzt um Mitternacht als Feuerwerk |
| [`mondschnur`](vorschau/silvester/mondschnur_64x16_vorschau.gif) | Silvester | Der Mond ist zu hell für das Feuerwerk, da zieht die Maus an seiner Schnur, klick, und er ist aus |
| [`waschstrasse`](vorschau/silvester/waschstrasse_64x16_vorschau.gif) | Silvester | Der Elefant kommt blitzblank aus der Waschstraße, da niest er noch eine Ladung Konfetti aus dem Rüssel |
| [`vierundzwanzig`](vorschau/advent/vierundzwanzig_64x16_vorschau.gif) | Advent | Die Maus klopft an das Türchen mit der 24, da wird die 2 ein Schwan und die 4 ein Segelboot, und beide fahren mit ihr über den nächtlichen See |
| [`faltschlitten`](vorschau/advent/faltschlitten_64x16_vorschau.gif) | Advent | Die Parklücke ist zu klein, also faltet der Weihnachtsmann seinen Schlitten immer kleiner zusammen und steckt ihn in die Tasche |
| [`kreuz_und_kringel`](vorschau/weihnachten/kreuz_und_kringel_64x16_vorschau.gif) | Weihnachten | Kater und Maus spielen drei in einer Reihe, und weil der Kater fast gewonnen hat, isst die Maus einfach einen seiner Kringel auf |
| [`leuchtkirsche`](vorschau/weihnachten/leuchtkirsche_64x16_vorschau.gif) | Weihnachten | Die Maus nascht eine Kirsche nach der anderen von der Festtorte, nur die letzte sitzt fest, denn sie ist die Nase vom Rentier |
| [`wasserski`](vorschau/winter/wasserski_64x16_vorschau.gif) | Winter | Der Wal zieht den Pinguin auf Wasserskiern durch die Wellen, springt hoch hinaus, und der Pinguin landet auf seinem Rücken |
| [`handtuchscholle`](vorschau/winter/handtuchscholle_64x16_vorschau.gif) | Winter | Drei Pinguine besetzen die Eisscholle mit Handtüchern, da legt sich das Walross darauf, und nun liegen die Handtücher eben auf dem Walross |
| [`sturmfahne`](vorschau/winter/sturmfahne_64x16_vorschau.gif) | Winter | Im Sturm flattern Bär, Hase und Maus waagerecht am Laternenpfahl, und unten kriecht die Schnecke in aller Ruhe gegen den Wind |
| [`baerentausch`](vorschau/winter/baerentausch_64x16_vorschau.gif) | Winter | Der Braunbär wälzt sich weiß, der Eisbär badet sich im Kakao braun, dann schütteln sich beide, und nun haben beide Flecken |
| [`muetzenberge`](vorschau/winter/muetzenberge_64x16_vorschau.gif) | Winter | Die Maus klettert auf rote Berge mit weißem Gipfel, da heben sie sich, und es sind die Mützen von drei riesigen Wichteln |
| [`mauszeiger`](vorschau/silvester/mauszeiger_64x16_vorschau.gif) | Silvester | Der großen Uhr fällt kurz vor Mitternacht der Zeiger herunter, da macht sich die Maus lang und zeigt selbst auf die Zwölf |
| [`eckiges_feuerwerk`](vorschau/silvester/eckiges_feuerwerk_64x16_vorschau.gif) | Silvester | Die Maus schießt ein rundes Feuerwerk, der kleine Außerirdische ein viereckiges, und zusammen wird es das schönste von allen |
| [`dachschuettler`](vorschau/silvester/dachschuettler_64x16_vorschau.gif) | Silvester | Bei jedem Glockenschlag rutscht einem Haus der Schnee vom bunten Dach, und unter dem letzten weißen Haufen sitzt der Bär |
| [`nullenauto`](vorschau/silvester/nullenauto_64x16_vorschau.gif) | Silvester | Um Mitternacht rollen die vier Nullen aus der Leuchtuhr davon, die Maus pfeift sie zurück und macht Räder für ihr Auto daraus |
| [`malbuch`](vorschau/silvester/malbuch_64x16_vorschau.gif) | Silvester | Im Malbuch ist Silvester noch farblos, die Maus malt das Feuerwerk und den Bären aus, und der malt ihr dafür ein großes rotes Herz |
| [`achtmann`](vorschau/advent/achtmann_64x16_vorschau.gif) | Advent | Die große 8 hüpft vom Türchen in den Schnee, wird zugeschneit, und die Maus wirft ihr Möhre und Hut zu: aus der Acht ist ein Schneemann geworden |
| [`pfeilbaum`](vorschau/advent/pfeilbaum_64x16_vorschau.gif) | Advent | Die Maus folgt drei grünen Pfeilen, und am Ende ist gar nichts da, da drehen sich die Pfeile nach oben, setzen sich übereinander und sind der Christbaum |
| [`neunballon`](vorschau/advent/neunballon_64x16_vorschau.gif) | Advent | Dem riesigen Christbaum fehlt der Stern, da zieht die Maus an der großen 9, die wird ein blauer Luftballon und trägt sie bis zur Spitze hinauf |
| [`kranzlenkrad`](vorschau/advent/kranzlenkrad_64x16_vorschau.gif) | Advent | Die Maus dreht am Türkranz wie an einem Lenkrad, da fährt ihr ganzes Haus los, bis es neben dem Haus des Bären steht |
| [`bartpiste`](vorschau/weihnachten/bartpiste_64x16_vorschau.gif) | Weihnachten | Die Maus rodelt einen steilen weißen Berg hinunter, und von weitem ist er der lange Bart des schlafenden Weihnachtsmanns |
| [`apfelstern`](vorschau/weihnachten/apfelstern_64x16_vorschau.gif) | Weihnachten | Die Maus hüpft auf den Apfel, er springt in zwei Hälften, in jeder steckt ein Stern, und einer davon fliegt auf die Spitze des Christbaums |
| [`stangenherz`](vorschau/weihnachten/stangenherz_64x16_vorschau.gif) | Weihnachten | Kater und Maus schieben ihre Zuckerstangen aufeinander zu, da neigen sie sich zueinander und sind ein großes rot-weißes Herz |
| [`sternenkiste`](vorschau/weihnachten/sternenkiste_64x16_vorschau.gif) | Weihnachten | Vor lauter Wolken ist kein Stern zu sehen, da sticht der Kater Löcher in einen Karton, und drinnen haben Maus und kleiner Bär ihren eigenen Sternenhimmel |
| [`zackenwald`](vorschau/winter/zackenwald_64x16_vorschau.gif) | Winter | Die Maus spaziert durch einen kleinen Tannenwald, da rutscht der Schnee herunter, und die Tannen sind die Zacken auf dem Rücken eines schlafenden Drachen |
| [`schneerechnung`](vorschau/winter/schneerechnung_64x16_vorschau.gif) | Winter | Große Kugel plus kleine Kugel plus Möhre ist gleich Schneemann, und Schneemann plus Schneefrau ist gleich ein großes Herz |
| [`sonnenball`](vorschau/winter/sonnenball_64x16_vorschau.gif) | Winter | Der Seehund fängt die sinkende Sonne mit der Nase auf und stupst sie wieder in den Himmel, bis sie müde ist und ihm der Mond auf die Nase plumpst |
| [`alle_gleich_gross`](vorschau/winter/alle_gleich_gross_64x16_vorschau.gif) | Winter | Vier Köpfe schauen gleich hoch aus dem Schnee, doch als er schmilzt, steht der Pinguin auf einem Hocker und die Maus auf einem wackligen Turm aus Päckchen |
| [`pinguinstoss`](vorschau/winter/pinguinstoss_64x16_vorschau.gif) | Winter | Die Pinguine stoßen sich auf dem Eis immer hin und her an, bis der dicke Bär angerutscht kommt und alle auf einmal davonfliegen |
| [`wolkenwaesche`](vorschau/winter/wolkenwaesche_64x16_vorschau.gif) | Winter | Die schmutzige graue Wolke kommt in die Waschmaschine, schwebt blitzweiß wieder heraus, und nun schneit es, bis alles weiß ist |
| [`eins_hebt_ab`](vorschau/silvester/eins_hebt_ab_64x16_vorschau.gif) | Silvester | Die Ziffern hüpfen herein, 3, 2 und 1, die Eins hebt ab wie eine Rakete und platzt am Himmel zur riesigen bunten Null |
| [`nachtloecher`](vorschau/silvester/nachtloecher_64x16_vorschau.gif) | Silvester | Jede Rakete macht ein rundes Loch in die Nacht, dahinter ist schon Tag, bis die ganze Nacht weggeplatzt ist und die Neujahrssonne scheint |
| [`ladebalken`](vorschau/silvester/ladebalken_64x16_vorschau.gif) | Silvester | Das neue Jahr wird geladen, doch das letzte Feld bleibt leer, da legt sich die Maus selbst in die Lücke, und der volle Balken steigt als Feuerwerk auf |
| [`herzklee`](vorschau/silvester/herzklee_64x16_vorschau.gif) | Silvester | Vier Freunde haben jeder ein grünes Herz, und zusammen werden sie ein riesiges vierblättriges Kleeblatt |
| [`ziffernwalzer`](vorschau/silvester/ziffernwalzer_64x16_vorschau.gif) | Silvester | Um Mitternacht springen die 1 und die 2 von der Uhr und tanzen Walzer, und danach stehen sie verkehrt herum, und die Uhr zeigt 21 |
| [`zischballon`](vorschau/silvester/zischballon_64x16_vorschau.gif) | Silvester | Der Luftballon der Maus zischt in Kringeln davon, der Bär pustet einen riesigen auf, vergisst loszulassen und zischt selbst durch die Nacht |
| [`huetchenstart`](vorschau/silvester/huetchenstart_64x16_vorschau.gif) | Silvester | Um Mitternacht heben die Partyhütchen ab wie Raketen, zwei platzen bunt, und das dritte setzt sich dem Mond auf den Kopf |
| [`troetenhaus`](vorschau/silvester/troetenhaus_64x16_vorschau.gif) | Silvester | Das stille Haus macht die Fensteraugen auf, aus der Tür rollt sich eine lange gestreifte Tröte, der Schornstein spuckt Konfetti, und die Maus tutet winzig zurück |
| [`vierstuhl`](vorschau/advent/vierstuhl_64x16_vorschau.gif) | Advent | Die große 4 vom Türchen steht auf dem Kopf und ist ein Stuhl für den frierenden Bären |
| [`zehnerkranz`](vorschau/advent/zehnerkranz_64x16_vorschau.gif) | Advent | Aus der 0 wird ein Adventskranz und aus der 1 die Kerze darin |
| [`nasensonne`](vorschau/advent/nasensonne_64x16_vorschau.gif) | Advent | Hinter dem Hügel geht etwas Rotes auf, doch es ist nicht die Sonne, sondern die Nase vom Rentier |
| [`dreikamel`](vorschau/weihnachten/dreikamel_64x16_vorschau.gif) | Weihnachten | Die 3 kippt vom Türchen und ist ein Kamel, und die Maus reitet darauf zur Krippe |
| [`linienbaum`](vorschau/weihnachten/linienbaum_64x16_vorschau.gif) | Weihnachten | Die Maus läuft einer gezeichneten Linie nach, bis daraus ein Christbaum wird |
| [`blinzelduell`](vorschau/winter/blinzelduell_64x16_vorschau.gif) | Winter | Eule und Kater starren sich an, bis herauskommt, dass die Eule längst schläft |
| [`aneinander_vorbei`](vorschau/winter/aneinander_vorbei_64x16_vorschau.gif) | Winter | Zwei Mäuse wollen sich besuchen, die eine läuft über den Berg, die andere durch den Tunnel darunter |
| [`dackelkloetze`](vorschau/winter/dackelkloetze_64x16_vorschau.gif) | Winter | Drei verkehrte Bauklötze ergeben einen Dackel, und der springt aus dem Bild |
| [`sprechblasen`](vorschau/winter/sprechblasen_64x16_vorschau.gif) | Winter | Maus und Bär reden zugleich, bis die Blasen platzen und jeder ein halbes Herz übrig hat |
| [`noch_einer`](vorschau/winter/noch_einer_64x16_vorschau.gif) | Winter | Drei passen auf die Eisscholle, doch mit der winzigen Maus geht sie unter |
| [`mondohren`](vorschau/silvester/mondohren_64x16_vorschau.gif) | Silvester | Das Feuerwerk setzt dem Mond Mausohren, Katzenohren und Hasenohren auf |
| [`zwei_schwaene`](vorschau/advent/zwei_schwaene_64x16_vorschau.gif) | Advent | Die 22 springt vom Türchen ins Wasser, aus den Zweien werden zwei Schwäne, und zwischen ihren Hälsen steht ein Herz |
| [`siebenrutsche`](vorschau/advent/siebenrutsche_64x16_vorschau.gif) | Advent | Die 7 kippt vom Türchen und ist eine Rutsche, und nach dem kleinen Bären ist sie eine 1 |
| [`achterbahn`](vorschau/advent/achterbahn_64x16_vorschau.gif) | Advent | Die 8 legt sich hin und ist eine Rennbahn mit zwei Schleifen, und in der Mitte lässt ein Auto das andere vor |
| [`tuer_in_tuer`](vorschau/advent/tuer_in_tuer_64x16_vorschau.gif) | Advent | Hinter jedem Türchen ist noch ein kleineres, und aus dem letzten schaut ein großes grünes Auge |
| [`ausgelaufen`](vorschau/advent/ausgelaufen_64x16_vorschau.gif) | Advent | Stern, Tanne und Kugel laufen voll Farbe, doch die Kugel hat unten ein Loch |
| [`tonbalken`](vorschau/weihnachten/tonbalken_64x16_vorschau.gif) | Weihnachten | Die bunten Balken der Musik hüpfen im Takt und werden zuletzt ein Christbaum |
| [`plus_und_mal`](vorschau/weihnachten/plus_und_mal_64x16_vorschau.gif) | Weihnachten | Plus und Malzeichen streiten sich um die Baumspitze und werden zusammen ein Stern |
| [`farbkuss`](vorschau/weihnachten/farbkuss_64x16_vorschau.gif) | Weihnachten | Ein blauer und ein gelber Klecks umarmen sich und werden ein grüner Christbaum, der rote zerspringt zu Kugeln |
| [`klammergesicht`](vorschau/winter/klammergesicht_64x16_vorschau.gif) | Winter | Zwei Punkte, ein Strich und eine Klammer sind ein trauriges Gesicht, bis die Maus die Klammer umdreht |
| [`alleskoenner`](vorschau/winter/alleskoenner_64x16_vorschau.gif) | Winter | Eine rote Schüssel ist erst ein Dach, dann ein Regenschirm und zuletzt ein Boot |
| [`eiswuerfel`](vorschau/winter/eiswuerfel_64x16_vorschau.gif) | Winter | Der Bär macht aus einem riesigen Eisblock ein Kunstwerk, bis nur noch ein Würfel für das Glas der Maus übrig ist |
| [`grosse_kloetze`](vorschau/winter/grosse_kloetze_64x16_vorschau.gif) | Winter | Ein Bild aus riesigen Klötzen wird mit jedem Hüpfer der Maus schärfer, bis der Kater herausschaut |
| [`mondrutsche`](vorschau/winter/mondrutsche_64x16_vorschau.gif) | Winter | Die Maus klettert bis über den Mond und saust auf der längsten Rutsche der Welt in einen Pudding |
| [`treffer`](vorschau/winter/treffer_64x16_vorschau.gif) | Winter | Ein Schneeball klatscht uns genau auf die Scheibe, und die Maus wischt sich ein Guckloch frei |
| [`drei_geht`](vorschau/silvester/drei_geht_64x16_vorschau.gif) | Silvester | Um Mitternacht setzt die 3 der 31 ihren Hut auf und geht, und übrig bleibt der 1. Januar |
| [`zwei_uhren`](vorschau/silvester/zwei_uhren_64x16_vorschau.gif) | Silvester | Eine Uhr feiert viel zu früh, dreht verlegen zurück und wartet auf die andere |
| [`zwei_lichter`](vorschau/silvester/zwei_lichter_64x16_vorschau.gif) | Silvester | Zwei Lichter kommen wie riesige Augen aus der Dunkelheit, und es sind zwei Mäuse mit Laternen |
| [`schwanenei`](vorschau/advent/schwanenei_64x16_vorschau.gif) | Advent | Die 20 vom Türchen wird Schwan und Ei, und heraus schlüpft eine winzige 2, die selbst ein kleiner Schwan wird |
| [`vierzehn_auf_see`](vorschau/advent/vierzehn_auf_see_64x16_vorschau.gif) | Advent | Aus der 4 wird ein Segelboot, das im Dunkeln den Weg verliert, bis die 1 als Leuchtturm angeht |
| [`elferleiter`](vorschau/advent/elferleiter_64x16_vorschau.gif) | Advent | Die beiden Einsen der 11 stellen sich als Leiter hin, damit die Maus den Stern auf den Christbaum setzen kann |
| [`geteiltes_licht`](vorschau/advent/geteiltes_licht_64x16_vorschau.gif) | Advent | Ein einziges Flämmchen hüpft über vier traurige Kerzen, bis sie es sich mit einem Kuss teilen und alle leuchten |
| [`balkenhaus`](vorschau/advent/balkenhaus_64x16_vorschau.gif) | Advent | Die Maus zieht Stab für Stab aus der 8 und baut sich daraus ein Haus, bis nur noch eine 1 übrig ist |
| [`dreizehnfalter`](vorschau/advent/dreizehnfalter_64x16_vorschau.gif) | Advent | Aus der 13 wird ein Schmetterling mitten im Winter, und die Maus schenkt ihm ihren Schal |
| [`fuenf_im_spiegel`](vorschau/weihnachten/fuenf_im_spiegel_64x16_vorschau.gif) | Weihnachten | Die 5 sieht im Spiegel eine 2, die steigt heraus, und zusammen sind sie die 25 |
| [`sternampel`](vorschau/weihnachten/sternampel_64x16_vorschau.gif) | Weihnachten | Der Stern wird zur Ampel, und die drei Könige warten, bis die Entenfamilie über den Weg ist |
| [`kuckuck_da`](vorschau/weihnachten/kuckuck_da_64x16_vorschau.gif) | Weihnachten | Der große Bär spielt Verstecken hinter seinen Tatzen, und am Ende sitzt ihm die Maus auf der Nase |
| [`hochhausbaum`](vorschau/weihnachten/hochhausbaum_64x16_vorschau.gif) | Weihnachten | Die Fenster eines Hochhauses leuchten als Christbaum, nur der Stern fehlt, denn oben schläft der kleine Bär |
| [`falscher_pinguin`](vorschau/winter/falscher_pinguin_64x16_vorschau.gif) | Winter | Der dritte Pinguin wackelt verkehrt herum, denn er ist der Kater, und dann tragen alle Katzenohren |
| [`baum_geht_heim`](vorschau/winter/baum_geht_heim_64x16_vorschau.gif) | Winter | Der kleine Christbaum gibt seine Kugeln zurück und bringt dem dunklen Wald ein rotes Lämpchen mit |
| [`notenroller`](vorschau/winter/notenroller_64x16_vorschau.gif) | Winter | Eine Note mit zwei Köpfen wird zum Roller, der nur fährt, solange der Bär Trompete spielt |
| [`pfeil_sagt_wo`](vorschau/silvester/pfeil_sagt_wo_64x16_vorschau.gif) | Silvester | Alle rennen dem großen Pfeil nach, bis er nach oben zeigt und selbst als Rakete davonfliegt |
| [`farblichter`](vorschau/silvester/farblichter_64x16_vorschau.gif) | Silvester | Rotes, grünes und blaues Licht mischen sich und werden zusammen der weiße Mond im Feuerwerk |
| [`fuenf_spatzen`](vorschau/silvester/fuenf_spatzen_64x16_vorschau.gif) | Silvester | Fünf Spatzen zählen den Countdown, und zur Null kommen sie mit Hütchen zum kleinsten zurück |
| [`rakete_in_rakete`](vorschau/silvester/rakete_in_rakete_64x16_vorschau.gif) | Silvester | In der dicken Rakete steckt eine kleinere und darin noch eine, und aus dem letzten Pünktchen wird die größte Blume |
| [`licht_aus`](vorschau/silvester/licht_aus_64x16_vorschau.gif) | Silvester | Die Maus macht Haus für Haus das Licht aus, bis der ganze Himmel voller Sterne ist und die Häuser staunen |
| [`achterbrille`](vorschau/advent/achterbrille_64x16_vorschau.gif) | Advent | Der Bär sieht alles verschwommen, da kippt die 8 vom Türchen und wird seine Brille, und drüben stehen gestochen scharf Maus und Christbaum |
| [`fuenf_wird_sechs`](vorschau/advent/fuenf_wird_sechs_64x16_vorschau.gif) | Advent | Die Maus füttert die 5 auf dem Türchen mit drei Keksen, ihr Bauch geht zu, und als runde 6 begrüßt sie den Nikolaus |
| [`herz_aus_drei`](vorschau/advent/herz_aus_drei_64x16_vorschau.gif) | Advent | Ein rotes Eck und die 3 vom Türchen rücken zusammen, kippen um und sind ein großes Herz für den Bären |
| [`zuckerbrauen`](vorschau/advent/zuckerbrauen_64x16_vorschau.gif) | Advent | Zwei Striche Zuckerguss machen das Lebkuchengesicht erst böse, dann traurig und zuletzt mit Schnurrbart fröhlich |
| [`siebenbumerang`](vorschau/advent/siebenbumerang_64x16_vorschau.gif) | Advent | Die Maus wirft die 7 vom Türchen wie einen Bumerang, und beim zweiten Mal stupst sie den Stern auf die Baumspitze |
| [`drei_gaeste`](vorschau/weihnachten/drei_gaeste_64x16_vorschau.gif) | Weihnachten | Hasenohren, Mütze und Geweih schauen hinter dem Geschenk hervor, doch dahinter sitzt nur der kleine Bär und isst alle drei Kekse |
| [`kugel_ohne_ende`](vorschau/weihnachten/kugel_ohne_ende_64x16_vorschau.gif) | Weihnachten | Der Blick fliegt in die Christbaumkugel, darin steht wieder ein Baum mit einer Kugel, und so geht es endlos weiter |
| [`strich_lacht`](vorschau/winter/strich_lacht_64x16_vorschau.gif) | Winter | Ein weißer Strich ist erst eine Rutsche, dann eine Hängematte und zuletzt der lachende Mund eines großen Gesichts |
| [`zwei_halbe`](vorschau/winter/zwei_halbe_64x16_vorschau.gif) | Winter | Die Maus spielt mit einem gelben Halbrund im Schnee, bis sie merkt, dass dem Mond genau diese Hälfte fehlt |
| [`mutige_maus`](vorschau/winter/mutige_maus_64x16_vorschau.gif) | Winter | Die kleine Maus piepst den Kater in die Flucht und merkt nicht, dass hinter ihr der riesige Bär brüllt |
| [`zelttausch`](vorschau/winter/zelttausch_64x16_vorschau.gif) | Winter | Hinter dem Zauberzelt wird der jagende Kater winzig und die Maus riesig, und danach sind sie Freunde |
| [`zusammengerutscht`](vorschau/winter/zusammengerutscht_64x16_vorschau.gif) | Winter | Vier frierende Spatzen rutschen auf dem Draht zur dicken Eule in die Mitte und kuscheln sich warm |
| [`unterwasserflug`](vorschau/winter/unterwasserflug_64x16_vorschau.gif) | Winter | Der Pinguin kann nicht fliegen wie die Möwe, doch unter Wasser fliegt er schöner als jeder Vogel |
| [`null_fehlt`](vorschau/silvester/null_fehlt_64x16_vorschau.gif) | Silvester | Drei, zwei, eins, doch die Null schläft unter dem Schnee, bis die Maus sie an ihren Platz rollt und das Feuerwerk losgeht |
| [`leuchtkater`](vorschau/silvester/leuchtkater_64x16_vorschau.gif) | Silvester | Ein Funke zeichnet einen Kater aus Licht an den Himmel, hüpft ihm ins Herz und lässt ihn von innen leuchten |
| [`raketenmosaik`](vorschau/silvester/raketenmosaik_64x16_vorschau.gif) | Silvester | Jede Rakete setzt ein Bildstück an den Himmel, bis dort ein riesiges Glücksschwein zwinkert |
| [`hulazehn`](vorschau/silvester/hulazehn_64x16_vorschau.gif) | Silvester | Die 0 der Zehn wird zum Hula-Reifen der 1, und danach stehen die beiden erst einmal verkehrt herum |
| [`neunlutscher`](vorschau/advent/neunlutscher_64x16_vorschau.gif) | Advent | Die große 9 hüpft vom Türchen und ist auf einmal ein Lutscher, der Kater schleckt ihn weg, und der Stiel ist eine 1 |
| [`neun_kopfstand`](vorschau/advent/neun_kopfstand_64x16_vorschau.gif) | Advent | Die Maus hat den Nikolaus verschlafen und stellt die 9 auf den Kopf, da ist wieder der sechste, und er füllt den leeren Stiefel |
| [`mundsuche`](vorschau/advent/mundsuche_64x16_vorschau.gif) | Advent | Der Kater hat keinen Mund und probiert die Ziffern vom Türchen an, erst die umgekippte 3 passt genau unter seine Nase |
| [`gerecht_geteilt`](vorschau/advent/gerecht_geteilt_64x16_vorschau.gif) | Advent | Ein hungriges Maul schnappt immer dort, wo mehr Kekse liegen, bis die Maus ihren eigenen dazulegt und es ein Gleichheitszeichen ist |
| [`knabberbaum`](vorschau/weihnachten/knabberbaum_64x16_vorschau.gif) | Weihnachten | Die Maus knabbert ein Loch in das weiße Blatt, der Bär schiebt ein grünes dahinter, und das Loch ist ein Christbaum |
| [`rollentausch`](vorschau/weihnachten/rollentausch_64x16_vorschau.gif) | Weihnachten | Der kleine Christbaum wirft dem Bären seine Kugeln ans Fell und den Stern auf den Kopf und ist nun selbst ganz leer |
| [`freigeleckt`](vorschau/winter/freigeleckt_64x16_vorschau.gif) | Winter | Draußen leckt eine Hundeschnauze das zugefrorene Fenster Streifen für Streifen frei, und dann lacht ein riesiger Hund die Maus an |
| [`falsches_vogelhaus`](vorschau/winter/falsches_vogelhaus_64x16_vorschau.gif) | Winter | Zwei Spatzen setzen sich auf das neue Vogelhaus, da blinzeln seine runden Fenster, denn es ist der Kater |
| [`tropfenreise`](vorschau/winter/tropfenreise_64x16_vorschau.gif) | Winter | Ein Tropfen steigt aus dem Meer als Wolke auf, fällt als Flocke auf den Berg und rutscht geschmolzen ins Meer zurück |
| [`tuer_in_den_sommer`](vorschau/winter/tuer_in_den_sommer_64x16_vorschau.gif) | Winter | Hinter der blauen Tür im Schnee ist Sommer, die Maus holt den durchgefrorenen Bären, und um sie herum gehen Blumen auf |
| [`zieh_mal`](vorschau/winter/zieh_mal_64x16_vorschau.gif) | Winter | Maus und Kater ziehen links und rechts am Schneehügel, da schüttelt er sich, und es ist ein Elefant |
| [`nasenkelch`](vorschau/silvester/nasenkelch_64x16_vorschau.gif) | Silvester | Ein goldener Kelch im Dunkeln, daneben gehen Augen auf, und es sind Bär und Kater, die sich die Nasen reiben |
| [`wuerfel_schaut`](vorschau/silvester/wuerfel_schaut_64x16_vorschau.gif) | Silvester | Die Punkte auf dem riesigen Würfel sind Augen und Mund, und bei der Sechs fliegen sie als Feuerwerk davon |
| [`mond_spielt_mit`](vorschau/silvester/mond_spielt_mit_64x16_vorschau.gif) | Silvester | Der Maus fehlt die vierte gelbe Scheibe in der Reihe, da hüpft der Mond vom Himmel in die Lücke |
| [`null_trampolin`](vorschau/silvester/null_trampolin_64x16_vorschau.gif) | Silvester | Die Maus hüpft über 3, 2 und 1 hinunter, und die 0 legt sich hin und ist ein Trampolin bis zum Mond |
| [`mond_hinter_steinen`](vorschau/silvester/mond_hinter_steinen_64x16_vorschau.gif) | Silvester | Mit jedem Ballwurf nimmt die Maus Steine aus der bunten Mauer, und dahinter wohnt der Mond |
| [`knall_fuer_knall`](vorschau/silvester/knall_fuer_knall_64x16_vorschau.gif) | Silvester | Zwei grüne Augen kommen im Dunkeln näher, bei jedem Knall schaut der Kater unschuldig, und dann bringt er nur ein Hütchen |
| [`raketenuhr`](vorschau/silvester/raketenuhr_64x16_vorschau.gif) | Silvester | Bei jedem Schlag saust eine der zwölf Raketen von der Uhr, bis sie leer und weiß ist und so rund wie der Mond |
| [`beckenschlag`](vorschau/silvester/beckenschlag_64x16_vorschau.gif) | Silvester | Beim Neujahrskonzert schläft die Maus mit ihren Becken ein und gibt dann mit einem einzigen Schlag das Feuerwerk frei |
| [`mond_zaehlt`](vorschau/silvester/mond_zaehlt_64x16_vorschau.gif) | Silvester | Der Mond zählt 3, 2, 1, 0 und wird dabei immer schmaler, bis es stockdunkel ist, und springt dann mit Partyhut wieder hervor |
| [`elferohren`](vorschau/advent/elferohren_64x16_vorschau.gif) | Advent | Die Maus kitzelt die große 11 auf dem Türchen, da rutscht es hinunter, und die beiden Einsen sind die Ohren eines riesigen Hasen |
| [`ausrufkerze`](vorschau/advent/ausrufkerze_64x16_vorschau.gif) | Advent | Die Maus erschrickt im Dunkeln, ihr Ausrufezeichen fällt herunter, und auf den Kopf gestellt ist es eine Kerze, geraschelt hat nur der Bär mit ihrem Geschenk |
| [`achterschleife`](vorschau/advent/achterschleife_64x16_vorschau.gif) | Advent | Die 8 hüpft vom Türchen, legt sich quer auf das Paket und ist eine rote Schleife, und dann trägt der Kater im Karton sie auf dem Kopf |
| [`rote_nasen`](vorschau/advent/rote_nasen_64x16_vorschau.gif) | Advent | Alle kichern über die rote Nase vom Rentier, da plumpst auch der Maus, dem Hasen und dem Bären eine rote Beere auf die Nase, und es strahlt |
| [`halber_baum`](vorschau/weihnachten/halber_baum_64x16_vorschau.gif) | Weihnachten | Die Maus ist allein mit einem halben Christbaum, da schiebt sie einen Spiegel daneben, und die Maus im Spiegel hüpft heraus und bringt ihr ein Geschenk |
| [`ofengesicht`](vorschau/weihnachten/ofengesicht_64x16_vorschau.gif) | Weihnachten | In der dunklen Küche glüht ein unheimliches Gesicht, doch als die Maus Licht macht, ist es nur der Herd, in dem die Kekse backen |
| [`taubenfluegel`](vorschau/weihnachten/taubenfluegel_64x16_vorschau.gif) | Weihnachten | Der kleine Bär kommt mit dem Stern nicht hinauf zur Spitze vom riesigen Christbaum, da setzen sich zwei weiße Tauben auf seine Schultern und sind seine Flügel |
| [`brille_beschlaegt`](vorschau/winter/brille_beschlaegt_64x16_vorschau.gif) | Winter | Dem großen Bären beschlägt im Warmen die Brille, da malt ihm die Maus zwei lustige Augen auf die Gläser |
| [`horizontseil`](vorschau/winter/horizontseil_64x16_vorschau.gif) | Winter | Bär und Kater heben die weiße Linie am Boden auf und schwingen sie als Springseil, und Maus, Tanne und Mond hüpfen darüber |
| [`huetchenboot`](vorschau/silvester/huetchenboot_64x16_vorschau.gif) | Silvester | Die Maus dreht ihren Papierhut um und segelt darin zum Fest auf der Insel, und dort setzt sie ihn zum Feuerwerk wieder auf |
| [`haus_duckt_sich`](vorschau/silvester/haus_duckt_sich_64x16_vorschau.gif) | Silvester | Das hohe Haus versperrt der kleinen Maus die Sicht auf das Feuerwerk, da duckt es sich ganz tief, und beide schauen zu |
| [`stern_bleibt`](vorschau/silvester/stern_bleibt_64x16_vorschau.gif) | Silvester | Neben den bunten Raketen schaut niemand den kleinen Stern an, doch als der Himmel dunkel wird, ist er als Einziger noch da |
| [`kruemel_weckt`](vorschau/silvester/kruemel_weckt_64x16_vorschau.gif) | Silvester | Trommel, Trompete und Feuerwerk wecken den riesigen Hund nicht auf, erst als die Maus ganz leise am Keks knabbert, ist er hellwach |
| [`haus_zaehlt`](vorschau/silvester/haus_zaehlt_64x16_vorschau.gif) | Silvester | Die Fenster im riesigen Haus leuchten als 3, 2, 1 und 0, und dann werden sie zu einem lachenden Gesicht |
| [`freier_stuhl`](vorschau/weihnachten/freier_stuhl_64x16_vorschau.gif) | Weihnachten | Am Weihnachtstisch ist ein Stuhl frei, und draußen steht der kleine Pinguin allein im Schnee, da holt ihn die Maus herein |
| [`kekse_im_dunkeln`](vorschau/advent/kekse_im_dunkeln_64x16_vorschau.gif) | Advent | Immer wenn es dunkel wird, fehlt ein Keks, bis die Maus schnell das Licht anmacht und den Christbaum mit vollem Mund erwischt |
| [`paketroboter`](vorschau/weihnachten/paketroboter_64x16_vorschau.gif) | Weihnachten | Die Pakete hüpfen übereinander und werden ein Roboter, der den Stern auf den Christbaum setzt und wieder auseinanderpurzelt |
| [`wand_dazwischen`](vorschau/weihnachten/wand_dazwischen_64x16_vorschau.gif) | Weihnachten | Der Bär hat einen Baum ohne Stern und die Maus nebenan einen Stern ohne Baum, da knabbert sie ein Loch in die Wand |
| [`zwei_bleiben_an`](vorschau/advent/zwei_bleiben_an_64x16_vorschau.gif) | Advent | Die Maus macht die Lampen am Christbaum aus, doch zwei grüne leuchten weiter, denn es sind die Augen vom großen Kater |
| [`bommel_huegel`](vorschau/weihnachten/bommel_huegel_64x16_vorschau.gif) | Weihnachten | Die Maus macht es sich auf dem weißen Ball oben auf dem roten Hügel gemütlich, da hebt sich der Hügel, und darunter schaut der Weihnachtsmann heraus, denn es ist seine Mütze |
| [`fest_nach_draussen`](vorschau/weihnachten/fest_nach_draussen_64x16_vorschau.gif) | Weihnachten | Der Schneemann steht traurig allein draußen und kann nicht in die warme Stube, da schieben Bär und Maus den ganzen Christbaum zu ihm hinaus |
| [`licht_von_haus_zu_haus`](vorschau/advent/licht_von_haus_zu_haus_64x16_vorschau.gif) | Advent | Der Bär wirft der Maus im Haus gegenüber eine Lichterkette hinüber, ein Licht nach dem anderen geht an, und darunter treffen sich die beiden |
| [`baum_zieht_baer`](vorschau/advent/baum_zieht_baer_64x16_vorschau.gif) | Advent | Der müde Bär schläft auf dem Weg nach Hause ein, da hüpft der Christbaum vom Schlitten und zieht nun ihn heim |
| [`baum_mit_zwei_spitzen`](vorschau/weihnachten/baum_mit_zwei_spitzen_64x16_vorschau.gif) | Weihnachten | Stern und Engel schubsen sich gegenseitig von der Baumspitze, da lässt sich der Baum einfach eine zweite Spitze wachsen |
| [`haende_werden_geweih`](vorschau/advent/haende_werden_geweih_64x16_vorschau.gif) | Advent | Zwei braune Handabdrücke auf weißem Papier, dazu malt der Pinsel Kopf, Augen und eine dicke rote Nase, und schon lacht ein Rentier |
| [`frei_gewischt`](vorschau/weihnachten/frei_gewischt_64x16_vorschau.gif) | Weihnachten | Die Maus wischt das zugefrorene Fenster frei, erst schauen zwei Augen herein, dann Nase, Bart und Mütze, und es ist der Weihnachtsmann |
| [`fenster_fuehren_heim`](vorschau/winter/fenster_fuehren_heim_64x16_vorschau.gif) | Winter | Die verlaufene Maus weint im Dunkeln, da geht in einem Haus nach dem anderen das Licht an und führt sie zu ihrer Mama |
| [`zwei_nasen`](vorschau/winter/zwei_nasen_64x16_vorschau.gif) | Winter | Bär und Maus stecken dem Schneemann zugleich eine Möhre ins Gesicht, nun hat er zwei Nasen und schenkt eine dem hungrigen Hasen |
| [`schlange_zaehlt`](vorschau/silvester/schlange_zaehlt_64x16_vorschau.gif) | Silvester | Die lange grüne Schlange ringelt sich zur 3, zur 2 und zur 1, und in ihrer großen runden 0 platzt das Feuerwerk |
| [`augen_ueberall`](vorschau/silvester/augen_ueberall_64x16_vorschau.gif) | Silvester | Im dunklen Zimmer schauen die Maus lauter Augen an, und als das Licht angeht, sind es ihre Freunde, die mit ihr feiern |
| [`sterne_zaehlen_mit`](vorschau/silvester/sterne_zaehlen_mit_64x16_vorschau.gif) | Silvester | Die Sterne fliegen zusammen und zählen am Himmel 3, 2, 1, 0, sausen auseinander und werden zuletzt ein Herz |
| [`zwei_tuerme_laeuten`](vorschau/silvester/zwei_tuerme_laeuten_64x16_vorschau.gif) | Silvester | Zwei Türme läuten sich Noten zu, und um Mitternacht treffen sie sich in der Mitte und werden ein Herz aus Feuerwerk |
| [`zwei_halbe_herzen`](vorschau/weihnachten/zwei_halbe_herzen_64x16_vorschau.gif) | Weihnachten | Maus und Bär haben jeder nur ein halbes Herz, und erst zusammen wird es die Spitze für den Christbaum |
| [`kugel_zuckt_weg`](vorschau/weihnachten/kugel_zuckt_weg_64x16_vorschau.gif) | Weihnachten | Der Kater springt nach der roten Kugel, und der Christbaum zieht sie kichernd immer wieder weg |
| [`drei_tuerchen_weiter`](vorschau/advent/drei_tuerchen_weiter_64x16_vorschau.gif) | Advent | Hinter dem ersten Türchen badet der Bär, hinter dem zweiten lauern Augen, und erst hinter dem dritten steht der Christbaum |
| [`jeder_zieht_woanders`](vorschau/weihnachten/jeder_zieht_woanders_64x16_vorschau.gif) | Weihnachten | Zwei Rentiere ziehen den Schlitten nach links und nach rechts, bis sie merken, warum er sich nicht rührt |
| [`baum_aus_dem_hut`](vorschau/advent/baum_aus_dem_hut_64x16_vorschau.gif) | Advent | Die Maus zaubert aus ihrem Hut eine Kugel, einen Stern und zuletzt einen ganzen Christbaum |
| [`baum_schuettelt_sich`](vorschau/advent/baum_schuettelt_sich_64x16_vorschau.gif) | Advent | Der verschneite Baum schüttelt sich wie ein nasser Hund, und nun sind Maus und Bär weiß |
| [`pakete_auf_fuessen`](vorschau/weihnachten/pakete_auf_fuessen_64x16_vorschau.gif) | Weihnachten | Ein schwankender Paketstapel läuft von allein durch den Schnee, und darunter steckt die winzige Maus |
| [`wolke_lernt_schneien`](vorschau/winter/wolke_lernt_schneien_64x16_vorschau.gif) | Winter | Die traurige Wolke kann nur regnen, bis der Wintersturm sie anbläst und dicke Flocken fallen |
| [`pinguin_wohnt_im_eis`](vorschau/winter/pinguin_wohnt_im_eis_64x16_vorschau.gif) | Winter | Die Maus befreit den Pinguin aus dem Eisblock, doch der wollte dort nur schlafen und holt sich einen neuen |
| [`drei_punkte_im_schnee`](vorschau/winter/drei_punkte_im_schnee_64x16_vorschau.gif) | Winter | Die Maus tippt auf einen von drei schwarzen Punkten im Schnee, und es ist die Nase vom Eisbären |
| [`ohrenschuetzer_fuer_den_mond`](vorschau/silvester/ohrenschuetzer_fuer_den_mond_64x16_vorschau.gif) | Silvester | Dem Mond ist das Feuerwerk zu laut, da holt ihm die Maus dicke rosa Ohrenschützer und wirft sie hinauf |
| [`igel_zaehlt_herunter`](vorschau/silvester/igel_zaehlt_herunter_64x16_vorschau.gif) | Silvester | Der Igel lässt die Luftballons 3, 2 und 1 platzen, und dann ist Mitternacht |
| [`jede_rakete_ein_gesicht`](vorschau/silvester/jede_rakete_ein_gesicht_64x16_vorschau.gif) | Silvester | Eine Rakete wird ein Bärenkopf, eine ein Mausekopf, und das winzige Küken bekommt das größte Gesicht am Himmel |
| [`rakete_bringt_farbe`](vorschau/silvester/rakete_bringt_farbe_64x16_vorschau.gif) | Silvester | Alles ist grau, bis eine rote, eine grüne, eine gelbe und eine blaue Rakete die Farben zurückbringen |
| [`haus_mit_schleife`](vorschau/weihnachten/haus_mit_schleife_64x16_vorschau.gif) | Weihnachten | Der Bär wickelt ein rotes Band um das ganze Häuschen, und die Maus bekommt es geschenkt |
| [`grosse_tuer_kleine_tuer`](vorschau/weihnachten/grosse_tuer_kleine_tuer_64x16_vorschau.gif) | Weihnachten | Aus dem riesigen Türchen kommt ein winziges Küken, aus dem winzigen der große Elefant |
| [`rot_und_blau_tauschen`](vorschau/weihnachten/rot_und_blau_tauschen_64x16_vorschau.gif) | Weihnachten | Zwei Christbäume werfen sich rote und blaue Kugeln zu, und die Maus bekommt die lila |
| [`knopf_wird_stern`](vorschau/weihnachten/knopf_wird_stern_64x16_vorschau.gif) | Weihnachten | Drei Kekse sprengen dem Weihnachtsmann den Gürtel, und die Sternschnalle landet auf dem Christbaum |
| [`fragezeichen_schmeckt`](vorschau/weihnachten/fragezeichen_schmeckt_64x16_vorschau.gif) | Weihnachten | Unter dem Schnee ist das riesige Fragezeichen eine Zuckerstange |
| [`kater_mit_schneebart`](vorschau/weihnachten/kater_mit_schneebart_64x16_vorschau.gif) | Weihnachten | Der Schnee macht dem Kater einen weißen Bart, bis er niest und die Maus weiß ist |
| [`paket_nur_aus_band`](vorschau/weihnachten/paket_nur_aus_band_64x16_vorschau.gif) | Weihnachten | Das Paket ist nur aus Band gewickelt, und mittendrin sitzt ein Hase |
| [`dach_wie_ein_deckel`](vorschau/weihnachten/dach_wie_ein_deckel_64x16_vorschau.gif) | Weihnachten | Das Päckchen passt nicht in den Schornstein, da setzt sich der Weihnachtsmann das ganze Dach auf den Kopf |
| [`haus_ueber_das_paket`](vorschau/weihnachten/haus_ueber_das_paket_64x16_vorschau.gif) | Weihnachten | Das Geschenk ist zu groß für die Tür, da klappt der Bär das Haus darüber |
| [`vergessene_nuss`](vorschau/winter/vergessene_nuss_64x16_vorschau.gif) | Winter | Das Eichhörnchen findet seine Nuss nicht mehr, und im Frühling wächst daraus ein Baum voller Nüsse |
| [`schal_wird_bruecke`](vorschau/winter/schal_wird_bruecke_64x16_vorschau.gif) | Winter | Der Schal hängt schlaff über dem Graben, da friert ihn die Wolke zur Brücke |
| [`zwei_ohren_zwei_hasen`](vorschau/winter/zwei_ohren_zwei_hasen_64x16_vorschau.gif) | Winter | Zwei Ohren weit auseinander sind kein Riesenhase, sondern zwei winzige |
| [`beide_schieben`](vorschau/winter/beide_schieben_64x16_vorschau.gif) | Winter | Bär und Pinguin schieben von zwei Seiten an derselben Schneekugel |
| [`hund_schiebt_schlitten`](vorschau/winter/hund_schiebt_schlitten_64x16_vorschau.gif) | Winter | Das Seil reißt, der Hund rennt einmal herum und schiebt den Schlitten nun von hinten |
| [`zahlen_fliegen_davon`](vorschau/silvester/zahlen_fliegen_davon_64x16_vorschau.gif) | Silvester | Die 3 wird ein Vogel, die 2 ein Schwan, die 1 eine Rakete, und in der 0 knallt es |
| [`faust_geht_auf`](vorschau/silvester/faust_geht_auf_64x16_vorschau.gif) | Silvester | Ein riesiger Handschuh zählt mit den Fingern herunter, und aus der Faust platzt das Feuerwerk |
| [`feuerwerk_wird_palme`](vorschau/silvester/feuerwerk_wird_palme_64x16_vorschau.gif) | Silvester | Aus der Rakete wächst eine Palme, und der Schnee wird zum Strand |
| [`loewe_piepst`](vorschau/silvester/loewe_piepst_64x16_vorschau.gif) | Silvester | Der große Löwe piepst nur, die kleine Maus brüllt ihm die Mähne nach hinten |
| [`himmel_laechelt`](vorschau/silvester/himmel_laechelt_64x16_vorschau.gif) | Silvester | Zwei Sterne und die Mondsichel werden ein Gesicht und lächeln die traurige Maus an |
| [`maus_tanzt_mit_elefant`](vorschau/silvester/maus_tanzt_mit_elefant_64x16_vorschau.gif) | Silvester | Beim Ball bleiben die Kleinste und der Größte übrig und tanzen zusammen |
| [`drei_huete_fuer_eine`](vorschau/silvester/drei_huete_fuer_eine_64x16_vorschau.gif) | Silvester | Bei jedem Knall hüpfen die Hütchen einen Kopf weiter, zuletzt sitzen alle auf der Maus |
| [`raupe_frisst_zahlen`](vorschau/silvester/raupe_frisst_zahlen_64x16_vorschau.gif) | Silvester | Die Raupe frisst 3, 2 und 1, rollt sich zur 0 und wird ein riesiger Schmetterling |
| [`gar_nicht_allein`](vorschau/weihnachten/gar_nicht_allein_64x16_vorschau.gif) | Weihnachten | die Maus glaubt sich im Dunkeln allein, doch mit jeder Kerze am Adventskranz wird einer mehr sichtbar, zuletzt der Christbaum |
| [`was_frisst_das_paket`](vorschau/weihnachten/was_frisst_das_paket_64x16_vorschau.gif) | Weihnachten | das Paket mit den zwei Augen wirft Möhre und Käse wieder heraus, erst der Knochen bleibt drin, denn darin sitzt ein Hund |
| [`koenige_folgen_dem_baum`](vorschau/weihnachten/koenige_folgen_dem_baum_64x16_vorschau.gif) | Weihnachten | die drei Könige laufen dem Stern hinter dem Hügel nach, und der steckt auf dem Christbaum, den der Bär nach Hause trägt |
| [`zwei_baeume_ein_dach`](vorschau/weihnachten/zwei_baeume_ein_dach_64x16_vorschau.gif) | Weihnachten | zwei Christbäume beugen sich zueinander und machen ein Dach über der eingeschneiten Maus, und oben geht ein Stern an |
| [`zwei_muetzen_vertauscht`](vorschau/weihnachten/zwei_muetzen_vertauscht_64x16_vorschau.gif) | Weihnachten | die Maus verschwindet unter einer riesigen Mütze, der Elefant hat einen Punkt auf dem Kopf, bis sie tauschen |
| [`nur_ein_spatz`](vorschau/winter/nur_ein_spatz_64x16_vorschau.gif) | Winter | der verschneite Ast hält alles aus, nur den einen Spatz nicht, und der ganze Schnee rutscht auf den schlafenden Bären |
| [`bank_ist_die_eins`](vorschau/silvester/bank_ist_die_eins_64x16_vorschau.gif) | Silvester | zum Herunterzählen fehlt die 1, dabei sitzt die Maus längst darauf, denn die gelbe Bank ist die umgefallene 1 |
| [`mond_als_zifferblatt`](vorschau/silvester/mond_als_zifferblatt_64x16_vorschau.gif) | Silvester | der Turmuhr fehlt das Zifferblatt, da schiebt sich der Mond dahinter, und die Zeiger springen auf zwölf |
| [`wolke_schluckt_feuerwerk`](vorschau/silvester/wolke_schluckt_feuerwerk_64x16_vorschau.gif) | Silvester | eine Wolke schiebt sich vor das Feuerwerk, die Raketen platzen in ihrem Bauch, und sie schneit lauter bunten Schnee |
| [`pakete_werden_treppe`](vorschau/weihnachten/pakete_werden_treppe_64x16_vorschau.gif) | Weihnachten | Die Maus ist zu klein für die Baumspitze, da schiebt sie drei Pakete zu einer Treppe zusammen und setzt den Stern auf den Christbaum |
| [`baum_packt_aus`](vorschau/weihnachten/baum_packt_aus_64x16_vorschau.gif) | Weihnachten | Alle haben neue Mützen bekommen, nur der Christbaum nicht, da schieben sie ihm ein Paket hin, und darin steckt ein winziges Bäumchen |
| [`himmel_ist_eine_decke`](vorschau/weihnachten/himmel_ist_eine_decke_64x16_vorschau.gif) | Weihnachten | Der Sternenhimmel hebt und senkt sich, denn er ist die Decke vom schlafenden Bären, und die Maus schlüpft mit darunter |
| [`niemand_vor_der_tuer`](vorschau/weihnachten/niemand_vor_der_tuer_64x16_vorschau.gif) | Weihnachten | Das winzige Küken klopft beim Bären, doch er schaut über es hinweg, bis es auf sein Päckchen klettert |
| [`noch_immer_winter`](vorschau/winter/noch_immer_winter_64x16_vorschau.gif) | Winter | Der Bär verschläft Frühling, Sommer und Herbst, und als er aufwacht, schneit es schon wieder |
| [`schneemann_schaut_falsch`](vorschau/silvester/schneemann_schaut_falsch_64x16_vorschau.gif) | Silvester | Rechts platzt das Feuerwerk, und der Schneemann schaut nach links, bis ihm die Maus die Möhrennase herumschiebt |
| [`ohren_zaehlen_herunter`](vorschau/silvester/ohren_zaehlen_herunter_64x16_vorschau.gif) | Silvester | Hinter dem Hügel zählen drei Hasenohren die letzten Sekunden herunter, dann platzt das Feuerwerk, und zwei Hasen springen hervor |
| [`kleinste_rakete`](vorschau/silvester/kleinste_rakete_64x16_vorschau.gif) | Silvester | Die riesige Rakete macht nur ein Pünktchen, doch die winzigste füllt den ganzen Himmel |
| [`zwei_kerzen_gleich_gross`](vorschau/weihnachten/zwei_kerzen_gleich_gross_64x16_vorschau.gif) | Weihnachten | Die große Kerze lacht die kleine aus, doch als sie angezündet wird, brennt sie herunter, bis beide gleich groß sind, und nun rückt die kleine zu ihr und sie leuchten zusammen |
| [`muetze_am_geweih`](vorschau/weihnachten/muetze_am_geweih_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann sucht überall seine Mütze, dabei hängt sie hinter ihm am Geweih, und als er sich traurig hinsetzt, senkt das Rentier den Kopf, und sie rutscht ihm genau auf die Glatze |
| [`igel_als_christbaum`](vorschau/weihnachten/igel_als_christbaum_64x16_vorschau.gif) | Weihnachten | Hase, Küken und Maus werfen ihre Kugeln an einen stachligen Hügel und setzen einen Stern darauf, da macht der Baum die Augen auf und läuft davon, denn es ist der Igel, und alle hüpfen hinterher |
| [`berg_fuer_die_maus`](vorschau/winter/berg_fuer_die_maus_64x16_vorschau.gif) | Winter | Der Schlitten der Maus rührt sich auf der flachen Wiese nicht, da wächst unter ihr ein Berg in die Höhe, sie saust hinunter, und oben schaut der Maulwurf heraus, der ihn gemacht hat |
| [`wolke_nur_fuer_die_maus`](vorschau/winter/wolke_nur_fuer_die_maus_64x16_vorschau.gif) | Winter | Eine kleine Schneewolke läuft der Maus nach und schneit nur auf sie, da bringt sie sie zum traurigen Bären auf die grüne Wiese, alles wird weiß, und er zieht sie auf dem Schlitten davon |
| [`sturm_in_der_wanne`](vorschau/winter/sturm_in_der_wanne_64x16_vorschau.gif) | Winter | Das Segelboot der Maus tanzt auf hohen Wellen, da geht der Blick zurück: Das Meer ist eine Badewanne, und die Wellen macht der große Bär, der darin planscht |
| [`elefant_im_schneeklotz`](vorschau/winter/elefant_im_schneeklotz_64x16_vorschau.gif) | Winter | Die Maus rennt mit der Schaufel um einen riesigen Schneeklotz, Stück für Stück fliegt weg, und heraus kommt ein Elefant aus Schnee, über den der echte staunt |
| [`null_verpasst_den_zug`](vorschau/silvester/null_verpasst_den_zug_64x16_vorschau.gif) | Silvester | Der Zug bringt die 3, die 2 und die 1, doch der letzte Wagen ist leer, da rollt die Null hinterher, hüpft auf ihren Platz, und das Feuerwerk platzt |
| [`pinguine_springen_herunter`](vorschau/silvester/pinguine_springen_herunter_64x16_vorschau.gif) | Silvester | Mit jedem Pinguin, der ins Wasser springt, zählt die Zahl am Himmel herunter, nur der letzte traut sich nicht, da hüpfen und rufen die anderen, und mit seinem Platsch platzt das Feuerwerk |
| [`maus_troestet_den_hund`](vorschau/silvester/maus_troestet_den_hund_64x16_vorschau.gif) | Silvester | Bei jedem Knall zittert der große Hund, da klettert die winzige Maus auf seinen Kopf, klappt ihm die Ohren herunter und hält sie fest, und nun schauen sie zusammen das Feuerwerk an |
| [`kueken_im_knallbonbon`](vorschau/silvester/kueken_im_knallbonbon_64x16_vorschau.gif) | Silvester | Bär und Maus ziehen vergeblich an einem riesigen Knallbonbon, erst mit dem Hasen zusammen macht es peng, es regnet Konfetti, und mittendrin steht ein winziges Küken mit einer goldenen Krone |
| [`roter_punkt_im_nebel`](vorschau/weihnachten/roter_punkt_im_nebel_64x16_vorschau.gif) | Weihnachten | Die Maus hat sich im Nebel verlaufen und folgt einem roten Punkt, und als der Nebel fortzieht, ist es die Nase vom Rentier, das sie heimgebracht hat |
| [`wer_wohnt_im_kalender`](vorschau/weihnachten/wer_wohnt_im_kalender_64x16_vorschau.gif) | Weihnachten | Aus den Türchen vom großen Kalender kommen ein Rüssel, ein Auge und ein Schwänzchen, bis er ganz aufschwingt und der Elefant dahintersteht |
| [`kugel_wird_kloeppel`](vorschau/weihnachten/kugel_wird_kloeppel_64x16_vorschau.gif) | Weihnachten | Der goldenen Glocke fehlt der Klöppel, da hängt die Maus die rote Kugel vom Christbaum hinein, und sie läutet |
| [`schlitten_angebunden`](vorschau/weihnachten/schlitten_angebunden_64x16_vorschau.gif) | Weihnachten | Das Rentier zieht vergeblich, denn der Schlitten ist am Baum festgebunden, bis die Maus das Seil durchknabbert |
| [`hut_mit_weihnachtsmann`](vorschau/weihnachten/hut_mit_weihnachtsmann_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann klettert auf dem weißen Dach in den Schornstein, doch der ist der Hut vom riesigen Schneemann |
| [`bart_rutscht_herunter`](vorschau/weihnachten/bart_rutscht_herunter_64x16_vorschau.gif) | Weihnachten | Dem Weihnachtsmann mit den braunen Ohren rutscht der Bart herunter, und es ist der Bär, da setzt die Maus sich den Bart auf, und beide lachen |
| [`teig_schaut_zurueck`](vorschau/weihnachten/teig_schaut_zurueck_64x16_vorschau.gif) | Weihnachten | Die Maus sticht zwei Plätzchen und einen Mond aus, da haben die Löcher Augen und Mund, und der Teig lacht sie an |
| [`stern_ist_zu_schwer`](vorschau/weihnachten/stern_ist_zu_schwer_64x16_vorschau.gif) | Weihnachten | Der riesige Stern drückt das Bäumchen platt und der mittlere auch, erst mit dem winzigen steht es kerzengerade und strahlt |
| [`gezeichnete_katze`](vorschau/winter/gezeichnete_katze_64x16_vorschau.gif) | Winter | Die Maus zieht mit den Schlittschuhen eine lange Linie ins Eis, und auf einmal ist es eine Katze, die die Augen aufmacht |
| [`eule_schaut_hinterher`](vorschau/winter/eule_schaut_hinterher_64x16_vorschau.gif) | Winter | Die riesige Eule schaut der Maus nach, hin und her und immer schneller, bis ihre Augen Kreise drehen |
| [`eisbaer_als_floss`](vorschau/winter/eisbaer_als_floss_64x16_vorschau.gif) | Winter | Die Eisscholle schmilzt, da legt sich der Eisbär auf den Rücken, und Pinguin und Maus fahren auf seinem Bauch weiter |
| [`schwanz_als_schirm`](vorschau/winter/schwanz_als_schirm_64x16_vorschau.gif) | Winter | Die Maus wird ganz eingeschneit, da hält das Eichhörnchen seinen buschigen Schwanz als Schirm über sie beide |
| [`schnee_bis_zum_hals`](vorschau/winter/schnee_bis_zum_hals_64x16_vorschau.gif) | Winter | Die winzige Maus steigt mit dem Schnee immer höher, bis sie der Giraffe in die Augen schauen kann |
| [`null_ist_ein_ei`](vorschau/silvester/null_ist_ein_ei_64x16_vorschau.gif) | Silvester | 3, 2, 1, und die Null ist ein Ei, aus dem um Mitternacht das Küken mit dem Hütchen schlüpft |
| [`null_ist_eine_blase`](vorschau/silvester/null_ist_eine_blase_64x16_vorschau.gif) | Silvester | Der Fisch bläst Blasen mit 3, 2 und 1, und die leere ist die Null, die oben zum Feuerwerk zerplatzt |
| [`null_bekommt_ein_gesicht`](vorschau/silvester/null_bekommt_ein_gesicht_64x16_vorschau.gif) | Silvester | Die Maus malt 3, 2, 1 und 0 in die Luft und gibt der Null ein Gesicht, da wird sie zum lachenden Mond |
| [`schafe_zaehlen_rueckwaerts`](vorschau/silvester/schafe_zaehlen_rueckwaerts_64x16_vorschau.gif) | Silvester | Drei Schafe springen mit 3, 2 und 1 über den Zaun, und mit jedem gehen dem schlafenden Bären die Augen weiter auf |
| [`baer_ist_zu_nah`](vorschau/silvester/baer_ist_zu_nah_64x16_vorschau.gif) | Silvester | Der Bär drückt auf den Selbstauslöser und rennt los, doch auf dem Silvesterfoto ist nur sein riesiges Gesicht zu sehen |
| [`sterne_statt_blaetter`](vorschau/winter/sterne_statt_blaetter_64x16_vorschau.gif) | Winter | Der Baum blüht, wird grün und rot und steht im Winter kahl da, bis sich die Sterne vom Himmel auf seine Zweige setzen |
| [`schornstein_schenkt_zurueck`](vorschau/weihnachten/schornstein_schenkt_zurueck_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann wirft zwei Päckchen in den Schornstein, da fliegt ein großes blaues zurück, mit einem Schal für ihn |
| [`durch_die_null_hindurch`](vorschau/silvester/durch_die_null_hindurch_64x16_vorschau.gif) | Silvester | Nach 3, 2 und 1 wird die Null zu einem Tor, die Maus hüpft hindurch und ist mitten im Fest bei ihren Freunden |
| [`tasten_haben_augen`](vorschau/winter/tasten_haben_augen_64x16_vorschau.gif) | Winter | Die Maus spielt auf einem großen Klavier, da geht der Deckel hoch, und die Tasten sind lauter singende Pinguine |
| [`schornstein_pustet_zahlen`](vorschau/silvester/schornstein_pustet_zahlen_64x16_vorschau.gif) | Silvester | Das kleine Haus pustet aus seinem Schornstein 3, 2, 1 und einen runden Ring als Null, und darin platzt das Feuerwerk |
| [`mond_wird_weihnachtsmann`](vorschau/weihnachten/mond_wird_weihnachtsmann_64x16_vorschau.gif) | Weihnachten | Der Wind trägt die Mütze der Maus auf den Mond, eine Wolke wird sein Bart, und schon ist er der Weihnachtsmann |
| [`eine_geht_nicht_aus`](vorschau/silvester/eine_geht_nicht_aus_64x16_vorschau.gif) | Silvester | Alle Raketen verglühen, nur die letzte goldene nicht, sie sinkt zum Schnee hinunter und wird die erste Sonne im neuen Jahr |
| [`baum_huepft_seil`](vorschau/weihnachten/baum_huepft_seil_64x16_vorschau.gif) | Weihnachten | Das kahle Bäumchen hüpft über das bunte Band von Bär und Hase, bleibt hängen und wird so zum schönsten Christbaum |
| [`schnecke_rutscht_nicht`](vorschau/winter/schnecke_rutscht_nicht_64x16_vorschau.gif) | Winter | Der Hase rennt den Eisberg hinauf und rutscht jedes Mal herunter, die Schnecke klebt fest und ist zuerst bei der Fahne |
| [`maulwurf_macht_den_berg`](vorschau/winter/maulwurf_macht_den_berg_64x16_vorschau.gif) | Winter | Der Schlitten der Maus bleibt auf der flachen Wiese stehen, da schiebt der Maulwurf unter ihr einen Berg in die Höhe |
| [`bild_haengt_verkehrt`](vorschau/weihnachten/bild_haengt_verkehrt_64x16_vorschau.gif) | Weihnachten | Der grimmige bärtige Mann im runden Bild macht der Maus Angst, bis der Bär es umdreht, und nun lacht er, denn es hing falsch herum |
| [`drei_loecher_ein_bild`](vorschau/weihnachten/drei_loecher_ein_bild_64x16_vorschau.gif) | Weihnachten | Die Maus steckt drei bunte Klötze in ihre Löcher, und aus Kreis, Dreieck und Stern wird eine Winternacht mit Mond und Christbaum |
| [`keksmann_geht_ins_bett`](vorschau/weihnachten/keksmann_geht_ins_bett_64x16_vorschau.gif) | Weihnachten | Der Keksmann steigt aus dem Teig und tanzt mit der Maus, dann legt er sich wieder in sein Loch, denn es ist sein Bett, und sie deckt ihn zu |
| [`spuren_werden_sterne`](vorschau/weihnachten/spuren_werden_sterne_64x16_vorschau.gif) | Weihnachten | Jeder Schritt der Maus lässt einen goldenen Stern im Schnee zurück, und zum Schluss steigen alle hinauf an den leeren Himmel |
| [`haus_knabbert_zurueck`](vorschau/weihnachten/haus_knabbert_zurueck_64x16_vorschau.gif) | Weihnachten | Die Maus knabbert heimlich am Dach vom Lebkuchenhaus, da wacht es auf und beißt ihr dafür den halben Keks weg |
| [`dorf_steht_auf_der_torte`](vorschau/weihnachten/dorf_steht_auf_der_torte_64x16_vorschau.gif) | Weihnachten | Die Maus spaziert durch ein verschneites Dorf, da ist der Boden zu Ende, denn es steht auf einer Torte, und der Schnee ist der Puderzucker vom Bären |
| [`pinguin_leiht_sich_fluegel`](vorschau/weihnachten/pinguin_leiht_sich_fluegel_64x16_vorschau.gif) | Weihnachten | Der kleine Pinguin kommt nicht vom Boden weg, da schenkt ihm der Engel seine großen weißen Flügel, und er saust über den Himmel |
| [`giraffe_bekommt_keksflecken`](vorschau/winter/giraffe_bekommt_keksflecken_64x16_vorschau.gif) | Winter | Der Wind bläst der Giraffe alle Flecken davon, da wirft ihr die Maus runde Kekse aufs Fell, und die bleiben als neue Flecken kleben |
| [`zaun_hat_zaehne`](vorschau/winter/zaun_hat_zaehne_64x16_vorschau.gif) | Winter | Der alte Zaun im Schnee ist das Gebiss von einem riesigen Krokodil, und die Maus putzt ihm die Zähne blitzblank |
| [`sonne_im_eisblock`](vorschau/winter/sonne_im_eisblock_64x16_vorschau.gif) | Winter | Maus und Bär hauchen gegen einen Eisblock, bis die eingefrorene Sonne herausspringt, und aus der Nacht wird ein Frühlingstag |
| [`wolke_hat_schnupfen`](vorschau/winter/wolke_hat_schnupfen_64x16_vorschau.gif) | Winter | Die verschnupfte Wolke niest die Maus zweimal ganz mit Schnee zu, da bekommt sie von ihr einen roten Schal und lächelt wieder |
| [`schimmel_im_schlafanzug`](vorschau/winter/schimmel_im_schlafanzug_64x16_vorschau.gif) | Winter | Das weiße Pferd holt etwas Gestreiftes von der Leine und zieht es an, und schon ist es ein Zebra, denn die Streifen sind sein Schlafanzug |
| [`vier_pinguine_drehen_sich_um`](vorschau/silvester/vier_pinguine_drehen_sich_um_64x16_vorschau.gif) | Silvester | Drei Pinguine drehen sich um und zeigen 3, 2 und 1 auf dem Bauch, nur der letzte schläft im Stehen, bis die Maus ihn kitzelt |
| [`funken_wachsen_zu_blumen`](vorschau/silvester/funken_wachsen_zu_blumen_64x16_vorschau.gif) | Silvester | Wo die Funken der Raketen in den Schnee fallen, wachsen bunte Blumen, und der Bär kommt aus der Höhle, denn er glaubt, es sei Frühling |
| [`eins_versteckt_sich`](vorschau/silvester/eins_versteckt_sich_64x16_vorschau.gif) | Silvester | Zwischen der 2 und der 0 fehlt die 1, denn sie steckt hinter dem dünnen Laternenpfahl, bis die Maus sie findet und das Feuerwerk platzt |
| [`schneemann_zaehlt_seine_kugeln`](vorschau/silvester/schneemann_zaehlt_seine_kugeln_64x16_vorschau.gif) | Silvester | Der Schneemann zählt mit seinen drei Kugeln herunter, eine nach der anderen rollt davon, und aus dem Hut kommt das Feuerwerk |
| [`bart_und_bommel_schlafen`](vorschau/weihnachten/bart_und_bommel_schlafen_64x16_vorschau.gif) | Weihnachten | Der weiße Bommel ist eine Maus und der Bart ist ein Schaf, und beide laufen dem Weihnachtsmann davon, bis er mit nacktem Kinn friert und sie sich wieder ankuscheln |
| [`weihnachtsmann_eingeschneit`](vorschau/weihnachten/weihnachtsmann_eingeschneit_64x16_vorschau.gif) | Weihnachten | Die Maus steckt einem Schneemann eine Möhre ins Gesicht, da schüttelt er sich, und unter dem Schnee kommt der eingeschlafene Weihnachtsmann hervor |
| [`spitze_schaut_heraus`](vorschau/weihnachten/spitze_schaut_heraus_64x16_vorschau.gif) | Weihnachten | Der riesige Christbaum passt nicht ins kleine Haus, da schaut seine Spitze oben zum Schornstein heraus, und die Maus setzt den goldenen Stern darauf |
| [`baum_gibt_die_haelfte_ab`](vorschau/weihnachten/baum_gibt_die_haelfte_ab_64x16_vorschau.gif) | Weihnachten | Der große Christbaum wirft dem kahlen kleinen eine Kugel nach der anderen hinüber und zuletzt seinen Stern, und vom Himmel fällt ihm ein neuer zu |
| [`schleife_ist_eine_schlange`](vorschau/weihnachten/schleife_ist_eine_schlange_64x16_vorschau.gif) | Weihnachten | Die Maus zieht an der grünen Schleife, da macht die zwei Augen auf und kriecht als lange Schlange davon, und im Paket ist ein riesiger Käse |
| [`maus_beschenkt_den_weihnachtsmann`](vorschau/weihnachten/maus_beschenkt_den_weihnachtsmann_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann schläft nach der langen Nacht, da bringt ihm die Maus mit roter Mütze und weißem Bart selbst ein Päckchen ans Bett |
| [`schaf_zaehlt_weihnachtsmaenner`](vorschau/weihnachten/schaf_zaehlt_weihnachtsmaenner_64x16_vorschau.gif) | Weihnachten | Das Schaf kann nicht einschlafen und zählt Weihnachtsmänner, die über den Zaun springen, bis der letzte oben sitzen bleibt und mit ihm schnarcht |
| [`pflug_macht_schneemaenner`](vorschau/winter/pflug_macht_schneemaenner_64x16_vorschau.gif) | Winter | Der orange Schneepflug schluckt vorne den tiefen Schnee, und hinten plumpst ein fertiger Schneemann nach dem anderen heraus, bis alle zusammen winken |
| [`elefant_saugt_den_schnee`](vorschau/winter/elefant_saugt_den_schnee_64x16_vorschau.gif) | Winter | Der Elefant saugt der Maus den Schnee vom Weg und wird dicker und dicker, bis es ihn kitzelt und er ihr alles wieder auf den Kopf pustet |
| [`baer_rollt_im_schlaf`](vorschau/winter/baer_rollt_im_schlaf_64x16_vorschau.gif) | Winter | Der schlafende Bär kullert den Hang hinunter und wird zur großen Schneekugel, bis sie an der Tanne zerplatzt und er einfach weiterschläft |
| [`baum_bekommt_handschuhe`](vorschau/winter/baum_bekommt_handschuhe_64x16_vorschau.gif) | Winter | Der kahle Baum zittert im Schnee, da bringt ihm die Maus vier bunte Handschuhe für seine Äste, und er winkt mit allen zugleich |
| [`streifen_zaehlen_herunter`](vorschau/silvester/streifen_zaehlen_herunter_64x16_vorschau.gif) | Silvester | Die Streifen des Zebras rutschen zu einer 3, einer 2 und einer 1 zusammen, und um Mitternacht leuchten sie in allen Farben |
| [`vier_zahlen_vier_tiere`](vorschau/silvester/vier_zahlen_vier_tiere_64x16_vorschau.gif) | Silvester | Die 3 ist eine Schlange, die 2 ein Flamingo, die 1 eine Giraffe und die 0 ein eingerollter Kater, und zusammen tanzen sie ins neue Jahr |
| [`wuerfel_zaehlt_herunter`](vorschau/silvester/wuerfel_zaehlt_herunter_64x16_vorschau.gif) | Silvester | Die Maus schubst den großen Würfel, und er zeigt drei Punkte, dann zwei, dann einen, und bei null macht er die Augen auf und lacht |
| [`geweih_haengt_voller_socken`](vorschau/weihnachten/geweih_haengt_voller_socken_64x16_vorschau.gif) | Weihnachten | Die Mäuse hängen Socken ans Geweih vom schlafenden Rentier, und der Weihnachtsmann füllt sie |
| [`zweige_sind_ein_geweih`](vorschau/weihnachten/zweige_sind_ein_geweih_64x16_vorschau.gif) | Weihnachten | Die Maus schmückt zwei kahle Sträucher, doch sie sind das Geweih von einem Rentier unter dem Schnee |
| [`eine_muetze_fuer_drei`](vorschau/weihnachten/eine_muetze_fuer_drei_64x16_vorschau.gif) | Weihnachten | Der Zipfel vom Bären ist so lang, dass Hase und Maus auch noch darunter passen |
| [`drei_muetzen_hinter_der_mauer`](vorschau/weihnachten/drei_muetzen_hinter_der_mauer_64x16_vorschau.gif) | Weihnachten | Hinter der Mauer wandern drei Zipfelmützen vorbei, doch heraus kommt ein einziger langer Dackel |
| [`kleiner_stern_sucht_platz`](vorschau/weihnachten/kleiner_stern_sucht_platz_64x16_vorschau.gif) | Weihnachten | Der kleine Stern findet erst auf dem winzigsten Bäumchen Platz, und da wächst es vor Freude |
| [`spatzen_wohnen_im_bart`](vorschau/weihnachten/spatzen_wohnen_im_bart_64x16_vorschau.gif) | Weihnachten | Vier frierende Vögel ziehen in den dicken Bart vom Weihnachtsmann ein |
| [`nase_ist_das_nachtlicht`](vorschau/weihnachten/nase_ist_das_nachtlicht_64x16_vorschau.gif) | Weihnachten | Die Maus fürchtet sich im Dunkeln, da leuchtet ihr das Rentier vor dem Fenster mit der Nase |
| [`muetze_voller_sterne`](vorschau/weihnachten/muetze_voller_sterne_64x16_vorschau.gif) | Weihnachten | Die Maus fängt fallende Sterne mit der Mütze auf und wirft sie auf den dunklen Christbaum |
| [`bild_hat_kruemel_am_mund`](vorschau/weihnachten/bild_hat_kruemel_am_mund_64x16_vorschau.gif) | Weihnachten | Ein Keks nach dem anderen verschwindet, denn der Kater auf dem Bild beugt sich aus dem Rahmen |
| [`bank_hat_vier_beine`](vorschau/winter/bank_hat_vier_beine_64x16_vorschau.gif) | Winter | Maus, Küken und Hase setzen sich auf eine verschneite Bank, die ein sehr langer Dackel ist |
| [`hut_fuer_die_blume`](vorschau/winter/hut_fuer_die_blume_64x16_vorschau.gif) | Winter | Der Schneemann schützt eine frierende Blume mit seinem Hut, und sie wächst mit ihm in die Höhe |
| [`schneemann_schmilzt_nicht`](vorschau/winter/schneemann_schmilzt_nicht_64x16_vorschau.gif) | Winter | In der Sonne schmilzt der Schneemann nicht, denn er besteht aus drei Schafen |
| [`ball_und_mond_vertauscht`](vorschau/winter/ball_und_mond_vertauscht_64x16_vorschau.gif) | Winter | Der Seehund wirft den Ball zu hoch, da landet der Mond auf seiner Nase und der Ball am Himmel |
| [`schneemann_laeuft_davon`](vorschau/winter/schneemann_laeuft_davon_64x16_vorschau.gif) | Winter | Der Schneemann steht jedes Mal woanders, denn der Stein unter ihm ist eine Schildkröte |
| [`feuerwerk_zum_anbeissen`](vorschau/silvester/feuerwerk_zum_anbeissen_64x16_vorschau.gif) | Silvester | Am Himmel leuchten eine Möhre für den Hasen, ein Fisch für den Kater und ein riesiger Käse für die Maus |
| [`ballons_werden_feuerwerk`](vorschau/silvester/ballons_werden_feuerwerk_64x16_vorschau.gif) | Silvester | Die Maus lässt drei Luftballons los, und sie werden Blume, Stern und Herz |
| [`null_fliegt_von_der_schanze`](vorschau/silvester/null_fliegt_von_der_schanze_64x16_vorschau.gif) | Silvester | 3, 2 und 1 rodeln über die Schanze, und die Null fliegt so hoch, dass sie zum Feuerwerk wird |
| [`pinguin_faehrt_zahlen`](vorschau/silvester/pinguin_faehrt_zahlen_64x16_vorschau.gif) | Silvester | Der Pinguin fährt auf Schlittschuhen 3, 2, 1 und 0 ins Eis, und die Null lacht |
| [`spatz_frisst_konfetti`](vorschau/silvester/spatz_frisst_konfetti_64x16_vorschau.gif) | Silvester | Der graue Spatz pickt bunten Streusel und wird dabei bunt wie ein Papagei, und die kleinen Spatzen machen es ihm nach |
| [`ente_eis`](vorschau/winter/ente_eis_64x16_vorschau.gif) | Winter | eine Ente landet auf dem zugefrorenen Teich, dreht sich im Kreis, saust ins Schilf und rutscht dann gleich noch einmal auf dem Bauch |
| [`heimlich_fuettern`](vorschau/weihnachten/heimlich_fuettern_64x16_vorschau.gif) | Weihnachten | Oma sagt nein, doch Opa lässt dem bettelnden Hund heimlich eine Keule fallen, und kaum schläft er, macht sie genau dasselbe |
| [`wunschballons`](vorschau/silvester/wunschballons_64x16_vorschau.gif) | Silvester | zwei Kinder lassen Ballons mit aufgemalter Schneeflocke und Schneemann steigen, die Wolke versteht den Wunsch, und es schneit |
| [`pferd_waelzt`](vorschau/winter/pferd_waelzt_64x16_vorschau.gif) | Winter | das Pferd wälzt sich im Schnee, bis es ein Schimmel ist, und schüttelt sich, bis die Maus unter dem Schnee verschwindet |
| [`wm_fussbad`](vorschau/weihnachten/wm_fussbad_64x16_vorschau.gif) | Weihnachten | der Weihnachtsmann taucht seine kalten Füße in den dampfenden Zuber und nickt ein, und die Maus badet mit Schwimmring einfach mit |
| [`pinguin_silvester`](vorschau/silvester/pinguin_silvester_64x16_vorschau.gif) | Silvester | vier Pinguine zählen am Eisloch herunter, und um Mitternacht springen bunte Fische als Feuerwerk an den Himmel |
| [`schwein_schnee`](vorschau/winter/schwein_schnee_64x16_vorschau.gif) | Winter | der Schneefall deckt die Schlammpfütze zu, also suhlt sich das Schwein im Schnee, bis es weiß ist wie ein Schaf |
| [`pferdedecke`](vorschau/winter/pferdedecke_64x16_vorschau.gif) | Winter | das frierende Pferd schüttelt seinen Schnee auf den Stallburschen und legt ihm dafür die eigene Decke um |
| [`engel_backen`](vorschau/advent/engel_backen_64x16_vorschau.gif) | Advent | zwei Engel backen auf der Wolke, das verschüttete Mehl kommt unten als Schnee an, und ein Sternplätzchen segelt hinterher |
| [`deckenbaum`](vorschau/weihnachten/deckenbaum_64x16_vorschau.gif) | Weihnachten | der Christbaum ist zu hoch, die Spitze schnellt herum, und der Stern landet auf dem Kopf des Katers |
| [`reh_skispur`](vorschau/winter/reh_skispur_64x16_vorschau.gif) | Winter | das Reh rutscht in der glatten Loipe auf den Bauch und bekommt vom Kind eigene kleine Skier |
| [`gaemse_schanze`](vorschau/winter/gaemse_schanze_64x16_vorschau.gif) | Winter | das Kind springt mit Skiern bis zum Fähnchen, doch die Gämse springt ohne Skier viel weiter und bekommt die Medaille |
| [`ski_ausreisser`](vorschau/winter/ski_ausreisser_64x16_vorschau.gif) | Winter | der gelbe Ski reißt aus, das Mädchen fährt auf einem Bein hinterher, bis er unten im Schneehaufen steckt und beide wieder zusammen sind |
| [`gegenwind`](vorschau/winter/gegenwind_64x16_vorschau.gif) | Winter | die Wolke bläst dem Kind entgegen, bis sie merkt, wie traurig es ist, und es von hinten bis nach Hause pustet |
| [`drachenschlitten`](vorschau/winter/drachenschlitten_64x16_vorschau.gif) | Winter | der Papierdrachen zieht das Kind auf dem Schlitten davon, bis er wie ein Stern oben in der Tanne hängen bleibt |
| [`falsche_seite`](vorschau/silvester/falsche_seite_64x16_vorschau.gif) | Silvester | das Kind wartet mit dem Rücken zum Feuerwerk, bis der Hund es an der Jacke packt und umdreht |
| [`pinguin_eislauf`](vorschau/winter/pinguin_eislauf_64x16_vorschau.gif) | Winter | der wackelige Pinguin bekommt von der Robbe einen Schubs, dreht eine rasende Pirouette und bekommt die Zehn |
| [`spiegelfeuerwerk`](vorschau/silvester/spiegelfeuerwerk_64x16_vorschau.gif) | Silvester | der Fuchs springt nach den Spiegelbildern der Raketen im Eis, bis er endlich nach oben schaut |
| [`bumerangpaket`](vorschau/weihnachten/bumerangpaket_64x16_vorschau.gif) | Weihnachten | das Geschenk des Wichtels kommt immer wieder zurück, bis das Papier abreißt und ein Bumerang zum Vorschein kommt |
| [`krakenschleife`](vorschau/advent/krakenschleife_64x16_vorschau.gif) | Advent | der Krake packt mit allen Armen zugleich Geschenke ein, bis die eigenen Arme zu einer großen Schleife verknotet sind |
| [`schwanzbesen`](vorschau/winter/schwanzbesen_64x16_vorschau.gif) | Winter | der Fuchs fegt mit dem Schwanz seine Spuren weg, und der Hund folgt einfach dem blanken Weg |
| [`sternfresser`](vorschau/silvester/sternfresser_64x16_vorschau.gif) | Silvester | der hungrige Mond verschluckt alle Sterne und bekommt einen Schluckauf aus buntem Feuerwerk |
| [`strickuhr`](vorschau/silvester/strickuhr_64x16_vorschau.gif) | Silvester | die Standuhr strickt mit ihren Zeigern einen langen Schal, der Maus und Kater bis Mitternacht zudeckt |
| [`kaesefaden`](vorschau/weihnachten/kaesefaden_64x16_vorschau.gif) | Weihnachten | der Käsefaden reißt nicht ab und wird zur Girlande am Christbaum, bis der Kater sie abschleckt |
| [`hantelballon`](vorschau/silvester/hantelballon_64x16_vorschau.gif) | Silvester | ein Vögelchen pickt in die riesige Hantel des Bären, sie platzt, und die Maus schwebt mit der anderen Kugel davon |
| [`weltsprung`](vorschau/winter/weltsprung_64x16_vorschau.gif) | Winter | die Gans springt von der Schanze einmal um die ganze Erde und kommt mit Sonnenbrille und Blumenkette wieder an |
| [`lichtfleck`](vorschau/silvester/lichtfleck_64x16_vorschau.gif) | Silvester | die Maus kehrt den Lichtfleck auf der Bühne zusammen, steckt ihn unter den Hut und holt ein Feuerwerk daraus hervor |
| [`schokosanta`](vorschau/weihnachten/schokosanta_64x16_vorschau.gif) | Weihnachten | der Weihnachtsmann aus Schokolade schmilzt am Ofen, die Maus schiebt ihn ans offene Fenster, und er erstarrt mitten im Tanz |
| [`buntstiftraketen`](vorschau/silvester/buntstiftraketen_64x16_vorschau.gif) | Silvester | fünf Buntstifte malen als Raketen einen Regenbogen, und der kleine gelbe Stummel malt die Sonne dazu |
| [`wunschzettelrutsche`](vorschau/advent/wunschzettelrutsche_64x16_vorschau.gif) | Advent | der längste Wunschzettel rollt den Hang hinunter bis zum Weihnachtsmann, und die Maus rutscht darauf bis in seinen Sack |
| [`nadelfeuerwerk`](vorschau/silvester/nadelfeuerwerk_64x16_vorschau.gif) | Silvester | die Maus stickt drei Blumen auf ein dunkles Tuch, zupft am Faden, und sie sprühen als Feuerwerk auf |
| [`eckiger_schneemann`](vorschau/winter/eckiger_schneemann_64x16_vorschau.gif) | Winter | zwei runde Schneemänner lachen den eckigen aus, bis der Wind sie davonkullert und nur er sie aufhalten kann |
| [`weihnachtsmann_kamin`](vorschau/advent/weihnachtsmann_kamin_64x16_vorschau.gif) | Advent | der dicke Bauch steckt im Schornstein fest, das Rentier schiebt, und mit einem Ruck ist der Weihnachtsmann unten und voller Ruß |
| [`weihnachtsmann_schlaf`](vorschau/weihnachten/weihnachtsmann_schlaf_64x16_vorschau.gif) | Weihnachten | der Weihnachtsmann schnarcht große Blasen, die Katze patscht eine weg, und ihm rutscht die Mütze ins Gesicht |
| [`geschenk_bellt`](vorschau/weihnachten/geschenk_bellt_64x16_vorschau.gif) | Weihnachten | das Geschenk hüpft und bellt, heraus springen zwei junge Huskys und zerren am selben Knochen |
| [`amaryllis`](vorschau/advent/amaryllis_64x16_vorschau.gif) | Advent | Die Maus schläft auf der Amarylliszwiebel, der Kater holt mit der Pfote aus, da schießt der Stängel mit ihr in die Höhe, und oben wacht sie in der roten Blüte auf |
| [`wuerstchen`](vorschau/weihnachten/wuerstchen_64x16_vorschau.gif) | Weihnachten | Zwei Würstchen fliehen vor der Gabel vom Teller und stellen sich hinter den Dackel, sie wedeln und hecheln wie er, und die Gabel zieht ratlos wieder ab |
| [`plaetzchen_verbrannt`](vorschau/advent/plaetzchen_verbrannt_64x16_vorschau.gif) | Advent | Maus und Wecker schlafen vor dem Backofen ein, die Plätzchen werden kohlschwarz, beim zweiten Blech bleibt der Wecker wach und klingelt genau richtig |
| [`keks_tunken`](vorschau/advent/keks_tunken_64x16_vorschau.gif) | Advent | Der Maus bricht der Keks im Kakao ab, der Kater fischt die versunkene Hälfte mit dem langen Löffel heraus, und jeder bekommt eine |
| [`karton_spiel`](vorschau/weihnachten/karton_spiel_64x16_vorschau.gif) | Weihnachten | Das Kind packt einen Roboter aus und klettert lieber in den leeren Karton, der wird zur Rakete, und der Roboter darf mitfliegen |
| [`futterdieb`](vorschau/winter/futterdieb_64x16_vorschau.gif) | Winter | Das Eichhörnchen stopft sich alle Körner aus dem Futterhaus in die Backen, plumpst in den Schnee, und die Körner fliegen wieder heraus, da essen Meisen und Eichhörnchen zusammen |
| [`zylinder_nest`](vorschau/winter/zylinder_nest_64x16_vorschau.gif) | Winter | Ein kleiner Vogel trägt Halm um Halm unter den Zylinder des Schneemanns, und als der zum Gruß den Hut lüftet, sitzt auf seinem Kopf ein Nest mit drei Küken |
| [`pfuetze_gefroren`](vorschau/winter/pfuetze_gefroren_64x16_vorschau.gif) | Winter | Das Kind springt in die Pfütze und spritzt den Kater nass, über Nacht friert sie zu, und am Morgen steht er mit dem Schirm bereit, doch das Kind schlittert auf dem Hosenboden übers Eis |
| [`tiger_schnee`](vorschau/winter/tiger_schnee_64x16_vorschau.gif) | Winter | Ein Tiger aus dem Dschungel sieht zum ersten Mal Schnee, der Hase zittert schon vor Angst, doch der Tiger springt nur mitten in den Schneehaufen und wälzt sich darin wie ein Kätzchen |
| [`orgelbauer`](vorschau/heimat/orgelbauer_64x16_vorschau.gif) | Heimat | Beim Probespiel springt die kleinste Orgelpfeife aus der Halterung und fliegt davon, da setzt sich der Hund in die Lücke und heult genau den fehlenden höchsten Ton |
| [`hund_tanne`](vorschau/weihnachten/hund_tanne_64x16_vorschau.gif) | Weihnachten | Der Hund schnuppert am Christbaum und muss niesen, da hüpft eine Kugel herunter wie ein Ball, und weil das so schön war, niest er gleich noch einmal mit Absicht, bis alle Kugeln unten sind |
| [`fahrrad_schnee`](vorschau/winter/fahrrad_schnee_64x16_vorschau.gif) | Winter | Das Kind schlingert mit dem Fahrrad durch den Schnee und plumpst in den Schneehaufen, da wirbeln die beiden Ski, die darin steckten, durch die Luft und landen genau unter den Rädern, und nun gleitet es schnurgerade davon |
| [`eisbaer_kissen`](vorschau/winter/eisbaer_kissen_64x16_vorschau.gif) | Winter | Das Bärchen schläft auf dem Rücken der Eisbärin ein, da weckt es der Pinguin mit seiner Trompete, bis es weint, erschrocken legt er sie weg und kuschelt sich dazu, und der Schnee deckt alle drei zu |
| [`schneemann_tanzt`](vorschau/silvester/schneemann_tanzt_64x16_vorschau.gif) | Silvester | Der schlafende Schneemann wird vom Feuerwerk geweckt und tanzt mit dem Kind Hand in Hand, dann schläft er wieder, als wäre nichts gewesen, doch der Hut sitzt schief, und hinter dem Rücken des Kindes zwinkert er |
| [`katerauto`](vorschau/weihnachten/katerauto_64x16_vorschau.gif) | Weihnachten | Der Kater springt auf das ferngesteuerte Auto und fährt Runde um Runde um den Christbaum, bis es in die Geschenke kracht und er in den leeren Karton plumpst, aus dem er strahlend herausschaut |
| [`staffelfisch`](vorschau/winter/staffelfisch_64x16_vorschau.gif) | Winter | Drei Pinguine laufen Staffel mit einem dicken Fisch, doch jeder beißt unterwegs davon ab, bis der dritte nur noch die Gräte durchs Ziel trägt, und dort wartet als Preis ein Fisch, der größer ist als alle drei |
| [`nussbauch`](vorschau/winter/nussbauch_64x16_vorschau.gif) | Winter | Das Eichhörnchen wirft dem Schneemann alle Eicheln in den Mund, bis sein Bauch kugelrund ist, und als ihn die Frühlingssonne wegschmilzt, liegt unter seinem Hut der ganze Vorrat |
| [`knopfflug`](vorschau/weihnachten/knopfflug_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann nascht Keks um Keks, bis der goldene Knopf von seinem Mantel springt, im hohen Bogen gegen die Glocke saust und mitten im Gesicht des Schneemanns landet, dem gerade noch die Nase gefehlt hat |
| [`kaktusfreund`](vorschau/winter/kaktusfreund_64x16_vorschau.gif) | Winter | Der kleine Kaktus möchte so gern umarmt werden, doch Kater und Bär stechen sich an ihm, bis der Igel kommt, der das kennt, und dem Kaktus vor Glück eine rosa Blüte aus dem Kopf springt |
| [`schneckenumzug`](vorschau/winter/schneckenumzug_64x16_vorschau.gif) | Winter | Die Schnecke zieht um, und die Maus holt aus ihrem winzigen alten Haus Lampe, Bett, Standuhr und zuletzt sogar ein ganzes Klavier und schiebt alles in das neue rote Schneckenhaus, bis sie müde in das leere alte kriecht und einschläft |
| [`guter_vorsatz`](vorschau/silvester/guter_vorsatz_64x16_vorschau.gif) | Silvester | Der Kater nimmt sich vor, keinen Keks mehr zu naschen, und sitzt mit Heiligenschein brav da, doch sein eigener Schwanz steckt ihm heimlich einen nach dem anderen ins Maul, bis die Maus lacht |
| [`kurzer_tag`](vorschau/winter/kurzer_tag_64x16_vorschau.gif) | Winter | Am kürzesten Tag will die verschlafene Sonne mit der Schlafmütze nicht aufstehen, obwohl der Hahn kräht, erst der Kakao der Maus macht sie munter, und sie strahlt |
| [`himmelskegel`](vorschau/silvester/himmelskegel_64x16_vorschau.gif) | Silvester | Der Bär kegelt, und die Kegel sausen in den Himmel und werden zu bunten Blumen, der letzte bleibt stehen, bis die Maus ihre winzige Kugel dagegenrollt, und wird der allergrößte |
| [`sack_ohne_boden`](vorschau/weihnachten/sack_ohne_boden_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann sucht ganz unten im Sack, verschwindet kopfüber darin und schaut drüben aus der Ringelsocke wieder heraus, mit dem Päckchen für die Maus |
| [`riesenschneemaus`](vorschau/winter/riesenschneemaus_64x16_vorschau.gif) | Winter | Der Kater jagt die Maus, die baut aus dem Schneehaufen eine riesige Schneemaus, vor der er davonläuft und der er einen Käse bringt, und oben zwischen den Ohren sitzt die kleine und lacht |
| [`baum_streckt_sich`](vorschau/weihnachten/baum_streckt_sich_64x16_vorschau.gif) | Weihnachten | Der kleine Christbaum hat als einziger keinen Stern, er streckt sich an Eule und Wolke vorbei bis in den Himmel, schnappt sich einen und schnellt zurück wie ein Gummiband |
| [`wackelturm`](vorschau/winter/wackelturm_64x16_vorschau.gif) | Winter | Maus und Bär ziehen Klotz um Klotz aus dem Wackelturm, er hält bis zuletzt, da hüpft der Bär vor Freude so hoch, dass er vom Plumps zusammenfällt |
| [`nur_ein_zweig`](vorschau/weihnachten/nur_ein_zweig_64x16_vorschau.gif) | Weihnachten | Hase und Kater holen die großen Christbäume, für den Bären bleibt nur ein winziges Bäumchen, doch für die Maus ist es riesig, sie hängt eine Kugel daran, und nun strahlt auch er |
| [`fuchsschwanz_decke`](vorschau/winter/fuchsschwanz_decke_64x16_vorschau.gif) | Winter | Maus und Hase kuscheln sich unter den Schwanz des schlafenden Fuchses, doch der Igel pikst, da wirft ihm der Fuchs seine Mütze über die Stacheln, und alle passen darunter |
| [`kopf_rollt_ins_tal`](vorschau/winter/kopf_rollt_ins_tal_64x16_vorschau.gif) | Winter | Der Schneemann niest so gewaltig, dass sein Kopf den Hang hinunterrollt und dabei riesengroß wird, da rutscht der kleine Bauch mit dem Hut hinterher, und der Riesenkopf hopst wieder obendrauf |
| [`kueken_zieht_mit`](vorschau/silvester/kueken_zieht_mit_64x16_vorschau.gif) | Silvester | Bär, Hase und Maus ziehen vergeblich am Seil der großen Glocke, erst als das winzige Küken mitzieht, schwingt sie und läutet, und das Feuerwerk platzt |
| [`immer_einer_zu_viel`](vorschau/winter/immer_einer_zu_viel_64x16_vorschau.gif) | Winter | Auf dem Schlitten ist nur Platz für drei, und immer plumpst einer herunter, sobald der Vierte aufspringt, bis die Maus dem Bären auf den Kopf hüpft und alle vier davonsausen |
| [`sonne_rodelt_ins_tal`](vorschau/winter/sonne_rodelt_ins_tal_64x16_vorschau.gif) | Winter | Die Wintersonne rodelt jubelnd ins Tal, und hinter ihr wird der Himmel golden und rot, unten geht sie unter, und der Mond setzt sich auf den leeren Schlitten und rodelt weiter |

## Protokoll der Matrix

Ermittelt aus einem Bluetooth-Mitschnitt der iPhone-App (PacketLogger) und dem
surplife-curtain-Protokoll; umgesetzt in `pi/matrix_spieler.py` und `pi/matrix_upload.py`.

**Verbindung**: GATT-Dienst `ffff`, schreiben auf `ff01`, Meldungen auf `ff02`.
Paket: `[01][seq][80 00][Länge-1 BE16][Länge BE16][0a][Befehl]`; Antworten beginnen mit `05`.
Handschlag: `0c`, Uhrzeit `10 14 …` mit Prüfsumme, Statusabfrage `ea 81 8a 8b 59` (die Antwort
enthält u. a. die LED-Zahl 1024), Anzeige an `71 23` (aus: `71 24`).

**Farben**: 16 Bit je Pixel – Farbton 7 Bit, Sättigung 4 Bit, Helligkeit 5 Bit (big-endian).
Rot = `01FF`, Weiß = `001F`.

**Animation hochladen**:

| Befehl | Inhalt |
|---|---|
| `ea 01` + 38 Bytes | Kopf, Bildanzahl an Byte 21–22 (BE) |
| `ea 02` + je Bild 6 Bytes | Tabelle: Position (u32 BE) und Länge (u16 BE) jedes komprimierten Bildes |
| `ea 03 NNNN` + Daten | ein Bild (ab 1 gezählt): 1024 Pixel × 2 Bytes **spaltenweise** (x·16 + y), a2pl-komprimiert |
| `ea 04 00` | Ende |
| `e2 09 01 TEMPO HELL 00` | Tempo (App: 75) und Helligkeit (0–100) |

Die Matrix quittiert jeden Schritt (`15 ea 01 00`, `15 ea 02 00`, `15 ea 03 00 NN`,
`15 ea 04 00`). Befehle über 509 Bytes werden gestückelt (Paketkopf `41`, Stücknummer mit Bit 15
beim letzten). Die Bilddauer aus dem GIF wird nicht übertragen – die Matrix spielt im festen Takt.
Auf jede Quittung zu warten ist langsam (~16,5 s für 75 KB); mit zwei Bildern gleichzeitig unterwegs
(Pipelining) dauerte es 9,7 s, mit dreien 9,1 s. Kopf, Tabelle, Bild 1 (dort löscht die Matrix ihren Speicher, ~0,65 s)
und Ende bleiben einzeln; bei einer falschen Quittung wird ohne Pipelining wiederholt.

**Live-Zeichnen** geht auch (`e2 0b HSV` füllt alles, `e2 0c 90 HSV Maske` setzt Pixel einer
Farbe), schafft aber nur 3–7 Befehle pro Sekunde – für Animationen zu langsam.

## Grenzen und Stolperfallen

Gemessen an einer Matrix (Firmware unbekannt):

- **Speicher 80 KB**: Die Matrix speichert je Animation höchstens 80 KB (81 920 Bytes)
  komprimierte Daten. Was darüber liegt, geht verloren – am Ende jeder Runde fehlt dann zuerst
  der linke Bildteil (die Daten liegen spaltenweise von links). Gemessen: 78 444 Bytes fehlerfrei,
  84 788 Bytes kurz am Rundenende kaputt, ab 94 000 Bytes deutlich. Bei 254 KB war die Animation
  zerstört und die Matrix per Bluetooth nicht mehr erreichbar, bis über die App eine andere
  geladen wurde. Deshalb lädt der Wächter nichts über 78 000 Bytes hoch.
- **Höchstens 255 Bilder** je Animation; ab 256 bricht die Matrix beim Hochladen ab.
- **Nur eine Verbindung**: Ist die App (oder ein anderes Gerät) verbunden, ist die Matrix für den
  Pi unsichtbar – auch nach einem Stromneustart verbindet sich das Telefon oft sofort wieder. Unter
  iOS kann man der App in den Datenschutz-Einstellungen den Bluetooth-Zugriff entziehen.
- **Dauer**: grob 0,06 s je Bild plus 0,2–0,3 s je KB, plus ~6 s Verbinden; während des Uploads
  steht die alte Animation.
- **BlueZ** hält nach abgebrochenen Programmen manchmal Verbindungen offen; der Wächter trennt sie
  beim Start (`bluetoothctl disconnect <adresse>`).
- **Flash**: Jeder Upload schreibt den Speicher der Matrix neu. Bei ~17 Wechseln am Tag in einer
  Saison sind das einige hundert Schreibvorgänge – für übliches Flash unbedenklich; der verbaute
  Baustein ist aber nicht bekannt.

## Fehlersuche

| Problem | Abhilfe |
|---|---|
| Matrix wird nicht gefunden | App geschlossen? Bluetooth am Telefon aus? Matrix hat Strom? `bluetoothctl disconnect <adresse>` |
| Einzelne LEDs an, Matrix nicht erreichbar | kaputte (zu große) Animation: über die App eine Standard-Animation laden, dann `sudo rm /var/lib/matrix-waechter/stand && sudo systemctl restart matrix-waechter` |
| Teil des Bildes fällt am Rundenende aus | Animation zu groß: `animationen/groesse.py` prüfen, verkleinern |
| Upload bricht ab | Signal prüfen (besser als −90 dBm), WLAN auf 5 GHz, Pi näher bzw. Antennenkante zur Matrix |
| Wächter lädt nicht neu | `sudo rm /var/lib/matrix-waechter/stand && sudo systemctl restart matrix-waechter` |
| Zeiten stimmen nicht | Ort und Zeitzone prüfen, `matrix_zeitplan.py plan 7` |
| Log | `journalctl -u matrix-waechter -f`, `journalctl -u matrix-zeitplan` (nur wenn geschaltet wurde), nur Warnungen `journalctl -p warning` |

## Programme im Überblick

| Datei | Aufgabe |
|---|---|
| `pi/matrix_upload.py` | GIF hochladen (`matrix_upload.py [--tempo 75] [--hell 100] GIF`), Vorrat anlegen (`--vorrat GIF …`) |
| `pi/matrix_waechter.py` | Dienst: suchen, bei Änderung hochladen, Phasen und Wechsel, Helligkeit, Bluetooth-Schaltung ohne Steckdose, Neustart über Steckdose |
| `pi/matrix_zeitplan.py` | Zeitplan und Sonnenzeiten; schaltet die Steckdose (Timer jede Minute); `plan N` zeigt die Zeiten |
| `pi/plan_erzeugen.py` | erzeugt den Wechselplan |
| `pi/matrix_regie.py`, `pi/matrix_blindtest.py` | KI (freiwillig): Tagesprogramm nach Wetter, Blindtest – siehe [`pi/KI.md`](pi/KI.md) |
| `pi/matrix_anzeige.py` | Anzeige per Bluetooth an/aus |
| `pi/matrix_demo.py` | Demo: viele Animationen nacheinander |
| `pi/matrix_spieler.py` | Verbindung, Handschlag, Live-Zeichnen (zum Testen) |
| `pi/a2pl.py` | Kompression (aus lambdafu/surplife, MIT) |
| `pi/installieren.sh` | Einrichtung auf dem Pi |
| `pi/*.service`, `pi/*.timer` | systemd: Wächter, Zeitplan, Adventskalender |
| `pi/matrix-waechter.default` | Vorlage für `/etc/default/matrix-waechter` |
| `animationen/` | Animationen als Python-Module; `erzeugen.py` schreibt die GIFs, `groesse.py` misst |
| `gifs/` | fertige GIFs (64×16) zum Hochladen, nach Themen: `advent/`, `weihnachten/`, `winter/`, `silvester/`, `heimat/`, `szenen/`, `sonstiges/` (auf dem Pi flach in `/opt/matrix/gifs`) |
| `vorschau/` | 8-fach vergrößerte Vorschau-GIFs, dieselben Themenordner |
| `werkzeug/` | Helfer für neue Animationen: `eintragen.py` (Liste, Geschichte, Plan), `pruefbogen.py`, `einspielen.sh` (auf den Pi; private Werte in `lokal/matrix.env`, nicht versioniert) |
| `ideen/` | Ideenliste (`IDEEN.md`), Vorgaben für eine neue Animation (`AUFTRAG.md`), Arbeitsweise (`UEBERGABE.md`) |

## Tests

Ohne Bluetooth, u. a. gegen die Bytes aus dem App-Mitschnitt:

```bash
python3 -m unittest pi/test_matrix.py
```

## Lizenz

MIT, siehe [`LICENSE`](LICENSE). `pi/a2pl.py` stammt aus
[lambdafu/surplife](https://github.com/lambdafu/surplife) (ebenfalls MIT, vollständiger Lizenztext in [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md)).
Alle Animationen sind in diesem Projekt als Code gezeichnet, ohne fremde Bilder oder Schriftdateien.
