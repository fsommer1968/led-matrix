# led-matrix – Surplife LED matrix 64×16 without the app

🇩🇪 [Deutsche Fassung](README.md)

An alternative to the **Surplife app**: a Raspberry Pi uploads your own animations via Bluetooth
to a Surplife LED matrix (64×16 pixels, device name `IOTBT…`), rotates them on a schedule,
switches the display on and off by time of day and adapts the brightness to daylight. Around 260
hand-drawn (procedurally generated) Christmas, winter and New Year animations are included.

**Related projects** this builds on:

- [ge0rg/surplife-curtain](https://codeberg.org/ge0rg/surplife-curtain) – protocol of the
  Surplife LED curtain; this matrix speaks the same protocol.
- [lambdafu/surplife](https://github.com/lambdafu/surplife) – the "a2pl" image compression
  (`pi/a2pl.py` is taken from there, MIT license).
- [dsalaj/surplife-matrix-ble](https://github.com/dsalaj/surplife-matrix-ble) – control of the
  90×12 panels; the 64×16 matrix does not understand their upload commands, though.

Code comments and most identifiers are in German.

![Example](vorschau/kamin_64x16_vorschau.gif)

---

## Contents

1. [Features](#features)
2. [Hardware](#hardware)
3. [Quick start](#quick-start)
4. [How it works](#how-it-works)
5. [Configuration](#configuration)
6. [Rotation plan](#rotation-plan)
7. [Animations](#animations)
8. [Your own animations](#your-own-animations)
9. [Preparing the next season](#preparing-the-next-season)
10. [Matrix protocol](#matrix-protocol)
11. [Limits and pitfalls](#limits-and-pitfalls)
12. [Troubleshooting](#troubleshooting)
13. [Programs](#programs)
14. [Tests](#tests)
15. [License](#license)

---

## Features

- **Upload without the app** – GIF (64×16) → matrix. The matrix stores the animation and plays it
  by itself, even after a power cut.
- **Watchdog service** (`matrix-waechter`) – looks for the matrix every 30 s and uploads only when
  something changed (animation, speed, brightness); retries with growing pauses on errors.
- **Scheduled rotation** – animations in phases (before Advent, Advent weeks, Christmas, New
  Year's Eve), a change every 15 minutes; a planner places animations only at times the matrix is
  on. Animations run as little stories one after another (e.g. "Christmas market", "Animals in the
  winter forest", "New Year's Eve"; `GESCHICHTEN` in `pi/plan_erzeugen.py`). A phase can start to the second (New Year greeting just before midnight).
- **On/off schedule** – mornings and from half an hour before sunset (computed for your
  location), extra windows (New Year's Eve until 1 am) and an end of season. Switched via an
  **optional smart plug** or, without a plug, **via Bluetooth** (display on/off).
- **Daylight brightness** – bright between sunrise and shortly after sunset, dimmed otherwise.
- **Advent calendar** – regenerated every night ("NOCH 31 TAGE BIS WEIHNACHTEN" = 31 days to go).
- **Dates and year numbers computed automatically** – Advent Sundays, New Year's Eve, the greeting
  with the right year.
- **Pre-compressed cache** – an upload is then just connect + transfer (15–40 s depending on size).
- **Demo mode** – many animations in a row over a single connection.

## Hardware

| Part | Notes |
|---|---|
| Surplife LED matrix 64×16 | Bluetooth name `IOTBT…`, control box with a button |
| Raspberry Pi | tested: Pi 4 with Raspberry Pi OS (Debian 12), BlueZ, Python 3.11 |
| Smart plug (**optional**) | switchable via HTTP: `GET http://<ip>/ein` (on) and `/aus` (off); its start page contains a line `PIN Status : … ein|aus` |

**Bluetooth reception** – on the Pi 4, Wi-Fi and Bluetooth share chip and antenna:

- Put Wi-Fi on **5 GHz** (on 2.4 GHz connecting failed dozens of times):
  `nmcli con modify <connection> 802-11-wireless.band a`
- The antenna sits on the board edge next to the USB-C port – turn that edge towards the matrix
  or its control box (6 dB better in our test). Keep it away from metal.
- Aim for a signal better than about −90 dBm; −85 dBm and better is comfortable.

## Quick start

1. Install Raspberry Pi OS, enable SSH, preferably 5 GHz Wi-Fi.
2. Copy the repository to the Pi and install:
   ```bash
   git clone https://github.com/<account>/led-matrix.git
   cd led-matrix/pi && sudo ./installieren.sh
   ```
   The script updates packages, creates `/opt/matrix` with a Python environment (bleak, Pillow),
   installs programs, animations and systemd services, generates the Advent calendar and scans
   for the matrix. Log: `/opt/matrix/einrichtung.log`.
3. **Close the Surplife app** – the matrix accepts only one connection.
4. Adjust settings: `sudo nano /etc/default/matrix-waechter` (at least your location, see
   [Configuration](#configuration); the plug only if you have one).
5. Test upload:
   ```bash
   cd /opt/matrix && .venv/bin/python matrix_upload.py gifs/schneemann_64x16.gif
   ```
6. Enable the services:
   ```bash
   sudo systemctl enable --now matrix-waechter
   sudo systemctl enable --now matrix-zeitplan.timer   # only needed with a smart plug
   ```
   Follow the log: `journalctl -u matrix-waechter -f`

## How it works

```
            every 30 s                   on change
 Watchdog ──────────────► find matrix ──────────────► connect → upload → remember
    │                         │
    │  plan: which GIF?       │  without plug: display on/off by schedule (Bluetooth)
    │  brightness: day/night  │
    ▼                         ▼
 /etc/default/matrix-waechter      /var/lib/matrix-waechter/stand (what is stored)

 Schedule timer (every minute, only with a plug): target state → plug on/off
 Advent calendar timer (00:05): generate and compress today's calendar
```

- The **state file** (`/var/lib/matrix-waechter/stand`) holds the matrix name, a checksum of the
  GIF, speed and brightness. If the target differs, it uploads – otherwise not. The matrix memory
  is written only on real changes.
- **Restart via the plug** (if present): after three failed uploads in a row, the watchdog cuts
  power for 10 s, at most once every 15 minutes.
- **Phase start** with seconds: the watchdog wakes up early, finds the matrix and waits for the
  exact second before uploading.

## Configuration

Almost everything lives in `/etc/default/matrix-waechter` (template: `pi/matrix-waechter.default`).
After changes:

- **Schedule values** (`MATRIX_ZEITPLAN_…`, location, end): the schedule timer re-reads them every
  minute; still restart the watchdog so the Bluetooth switching picks them up.
- **Everything else**: `sudo systemctl restart matrix-waechter`.

| What | Variable(s) | Example / meaning |
|---|---|---|
| Matrix name | `MATRIX_NAME` | `IOTBT1A2`; empty = first matrix found |
| **Morning hours** | `MATRIX_ZEITPLAN_MORGEN` | `06:30-08:30`; empty = off in the morning |
| **Evening hours** | `MATRIX_ZEITPLAN_ABEND_VOR`, `MATRIX_ZEITPLAN_ABEND_BIS` | `30` (minutes before sunset) until `21:30`; empty `ABEND_BIS` = off in the evening |
| Special days | `MATRIX_ZEITPLAN_EXTRA` | `2026-12-31T21:30/2027-01-01T01:00` – additionally on; separate several with spaces |
| End of season | `MATRIX_ENDE` | `2027-01-01 01:00` – afterwards the display stays off and the watchdog idles |
| **Location** | `MATRIX_BREITE`, `MATRIX_LAENGE`, `MATRIX_ZEITZONE` | latitude/longitude in degrees, e.g. `47.995` / `7.849`, `Europe/Berlin` |
| Daylight brightness | `MATRIX_HELL_TAG`, `MATRIX_HELL_NACHT`, `MATRIX_HELL_NACH_UNTERGANG` | `100` / `67` / `30` (minutes after sunset it dims) |
| Fixed brightness | `MATRIX_HELL` | `67` – used when `MATRIX_HELL_TAG` is empty |
| Speed | `MATRIX_TEMPO` | `75` (1–75, the app's value) |
| Smart plug (optional) | `MATRIX_STECKDOSE` | `http://192.0.2.10`; empty = none (then Bluetooth switching) |
| Restart via plug | `MATRIX_NEUSTART_NACH`, `MATRIX_AUS_SEKUNDEN`, `MATRIX_NEUSTART_ABSTAND` | `3` failures, `10` s off, at most every `900` s |
| Size limit | `MATRIX_MAX_BYTES` | `78000` – larger animations are not uploaded (see [Limits](#limits-and-pitfalls)) |
| Pipelining | `MATRIX_FENSTER` | `3` – frames sent before the first one is acknowledged (1–4; 1 = one at a time). Undo instantly without restart: `echo 1 > /var/lib/matrix-waechter/fenster` |
| Page in between | `MATRIX_HINWEIS`, `MATRIX_HINWEIS_ALLE`, `MATRIX_HINWEIS_DAUER` | empty = off; otherwise the name of a GIF shown every `30` min for `120` s (e.g. scrolling text with the phone number for [requests](pi/WUNSCH.md)) |
| Scanning | `MATRIX_SCAN_ABSTAND`, `MATRIX_PAUSE_MAX` | `30` s between scans, up to `600` s after errors |
| Rotation plan | `MATRIX_GIF_WECHSEL`, `MATRIX_GIFS…` | generated by the planner, see [Rotation plan](#rotation-plan) |

**Check the schedule** (sun times, on-times and brightness for the next days):

```bash
set -a; . /etc/default/matrix-waechter; set +a
python3 /opt/matrix/matrix_zeitplan.py plan 7
```

**Examples**

- On longer in the evening, until 22:30: `MATRIX_ZEITPLAN_ABEND_BIS=22:30`
- Not at all in the morning: `MATRIX_ZEITPLAN_MORGEN=`
- Always full brightness: `MATRIX_HELL_TAG=` and `MATRIX_HELL=100`
- New Year's Eve until 2 am: `MATRIX_ZEITPLAN_EXTRA="2026-12-31T21:30/2027-01-01T02:00"` and
  `MATRIX_ENDE="2027-01-01 02:00"`

If you change the operating hours a lot, also regenerate the [rotation plan](#rotation-plan) – it
places animations only at times the matrix is on.

### Without a smart plug

The plug is **optional**. Without it (`MATRIX_STECKDOSE=` empty):

- Uploading, rotation and brightness work the same.
- The watchdog switches the **display via Bluetooth** on the same schedule (`71 23` / `71 24`).
  The animation stays stored, only the LEDs go dark. As connecting already switches the display on,
  it switches it off again after an upload outside operating hours. Manually:
  `matrix_anzeige.py an|aus` (stop the watchdog first).
- Only the power restart for a hung matrix is missing.
- `matrix-zeitplan.timer` is not needed (it does nothing without a plug).

## Rotation plan

`pi/plan_erzeugen.py` decides which animation runs when:

- one slot per quarter of an hour, phases with their own start:
  1. one week before the first Advent Sunday – general winter animations,
  2. to 5. four Advent weeks – each with the matching Advent wreath (Sunday morning and every full
     hour on Sunday evening, Wednesday and Friday 6 pm), Advent calendar daily at 5 pm, St Nicholas
     on 6 December,
  6. from 25 December – animations with Christmas greetings,
  7. from 27 December – New Year and winter animations in turn,
  8. on 31 December – only New Year's Eve (fireworks at 11 pm, countdown at 11:30 pm),
  9. on 31 December at 23:59:18 – New Year greeting, timed to the second so it runs at midnight;
- animations only on slots where the matrix is on; never twice in a row;
- Advent Sundays, New Year's Eve, end of season and extra window are computed from the year.

```bash
python3 pi/plan_erzeugen.py            # writes the plan into pi/matrix-waechter.default
python3 pi/plan_erzeugen.py --zeigen   # shows what runs when
```

Then replace the lines `MATRIX_GIF_WECHSEL`, `MATRIX_GIFS…`, `MATRIX_ZEITPLAN_EXTRA` and
`MATRIX_ENDE` in `/etc/default/matrix-waechter` and restart the watchdog. Lists, fixed slots and
the interval are at the top of `plan_erzeugen.py` (`ALLGEMEIN`, `ADVENT_EXTRA`, `WEIHNACHTEN`,
`SILVESTER`, `fest()`, `SCHRITT`).

## Animations

All 64×16, 255 frames each, at most 76 KB compressed; 8× enlarged previews in `vorschau/` (click a name to see it). Short overview of all GIFs: [`gifs/README.md`](gifs/README.md).

| Animation | Group | Content | KB |
|---|---|---|---|
| [`kamin`](vorschau/kamin_64x16_vorschau.gif) | Winter | fireplace, stockings, snowy window, tree | 71.7 |
| [`schlittenflug`](vorschau/schlittenflug_64x16_vorschau.gif) | Winter | Santa's sleigh over the village, presents drop into chimneys | 73.5 |
| [`polarlicht`](vorschau/polarlicht_64x16_vorschau.gif) | Winter | northern lights over mountains and a cabin | 72.6 |
| [`lebkuchen`](vorschau/lebkuchen_64x16_vorschau.gif) | Winter | gingerbread house, icicle, gingerbread man, candy canes | 74.0 |
| [`zug`](vorschau/zug_64x16_vorschau.gif) | Winter | Christmas train with steam engine, tree, presents and snowman | 73.7 |
| [`glocken`](vorschau/glocken_64x16_vorschau.gif) | Winter | swinging bells, notes, “KLING” and “KLANG” in time | 74.2 |
| [`pinguine`](vorschau/pinguine_64x16_vorschau.gif) | Winter | penguins with hats, belly slide, snowball | 73.5 |
| [`rentier`](vorschau/rentier_64x16_vorschau.gif) | Winter | reindeer with glowing nose | 73.7 |
| [`schneeflocken`](vorschau/schneeflocken_64x16_vorschau.gif) | Winter | growing, rotating ice crystals | 73.6 |
| [`eislaufen`](vorschau/eislaufen_64x16_vorschau.gif) | Winter | ice skaters, lanterns, fairy lights | 73.5 |
| [`weihnachtsmarkt`](vorschau/weihnachtsmarkt_64x16_vorschau.gif) | Winter | market stalls, carousel, mulled wine, people | 73.1 |
| [`lichterhaus`](vorschau/lichterhaus_64x16_vorschau.gif) | Winter | house decorated light by light, light-up reindeer | 72.5 |
| [`baum_schmuecken`](vorschau/baum_schmuecken_64x16_vorschau.gif) | Winter | tree gets lights, baubles, tinsel, star | 73.3 |
| [`schneeballschlacht`](vorschau/schneeballschlacht_64x16_vorschau.gif) | Winter | snowball fight, snow angels | 67.4 |
| [`rodeln`](vorschau/rodeln_64x16_vorschau.gif) | Winter | children sledding | 73.1 |
| [`futterhaus`](vorschau/futterhaus_64x16_vorschau.gif) | Winter | birds at the feeder | 73.2 |
| [`winterwald`](vorschau/winterwald_64x16_vorschau.gif) | Winter | deer and fox in the winter forest | 72.9 |
| [`bratapfel`](vorschau/bratapfel_64x16_vorschau.gif) | Winter | baked apple, cocoa with cream and marshmallows | 73.2 |
| [`stadt_schnee`](vorschau/stadt_schnee_64x16_vorschau.gif) | Winter | town turns white, windows light up | 73.5 |
| [`skifahrer`](vorschau/skifahrer_64x16_vorschau.gif) | Winter | skier in a slalom, chairlift going up | 70.1 |
| [`schneepflug`](vorschau/schneepflug_64x16_vorschau.gif) | Winter | snowplough clears the street at night | 73.4 |
| [`schneekugel`](vorschau/schneekugel_64x16_vorschau.gif) | Winter | snow globe being shaken | 72.7 |
| [`hundeschlitten`](vorschau/hundeschlitten_64x16_vorschau.gif) | Winter | husky team pulls the sled through the snow | 73.6 |
| [`eisbaer`](vorschau/eisbaer_64x16_vorschau.gif) | Winter | polar bear mother and cub on an ice floe | 65.4 |
| [`iglu`](vorschau/iglu_64x16_vorschau.gif) | Winter | igloo is built, the light goes on inside | 54.9 |
| [`eule`](vorschau/eule_64x16_vorschau.gif) | Winter | snowy owl glides through the winter night | 73.7 |
| [`schneemann_bauen`](vorschau/schneemann_bauen_64x16_vorschau.gif) | Winter | children build a snowman | 73.1 |
| [`kuckucksuhr`](vorschau/kuckucksuhr_64x16_vorschau.gif) | Winter | Black Forest cuckoo clock | 70.8 |
| [`schwibbogen`](vorschau/schwibbogen_64x16_vorschau.gif) | Winter | candle arch in the window, the lights come on | 72.5 |
| [`nussknacker`](vorschau/nussknacker_64x16_vorschau.gif) | Winter | nutcracker cracks nuts | 71.7 |
| [`schwarzwald`](vorschau/schwarzwald_64x16_vorschau.gif) | Winter | winter in the Black Forest (with lettering) | 73.5 |
| [`katze_baum`](vorschau/katze_baum_64x16_vorschau.gif) | Winter | cat plays with the Christmas tree | 71.1 |
| [`pyramide`](vorschau/pyramide_64x16_vorschau.gif) | Winter | Christmas pyramid turning in candlelight | 71.5 |
| [`raeuchermann`](vorschau/raeuchermann_64x16_vorschau.gif) | Winter | incense smoker puffs smoke rings | 73.8 |
| [`gluecksschwein`](vorschau/gluecksschwein_64x16_vorschau.gif) | New Year's Eve | lucky pig dances in the confetti | 70.6 |
| [`rakete`](vorschau/rakete_64x16_vorschau.gif) | New Year's Eve | rockets launch from bottles | 53.9 |
| [`kirchturm`](vorschau/kirchturm_64x16_vorschau.gif) | New Year's Eve | church clock strikes midnight | 72.3 |
| [`wunderkerzen`](vorschau/wunderkerzen_64x16_vorschau.gif) | New Year's Eve | sparklers draw in the night | 57.4 |
| [`weihnachtsmann_kamin`](vorschau/weihnachtsmann_kamin_64x16_vorschau.gif) | Winter | Santa stuck in the chimney | 70.2 |
| [`kirschtorte`](vorschau/kirschtorte_64x16_vorschau.gif) | Winter | Black Forest cake | 54.4 |
| [`hermelin`](vorschau/hermelin_64x16_vorschau.gif) | Winter | the stoat and the fox | 58.0 |
| [`muehle`](vorschau/muehle_64x16_vorschau.gif) | Winter | Black Forest mill in winter | 73.9 |
| [`holzfaeller`](vorschau/holzfaeller_64x16_vorschau.gif) | Winter | lumberjack and rafter in the Black Forest | 73.9 |
| [`pistenraupe`](vorschau/pistenraupe_64x16_vorschau.gif) | Winter | snow groomer at night | 69.7 |
| [`wasserfall`](vorschau/wasserfall_64x16_vorschau.gif) | Winter | waterfall in winter | 73.6 |
| [`eishockey`](vorschau/eishockey_64x16_vorschau.gif) | Winter | ice hockey on the village pond | 72.7 |
| [`kerze`](vorschau/kerze_64x16_vorschau.gif) | Winter | candlelight | 71.5 |
| [`bescherung`](vorschau/bescherung_64x16_vorschau.gif) | Christmas | Christmas gift-giving | 71.9 |
| [`festessen`](vorschau/festessen_64x16_vorschau.gif) | Christmas | Christmas dinner | 71.7 |
| [`christmette`](vorschau/christmette_64x16_vorschau.gif) | Christmas | to midnight mass | 72.6 |
| [`wachsgiessen`](vorschau/wachsgiessen_64x16_vorschau.gif) | New Year's Eve | wax pouring on New Year's Eve | 53.9 |
| [`spaziergang`](vorschau/spaziergang_64x16_vorschau.gif) | New Year's Eve | winter walk between the years | 72.8 |
| [`raclette`](vorschau/raclette_64x16_vorschau.gif) | New Year's Eve | raclette evening | 73.3 |
| [`weihnachtsmann_rentier`](vorschau/weihnachtsmann_rentier_64x16_vorschau.gif) | Winter | Santa and reindeer: the stolen hat | 55.3 |
| [`auspacken`](vorschau/auspacken_64x16_vorschau.gif) | Presents | unwrapping a present: teddy, toy train, star | 47.7 |
| [`werkstatt`](vorschau/werkstatt_64x16_vorschau.gif) | Presents | elves at the conveyor belt | 71.5 |
| [`geschenkeberg`](vorschau/geschenkeberg_64x16_vorschau.gif) | Presents | presents pile up under the tree | 70.1 |
| [`wunschzettel`](vorschau/wunschzettel_64x16_vorschau.gif) | Presents | wish letters fly to the North Pole mailbox | 70.5 |
| [`plaetzchen`](vorschau/plaetzchen_64x16_vorschau.gif) | Presents | baking and decorating cookies | 68.9 |
| [`advent1`](vorschau/advent1_64x16_vorschau.gif) | Advent | Advent wreath, week 1 | 63.2 |
| [`advent2`](vorschau/advent2_64x16_vorschau.gif) | Advent | Advent wreath, week 2 | 67.7 |
| [`advent3`](vorschau/advent3_64x16_vorschau.gif) | Advent | Advent wreath, week 3 | 69.3 |
| [`advent4`](vorschau/advent4_64x16_vorschau.gif) | Advent | Advent wreath, week 4 | 65.9 |
| [`adventskalender`](vorschau/adventskalender_64x16_vorschau.gif) | Advent | calendar door with days until Christmas Eve – regenerated daily | 65.5 |
| [`nikolaus`](vorschau/nikolaus_64x16_vorschau.gif) | Advent | St Nicholas fills the boots (6 Dec) | 73.1 |
| [`krippe`](vorschau/krippe_64x16_vorschau.gif) | Christmas | star of Bethlehem, stable, three kings | 73.4 |
| [`hirten`](vorschau/hirten_64x16_vorschau.gif) | Christmas | shepherds, angel, star | 72.1 |
| [`stille_nacht`](vorschau/stille_nacht_64x16_vorschau.gif) | Christmas | child in the manger, candles | 71.8 |
| [`weihnacht_bunt`](vorschau/weihnacht_bunt_64x16_vorschau.gif) | Christmas | trees, Christmas greeting, presents (from 25 Dec) | 66.1 |
| [`hohoho`](vorschau/hohoho_64x16_vorschau.gif) | Christmas | HO HO HO, candy-cane frame (from 25 Dec) | 69.7 |
| [`schneemann`](vorschau/schneemann_64x16_vorschau.gif) | Christmas | snowman is built, robin, greeting (from 25 Dec) | 72.8 |
| [`feuerwerk`](vorschau/feuerwerk_64x16_vorschau.gif) | New Year's Eve | fireworks over the town, year made of sparks | 69.5 |
| [`countdown`](vorschau/countdown_64x16_vorschau.gif) | New Year's Eve | countdown 10 … 0, Happy New Year | 44.0 |
| [`sekt`](vorschau/sekt_64x16_vorschau.gif) | New Year's Eve | cork pops, glasses clink | 44.0 |
| [`gluecksbringer`](vorschau/gluecksbringer_64x16_vorschau.gif) | New Year's Eve | lucky charms | 71.9 |
| [`jahreswechsel`](vorschau/jahreswechsel_64x16_vorschau.gif) | New Year's Eve | old year rolls over to the new one | 68.2 |
| [`neujahr_2027`](vorschau/neujahr_2027_64x16_vorschau.gif) | New Year's Eve | New Year greeting with fireworks (at midnight) | 68.2 |
| [`christkind`](vorschau/christkind_64x16_vorschau.gif) | Advent | the Christkind rings its bell over the village | 72.0 |
| [`feuerzangenbowle`](vorschau/feuerzangenbowle_64x16_vorschau.gif) | New Year's Eve | flaming punch | 52.4 |
| [`glasblaeser`](vorschau/glasblaeser_64x16_vorschau.gif) | Winter | Black Forest glassblower | 69.5 |
| [`neujahrsbrezel`](vorschau/neujahrsbrezel_64x16_vorschau.gif) | New Year's Eve | New Year's pretzel | 56.3 |
| [`barbarazweig`](vorschau/barbarazweig_64x16_vorschau.gif) | Advent | cherry branch blossoms | 72.7 |
| [`orgel`](vorschau/orgel_64x16_vorschau.gif) | Christmas | church organ | 71.4 |
| [`krippenspiel`](vorschau/krippenspiel_64x16_vorschau.gif) | Christmas | children's nativity play | 73.1 |
| [`schornsteinfeger`](vorschau/schornsteinfeger_64x16_vorschau.gif) | New Year's Eve | chimney sweep brings luck | 67.5 |
| [`eichhoernchen`](vorschau/eichhoernchen_64x16_vorschau.gif) | Winter | squirrel looks for its nuts | 49.7 |
| [`rentier_flugschule`](vorschau/rentier_flugschule_64x16_vorschau.gif) | Winter | reindeer flight school | 70.5 |
| [`wichtel_teig`](vorschau/wichtel_teig_64x16_vorschau.gif) | Advent | elf falls into the cookie dough | 70.5 |
| [`schneesturm`](vorschau/schneesturm_64x16_vorschau.gif) | Winter | Black Forest house in a snowstorm | 72.9 |
| [`christbaumkauf`](vorschau/christbaumkauf_64x16_vorschau.gif) | Advent | buying the Christmas tree | 72.9 |
| [`gluehwein`](vorschau/gluehwein_64x16_vorschau.gif) | Advent | mulled wine stall | 72.8 |
| [`maronen`](vorschau/maronen_64x16_vorschau.gif) | Winter | roasted chestnuts | 73.1 |
| [`postbote`](vorschau/postbote_64x16_vorschau.gif) | Advent | the postman brings Christmas mail | 72.4 |
| [`strohsterne`](vorschau/strohsterne_64x16_vorschau.gif) | Advent | making straw stars | 51.7 |
| [`igel`](vorschau/igel_64x16_vorschau.gif) | Winter | hedgehog hibernating | 73.1 |
| [`rotkehlchen`](vorschau/rotkehlchen_64x16_vorschau.gif) | Winter | robin in the snow | 63.3 |
| [`schneehase`](vorschau/schneehase_64x16_vorschau.gif) | Winter | snow hares in the moonlight | 72.0 |
| [`eisstock`](vorschau/eisstock_64x16_vorschau.gif) | Winter | ice stock sport | 67.9 |
| [`schneeschuh`](vorschau/schneeschuh_64x16_vorschau.gif) | Winter | snowshoe hike to the summit | 68.0 |
| [`tischfeuerwerk`](vorschau/tischfeuerwerk_64x16_vorschau.gif) | New Year's Eve | table fireworks | 72.8 |
| [`silvesterparty`](vorschau/silvesterparty_64x16_vorschau.gif) | New Year's Eve | New Year's Eve party | 73.4 |
| [`windlichter`](vorschau/windlichter_64x16_vorschau.gif) | Advent | path of lanterns | 73.8 |
| [`sternschnuppen`](vorschau/sternschnuppen_64x16_vorschau.gif) | Winter | shooting stars over the winter forest | 69.4 |
| [`nachtwaechter`](vorschau/nachtwaechter_64x16_vorschau.gif) | Winter | the night watchman makes his rounds | 73.4 |
| [`eiszapfen`](vorschau/eiszapfen_64x16_vorschau.gif) | Winter | icicles in the morning sun | 71.4 |
| [`schneeschippen`](vorschau/schneeschippen_64x16_vorschau.gif) | Winter | grandpa shovels snow and slips himself | 66.0 |
| [`pferdeschlitten`](vorschau/pferdeschlitten_64x16_vorschau.gif) | Winter | horse-drawn sleigh through the snowy village | 75.3 |
| [`turmblasen`](vorschau/turmblasen_64x16_vorschau.gif) | Winter | brass band on the tower above the Christmas market | 75.5 |
| [`christstollen`](vorschau/christstollen_64x16_vorschau.gif) | Advent | Christmas stollen with butter and icing sugar | 67.7 |
| [`riesenrad`](vorschau/riesenrad_64x16_vorschau.gif) | Advent | Ferris wheel at the Christmas market | 75.5 |
| [`keksdieb`](vorschau/keksdieb_64x16_vorschau.gif) | Advent | the dog pinches a cookie | 72.5 |
| [`rentierfutter`](vorschau/rentierfutter_64x16_vorschau.gif) | Winter | elves feed the reindeer | 72.8 |
| [`schlitten_beladen`](vorschau/schlitten_beladen_64x16_vorschau.gif) | Advent | elves load the sleigh | 70.6 |
| [`skispringen`](vorschau/skispringen_64x16_vorschau.gif) | Winter | ski jumping in the Black Forest | 74.4 |
| [`schneeburg`](vorschau/schneeburg_64x16_vorschau.gif) | Winter | children build and defend a snow fort | 75.2 |
| [`langlauf`](vorschau/langlauf_64x16_vorschau.gif) | Winter | cross-country skiers, one overtakes | 74.8 |
| [`futterkrippe`](vorschau/futterkrippe_64x16_vorschau.gif) | Winter | deer at the feeding rack | 73.2 |
| [`fuchs_mausen`](vorschau/fuchs_mausen_64x16_vorschau.gif) | Winter | fox pouncing on a mouse | 69.5 |
| [`schwarzwaldbahn`](vorschau/schwarzwaldbahn_64x16_vorschau.gif) | Winter | Black Forest Railway: steam train on the viaduct | 75.0 |
| [`uhrentraeger`](vorschau/uhrentraeger_64x16_vorschau.gif) | Winter | Black Forest clock peddler crosses the hill | 75.2 |
| [`spieluhr`](vorschau/spieluhr_64x16_vorschau.gif) | Advent | music box with turntable is wound up | 72.4 |
| [`modellbahn`](vorschau/modellbahn_64x16_vorschau.gif) | Advent | toy train around the Christmas tree | 75.5 |
| [`weihnachtskarte`](vorschau/weihnachtskarte_64x16_vorschau.gif) | Advent | child writes a Christmas card | 69.8 |
| [`eisangeln`](vorschau/eisangeln_64x16_vorschau.gif) | Winter | ice fisherman and the thieving gull | 71.0 |
| [`robbe`](vorschau/robbe_64x16_vorschau.gif) | Winter | seal pup at the ice hole | 61.1 |
| [`lichterbaum`](vorschau/lichterbaum_64x16_vorschau.gif) | Christmas | the Christmas tree lights up | 74.4 |
| [`weihnachtsmann_schlaf`](vorschau/weihnachtsmann_schlaf_64x16_vorschau.gif) | Christmas | Santa dozes by the fireplace | 74.9 |
| [`brettspiel`](vorschau/brettspiel_64x16_vorschau.gif) | New Year's Eve | board game night: knocked out! | 74.2 |
| [`feuerwerk_tal`](vorschau/feuerwerk_tal_64x16_vorschau.gif) | New Year's Eve | New Year's Eve in a Black Forest valley | 75.5 |
| [`baeckerei`](vorschau/baeckerei_64x16_vorschau.gif) | Winter | the village bakery opens | 70.9 |
| [`flockenfaenger`](vorschau/flockenfaenger_64x16_vorschau.gif) | Winter | child catches snowflakes on the tongue | 72.7 |
| [`drehorgel`](vorschau/drehorgel_64x16_vorschau.gif) | Advent | barrel organ at the Christmas market | 74.9 |
| [`spekulatius`](vorschau/spekulatius_64x16_vorschau.gif) | Advent | spiced biscuits from the wooden mould | 57.7 |
| [`geschenkband`](vorschau/geschenkband_64x16_vorschau.gif) | Advent | elf gets tangled in the gift ribbon | 59.7 |
| [`schlitten_test`](vorschau/schlitten_test_64x16_vorschau.gif) | Winter | elf test-drives the new sleigh | 71.5 |
| [`bobfahren`](vorschau/bobfahren_64x16_vorschau.gif) | Winter | two-man bobsleigh in the ice channel | 73.6 |
| [`schneeengel`](vorschau/schneeengel_64x16_vorschau.gif) | Winter | child makes a snow angel | 68.7 |
| [`wildschweine`](vorschau/wildschweine_64x16_vorschau.gif) | Winter | wild boars root for acorns | 70.4 |
| [`schneemaus`](vorschau/schneemaus_64x16_vorschau.gif) | Winter | mouse under the snow | 65.7 |
| [`kuhstall`](vorschau/kuhstall_64x16_vorschau.gif) | Winter | milking time in the cowshed | 75.0 |
| [`schlepplift`](vorschau/schlepplift_64x16_vorschau.gif) | Winter | T-bar lift, one skier falls off | 74.2 |
| [`kranz_binden`](vorschau/kranz_binden_64x16_vorschau.gif) | Advent | hands make the Advent wreath | 66.6 |
| [`vorlesen`](vorschau/vorlesen_64x16_vorschau.gif) | Advent | grandma reads aloud | 75.1 |
| [`wal`](vorschau/wal_64x16_vorschau.gif) | Winter | whale between icebergs | 71.7 |
| [`engelchor`](vorschau/engelchor_64x16_vorschau.gif) | Christmas | choir of angels on the Holy Night | 75.2 |
| [`baumkerzen`](vorschau/baumkerzen_64x16_vorschau.gif) | Christmas | grandpa lights the tree candles | 72.4 |
| [`nachtrodeln`](vorschau/nachtrodeln_64x16_vorschau.gif) | New Year's Eve | night sledging by torchlight | 72.9 |
| [`sauna`](vorschau/sauna_64x16_vorschau.gif) | New Year's Eve | from the sauna into the snow | 71.4 |
| [`geschenk_testen`](vorschau/geschenk_testen_64x16_vorschau.gif) | New Year's Eve | the dog chases the new toy car | 65.9 |
| [`raketenbatterie`](vorschau/raketenbatterie_64x16_vorschau.gif) | New Year's Eve | fireworks battery in the snow | 58.2 |
| [`glueckspilz`](vorschau/glueckspilz_64x16_vorschau.gif) | New Year's Eve | lucky toadstool grows out of the snow | 59.2 |
| [`bollenhut`](vorschau/bollenhut_64x16_vorschau.gif) | Winter | woman in a Bollenhut walks to church | 73.8 |
| [`holzschnitzer`](vorschau/holzschnitzer_64x16_vorschau.gif) | Winter | woodcarver's cuckoo comes to life | 74.6 |
| [`auerhahn`](vorschau/auerhahn_64x16_vorschau.gif) | Winter | capercaillie displays at dawn | 75.4 |
| [`schwarzwaldhof`](vorschau/schwarzwaldhof_64x16_vorschau.gif) | Winter | Black Forest farm with snow-shovelling dog | 75.0 |
| [`feldbergturm`](vorschau/feldbergturm_64x16_vorschau.gif) | Winter | hikers reach the Feldberg tower | 73.9 |
| [`dachlawine`](vorschau/dachlawine_64x16_vorschau.gif) | Winter | roof avalanche turns a passer-by into a snowman | 69.3 |
| [`glatteis`](vorschau/glatteis_64x16_vorschau.gif) | Winter | slipping on black ice | 69.9 |
| [`lichterkette_entwirren`](vorschau/lichterkette_entwirren_64x16_vorschau.gif) | Advent | dad tangled in the fairy lights | 75.8 |
| [`lichterduell`](vorschau/lichterduell_64x16_vorschau.gif) | Advent | neighbours' Christmas-light duel | 75.3 |
| [`eisblumen`](vorschau/eisblumen_64x16_vorschau.gif) | Winter | frost flowers and a peephole | 74.7 |
| [`stiefel_putzen`](vorschau/stiefel_putzen_64x16_vorschau.gif) | Advent | boots for St Nicholas | 67.5 |
| [`plattenspieler`](vorschau/plattenspieler_64x16_vorschau.gif) | Advent | record player and dancing cat | 72.3 |
| [`kaminholz`](vorschau/kaminholz_64x16_vorschau.gif) | Winter | grandpa fetches firewood | 73.9 |
| [`kerzenziehen`](vorschau/kerzenziehen_64x16_vorschau.gif) | Advent | candle dipping at the market | 65.9 |
| [`gebrannte_mandeln`](vorschau/gebrannte_mandeln_64x16_vorschau.gif) | Advent | candied almonds | 75.6 |
| [`kinderkarussell`](vorschau/kinderkarussell_64x16_vorschau.gif) | Advent | children's carousel | 75.2 |
| [`kasperle`](vorschau/kasperle_64x16_vorschau.gif) | Advent | puppet theatre with a little dragon | 70.1 |
| [`lebkuchenherz`](vorschau/lebkuchenherz_64x16_vorschau.gif) | Advent | decorating a gingerbread heart | 73.6 |
| [`zimtsterne`](vorschau/zimtsterne_64x16_vorschau.gif) | Advent | cinnamon stars | 52.6 |
| [`lebkuchenhaus_bauen`](vorschau/lebkuchenhaus_bauen_64x16_vorschau.gif) | Advent | building a gingerbread house | 69.1 |
| [`vanillekipferl`](vorschau/vanillekipferl_64x16_vorschau.gif) | Advent | vanilla crescents in sugar | 73.7 |
| [`spielzeugband`](vorschau/spielzeugband_64x16_vorschau.gif) | Advent | toy machine on the conveyor | 75.3 |
| [`weihnachtsmann_anziehen`](vorschau/weihnachtsmann_anziehen_64x16_vorschau.gif) | Advent | Santa getting dressed | 62.9 |
| [`wichtelpost`](vorschau/wichtelpost_64x16_vorschau.gif) | Advent | elves sort the wish lists | 72.5 |
| [`sternkarte`](vorschau/sternkarte_64x16_vorschau.gif) | Advent | Santa plans the route by the stars | 71.7 |
| [`rentier_training`](vorschau/rentier_training_64x16_vorschau.gif) | Winter | reindeer warm-up | 71.8 |
| [`schlitten_ziehen`](vorschau/schlitten_ziehen_64x16_vorschau.gif) | Winter | dad pulls the sledge | 74.7 |
| [`schneetunnel`](vorschau/schneetunnel_64x16_vorschau.gif) | Winter | digging a snow tunnel | 50.2 |
| [`schlittschuh_lernen`](vorschau/schlittschuh_lernen_64x16_vorschau.gif) | Winter | learning to skate | 55.3 |
| [`po_rutscher`](vorschau/po_rutscher_64x16_vorschau.gif) | Winter | bum-sledge pile-up | 68.9 |
| [`gaemse`](vorschau/gaemse_64x16_vorschau.gif) | Winter | chamois on the rocks | 72.6 |
| [`hirsch`](vorschau/hirsch_64x16_vorschau.gif) | Winter | stag in the moonlight | 71.7 |
| [`eisvogel`](vorschau/eisvogel_64x16_vorschau.gif) | Winter | kingfisher at the ice hole | 66.1 |
| [`raben`](vorschau/raben_64x16_vorschau.gif) | Winter | ravens quarrel over a nut | 63.7 |
| [`dachs`](vorschau/dachs_64x16_vorschau.gif) | Winter | badger peeks out of its sett | 71.9 |
| [`eisbrecher`](vorschau/eisbrecher_64x16_vorschau.gif) | Winter | icebreaker | 75.4 |
| [`polarfuchs`](vorschau/polarfuchs_64x16_vorschau.gif) | Winter | arctic fox in a snowstorm | 56.7 |
| [`walross`](vorschau/walross_64x16_vorschau.gif) | Winter | walrus slides off the floe | 74.5 |
| [`rentierherde`](vorschau/rentierherde_64x16_vorschau.gif) | Winter | reindeer herd on the tundra | 75.7 |
| [`sternsinger`](vorschau/sternsinger_64x16_vorschau.gif) | New Year's Eve | carol singers going door to door | 75.5 |
| [`drei_koenige`](vorschau/drei_koenige_64x16_vorschau.gif) | New Year's Eve | three kings follow the star | 75.1 |
| [`hund_versteckt`](vorschau/hund_versteckt_64x16_vorschau.gif) | New Year's Eve | dog hides from the fireworks | 73.7 |
| [`berliner_senf`](vorschau/berliner_senf_64x16_vorschau.gif) | New Year's Eve | the mustard doughnut | 73.9 |
| [`konfetti`](vorschau/konfetti_64x16_vorschau.gif) | New Year's Eve | confetti cannon | 75.5 |
| [`neujahrsschwimmen`](vorschau/neujahrsschwimmen_64x16_vorschau.gif) | New Year's Eve | New Year's dip in the icy lake | 74.7 |
| [`christbaum_nadelt`](vorschau/christbaum_nadelt_64x16_vorschau.gif) | New Year's Eve | the tree drops its needles | 73.7 |
| [`fondue`](vorschau/fondue_64x16_vorschau.gif) | New Year's Eve | cheese fondue | 74.9 |
| [`puzzle`](vorschau/puzzle_64x16_vorschau.gif) | New Year's Eve | jigsaw and the missing piece | 73.2 |
| [`tauwetter`](vorschau/tauwetter_64x16_vorschau.gif) | Winter | thaw – an umbrella for the snowman | 69.8 |
| [`schneemann_frost`](vorschau/schneemann_frost_64x16_vorschau.gif) | Winter | night frost revives the snowman | 75.9 |
| [`trachtenkapelle`](vorschau/trachtenkapelle_64x16_vorschau.gif) | Winter | brass band in traditional dress | 74.0 |
| [`uhrmacher`](vorschau/uhrmacher_64x16_vorschau.gif) | Winter | clockmaker assembles a movement | 74.2 |
| [`hornschlitten`](vorschau/hornschlitten_64x16_vorschau.gif) | Winter | horn-sledge race | 71.7 |
| [`schinken_raeuchern`](vorschau/schinken_raeuchern_64x16_vorschau.gif) | Winter | smoking Black Forest ham | 74.9 |
| [`bergwacht`](vorschau/bergwacht_64x16_vorschau.gif) | Winter | mountain rescue with the Akja | 75.1 |
| [`thermalbad`](vorschau/thermalbad_64x16_vorschau.gif) | New Year's Eve | thermal pool in the snow | 74.8 |
| [`specht`](vorschau/specht_64x16_vorschau.gif) | Winter | woodpecker | 71.2 |
| [`fischotter`](vorschau/fischotter_64x16_vorschau.gif) | Winter | otters sliding | 73.8 |
| [`schwaene`](vorschau/schwaene_64x16_vorschau.gif) | Winter | swan on the ice | 73.4 |
| [`spatzenbad`](vorschau/spatzenbad_64x16_vorschau.gif) | Winter | sparrows bathing in snow | 73.2 |
| [`elch`](vorschau/elch_64x16_vorschau.gif) | Winter | elk in deep snow | 74.7 |
| [`orca`](vorschau/orca_64x16_vorschau.gif) | Winter | orcas and a penguin | 59.5 |
| [`schneemobil`](vorschau/schneemobil_64x16_vorschau.gif) | Winter | snowmobile | 75.4 |
| [`huskywelpen`](vorschau/huskywelpen_64x16_vorschau.gif) | Winter | husky puppies | 71.4 |
| [`schmied`](vorschau/schmied_64x16_vorschau.gif) | Advent | blacksmith at the market | 74.0 |
| [`flammkuchen`](vorschau/flammkuchen_64x16_vorschau.gif) | Advent | tarte flambée from the wood oven | 73.7 |
| [`bratwurststand`](vorschau/bratwurststand_64x16_vorschau.gif) | Advent | sausage stall and a waiting dog | 75.0 |
| [`zauberer`](vorschau/zauberer_64x16_vorschau.gif) | Advent | magician and rabbit | 72.1 |
| [`springerle`](vorschau/springerle_64x16_vorschau.gif) | Advent | Springerle cookies | 45.8 |
| [`linzer_augen`](vorschau/linzer_augen_64x16_vorschau.gif) | Advent | Linzer cookies with faces | 47.7 |
| [`teig_naschen`](vorschau/teig_naschen_64x16_vorschau.gif) | Advent | sneaking cookie dough | 75.7 |
| [`geschenkerutsche`](vorschau/geschenkerutsche_64x16_vorschau.gif) | Advent | parcel slide | 70.7 |
| [`schlitten_waschanlage`](vorschau/schlitten_waschanlage_64x16_vorschau.gif) | Advent | sleigh car wash | 73.0 |
| [`rentier_schmiede`](vorschau/rentier_schmiede_64x16_vorschau.gif) | Advent | new horseshoes for a reindeer | 73.4 |
| [`schneeballkanone`](vorschau/schneeballkanone_64x16_vorschau.gif) | Winter | snowball catapult | 75.6 |
| [`schneefrau`](vorschau/schneefrau_64x16_vorschau.gif) | Winter | a snow woman for the snowman | 74.1 |
| [`lupe_schneeflocke`](vorschau/lupe_schneeflocke_64x16_vorschau.gif) | Winter | snowflake under a magnifying glass | 74.4 |
| [`geschenke_verstecken`](vorschau/geschenke_verstecken_64x16_vorschau.gif) | Advent | hiding the presents | 74.8 |
| [`christbaumkugel_spiegel`](vorschau/christbaumkugel_spiegel_64x16_vorschau.gif) | Advent | reflection in a bauble | 74.3 |
| [`katze_im_karton`](vorschau/katze_im_karton_64x16_vorschau.gif) | Advent | cat in the box | 70.2 |
| [`glocke_bescherung`](vorschau/glocke_bescherung_64x16_vorschau.gif) | Christmas | the bell rings for presents | 75.1 |
| [`familie_singt`](vorschau/familie_singt_64x16_vorschau.gif) | Christmas | family singing by the tree | 75.3 |
| [`papierberg`](vorschau/papierberg_64x16_vorschau.gif) | Christmas | dad buried in wrapping paper | 75.7 |
| [`ochs_und_esel`](vorschau/ochs_und_esel_64x16_vorschau.gif) | Christmas | ox and donkey at the manger | 74.9 |
| [`hirtenfeuer`](vorschau/hirtenfeuer_64x16_vorschau.gif) | Christmas | shepherds' fire and the star | 75.1 |
| [`kinoabend`](vorschau/kinoabend_64x16_vorschau.gif) | New Year's Eve | movie night | 75.9 |
| [`reste_essen`](vorschau/reste_essen_64x16_vorschau.gif) | New Year's Eve | late-night leftovers | 66.2 |
| [`silvesterlauf`](vorschau/silvesterlauf_64x16_vorschau.gif) | New Year's Eve | New Year's Eve run | 74.5 |
| [`rakete_kippt`](vorschau/rakete_kippt_64x16_vorschau.gif) | New Year's Eve | the rocket tips over | 71.1 |
| [`mitternachtsglocke`](vorschau/mitternachtsglocke_64x16_vorschau.gif) | New Year's Eve | midnight bell | 74.9 |
| [`geschenke_vertauscht`](vorschau/geschenke_vertauscht_64x16_vorschau.gif) | Christmas | swapped christmas presents | 74.3 |
| [`oma_strickt`](vorschau/oma_strickt_64x16_vorschau.gif) | Advent | grandma knits a scarf | 74.1 |
| [`maus_lebkuchenhaus`](vorschau/maus_lebkuchenhaus_64x16_vorschau.gif) | Advent | mouse in gingerbread house | 68.6 |
| [`rentier_tankstelle`](vorschau/rentier_tankstelle_64x16_vorschau.gif) | Advent | reindeer refuel with carrots | 75.7 |
| [`troete`](vorschau/troete_64x16_vorschau.gif) | New Year's Eve | blower on the nose | 74.3 |
| [`luchs`](vorschau/luchs_64x16_vorschau.gif) | Winter | lynx and snow hare | 67.2 |
| [`lametta`](vorschau/lametta_64x16_vorschau.gif) | Christmas | too much tinsel | 74.7 |
| [`bausatz_puff`](vorschau/bausatz_puff_64x16_vorschau.gif) | Christmas | the kit goes poof | 74.3 |
| [`gedicht_aufsagen`](vorschau/gedicht_aufsagen_64x16_vorschau.gif) | Christmas | the christmas poem | 74.4 |
| [`opa_marschmusik`](vorschau/opa_marschmusik_64x16_vorschau.gif) | Christmas | grandpa plays marching music | 74.8 |
| [`riesenschneeball`](vorschau/riesenschneeball_64x16_vorschau.gif) | Winter | the giant snowball | 69.8 |
| [`koehler`](vorschau/koehler_64x16_vorschau.gif) | Winter | the charcoal burner | 74.4 |
| [`herbergssuche`](vorschau/herbergssuche_64x16_vorschau.gif) | Christmas | seeking shelter in bethlehem | 74.8 |
| [`weihnachtsmann_urlaub`](vorschau/weihnachtsmann_urlaub_64x16_vorschau.gif) | New Year's Eve | santa at the beach | 75.4 |
| [`szene_baumspitze`](vorschau/szene_baumspitze_64x16_vorschau.gif) | Christmas | the star goes on top of the tree | 61.2 |
| [`szene_drache`](vorschau/szene_drache_64x16_vorschau.gif) | Advent | the little dragon lights the candles | 55.6 |
| [`szene_eisbaerball`](vorschau/szene_eisbaerball_64x16_vorschau.gif) | Winter | careful, sleeping polar bear! | 75.2 |
| [`szene_eisenbahn`](vorschau/szene_eisenbahn_64x16_vorschau.gif) | Christmas | the present train | 72.5 |
| [`szene_glueckskleeblatt`](vorschau/szene_glueckskleeblatt_64x16_vorschau.gif) | New Year's Eve | it rains lucky clovers | 61.5 |
| [`szene_grosser_freund`](vorschau/szene_grosser_freund_64x16_vorschau.gif) | Christmas | the teddy protects the mouse | 70.8 |
| [`szene_herzrakete`](vorschau/szene_herzrakete_64x16_vorschau.gif) | New Year's Eve | the heart rocket | 58.1 |
| [`szene_rote_nase`](vorschau/szene_rote_nase_64x16_vorschau.gif) | Christmas | the red nose lights the way home | 74.0 |
| [`szene_rutschpartie`](vorschau/szene_rutschpartie_64x16_vorschau.gif) | Winter | penguin and polar bear slide across the ice | 61.6 |
| [`szene_schlittentausch`](vorschau/szene_schlittentausch_64x16_vorschau.gif) | Winter | now the dog does the pulling | 62.5 |
| [`szene_schneemann`](vorschau/szene_schneemann_64x16_vorschau.gif) | Winter | three snowballs become a snowman | 47.4 |
| [`szene_schneemann_wirft`](vorschau/szene_schneemann_wirft_64x16_vorschau.gif) | Winter | the snowman throws back | 68.7 |
| [`szene_schneemuetze`](vorschau/szene_schneemuetze_64x16_vorschau.gif) | Winter | the fox gets a snow cap | 71.9 |
| [`szene_schornstein`](vorschau/szene_schornstein_64x16_vorschau.gif) | Christmas | the chimney spits out the parcels | 49.6 |
| [`szene_sternenengel`](vorschau/szene_sternenengel_64x16_vorschau.gif) | Christmas | an angel lights the stars | 44.9 |
| [`szene_teddy`](vorschau/szene_teddy_64x16_vorschau.gif) | Christmas | what is wobbling in the present? | 67.5 |
| [`szene_treffer`](vorschau/szene_treffer_64x16_vorschau.gif) | Christmas | a snowball hits Santa | 62.3 |
| [`szene_ueberraschung`](vorschau/szene_ueberraschung_64x16_vorschau.gif) | Christmas | the barking present | 56.1 |
| [`szene_versteckt`](vorschau/szene_versteckt_64x16_vorschau.gif) | Winter | the hare hides from the fox | 52.4 |
| [`szene_angelglueck`](vorschau/szene_angelglueck_64x16_vorschau.gif) | Winter | a boot on the hook | 73.7 |
| [`szene_falscher_pinguin`](vorschau/szene_falscher_pinguin_64x16_vorschau.gif) | Winter | one of them doesn't belong | 65.7 |
| [`szene_halbes_plaetzchen`](vorschau/szene_halbes_plaetzchen_64x16_vorschau.gif) | Christmas | the shared cookie | 57.2 |
| [`szene_paket_verloren`](vorschau/szene_paket_verloren_64x16_vorschau.gif) | Christmas | the lost parcel | 48.3 |
| [`szene_punktlandung`](vorschau/szene_punktlandung_64x16_vorschau.gif) | Winter | the perfect landing | 73.7 |
| [`szene_raketenschwein`](vorschau/szene_raketenschwein_64x16_vorschau.gif) | New Year's Eve | the pig with the rocket | 47.7 |
| [`szene_schaefchen`](vorschau/szene_schaefchen_64x16_vorschau.gif) | Winter | counting sheep | 74.5 |
| [`szene_schatten`](vorschau/szene_schatten_64x16_vorschau.gif) | Winter | the big shadow | 46.3 |
| [`szene_verzaubert`](vorschau/szene_verzaubert_64x16_vorschau.gif) | Winter | the wizard transforms too much | 64.2 |
| [`szene_wer_jagt_wen`](vorschau/szene_wer_jagt_wen_64x16_vorschau.gif) | Winter | who is chasing whom? | 38.4 |
| [`wolf`](vorschau/wolf_64x16_vorschau.gif) | Winter | the wolf and the moon | 63.1 |
| [`sternenputzer`](vorschau/sternenputzer_64x16_vorschau.gif) | Advent | the star polisher | 65.2 |
| [`himmelsampel`](vorschau/himmelsampel_64x16_vorschau.gif) | Advent | red light in the sky | 61.4 |
| [`polonaise`](vorschau/polonaise_64x16_vorschau.gif) | New Year's Eve | the conga line | 61.9 |
| [`muetze_weg`](vorschau/muetze_weg_64x16_vorschau.gif) | Winter | the hat is gone | 58.7 |
| [`verflogen`](vorschau/verflogen_64x16_vorschau.gif) | Advent | santa got lost | 68.8 |
| [`hund_schneeball`](vorschau/hund_schneeball_64x16_vorschau.gif) | Winter | where is the snowball? | 53.0 |
| [`schaf_verirrt`](vorschau/schaf_verirrt_64x16_vorschau.gif) | Christmas | the lost sheep | 65.9 |
| [`wildgaense`](vorschau/wildgaense_64x16_vorschau.gif) | Winter | wild geese | 75.5 |
| [`geschenk_zu_gross`](vorschau/geschenk_zu_gross_64x16_vorschau.gif) | Advent | the present is too big | 60.5 |
| [`familienfoto`](vorschau/familienfoto_64x16_vorschau.gif) | Christmas | the family photo | 75.1 |
| [`maulwurf`](vorschau/maulwurf_64x16_vorschau.gif) | Winter | the mole is cold | 51.4 |
| [`eisberg`](vorschau/eisberg_64x16_vorschau.gif) | Winter | the surfer | 71.5 |
| [`laternenumzug`](vorschau/laternenumzug_64x16_vorschau.gif) | Winter | the lantern parade | 74.7 |
| [`baum_schief`](vorschau/baum_schief_64x16_vorschau.gif) | Advent | the tree is crooked | 66.2 |
| [`sack_loch`](vorschau/sack_loch_64x16_vorschau.gif) | Advent | a hole in the sack | 68.9 |
| [`spuren`](vorschau/spuren_64x16_vorschau.gif) | Winter | tracks in the snow | 52.9 |
| [`waschbaer`](vorschau/waschbaer_64x16_vorschau.gif) | Winter | the raccoon | 67.5 |
| [`yeti`](vorschau/yeti_64x16_vorschau.gif) | Winter | the shy yeti | 74.1 |
| [`stromausfall`](vorschau/stromausfall_64x16_vorschau.gif) | Advent | power cut | 74.7 |
| [`blockfloete`](vorschau/blockfloete_64x16_vorschau.gif) | Advent | the recorder | 73.8 |
| [`skikurs`](vorschau/skikurs_64x16_vorschau.gif) | Winter | the ski class | 61.1 |
| [`neujahrsjogger`](vorschau/neujahrsjogger_64x16_vorschau.gif) | New Year's Eve | a good resolution | 47.0 |
| [`holzruecken`](vorschau/holzruecken_64x16_vorschau.gif) | Winter | the logging horse | 73.8 |
| [`sterntaler`](vorschau/sterntaler_64x16_vorschau.gif) | Advent | the star money | 70.7 |
| [`schlittenschanze`](vorschau/schlittenschanze_64x16_vorschau.gif) | Winter | the sled jump | 73.9 |
| [`warten_aufs_christkind`](vorschau/warten_aufs_christkind_64x16_vorschau.gif) | Christmas | waiting at the window | 47.2 |
| [`katze_schnee`](vorschau/katze_schnee_64x16_vorschau.gif) | Winter | much too cold | 49.2 |
| [`losbude`](vorschau/losbude_64x16_vorschau.gif) | Advent | first prize! | 70.7 |
| [`mistelzweig`](vorschau/mistelzweig_64x16_vorschau.gif) | Advent | under the mistletoe | 68.8 |
| [`weihnachtsmann_waage`](vorschau/weihnachtsmann_waage_64x16_vorschau.gif) | Advent | on the scales | 72.7 |
| [`mehlwolke`](vorschau/mehlwolke_64x16_vorschau.gif) | Advent | achoo! | 57.6 |
| [`wichteltuer`](vorschau/wichteltuer_64x16_vorschau.gif) | Advent | the elf door | 65.3 |
| [`handschuh`](vorschau/handschuh_64x16_vorschau.gif) | Winter | a house of wool | 67.2 |
| [`roboter`](vorschau/roboter_64x16_vorschau.gif) | Christmas | batteries not included | 68.6 |
| [`malerwichtel`](vorschau/malerwichtel_64x16_vorschau.gif) | Advent | freshly painted | 57.3 |
| [`knallbonbon`](vorschau/knallbonbon_64x16_vorschau.gif) | New Year's Eve | the cracker | 55.2 |
| [`schneelaterne`](vorschau/schneelaterne_64x16_vorschau.gif) | Winter | the snow lantern | 68.4 |
| [`schneefraese`](vorschau/schneefraese_64x16_vorschau.gif) | Winter | the snow blower | 74.2 |
| [`bernhardiner`](vorschau/bernhardiner_64x16_vorschau.gif) | Winter | the St Bernard | 59.1 |
| [`heissluftballon`](vorschau/heissluftballon_64x16_vorschau.gif) | Winter | the hot-air balloon | 57.0 |
| [`leuchtturm`](vorschau/leuchtturm_64x16_vorschau.gif) | Winter | the lighthouse | 72.4 |
| [`kaminstruempfe`](vorschau/kaminstruempfe_64x16_vorschau.gif) | Advent | stockings by the fire | 67.2 |
| [`sternwarte`](vorschau/sternwarte_64x16_vorschau.gif) | Winter | the observatory | 75.7 |
| [`pirouette`](vorschau/pirouette_64x16_vorschau.gif) | Winter | the pirouette | 71.0 |
| [`snowboard`](vorschau/snowboard_64x16_vorschau.gif) | Winter | the big jump | 70.8 |
| [`rehe`](vorschau/rehe_64x16_vorschau.gif) | Winter | deer at the edge of the forest | 69.0 |
| [`meisenknoedel`](vorschau/meisenknoedel_64x16_vorschau.gif) | Winter | the suet ball | 75.4 |
| [`amaryllis`](vorschau/amaryllis_64x16_vorschau.gif) | Advent | the amaryllis | 57.9 |
| [`narwal`](vorschau/narwal_64x16_vorschau.gif) | Winter | the duel of the narwhals | 74.6 |
| [`zuckerwatte`](vorschau/zuckerwatte_64x16_vorschau.gif) | Advent | candyfloss | 66.7 |
| [`dominosteine`](vorschau/dominosteine_64x16_vorschau.gif) | Advent | the dominoes | 63.5 |
| [`kakao`](vorschau/kakao_64x16_vorschau.gif) | Advent | a bath in cocoa | 60.8 |
| [`weihnachtsmann_friseur`](vorschau/weihnachtsmann_friseur_64x16_vorschau.gif) | Advent | at the barber's | 68.8 |
| [`unter_dem_eis`](vorschau/unter_dem_eis_64x16_vorschau.gif) | Winter | under the ice | 57.2 |
| [`biber`](vorschau/biber_64x16_vorschau.gif) | Winter | the beaver | 73.1 |
| [`glockenspiel`](vorschau/glockenspiel_64x16_vorschau.gif) | Advent | the carillon | 72.8 |
| [`siebenschlaefer`](vorschau/siebenschlaefer_64x16_vorschau.gif) | Winter | the dormouse | 61.5 |
| [`auto_freikratzen`](vorschau/auto_freikratzen_64x16_vorschau.gif) | Winter | the wrong car | 67.7 |
| [`eisschnitzer`](vorschau/eisschnitzer_64x16_vorschau.gif) | Winter | the ice sculptor | 61.5 |
| [`fackelabfahrt`](vorschau/fackelabfahrt_64x16_vorschau.gif) | Winter | the torchlight descent | 63.0 |
| [`baumabholung`](vorschau/baumabholung_64x16_vorschau.gif) | New Year's Eve | tree collection | 55.4 |
| [`schaukelpferd`](vorschau/schaukelpferd_64x16_vorschau.gif) | Advent | the rocking horse | 53.8 |
| [`zinnsoldaten`](vorschau/zinnsoldaten_64x16_vorschau.gif) | Advent | the tin soldiers | 42.4 |
| [`polarstation`](vorschau/polarstation_64x16_vorschau.gif) | Winter | the polar station | 59.8 |
| [`eismaschine`](vorschau/eismaschine_64x16_vorschau.gif) | Winter | the ice resurfacer | 65.7 |
| [`frau_holle`](vorschau/frau_holle_64x16_vorschau.gif) | Winter | Mother Holle | 74.9 |
| [`teddy_naehen`](vorschau/teddy_naehen_64x16_vorschau.gif) | Advent | mending the teddy | 74.7 |
| [`sessellift`](vorschau/sessellift_64x16_vorschau.gif) | Winter | the chairlift | 67.8 |
| [`wetterhaeuschen`](vorschau/wetterhaeuschen_64x16_vorschau.gif) | Winter | the weather house | 75.4 |
| [`neujahrsmorgen`](vorschau/neujahrsmorgen_64x16_vorschau.gif) | New Year's Eve | New Year's morning | 70.1 |
| [`umtausch`](vorschau/umtausch_64x16_vorschau.gif) | New Year's Eve | the swap | 49.2 |
| [`fledermaus`](vorschau/fledermaus_64x16_vorschau.gif) | Winter | awake too early | 70.8 |
| [`crepes`](vorschau/crepes_64x16_vorschau.gif) | Advent | the flying crêpe | 67.3 |
| [`skiurlaub_stau`](vorschau/skiurlaub_stau_64x16_vorschau.gif) | New Year's Eve | the traffic jam | 75.4 |
| [`strassenbahn`](vorschau/strassenbahn_64x16_vorschau.gif) | Winter | the tram | 59.2 |
| [`schokobrunnen`](vorschau/schokobrunnen_64x16_vorschau.gif) | Advent | the chocolate fountain | 66.9 |
| [`bienenstock`](vorschau/bienenstock_64x16_vorschau.gif) | Winter | inside the beehive | 75.3 |
| [`dorfbrunnen`](vorschau/dorfbrunnen_64x16_vorschau.gif) | Winter | the frozen fountain | 63.6 |
| [`nebelmeer`](vorschau/nebelmeer_64x16_vorschau.gif) | Winter | the sea of fog | 64.0 |
| [`kachelofen`](vorschau/kachelofen_64x16_vorschau.gif) | Winter | by the tiled stove | 66.4 |
| [`schneegloeckchen`](vorschau/schneegloeckchen_64x16_vorschau.gif) | Winter | the snowdrop | 61.5 |
| [`himmelsbaeckerei`](vorschau/himmelsbaeckerei_64x16_vorschau.gif) | Advent | the heavenly bakery | 63.8 |
| [`berghuette`](vorschau/berghuette_64x16_vorschau.gif) | Winter | the mountain hut | 62.6 |
| [`puppenhaus`](vorschau/puppenhaus_64x16_vorschau.gif) | Christmas | the doll's house | 44.6 |
| [`spritzgebaeck`](vorschau/spritzgebaeck_64x16_vorschau.gif) | Advent | piped biscuits | 62.8 |
| [`eispalast`](vorschau/eispalast_64x16_vorschau.gif) | Winter | the ice palace | 50.2 |
| [`marder`](vorschau/marder_64x16_vorschau.gif) | Winter | the marten | 62.7 |
| [`eichelhaeher`](vorschau/eichelhaeher_64x16_vorschau.gif) | Winter | the jay | 60.0 |
| [`schaufenster`](vorschau/schaufenster_64x16_vorschau.gif) | Advent | at the shop window | 62.0 |
| [`duftorange`](vorschau/duftorange_64x16_vorschau.gif) | Advent | the pomander | 59.5 |
| [`zuckerstangen`](vorschau/zuckerstangen_64x16_vorschau.gif) | Advent | candy canes | 48.9 |
| [`dreikoenigskuchen`](vorschau/dreikoenigskuchen_64x16_vorschau.gif) | New Year's Eve | the king cake | 54.3 |
| [`waffeleisen`](vorschau/waffeleisen_64x16_vorschau.gif) | Advent | the waffle iron | 49.4 |
| [`schnapsbrenner`](vorschau/schnapsbrenner_64x16_vorschau.gif) | Winter | the distiller | 62.7 |
| [`altes_neues_jahr`](vorschau/altes_neues_jahr_64x16_vorschau.gif) | New Year's Eve | old year, new year | 65.2 |
| [`zwoelf_trauben`](vorschau/zwoelf_trauben_64x16_vorschau.gif) | New Year's Eve | twelve grapes | 74.7 |
| [`drohnenshow`](vorschau/drohnenshow_64x16_vorschau.gif) | New Year's Eve | the drone show | 57.8 |
| [`feuerwerk_all`](vorschau/feuerwerk_all_64x16_vorschau.gif) | New Year's Eve | fireworks from space | 73.8 |
| [`kater_kater`](vorschau/kater_kater_64x16_vorschau.gif) | New Year's Eve | the tomcat's hangover | 65.1 |
| [`fast_geschafft`](vorschau/fast_geschafft_64x16_vorschau.gif) | New Year's Eve | almost made it | 63.4 |
| [`vorsaetze`](vorschau/vorsaetze_64x16_vorschau.gif) | New Year's Eve | good resolutions | 44.7 |
| [`butler_tiger`](vorschau/butler_tiger_64x16_vorschau.gif) | New Year's Eve | the butler and the tiger skin | 44.5 |
| [`korken_mond`](vorschau/korken_mond_64x16_vorschau.gif) | New Year's Eve | cork to the moon | 70.0 |
| [`fotobox`](vorschau/fotobox_64x16_vorschau.gif) | New Year's Eve | the photo booth | 70.7 |
| [`walzer`](vorschau/walzer_64x16_vorschau.gif) | New Year's Eve | midnight waltz | 55.8 |
| [`karaoke`](vorschau/karaoke_64x16_vorschau.gif) | New Year's Eve | grandpa sings karaoke | 66.8 |
| [`glueckskeks`](vorschau/glueckskeks_64x16_vorschau.gif) | New Year's Eve | the fortune cookie | 74.1 |
| [`ballonregen`](vorschau/ballonregen_64x16_vorschau.gif) | New Year's Eve | balloon shower | 71.1 |
| [`zunge_laterne`](vorschau/zunge_laterne_64x16_vorschau.gif) | Winter | tongue on the lamp post | 56.2 |
| [`mammut`](vorschau/mammut_64x16_vorschau.gif) | Winter | the mammoth | 74.5 |
| [`endlos_schal`](vorschau/endlos_schal_64x16_vorschau.gif) | Winter | the endless scarf | 60.1 |
| [`bus_verschneit`](vorschau/bus_verschneit_64x16_vorschau.gif) | Winter | where is the bus? | 65.8 |
| [`thermometer`](vorschau/thermometer_64x16_vorschau.gif) | Winter | the shivering thermometer | 70.0 |
| [`schneekanone`](vorschau/schneekanone_64x16_vorschau.gif) | Winter | the snow cannon | 71.9 |
| [`biathlon`](vorschau/biathlon_64x16_vorschau.gif) | Winter | biathlon | 54.2 |
| [`eisklettern`](vorschau/eisklettern_64x16_vorschau.gif) | Winter | the frozen waterfall | 75.1 |
| [`eissegeln`](vorschau/eissegeln_64x16_vorschau.gif) | Winter | the ice yacht | 62.5 |
| [`skijoering`](vorschau/skijoering_64x16_vorschau.gif) | Winter | skijoring | 51.2 |
| [`gondel`](vorschau/gondel_64x16_vorschau.gif) | Winter | the cable car | 75.5 |
| [`lawinenhund`](vorschau/lawinenhund_64x16_vorschau.gif) | Winter | the avalanche dog | 63.5 |
| [`steinboecke`](vorschau/steinboecke_64x16_vorschau.gif) | Winter | the ibexes | 53.4 |
| [`murmeltiere`](vorschau/murmeltiere_64x16_vorschau.gif) | Winter | the marmots | 65.4 |
| [`schneeeule`](vorschau/schneeeule_64x16_vorschau.gif) | Winter | the snowy owl | 49.7 |
| [`alphorn`](vorschau/alphorn_64x16_vorschau.gif) | Winter | the alphorn | 75.3 |
| [`stromzaehler`](vorschau/stromzaehler_64x16_vorschau.gif) | Advent | The meter goes crazy | 72.7 |
| [`pv_schnee`](vorschau/pv_schnee_64x16_vorschau.gif) | Winter | Snow on the solar roof | 74.0 |
| [`geschenkpapier_zu_kurz`](vorschau/geschenkpapier_zu_kurz_64x16_vorschau.gif) | Advent | The wrapping paper is too short | 37.2 |
| [`gans_flieht`](vorschau/gans_flieht_64x16_vorschau.gif) | Advent | The Christmas goose escapes | 49.3 |
| [`lebkuchenmann`](vorschau/lebkuchenmann_64x16_vorschau.gif) | Advent | The gingerbread man runs away | 57.1 |
| [`saugroboter`](vorschau/saugroboter_64x16_vorschau.gif) | Advent | The robot vacuum and the Christmas tree | 49.4 |
| [`hund_pulli`](vorschau/hund_pulli_64x16_vorschau.gif) | Advent | The dog in the Christmas jumper | 66.8 |
| [`weihnachtsmann_navi`](vorschau/weihnachtsmann_navi_64x16_vorschau.gif) | Advent | Santa follows the satnav | 46.5 |
| [`tanne_waechst`](vorschau/tanne_waechst_64x16_vorschau.gif) | Advent | The fir tree grows | 29.7 |
| [`socken_wichtel`](vorschau/socken_wichtel_64x16_vorschau.gif) | Advent | The sock elf | 58.0 |
| [`paketnachbar`](vorschau/paketnachbar_64x16_vorschau.gif) | Advent | The parcel neighbour | 61.7 |
| [`raumstation`](vorschau/raumstation_64x16_vorschau.gif) | Advent | Christmas on the space station | 70.3 |
| [`flockenfabrik`](vorschau/flockenfabrik_64x16_vorschau.gif) | Advent | The snowflake factory | 60.7 |
| [`keksdose_naehzeug`](vorschau/keksdose_naehzeug_64x16_vorschau.gif) | Advent | The cookie tin | 61.7 |
| [`lichterkette_birne`](vorschau/lichterkette_birne_64x16_vorschau.gif) | Advent | The one broken bulb | 41.6 |
| [`lastenrad_baum`](vorschau/lastenrad_baum_64x16_vorschau.gif) | Advent | The tree on the cargo bike | 63.8 |
| [`krippe_dino`](vorschau/krippe_dino_64x16_vorschau.gif) | Christmas | The dino in the nativity scene | 73.6 |
| [`rauchmelder`](vorschau/rauchmelder_64x16_vorschau.gif) | Advent | The smoke alarm | 49.3 |
| [`stiefel_riesig`](vorschau/stiefel_riesig_64x16_vorschau.gif) | Advent | The giant boot | 65.3 |
| [`paketdrohne`](vorschau/paketdrohne_64x16_vorschau.gif) | Advent | The delivery drone | 60.3 |
| [`videoanruf`](vorschau/videoanruf_64x16_vorschau.gif) | Christmas | Video call with Grandma | 61.7 |
| [`wunschflieger`](vorschau/wunschflieger_64x16_vorschau.gif) | Advent | The wish plane | 45.2 |
| [`pauker`](vorschau/pauker_64x16_vorschau.gif) | Christmas | The timpanist | 73.4 |
| [`tassenpfand`](vorschau/tassenpfand_64x16_vorschau.gif) | Advent | The tower of mugs | 65.4 |
| [`strafzettel`](vorschau/strafzettel_64x16_vorschau.gif) | Advent | The parking ticket | 59.5 |
| [`rentier_niest`](vorschau/rentier_niest_64x16_vorschau.gif) | Advent | Bless you! | 68.6 |
| [`baum_treppenhaus`](vorschau/baum_treppenhaus_64x16_vorschau.gif) | Advent | The tree on a rope | 72.9 |
| [`tv_kamin`](vorschau/tv_kamin_64x16_vorschau.gif) | Advent | The TV fireplace | 39.2 |
| [`ausziehtisch`](vorschau/ausziehtisch_64x16_vorschau.gif) | Christmas | The extending table | 29.4 |
| [`milch_kekse`](vorschau/milch_kekse_64x16_vorschau.gif) | Christmas | Milk and cookies | 61.2 |
| [`landebahn`](vorschau/landebahn_64x16_vorschau.gif) | Advent | The runway | 70.9 |
| [`selfie`](vorschau/selfie_64x16_vorschau.gif) | Advent | The selfie | 59.0 |
| [`hausakku_licht`](vorschau/hausakku_licht_64x16_vorschau.gif) | Advent | The home battery at night | 54.3 |
| [`waermepumpe`](vorschau/waermepumpe_64x16_vorschau.gif) | Winter | The heat pump defrosts | 58.1 |
| [`wallbox_schnee`](vorschau/wallbox_schnee_64x16_vorschau.gif) | Winter | Charging in the snow | 70.5 |
| [`karottendieb`](vorschau/karottendieb_64x16_vorschau.gif) | Winter | The carrot thief | 57.2 |
| [`eis_peitsche`](vorschau/eis_peitsche_64x16_vorschau.gif) | Winter | Crack the whip | 67.7 |
| [`laufhilfe_pinguin`](vorschau/laufhilfe_pinguin_64x16_vorschau.gif) | Winter | The penguin skating aid | 66.3 |
| [`streusalz`](vorschau/streusalz_64x16_vorschau.gif) | Winter | The road salt | 44.1 |
| [`eiszapfen_xylophon`](vorschau/eiszapfen_xylophon_64x16_vorschau.gif) | Winter | The icicle xylophone | 44.7 |
| [`rodeln_badewanne`](vorschau/rodeln_badewanne_64x16_vorschau.gif) | Winter | Sledging in a bathtub | 49.2 |
| [`curling`](vorschau/curling_64x16_vorschau.gif) | Winter | Curling | 73.2 |
| [`heizung_entlueften`](vorschau/heizung_entlueften_64x16_vorschau.gif) | Winter | Bleeding the radiator | 30.7 |
| [`ente_eis`](vorschau/ente_eis_64x16_vorschau.gif) | Winter | Landing on ice | 32.5 |
| [`hund_ohrenschuetzer`](vorschau/hund_ohrenschuetzer_64x16_vorschau.gif) | New Year's Eve | Earmuffs for the dog | 60.2 |
| [`gym_januar`](vorschau/gym_januar_64x16_vorschau.gif) | New Year's Eve | New Year's resolutions | 72.5 |
| [`luftschlangen`](vorschau/luftschlangen_64x16_vorschau.gif) | New Year's Eve | Party streamers | 70.8 |
| [`welcher_tag`](vorschau/welcher_tag_64x16_vorschau.gif) | New Year's Eve | What day is it? | 45.8 |
| [`sekt_schnee`](vorschau/sekt_schnee_64x16_vorschau.gif) | New Year's Eve | The forgotten bubbly | 23.3 |
| [`netz_ueberlastet`](vorschau/netz_ueberlastet_64x16_vorschau.gif) | New Year's Eve | Network overloaded | 44.0 |
| [`abreisskalender`](vorschau/abreisskalender_64x16_vorschau.gif) | New Year's Eve | The last page | 39.8 |
| [`kerze_trick`](vorschau/kerze_trick_64x16_vorschau.gif) | Advent | The trick candle | 36.1 |
| [`paket_welpe`](vorschau/paket_welpe_64x16_vorschau.gif) | Christmas | The wobbling parcel | 69.3 |
| [`schneemann_lichter`](vorschau/schneemann_lichter_64x16_vorschau.gif) | Advent | The glowing snowman | 69.2 |
| [`wm_training`](vorschau/wm_training_64x16_vorschau.gif) | Advent | Chimney training | 42.4 |
| [`leiter_stern`](vorschau/leiter_stern_64x16_vorschau.gif) | Advent | The star in the window | 56.5 |
| [`geschenk_rollt`](vorschau/geschenk_rollt_64x16_vorschau.gif) | Advent | The rolling present | 51.7 |
| [`glitzer`](vorschau/glitzer_64x16_vorschau.gif) | Advent | Glitter everywhere | 65.2 |
| [`heimlich_fuettern`](vorschau/heimlich_fuettern_64x16_vorschau.gif) | Christmas | A secret treat | 59.9 |
| [`papierflocke`](vorschau/papierflocke_64x16_vorschau.gif) | Advent | The paper snowflake | 42.8 |
| [`wichtel_teelicht`](vorschau/wichtel_teelicht_64x16_vorschau.gif) | Advent | The elves' campfire | 42.2 |
| [`nachtschicht`](vorschau/nachtschicht_64x16_vorschau.gif) | Advent | The night shift | 55.2 |
| [`papierrolle`](vorschau/papierrolle_64x16_vorschau.gif) | Advent | The runaway roll | 52.1 |
| [`fenstersingen`](vorschau/fenstersingen_64x16_vorschau.gif) | Advent | The singing house | 43.6 |
| [`dose_versteckt`](vorschau/dose_versteckt_64x16_vorschau.gif) | Advent | The hidden tin | 48.0 |
| [`baeuchlings`](vorschau/baeuchlings_64x16_vorschau.gif) | Winter | Belly sliding | 63.8 |
| [`hirsch_lichter`](vorschau/hirsch_lichter_64x16_vorschau.gif) | Winter | The festive deer | 72.8 |
| [`schneemann_kuehlschrank`](vorschau/schneemann_kuehlschrank_64x16_vorschau.gif) | Winter | The fridge | 45.6 |
| [`angel_stiefel`](vorschau/angel_stiefel_64x16_vorschau.gif) | Winter | The big catch | 41.5 |
| [`tarnung`](vorschau/tarnung_64x16_vorschau.gif) | Winter | Perfect camouflage | 35.6 |
| [`rauf_und_runter`](vorschau/rauf_und_runter_64x16_vorschau.gif) | Winter | Up and down | 39.2 |
| [`eingeschneit_schlafen`](vorschau/eingeschneit_schlafen_64x16_vorschau.gif) | Winter | Snowed in | 41.4 |
| [`katze_feuerwerk`](vorschau/katze_feuerwerk_64x16_vorschau.gif) | New Year's Eve | The firework cat | 45.1 |
| [`wunschballons`](vorschau/wunschballons_64x16_vorschau.gif) | New Year's Eve | Wish balloons | 62.5 |
| [`ziffern_tausch`](vorschau/ziffern_tausch_64x16_vorschau.gif) | New Year's Eve | The new digit | 57.6 |
| [`sektpyramide`](vorschau/sektpyramide_64x16_vorschau.gif) | New Year's Eve | The champagne tower | 68.1 |
| [`wecker_mitternacht`](vorschau/wecker_mitternacht_64x16_vorschau.gif) | New Year's Eve | The dog celebrates | 69.3 |
| [`atemwolken`](vorschau/atemwolken_64x16_vorschau.gif) | Winter | Frosty breath | 36.5 |
| [`pinguin_haltestelle`](vorschau/pinguin_haltestelle_64x16_vorschau.gif) | Winter | The bus stop | 43.4 |
| [`fisch_im_eis`](vorschau/fisch_im_eis_64x16_vorschau.gif) | Winter | The fish in the ice | 38.4 |
| [`geschirrberg`](vorschau/geschirrberg_64x16_vorschau.gif) | New Year's Eve | The mountain of dishes | 49.1 |
| [`konfetti_ueberall`](vorschau/konfetti_ueberall_64x16_vorschau.gif) | New Year's Eve | Confetti everywhere | 70.4 |
| [`test_app`](gifs/test_app_64x16.gif) | Test | test GIF from the app capture (used by the tests, not a Christmas animation) | – |


| | | |
|---|---|---|
| ![](vorschau/kamin_64x16_vorschau.gif) | ![](vorschau/zug_64x16_vorschau.gif) | ![](vorschau/advent4_64x16_vorschau.gif) |
| ![](vorschau/winterwald_64x16_vorschau.gif) | ![](vorschau/nikolaus_64x16_vorschau.gif) | ![](vorschau/feuerwerk_64x16_vorschau.gif) |

## Your own animations

Each animation is a Python module in `animationen/` with `NAME`, `TITEL` and `bilder()`, which
returns a list of `Bild` objects. Building blocks in `basis.py`: `setze`, `rechteck`, `linie`,
`kreis`, `figur` (pixel sprites from strings), `text` (5×7 font, scalable), snow, stars, colors,
`NEUES_JAHR`.

```python
from basis import B, ROT, Bild, Schnee

NAME = "my_motif"
TITEL = "Red ball in the snow"
SCHNEE = Schnee()

def bilder():
    frames = []
    for f in range(255):
        bild = Bild()
        SCHNEE.zeichnen(bild, f)
        bild.kreis(f % B, 8, 2, ROT)
        frames.append(bild)
    return frames
```

```bash
python3 animationen/erzeugen.py my_motif --bogen   # GIF (gifs/), preview (vorschau/) and a contact sheet
python3 animationen/groesse.py my_motif            # check the compressed size
```

Add new modules to `ANIMATIONEN` in `erzeugen.py` and to a list in `plan_erzeugen.py`.

**Little stories** can be put together from ready-made figures: `szene.py` draws them from paths and poses. See the
`szene_*.py` modules for examples; the figures are in `figuren.py` and `szene_figuren.py`.

**Keep in mind**

- **Size**: at most ~76 KB compressed (the matrix stores only 80 KB). Every frame is compressed on
  its own – a detailed static background costs in all 255 frames. Cheap: large single-colored
  areas, long vertical runs of one color, a calm dark background; expensive: noise, sparkles
  everywhere, full-screen snow, gradients, many single pixels. That leaves about 300 bytes per
  frame on average.
- **Colors**: only 32 brightness levels – very dark tones are off on the LEDs, dark gray vanishes.
  Strong colors and clear outlines work best.
- **Frame count**: at most 255. `basis.speichern` makes sure identical consecutive frames are not
  merged (the matrix plays at a fixed rate, still frames would otherwise be too short).

## Preparing the next season

All dates and year numbers are derived from the year (from July on, the coming season applies;
`MATRIX_JAHR=2028` forces a year):

1. Regenerate the New Year animations with the new year and check them:
   ```bash
   python3 animationen/erzeugen.py feuerwerk jahreswechsel neujahr_2027
   python3 animationen/groesse.py
   ```
   (The module is called `neujahr_2027.py`; the GIF becomes `neujahr_<year>_64x16.gif`.)
2. Generate the plan: `python3 pi/plan_erzeugen.py`.
3. Copy the GIFs to `/opt/matrix/gifs`, build the cache
   (`/opt/matrix/.venv/bin/python /opt/matrix/matrix_upload.py --vorrat /opt/matrix/gifs/*_64x16.gif`),
   replace the plan lines in `/etc/default/matrix-waechter`, enable the services.


**Already finished for next season** (module, GIF and preview are ready but not in this season's rotation; add them
as described in `ideen/IDEEN.md`, with `werkzeug/eintragen.py NAME`):

| Animation | Group | Content |
|---|---|---|
| [`raureif`](vorschau/raureif_64x16_vorschau.gif) | Winter | hoarfrost grows overnight, a robin shakes it off |
| [`baer_winterschlaf`](vorschau/baer_winterschlaf_64x16_vorschau.gif) | Winter | the bear throws the alarm clock out of its den and sleeps on |
| [`schneemann_urlaub`](vorschau/schneemann_urlaub_64x16_vorschau.gif) | Winter | the snowman rides a refrigerated van to the beach |
| [`schindelmacher`](vorschau/schindelmacher_64x16_vorschau.gif) | Winter | splitting shingles and roofing the house before the snow comes |
| [`glueckskarpfen`](vorschau/glueckskarpfen_64x16_vorschau.gif) | New Year's Eve | a carp scale in the wallet, and coins jingle |
| [`smarthome_licht`](vorschau/smarthome_licht_64x16_vorschau.gif) | New Year's Eve | the app-controlled fairy lights blink wrongly at midnight |
| [`mitternachtskuss`](vorschau/mitternachtskuss_64x16_vorschau.gif) | New Year's Eve | two snowmen kiss, their carrot noses fly off |

## Matrix protocol

Derived from a Bluetooth capture of the iPhone app (PacketLogger) and the surplife-curtain
protocol; implemented in `pi/matrix_spieler.py` and `pi/matrix_upload.py`.

**Connection**: GATT service `ffff`, write to `ff01`, notifications on `ff02`.
Packet: `[01][seq][80 00][len-1 BE16][len BE16][0a][command]`; replies start with `05`.
Handshake: `0c`, time `10 14 …` with checksum, status query `ea 81 8a 8b 59` (the reply contains,
among others, the LED count 1024), display on `71 23` (off: `71 24`).

**Colors**: 16 bits per pixel – hue 7 bits, saturation 4 bits, brightness 5 bits (big-endian).
Red = `01FF`, white = `001F`.

**Uploading an animation**:

| Command | Content |
|---|---|
| `ea 01` + 38 bytes | header, frame count at bytes 21–22 (BE) |
| `ea 02` + 6 bytes per frame | table: offset (u32 BE) and length (u16 BE) of each compressed frame |
| `ea 03 NNNN` + data | one frame (counted from 1): 1024 pixels × 2 bytes **column by column** (x·16 + y), a2pl-compressed |
| `ea 04 00` | end |
| `e2 09 01 SPEED BRIGHT 00` | speed (app: 75) and brightness (0–100) |

The matrix acknowledges every step (`15 ea 01 00`, `15 ea 02 00`, `15 ea 03 00 NN`,
`15 ea 04 00`). Commands over 509 bytes are split (packet header `41`, chunk number with bit 15 on
the last one). The GIF frame duration is not transmitted – the matrix plays at a fixed rate.
Waiting for every acknowledgement is slow (~16.5 s for 75 KB); with two frames in flight
(pipelining) it took 9.7 s, with three 9.1 s. Header, table, frame 1 (the matrix erases its memory there, ~0.65 s)
and the end stay one at a time; on a wrong acknowledgement the upload is repeated without pipelining.

**Live drawing** works too (`e2 0b HSV` fills everything, `e2 0c 90 HSV mask` sets pixels of one
color), but manages only 3–7 commands per second – too slow for animations.

## Limits and pitfalls

Measured on one matrix (firmware unknown):

- **80 KB memory**: the matrix stores at most 80 KB (81,920 bytes) of compressed data per
  animation. Anything beyond is lost – at the end of every loop the left part of the image
  disappears first (data is stored column by column from the left). Measured: 78,444 bytes fine,
  84,788 bytes briefly broken at the end of the loop, from 94,000 bytes clearly broken. At 254 KB
  the animation was destroyed and the matrix unreachable via Bluetooth until another animation
  was loaded with the app. Therefore the watchdog uploads nothing above 78,000 bytes.
- **At most 255 frames** per animation; from 256 the matrix aborts the upload.
- **One connection only**: while the app (or another device) is connected, the matrix is invisible
  to the Pi – even after a power cycle the phone often reconnects immediately. On iOS you can revoke
  the app's Bluetooth permission in the privacy settings.
- **Duration**: roughly 0.06 s per frame plus 0.2–0.3 s per KB, plus ~6 s to connect; during the
  upload the old animation stands still.
- **BlueZ** sometimes keeps connections open after aborted programs; the watchdog disconnects them
  on start (`bluetoothctl disconnect <address>`).
- **Flash**: every upload rewrites the matrix memory. With ~17 changes a day during one season
  that is a few hundred writes – harmless for usual flash, but the actual chip is unknown.

## Troubleshooting

| Problem | Fix |
|---|---|
| Matrix not found | App closed? Bluetooth on the phone off? Matrix powered? `bluetoothctl disconnect <address>` |
| A few LEDs on, matrix unreachable | broken (too large) animation: load a standard animation via the app, then `sudo rm /var/lib/matrix-waechter/stand && sudo systemctl restart matrix-waechter` |
| Part of the image drops out at the end of the loop | animation too large: check with `animationen/groesse.py`, make it smaller |
| Upload aborts | check the signal (better than −90 dBm), 5 GHz Wi-Fi, Pi closer or antenna edge towards the matrix |
| Watchdog does not re-upload | `sudo rm /var/lib/matrix-waechter/stand && sudo systemctl restart matrix-waechter` |
| Wrong times | check location and time zone, `matrix_zeitplan.py plan 7` |
| Logs | `journalctl -u matrix-waechter -f`, `journalctl -u matrix-zeitplan` |

## Programs

| File | Purpose |
|---|---|
| `pi/matrix_upload.py` | upload a GIF (`matrix_upload.py [--tempo 75] [--hell 100] GIF`), build the cache (`--vorrat GIF …`) |
| `pi/matrix_waechter.py` | service: scan, upload on change, phases and rotation, brightness, Bluetooth switching without a plug, restart via plug |
| `pi/matrix_zeitplan.py` | schedule and sun times; switches the plug (timer every minute); `plan N` shows the times |
| `pi/plan_erzeugen.py` | generates the rotation plan |
| `pi/matrix_regie.py`, `pi/matrix_blindtest.py` | AI (optional): daily programme based on the weather, blind test – see [`pi/KI.md`](pi/KI.md) (German) |
| `pi/matrix_anzeige.py` | display on/off via Bluetooth |
| `pi/matrix_demo.py` | demo: many animations in a row |
| `pi/matrix_spieler.py` | connection, handshake, live drawing (for testing) |
| `pi/a2pl.py` | compression (from lambdafu/surplife, MIT) |
| `pi/installieren.sh` | setup on the Pi |
| `pi/*.service`, `pi/*.timer` | systemd: watchdog, schedule, Advent calendar |
| `pi/matrix-waechter.default` | template for `/etc/default/matrix-waechter` |
| `animationen/` | animations as Python modules; `erzeugen.py` writes the GIFs, `groesse.py` measures |
| `gifs/` | finished GIFs (64×16) for uploading |
| `vorschau/` | 8× enlarged preview GIFs |
| `werkzeug/` | helpers for new animations: `eintragen.py` (list, story, plan), `pruefbogen.py`, `einspielen.sh` (to the Pi; private values in `lokal/matrix.env`, not versioned) |
| `ideen/` | idea list (`IDEEN.md`), brief for a new animation (`AUFTRAG.md`), workflow (`UEBERGABE.md`) – in German |

## Tests

Without Bluetooth, among others against the bytes from the app capture:

```bash
python3 -m unittest pi/test_matrix.py
```

## License

MIT, see [`LICENSE`](LICENSE). `pi/a2pl.py` is taken from
[lambdafu/surplife](https://github.com/lambdafu/surplife) (also MIT, full license text in [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md)).
All animations are drawn in code in this project, without third-party images or font files.
