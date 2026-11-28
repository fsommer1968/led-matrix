# led-matrix – Surplife-LED-Matrix 64×16 ohne App

🇬🇧 [English version](README.en.md)

Eine Alternative zur **Surplife-App**: Ein Raspberry Pi lädt eigene Animationen per Bluetooth
in eine Surplife-LED-Matrix (64×16 Pixel, Gerätename `IOTBT…`), wechselt sie nach Plan, schaltet
die Anzeige nach Zeitplan ein und aus und passt die Helligkeit dem Tageslicht an. Dazu gehören
rund 150 selbst gezeichnete Weihnachts-, Winter- und Silvester-Animationen.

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
| Suche | `MATRIX_SCAN_ABSTAND`, `MATRIX_PAUSE_MAX` | `30` s zwischen Suchen, bei Fehlern bis `600` s |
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

- ein Platz je halbe Stunde, Phasen mit eigenem Beginn:
  1. eine Woche vor dem 1. Advent – allgemeine Winter-Animationen,
  2. bis 5. vier Adventswochen – jeweils mit dem passenden Adventskranz (Sonntag früh und
     Sonntagabend zu jeder vollen Stunde, Mittwoch und Freitag 18 Uhr), Adventskalender täglich
     17 Uhr, Nikolaus am 6.12.,
  6. ab 25.12. – Animationen mit Weihnachtsgrüßen,
  7. ab 27.12. – Silvester (am 31.12. um 23 Uhr Feuerwerk, 23:30 Countdown),
  8. am 31.12. um 23:59:18 – Neujahrsgruß, sekundengenau, damit er um Mitternacht läuft;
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
`vorschau/`.

| Animation | Gruppe | Inhalt | KB |
|---|---|---|---|
| `kamin` | Winter | Kaminfeuer, Strümpfe, Fenster mit Schnee, Tannenbaum | 71.7 |
| `schlittenflug` | Winter | Weihnachtsmann mit Rentieren über dem Dorf, Geschenke fallen in die Kamine | 73.5 |
| `polarlicht` | Winter | Nordlicht über Bergen und Hütte | 72.6 |
| `lebkuchen` | Winter | Lebkuchenhaus, Eiszapfen, Lebkuchenmann, Zuckerstangen | 74.0 |
| `zug` | Winter | Weihnachtszug mit Dampflok, Baum, Geschenken und Schneemann, „TUUT“ | 73.7 |
| `glocken` | Winter | schwingende Glocken, Noten, „KLING GLOECKCHEN …“ | 70.8 |
| `pinguine` | Winter | Pinguine mit Mützen, Bauchrutscher, Schneeball | 73.5 |
| `rentier` | Winter | Rentier mit leuchtender Nase | 73.7 |
| `schneeflocken` | Winter | wachsende, drehende Eiskristalle | 73.6 |
| `eislaufen` | Winter | Eisläufer auf dem See, Laternen, Lichterkette | 73.5 |
| `weihnachtsmarkt` | Winter | Buden, Karussell, Glühweinkessel, Leute | 73.1 |
| `lichterhaus` | Winter | Haus wird Licht für Licht geschmückt, Leucht-Rentier | 72.5 |
| `baum_schmuecken` | Winter | Lichterkette, Kugeln, Lametta, Stern, Geschenke | 73.3 |
| `schneeballschlacht` | Winter | Schneeballschlacht, Schneeengel | 67.4 |
| `rodeln` | Winter | Kinder rodeln und stapfen wieder hinauf | 73.1 |
| `futterhaus` | Winter | Meise, Rotkehlchen, Gimpel, Kohlmeise am Vogelhaus | 73.2 |
| `winterwald` | Winter | Reh und Fuchs im Winterwald | 72.9 |
| `bratapfel` | Winter | Bratapfel im Ofen, Kakao mit Sahne und Marshmallows | 73.2 |
| `stadt_schnee` | Winter | Stadt wird weiß, Fenster gehen an, Kirche, Baum | 73.5 |
| `skifahrer` | Winter | Skifahrer im Slalom, Sessellift fährt hinauf | 70.1 |
| `schneepflug` | Winter | Schneepflug räumt nachts die Straße | 73.4 |
| `schneekugel` | Winter | Schneekugel wird geschüttelt | 72.7 |
| `hundeschlitten` | Winter | Huskygespann zieht den Schlitten durch den Schnee | 73.6 |
| `eisbaer` | Winter | Eisbärin mit Jungem auf der Eisscholle | 65.4 |
| `iglu` | Winter | Iglu wird gebaut, drinnen geht das Licht an | 54.9 |
| `eule` | Winter | Schneeeule gleitet durch die Winternacht | 73.7 |
| `schneemann_bauen` | Winter | Kinder bauen einen Schneemann | 73.1 |
| `kuckucksuhr` | Winter | Schwarzwälder Kuckucksuhr | 70.8 |
| `schwibbogen` | Winter | Schwibbogen im Fenster, die Lichter gehen an | 72.5 |
| `nussknacker` | Winter | Nussknacker knackt Nüsse | 71.7 |
| `schwarzwald` | Winter | Winter im Schwarzwald (mit Schriftzug) | 73.5 |
| `katze_baum` | Winter | Katze spielt mit dem Christbaum | 71.1 |
| `pyramide` | Winter | Weihnachtspyramide dreht sich im Kerzenschein | 71.5 |
| `raeuchermann` | Winter | Räuchermännchen pafft Rauchkringel | 73.8 |
| `gluecksschwein` | Silvester | Glücksschwein tanzt im Konfetti | 70.6 |
| `rakete` | Silvester | Raketen starten aus der Flasche | 53.9 |
| `kirchturm` | Silvester | Kirchturmuhr schlägt Mitternacht | 72.3 |
| `wunderkerzen` | Silvester | Wunderkerzen zeichnen in die Nacht | 57.4 |
| `weihnachtsmann_kamin` | Winter | Weihnachtsmann steckt im Schornstein fest | 70.2 |
| `kirschtorte` | Winter | Schwarzwälder Kirschtorte | 54.4 |
| `hermelin` | Winter | Hermelin im Schnee | 55.7 |
| `muehle` | Winter | Schwarzwaldmühle im Winter | 73.9 |
| `holzfaeller` | Winter | Holzfäller und Flößer im Schwarzwald | 73.9 |
| `pistenraupe` | Winter | Pistenraupe präpariert nachts den Hang | 69.7 |
| `wasserfall` | Winter | Wasserfall im Winter | 73.6 |
| `eishockey` | Winter | Eishockey auf dem Dorfteich | 72.7 |
| `kerze` | Winter | Kerzenlicht | 71.5 |
| `bescherung` | Weihnachten | Bescherung | 71.9 |
| `festessen` | Weihnachten | Weihnachtliches Festessen | 71.7 |
| `christmette` | Weihnachten | Zur Christmette | 72.6 |
| `wachsgiessen` | Silvester | Wachsgießen an Silvester | 53.9 |
| `spaziergang` | Silvester | Winterspaziergang zwischen den Jahren | 72.8 |
| `raclette` | Silvester | Raclette-Abend | 73.3 |
| `weihnachtsmann_rentier` | Winter | Weihnachtsmann und Rentier (50 Bilder) | 9.0 |
| `auspacken` | Geschenke | Geschenk auspacken: Teddy, Spielzeugzug, Stern | 47.7 |
| `werkstatt` | Geschenke | Wichtel am Fließband, Stempel | 71.5 |
| `geschenkeberg` | Geschenke | Pakete stapeln sich unter dem Baum | 70.1 |
| `wunschzettel` | Geschenke | Briefe fliegen zum Nordpol-Briefkasten | 70.5 |
| `plaetzchen` | Geschenke | Plätzchen ausrollen, ausstechen, backen, verzieren | 68.9 |
| `advent1` | Advent | Adventskranz 1. Advent: Kerzen fallen ein, eine wird angezündet | 63.2 |
| `advent2` | Advent | Adventskranz 2. Advent (zwei Kerzen) | 67.7 |
| `advent3` | Advent | Adventskranz 3. Advent (drei Kerzen) | 69.3 |
| `advent4` | Advent | Adventskranz 4. Advent (vier Kerzen) | 65.9 |
| `adventskalender` | Advent | Türchen mit Tagen bis Heiligabend, Motiv, Laufschrift – täglich neu | 65.5 |
| `nikolaus` | Advent | Nikolaus winkt und füllt die Stiefel (6.12.) | 73.1 |
| `krippe` | Weihnachten | Stern von Bethlehem, Stall, drei Könige | 73.4 |
| `hirten` | Weihnachten | Hirten, Engel im Licht, Stern | 72.1 |
| `stille_nacht` | Weihnachten | Kind in der Krippe, Kerzen, „STILLE“ / „NACHT“ | 71.8 |
| `weihnacht_bunt` | Weihnachten | Tannen, „FROHE WEIHNACHTEN“, Geschenke, Lichterkette (ab 25.12.) | 66.1 |
| `hohoho` | Weihnachten | HO HO HO, Zuckerstangen-Rahmen, „FROHE WEIHNACHTEN“ (ab 25.12.) | 69.7 |
| `schneemann` | Weihnachten | Schneemann wird gebaut, Rotkehlchen, „FROHES FEST“ (ab 25.12.) | 72.8 |
| `feuerwerk` | Silvester | Feuerwerk über der Stadt, Jahreszahl aus Funken | 69.5 |
| `countdown` | Silvester | 10 … 0, „PROSIT NEUJAHR“ | 44.0 |
| `sekt` | Silvester | Korken knallt, Gläser stoßen an, „PROST“ | 44.0 |
| `gluecksbringer` | Silvester | Kleeblatt, Hufeisen, Glücksschwein, Schornsteinfeger, „VIEL GLÜCK“ | 71.9 |
| `jahreswechsel` | Silvester | alte Jahreszahl rollt auf die neue | 68.2 |
| `neujahr_2027` | Silvester | „ALLES GUTE“ / „FÜR“ / Jahreszahl mit Feuerwerk (31.12. um 0 Uhr) | 68.2 |
| `christkind` | Advent | Das Christkind kommt | 72.0 |
| `feuerzangenbowle` | Silvester | Feuerzangenbowle | 52.4 |
| `glasblaeser` | Winter | Schwarzwälder Glasbläser | 69.5 |
| `neujahrsbrezel` | Silvester | Neujahrsbrezel | 56.3 |
| `barbarazweig` | Advent | Barbarazweig blüht auf | 72.7 |
| `orgel` | Weihnachten | Kirchenorgel an Weihnachten | 71.4 |
| `krippenspiel` | Weihnachten | Krippenspiel der Kinder | 73.1 |
| `schornsteinfeger` | Silvester | Schornsteinfeger bringt Glück | 67.5 |
| `eichhoernchen` | Winter | Eichhörnchen sucht seine Nüsse | 49.7 |
| `rentier_flugschule` | Winter | Rentier-Flugschule | 70.5 |
| `wichtel_teig` | Advent | Wichtel im Plätzchenteig | 70.5 |
| `schneesturm` | Winter | Schwarzwaldhaus im Schneesturm | 72.9 |
| `christbaumkauf` | Advent | Christbaumkauf | 72.9 |
| `gluehwein` | Advent | Glühweinstand | 72.8 |
| `maronen` | Winter | Heiße Maronen | 73.1 |
| `postbote` | Advent | Der Postbote bringt Weihnachtspost | 72.4 |
| `strohsterne` | Advent | Strohsterne basteln | 51.7 |
| `igel` | Winter | Igel im Winterschlaf | 73.1 |
| `rotkehlchen` | Winter | Rotkehlchen im Schnee | 63.3 |
| `schneehase` | Winter | Schneehasen im Mondschein | 72.0 |
| `eisstock` | Winter | Eisstockschießen | 67.9 |
| `schneeschuh` | Winter | Schneeschuhwanderung zum Gipfel | 68.0 |
| `tischfeuerwerk` | Silvester | Tischfeuerwerk | 72.8 |
| `silvesterparty` | Silvester | Silvesterparty hinter dem Fenster | 73.4 |
| `windlichter` | Advent | Der Weg der Windlichter | 73.8 |
| `sternschnuppen` | Winter | Sternschnuppen über dem Winterwald | 69.4 |
| `nachtwaechter` | Winter | Der Nachtwächter macht seine Runde | 73.4 |
| `eiszapfen` | Winter | Eiszapfen in der Morgensonne | 71.4 |
| `schneeschippen` | Winter | Opa schippt Schnee und rutscht selbst | 66.0 |
| `pferdeschlitten` | Winter | Pferdeschlitten fährt durchs verschneite Dorf | 75.3 |
| `turmblasen` | Winter | Turmblasen über dem Weihnachtsmarkt | 75.5 |
| `christstollen` | Advent | Christstollen mit Butter und Puderzucker | 67.7 |
| `riesenrad` | Advent | Riesenrad auf dem Weihnachtsmarkt | 75.5 |
| `keksdieb` | Advent | Der Hund stibitzt ein Plätzchen | 72.5 |
| `rentierfutter` | Winter | Wichtel füttern die Rentiere | 72.8 |
| `schlitten_beladen` | Advent | Wichtel beladen den Schlitten | 70.6 |
| `skispringen` | Winter | Skispringen im Schwarzwald | 74.4 |
| `schneeburg` | Winter | Kinder bauen und verteidigen eine Schneeburg | 75.2 |
| `langlauf` | Winter | Langläufer in der Loipe, einer überholt | 74.8 |
| `futterkrippe` | Winter | Rehe an der Futterkrippe | 73.2 |
| `fuchs_mausen` | Winter | Fuchs beim Mäusesprung | 69.5 |
| `schwarzwaldbahn` | Winter | Schwarzwaldbahn: Dampfzug auf dem Viadukt | 75.0 |
| `uhrentraeger` | Winter | Uhrenträger wandert über den Berg | 75.2 |
| `spieluhr` | Advent | Spieluhr mit Drehteller wird aufgezogen | 72.4 |
| `modellbahn` | Advent | Spielzeug-Eisenbahn fährt um den Christbaum | 75.5 |
| `weihnachtskarte` | Advent | Kind schreibt eine Weihnachtskarte | 69.8 |
| `eisangeln` | Winter | Eisangler und die diebische Möwe | 71.0 |
| `robbe` | Winter | Robbenbaby am Eisloch | 61.1 |
| `lichterbaum` | Weihnachten | Der Christbaum leuchtet auf | 74.4 |
| `weihnachtsmann_schlaf` | Weihnachten | Der Weihnachtsmann schläft am Kamin | 74.9 |
| `brettspiel` | Silvester | Spieleabend: rausgeworfen! | 74.2 |
| `feuerwerk_tal` | Silvester | Silvester im Schwarzwaldtal | 75.5 |
| `baeckerei` | Winter | Die Dorfbäckerei öffnet | 70.9 |
| `flockenfaenger` | Winter | Kind fängt Schneeflocken mit der Zunge | 72.7 |
| `drehorgel` | Advent | Drehorgel auf dem Weihnachtsmarkt | 74.9 |
| `spekulatius` | Advent | Spekulatius aus dem Holzmodel | 57.7 |
| `geschenkband` | Advent | Wichtel verheddert sich im Geschenkband | 59.7 |
| `schlitten_test` | Winter | Wichtel testet den neuen Schlitten | 71.5 |
| `bobfahren` | Winter | Zweierbob im Eiskanal | 73.6 |
| `schneeengel` | Winter | Kind macht einen Schneeengel | 68.7 |
| `wildschweine` | Winter | Wildschweine wühlen nach Eicheln | 70.4 |
| `schneemaus` | Winter | Maus unter der Schneedecke | 65.7 |
| `kuhstall` | Winter | Melkzeit im Kuhstall | 75.0 |
| `schlepplift` | Winter | Schlepplift, einer fällt aus dem Bügel | 74.2 |
| `kranz_binden` | Advent | Hände binden den Adventskranz | 66.6 |
| `vorlesen` | Advent | Oma liest vor | 75.1 |
| `wal` | Winter | Wal zwischen Eisbergen | 71.7 |
| `engelchor` | Weihnachten | Engelchor in der Heiligen Nacht | 75.2 |
| `baumkerzen` | Weihnachten | Opa zündet die Baumkerzen an | 72.4 |
| `nachtrodeln` | Silvester | Nachtrodeln im Fackelschein | 72.9 |
| `sauna` | Silvester | Aus der Sauna in den Schnee | 71.4 |
| `geschenk_testen` | Silvester | Der Hund jagt das neue Rennauto | 65.9 |
| `raketenbatterie` | Silvester | Batteriefeuerwerk im Schnee | 58.2 |
| `glueckspilz` | Silvester | Glückspilz wächst aus dem Schnee | 59.2 |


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

## Tests

Ohne Bluetooth, u. a. gegen die Bytes aus dem App-Mitschnitt:

```bash
python3 -m unittest pi/test_matrix.py
```

## Lizenz

MIT, siehe [`LICENSE`](LICENSE). `pi/a2pl.py` stammt aus
[lambdafu/surplife](https://github.com/lambdafu/surplife) (ebenfalls MIT, vollständiger Lizenztext in [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md)).
Alle Animationen sind in diesem Projekt als Code gezeichnet, ohne fremde Bilder oder Schriftdateien.
