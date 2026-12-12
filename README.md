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

![Beispiel](vorschau/kamin_64x16_vorschau.gif)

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
  Silvester), Wechsel alle 15 Minuten; ein Planer verteilt sie nur auf Zeiten, in denen die Matrix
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

- ein Platz je Viertelstunde, Phasen mit eigenem Beginn:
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

Danach in `/etc/default/matrix-waechter` die Zeilen `MATRIX_GIF_WECHSEL`, `MATRIX_GIFS…`,
`MATRIX_ZEITPLAN_EXTRA` und `MATRIX_ENDE` durch die neuen ersetzen und den Wächter neu starten.
Listen, feste Plätze und Takt stehen am Anfang von `plan_erzeugen.py` (`ALLGEMEIN`,
`ADVENT_EXTRA`, `WEIHNACHTEN`, `SILVESTER`, `fest()`, `SCHRITT`).

## Animationen

Alle 64×16, je 255 Bilder, komprimiert höchstens 76 KB; 8-fach vergrößerte Vorschau in
`vorschau/` (ein Klick auf den Namen zeigt sie). Kurzübersicht aller GIFs: [`gifs/README.md`](gifs/README.md).

| Animation | Gruppe | Inhalt | KB |
|---|---|---|---|
| [`kamin`](vorschau/kamin_64x16_vorschau.gif) | Winter | Kaminfeuer, Strümpfe, Fenster mit Schnee, Tannenbaum | 71.7 |
| [`schlittenflug`](vorschau/schlittenflug_64x16_vorschau.gif) | Winter | Weihnachtsmann mit Rentieren über dem Dorf, Geschenke fallen in die Kamine | 73.5 |
| [`polarlicht`](vorschau/polarlicht_64x16_vorschau.gif) | Winter | Nordlicht über Bergen und Hütte | 72.6 |
| [`lebkuchen`](vorschau/lebkuchen_64x16_vorschau.gif) | Winter | Lebkuchenhaus, Eiszapfen, Lebkuchenmann, Zuckerstangen | 74.0 |
| [`zug`](vorschau/zug_64x16_vorschau.gif) | Winter | Weihnachtszug mit Dampflok, Baum, Geschenken und Schneemann, „TUUT“ | 73.7 |
| [`glocken`](vorschau/glocken_64x16_vorschau.gif) | Winter | schwingende Glocken, Noten, „KLING“ und „KLANG“ im Takt | 74.2 |
| [`pinguine`](vorschau/pinguine_64x16_vorschau.gif) | Winter | Pinguine mit Mützen, Bauchrutscher, Schneeball | 73.5 |
| [`rentier`](vorschau/rentier_64x16_vorschau.gif) | Winter | Rentier mit leuchtender Nase | 73.7 |
| [`schneeflocken`](vorschau/schneeflocken_64x16_vorschau.gif) | Winter | wachsende, drehende Eiskristalle | 73.6 |
| [`eislaufen`](vorschau/eislaufen_64x16_vorschau.gif) | Winter | Eisläufer auf dem See, Laternen, Lichterkette | 73.5 |
| [`weihnachtsmarkt`](vorschau/weihnachtsmarkt_64x16_vorschau.gif) | Winter | Buden, Karussell, Glühweinkessel, Leute | 73.1 |
| [`lichterhaus`](vorschau/lichterhaus_64x16_vorschau.gif) | Winter | Haus wird Licht für Licht geschmückt, Leucht-Rentier | 72.5 |
| [`baum_schmuecken`](vorschau/baum_schmuecken_64x16_vorschau.gif) | Winter | Lichterkette, Kugeln, Lametta, Stern, Geschenke | 73.3 |
| [`schneeballschlacht`](vorschau/schneeballschlacht_64x16_vorschau.gif) | Winter | Schneeballschlacht, Schneeengel | 67.4 |
| [`rodeln`](vorschau/rodeln_64x16_vorschau.gif) | Winter | Kinder rodeln und stapfen wieder hinauf | 73.1 |
| [`futterhaus`](vorschau/futterhaus_64x16_vorschau.gif) | Winter | Meise, Rotkehlchen, Gimpel, Kohlmeise am Vogelhaus | 73.2 |
| [`winterwald`](vorschau/winterwald_64x16_vorschau.gif) | Winter | Reh und Fuchs im Winterwald | 72.9 |
| [`bratapfel`](vorschau/bratapfel_64x16_vorschau.gif) | Winter | Bratapfel im Ofen, Kakao mit Sahne und Marshmallows | 73.2 |
| [`stadt_schnee`](vorschau/stadt_schnee_64x16_vorschau.gif) | Winter | Stadt wird weiß, Fenster gehen an, Kirche, Baum | 73.5 |
| [`skifahrer`](vorschau/skifahrer_64x16_vorschau.gif) | Winter | Skifahrer im Slalom, Sessellift fährt hinauf | 70.1 |
| [`schneepflug`](vorschau/schneepflug_64x16_vorschau.gif) | Winter | Schneepflug räumt nachts die Straße | 73.4 |
| [`schneekugel`](vorschau/schneekugel_64x16_vorschau.gif) | Winter | Schneekugel wird geschüttelt | 72.7 |
| [`hundeschlitten`](vorschau/hundeschlitten_64x16_vorschau.gif) | Winter | Huskygespann zieht den Schlitten durch den Schnee | 73.6 |
| [`eisbaer`](vorschau/eisbaer_64x16_vorschau.gif) | Winter | Eisbärin mit Jungem auf der Eisscholle | 65.4 |
| [`iglu`](vorschau/iglu_64x16_vorschau.gif) | Winter | Iglu wird gebaut, drinnen geht das Licht an | 54.9 |
| [`eule`](vorschau/eule_64x16_vorschau.gif) | Winter | Schneeeule gleitet durch die Winternacht | 73.7 |
| [`schneemann_bauen`](vorschau/schneemann_bauen_64x16_vorschau.gif) | Winter | Kinder bauen einen Schneemann | 73.1 |
| [`kuckucksuhr`](vorschau/kuckucksuhr_64x16_vorschau.gif) | Winter | Schwarzwälder Kuckucksuhr | 70.8 |
| [`schwibbogen`](vorschau/schwibbogen_64x16_vorschau.gif) | Winter | Schwibbogen im Fenster, die Lichter gehen an | 72.5 |
| [`nussknacker`](vorschau/nussknacker_64x16_vorschau.gif) | Winter | Nussknacker knackt Nüsse | 71.7 |
| [`schwarzwald`](vorschau/schwarzwald_64x16_vorschau.gif) | Winter | Winter im Schwarzwald (mit Schriftzug) | 73.5 |
| [`katze_baum`](vorschau/katze_baum_64x16_vorschau.gif) | Winter | Katze spielt mit dem Christbaum | 71.1 |
| [`pyramide`](vorschau/pyramide_64x16_vorschau.gif) | Winter | Weihnachtspyramide dreht sich im Kerzenschein | 71.5 |
| [`raeuchermann`](vorschau/raeuchermann_64x16_vorschau.gif) | Winter | Räuchermännchen pafft Rauchkringel | 73.8 |
| [`gluecksschwein`](vorschau/gluecksschwein_64x16_vorschau.gif) | Silvester | Glücksschwein tanzt im Konfetti | 70.6 |
| [`rakete`](vorschau/rakete_64x16_vorschau.gif) | Silvester | Raketen starten aus der Flasche | 53.9 |
| [`kirchturm`](vorschau/kirchturm_64x16_vorschau.gif) | Silvester | Kirchturmuhr schlägt Mitternacht | 72.3 |
| [`wunderkerzen`](vorschau/wunderkerzen_64x16_vorschau.gif) | Silvester | Wunderkerzen zeichnen in die Nacht | 57.4 |
| [`weihnachtsmann_kamin`](vorschau/weihnachtsmann_kamin_64x16_vorschau.gif) | Winter | Weihnachtsmann steckt im Schornstein fest | 70.2 |
| [`kirschtorte`](vorschau/kirschtorte_64x16_vorschau.gif) | Winter | Schwarzwälder Kirschtorte | 54.4 |
| [`hermelin`](vorschau/hermelin_64x16_vorschau.gif) | Winter | Das Hermelin und der Fuchs | 58.0 |
| [`muehle`](vorschau/muehle_64x16_vorschau.gif) | Winter | Schwarzwaldmühle im Winter | 73.9 |
| [`holzfaeller`](vorschau/holzfaeller_64x16_vorschau.gif) | Winter | Holzfäller und Flößer im Schwarzwald | 73.9 |
| [`pistenraupe`](vorschau/pistenraupe_64x16_vorschau.gif) | Winter | Pistenraupe präpariert nachts den Hang | 69.7 |
| [`wasserfall`](vorschau/wasserfall_64x16_vorschau.gif) | Winter | Wasserfall im Winter | 73.6 |
| [`eishockey`](vorschau/eishockey_64x16_vorschau.gif) | Winter | Eishockey auf dem Dorfteich | 72.7 |
| [`kerze`](vorschau/kerze_64x16_vorschau.gif) | Winter | Kerzenlicht | 71.5 |
| [`bescherung`](vorschau/bescherung_64x16_vorschau.gif) | Weihnachten | Bescherung | 71.9 |
| [`festessen`](vorschau/festessen_64x16_vorschau.gif) | Weihnachten | Weihnachtliches Festessen | 71.7 |
| [`christmette`](vorschau/christmette_64x16_vorschau.gif) | Weihnachten | Zur Christmette | 72.6 |
| [`wachsgiessen`](vorschau/wachsgiessen_64x16_vorschau.gif) | Silvester | Wachsgießen an Silvester | 53.9 |
| [`spaziergang`](vorschau/spaziergang_64x16_vorschau.gif) | Silvester | Winterspaziergang zwischen den Jahren | 72.8 |
| [`raclette`](vorschau/raclette_64x16_vorschau.gif) | Silvester | Raclette-Abend | 73.3 |
| [`weihnachtsmann_rentier`](vorschau/weihnachtsmann_rentier_64x16_vorschau.gif) | Winter | Weihnachtsmann und Rentier: die geklaute Mütze | 55.3 |
| [`auspacken`](vorschau/auspacken_64x16_vorschau.gif) | Geschenke | Geschenk auspacken: Teddy, Spielzeugzug, Stern | 47.7 |
| [`werkstatt`](vorschau/werkstatt_64x16_vorschau.gif) | Geschenke | Wichtel am Fließband, Stempel | 71.5 |
| [`geschenkeberg`](vorschau/geschenkeberg_64x16_vorschau.gif) | Geschenke | Pakete stapeln sich unter dem Baum | 70.1 |
| [`wunschzettel`](vorschau/wunschzettel_64x16_vorschau.gif) | Geschenke | Briefe fliegen zum Nordpol-Briefkasten | 70.5 |
| [`plaetzchen`](vorschau/plaetzchen_64x16_vorschau.gif) | Geschenke | Plätzchen ausrollen, ausstechen, backen, verzieren | 68.9 |
| [`advent1`](vorschau/advent1_64x16_vorschau.gif) | Advent | Adventskranz 1. Advent: Kerzen fallen ein, eine wird angezündet | 63.2 |
| [`advent2`](vorschau/advent2_64x16_vorschau.gif) | Advent | Adventskranz 2. Advent (zwei Kerzen) | 67.7 |
| [`advent3`](vorschau/advent3_64x16_vorschau.gif) | Advent | Adventskranz 3. Advent (drei Kerzen) | 69.3 |
| [`advent4`](vorschau/advent4_64x16_vorschau.gif) | Advent | Adventskranz 4. Advent (vier Kerzen) | 65.9 |
| [`adventskalender`](vorschau/adventskalender_64x16_vorschau.gif) | Advent | Türchen mit Tagen bis Heiligabend, Motiv, Laufschrift – täglich neu | 65.5 |
| [`nikolaus`](vorschau/nikolaus_64x16_vorschau.gif) | Advent | Nikolaus winkt und füllt die Stiefel (6.12.) | 73.1 |
| [`krippe`](vorschau/krippe_64x16_vorschau.gif) | Weihnachten | Stern von Bethlehem, Stall, drei Könige | 73.4 |
| [`hirten`](vorschau/hirten_64x16_vorschau.gif) | Weihnachten | Hirten, Engel im Licht, Stern | 72.1 |
| [`stille_nacht`](vorschau/stille_nacht_64x16_vorschau.gif) | Weihnachten | Kind in der Krippe, Kerzen, „STILLE“ / „NACHT“ | 71.8 |
| [`weihnacht_bunt`](vorschau/weihnacht_bunt_64x16_vorschau.gif) | Weihnachten | Tannen, „FROHE WEIHNACHTEN“, Geschenke, Lichterkette (ab 25.12.) | 66.1 |
| [`hohoho`](vorschau/hohoho_64x16_vorschau.gif) | Weihnachten | HO HO HO, Zuckerstangen-Rahmen, „FROHE WEIHNACHTEN“ (ab 25.12.) | 69.7 |
| [`schneemann`](vorschau/schneemann_64x16_vorschau.gif) | Weihnachten | Schneemann wird gebaut, Rotkehlchen, „FROHES FEST“ (ab 25.12.) | 72.8 |
| [`feuerwerk`](vorschau/feuerwerk_64x16_vorschau.gif) | Silvester | Feuerwerk über der Stadt, Jahreszahl aus Funken | 69.5 |
| [`countdown`](vorschau/countdown_64x16_vorschau.gif) | Silvester | 10 … 0, „PROSIT NEUJAHR“ | 44.0 |
| [`sekt`](vorschau/sekt_64x16_vorschau.gif) | Silvester | Korken knallt, Gläser stoßen an, „PROST“ | 44.0 |
| [`gluecksbringer`](vorschau/gluecksbringer_64x16_vorschau.gif) | Silvester | Kleeblatt, Hufeisen, Glücksschwein, Schornsteinfeger, „VIEL GLÜCK“ | 71.9 |
| [`jahreswechsel`](vorschau/jahreswechsel_64x16_vorschau.gif) | Silvester | alte Jahreszahl rollt auf die neue | 68.2 |
| [`neujahr_2027`](vorschau/neujahr_2027_64x16_vorschau.gif) | Silvester | „ALLES GUTE“ / „FÜR“ / Jahreszahl mit Feuerwerk (31.12. um 0 Uhr) | 68.2 |
| [`christkind`](vorschau/christkind_64x16_vorschau.gif) | Advent | Das Christkind kommt | 72.0 |
| [`feuerzangenbowle`](vorschau/feuerzangenbowle_64x16_vorschau.gif) | Silvester | Feuerzangenbowle | 52.4 |
| [`glasblaeser`](vorschau/glasblaeser_64x16_vorschau.gif) | Winter | Schwarzwälder Glasbläser | 69.5 |
| [`neujahrsbrezel`](vorschau/neujahrsbrezel_64x16_vorschau.gif) | Silvester | Neujahrsbrezel | 56.3 |
| [`barbarazweig`](vorschau/barbarazweig_64x16_vorschau.gif) | Advent | Barbarazweig blüht auf | 72.7 |
| [`orgel`](vorschau/orgel_64x16_vorschau.gif) | Weihnachten | Kirchenorgel an Weihnachten | 71.4 |
| [`krippenspiel`](vorschau/krippenspiel_64x16_vorschau.gif) | Weihnachten | Krippenspiel der Kinder | 73.1 |
| [`schornsteinfeger`](vorschau/schornsteinfeger_64x16_vorschau.gif) | Silvester | Schornsteinfeger bringt Glück | 67.5 |
| [`eichhoernchen`](vorschau/eichhoernchen_64x16_vorschau.gif) | Winter | Eichhörnchen sucht seine Nüsse | 49.7 |
| [`rentier_flugschule`](vorschau/rentier_flugschule_64x16_vorschau.gif) | Winter | Rentier-Flugschule | 70.5 |
| [`wichtel_teig`](vorschau/wichtel_teig_64x16_vorschau.gif) | Advent | Wichtel im Plätzchenteig | 70.5 |
| [`schneesturm`](vorschau/schneesturm_64x16_vorschau.gif) | Winter | Schwarzwaldhaus im Schneesturm | 72.9 |
| [`christbaumkauf`](vorschau/christbaumkauf_64x16_vorschau.gif) | Advent | Christbaumkauf | 72.9 |
| [`gluehwein`](vorschau/gluehwein_64x16_vorschau.gif) | Advent | Glühweinstand | 72.8 |
| [`maronen`](vorschau/maronen_64x16_vorschau.gif) | Winter | Heiße Maronen | 73.1 |
| [`postbote`](vorschau/postbote_64x16_vorschau.gif) | Advent | Der Postbote bringt Weihnachtspost | 72.4 |
| [`strohsterne`](vorschau/strohsterne_64x16_vorschau.gif) | Advent | Strohsterne basteln | 51.7 |
| [`igel`](vorschau/igel_64x16_vorschau.gif) | Winter | Igel im Winterschlaf | 73.1 |
| [`rotkehlchen`](vorschau/rotkehlchen_64x16_vorschau.gif) | Winter | Rotkehlchen im Schnee | 63.3 |
| [`schneehase`](vorschau/schneehase_64x16_vorschau.gif) | Winter | Schneehasen im Mondschein | 72.0 |
| [`eisstock`](vorschau/eisstock_64x16_vorschau.gif) | Winter | Eisstockschießen | 67.9 |
| [`schneeschuh`](vorschau/schneeschuh_64x16_vorschau.gif) | Winter | Schneeschuhwanderung zum Gipfel | 68.0 |
| [`tischfeuerwerk`](vorschau/tischfeuerwerk_64x16_vorschau.gif) | Silvester | Tischfeuerwerk | 72.8 |
| [`silvesterparty`](vorschau/silvesterparty_64x16_vorschau.gif) | Silvester | Silvesterparty hinter dem Fenster | 73.4 |
| [`windlichter`](vorschau/windlichter_64x16_vorschau.gif) | Advent | Der Weg der Windlichter | 73.8 |
| [`sternschnuppen`](vorschau/sternschnuppen_64x16_vorschau.gif) | Winter | Sternschnuppen über dem Winterwald | 69.4 |
| [`nachtwaechter`](vorschau/nachtwaechter_64x16_vorschau.gif) | Winter | Der Nachtwächter macht seine Runde | 73.4 |
| [`eiszapfen`](vorschau/eiszapfen_64x16_vorschau.gif) | Winter | Eiszapfen in der Morgensonne | 71.4 |
| [`schneeschippen`](vorschau/schneeschippen_64x16_vorschau.gif) | Winter | Opa schippt Schnee und rutscht selbst | 66.0 |
| [`pferdeschlitten`](vorschau/pferdeschlitten_64x16_vorschau.gif) | Winter | Pferdeschlitten fährt durchs verschneite Dorf | 75.3 |
| [`turmblasen`](vorschau/turmblasen_64x16_vorschau.gif) | Winter | Turmblasen über dem Weihnachtsmarkt | 75.5 |
| [`christstollen`](vorschau/christstollen_64x16_vorschau.gif) | Advent | Christstollen mit Butter und Puderzucker | 67.7 |
| [`riesenrad`](vorschau/riesenrad_64x16_vorschau.gif) | Advent | Riesenrad auf dem Weihnachtsmarkt | 75.5 |
| [`keksdieb`](vorschau/keksdieb_64x16_vorschau.gif) | Advent | Der Hund stibitzt ein Plätzchen | 72.5 |
| [`rentierfutter`](vorschau/rentierfutter_64x16_vorschau.gif) | Winter | Wichtel füttern die Rentiere | 72.8 |
| [`schlitten_beladen`](vorschau/schlitten_beladen_64x16_vorschau.gif) | Advent | Wichtel beladen den Schlitten | 70.6 |
| [`skispringen`](vorschau/skispringen_64x16_vorschau.gif) | Winter | Skispringen im Schwarzwald | 74.4 |
| [`schneeburg`](vorschau/schneeburg_64x16_vorschau.gif) | Winter | Kinder bauen und verteidigen eine Schneeburg | 75.2 |
| [`langlauf`](vorschau/langlauf_64x16_vorschau.gif) | Winter | Langläufer in der Loipe, einer überholt | 74.8 |
| [`futterkrippe`](vorschau/futterkrippe_64x16_vorschau.gif) | Winter | Rehe an der Futterkrippe | 73.2 |
| [`fuchs_mausen`](vorschau/fuchs_mausen_64x16_vorschau.gif) | Winter | Fuchs beim Mäusesprung | 69.5 |
| [`schwarzwaldbahn`](vorschau/schwarzwaldbahn_64x16_vorschau.gif) | Winter | Schwarzwaldbahn: Dampfzug auf dem Viadukt | 75.0 |
| [`uhrentraeger`](vorschau/uhrentraeger_64x16_vorschau.gif) | Winter | Uhrenträger wandert über den Berg | 75.2 |
| [`spieluhr`](vorschau/spieluhr_64x16_vorschau.gif) | Advent | Spieluhr mit Drehteller wird aufgezogen | 72.4 |
| [`modellbahn`](vorschau/modellbahn_64x16_vorschau.gif) | Advent | Spielzeug-Eisenbahn fährt um den Christbaum | 75.5 |
| [`weihnachtskarte`](vorschau/weihnachtskarte_64x16_vorschau.gif) | Advent | Kind schreibt eine Weihnachtskarte | 69.8 |
| [`eisangeln`](vorschau/eisangeln_64x16_vorschau.gif) | Winter | Eisangler und die diebische Möwe | 71.0 |
| [`robbe`](vorschau/robbe_64x16_vorschau.gif) | Winter | Robbenbaby am Eisloch | 61.1 |
| [`lichterbaum`](vorschau/lichterbaum_64x16_vorschau.gif) | Weihnachten | Der Christbaum leuchtet auf | 74.4 |
| [`weihnachtsmann_schlaf`](vorschau/weihnachtsmann_schlaf_64x16_vorschau.gif) | Weihnachten | Der Weihnachtsmann schläft am Kamin | 74.9 |
| [`brettspiel`](vorschau/brettspiel_64x16_vorschau.gif) | Silvester | Spieleabend: rausgeworfen! | 74.2 |
| [`feuerwerk_tal`](vorschau/feuerwerk_tal_64x16_vorschau.gif) | Silvester | Silvester im Schwarzwaldtal | 75.5 |
| [`baeckerei`](vorschau/baeckerei_64x16_vorschau.gif) | Winter | Die Dorfbäckerei öffnet | 70.9 |
| [`flockenfaenger`](vorschau/flockenfaenger_64x16_vorschau.gif) | Winter | Kind fängt Schneeflocken mit der Zunge | 72.7 |
| [`drehorgel`](vorschau/drehorgel_64x16_vorschau.gif) | Advent | Drehorgel auf dem Weihnachtsmarkt | 74.9 |
| [`spekulatius`](vorschau/spekulatius_64x16_vorschau.gif) | Advent | Spekulatius aus dem Holzmodel | 57.7 |
| [`geschenkband`](vorschau/geschenkband_64x16_vorschau.gif) | Advent | Wichtel verheddert sich im Geschenkband | 59.7 |
| [`schlitten_test`](vorschau/schlitten_test_64x16_vorschau.gif) | Winter | Wichtel testet den neuen Schlitten | 71.5 |
| [`bobfahren`](vorschau/bobfahren_64x16_vorschau.gif) | Winter | Zweierbob im Eiskanal | 73.6 |
| [`schneeengel`](vorschau/schneeengel_64x16_vorschau.gif) | Winter | Kind macht einen Schneeengel | 68.7 |
| [`wildschweine`](vorschau/wildschweine_64x16_vorschau.gif) | Winter | Wildschweine wühlen nach Eicheln | 70.4 |
| [`schneemaus`](vorschau/schneemaus_64x16_vorschau.gif) | Winter | Maus unter der Schneedecke | 65.7 |
| [`kuhstall`](vorschau/kuhstall_64x16_vorschau.gif) | Winter | Melkzeit im Kuhstall | 75.0 |
| [`schlepplift`](vorschau/schlepplift_64x16_vorschau.gif) | Winter | Schlepplift, einer fällt aus dem Bügel | 74.2 |
| [`kranz_binden`](vorschau/kranz_binden_64x16_vorschau.gif) | Advent | Hände binden den Adventskranz | 66.6 |
| [`vorlesen`](vorschau/vorlesen_64x16_vorschau.gif) | Advent | Oma liest vor | 75.1 |
| [`wal`](vorschau/wal_64x16_vorschau.gif) | Winter | Wal zwischen Eisbergen | 71.7 |
| [`engelchor`](vorschau/engelchor_64x16_vorschau.gif) | Weihnachten | Engelchor in der Heiligen Nacht | 75.2 |
| [`baumkerzen`](vorschau/baumkerzen_64x16_vorschau.gif) | Weihnachten | Opa zündet die Baumkerzen an | 72.4 |
| [`nachtrodeln`](vorschau/nachtrodeln_64x16_vorschau.gif) | Silvester | Nachtrodeln im Fackelschein | 72.9 |
| [`sauna`](vorschau/sauna_64x16_vorschau.gif) | Silvester | Aus der Sauna in den Schnee | 71.4 |
| [`geschenk_testen`](vorschau/geschenk_testen_64x16_vorschau.gif) | Silvester | Der Hund jagt das neue Rennauto | 65.9 |
| [`raketenbatterie`](vorschau/raketenbatterie_64x16_vorschau.gif) | Silvester | Batteriefeuerwerk im Schnee | 58.2 |
| [`glueckspilz`](vorschau/glueckspilz_64x16_vorschau.gif) | Silvester | Glückspilz wächst aus dem Schnee | 59.2 |
| [`bollenhut`](vorschau/bollenhut_64x16_vorschau.gif) | Winter | Mit dem Bollenhut zur Kirche | 73.8 |
| [`holzschnitzer`](vorschau/holzschnitzer_64x16_vorschau.gif) | Winter | Der Holzschnitzer | 74.6 |
| [`auerhahn`](vorschau/auerhahn_64x16_vorschau.gif) | Winter | Auerhahnbalz im Morgenrot | 75.4 |
| [`schwarzwaldhof`](vorschau/schwarzwaldhof_64x16_vorschau.gif) | Winter | Hofhund am Schwarzwaldhof | 75.0 |
| [`feldbergturm`](vorschau/feldbergturm_64x16_vorschau.gif) | Winter | Aufstieg zum Feldbergturm | 73.9 |
| [`dachlawine`](vorschau/dachlawine_64x16_vorschau.gif) | Winter | Dachlawine trifft Passanten | 69.3 |
| [`glatteis`](vorschau/glatteis_64x16_vorschau.gif) | Winter | Glatteis im Dorf | 69.9 |
| [`lichterkette_entwirren`](vorschau/lichterkette_entwirren_64x16_vorschau.gif) | Advent | Papa entwirrt die Lichterkette | 75.8 |
| [`lichterduell`](vorschau/lichterduell_64x16_vorschau.gif) | Advent | Lichterduell der Nachbarn | 75.3 |
| [`eisblumen`](vorschau/eisblumen_64x16_vorschau.gif) | Winter | Guckloch in die Eisblumen | 74.7 |
| [`stiefel_putzen`](vorschau/stiefel_putzen_64x16_vorschau.gif) | Advent | Stiefel putzen für den Nikolaus | 67.5 |
| [`plattenspieler`](vorschau/plattenspieler_64x16_vorschau.gif) | Advent | Plattenspieler und tanzende Katze | 72.3 |
| [`kaminholz`](vorschau/kaminholz_64x16_vorschau.gif) | Winter | Opa legt Holz nach | 73.9 |
| [`kerzenziehen`](vorschau/kerzenziehen_64x16_vorschau.gif) | Advent | Kerzenziehen am Markt | 65.9 |
| [`gebrannte_mandeln`](vorschau/gebrannte_mandeln_64x16_vorschau.gif) | Advent | Gebrannte Mandeln | 75.6 |
| [`kinderkarussell`](vorschau/kinderkarussell_64x16_vorschau.gif) | Advent | Kinderkarussell | 75.2 |
| [`kasperle`](vorschau/kasperle_64x16_vorschau.gif) | Advent | Puppentheater am Markt | 70.1 |
| [`lebkuchenherz`](vorschau/lebkuchenherz_64x16_vorschau.gif) | Advent | Lebkuchenherz verzieren | 73.6 |
| [`zimtsterne`](vorschau/zimtsterne_64x16_vorschau.gif) | Advent | Zimtsterne ausstechen | 52.6 |
| [`lebkuchenhaus_bauen`](vorschau/lebkuchenhaus_bauen_64x16_vorschau.gif) | Advent | Kinder bauen ein Lebkuchenhaus | 69.1 |
| [`vanillekipferl`](vorschau/vanillekipferl_64x16_vorschau.gif) | Advent | Vanillekipferl wälzen | 73.7 |
| [`spielzeugband`](vorschau/spielzeugband_64x16_vorschau.gif) | Advent | Spielzeug vom Fließband | 75.3 |
| [`weihnachtsmann_anziehen`](vorschau/weihnachtsmann_anziehen_64x16_vorschau.gif) | Advent | Der Weihnachtsmann zieht sich an | 62.9 |
| [`wichtelpost`](vorschau/wichtelpost_64x16_vorschau.gif) | Advent | Wichtelpost per Rohrpost | 72.5 |
| [`sternkarte`](vorschau/sternkarte_64x16_vorschau.gif) | Advent | Der Weihnachtsmann plant die Route | 71.7 |
| [`rentier_training`](vorschau/rentier_training_64x16_vorschau.gif) | Winter | Rentier-Morgensport | 71.8 |
| [`schlitten_ziehen`](vorschau/schlitten_ziehen_64x16_vorschau.gif) | Winter | Papa zieht den Schlitten | 74.7 |
| [`schneetunnel`](vorschau/schneetunnel_64x16_vorschau.gif) | Winter | Kinder graben einen Schneetunnel | 50.2 |
| [`schlittschuh_lernen`](vorschau/schlittschuh_lernen_64x16_vorschau.gif) | Winter | Schlittschuh lernen | 55.3 |
| [`po_rutscher`](vorschau/po_rutscher_64x16_vorschau.gif) | Winter | Po-Rutscher-Knäuel | 68.9 |
| [`gaemse`](vorschau/gaemse_64x16_vorschau.gif) | Winter | Gämsen im Fels | 72.6 |
| [`hirsch`](vorschau/hirsch_64x16_vorschau.gif) | Winter | Hirsch auf der Lichtung | 71.7 |
| [`eisvogel`](vorschau/eisvogel_64x16_vorschau.gif) | Winter | Eisvogel am Eisloch | 66.1 |
| [`raben`](vorschau/raben_64x16_vorschau.gif) | Winter | Raben streiten um die Nuss | 63.7 |
| [`dachs`](vorschau/dachs_64x16_vorschau.gif) | Winter | Dachs schaut aus dem Bau | 71.9 |
| [`eisbrecher`](vorschau/eisbrecher_64x16_vorschau.gif) | Winter | Eisbrecher im Packeis | 75.4 |
| [`polarfuchs`](vorschau/polarfuchs_64x16_vorschau.gif) | Winter | Polarfuchs im Schneesturm | 56.7 |
| [`walross`](vorschau/walross_64x16_vorschau.gif) | Winter | Gedränge auf der Scholle | 74.5 |
| [`rentierherde`](vorschau/rentierherde_64x16_vorschau.gif) | Winter | Rentierherde im hohen Norden | 75.7 |
| [`sternsinger`](vorschau/sternsinger_64x16_vorschau.gif) | Silvester | Sternsinger ziehen von Tür zu Tür | 75.5 |
| [`drei_koenige`](vorschau/drei_koenige_64x16_vorschau.gif) | Silvester | Drei Könige folgen dem Stern | 75.1 |
| [`hund_versteckt`](vorschau/hund_versteckt_64x16_vorschau.gif) | Silvester | Der Hund fürchtet das Feuerwerk | 73.7 |
| [`berliner_senf`](vorschau/berliner_senf_64x16_vorschau.gif) | Silvester | Berliner mit Senf | 73.9 |
| [`konfetti`](vorschau/konfetti_64x16_vorschau.gif) | Silvester | Konfettikanone | 75.5 |
| [`neujahrsschwimmen`](vorschau/neujahrsschwimmen_64x16_vorschau.gif) | Silvester | Neujahrsschwimmen im eisigen See | 74.7 |
| [`christbaum_nadelt`](vorschau/christbaum_nadelt_64x16_vorschau.gif) | Silvester | Der Christbaum nadelt | 73.7 |
| [`fondue`](vorschau/fondue_64x16_vorschau.gif) | Silvester | Fondue-Abend | 74.9 |
| [`puzzle`](vorschau/puzzle_64x16_vorschau.gif) | Silvester | Das letzte Puzzleteil | 73.2 |
| [`tauwetter`](vorschau/tauwetter_64x16_vorschau.gif) | Winter | Schirm für den Schneemann | 69.8 |
| [`schneemann_frost`](vorschau/schneemann_frost_64x16_vorschau.gif) | Winter | Nachtfrost am Schneemann | 75.9 |
| [`trachtenkapelle`](vorschau/trachtenkapelle_64x16_vorschau.gif) | Winter | Trachtenkapelle im Schnee | 74.0 |
| [`uhrmacher`](vorschau/uhrmacher_64x16_vorschau.gif) | Winter | Der Uhrmacher | 74.2 |
| [`hornschlitten`](vorschau/hornschlitten_64x16_vorschau.gif) | Winter | Hornschlittenrennen | 71.7 |
| [`schinken_raeuchern`](vorschau/schinken_raeuchern_64x16_vorschau.gif) | Winter | Schinken im Rauch | 74.9 |
| [`bergwacht`](vorschau/bergwacht_64x16_vorschau.gif) | Winter | Bergwacht bringt Skifahrer ins Tal | 75.1 |
| [`thermalbad`](vorschau/thermalbad_64x16_vorschau.gif) | Silvester | Abends im Thermalbad | 74.8 |
| [`specht`](vorschau/specht_64x16_vorschau.gif) | Winter | Buntspecht findet eine Larve | 71.2 |
| [`fischotter`](vorschau/fischotter_64x16_vorschau.gif) | Winter | Otter auf der Schneerutsche | 73.8 |
| [`schwaene`](vorschau/schwaene_64x16_vorschau.gif) | Winter | Schwan auf dem Eis | 73.4 |
| [`spatzenbad`](vorschau/spatzenbad_64x16_vorschau.gif) | Winter | Spatzen baden im Schnee | 73.2 |
| [`elch`](vorschau/elch_64x16_vorschau.gif) | Winter | Elch im tiefen Schnee | 74.7 |
| [`orca`](vorschau/orca_64x16_vorschau.gif) | Winter | Orcas zwischen den Schollen | 59.5 |
| [`schneemobil`](vorschau/schneemobil_64x16_vorschau.gif) | Winter | Schneemobil im hohen Norden | 75.4 |
| [`huskywelpen`](vorschau/huskywelpen_64x16_vorschau.gif) | Winter | Huskywelpen toben im Schnee | 71.4 |
| [`schmied`](vorschau/schmied_64x16_vorschau.gif) | Advent | Der Hufschmied | 74.0 |
| [`flammkuchen`](vorschau/flammkuchen_64x16_vorschau.gif) | Advent | Flammkuchen aus dem Holzofen | 73.7 |
| [`bratwurststand`](vorschau/bratwurststand_64x16_vorschau.gif) | Advent | Bratwurst für den Dackel | 75.0 |
| [`zauberer`](vorschau/zauberer_64x16_vorschau.gif) | Advent | Der Zauberer und das Kaninchen | 72.1 |
| [`springerle`](vorschau/springerle_64x16_vorschau.gif) | Advent | Springerle aus dem Model | 45.8 |
| [`linzer_augen`](vorschau/linzer_augen_64x16_vorschau.gif) | Advent | Linzer Augen leuchten | 47.7 |
| [`teig_naschen`](vorschau/teig_naschen_64x16_vorschau.gif) | Advent | Heimlich Teig naschen | 75.7 |
| [`geschenkerutsche`](vorschau/geschenkerutsche_64x16_vorschau.gif) | Advent | Die Geschenkerutsche | 70.7 |
| [`schlitten_waschanlage`](vorschau/schlitten_waschanlage_64x16_vorschau.gif) | Advent | Schlitten in der Waschanlage | 73.0 |
| [`rentier_schmiede`](vorschau/rentier_schmiede_64x16_vorschau.gif) | Advent | Neue Hufeisen fürs Rentier | 73.4 |
| [`schneeballkanone`](vorschau/schneeballkanone_64x16_vorschau.gif) | Winter | Die Schneeballkanone | 75.6 |
| [`schneefrau`](vorschau/schneefrau_64x16_vorschau.gif) | Winter | Schneemann bekommt eine Schneefrau | 74.1 |
| [`lupe_schneeflocke`](vorschau/lupe_schneeflocke_64x16_vorschau.gif) | Winter | Schneeflocke unter der Lupe | 74.4 |
| [`geschenke_verstecken`](vorschau/geschenke_verstecken_64x16_vorschau.gif) | Advent | Geschenke verstecken | 74.8 |
| [`christbaumkugel_spiegel`](vorschau/christbaumkugel_spiegel_64x16_vorschau.gif) | Advent | Spiegelbild in der Kugel | 74.3 |
| [`katze_im_karton`](vorschau/katze_im_karton_64x16_vorschau.gif) | Advent | Die Katze will lieber den Karton | 70.2 |
| [`glocke_bescherung`](vorschau/glocke_bescherung_64x16_vorschau.gif) | Weihnachten | Das Glöckchen klingelt | 75.1 |
| [`familie_singt`](vorschau/familie_singt_64x16_vorschau.gif) | Weihnachten | Familie singt am Christbaum | 75.3 |
| [`papierberg`](vorschau/papierberg_64x16_vorschau.gif) | Weihnachten | Papa im Papierberg | 75.7 |
| [`ochs_und_esel`](vorschau/ochs_und_esel_64x16_vorschau.gif) | Weihnachten | Ochs und Esel an der Krippe | 74.9 |
| [`hirtenfeuer`](vorschau/hirtenfeuer_64x16_vorschau.gif) | Weihnachten | Hirten am Feuer sehen den Stern | 75.1 |
| [`kinoabend`](vorschau/kinoabend_64x16_vorschau.gif) | Silvester | Kinoabend auf dem Sofa | 75.9 |
| [`reste_essen`](vorschau/reste_essen_64x16_vorschau.gif) | Silvester | Reste essen | 66.2 |
| [`silvesterlauf`](vorschau/silvesterlauf_64x16_vorschau.gif) | Silvester | Silvesterlauf mit Stirnlampen | 74.5 |
| [`rakete_kippt`](vorschau/rakete_kippt_64x16_vorschau.gif) | Silvester | Rakete geht daneben | 71.1 |
| [`mitternachtsglocke`](vorschau/mitternachtsglocke_64x16_vorschau.gif) | Silvester | Mitternachtsglocke | 74.9 |
| [`geschenke_vertauscht`](vorschau/geschenke_vertauscht_64x16_vorschau.gif) | Weihnachten | Vertauschte Geschenke | 74.3 |
| [`oma_strickt`](vorschau/oma_strickt_64x16_vorschau.gif) | Advent | Omas langer Schal | 74.1 |
| [`maus_lebkuchenhaus`](vorschau/maus_lebkuchenhaus_64x16_vorschau.gif) | Advent | Maus im Lebkuchenhaus | 68.6 |
| [`rentier_tankstelle`](vorschau/rentier_tankstelle_64x16_vorschau.gif) | Advent | Rentiere tanken Karotten | 75.7 |
| [`troete`](vorschau/troete_64x16_vorschau.gif) | Silvester | Tröte auf die Nase | 74.3 |
| [`luchs`](vorschau/luchs_64x16_vorschau.gif) | Winter | Luchs und Schneehase | 67.2 |
| [`lametta`](vorschau/lametta_64x16_vorschau.gif) | Weihnachten | Zu viel Lametta | 74.7 |
| [`bausatz_puff`](vorschau/bausatz_puff_64x16_vorschau.gif) | Weihnachten | Papas Bausatz macht Puff | 74.3 |
| [`gedicht_aufsagen`](vorschau/gedicht_aufsagen_64x16_vorschau.gif) | Weihnachten | Das Gedicht | 74.4 |
| [`opa_marschmusik`](vorschau/opa_marschmusik_64x16_vorschau.gif) | Weihnachten | Opas Marschmusik | 74.8 |
| [`riesenschneeball`](vorschau/riesenschneeball_64x16_vorschau.gif) | Winter | Der Riesenschneeball | 69.8 |
| [`koehler`](vorschau/koehler_64x16_vorschau.gif) | Winter | Der Köhler am Meiler | 74.4 |
| [`herbergssuche`](vorschau/herbergssuche_64x16_vorschau.gif) | Weihnachten | Herbergssuche in Bethlehem | 74.8 |
| [`weihnachtsmann_urlaub`](vorschau/weihnachtsmann_urlaub_64x16_vorschau.gif) | Silvester | Weihnachtsmann am Strand | 75.4 |
| [`szene_baumspitze`](vorschau/szene_baumspitze_64x16_vorschau.gif) | Weihnachten | Der Stern kommt auf die Baumspitze | 61.2 |
| [`szene_drache`](vorschau/szene_drache_64x16_vorschau.gif) | Advent | Der kleine Drache macht Licht | 55.6 |
| [`szene_eisbaerball`](vorschau/szene_eisbaerball_64x16_vorschau.gif) | Winter | Vorsicht, schlafender Eisbär! | 75.2 |
| [`szene_eisenbahn`](vorschau/szene_eisenbahn_64x16_vorschau.gif) | Weihnachten | Die Geschenke-Eisenbahn | 72.5 |
| [`szene_glueckskleeblatt`](vorschau/szene_glueckskleeblatt_64x16_vorschau.gif) | Silvester | Es regnet Glücksklee | 61.5 |
| [`szene_grosser_freund`](vorschau/szene_grosser_freund_64x16_vorschau.gif) | Weihnachten | Der Teddy beschützt die Maus | 70.8 |
| [`szene_herzrakete`](vorschau/szene_herzrakete_64x16_vorschau.gif) | Silvester | Die Herzrakete | 58.1 |
| [`szene_rote_nase`](vorschau/szene_rote_nase_64x16_vorschau.gif) | Weihnachten | Die rote Nase leuchtet heim | 74.0 |
| [`szene_rutschpartie`](vorschau/szene_rutschpartie_64x16_vorschau.gif) | Winter | Pinguin und Eisbär rutschen übers Eis | 61.6 |
| [`szene_schlittentausch`](vorschau/szene_schlittentausch_64x16_vorschau.gif) | Winter | Jetzt zieht der Hund | 62.5 |
| [`szene_schneemann`](vorschau/szene_schneemann_64x16_vorschau.gif) | Winter | Aus drei Kugeln wird ein Schneemann | 47.4 |
| [`szene_schneemann_wirft`](vorschau/szene_schneemann_wirft_64x16_vorschau.gif) | Winter | Der Schneemann wirft zurück | 68.7 |
| [`szene_schneemuetze`](vorschau/szene_schneemuetze_64x16_vorschau.gif) | Winter | Der Fuchs bekommt eine Schneemütze | 71.9 |
| [`szene_schornstein`](vorschau/szene_schornstein_64x16_vorschau.gif) | Weihnachten | Der Schornstein spuckt die Pakete aus | 49.6 |
| [`szene_sternenengel`](vorschau/szene_sternenengel_64x16_vorschau.gif) | Weihnachten | Ein Engel zündet die Sterne an | 44.9 |
| [`szene_teddy`](vorschau/szene_teddy_64x16_vorschau.gif) | Weihnachten | Was wackelt da im Geschenk? | 67.5 |
| [`szene_treffer`](vorschau/szene_treffer_64x16_vorschau.gif) | Weihnachten | Ein Schneeball trifft den Weihnachtsmann | 62.3 |
| [`szene_ueberraschung`](vorschau/szene_ueberraschung_64x16_vorschau.gif) | Weihnachten | Das bellende Geschenk | 56.1 |
| [`szene_versteckt`](vorschau/szene_versteckt_64x16_vorschau.gif) | Winter | Der Hase versteckt sich vor dem Fuchs | 52.4 |
| [`szene_angelglueck`](vorschau/szene_angelglueck_64x16_vorschau.gif) | Winter | Ein Stiefel am Haken | 73.7 |
| [`szene_falscher_pinguin`](vorschau/szene_falscher_pinguin_64x16_vorschau.gif) | Winter | Einer gehört nicht dazu | 65.7 |
| [`szene_halbes_plaetzchen`](vorschau/szene_halbes_plaetzchen_64x16_vorschau.gif) | Weihnachten | Das geteilte Plätzchen | 57.2 |
| [`szene_paket_verloren`](vorschau/szene_paket_verloren_64x16_vorschau.gif) | Weihnachten | Das verlorene Paket | 48.3 |
| [`szene_punktlandung`](vorschau/szene_punktlandung_64x16_vorschau.gif) | Winter | Die Punktlandung | 73.7 |
| [`szene_raketenschwein`](vorschau/szene_raketenschwein_64x16_vorschau.gif) | Silvester | Das Schwein mit der Rakete | 47.7 |
| [`szene_schaefchen`](vorschau/szene_schaefchen_64x16_vorschau.gif) | Winter | Schäfchen zählen | 74.5 |
| [`szene_schatten`](vorschau/szene_schatten_64x16_vorschau.gif) | Winter | Der große Schatten | 46.3 |
| [`szene_verzaubert`](vorschau/szene_verzaubert_64x16_vorschau.gif) | Winter | Der Zauberer verwandelt zu viel | 64.2 |
| [`szene_wer_jagt_wen`](vorschau/szene_wer_jagt_wen_64x16_vorschau.gif) | Winter | Wer jagt hier wen? | 38.4 |
| [`wolf`](vorschau/wolf_64x16_vorschau.gif) | Winter | Der Wolf und der Mond | 63.1 |
| [`sternenputzer`](vorschau/sternenputzer_64x16_vorschau.gif) | Advent | Der Sternenputzer | 65.2 |
| [`himmelsampel`](vorschau/himmelsampel_64x16_vorschau.gif) | Advent | Rote Ampel am Himmel | 61.4 |
| [`polonaise`](vorschau/polonaise_64x16_vorschau.gif) | Silvester | Die Polonaise | 61.9 |
| [`muetze_weg`](vorschau/muetze_weg_64x16_vorschau.gif) | Winter | Die Mütze ist weg | 58.7 |
| [`verflogen`](vorschau/verflogen_64x16_vorschau.gif) | Advent | Verflogen | 68.8 |
| [`hund_schneeball`](vorschau/hund_schneeball_64x16_vorschau.gif) | Winter | Wo ist der Schneeball? | 53.0 |
| [`schaf_verirrt`](vorschau/schaf_verirrt_64x16_vorschau.gif) | Weihnachten | Das verirrte Schaf | 65.9 |
| [`wildgaense`](vorschau/wildgaense_64x16_vorschau.gif) | Winter | Die Wildgänse | 75.5 |
| [`geschenk_zu_gross`](vorschau/geschenk_zu_gross_64x16_vorschau.gif) | Advent | Das Geschenk ist zu groß | 60.5 |
| [`familienfoto`](vorschau/familienfoto_64x16_vorschau.gif) | Weihnachten | Das Familienfoto | 75.1 |
| [`maulwurf`](vorschau/maulwurf_64x16_vorschau.gif) | Winter | Dem Maulwurf ist kalt | 51.4 |
| [`eisberg`](vorschau/eisberg_64x16_vorschau.gif) | Winter | Der Surfer | 71.5 |
| [`laternenumzug`](vorschau/laternenumzug_64x16_vorschau.gif) | Winter | Der Laternenumzug | 74.7 |
| [`baum_schief`](vorschau/baum_schief_64x16_vorschau.gif) | Advent | Der Baum steht schief | 66.2 |
| [`sack_loch`](vorschau/sack_loch_64x16_vorschau.gif) | Advent | Loch im Sack | 68.9 |
| [`spuren`](vorschau/spuren_64x16_vorschau.gif) | Winter | Spuren im Schnee | 52.9 |
| [`waschbaer`](vorschau/waschbaer_64x16_vorschau.gif) | Winter | Der Waschbär | 67.5 |
| [`yeti`](vorschau/yeti_64x16_vorschau.gif) | Winter | Der schüchterne Yeti | 74.1 |
| [`stromausfall`](vorschau/stromausfall_64x16_vorschau.gif) | Advent | Stromausfall | 74.7 |
| [`blockfloete`](vorschau/blockfloete_64x16_vorschau.gif) | Advent | Blockflöte | 73.8 |
| [`skikurs`](vorschau/skikurs_64x16_vorschau.gif) | Winter | Der Skikurs | 61.1 |
| [`neujahrsjogger`](vorschau/neujahrsjogger_64x16_vorschau.gif) | Silvester | Guter Vorsatz | 47.0 |
| [`holzruecken`](vorschau/holzruecken_64x16_vorschau.gif) | Winter | Das Rückepferd | 73.8 |
| [`sterntaler`](vorschau/sterntaler_64x16_vorschau.gif) | Advent | Sterntaler | 70.7 |
| [`schlittenschanze`](vorschau/schlittenschanze_64x16_vorschau.gif) | Winter | Die Schanze | 73.9 |
| [`warten_aufs_christkind`](vorschau/warten_aufs_christkind_64x16_vorschau.gif) | Weihnachten | Warten am Fenster | 47.2 |
| [`katze_schnee`](vorschau/katze_schnee_64x16_vorschau.gif) | Winter | Viel zu kalt | 49.2 |
| [`losbude`](vorschau/losbude_64x16_vorschau.gif) | Advent | Hauptgewinn! | 70.7 |
| [`mistelzweig`](vorschau/mistelzweig_64x16_vorschau.gif) | Advent | Unter dem Mistelzweig | 68.8 |
| [`weihnachtsmann_waage`](vorschau/weihnachtsmann_waage_64x16_vorschau.gif) | Advent | Auf der Waage | 72.7 |
| [`mehlwolke`](vorschau/mehlwolke_64x16_vorschau.gif) | Advent | Hatschi! | 57.6 |
| [`wichteltuer`](vorschau/wichteltuer_64x16_vorschau.gif) | Advent | Die Wichteltür | 65.3 |
| [`handschuh`](vorschau/handschuh_64x16_vorschau.gif) | Winter | Haus aus Wolle | 67.2 |
| [`roboter`](vorschau/roboter_64x16_vorschau.gif) | Weihnachten | Batterien fehlen | 68.6 |
| [`malerwichtel`](vorschau/malerwichtel_64x16_vorschau.gif) | Advent | Frisch gestrichen | 57.3 |
| [`knallbonbon`](vorschau/knallbonbon_64x16_vorschau.gif) | Silvester | Das Knallbonbon | 55.2 |
| [`schneelaterne`](vorschau/schneelaterne_64x16_vorschau.gif) | Winter | Die Schneelaterne | 68.4 |
| [`schneefraese`](vorschau/schneefraese_64x16_vorschau.gif) | Winter | Die Schneefräse | 74.2 |
| [`bernhardiner`](vorschau/bernhardiner_64x16_vorschau.gif) | Winter | Der Bernhardiner | 59.1 |
| [`heissluftballon`](vorschau/heissluftballon_64x16_vorschau.gif) | Winter | Der Heißluftballon | 57.0 |
| [`leuchtturm`](vorschau/leuchtturm_64x16_vorschau.gif) | Winter | Der Leuchtturm | 72.4 |
| [`kaminstruempfe`](vorschau/kaminstruempfe_64x16_vorschau.gif) | Advent | Strümpfe am Kamin | 67.2 |
| [`sternwarte`](vorschau/sternwarte_64x16_vorschau.gif) | Winter | Die Sternwarte | 75.7 |
| [`pirouette`](vorschau/pirouette_64x16_vorschau.gif) | Winter | Die Pirouette | 71.0 |
| [`snowboard`](vorschau/snowboard_64x16_vorschau.gif) | Winter | Der große Sprung | 70.8 |
| [`rehe`](vorschau/rehe_64x16_vorschau.gif) | Winter | Die Rehe am Waldrand | 69.0 |
| [`meisenknoedel`](vorschau/meisenknoedel_64x16_vorschau.gif) | Winter | Der Meisenknödel | 75.4 |
| [`amaryllis`](vorschau/amaryllis_64x16_vorschau.gif) | Advent | Die Amaryllis | 57.9 |
| [`narwal`](vorschau/narwal_64x16_vorschau.gif) | Winter | Das Duell der Narwale | 74.6 |
| [`zuckerwatte`](vorschau/zuckerwatte_64x16_vorschau.gif) | Advent | Zuckerwatte | 66.7 |
| [`dominosteine`](vorschau/dominosteine_64x16_vorschau.gif) | Advent | Die Dominosteine | 63.5 |
| [`kakao`](vorschau/kakao_64x16_vorschau.gif) | Advent | Bad im Kakao | 60.8 |
| [`weihnachtsmann_friseur`](vorschau/weihnachtsmann_friseur_64x16_vorschau.gif) | Advent | Beim Friseur | 68.8 |
| [`unter_dem_eis`](vorschau/unter_dem_eis_64x16_vorschau.gif) | Winter | Unter dem Eis | 57.2 |
| [`biber`](vorschau/biber_64x16_vorschau.gif) | Winter | Der Biber | 73.1 |
| [`glockenspiel`](vorschau/glockenspiel_64x16_vorschau.gif) | Advent | Das Glockenspiel | 72.8 |
| [`siebenschlaefer`](vorschau/siebenschlaefer_64x16_vorschau.gif) | Winter | Der Siebenschläfer | 61.5 |
| [`auto_freikratzen`](vorschau/auto_freikratzen_64x16_vorschau.gif) | Winter | Das falsche Auto | 67.7 |
| [`eisschnitzer`](vorschau/eisschnitzer_64x16_vorschau.gif) | Winter | Der Eisschnitzer | 61.5 |
| [`fackelabfahrt`](vorschau/fackelabfahrt_64x16_vorschau.gif) | Winter | Die Fackelabfahrt | 63.0 |
| [`baumabholung`](vorschau/baumabholung_64x16_vorschau.gif) | Silvester | Baumabholung | 55.4 |
| [`schaukelpferd`](vorschau/schaukelpferd_64x16_vorschau.gif) | Advent | Das Schaukelpferd | 53.8 |
| [`zinnsoldaten`](vorschau/zinnsoldaten_64x16_vorschau.gif) | Advent | Die Zinnsoldaten | 42.4 |
| [`polarstation`](vorschau/polarstation_64x16_vorschau.gif) | Winter | Die Polarstation | 59.8 |
| [`eismaschine`](vorschau/eismaschine_64x16_vorschau.gif) | Winter | Die Eismaschine | 65.7 |
| [`frau_holle`](vorschau/frau_holle_64x16_vorschau.gif) | Winter | Frau Holle | 74.9 |
| [`teddy_naehen`](vorschau/teddy_naehen_64x16_vorschau.gif) | Advent | Der Teddy wird genäht | 74.7 |
| [`sessellift`](vorschau/sessellift_64x16_vorschau.gif) | Winter | Der Sessellift | 67.8 |
| [`wetterhaeuschen`](vorschau/wetterhaeuschen_64x16_vorschau.gif) | Winter | Das Wetterhäuschen | 75.4 |
| [`neujahrsmorgen`](vorschau/neujahrsmorgen_64x16_vorschau.gif) | Silvester | Neujahrsmorgen | 70.1 |
| [`umtausch`](vorschau/umtausch_64x16_vorschau.gif) | Silvester | Der Umtausch | 49.2 |
| [`fledermaus`](vorschau/fledermaus_64x16_vorschau.gif) | Winter | Zu früh aufgewacht | 70.8 |
| [`crepes`](vorschau/crepes_64x16_vorschau.gif) | Advent | Der fliegende Crêpe | 67.3 |
| [`skiurlaub_stau`](vorschau/skiurlaub_stau_64x16_vorschau.gif) | Silvester | Stau | 75.4 |
| [`strassenbahn`](vorschau/strassenbahn_64x16_vorschau.gif) | Winter | Die Straßenbahn | 59.2 |
| [`schokobrunnen`](vorschau/schokobrunnen_64x16_vorschau.gif) | Advent | Der Schokoladenbrunnen | 66.9 |
| [`bienenstock`](vorschau/bienenstock_64x16_vorschau.gif) | Winter | Im Bienenstock | 75.3 |
| [`dorfbrunnen`](vorschau/dorfbrunnen_64x16_vorschau.gif) | Winter | Der gefrorene Brunnen | 63.6 |
| [`nebelmeer`](vorschau/nebelmeer_64x16_vorschau.gif) | Winter | Das Nebelmeer | 64.0 |
| [`kachelofen`](vorschau/kachelofen_64x16_vorschau.gif) | Winter | Am Kachelofen | 66.4 |
| [`schneegloeckchen`](vorschau/schneegloeckchen_64x16_vorschau.gif) | Winter | Das Schneeglöckchen | 61.5 |
| [`himmelsbaeckerei`](vorschau/himmelsbaeckerei_64x16_vorschau.gif) | Advent | Die Himmelsbäckerei | 63.8 |
| [`berghuette`](vorschau/berghuette_64x16_vorschau.gif) | Winter | Die Berghütte | 62.6 |
| [`puppenhaus`](vorschau/puppenhaus_64x16_vorschau.gif) | Weihnachten | Das Puppenhaus | 44.6 |
| [`spritzgebaeck`](vorschau/spritzgebaeck_64x16_vorschau.gif) | Advent | Spritzgebäck | 62.8 |
| [`eispalast`](vorschau/eispalast_64x16_vorschau.gif) | Winter | Der Eispalast | 50.2 |
| [`marder`](vorschau/marder_64x16_vorschau.gif) | Winter | Der Marder | 62.7 |
| [`eichelhaeher`](vorschau/eichelhaeher_64x16_vorschau.gif) | Winter | Der Eichelhäher | 60.0 |
| [`schaufenster`](vorschau/schaufenster_64x16_vorschau.gif) | Advent | Am Schaufenster | 62.0 |
| [`duftorange`](vorschau/duftorange_64x16_vorschau.gif) | Advent | Die Duftorange | 59.5 |
| [`zuckerstangen`](vorschau/zuckerstangen_64x16_vorschau.gif) | Advent | Die Zuckerstangen | 48.9 |
| [`dreikoenigskuchen`](vorschau/dreikoenigskuchen_64x16_vorschau.gif) | Silvester | Der Dreikönigskuchen | 54.3 |
| [`waffeleisen`](vorschau/waffeleisen_64x16_vorschau.gif) | Advent | Das Waffeleisen | 49.4 |
| [`schnapsbrenner`](vorschau/schnapsbrenner_64x16_vorschau.gif) | Winter | Der Schnapsbrenner | 62.7 |
| [`altes_neues_jahr`](vorschau/altes_neues_jahr_64x16_vorschau.gif) | Silvester | Altes Jahr, neues Jahr | 65.2 |
| [`zwoelf_trauben`](vorschau/zwoelf_trauben_64x16_vorschau.gif) | Silvester | Zwölf Trauben | 74.7 |
| [`drohnenshow`](vorschau/drohnenshow_64x16_vorschau.gif) | Silvester | Die Drohnenshow | 57.8 |
| [`feuerwerk_all`](vorschau/feuerwerk_all_64x16_vorschau.gif) | Silvester | Feuerwerk aus dem All | 73.8 |
| [`kater_kater`](vorschau/kater_kater_64x16_vorschau.gif) | Silvester | Der Kater hat Kater | 65.1 |
| [`fast_geschafft`](vorschau/fast_geschafft_64x16_vorschau.gif) | Silvester | Fast geschafft | 63.4 |
| [`vorsaetze`](vorschau/vorsaetze_64x16_vorschau.gif) | Silvester | Die guten Vorsätze | 44.7 |
| [`butler_tiger`](vorschau/butler_tiger_64x16_vorschau.gif) | Silvester | Der Butler und das Tigerfell | 44.5 |
| [`korken_mond`](vorschau/korken_mond_64x16_vorschau.gif) | Silvester | Korken zum Mond | 70.0 |
| [`fotobox`](vorschau/fotobox_64x16_vorschau.gif) | Silvester | Die Fotobox | 70.7 |
| [`walzer`](vorschau/walzer_64x16_vorschau.gif) | Silvester | Walzer um Mitternacht | 55.8 |
| [`karaoke`](vorschau/karaoke_64x16_vorschau.gif) | Silvester | Opa singt Karaoke | 66.8 |
| [`glueckskeks`](vorschau/glueckskeks_64x16_vorschau.gif) | Silvester | Der Glückskeks | 74.1 |
| [`ballonregen`](vorschau/ballonregen_64x16_vorschau.gif) | Silvester | Der Ballonregen | 71.1 |
| [`zunge_laterne`](vorschau/zunge_laterne_64x16_vorschau.gif) | Winter | Zunge an der Laterne | 56.2 |
| [`mammut`](vorschau/mammut_64x16_vorschau.gif) | Winter | Das Mammut | 74.5 |
| [`endlos_schal`](vorschau/endlos_schal_64x16_vorschau.gif) | Winter | Der endlose Schal | 60.1 |
| [`bus_verschneit`](vorschau/bus_verschneit_64x16_vorschau.gif) | Winter | Wo bleibt der Bus? | 65.8 |
| [`thermometer`](vorschau/thermometer_64x16_vorschau.gif) | Winter | Das Thermometer friert | 70.0 |
| [`schneekanone`](vorschau/schneekanone_64x16_vorschau.gif) | Winter | Die Schneekanone | 71.9 |
| [`biathlon`](vorschau/biathlon_64x16_vorschau.gif) | Winter | Biathlon | 54.2 |
| [`eisklettern`](vorschau/eisklettern_64x16_vorschau.gif) | Winter | Am gefrorenen Wasserfall | 75.1 |
| [`eissegeln`](vorschau/eissegeln_64x16_vorschau.gif) | Winter | Der Eissegler | 62.5 |
| [`skijoering`](vorschau/skijoering_64x16_vorschau.gif) | Winter | Skijöring | 51.2 |
| [`gondel`](vorschau/gondel_64x16_vorschau.gif) | Winter | Die Gondel | 75.5 |
| [`lawinenhund`](vorschau/lawinenhund_64x16_vorschau.gif) | Winter | Der Lawinenhund | 63.5 |
| [`steinboecke`](vorschau/steinboecke_64x16_vorschau.gif) | Winter | Die Steinböcke | 53.4 |
| [`murmeltiere`](vorschau/murmeltiere_64x16_vorschau.gif) | Winter | Die Murmeltiere | 65.4 |
| [`schneeeule`](vorschau/schneeeule_64x16_vorschau.gif) | Winter | Die Schnee-Eule | 49.7 |
| [`alphorn`](vorschau/alphorn_64x16_vorschau.gif) | Winter | Das Alphorn | 75.3 |
| [`stromzaehler`](vorschau/stromzaehler_64x16_vorschau.gif) | Advent | Der Stromzähler dreht durch | 72.7 |
| [`pv_schnee`](vorschau/pv_schnee_64x16_vorschau.gif) | Winter | Schnee auf dem Solardach | 74.0 |
| [`geschenkpapier_zu_kurz`](vorschau/geschenkpapier_zu_kurz_64x16_vorschau.gif) | Advent | Das Geschenkpapier ist zu kurz | 37.2 |
| [`gans_flieht`](vorschau/gans_flieht_64x16_vorschau.gif) | Advent | Die Weihnachtsgans flieht | 49.3 |
| [`lebkuchenmann`](vorschau/lebkuchenmann_64x16_vorschau.gif) | Advent | Der Lebkuchenmann haut ab | 57.1 |
| [`saugroboter`](vorschau/saugroboter_64x16_vorschau.gif) | Advent | Der Saugroboter und der Christbaum | 49.4 |
| [`hund_pulli`](vorschau/hund_pulli_64x16_vorschau.gif) | Advent | Der Hund im Weihnachtspulli | 66.8 |
| [`weihnachtsmann_navi`](vorschau/weihnachtsmann_navi_64x16_vorschau.gif) | Advent | Der Weihnachtsmann fliegt nach Navi | 46.5 |
| [`tanne_waechst`](vorschau/tanne_waechst_64x16_vorschau.gif) | Advent | Die Tanne wächst | 29.7 |
| [`socken_wichtel`](vorschau/socken_wichtel_64x16_vorschau.gif) | Advent | Der Sockenwichtel | 58.0 |
| [`paketnachbar`](vorschau/paketnachbar_64x16_vorschau.gif) | Advent | Der Paketnachbar | 61.7 |
| [`raumstation`](vorschau/raumstation_64x16_vorschau.gif) | Advent | Weihnachten auf der Raumstation | 70.3 |
| [`flockenfabrik`](vorschau/flockenfabrik_64x16_vorschau.gif) | Advent | Die Schneeflockenfabrik | 60.7 |
| [`keksdose_naehzeug`](vorschau/keksdose_naehzeug_64x16_vorschau.gif) | Advent | Die Keksdose | 61.7 |
| [`lichterkette_birne`](vorschau/lichterkette_birne_64x16_vorschau.gif) | Advent | Die eine kaputte Birne | 41.6 |
| [`lastenrad_baum`](vorschau/lastenrad_baum_64x16_vorschau.gif) | Advent | Der Baum auf dem Lastenrad | 63.8 |
| [`krippe_dino`](vorschau/krippe_dino_64x16_vorschau.gif) | Weihnachten | Der Dino in der Krippe | 73.6 |
| [`rauchmelder`](vorschau/rauchmelder_64x16_vorschau.gif) | Advent | Der Rauchmelder | 49.3 |
| [`stiefel_riesig`](vorschau/stiefel_riesig_64x16_vorschau.gif) | Advent | Der Riesenstiefel | 65.3 |
| [`paketdrohne`](vorschau/paketdrohne_64x16_vorschau.gif) | Advent | Die Paketdrohne | 60.3 |
| [`videoanruf`](vorschau/videoanruf_64x16_vorschau.gif) | Weihnachten | Videoanruf mit Oma | 61.7 |
| [`wunschflieger`](vorschau/wunschflieger_64x16_vorschau.gif) | Advent | Der Wunschflieger | 45.2 |
| [`pauker`](vorschau/pauker_64x16_vorschau.gif) | Weihnachten | Der Pauker | 73.4 |
| [`tassenpfand`](vorschau/tassenpfand_64x16_vorschau.gif) | Advent | Der Tassenturm | 65.4 |
| [`strafzettel`](vorschau/strafzettel_64x16_vorschau.gif) | Advent | Der Strafzettel | 59.5 |
| [`rentier_niest`](vorschau/rentier_niest_64x16_vorschau.gif) | Advent | Hatschi! | 68.6 |
| [`baum_treppenhaus`](vorschau/baum_treppenhaus_64x16_vorschau.gif) | Advent | Der Baum am Seil | 72.9 |
| [`tv_kamin`](vorschau/tv_kamin_64x16_vorschau.gif) | Advent | Das Fernsehfeuer | 39.2 |
| [`ausziehtisch`](vorschau/ausziehtisch_64x16_vorschau.gif) | Weihnachten | Der Ausziehtisch | 29.4 |
| [`milch_kekse`](vorschau/milch_kekse_64x16_vorschau.gif) | Weihnachten | Milch und Kekse | 61.2 |
| [`landebahn`](vorschau/landebahn_64x16_vorschau.gif) | Advent | Die Landebahn | 70.9 |
| [`selfie`](vorschau/selfie_64x16_vorschau.gif) | Advent | Das Selfie | 59.0 |
| [`hausakku_licht`](vorschau/hausakku_licht_64x16_vorschau.gif) | Advent | Der Hausakku in der Nacht | 54.3 |
| [`waermepumpe`](vorschau/waermepumpe_64x16_vorschau.gif) | Winter | Die Wärmepumpe taut ab | 58.1 |
| [`wallbox_schnee`](vorschau/wallbox_schnee_64x16_vorschau.gif) | Winter | Laden im Schnee | 70.5 |
| [`karottendieb`](vorschau/karottendieb_64x16_vorschau.gif) | Winter | Der Karottendieb | 57.2 |
| [`eis_peitsche`](vorschau/eis_peitsche_64x16_vorschau.gif) | Winter | Die Peitsche | 67.7 |
| [`laufhilfe_pinguin`](vorschau/laufhilfe_pinguin_64x16_vorschau.gif) | Winter | Der Laufpinguin | 66.3 |
| [`streusalz`](vorschau/streusalz_64x16_vorschau.gif) | Winter | Das Streusalz | 44.1 |
| [`eiszapfen_xylophon`](vorschau/eiszapfen_xylophon_64x16_vorschau.gif) | Winter | Das Eiszapfen-Xylophon | 44.7 |
| [`rodeln_badewanne`](vorschau/rodeln_badewanne_64x16_vorschau.gif) | Winter | Rodeln in der Badewanne | 49.2 |
| [`curling`](vorschau/curling_64x16_vorschau.gif) | Winter | Curling | 73.2 |
| [`heizung_entlueften`](vorschau/heizung_entlueften_64x16_vorschau.gif) | Winter | Heizung entlüften | 30.7 |
| [`ente_eis`](vorschau/ente_eis_64x16_vorschau.gif) | Winter | Landung auf dem Eis | 32.5 |
| [`hund_ohrenschuetzer`](vorschau/hund_ohrenschuetzer_64x16_vorschau.gif) | Silvester | Ohrenschützer für den Hund | 60.2 |
| [`gym_januar`](vorschau/gym_januar_64x16_vorschau.gif) | Silvester | Gute Vorsätze im Januar | 72.5 |
| [`luftschlangen`](vorschau/luftschlangen_64x16_vorschau.gif) | Silvester | Luftschlangen | 70.8 |
| [`welcher_tag`](vorschau/welcher_tag_64x16_vorschau.gif) | Silvester | Welcher Tag ist heute? | 45.8 |
| [`sekt_schnee`](vorschau/sekt_schnee_64x16_vorschau.gif) | Silvester | Der vergessene Sekt | 23.3 |
| [`netz_ueberlastet`](vorschau/netz_ueberlastet_64x16_vorschau.gif) | Silvester | Netz überlastet | 44.0 |
| [`abreisskalender`](vorschau/abreisskalender_64x16_vorschau.gif) | Silvester | Das letzte Blatt | 39.8 |
| [`kerze_trick`](vorschau/kerze_trick_64x16_vorschau.gif) | Advent | Die Scherzkerze | 36.1 |
| [`paket_welpe`](vorschau/paket_welpe_64x16_vorschau.gif) | Weihnachten | Das wackelnde Paket | 69.3 |
| [`schneemann_lichter`](vorschau/schneemann_lichter_64x16_vorschau.gif) | Advent | Der leuchtende Schneemann | 69.2 |
| [`wm_training`](vorschau/wm_training_64x16_vorschau.gif) | Advent | Training für den Schornstein | 42.4 |
| [`leiter_stern`](vorschau/leiter_stern_64x16_vorschau.gif) | Advent | Der Stern im Fenster | 56.5 |
| [`geschenk_rollt`](vorschau/geschenk_rollt_64x16_vorschau.gif) | Advent | Das rollende Geschenk | 51.7 |
| [`glitzer`](vorschau/glitzer_64x16_vorschau.gif) | Advent | Glitzer überall | 65.2 |
| [`heimlich_fuettern`](vorschau/heimlich_fuettern_64x16_vorschau.gif) | Weihnachten | Heimlich gefüttert | 59.9 |
| [`papierflocke`](vorschau/papierflocke_64x16_vorschau.gif) | Advent | Die Papierschneeflocke | 42.8 |
| [`wichtel_teelicht`](vorschau/wichtel_teelicht_64x16_vorschau.gif) | Advent | Das Wichtel-Lagerfeuer | 42.2 |
| [`nachtschicht`](vorschau/nachtschicht_64x16_vorschau.gif) | Advent | Die Nachtschicht | 55.2 |
| [`papierrolle`](vorschau/papierrolle_64x16_vorschau.gif) | Advent | Die Papierrolle | 52.1 |
| [`fenstersingen`](vorschau/fenstersingen_64x16_vorschau.gif) | Advent | Das singende Haus | 43.6 |
| [`dose_versteckt`](vorschau/dose_versteckt_64x16_vorschau.gif) | Advent | Die versteckte Dose | 48.0 |
| [`baeuchlings`](vorschau/baeuchlings_64x16_vorschau.gif) | Winter | Bäuchlings | 63.8 |
| [`hirsch_lichter`](vorschau/hirsch_lichter_64x16_vorschau.gif) | Winter | Das festliche Reh | 72.8 |
| [`schneemann_kuehlschrank`](vorschau/schneemann_kuehlschrank_64x16_vorschau.gif) | Winter | Der Kühlschrank | 45.6 |
| [`angel_stiefel`](vorschau/angel_stiefel_64x16_vorschau.gif) | Winter | Der große Fang | 41.5 |
| [`tarnung`](vorschau/tarnung_64x16_vorschau.gif) | Winter | Perfekt getarnt | 35.6 |
| [`rauf_und_runter`](vorschau/rauf_und_runter_64x16_vorschau.gif) | Winter | Rauf und runter | 39.2 |
| [`eingeschneit_schlafen`](vorschau/eingeschneit_schlafen_64x16_vorschau.gif) | Winter | Eingeschneit | 41.4 |
| [`katze_feuerwerk`](vorschau/katze_feuerwerk_64x16_vorschau.gif) | Silvester | Die Feuerwerkskatze | 45.1 |
| [`wunschballons`](vorschau/wunschballons_64x16_vorschau.gif) | Silvester | Wunschballons | 62.5 |
| [`ziffern_tausch`](vorschau/ziffern_tausch_64x16_vorschau.gif) | Silvester | Die neue Ziffer | 57.6 |
| [`sektpyramide`](vorschau/sektpyramide_64x16_vorschau.gif) | Silvester | Die Sektpyramide | 68.1 |
| [`wecker_mitternacht`](vorschau/wecker_mitternacht_64x16_vorschau.gif) | Silvester | Der Hund feiert | 69.3 |
| [`atemwolken`](vorschau/atemwolken_64x16_vorschau.gif) | Winter | Atemwolken | 36.5 |
| [`pinguin_haltestelle`](vorschau/pinguin_haltestelle_64x16_vorschau.gif) | Winter | Die Haltestelle | 43.4 |
| [`fisch_im_eis`](vorschau/fisch_im_eis_64x16_vorschau.gif) | Winter | Der Fisch im Eis | 38.4 |
| [`geschirrberg`](vorschau/geschirrberg_64x16_vorschau.gif) | Silvester | Der Geschirrberg | 49.1 |
| [`konfetti_ueberall`](vorschau/konfetti_ueberall_64x16_vorschau.gif) | Silvester | Konfetti überall | 70.4 |
| [`test_app`](gifs/test_app_64x16.gif) | Test | Test-GIF aus dem Mitschnitt der App (für die Tests, keine Weihnachtsanimation) | – |


| | | |
|---|---|---|
| ![](vorschau/kamin_64x16_vorschau.gif) | ![](vorschau/zug_64x16_vorschau.gif) | ![](vorschau/advent4_64x16_vorschau.gif) |
| ![](vorschau/winterwald_64x16_vorschau.gif) | ![](vorschau/nikolaus_64x16_vorschau.gif) | ![](vorschau/feuerwerk_64x16_vorschau.gif) |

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
python3 animationen/erzeugen.py mein_motiv --bogen   # GIF (gifs/), Vorschau (vorschau/) und Bildbogen zum Ansehen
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
| [`raureif`](vorschau/raureif_64x16_vorschau.gif) | Winter | Raureif wächst über Nacht, ein Rotkehlchen schüttelt ihn ab |
| [`baer_winterschlaf`](vorschau/baer_winterschlaf_64x16_vorschau.gif) | Winter | Der Bär wirft den Wecker aus der Höhle und schläft weiter |
| [`schneemann_urlaub`](vorschau/schneemann_urlaub_64x16_vorschau.gif) | Winter | Der Schneemann fährt im Kühlwagen an den Strand |
| [`schindelmacher`](vorschau/schindelmacher_64x16_vorschau.gif) | Winter | Schindeln spalten und das Dach decken, bevor der Schnee kommt |
| [`glueckskarpfen`](vorschau/glueckskarpfen_64x16_vorschau.gif) | Silvester | Eine Karpfenschuppe im Portemonnaie, und es klimpert |
| [`smarthome_licht`](vorschau/smarthome_licht_64x16_vorschau.gif) | Silvester | Die Lichterkette per App blinkt um Mitternacht falsch |
| [`mitternachtskuss`](vorschau/mitternachtskuss_64x16_vorschau.gif) | Silvester | Zwei Schneemänner küssen sich, die Möhrennasen fliegen |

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
| `gifs/` | fertige GIFs (64×16) zum Hochladen |
| `vorschau/` | 8-fach vergrößerte Vorschau-GIFs |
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
