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

![Example](vorschau/winter/kamin_64x16_vorschau.gif)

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
  Year's Eve), a change every 10 minutes (`MATRIX_WECHSEL_MINUTEN`); a planner places animations only at times the matrix is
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
| Rotation interval | `MATRIX_WECHSEL_MINUTEN` | `15` – a different animation every that many minutes (5, 6, 10, 15 or 30); regenerate the plan after a change, see [Rotation plan](#rotation-plan) |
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

- one slot every `MATRIX_WECHSEL_MINUTEN` minutes (default 10), phases with their own start:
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

Then replace the lines `MATRIX_WECHSEL_MINUTEN`, `MATRIX_GIF_WECHSEL`, `MATRIX_GIFS…`, `MATRIX_ZEITPLAN_EXTRA` and
`MATRIX_ENDE` in `/etc/default/matrix-waechter` and restart the watchdog (`werkzeug/einspielen.sh`
does this and, if the interval changed, also has the daily director rebuild today's programme).
Lists and fixed slots are at the top of `plan_erzeugen.py` (`ALLGEMEIN`, `ADVENT_EXTRA`,
`WEIHNACHTEN`, `SILVESTER`, `fest()`).

**Changing the interval:** set `MATRIX_WECHSEL_MINUTEN` in `pi/matrix-waechter.default` (or in
your own settings file, which takes precedence) and regenerate the plan. Divisors of 30 are allowed
(5, 6, 10, 15, 30) so that full and half hours are always slots: wreath, calendar, St Nicholas,
presents and fireworks sit at fixed times and last one slot each, the countdown fills every slot
from 23:30, the page in between ends on the full and half hour. The interval changes the number of
slots, the split on New Year's Eve and the daily director's rules (how often per world). The
watchdog ignores a director's programme made for the old interval and reports at start-up when
`MATRIX_WECHSEL_MINUTEN` does not match the plan.

## Animations

All 64×16, 255 frames each, at most 76 KB compressed; 8× enlarged previews in `vorschau/` (click a name to see it). Short overview of all GIFs: [`gifs/README.md`](gifs/README.md).

| Animation | Group | Content | KB |
|---|---|---|---|
| [`kamin`](vorschau/winter/kamin_64x16_vorschau.gif) | Winter | fireplace, stockings, snowy window, tree | 71.7 |
| [`schlittenflug`](vorschau/advent/schlittenflug_64x16_vorschau.gif) | Winter | Santa's sleigh over the village, presents drop into chimneys | 73.5 |
| [`polarlicht`](vorschau/winter/polarlicht_64x16_vorschau.gif) | Winter | northern lights over mountains and a cabin | 72.6 |
| [`lebkuchen`](vorschau/advent/lebkuchen_64x16_vorschau.gif) | Winter | gingerbread house, icicle, gingerbread man, candy canes | 74.0 |
| [`zug`](vorschau/advent/zug_64x16_vorschau.gif) | Winter | Christmas train with steam engine, tree, presents and snowman | 73.7 |
| [`glocken`](vorschau/advent/glocken_64x16_vorschau.gif) | Winter | swinging bells, notes, “KLING” and “KLANG” in time | 74.2 |
| [`pinguine`](vorschau/winter/pinguine_64x16_vorschau.gif) | Winter | penguins with hats, belly slide, snowball | 73.5 |
| [`rentier`](vorschau/advent/rentier_64x16_vorschau.gif) | Winter | reindeer with glowing nose | 73.7 |
| [`schneeflocken`](vorschau/winter/schneeflocken_64x16_vorschau.gif) | Winter | growing, rotating ice crystals | 73.6 |
| [`eislaufen`](vorschau/winter/eislaufen_64x16_vorschau.gif) | Winter | ice skaters, lanterns, fairy lights | 73.5 |
| [`weihnachtsmarkt`](vorschau/advent/weihnachtsmarkt_64x16_vorschau.gif) | Winter | market stalls, carousel, mulled wine, people | 73.1 |
| [`lichterhaus`](vorschau/winter/lichterhaus_64x16_vorschau.gif) | Winter | house decorated light by light, light-up reindeer | 72.5 |
| [`baum_schmuecken`](vorschau/advent/baum_schmuecken_64x16_vorschau.gif) | Winter | tree gets lights, baubles, tinsel, star | 73.3 |
| [`schneeballschlacht`](vorschau/winter/schneeballschlacht_64x16_vorschau.gif) | Winter | snowball fight, snow angels | 67.4 |
| [`rodeln`](vorschau/winter/rodeln_64x16_vorschau.gif) | Winter | children sledding | 73.1 |
| [`futterhaus`](vorschau/winter/futterhaus_64x16_vorschau.gif) | Winter | birds at the feeder | 73.2 |
| [`winterwald`](vorschau/winter/winterwald_64x16_vorschau.gif) | Winter | deer and fox in the winter forest | 72.9 |
| [`bratapfel`](vorschau/advent/bratapfel_64x16_vorschau.gif) | Winter | baked apple, cocoa with cream and marshmallows | 73.2 |
| [`stadt_schnee`](vorschau/winter/stadt_schnee_64x16_vorschau.gif) | Winter | town turns white, windows light up | 73.5 |
| [`skifahrer`](vorschau/winter/skifahrer_64x16_vorschau.gif) | Winter | skier in a slalom, chairlift going up | 70.1 |
| [`schneepflug`](vorschau/winter/schneepflug_64x16_vorschau.gif) | Winter | snowplough clears the street at night | 73.4 |
| [`schneekugel`](vorschau/winter/schneekugel_64x16_vorschau.gif) | Winter | snow globe being shaken | 72.7 |
| [`hundeschlitten`](vorschau/winter/hundeschlitten_64x16_vorschau.gif) | Winter | husky team pulls the sled through the snow | 73.6 |
| [`eisbaer`](vorschau/winter/eisbaer_64x16_vorschau.gif) | Winter | polar bear mother and cub on an ice floe | 65.4 |
| [`iglu`](vorschau/winter/iglu_64x16_vorschau.gif) | Winter | igloo is built, the light goes on inside | 54.9 |
| [`eule`](vorschau/winter/eule_64x16_vorschau.gif) | Winter | snowy owl glides through the winter night | 73.7 |
| [`schneemann_bauen`](vorschau/winter/schneemann_bauen_64x16_vorschau.gif) | Winter | children build a snowman | 73.1 |
| [`kuckucksuhr`](vorschau/heimat/kuckucksuhr_64x16_vorschau.gif) | Winter | Black Forest cuckoo clock | 70.8 |
| [`schwibbogen`](vorschau/heimat/schwibbogen_64x16_vorschau.gif) | Winter | candle arch in the window, the lights come on | 72.5 |
| [`nussknacker`](vorschau/heimat/nussknacker_64x16_vorschau.gif) | Winter | nutcracker cracks nuts | 71.7 |
| [`schwarzwald`](vorschau/heimat/schwarzwald_64x16_vorschau.gif) | Winter | winter in the Black Forest (with lettering) | 73.5 |
| [`katze_baum`](vorschau/heimat/katze_baum_64x16_vorschau.gif) | Winter | cat plays with the Christmas tree | 71.1 |
| [`pyramide`](vorschau/heimat/pyramide_64x16_vorschau.gif) | Winter | Christmas pyramid turning in candlelight | 71.5 |
| [`raeuchermann`](vorschau/heimat/raeuchermann_64x16_vorschau.gif) | Winter | incense smoker puffs smoke rings | 73.8 |
| [`gluecksschwein`](vorschau/silvester/gluecksschwein_64x16_vorschau.gif) | New Year's Eve | lucky pig dances in the confetti | 70.6 |
| [`rakete`](vorschau/silvester/rakete_64x16_vorschau.gif) | New Year's Eve | rockets launch from bottles | 53.9 |
| [`kirchturm`](vorschau/silvester/kirchturm_64x16_vorschau.gif) | New Year's Eve | church clock strikes midnight | 72.3 |
| [`wunderkerzen`](vorschau/silvester/wunderkerzen_64x16_vorschau.gif) | New Year's Eve | sparklers draw in the night | 57.4 |
| [`kirschtorte`](vorschau/winter/kirschtorte_64x16_vorschau.gif) | Winter | Black Forest cake | 54.4 |
| [`hermelin`](vorschau/winter/hermelin_64x16_vorschau.gif) | Winter | the stoat and the fox | 58.0 |
| [`muehle`](vorschau/winter/muehle_64x16_vorschau.gif) | Winter | Black Forest mill in winter | 73.9 |
| [`holzfaeller`](vorschau/winter/holzfaeller_64x16_vorschau.gif) | Winter | lumberjack and rafter in the Black Forest | 73.9 |
| [`pistenraupe`](vorschau/winter/pistenraupe_64x16_vorschau.gif) | Winter | snow groomer at night | 69.7 |
| [`wasserfall`](vorschau/winter/wasserfall_64x16_vorschau.gif) | Winter | waterfall in winter | 73.6 |
| [`eishockey`](vorschau/winter/eishockey_64x16_vorschau.gif) | Winter | ice hockey on the village pond | 72.7 |
| [`kerze`](vorschau/advent/kerze_64x16_vorschau.gif) | Winter | candlelight | 71.5 |
| [`bescherung`](vorschau/weihnachten/bescherung_64x16_vorschau.gif) | Christmas | Christmas gift-giving | 71.9 |
| [`festessen`](vorschau/weihnachten/festessen_64x16_vorschau.gif) | Christmas | Christmas dinner | 71.7 |
| [`christmette`](vorschau/weihnachten/christmette_64x16_vorschau.gif) | Christmas | to midnight mass | 72.6 |
| [`wachsgiessen`](vorschau/silvester/wachsgiessen_64x16_vorschau.gif) | New Year's Eve | wax pouring on New Year's Eve | 53.9 |
| [`spaziergang`](vorschau/silvester/spaziergang_64x16_vorschau.gif) | New Year's Eve | winter walk between the years | 72.8 |
| [`raclette`](vorschau/silvester/raclette_64x16_vorschau.gif) | New Year's Eve | raclette evening | 73.3 |
| [`weihnachtsmann_rentier`](vorschau/advent/weihnachtsmann_rentier_64x16_vorschau.gif) | Winter | Santa and reindeer: the stolen hat | 55.3 |
| [`auspacken`](vorschau/advent/auspacken_64x16_vorschau.gif) | Presents | unwrapping a present: teddy, toy train, star | 47.7 |
| [`werkstatt`](vorschau/advent/werkstatt_64x16_vorschau.gif) | Presents | elves at the conveyor belt | 71.5 |
| [`geschenkeberg`](vorschau/advent/geschenkeberg_64x16_vorschau.gif) | Presents | presents pile up under the tree | 70.1 |
| [`wunschzettel`](vorschau/advent/wunschzettel_64x16_vorschau.gif) | Presents | wish letters fly to the North Pole mailbox | 70.5 |
| [`plaetzchen`](vorschau/advent/plaetzchen_64x16_vorschau.gif) | Presents | baking and decorating cookies | 68.9 |
| [`advent1`](vorschau/advent/advent1_64x16_vorschau.gif) | Advent | Advent wreath, week 1 | 63.2 |
| [`advent2`](vorschau/advent/advent2_64x16_vorschau.gif) | Advent | Advent wreath, week 2 | 67.7 |
| [`advent3`](vorschau/advent/advent3_64x16_vorschau.gif) | Advent | Advent wreath, week 3 | 69.3 |
| [`advent4`](vorschau/advent/advent4_64x16_vorschau.gif) | Advent | Advent wreath, week 4 | 65.9 |
| [`adventskalender`](vorschau/advent/adventskalender_64x16_vorschau.gif) | Advent | calendar door with days until Christmas Eve – regenerated daily | 65.5 |
| [`nikolaus`](vorschau/advent/nikolaus_64x16_vorschau.gif) | Advent | St Nicholas fills the boots (6 Dec) | 73.1 |
| [`krippe`](vorschau/weihnachten/krippe_64x16_vorschau.gif) | Christmas | star of Bethlehem, stable, three kings | 73.4 |
| [`hirten`](vorschau/weihnachten/hirten_64x16_vorschau.gif) | Christmas | shepherds, angel, star | 72.1 |
| [`stille_nacht`](vorschau/weihnachten/stille_nacht_64x16_vorschau.gif) | Christmas | child in the manger, candles | 71.8 |
| [`weihnacht_bunt`](vorschau/weihnachten/weihnacht_bunt_64x16_vorschau.gif) | Christmas | trees, Christmas greeting, presents (from 25 Dec) | 66.1 |
| [`hohoho`](vorschau/weihnachten/hohoho_64x16_vorschau.gif) | Christmas | HO HO HO, candy-cane frame (from 25 Dec) | 69.7 |
| [`schneemann`](vorschau/weihnachten/schneemann_64x16_vorschau.gif) | Christmas | snowman is built, robin, greeting (from 25 Dec) | 72.8 |
| [`feuerwerk`](vorschau/silvester/feuerwerk_64x16_vorschau.gif) | New Year's Eve | fireworks over the town, year made of sparks | 69.5 |
| [`countdown`](vorschau/silvester/countdown_64x16_vorschau.gif) | New Year's Eve | countdown 10 … 0, Happy New Year | 44.0 |
| [`sekt`](vorschau/silvester/sekt_64x16_vorschau.gif) | New Year's Eve | cork pops, glasses clink | 44.0 |
| [`gluecksbringer`](vorschau/silvester/gluecksbringer_64x16_vorschau.gif) | New Year's Eve | lucky charms | 71.9 |
| [`jahreswechsel`](vorschau/silvester/jahreswechsel_64x16_vorschau.gif) | New Year's Eve | old year rolls over to the new one | 68.2 |
| [`neujahr_2027`](vorschau/silvester/neujahr_2027_64x16_vorschau.gif) | New Year's Eve | New Year greeting with fireworks (at midnight) | 68.2 |
| [`christkind`](vorschau/advent/christkind_64x16_vorschau.gif) | Advent | the Christkind rings its bell over the village | 72.0 |
| [`feuerzangenbowle`](vorschau/silvester/feuerzangenbowle_64x16_vorschau.gif) | New Year's Eve | flaming punch | 52.4 |
| [`glasblaeser`](vorschau/heimat/glasblaeser_64x16_vorschau.gif) | Winter | Black Forest glassblower | 69.5 |
| [`neujahrsbrezel`](vorschau/silvester/neujahrsbrezel_64x16_vorschau.gif) | New Year's Eve | New Year's pretzel | 56.3 |
| [`barbarazweig`](vorschau/advent/barbarazweig_64x16_vorschau.gif) | Advent | cherry branch blossoms | 72.7 |
| [`orgel`](vorschau/weihnachten/orgel_64x16_vorschau.gif) | Christmas | church organ | 71.4 |
| [`krippenspiel`](vorschau/weihnachten/krippenspiel_64x16_vorschau.gif) | Christmas | children's nativity play | 73.1 |
| [`schornsteinfeger`](vorschau/silvester/schornsteinfeger_64x16_vorschau.gif) | New Year's Eve | chimney sweep brings luck | 67.5 |
| [`eichhoernchen`](vorschau/winter/eichhoernchen_64x16_vorschau.gif) | Winter | squirrel looks for its nuts | 49.7 |
| [`rentier_flugschule`](vorschau/advent/rentier_flugschule_64x16_vorschau.gif) | Winter | reindeer flight school | 70.5 |
| [`wichtel_teig`](vorschau/advent/wichtel_teig_64x16_vorschau.gif) | Advent | elf falls into the cookie dough | 70.5 |
| [`schneesturm`](vorschau/heimat/schneesturm_64x16_vorschau.gif) | Winter | Black Forest house in a snowstorm | 72.9 |
| [`christbaumkauf`](vorschau/advent/christbaumkauf_64x16_vorschau.gif) | Advent | buying the Christmas tree | 72.9 |
| [`gluehwein`](vorschau/advent/gluehwein_64x16_vorschau.gif) | Advent | mulled wine stall | 72.8 |
| [`maronen`](vorschau/winter/maronen_64x16_vorschau.gif) | Winter | roasted chestnuts | 73.1 |
| [`postbote`](vorschau/advent/postbote_64x16_vorschau.gif) | Advent | the postman brings Christmas mail | 72.4 |
| [`strohsterne`](vorschau/advent/strohsterne_64x16_vorschau.gif) | Advent | making straw stars | 51.7 |
| [`igel`](vorschau/winter/igel_64x16_vorschau.gif) | Winter | hedgehog hibernating | 73.1 |
| [`rotkehlchen`](vorschau/winter/rotkehlchen_64x16_vorschau.gif) | Winter | robin in the snow | 63.3 |
| [`schneehase`](vorschau/winter/schneehase_64x16_vorschau.gif) | Winter | snow hares in the moonlight | 72.0 |
| [`eisstock`](vorschau/winter/eisstock_64x16_vorschau.gif) | Winter | ice stock sport | 67.9 |
| [`schneeschuh`](vorschau/winter/schneeschuh_64x16_vorschau.gif) | Winter | snowshoe hike to the summit | 68.0 |
| [`tischfeuerwerk`](vorschau/silvester/tischfeuerwerk_64x16_vorschau.gif) | New Year's Eve | table fireworks | 72.8 |
| [`silvesterparty`](vorschau/silvester/silvesterparty_64x16_vorschau.gif) | New Year's Eve | New Year's Eve party | 73.4 |
| [`windlichter`](vorschau/advent/windlichter_64x16_vorschau.gif) | Advent | path of lanterns | 73.8 |
| [`sternschnuppen`](vorschau/winter/sternschnuppen_64x16_vorschau.gif) | Winter | shooting stars over the winter forest | 69.4 |
| [`nachtwaechter`](vorschau/heimat/nachtwaechter_64x16_vorschau.gif) | Winter | the night watchman makes his rounds | 73.4 |
| [`eiszapfen`](vorschau/winter/eiszapfen_64x16_vorschau.gif) | Winter | icicles in the morning sun | 71.4 |
| [`schneeschippen`](vorschau/winter/schneeschippen_64x16_vorschau.gif) | Winter | grandpa shovels snow and slips himself | 66.0 |
| [`pferdeschlitten`](vorschau/winter/pferdeschlitten_64x16_vorschau.gif) | Winter | horse-drawn sleigh through the snowy village | 75.3 |
| [`turmblasen`](vorschau/heimat/turmblasen_64x16_vorschau.gif) | Winter | brass band on the tower above the Christmas market | 75.5 |
| [`christstollen`](vorschau/advent/christstollen_64x16_vorschau.gif) | Advent | Christmas stollen with butter and icing sugar | 67.7 |
| [`riesenrad`](vorschau/advent/riesenrad_64x16_vorschau.gif) | Advent | Ferris wheel at the Christmas market | 75.5 |
| [`keksdieb`](vorschau/advent/keksdieb_64x16_vorschau.gif) | Advent | the dog pinches a cookie | 72.5 |
| [`rentierfutter`](vorschau/advent/rentierfutter_64x16_vorschau.gif) | Winter | elves feed the reindeer | 72.8 |
| [`schlitten_beladen`](vorschau/advent/schlitten_beladen_64x16_vorschau.gif) | Advent | elves load the sleigh | 70.6 |
| [`skispringen`](vorschau/heimat/skispringen_64x16_vorschau.gif) | Winter | ski jumping in the Black Forest | 74.4 |
| [`schneeburg`](vorschau/winter/schneeburg_64x16_vorschau.gif) | Winter | children build and defend a snow fort | 75.2 |
| [`langlauf`](vorschau/winter/langlauf_64x16_vorschau.gif) | Winter | cross-country skiers, one overtakes | 74.8 |
| [`futterkrippe`](vorschau/winter/futterkrippe_64x16_vorschau.gif) | Winter | deer at the feeding rack | 73.2 |
| [`fuchs_mausen`](vorschau/winter/fuchs_mausen_64x16_vorschau.gif) | Winter | fox pouncing on a mouse | 69.5 |
| [`schwarzwaldbahn`](vorschau/heimat/schwarzwaldbahn_64x16_vorschau.gif) | Winter | Black Forest Railway: steam train on the viaduct | 75.0 |
| [`uhrentraeger`](vorschau/heimat/uhrentraeger_64x16_vorschau.gif) | Winter | Black Forest clock peddler crosses the hill | 75.2 |
| [`spieluhr`](vorschau/advent/spieluhr_64x16_vorschau.gif) | Advent | music box with turntable is wound up | 72.4 |
| [`modellbahn`](vorschau/advent/modellbahn_64x16_vorschau.gif) | Advent | toy train around the Christmas tree | 75.5 |
| [`weihnachtskarte`](vorschau/advent/weihnachtskarte_64x16_vorschau.gif) | Advent | child writes a Christmas card | 69.8 |
| [`eisangeln`](vorschau/winter/eisangeln_64x16_vorschau.gif) | Winter | ice fisherman and the thieving gull | 71.0 |
| [`robbe`](vorschau/winter/robbe_64x16_vorschau.gif) | Winter | seal pup at the ice hole | 61.1 |
| [`lichterbaum`](vorschau/weihnachten/lichterbaum_64x16_vorschau.gif) | Christmas | the Christmas tree lights up | 74.4 |
| [`brettspiel`](vorschau/silvester/brettspiel_64x16_vorschau.gif) | New Year's Eve | board game night: knocked out! | 74.2 |
| [`feuerwerk_tal`](vorschau/silvester/feuerwerk_tal_64x16_vorschau.gif) | New Year's Eve | New Year's Eve in a Black Forest valley | 75.5 |
| [`baeckerei`](vorschau/heimat/baeckerei_64x16_vorschau.gif) | Winter | the village bakery opens | 70.9 |
| [`flockenfaenger`](vorschau/winter/flockenfaenger_64x16_vorschau.gif) | Winter | child catches snowflakes on the tongue | 72.7 |
| [`drehorgel`](vorschau/advent/drehorgel_64x16_vorschau.gif) | Advent | barrel organ at the Christmas market | 74.9 |
| [`spekulatius`](vorschau/advent/spekulatius_64x16_vorschau.gif) | Advent | spiced biscuits from the wooden mould | 57.7 |
| [`geschenkband`](vorschau/advent/geschenkband_64x16_vorschau.gif) | Advent | elf gets tangled in the gift ribbon | 59.7 |
| [`schlitten_test`](vorschau/advent/schlitten_test_64x16_vorschau.gif) | Winter | elf test-drives the new sleigh | 71.5 |
| [`bobfahren`](vorschau/winter/bobfahren_64x16_vorschau.gif) | Winter | two-man bobsleigh in the ice channel | 73.6 |
| [`schneeengel`](vorschau/winter/schneeengel_64x16_vorschau.gif) | Winter | child makes a snow angel | 68.7 |
| [`wildschweine`](vorschau/winter/wildschweine_64x16_vorschau.gif) | Winter | wild boars root for acorns | 70.4 |
| [`schneemaus`](vorschau/winter/schneemaus_64x16_vorschau.gif) | Winter | mouse under the snow | 65.7 |
| [`kuhstall`](vorschau/heimat/kuhstall_64x16_vorschau.gif) | Winter | milking time in the cowshed | 75.0 |
| [`schlepplift`](vorschau/heimat/schlepplift_64x16_vorschau.gif) | Winter | T-bar lift, one skier falls off | 74.2 |
| [`kranz_binden`](vorschau/advent/kranz_binden_64x16_vorschau.gif) | Advent | hands make the Advent wreath | 66.6 |
| [`vorlesen`](vorschau/advent/vorlesen_64x16_vorschau.gif) | Advent | grandma reads aloud | 75.1 |
| [`wal`](vorschau/winter/wal_64x16_vorschau.gif) | Winter | whale between icebergs | 71.7 |
| [`engelchor`](vorschau/weihnachten/engelchor_64x16_vorschau.gif) | Christmas | choir of angels on the Holy Night | 75.2 |
| [`baumkerzen`](vorschau/weihnachten/baumkerzen_64x16_vorschau.gif) | Christmas | grandpa lights the tree candles | 72.4 |
| [`nachtrodeln`](vorschau/silvester/nachtrodeln_64x16_vorschau.gif) | New Year's Eve | night sledging by torchlight | 72.9 |
| [`sauna`](vorschau/silvester/sauna_64x16_vorschau.gif) | New Year's Eve | from the sauna into the snow | 71.4 |
| [`geschenk_testen`](vorschau/silvester/geschenk_testen_64x16_vorschau.gif) | New Year's Eve | the dog chases the new toy car | 65.9 |
| [`raketenbatterie`](vorschau/silvester/raketenbatterie_64x16_vorschau.gif) | New Year's Eve | fireworks battery in the snow | 58.2 |
| [`glueckspilz`](vorschau/silvester/glueckspilz_64x16_vorschau.gif) | New Year's Eve | lucky toadstool grows out of the snow | 59.2 |
| [`bollenhut`](vorschau/heimat/bollenhut_64x16_vorschau.gif) | Winter | woman in a Bollenhut walks to church | 73.8 |
| [`holzschnitzer`](vorschau/heimat/holzschnitzer_64x16_vorschau.gif) | Winter | woodcarver's cuckoo comes to life | 74.6 |
| [`auerhahn`](vorschau/winter/auerhahn_64x16_vorschau.gif) | Winter | capercaillie displays at dawn | 75.4 |
| [`schwarzwaldhof`](vorschau/heimat/schwarzwaldhof_64x16_vorschau.gif) | Winter | Black Forest farm with snow-shovelling dog | 75.0 |
| [`feldbergturm`](vorschau/heimat/feldbergturm_64x16_vorschau.gif) | Winter | hikers reach the Feldberg tower | 73.9 |
| [`dachlawine`](vorschau/winter/dachlawine_64x16_vorschau.gif) | Winter | roof avalanche turns a passer-by into a snowman | 69.3 |
| [`glatteis`](vorschau/winter/glatteis_64x16_vorschau.gif) | Winter | slipping on black ice | 69.9 |
| [`lichterkette_entwirren`](vorschau/advent/lichterkette_entwirren_64x16_vorschau.gif) | Advent | dad tangled in the fairy lights | 75.8 |
| [`lichterduell`](vorschau/advent/lichterduell_64x16_vorschau.gif) | Advent | neighbours' Christmas-light duel | 75.3 |
| [`eisblumen`](vorschau/winter/eisblumen_64x16_vorschau.gif) | Winter | frost flowers and a peephole | 74.7 |
| [`stiefel_putzen`](vorschau/advent/stiefel_putzen_64x16_vorschau.gif) | Advent | boots for St Nicholas | 67.5 |
| [`plattenspieler`](vorschau/advent/plattenspieler_64x16_vorschau.gif) | Advent | record player and dancing cat | 72.3 |
| [`kaminholz`](vorschau/winter/kaminholz_64x16_vorschau.gif) | Winter | grandpa fetches firewood | 73.9 |
| [`kerzenziehen`](vorschau/advent/kerzenziehen_64x16_vorschau.gif) | Advent | candle dipping at the market | 65.9 |
| [`gebrannte_mandeln`](vorschau/advent/gebrannte_mandeln_64x16_vorschau.gif) | Advent | candied almonds | 75.6 |
| [`kinderkarussell`](vorschau/advent/kinderkarussell_64x16_vorschau.gif) | Advent | children's carousel | 75.2 |
| [`kasperle`](vorschau/advent/kasperle_64x16_vorschau.gif) | Advent | puppet theatre with a little dragon | 70.1 |
| [`lebkuchenherz`](vorschau/advent/lebkuchenherz_64x16_vorschau.gif) | Advent | decorating a gingerbread heart | 73.6 |
| [`zimtsterne`](vorschau/advent/zimtsterne_64x16_vorschau.gif) | Advent | cinnamon stars | 52.6 |
| [`lebkuchenhaus_bauen`](vorschau/advent/lebkuchenhaus_bauen_64x16_vorschau.gif) | Advent | building a gingerbread house | 69.1 |
| [`vanillekipferl`](vorschau/advent/vanillekipferl_64x16_vorschau.gif) | Advent | vanilla crescents in sugar | 73.7 |
| [`spielzeugband`](vorschau/advent/spielzeugband_64x16_vorschau.gif) | Advent | toy machine on the conveyor | 75.3 |
| [`weihnachtsmann_anziehen`](vorschau/advent/weihnachtsmann_anziehen_64x16_vorschau.gif) | Advent | Santa getting dressed | 62.9 |
| [`wichtelpost`](vorschau/advent/wichtelpost_64x16_vorschau.gif) | Advent | elves sort the wish lists | 72.5 |
| [`sternkarte`](vorschau/advent/sternkarte_64x16_vorschau.gif) | Advent | Santa plans the route by the stars | 71.7 |
| [`rentier_training`](vorschau/advent/rentier_training_64x16_vorschau.gif) | Winter | reindeer warm-up | 71.8 |
| [`schlitten_ziehen`](vorschau/winter/schlitten_ziehen_64x16_vorschau.gif) | Winter | dad pulls the sledge | 74.7 |
| [`schneetunnel`](vorschau/winter/schneetunnel_64x16_vorschau.gif) | Winter | digging a snow tunnel | 50.2 |
| [`schlittschuh_lernen`](vorschau/winter/schlittschuh_lernen_64x16_vorschau.gif) | Winter | learning to skate | 55.3 |
| [`po_rutscher`](vorschau/winter/po_rutscher_64x16_vorschau.gif) | Winter | bum-sledge pile-up | 68.9 |
| [`gaemse`](vorschau/winter/gaemse_64x16_vorschau.gif) | Winter | chamois on the rocks | 72.6 |
| [`hirsch`](vorschau/winter/hirsch_64x16_vorschau.gif) | Winter | stag in the moonlight | 71.7 |
| [`eisvogel`](vorschau/winter/eisvogel_64x16_vorschau.gif) | Winter | kingfisher at the ice hole | 66.1 |
| [`raben`](vorschau/winter/raben_64x16_vorschau.gif) | Winter | ravens quarrel over a nut | 63.7 |
| [`dachs`](vorschau/winter/dachs_64x16_vorschau.gif) | Winter | badger peeks out of its sett | 71.9 |
| [`eisbrecher`](vorschau/winter/eisbrecher_64x16_vorschau.gif) | Winter | icebreaker | 75.4 |
| [`polarfuchs`](vorschau/winter/polarfuchs_64x16_vorschau.gif) | Winter | arctic fox in a snowstorm | 56.7 |
| [`walross`](vorschau/winter/walross_64x16_vorschau.gif) | Winter | walrus slides off the floe | 74.5 |
| [`rentierherde`](vorschau/winter/rentierherde_64x16_vorschau.gif) | Winter | reindeer herd on the tundra | 75.7 |
| [`sternsinger`](vorschau/silvester/sternsinger_64x16_vorschau.gif) | New Year's Eve | carol singers going door to door | 75.5 |
| [`drei_koenige`](vorschau/silvester/drei_koenige_64x16_vorschau.gif) | New Year's Eve | three kings follow the star | 75.1 |
| [`hund_versteckt`](vorschau/silvester/hund_versteckt_64x16_vorschau.gif) | New Year's Eve | dog hides from the fireworks | 73.7 |
| [`berliner_senf`](vorschau/silvester/berliner_senf_64x16_vorschau.gif) | New Year's Eve | the mustard doughnut | 73.9 |
| [`konfetti`](vorschau/silvester/konfetti_64x16_vorschau.gif) | New Year's Eve | confetti cannon | 75.5 |
| [`neujahrsschwimmen`](vorschau/silvester/neujahrsschwimmen_64x16_vorschau.gif) | New Year's Eve | New Year's dip in the icy lake | 74.7 |
| [`christbaum_nadelt`](vorschau/silvester/christbaum_nadelt_64x16_vorschau.gif) | New Year's Eve | the tree drops its needles | 73.7 |
| [`fondue`](vorschau/silvester/fondue_64x16_vorschau.gif) | New Year's Eve | cheese fondue | 74.9 |
| [`puzzle`](vorschau/silvester/puzzle_64x16_vorschau.gif) | New Year's Eve | jigsaw and the missing piece | 73.2 |
| [`tauwetter`](vorschau/winter/tauwetter_64x16_vorschau.gif) | Winter | thaw – an umbrella for the snowman | 69.8 |
| [`schneemann_frost`](vorschau/winter/schneemann_frost_64x16_vorschau.gif) | Winter | night frost revives the snowman | 75.9 |
| [`trachtenkapelle`](vorschau/heimat/trachtenkapelle_64x16_vorschau.gif) | Winter | brass band in traditional dress | 74.0 |
| [`uhrmacher`](vorschau/heimat/uhrmacher_64x16_vorschau.gif) | Winter | clockmaker assembles a movement | 74.2 |
| [`hornschlitten`](vorschau/heimat/hornschlitten_64x16_vorschau.gif) | Winter | horn-sledge race | 71.7 |
| [`schinken_raeuchern`](vorschau/heimat/schinken_raeuchern_64x16_vorschau.gif) | Winter | smoking Black Forest ham | 74.9 |
| [`bergwacht`](vorschau/heimat/bergwacht_64x16_vorschau.gif) | Winter | mountain rescue with the Akja | 75.1 |
| [`thermalbad`](vorschau/silvester/thermalbad_64x16_vorschau.gif) | New Year's Eve | thermal pool in the snow | 74.8 |
| [`specht`](vorschau/winter/specht_64x16_vorschau.gif) | Winter | woodpecker | 71.2 |
| [`fischotter`](vorschau/winter/fischotter_64x16_vorschau.gif) | Winter | otters sliding | 73.8 |
| [`schwaene`](vorschau/winter/schwaene_64x16_vorschau.gif) | Winter | swan on the ice | 73.4 |
| [`spatzenbad`](vorschau/winter/spatzenbad_64x16_vorschau.gif) | Winter | sparrows bathing in snow | 73.2 |
| [`elch`](vorschau/winter/elch_64x16_vorschau.gif) | Winter | elk in deep snow | 74.7 |
| [`orca`](vorschau/winter/orca_64x16_vorschau.gif) | Winter | orcas and a penguin | 59.5 |
| [`schneemobil`](vorschau/winter/schneemobil_64x16_vorschau.gif) | Winter | snowmobile | 75.4 |
| [`huskywelpen`](vorschau/winter/huskywelpen_64x16_vorschau.gif) | Winter | husky puppies | 71.4 |
| [`schmied`](vorschau/advent/schmied_64x16_vorschau.gif) | Advent | blacksmith at the market | 74.0 |
| [`flammkuchen`](vorschau/advent/flammkuchen_64x16_vorschau.gif) | Advent | tarte flambée from the wood oven | 73.7 |
| [`bratwurststand`](vorschau/advent/bratwurststand_64x16_vorschau.gif) | Advent | sausage stall and a waiting dog | 75.0 |
| [`zauberer`](vorschau/advent/zauberer_64x16_vorschau.gif) | Advent | magician and rabbit | 72.1 |
| [`springerle`](vorschau/advent/springerle_64x16_vorschau.gif) | Advent | Springerle cookies | 45.8 |
| [`linzer_augen`](vorschau/advent/linzer_augen_64x16_vorschau.gif) | Advent | Linzer cookies with faces | 47.7 |
| [`teig_naschen`](vorschau/advent/teig_naschen_64x16_vorschau.gif) | Advent | sneaking cookie dough | 75.7 |
| [`geschenkerutsche`](vorschau/advent/geschenkerutsche_64x16_vorschau.gif) | Advent | parcel slide | 70.7 |
| [`schlitten_waschanlage`](vorschau/advent/schlitten_waschanlage_64x16_vorschau.gif) | Advent | sleigh car wash | 73.0 |
| [`rentier_schmiede`](vorschau/advent/rentier_schmiede_64x16_vorschau.gif) | Advent | new horseshoes for a reindeer | 73.4 |
| [`schneeballkanone`](vorschau/winter/schneeballkanone_64x16_vorschau.gif) | Winter | snowball catapult | 75.6 |
| [`schneefrau`](vorschau/winter/schneefrau_64x16_vorschau.gif) | Winter | a snow woman for the snowman | 74.1 |
| [`lupe_schneeflocke`](vorschau/winter/lupe_schneeflocke_64x16_vorschau.gif) | Winter | snowflake under a magnifying glass | 74.4 |
| [`geschenke_verstecken`](vorschau/advent/geschenke_verstecken_64x16_vorschau.gif) | Advent | hiding the presents | 74.8 |
| [`christbaumkugel_spiegel`](vorschau/advent/christbaumkugel_spiegel_64x16_vorschau.gif) | Advent | reflection in a bauble | 74.3 |
| [`katze_im_karton`](vorschau/advent/katze_im_karton_64x16_vorschau.gif) | Advent | cat in the box | 70.2 |
| [`glocke_bescherung`](vorschau/weihnachten/glocke_bescherung_64x16_vorschau.gif) | Christmas | the bell rings for presents | 75.1 |
| [`familie_singt`](vorschau/weihnachten/familie_singt_64x16_vorschau.gif) | Christmas | family singing by the tree | 75.3 |
| [`papierberg`](vorschau/weihnachten/papierberg_64x16_vorschau.gif) | Christmas | dad buried in wrapping paper | 75.7 |
| [`ochs_und_esel`](vorschau/weihnachten/ochs_und_esel_64x16_vorschau.gif) | Christmas | ox and donkey at the manger | 74.9 |
| [`hirtenfeuer`](vorschau/weihnachten/hirtenfeuer_64x16_vorschau.gif) | Christmas | shepherds' fire and the star | 75.1 |
| [`kinoabend`](vorschau/silvester/kinoabend_64x16_vorschau.gif) | New Year's Eve | movie night | 75.9 |
| [`reste_essen`](vorschau/silvester/reste_essen_64x16_vorschau.gif) | New Year's Eve | late-night leftovers | 66.2 |
| [`silvesterlauf`](vorschau/silvester/silvesterlauf_64x16_vorschau.gif) | New Year's Eve | New Year's Eve run | 74.5 |
| [`rakete_kippt`](vorschau/silvester/rakete_kippt_64x16_vorschau.gif) | New Year's Eve | the rocket tips over | 71.1 |
| [`mitternachtsglocke`](vorschau/silvester/mitternachtsglocke_64x16_vorschau.gif) | New Year's Eve | midnight bell | 74.9 |
| [`geschenke_vertauscht`](vorschau/weihnachten/geschenke_vertauscht_64x16_vorschau.gif) | Christmas | swapped christmas presents | 74.3 |
| [`oma_strickt`](vorschau/advent/oma_strickt_64x16_vorschau.gif) | Advent | grandma knits a scarf | 74.1 |
| [`maus_lebkuchenhaus`](vorschau/advent/maus_lebkuchenhaus_64x16_vorschau.gif) | Advent | mouse in gingerbread house | 68.6 |
| [`rentier_tankstelle`](vorschau/advent/rentier_tankstelle_64x16_vorschau.gif) | Advent | reindeer refuel with carrots | 75.7 |
| [`troete`](vorschau/silvester/troete_64x16_vorschau.gif) | New Year's Eve | blower on the nose | 74.3 |
| [`luchs`](vorschau/winter/luchs_64x16_vorschau.gif) | Winter | lynx and snow hare | 67.2 |
| [`lametta`](vorschau/weihnachten/lametta_64x16_vorschau.gif) | Christmas | too much tinsel | 74.7 |
| [`bausatz_puff`](vorschau/weihnachten/bausatz_puff_64x16_vorschau.gif) | Christmas | the kit goes poof | 74.3 |
| [`gedicht_aufsagen`](vorschau/weihnachten/gedicht_aufsagen_64x16_vorschau.gif) | Christmas | the christmas poem | 74.4 |
| [`opa_marschmusik`](vorschau/weihnachten/opa_marschmusik_64x16_vorschau.gif) | Christmas | grandpa plays marching music | 74.8 |
| [`riesenschneeball`](vorschau/winter/riesenschneeball_64x16_vorschau.gif) | Winter | the giant snowball | 69.8 |
| [`koehler`](vorschau/heimat/koehler_64x16_vorschau.gif) | Winter | the charcoal burner | 74.4 |
| [`herbergssuche`](vorschau/weihnachten/herbergssuche_64x16_vorschau.gif) | Christmas | seeking shelter in bethlehem | 74.8 |
| [`weihnachtsmann_urlaub`](vorschau/silvester/weihnachtsmann_urlaub_64x16_vorschau.gif) | New Year's Eve | santa at the beach | 75.4 |
| [`szene_baumspitze`](vorschau/szenen/szene_baumspitze_64x16_vorschau.gif) | Christmas | the star goes on top of the tree | 61.2 |
| [`szene_drache`](vorschau/szenen/szene_drache_64x16_vorschau.gif) | Advent | the little dragon lights the candles | 55.6 |
| [`szene_eisbaerball`](vorschau/szenen/szene_eisbaerball_64x16_vorschau.gif) | Winter | careful, sleeping polar bear! | 75.2 |
| [`szene_eisenbahn`](vorschau/szenen/szene_eisenbahn_64x16_vorschau.gif) | Christmas | the present train | 72.5 |
| [`szene_glueckskleeblatt`](vorschau/szenen/szene_glueckskleeblatt_64x16_vorschau.gif) | New Year's Eve | it rains lucky clovers | 61.5 |
| [`szene_grosser_freund`](vorschau/szenen/szene_grosser_freund_64x16_vorschau.gif) | Christmas | the teddy protects the mouse | 70.8 |
| [`szene_herzrakete`](vorschau/szenen/szene_herzrakete_64x16_vorschau.gif) | New Year's Eve | the heart rocket | 58.1 |
| [`szene_rote_nase`](vorschau/szenen/szene_rote_nase_64x16_vorschau.gif) | Christmas | the red nose lights the way home | 74.0 |
| [`szene_rutschpartie`](vorschau/szenen/szene_rutschpartie_64x16_vorschau.gif) | Winter | penguin and polar bear slide across the ice | 61.6 |
| [`szene_schlittentausch`](vorschau/szenen/szene_schlittentausch_64x16_vorschau.gif) | Winter | now the dog does the pulling | 62.5 |
| [`szene_schneemann`](vorschau/szenen/szene_schneemann_64x16_vorschau.gif) | Winter | three snowballs become a snowman | 47.4 |
| [`szene_schneemann_wirft`](vorschau/szenen/szene_schneemann_wirft_64x16_vorschau.gif) | Winter | the snowman throws back | 68.7 |
| [`szene_schneemuetze`](vorschau/szenen/szene_schneemuetze_64x16_vorschau.gif) | Winter | the fox gets a snow cap | 71.9 |
| [`szene_schornstein`](vorschau/szenen/szene_schornstein_64x16_vorschau.gif) | Christmas | the chimney spits out the parcels | 49.6 |
| [`szene_sternenengel`](vorschau/szenen/szene_sternenengel_64x16_vorschau.gif) | Christmas | an angel lights the stars | 44.9 |
| [`szene_teddy`](vorschau/szenen/szene_teddy_64x16_vorschau.gif) | Christmas | what is wobbling in the present? | 67.5 |
| [`szene_treffer`](vorschau/szenen/szene_treffer_64x16_vorschau.gif) | Christmas | a snowball hits Santa | 62.3 |
| [`szene_versteckt`](vorschau/szenen/szene_versteckt_64x16_vorschau.gif) | Winter | the hare hides from the fox | 52.4 |
| [`szene_angelglueck`](vorschau/szenen/szene_angelglueck_64x16_vorschau.gif) | Winter | a boot on the hook | 73.7 |
| [`szene_falscher_pinguin`](vorschau/szenen/szene_falscher_pinguin_64x16_vorschau.gif) | Winter | one of them doesn't belong | 65.7 |
| [`szene_halbes_plaetzchen`](vorschau/szenen/szene_halbes_plaetzchen_64x16_vorschau.gif) | Christmas | the shared cookie | 57.2 |
| [`szene_paket_verloren`](vorschau/szenen/szene_paket_verloren_64x16_vorschau.gif) | Christmas | the lost parcel | 48.3 |
| [`szene_punktlandung`](vorschau/szenen/szene_punktlandung_64x16_vorschau.gif) | Winter | the perfect landing | 73.7 |
| [`szene_raketenschwein`](vorschau/szenen/szene_raketenschwein_64x16_vorschau.gif) | New Year's Eve | the pig with the rocket | 47.7 |
| [`szene_schaefchen`](vorschau/szenen/szene_schaefchen_64x16_vorschau.gif) | Winter | counting sheep | 74.5 |
| [`szene_schatten`](vorschau/szenen/szene_schatten_64x16_vorschau.gif) | Winter | the big shadow | 46.3 |
| [`szene_verzaubert`](vorschau/szenen/szene_verzaubert_64x16_vorschau.gif) | Winter | the wizard transforms too much | 64.2 |
| [`szene_wer_jagt_wen`](vorschau/szenen/szene_wer_jagt_wen_64x16_vorschau.gif) | Winter | who is chasing whom? | 38.4 |
| [`wolf`](vorschau/winter/wolf_64x16_vorschau.gif) | Winter | the wolf and the moon | 63.1 |
| [`sternenputzer`](vorschau/advent/sternenputzer_64x16_vorschau.gif) | Advent | the star polisher | 65.2 |
| [`himmelsampel`](vorschau/advent/himmelsampel_64x16_vorschau.gif) | Advent | red light in the sky | 61.4 |
| [`polonaise`](vorschau/silvester/polonaise_64x16_vorschau.gif) | New Year's Eve | the conga line | 61.9 |
| [`muetze_weg`](vorschau/winter/muetze_weg_64x16_vorschau.gif) | Winter | the hat is gone | 58.7 |
| [`verflogen`](vorschau/advent/verflogen_64x16_vorschau.gif) | Advent | santa got lost | 68.8 |
| [`hund_schneeball`](vorschau/winter/hund_schneeball_64x16_vorschau.gif) | Winter | where is the snowball? | 53.0 |
| [`schaf_verirrt`](vorschau/weihnachten/schaf_verirrt_64x16_vorschau.gif) | Christmas | the lost sheep | 65.9 |
| [`wildgaense`](vorschau/winter/wildgaense_64x16_vorschau.gif) | Winter | wild geese | 75.5 |
| [`geschenk_zu_gross`](vorschau/advent/geschenk_zu_gross_64x16_vorschau.gif) | Advent | the present is too big | 60.5 |
| [`familienfoto`](vorschau/weihnachten/familienfoto_64x16_vorschau.gif) | Christmas | the family photo | 75.1 |
| [`maulwurf`](vorschau/winter/maulwurf_64x16_vorschau.gif) | Winter | the mole is cold | 51.4 |
| [`eisberg`](vorschau/winter/eisberg_64x16_vorschau.gif) | Winter | the surfer | 71.5 |
| [`laternenumzug`](vorschau/winter/laternenumzug_64x16_vorschau.gif) | Winter | the lantern parade | 74.7 |
| [`baum_schief`](vorschau/advent/baum_schief_64x16_vorschau.gif) | Advent | the tree is crooked | 66.2 |
| [`sack_loch`](vorschau/advent/sack_loch_64x16_vorschau.gif) | Advent | a hole in the sack | 68.9 |
| [`spuren`](vorschau/winter/spuren_64x16_vorschau.gif) | Winter | tracks in the snow | 52.9 |
| [`waschbaer`](vorschau/winter/waschbaer_64x16_vorschau.gif) | Winter | the raccoon | 67.5 |
| [`yeti`](vorschau/winter/yeti_64x16_vorschau.gif) | Winter | the shy yeti | 74.1 |
| [`stromausfall`](vorschau/advent/stromausfall_64x16_vorschau.gif) | Advent | power cut | 74.7 |
| [`blockfloete`](vorschau/advent/blockfloete_64x16_vorschau.gif) | Advent | the recorder | 73.8 |
| [`skikurs`](vorschau/winter/skikurs_64x16_vorschau.gif) | Winter | the ski class | 61.1 |
| [`holzruecken`](vorschau/heimat/holzruecken_64x16_vorschau.gif) | Winter | the logging horse | 73.8 |
| [`sterntaler`](vorschau/advent/sterntaler_64x16_vorschau.gif) | Advent | the star money | 70.7 |
| [`schlittenschanze`](vorschau/winter/schlittenschanze_64x16_vorschau.gif) | Winter | the sled jump | 73.9 |
| [`warten_aufs_christkind`](vorschau/weihnachten/warten_aufs_christkind_64x16_vorschau.gif) | Christmas | waiting at the window | 47.2 |
| [`katze_schnee`](vorschau/winter/katze_schnee_64x16_vorschau.gif) | Winter | much too cold | 49.2 |
| [`losbude`](vorschau/advent/losbude_64x16_vorschau.gif) | Advent | first prize! | 70.7 |
| [`mistelzweig`](vorschau/advent/mistelzweig_64x16_vorschau.gif) | Advent | under the mistletoe | 68.8 |
| [`weihnachtsmann_waage`](vorschau/advent/weihnachtsmann_waage_64x16_vorschau.gif) | Advent | on the scales | 72.7 |
| [`mehlwolke`](vorschau/advent/mehlwolke_64x16_vorschau.gif) | Advent | achoo! | 57.6 |
| [`wichteltuer`](vorschau/advent/wichteltuer_64x16_vorschau.gif) | Advent | the elf door | 65.3 |
| [`handschuh`](vorschau/winter/handschuh_64x16_vorschau.gif) | Winter | a house of wool | 67.2 |
| [`roboter`](vorschau/weihnachten/roboter_64x16_vorschau.gif) | Christmas | batteries not included | 68.6 |
| [`malerwichtel`](vorschau/advent/malerwichtel_64x16_vorschau.gif) | Advent | freshly painted | 57.3 |
| [`knallbonbon`](vorschau/silvester/knallbonbon_64x16_vorschau.gif) | New Year's Eve | the cracker | 55.2 |
| [`schneelaterne`](vorschau/winter/schneelaterne_64x16_vorschau.gif) | Winter | the snow lantern | 68.4 |
| [`schneefraese`](vorschau/winter/schneefraese_64x16_vorschau.gif) | Winter | the snow blower | 74.2 |
| [`bernhardiner`](vorschau/winter/bernhardiner_64x16_vorschau.gif) | Winter | the St Bernard | 59.1 |
| [`heissluftballon`](vorschau/heimat/heissluftballon_64x16_vorschau.gif) | Winter | the hot-air balloon | 57.0 |
| [`leuchtturm`](vorschau/winter/leuchtturm_64x16_vorschau.gif) | Winter | the lighthouse | 72.4 |
| [`kaminstruempfe`](vorschau/advent/kaminstruempfe_64x16_vorschau.gif) | Advent | stockings by the fire | 67.2 |
| [`sternwarte`](vorschau/advent/sternwarte_64x16_vorschau.gif) | Winter | the observatory | 75.7 |
| [`pirouette`](vorschau/winter/pirouette_64x16_vorschau.gif) | Winter | the pirouette | 71.0 |
| [`snowboard`](vorschau/winter/snowboard_64x16_vorschau.gif) | Winter | the big jump | 70.8 |
| [`rehe`](vorschau/winter/rehe_64x16_vorschau.gif) | Winter | deer at the edge of the forest | 69.0 |
| [`meisenknoedel`](vorschau/winter/meisenknoedel_64x16_vorschau.gif) | Winter | the suet ball | 75.4 |
| [`narwal`](vorschau/winter/narwal_64x16_vorschau.gif) | Winter | the duel of the narwhals | 74.6 |
| [`zuckerwatte`](vorschau/advent/zuckerwatte_64x16_vorschau.gif) | Advent | candyfloss | 66.7 |
| [`dominosteine`](vorschau/advent/dominosteine_64x16_vorschau.gif) | Advent | the dominoes | 63.5 |
| [`kakao`](vorschau/advent/kakao_64x16_vorschau.gif) | Advent | a bath in cocoa | 60.8 |
| [`weihnachtsmann_friseur`](vorschau/advent/weihnachtsmann_friseur_64x16_vorschau.gif) | Advent | at the barber's | 68.8 |
| [`unter_dem_eis`](vorschau/winter/unter_dem_eis_64x16_vorschau.gif) | Winter | under the ice | 57.2 |
| [`biber`](vorschau/winter/biber_64x16_vorschau.gif) | Winter | the beaver | 73.1 |
| [`glockenspiel`](vorschau/advent/glockenspiel_64x16_vorschau.gif) | Advent | the carillon | 72.8 |
| [`siebenschlaefer`](vorschau/winter/siebenschlaefer_64x16_vorschau.gif) | Winter | the dormouse | 61.5 |
| [`auto_freikratzen`](vorschau/winter/auto_freikratzen_64x16_vorschau.gif) | Winter | the wrong car | 67.7 |
| [`eisschnitzer`](vorschau/winter/eisschnitzer_64x16_vorschau.gif) | Winter | the ice sculptor | 61.5 |
| [`fackelabfahrt`](vorschau/heimat/fackelabfahrt_64x16_vorschau.gif) | Winter | the torchlight descent | 63.0 |
| [`baumabholung`](vorschau/silvester/baumabholung_64x16_vorschau.gif) | New Year's Eve | tree collection | 55.4 |
| [`schaukelpferd`](vorschau/advent/schaukelpferd_64x16_vorschau.gif) | Advent | the rocking horse | 53.8 |
| [`zinnsoldaten`](vorschau/advent/zinnsoldaten_64x16_vorschau.gif) | Advent | the tin soldiers | 42.4 |
| [`polarstation`](vorschau/winter/polarstation_64x16_vorschau.gif) | Winter | the polar station | 59.8 |
| [`eismaschine`](vorschau/winter/eismaschine_64x16_vorschau.gif) | Winter | the ice resurfacer | 65.7 |
| [`frau_holle`](vorschau/winter/frau_holle_64x16_vorschau.gif) | Winter | Mother Holle | 74.9 |
| [`teddy_naehen`](vorschau/advent/teddy_naehen_64x16_vorschau.gif) | Advent | mending the teddy | 74.7 |
| [`sessellift`](vorschau/heimat/sessellift_64x16_vorschau.gif) | Winter | the chairlift | 67.8 |
| [`wetterhaeuschen`](vorschau/heimat/wetterhaeuschen_64x16_vorschau.gif) | Winter | the weather house | 75.4 |
| [`neujahrsmorgen`](vorschau/silvester/neujahrsmorgen_64x16_vorschau.gif) | New Year's Eve | New Year's morning | 70.1 |
| [`umtausch`](vorschau/silvester/umtausch_64x16_vorschau.gif) | New Year's Eve | the swap | 49.2 |
| [`fledermaus`](vorschau/winter/fledermaus_64x16_vorschau.gif) | Winter | awake too early | 70.8 |
| [`crepes`](vorschau/advent/crepes_64x16_vorschau.gif) | Advent | the flying crêpe | 67.3 |
| [`skiurlaub_stau`](vorschau/silvester/skiurlaub_stau_64x16_vorschau.gif) | New Year's Eve | the traffic jam | 75.4 |
| [`strassenbahn`](vorschau/advent/strassenbahn_64x16_vorschau.gif) | Winter | the tram | 59.2 |
| [`schokobrunnen`](vorschau/advent/schokobrunnen_64x16_vorschau.gif) | Advent | the chocolate fountain | 66.9 |
| [`bienenstock`](vorschau/winter/bienenstock_64x16_vorschau.gif) | Winter | inside the beehive | 75.3 |
| [`dorfbrunnen`](vorschau/heimat/dorfbrunnen_64x16_vorschau.gif) | Winter | the frozen fountain | 63.6 |
| [`nebelmeer`](vorschau/heimat/nebelmeer_64x16_vorschau.gif) | Winter | the sea of fog | 64.0 |
| [`kachelofen`](vorschau/heimat/kachelofen_64x16_vorschau.gif) | Winter | by the tiled stove | 66.4 |
| [`schneegloeckchen`](vorschau/winter/schneegloeckchen_64x16_vorschau.gif) | Winter | the snowdrop | 61.5 |
| [`himmelsbaeckerei`](vorschau/advent/himmelsbaeckerei_64x16_vorschau.gif) | Advent | the heavenly bakery | 63.8 |
| [`berghuette`](vorschau/heimat/berghuette_64x16_vorschau.gif) | Winter | the mountain hut | 62.6 |
| [`puppenhaus`](vorschau/weihnachten/puppenhaus_64x16_vorschau.gif) | Christmas | the doll's house | 44.6 |
| [`spritzgebaeck`](vorschau/advent/spritzgebaeck_64x16_vorschau.gif) | Advent | piped biscuits | 62.8 |
| [`eispalast`](vorschau/winter/eispalast_64x16_vorschau.gif) | Winter | the ice palace | 50.2 |
| [`eichelhaeher`](vorschau/winter/eichelhaeher_64x16_vorschau.gif) | Winter | the jay | 60.0 |
| [`schaufenster`](vorschau/advent/schaufenster_64x16_vorschau.gif) | Advent | at the shop window | 62.0 |
| [`duftorange`](vorschau/advent/duftorange_64x16_vorschau.gif) | Advent | the pomander | 59.5 |
| [`zuckerstangen`](vorschau/advent/zuckerstangen_64x16_vorschau.gif) | Advent | candy canes | 48.9 |
| [`dreikoenigskuchen`](vorschau/silvester/dreikoenigskuchen_64x16_vorschau.gif) | New Year's Eve | the king cake | 54.3 |
| [`waffeleisen`](vorschau/advent/waffeleisen_64x16_vorschau.gif) | Advent | the waffle iron | 49.4 |
| [`schnapsbrenner`](vorschau/heimat/schnapsbrenner_64x16_vorschau.gif) | Winter | the distiller | 62.7 |
| [`altes_neues_jahr`](vorschau/silvester/altes_neues_jahr_64x16_vorschau.gif) | New Year's Eve | old year, new year | 65.2 |
| [`zwoelf_trauben`](vorschau/silvester/zwoelf_trauben_64x16_vorschau.gif) | New Year's Eve | twelve grapes | 74.7 |
| [`drohnenshow`](vorschau/silvester/drohnenshow_64x16_vorschau.gif) | New Year's Eve | the drone show | 57.8 |
| [`feuerwerk_all`](vorschau/silvester/feuerwerk_all_64x16_vorschau.gif) | New Year's Eve | fireworks from space | 73.8 |
| [`fast_geschafft`](vorschau/silvester/fast_geschafft_64x16_vorschau.gif) | New Year's Eve | almost made it | 63.4 |
| [`vorsaetze`](vorschau/silvester/vorsaetze_64x16_vorschau.gif) | New Year's Eve | good resolutions | 44.7 |
| [`butler_tiger`](vorschau/silvester/butler_tiger_64x16_vorschau.gif) | New Year's Eve | the butler and the tiger skin | 44.5 |
| [`korken_mond`](vorschau/silvester/korken_mond_64x16_vorschau.gif) | New Year's Eve | cork to the moon | 70.0 |
| [`fotobox`](vorschau/silvester/fotobox_64x16_vorschau.gif) | New Year's Eve | the photo booth | 70.7 |
| [`walzer`](vorschau/silvester/walzer_64x16_vorschau.gif) | New Year's Eve | midnight waltz | 55.8 |
| [`karaoke`](vorschau/silvester/karaoke_64x16_vorschau.gif) | New Year's Eve | grandpa sings karaoke | 66.8 |
| [`glueckskeks`](vorschau/silvester/glueckskeks_64x16_vorschau.gif) | New Year's Eve | the fortune cookie | 74.1 |
| [`ballonregen`](vorschau/silvester/ballonregen_64x16_vorschau.gif) | New Year's Eve | balloon shower | 71.1 |
| [`zunge_laterne`](vorschau/winter/zunge_laterne_64x16_vorschau.gif) | Winter | tongue on the lamp post | 56.2 |
| [`mammut`](vorschau/winter/mammut_64x16_vorschau.gif) | Winter | the mammoth | 74.5 |
| [`endlos_schal`](vorschau/winter/endlos_schal_64x16_vorschau.gif) | Winter | the endless scarf | 60.1 |
| [`bus_verschneit`](vorschau/winter/bus_verschneit_64x16_vorschau.gif) | Winter | where is the bus? | 65.8 |
| [`thermometer`](vorschau/winter/thermometer_64x16_vorschau.gif) | Winter | the shivering thermometer | 70.0 |
| [`schneekanone`](vorschau/winter/schneekanone_64x16_vorschau.gif) | Winter | the snow cannon | 71.9 |
| [`biathlon`](vorschau/winter/biathlon_64x16_vorschau.gif) | Winter | biathlon | 54.2 |
| [`eisklettern`](vorschau/winter/eisklettern_64x16_vorschau.gif) | Winter | the frozen waterfall | 75.1 |
| [`eissegeln`](vorschau/winter/eissegeln_64x16_vorschau.gif) | Winter | the ice yacht | 62.5 |
| [`skijoering`](vorschau/winter/skijoering_64x16_vorschau.gif) | Winter | skijoring | 51.2 |
| [`lawinenhund`](vorschau/winter/lawinenhund_64x16_vorschau.gif) | Winter | the avalanche dog | 63.5 |
| [`steinboecke`](vorschau/winter/steinboecke_64x16_vorschau.gif) | Winter | the ibexes | 53.4 |
| [`murmeltiere`](vorschau/winter/murmeltiere_64x16_vorschau.gif) | Winter | the marmots | 65.4 |
| [`schneeeule`](vorschau/winter/schneeeule_64x16_vorschau.gif) | Winter | the snowy owl | 49.7 |
| [`alphorn`](vorschau/winter/alphorn_64x16_vorschau.gif) | Winter | the alphorn | 75.3 |
| [`stromzaehler`](vorschau/advent/stromzaehler_64x16_vorschau.gif) | Advent | The meter goes crazy | 72.7 |
| [`pv_schnee`](vorschau/winter/pv_schnee_64x16_vorschau.gif) | Winter | Snow on the solar roof | 74.0 |
| [`geschenkpapier_zu_kurz`](vorschau/advent/geschenkpapier_zu_kurz_64x16_vorschau.gif) | Advent | The wrapping paper is too short | 37.2 |
| [`gans_flieht`](vorschau/advent/gans_flieht_64x16_vorschau.gif) | Advent | The Christmas goose escapes | 49.3 |
| [`lebkuchenmann`](vorschau/advent/lebkuchenmann_64x16_vorschau.gif) | Advent | The gingerbread man runs away | 57.1 |
| [`saugroboter`](vorschau/advent/saugroboter_64x16_vorschau.gif) | Advent | The robot vacuum and the Christmas tree | 49.4 |
| [`hund_pulli`](vorschau/advent/hund_pulli_64x16_vorschau.gif) | Advent | The dog in the Christmas jumper | 66.8 |
| [`weihnachtsmann_navi`](vorschau/advent/weihnachtsmann_navi_64x16_vorschau.gif) | Advent | Santa follows the satnav | 46.5 |
| [`tanne_waechst`](vorschau/advent/tanne_waechst_64x16_vorschau.gif) | Advent | The fir tree grows | 29.7 |
| [`socken_wichtel`](vorschau/advent/socken_wichtel_64x16_vorschau.gif) | Advent | The sock elf | 58.0 |
| [`paketnachbar`](vorschau/advent/paketnachbar_64x16_vorschau.gif) | Advent | The parcel neighbour | 61.7 |
| [`raumstation`](vorschau/advent/raumstation_64x16_vorschau.gif) | Advent | Christmas on the space station | 70.3 |
| [`flockenfabrik`](vorschau/advent/flockenfabrik_64x16_vorschau.gif) | Advent | The snowflake factory | 60.7 |
| [`keksdose_naehzeug`](vorschau/advent/keksdose_naehzeug_64x16_vorschau.gif) | Advent | The cookie tin | 61.7 |
| [`lichterkette_birne`](vorschau/advent/lichterkette_birne_64x16_vorschau.gif) | Advent | The one broken bulb | 41.6 |
| [`lastenrad_baum`](vorschau/advent/lastenrad_baum_64x16_vorschau.gif) | Advent | The tree on the cargo bike | 63.8 |
| [`krippe_dino`](vorschau/weihnachten/krippe_dino_64x16_vorschau.gif) | Christmas | The dino in the nativity scene | 73.6 |
| [`rauchmelder`](vorschau/advent/rauchmelder_64x16_vorschau.gif) | Advent | The smoke alarm | 49.3 |
| [`stiefel_riesig`](vorschau/advent/stiefel_riesig_64x16_vorschau.gif) | Advent | The giant boot | 65.3 |
| [`paketdrohne`](vorschau/advent/paketdrohne_64x16_vorschau.gif) | Advent | The delivery drone | 60.3 |
| [`videoanruf`](vorschau/weihnachten/videoanruf_64x16_vorschau.gif) | Christmas | Video call with Grandma | 61.7 |
| [`wunschflieger`](vorschau/advent/wunschflieger_64x16_vorschau.gif) | Advent | The wish plane | 45.2 |
| [`pauker`](vorschau/weihnachten/pauker_64x16_vorschau.gif) | Christmas | The timpanist | 73.4 |
| [`tassenpfand`](vorschau/advent/tassenpfand_64x16_vorschau.gif) | Advent | The tower of mugs | 65.4 |
| [`strafzettel`](vorschau/advent/strafzettel_64x16_vorschau.gif) | Advent | The parking ticket | 59.5 |
| [`baum_treppenhaus`](vorschau/advent/baum_treppenhaus_64x16_vorschau.gif) | Advent | The tree on a rope | 72.9 |
| [`tv_kamin`](vorschau/advent/tv_kamin_64x16_vorschau.gif) | Advent | The TV fireplace | 39.2 |
| [`ausziehtisch`](vorschau/weihnachten/ausziehtisch_64x16_vorschau.gif) | Christmas | The extending table | 29.4 |
| [`milch_kekse`](vorschau/weihnachten/milch_kekse_64x16_vorschau.gif) | Christmas | Milk and cookies | 61.2 |
| [`landebahn`](vorschau/advent/landebahn_64x16_vorschau.gif) | Advent | The runway | 70.9 |
| [`selfie`](vorschau/advent/selfie_64x16_vorschau.gif) | Advent | The selfie | 59.0 |
| [`hausakku_licht`](vorschau/advent/hausakku_licht_64x16_vorschau.gif) | Advent | The home battery at night | 54.3 |
| [`waermepumpe`](vorschau/winter/waermepumpe_64x16_vorschau.gif) | Winter | The heat pump defrosts | 58.1 |
| [`wallbox_schnee`](vorschau/winter/wallbox_schnee_64x16_vorschau.gif) | Winter | Charging in the snow | 70.5 |
| [`karottendieb`](vorschau/winter/karottendieb_64x16_vorschau.gif) | Winter | The carrot thief | 57.2 |
| [`eis_peitsche`](vorschau/winter/eis_peitsche_64x16_vorschau.gif) | Winter | Crack the whip | 67.7 |
| [`laufhilfe_pinguin`](vorschau/winter/laufhilfe_pinguin_64x16_vorschau.gif) | Winter | The penguin skating aid | 66.3 |
| [`streusalz`](vorschau/winter/streusalz_64x16_vorschau.gif) | Winter | The road salt | 44.1 |
| [`eiszapfen_xylophon`](vorschau/winter/eiszapfen_xylophon_64x16_vorschau.gif) | Winter | The icicle xylophone | 44.7 |
| [`rodeln_badewanne`](vorschau/winter/rodeln_badewanne_64x16_vorschau.gif) | Winter | Sledging in a bathtub | 49.2 |
| [`curling`](vorschau/winter/curling_64x16_vorschau.gif) | Winter | Curling | 73.2 |
| [`heizung_entlueften`](vorschau/winter/heizung_entlueften_64x16_vorschau.gif) | Winter | Bleeding the radiator | 30.7 |
| [`hund_ohrenschuetzer`](vorschau/silvester/hund_ohrenschuetzer_64x16_vorschau.gif) | New Year's Eve | Earmuffs for the dog | 60.2 |
| [`gym_januar`](vorschau/silvester/gym_januar_64x16_vorschau.gif) | New Year's Eve | New Year's resolutions | 72.5 |
| [`luftschlangen`](vorschau/silvester/luftschlangen_64x16_vorschau.gif) | New Year's Eve | Party streamers | 70.8 |
| [`welcher_tag`](vorschau/silvester/welcher_tag_64x16_vorschau.gif) | New Year's Eve | What day is it? | 45.8 |
| [`sekt_schnee`](vorschau/silvester/sekt_schnee_64x16_vorschau.gif) | New Year's Eve | The forgotten bubbly | 23.3 |
| [`abreisskalender`](vorschau/silvester/abreisskalender_64x16_vorschau.gif) | New Year's Eve | The last page | 39.8 |
| [`kerze_trick`](vorschau/advent/kerze_trick_64x16_vorschau.gif) | Advent | The trick candle | 36.1 |
| [`paket_welpe`](vorschau/weihnachten/paket_welpe_64x16_vorschau.gif) | Christmas | The wobbling parcel | 69.3 |
| [`schneemann_lichter`](vorschau/advent/schneemann_lichter_64x16_vorschau.gif) | Advent | The glowing snowman | 69.2 |
| [`wm_training`](vorschau/advent/wm_training_64x16_vorschau.gif) | Advent | Chimney training | 42.4 |
| [`leiter_stern`](vorschau/advent/leiter_stern_64x16_vorschau.gif) | Advent | The star in the window | 56.5 |
| [`geschenk_rollt`](vorschau/advent/geschenk_rollt_64x16_vorschau.gif) | Advent | The rolling present | 51.7 |
| [`glitzer`](vorschau/advent/glitzer_64x16_vorschau.gif) | Advent | Glitter everywhere | 65.2 |
| [`papierflocke`](vorschau/advent/papierflocke_64x16_vorschau.gif) | Advent | The paper snowflake | 42.8 |
| [`wichtel_teelicht`](vorschau/advent/wichtel_teelicht_64x16_vorschau.gif) | Advent | The elves' campfire | 42.2 |
| [`nachtschicht`](vorschau/advent/nachtschicht_64x16_vorschau.gif) | Advent | The night shift | 55.2 |
| [`papierrolle`](vorschau/advent/papierrolle_64x16_vorschau.gif) | Advent | The runaway roll | 52.1 |
| [`fenstersingen`](vorschau/advent/fenstersingen_64x16_vorschau.gif) | Advent | The singing house | 43.6 |
| [`dose_versteckt`](vorschau/advent/dose_versteckt_64x16_vorschau.gif) | Advent | The hidden tin | 48.0 |
| [`baeuchlings`](vorschau/winter/baeuchlings_64x16_vorschau.gif) | Winter | Belly sliding | 63.8 |
| [`hirsch_lichter`](vorschau/winter/hirsch_lichter_64x16_vorschau.gif) | Winter | The festive deer | 72.8 |
| [`schneemann_kuehlschrank`](vorschau/winter/schneemann_kuehlschrank_64x16_vorschau.gif) | Winter | The fridge | 45.6 |
| [`angel_stiefel`](vorschau/winter/angel_stiefel_64x16_vorschau.gif) | Winter | The big catch | 41.5 |
| [`tarnung`](vorschau/winter/tarnung_64x16_vorschau.gif) | Winter | Perfect camouflage | 35.6 |
| [`rauf_und_runter`](vorschau/winter/rauf_und_runter_64x16_vorschau.gif) | Winter | Up and down | 39.2 |
| [`eingeschneit_schlafen`](vorschau/winter/eingeschneit_schlafen_64x16_vorschau.gif) | Winter | Snowed in | 41.4 |
| [`katze_feuerwerk`](vorschau/silvester/katze_feuerwerk_64x16_vorschau.gif) | New Year's Eve | The firework cat | 45.1 |
| [`ziffern_tausch`](vorschau/silvester/ziffern_tausch_64x16_vorschau.gif) | New Year's Eve | The new digit | 57.6 |
| [`sektpyramide`](vorschau/silvester/sektpyramide_64x16_vorschau.gif) | New Year's Eve | The champagne tower | 68.1 |
| [`wecker_mitternacht`](vorschau/silvester/wecker_mitternacht_64x16_vorschau.gif) | New Year's Eve | The dog celebrates | 69.3 |
| [`atemwolken`](vorschau/winter/atemwolken_64x16_vorschau.gif) | Winter | Frosty breath | 36.5 |
| [`pinguin_haltestelle`](vorschau/winter/pinguin_haltestelle_64x16_vorschau.gif) | Winter | The bus stop | 43.4 |
| [`fisch_im_eis`](vorschau/winter/fisch_im_eis_64x16_vorschau.gif) | Winter | The fish in the ice | 38.4 |
| [`konfetti_ueberall`](vorschau/silvester/konfetti_ueberall_64x16_vorschau.gif) | New Year's Eve | Confetti everywhere | 70.4 |
| [`spielzeug_nacht`](vorschau/advent/spielzeug_nacht_64x16_vorschau.gif) | Advent | When everyone is asleep | 75.3 |
| [`engel_schneeball`](vorschau/advent/engel_schneeball_64x16_vorschau.gif) | Advent | Snowballs from above | 62.5 |
| [`wichtel_verstecken`](vorschau/advent/wichtel_verstecken_64x16_vorschau.gif) | Advent | Hide and seek in the workshop | 52.7 |
| [`schneemannchor`](vorschau/advent/schneemannchor_64x16_vorschau.gif) | Advent | The snowman choir | 66.6 |
| [`stern_verloren`](vorschau/advent/stern_verloren_64x16_vorschau.gif) | Advent | The lost star | 53.1 |
| [`mondschaukel`](vorschau/advent/mondschaukel_64x16_vorschau.gif) | Advent | The moon swing | 43.8 |
| [`geschenk_schuetteln`](vorschau/advent/geschenk_schuetteln_64x16_vorschau.gif) | Advent | Just a little shake | 64.0 |
| [`paketturm`](vorschau/advent/paketturm_64x16_vorschau.gif) | Advent | The parcel tower | 36.3 |
| [`stiefel_bett`](vorschau/advent/stiefel_bett_64x16_vorschau.gif) | Advent | The boot bed | 34.5 |
| [`lebkuchen_tanz`](vorschau/advent/lebkuchen_tanz_64x16_vorschau.gif) | Advent | Fresh from the oven | 35.4 |
| [`mini_schneemann`](vorschau/advent/mini_schneemann_64x16_vorschau.gif) | Advent | A friend for the snowman | 50.5 |
| [`kugel_katze`](vorschau/advent/kugel_katze_64x16_vorschau.gif) | Advent | That bauble has to go | 41.9 |
| [`springteufel`](vorschau/advent/springteufel_64x16_vorschau.gif) | Advent | Jack-in-the-box | 42.7 |
| [`stecker_katze`](vorschau/advent/stecker_katze_64x16_vorschau.gif) | Advent | Who pulled the plug? | 61.6 |
| [`drache_kerzen`](vorschau/advent/drache_kerzen_64x16_vorschau.gif) | Advent | Fire away in Advent | 36.7 |
| [`hund_bestochen`](vorschau/advent/hund_bestochen_64x16_vorschau.gif) | Advent | The bribed watchdog | 57.6 |
| [`briefregen`](vorschau/advent/briefregen_64x16_vorschau.gif) | Advent | Raining wish lists | 46.8 |
| [`lange_liste`](vorschau/advent/lange_liste_64x16_vorschau.gif) | Advent | The long list | 58.2 |
| [`rentier_abschlepp`](vorschau/advent/rentier_abschlepp_64x16_vorschau.gif) | Advent | Reindeer tow service | 59.7 |
| [`sterne_aufhaengen`](vorschau/advent/sterne_aufhaengen_64x16_vorschau.gif) | Advent | Who hangs up the stars? | 35.5 |
| [`gloeckner`](vorschau/advent/gloeckner_64x16_vorschau.gif) | Advent | The elf clapper | 46.1 |
| [`schneemann_besuch`](vorschau/advent/schneemann_besuch_64x16_vorschau.gif) | Advent | Visiting the fireplace | 45.0 |
| [`robbe_ball`](vorschau/winter/robbe_ball_64x16_vorschau.gif) | Winter | The ball artist | 53.6 |
| [`spatzen_plustern`](vorschau/winter/spatzen_plustern_64x16_vorschau.gif) | Winter | All puffed up | 56.9 |
| [`pinguin_kette`](vorschau/winter/pinguin_kette_64x16_vorschau.gif) | Winter | Who dares? | 52.2 |
| [`schwan_landung`](vorschau/winter/schwan_landung_64x16_vorschau.gif) | Winter | Landing on ice | 42.9 |
| [`hase_haken`](vorschau/winter/hase_haken_64x16_vorschau.gif) | Winter | The dodge | 42.4 |
| [`scholle_kippt`](vorschau/winter/scholle_kippt_64x16_vorschau.gif) | Winter | The wobbly ice floe | 47.7 |
| [`hund_buddelt`](vorschau/winter/hund_buddelt_64x16_vorschau.gif) | Winter | The summer ball | 43.0 |
| [`mond_heulen`](vorschau/winter/mond_heulen_64x16_vorschau.gif) | Winter | Answer from the hill | 55.2 |
| [`baerchen_nachmachen`](vorschau/winter/baerchen_nachmachen_64x16_vorschau.gif) | Winter | Just like Mum | 34.8 |
| [`heuler_mama`](vorschau/winter/heuler_mama_64x16_vorschau.gif) | Winter | Waiting at the ice hole | 36.1 |
| [`pflughaufen`](vorschau/winter/pflughaufen_64x16_vorschau.gif) | Winter | The giant pile | 74.2 |
| [`auto_schieben`](vorschau/winter/auto_schieben_64x16_vorschau.gif) | Winter | Everyone push | 71.0 |
| [`drache_taut`](vorschau/winter/drache_taut_64x16_vorschau.gif) | Winter | Dragon gritting service | 52.8 |
| [`schlittenzug`](vorschau/winter/schlittenzug_64x16_vorschau.gif) | Winter | The sledge train | 68.6 |
| [`gipfelglueck`](vorschau/winter/gipfelglueck_64x16_vorschau.gif) | Winter | Above the sea of fog | 58.7 |
| [`tierbaum`](vorschau/advent/tierbaum_64x16_vorschau.gif) | Advent | A tree for the animals | 48.0 |
| [`eisbaer_muetze`](vorschau/advent/eisbaer_muetze_64x16_vorschau.gif) | Advent | The polar bear in a hat | 36.7 |
| [`wm_eislauf`](vorschau/advent/wm_eislauf_64x16_vorschau.gif) | Advent | Pirouette with a bump | 56.4 |
| [`maeusebaum`](vorschau/advent/maeusebaum_64x16_vorschau.gif) | Advent | The mice's Christmas tree | 44.9 |
| [`nuss_schmuck`](vorschau/advent/nuss_schmuck_64x16_vorschau.gif) | Advent | The nut thief | 44.5 |
| [`rentierstall`](vorschau/advent/rentierstall_64x16_vorschau.gif) | Advent | The snorer | 55.5 |
| [`baum_tanzt`](vorschau/advent/baum_tanzt_64x16_vorschau.gif) | Advent | The dancing Christmas tree | 66.0 |
| [`muensterturm`](vorschau/heimat/muensterturm_64x16_vorschau.gif) | Winter | The minster tower | 61.4 |
| [`fasnet_abstauben`](vorschau/heimat/fasnet_abstauben_64x16_vorschau.gif) | Winter | Dusting off the carnival costume | 51.6 |
| [`ravennaschlucht`](vorschau/heimat/ravennaschlucht_64x16_vorschau.gif) | Winter | Christmas market in the gorge | 70.9 |
| [`vesperbrett`](vorschau/heimat/vesperbrett_64x16_vorschau.gif) | Winter | The snack board | 49.7 |
| [`hirschsprung`](vorschau/heimat/hirschsprung_64x16_vorschau.gif) | Winter | The stag's leap | 42.9 |
| [`badnerlied`](vorschau/heimat/badnerlied_64x16_vorschau.gif) | Winter | The Baden anthem | 61.9 |
| [`christbaum_schlagen`](vorschau/heimat/christbaum_schlagen_64x16_vorschau.gif) | Winter | Cutting our own Christmas tree | 71.7 |
| [`kastelburg`](vorschau/heimat/kastelburg_64x16_vorschau.gif) | Winter | Torch walk to the castle ruin | 61.7 |
| [`kandelhexe`](vorschau/heimat/kandelhexe_64x16_vorschau.gif) | Winter | The witch over the Kandel | 60.2 |
| [`edelsteinschleifer`](vorschau/heimat/edelsteinschleifer_64x16_vorschau.gif) | Winter | The gem cutter | 42.0 |
| [`elztalbahn`](vorschau/heimat/elztalbahn_64x16_vorschau.gif) | Winter | The train in the valley | 54.5 |
| [`elz_enten`](vorschau/heimat/elz_enten_64x16_vorschau.gif) | Winter | Ducks on the river | 40.9 |
| [`raureif`](vorschau/winter/raureif_64x16_vorschau.gif) | Winter | hoarfrost grows overnight, a robin shakes it off | 51.8 |
| [`baer_winterschlaf`](vorschau/winter/baer_winterschlaf_64x16_vorschau.gif) | Winter | the bear throws the alarm clock out of its den and sleeps on | 69.2 |
| [`schneemann_urlaub`](vorschau/winter/schneemann_urlaub_64x16_vorschau.gif) | Winter | the snowman rides a refrigerated van to the beach | 39.3 |
| [`schindelmacher`](vorschau/winter/schindelmacher_64x16_vorschau.gif) | Winter | splitting shingles and roofing the house before the snow comes | 71.4 |
| [`smarthome_licht`](vorschau/advent/smarthome_licht_64x16_vorschau.gif) | New Year's Eve | the app-controlled fairy lights blink wrongly at midnight | 61.0 |
| [`mitternachtskuss`](vorschau/silvester/mitternachtskuss_64x16_vorschau.gif) | New Year's Eve | two snowmen kiss, their carrot noses fly off | 53.0 |
| [`weihnachtsschnee`](vorschau/weihnachten/weihnachtsschnee_64x16_vorschau.gif) | Christmas | snow at last on Christmas Day, the children dance | 73.8 |
| [`schneemann_wunderkerze`](vorschau/silvester/schneemann_wunderkerze_64x16_vorschau.gif) | New Year's Eve | the sparkler burns down and the snowman's carrot nose thaws | 51.2 |
| [`feuerwerk_eis`](vorschau/silvester/feuerwerk_eis_64x16_vorschau.gif) | New Year's Eve | skating at midnight, the fireworks reflected in the ice | 68.0 |
| [`tischbombe`](vorschau/silvester/tischbombe_64x16_vorschau.gif) | New Year's Eve | the party bomb goes off and everyone wears a hat, the cat too | 66.2 |
| [`silvesterschnee`](vorschau/silvester/silvesterschnee_64x16_vorschau.gif) | New Year's Eve | snow starts at midnight, fireworks glowing through the flakes | 68.9 |
| [`neujahrskonzert`](vorschau/silvester/neujahrskonzert_64x16_vorschau.gif) | New Year's Eve | the family claps along to the New Year's concert, the dog wags | 74.9 |
| [`letzte_sonne`](vorschau/silvester/letzte_sonne_64x16_vorschau.gif) | New Year's Eve | the last sun of the year sets behind the mountains | 10.9 |
| [`raketenkiste`](vorschau/silvester/raketenkiste_64x16_vorschau.gif) | New Year's Eve | Grandpa trips with the box of rockets, the dog fetches them back | 48.6 |
| [`nordlicht_neujahr`](vorschau/silvester/nordlicht_neujahr_64x16_vorschau.gif) | New Year's Eve | polar bears watch the northern lights and the fireworks | 73.4 |
| [`wunderkerzen_welle`](vorschau/silvester/wunderkerzen_welle_64x16_vorschau.gif) | New Year's Eve | a wave of sparks runs along a row of children's sparklers | 61.4 |
| [`boeller_faehnchen`](vorschau/silvester/boeller_faehnchen_64x16_vorschau.gif) | New Year's Eve | the street's biggest banger only pops out a little flag | 63.6 |
| [`jahreskerze`](vorschau/silvester/jahreskerze_64x16_vorschau.gif) | New Year's Eve | the candle of the old year goes out, one for the new year is lit | 65.5 |
| [`schneewipfel`](vorschau/winter/schneewipfel_64x16_vorschau.gif) | Winter | the squirrel leaps and the snow lands on the fox | 72.4 |
| [`baum_schuetteln`](vorschau/winter/baum_schuetteln_64x16_vorschau.gif) | Winter | the child shakes the tree and the snow lands on Dad | 48.1 |
| [`vogeltraenke`](vorschau/winter/vogeltraenke_64x16_vorschau.gif) | Winter | a sparrow wants a bath and skids across the frozen birdbath | 53.2 |
| [`welpe_versinkt`](vorschau/winter/welpe_versinkt_64x16_vorschau.gif) | Winter | the puppy dives into a snowdrift and only its tail wags | 35.4 |
| [`eishockey_teich`](vorschau/winter/eishockey_teich_64x16_vorschau.gif) | Winter | ice hockey on the pond, the dog fetches the puck | 40.2 |
| [`hase_schneehoehle`](vorschau/winter/hase_schneehoehle_64x16_vorschau.gif) | Winter | a hare digs a snow den while the fox passes by | 39.8 |
| [`hundegespann`](vorschau/winter/hundegespann_64x16_vorschau.gif) | Winter | the sled dogs dash off and the musher falls off the back | 46.4 |
| [`schneemann_schatten`](vorschau/winter/schneemann_schatten_64x16_vorschau.gif) | Winter | the snowman hops out of the sun into the shade of a tree | 43.7 |
| [`rehkitz_spiel`](vorschau/winter/rehkitz_spiel_64x16_vorschau.gif) | Winter | two young deer romp in the snow until their mother calls | 57.0 |
| [`schneemann_hut`](vorschau/winter/schneemann_hut_64x16_vorschau.gif) | Winter | the wind blows the snowman's hat onto the dog | 42.3 |
| [`wichtel_kufen`](vorschau/advent/wichtel_kufen_64x16_vorschau.gif) | Advent | freshly waxed, the sleigh whizzes off without Santa | 54.2 |
| [`nikolaus_opa`](vorschau/advent/nikolaus_opa_64x16_vorschau.gif) | Advent | St Nicholas loses his beard and the child recognises Grandpa | 65.7 |
| [`sterne_putzen`](vorschau/advent/sterne_putzen_64x16_vorschau.gif) | Advent | an angel polishes the stars and the last one shines brightest | 31.5 |
| [`zapfenwichtel`](vorschau/advent/zapfenwichtel_64x16_vorschau.gif) | Advent | a pine-cone elf the children made comes alive and hops away | 67.4 |
| [`schneeflocke_einzeln`](vorschau/advent/schneeflocke_einzeln_64x16_vorschau.gif) | Advent | a single snowflake drifts down onto a child's nose | 30.8 |
| [`adventskranz_wind`](vorschau/advent/adventskranz_wind_64x16_vorschau.gif) | Advent | the wind blows out the Advent candles, then the cat does too | 59.8 |
| [`pyramide_hebt_ab`](vorschau/advent/pyramide_hebt_ab_64x16_vorschau.gif) | Advent | the Christmas pyramid spins so fast it takes off | 66.4 |
| [`pfotenkeks`](vorschau/advent/pfotenkeks_64x16_vorschau.gif) | Advent | the cat walks over the dough and the best biscuit has a paw print | 54.9 |
| [`sack_zu_schwer`](vorschau/advent/sack_zu_schwer_64x16_vorschau.gif) | Advent | the sack is too heavy, then lifts all the helpers into the air | 54.7 |
| [`kerzenrennen`](vorschau/advent/kerzenrennen_64x16_vorschau.gif) | Advent | four candles race to burn down and the smallest lasts longest | 22.1 |
| [`vogelscheuche`](vorschau/winter/vogelscheuche_64x16_vorschau.gif) | Winter | the scarecrow gets a hat and three crows settle on it | 41.3 |
| [`rauchtiere`](vorschau/winter/rauchtiere_64x16_vorschau.gif) | Winter | chimney smoke turns into a hare, a fish and a bird | 42.8 |
| [`fuchs_eingerollt`](vorschau/winter/fuchs_eingerollt_64x16_vorschau.gif) | Winter | the fox curls up and is slowly snowed under | 41.8 |
| [`schattenspiel`](vorschau/winter/schattenspiel_64x16_vorschau.gif) | Winter | by candlelight a hare, a bird and a dog dance as shadows | 43.7 |
| [`bergecho`](vorschau/winter/bergecho_64x16_vorschau.gif) | Winter | the echo comes back twice, the third time an ibex answers | 49.9 |
| [`marshmallows`](vorschau/winter/marshmallows_64x16_vorschau.gif) | Winter | a marshmallow catches fire and still tastes the best | 59.7 |
| [`dick_eingepackt`](vorschau/winter/dick_eingepackt_64x16_vorschau.gif) | Winter | the well-wrapped child rolls down the slope like a ball | 31.9 |
| [`katze_fenster`](vorschau/winter/katze_fenster_64x16_vorschau.gif) | Winter | the cat paws at the snowflakes on the other side of the window | 62.5 |
| [`hamster_backen`](vorschau/winter/hamster_backen_64x16_vorschau.gif) | Winter | the mouse stuffs its cheeks so full it no longer fits its hole | 30.3 |
| [`feuerwerk_see`](vorschau/silvester/feuerwerk_see_64x16_vorschau.gif) | New Year's Eve | fireworks reflect in the lake while a duck looks up and down | 26.2 |
| [`zeiger_schieben`](vorschau/silvester/zeiger_schieben_64x16_vorschau.gif) | New Year's Eve | the child moves the clock forward, Grandpa moves it back, then it's midnight | 63.6 |
| [`himmelsschrift`](vorschau/silvester/himmelsschrift_64x16_vorschau.gif) | New Year's Eve | rockets write “Prosit” in sparks across the sky | 40.1 |
| [`partyhuetchen`](vorschau/silvester/partyhuetchen_64x16_vorschau.gif) | New Year's Eve | everyone wears party hats and the dog eats his | 60.7 |
| [`neujahrspost`](vorschau/silvester/neujahrspost_64x16_vorschau.gif) | New Year's Eve | a dove brings a New Year card with a heart and a clover | 57.7 |
| [`wunderkerzen_herz`](vorschau/silvester/wunderkerzen_herz_64x16_vorschau.gif) | New Year's Eve | two children draw a heart in the night with sparklers | 57.9 |
| [`jahreszeiten_rueckblick`](vorschau/silvester/jahreszeiten_rueckblick_64x16_vorschau.gif) | New Year's Eve | the four seasons pass by the window one last time | 69.1 |
| [`maus_rakete`](vorschau/silvester/maus_rakete_64x16_vorschau.gif) | New Year's Eve | a mouse counts down for her tiny rocket | 31.0 |
| [`eisbaer_feuerwerk`](vorschau/silvester/eisbaer_feuerwerk_64x16_vorschau.gif) | New Year's Eve | a polar bear and her cub watch fireworks over the pack ice | 48.3 |
| [`geschenk_lasso`](vorschau/advent/geschenk_lasso_64x16_vorschau.gif) | Advent | a present runs away and the elf lassoes it with ribbon | 40.1 |
| [`wolkenbus`](vorschau/advent/wolkenbus_64x16_vorschau.gif) | Advent | two angels board the cloud bus at the cloud stop | 32.9 |
| [`wichtel_inventur`](vorschau/advent/wichtel_inventur_64x16_vorschau.gif) | Advent | at stocktaking one teddy is always missing, hiding behind the shelf | 48.2 |
| [`flaschenpost`](vorschau/advent/flaschenpost_64x16_vorschau.gif) | Advent | a seal carries the wish-list message in a bottle to the North Pole | 29.2 |
| [`waldchor`](vorschau/advent/waldchor_64x16_vorschau.gif) | Advent | forest animals sing by a lantern while the eagle owl leads | 74.1 |
| [`holzhacken`](vorschau/winter/holzhacken_64x16_vorschau.gif) | Winter | Grandpa chops wood and the dog brings every log back | 40.3 |
| [`dosenwerfen`](vorschau/winter/dosenwerfen_64x16_vorschau.gif) | Winter | snowballs at a tower of tins, the last one hits the snowman | 47.5 |
| [`schirm_schnee`](vorschau/winter/schirm_schnee_64x16_vorschau.gif) | Winter | snow piles up on the umbrella until it snaps shut | 46.3 |
| [`schneemann_wettbau`](vorschau/winter/schneemann_wettbau_64x16_vorschau.gif) | Winter | a giant and a tiny snowman in a building race | 42.0 |
| [`zaunkoenig`](vorschau/winter/zaunkoenig_64x16_vorschau.gif) | Winter | the wren sings so loud the snow falls off the fence | 27.1 |
| [`nachtzug`](vorschau/winter/nachtzug_64x16_vorschau.gif) | Winter | the night train runs through the snow while a child waves | 39.5 |
| [`thermoskanne`](vorschau/winter/thermoskanne_64x16_vorschau.gif) | Winter | a tea break where a squirrel warms its paws on the mug | 46.2 |
| [`ast_balance`](vorschau/winter/ast_balance_64x16_vorschau.gif) | Winter | the cat balances along a branch and snow falls on the dog | 41.8 |
| [`bagger_schnee`](vorschau/winter/bagger_schnee_64x16_vorschau.gif) | Winter | the snowplough pushes up a heap, the children turn it into a castle with a flag | 41.0 |
| [`baumhaus`](vorschau/winter/baumhaus_64x16_vorschau.gif) | Winter | a basket of cookies comes down on a rope from the lantern-lit tree house | 42.0 |
| [`fontaene`](vorschau/silvester/fontaene_64x16_vorschau.gif) | New Year's Eve | three children dance in a circle around a sparkling firework fountain | 52.6 |
| [`hufeisen`](vorschau/silvester/hufeisen_64x16_vorschau.gif) | New Year's Eve | the horse loses a horseshoe, the child hangs it over the stable door for luck | 41.1 |
| [`linsensuppe`](vorschau/silvester/linsensuppe_64x16_vorschau.gif) | New Year's Eve | every lentil on the spoon turns into a coin, a golden stack grows by the plate | 39.0 |
| [`schneeball_mitternacht`](vorschau/silvester/schneeball_mitternacht_64x16_vorschau.gif) | New Year's Eve | at midnight the children throw snowballs up that burst like fireworks | 51.5 |
| [`knicklichter`](vorschau/silvester/knicklichter_64x16_vorschau.gif) | New Year's Eve | three children snap glow sticks that light up in colour and dance about swinging their lights | 53.0 |
| [`wolke_im_weg`](vorschau/silvester/wolke_im_weg_64x16_vorschau.gif) | New Year's Eve | a cloud swallows the fireworks until the wind blows it away just in time for the biggest display | 69.3 |
| [`kuchen_wunderkerze`](vorschau/silvester/kuchen_wunderkerze_64x16_vorschau.gif) | New Year's Eve | sparklers fizz on the New Year's cake while the cat watches spellbound and paws at a spark | 43.3 |
| [`kuckuck_mitternacht`](vorschau/silvester/kuckuck_mitternacht_64x16_vorschau.gif) | New Year's Eve | the cuckoo clock strikes midnight and on the last call the cuckoo wears a party hat and throws confetti | 59.8 |
| [`glueckspfennig`](vorschau/silvester/glueckspfennig_64x16_vorschau.gif) | New Year's Eve | a raven snatches the child's lucky penny, caws with joy and drops it right back into the child's hands | 31.8 |
| [`feuerkorb`](vorschau/silvester/feuerkorb_64x16_vorschau.gif) | New Year's Eve | neighbours stand round the fire basket and the dog warms itself until a spark tickles its nose | 68.1 |
| [`sternputzer`](vorschau/advent/sternputzer_64x16_vorschau.gif) | Advent | an angel polishes the stars, the biggest gets so shiny it hops away | 36.1 |
| [`rentier_niesen`](vorschau/advent/rentier_niesen_64x16_vorschau.gif) | Advent | the reindeer sneezes at take-off, the presents tumble into the snow and an elf tosses them back | 52.2 |
| [`krippe_schaf`](vorschau/advent/krippe_schaf_64x16_vorschau.gif) | Advent | a sheep wanders off from the manger and ends up asleep under the star | 44.1 |
| [`rutschkette`](vorschau/winter/rutschkette_64x16_vorschau.gif) | Winter | a polar bear slides down the slope and two penguins land on top of him | 52.8 |
| [`spatzenkugel`](vorschau/winter/spatzenkugel_64x16_vorschau.gif) | Winter | a freezing sparrow puffs up into a ball of feathers, rolls off the branch into a snowdrift and flies back | 46.2 |
| [`schattenspender`](vorschau/winter/schattenspender_64x16_vorschau.gif) | Winter | the sun makes the snowman drip until a child holds an umbrella over him for shade | 45.3 |
| [`schneewehe_welpe`](vorschau/winter/schneewehe_welpe_64x16_vorschau.gif) | Winter | the puppy copies the husky rolling in the snow, jumps into the snowdrift and vanishes | 58.9 |
| [`eisloch_otter`](vorschau/winter/eisloch_otter_64x16_vorschau.gif) | Winter | the kingfisher waits at the ice hole, but the otter snatches the leaping fish away | 39.9 |
| [`spuren_im_kreis`](vorschau/winter/spuren_im_kreis_64x16_vorschau.gif) | Winter | the child follows footprints to the fir tree and realises they are its own | 38.3 |
| [`hund_rodelt`](vorschau/winter/hund_rodelt_64x16_vorschau.gif) | Winter | the dog pulls the sled up the hill and then rides it down past the puzzled child | 62.1 |
| [`zickzackrakete`](vorschau/silvester/zickzackrakete_64x16_vorschau.gif) | New Year's Eve | a rocket zigzags into a snow pile and bursts back out as a snow fountain | 52.5 |
| [`sprung_ins_neue_jahr`](vorschau/silvester/sprung_ins_neue_jahr_64x16_vorschau.gif) | New Year's Eve | at midnight everyone jumps off the bench into the new year, only the dog jumps late | 75.6 |
| [`funkenschnee`](vorschau/silvester/funkenschnee_64x16_vorschau.gif) | New Year's Eve | a rocket bursts into snowflakes that drift down onto the amazed children | 47.3 |
| [`katze_luftschlange`](vorschau/silvester/katze_luftschlange_64x16_vorschau.gif) | New Year's Eve | the cat chases a paper streamer and ends up wrapped like a present | 35.0 |
| [`schneemann_zylinder`](vorschau/silvester/schneemann_zylinder_64x16_vorschau.gif) | New Year's Eve | the snowman gets a top hat and a sparkler and tips his hat when the fireworks start | 62.7 |
| [`wunderkerzenherz`](vorschau/silvester/wunderkerzenherz_64x16_vorschau.gif) | New Year's Eve | two children draw a heart with sparklers that stays in the air and beats | 58.8 |
| [`uhr_vorgestellt`](vorschau/silvester/uhr_vorgestellt_64x16_vorschau.gif) | New Year's Eve | grandpa secretly sets the clock forward, the children celebrate early and happily go to bed | 62.8 |
| [`kleeblatt_jagd`](vorschau/silvester/kleeblatt_jagd_64x16_vorschau.gif) | New Year's Eve | a dog and a child chase a lucky clover, but the pig eats it | 67.7 |
| [`ohren_zuhalten`](vorschau/silvester/ohren_zuhalten_64x16_vorschau.gif) | New Year's Eve | the big reindeer covers the frightened little one's ears with its antlers during the fireworks | 54.1 |
| [`rodeln_feuerwerk`](vorschau/silvester/rodeln_feuerwerk_64x16_vorschau.gif) | New Year's Eve | two children sled under the fireworks, fly over a jump and land in a snow pile | 62.7 |
| [`pudel_luki`](vorschau/winter/pudel_luki_64x16_vorschau.gif) | Winter | Luki, the black poodle, catches a snowball, dives into a snowdrift, shakes snow all over his lady in the turquoise hat and gets a cuddle | 68.7 |
| [`sternhebe`](vorschau/advent/sternhebe_64x16_vorschau.gif) | Advent | the elf rides the reindeer to the tree and puts the star on top | 69.7 |
| [`engel_wecker`](vorschau/advent/engel_wecker_64x16_vorschau.gif) | Advent | a star hops onto the head of the angel asleep on the crescent moon, and he starts singing | 36.7 |
| [`schlittenschub`](vorschau/advent/schlittenschub_64x16_vorschau.gif) | Advent | elf and children push the stuck sleigh, it takes off and they tumble into the snow | 65.0 |
| [`pinguinkegeln`](vorschau/winter/pinguinkegeln_64x16_vorschau.gif) | Winter | the seal rolls a snowball, three penguins topple like skittles and cheer | 45.9 |
| [`schwan_schlittert`](vorschau/winter/schwan_schlittert_64x16_vorschau.gif) | Winter | the swan lands on the frozen pond and skids into the snowbank | 38.9 |
| [`flockenfang_husky`](vorschau/winter/flockenfang_husky_64x16_vorschau.gif) | Winter | the husky snaps at snowflakes, catches one and looks puzzled at its empty mouth | 35.6 |
| [`schneekugel_rollt`](vorschau/winter/schneekugel_rollt_64x16_vorschau.gif) | Winter | two children roll a snowball that grows bigger than them and rolls down the slope on its own | 41.7 |
| [`otterzug`](vorschau/winter/otterzug_64x16_vorschau.gif) | Winter | three otters slide down the slope like a train and push the stuck one free | 48.3 |
| [`spatz_hut`](vorschau/winter/spatz_hut_64x16_vorschau.gif) | Winter | a sparrow sits on the hiker's cap while he searches everywhere but his own head | 44.9 |
| [`luchs_schwanzmaus`](vorschau/winter/luchs_schwanzmaus_64x16_vorschau.gif) | Winter | the lynx follows a mouse trail while the mouse rides on its back the whole time | 53.8 |
| [`schafe_wachbleiben`](vorschau/silvester/schafe_wachbleiben_64x16_vorschau.gif) | New Year's Eve | the sheep nod off one by one before midnight, the fireworks wake them all | 60.4 |
| [`glocke_weckt`](vorschau/silvester/glocke_weckt_64x16_vorschau.gif) | New Year's Eve | grandpa rings the bell, the sleeping children leap up cheering into the new year | 72.4 |
| [`funkenfaenger`](vorschau/silvester/funkenfaenger_64x16_vorschau.gif) | New Year's Eve | the cat swats at the sparkler's sparks but never catches one | 49.3 |
| [`luftschlangenschal`](vorschau/silvester/luftschlangenschal_64x16_vorschau.gif) | New Year's Eve | the elf throws a streamer that becomes the snowman's colourful scarf | 54.1 |
| [`laolapinguine`](vorschau/silvester/laolapinguine_64x16_vorschau.gif) | New Year's Eve | the penguins do a wave under the fireworks, only the last one sleeps through it | 62.1 |
| [`drachenfeuerwerk`](vorschau/silvester/drachenfeuerwerk_64x16_vorschau.gif) | New Year's Eve | the little dragon puffs only smoke at first, then a colourful firework star | 56.1 |
| [`konfettischuettler`](vorschau/silvester/konfettischuettler_64x16_vorschau.gif) | New Year's Eve | the dog is showered with confetti, shakes himself, and the cat and snowman turn colourful | 73.6 |
| [`hasensprung_feuerwerk`](vorschau/silvester/hasensprung_feuerwerk_64x16_vorschau.gif) | New Year's Eve | the hare jumps at every rocket, highest at the big bang | 38.9 |
| [`verschlafener_waechter`](vorschau/silvester/verschlafener_waechter_64x16_vorschau.gif) | New Year's Eve | the night watchman sleeps through midnight, the fireworks wake him and he rings hastily | 66.9 |
| [`waldtiere_feuerwerk`](vorschau/silvester/waldtiere_feuerwerk_64x16_vorschau.gif) | New Year's Eve | a deer, a fox and a hare watch the fireworks from a hill | 73.8 |
| [`engel_feierabend`](vorschau/weihnachten/engel_feierabend_64x16_vorschau.gif) | Christmas | three tired angels sleep on a cloud, one snores little stars | 45.9 |
| [`krippenbesuch`](vorschau/weihnachten/krippenbesuch_64x16_vorschau.gif) | Christmas | a hare, a fox and a sheep settle peacefully by the manger | 61.2 |
| [`schneemann_moehre`](vorschau/weihnachten/schneemann_moehre_64x16_vorschau.gif) | Christmas | the snowman's present: a splendid new carrot nose | 43.9 |
| [`neue_ski`](vorschau/weihnachten/neue_ski_64x16_vorschau.gif) | Christmas | new skis: a little forward, back again, until the dog pulls | 42.4 |
| [`schlitten_einweihen`](vorschau/weihnachten/schlitten_einweihen_64x16_vorschau.gif) | Christmas | Dad tries the new sled first and ends up in a snowdrift | 63.3 |
| [`verdauungsspaziergang`](vorschau/weihnachten/verdauungsspaziergang_64x16_vorschau.gif) | Christmas | the dog pulls the family through the woods, Grandpa lags behind | 73.1 |
| [`katze_schleife`](vorschau/weihnachten/katze_schleife_64x16_vorschau.gif) | Christmas | the cat wraps itself in ribbon and becomes a present | 48.2 |
| [`bratenduft`](vorschau/weihnachten/bratenduft_64x16_vorschau.gif) | Christmas | dog and cat float after the smell of the roast | 53.9 |
| [`strickpullis`](vorschau/weihnachten/strickpullis_64x16_vorschau.gif) | Christmas | Grandma's knitted jumpers for everyone, the dog included | 66.3 |
| [`teddy_adoptiert`](vorschau/weihnachten/teddy_adoptiert_64x16_vorschau.gif) | Christmas | the dog takes the new teddy bear to its basket | 74.7 |
| [`opa_eisenbahn`](vorschau/weihnachten/opa_eisenbahn_64x16_vorschau.gif) | Christmas | Grandpa secretly plays with the toy train at night until the light goes on | 48.8 |
| [`lebendiger_advent`](vorschau/advent/lebendiger_advent_64x16_vorschau.gif) | Advent | each evening one more window lights up while the neighbours sing | 67.5 |
| [`geschenk_im_geschenk`](vorschau/weihnachten/geschenk_im_geschenk_64x16_vorschau.gif) | Christmas | a present inside a present, and in the end a single sweet | 48.5 |
| [`brille_auf_dem_kopf`](vorschau/weihnachten/brille_auf_dem_kopf_64x16_vorschau.gif) | Christmas | Santa searches for the glasses sitting on his head | 62.9 |
| [`komet_stall`](vorschau/weihnachten/komet_stall_64x16_vorschau.gif) | Christmas | a comet stops above the stable and the shepherds follow | 45.8 |
| [`baumspitze_engel`](vorschau/weihnachten/baumspitze_engel_64x16_vorschau.gif) | Christmas | the tree topper is missing, so a real little angel sits on top | 75.6 |
| [`schlittenstau`](vorschau/weihnachten/schlittenstau_64x16_vorschau.gif) | Christmas | sleighs jam above the rooftops while an angel directs traffic | 61.0 |
| [`gelaenderrutsche`](vorschau/weihnachten/gelaenderrutsche_64x16_vorschau.gif) | Christmas | an elf slides down the banister into the pile of presents | 60.7 |
| [`eule_im_baum`](vorschau/weihnachten/eule_im_baum_64x16_vorschau.gif) | Christmas | an owl settles in the Christmas tree like an ornament | 60.4 |
| [`geschenk_fallschirm`](vorschau/weihnachten/geschenk_fallschirm_64x16_vorschau.gif) | Christmas | presents float down by parachute into the chimneys | 46.2 |
| [`lichterboot`](vorschau/advent/lichterboot_64x16_vorschau.gif) | Advent | a boat strung with lights glides across the dark lake | 33.1 |
| [`adventskerze_maus`](vorschau/weihnachten/adventskerze_maus_64x16_vorschau.gif) | Christmas | a mouse warms its paws at the Advent candle, the cat pretends to sleep and then joins it | 51.3 |
| [`wunschzettel_wind`](vorschau/advent/wunschzettel_wind_64x16_vorschau.gif) | Advent | the wind snatches the child's wish list, a robin brings it to Santa | 32.6 |
| [`schneemann_geschenk`](vorschau/weihnachten/schneemann_geschenk_64x16_vorschau.gif) | Christmas | the children give the shivering snowman a scarf, and he beams | 46.4 |
| [`lebkuchen_flucht`](vorschau/weihnachten/lebkuchen_flucht_64x16_vorschau.gif) | Christmas | a gingerbread man flees from the dog and hides in the Christmas tree | 58.6 |
| [`riesenstiefel`](vorschau/weihnachten/riesenstiefel_64x16_vorschau.gif) | Christmas | a child sets out a giant boot and St. Nicholas climbs in himself | 43.3 |
| [`stiefelbote`](vorschau/weihnachten/stiefelbote_64x16_vorschau.gif) | Christmas | the dog carries off the filled boot and brings it back to the child | 50.2 |
| [`paketwelpe`](vorschau/weihnachten/paketwelpe_64x16_vorschau.gif) | Christmas | a wobbling present under the tree, out jumps a puppy | 62.4 |
| [`baumglocke_katze`](vorschau/weihnachten/baumglocke_katze_64x16_vorschau.gif) | Christmas | the cat rings the tree bell, the robin at the window sings back | 73.1 |
| [`teddy_waermt`](vorschau/weihnachten/teddy_waermt_64x16_vorschau.gif) | Christmas | a freezing mouse snuggles up to the teddy, who tucks her in | 73.6 |
| [`schiefer_stern`](vorschau/weihnachten/schiefer_stern_64x16_vorschau.gif) | Christmas | the elf keeps straightening the crooked star until it shines brightest crooked | 44.2 |
| [`drache_kerze`](vorschau/weihnachten/drache_kerze_64x16_vorschau.gif) | Christmas | the little dragon relights the blown-out candle and shields it from the draught | 40.0 |
| [`luftschlangenseil`](vorschau/silvester/luftschlangenseil_64x16_vorschau.gif) | New Year's Eve | two children swing a paper streamer as a skipping rope, the hare hops along and at the big bang leaps so high that it swings under him twice | 71.4 |
| [`pendelkatze`](vorschau/silvester/pendelkatze_64x16_vorschau.gif) | New Year's Eve | the cat paws at the grandfather clock's pendulum, at midnight the clock starts striking and the cat leaps onto the sofa with an arched back | 63.2 |
| [`kinderturm`](vorschau/silvester/kinderturm_64x16_vorschau.gif) | New Year's Eve | the little child climbs onto the big one's shoulders to see the fireworks over the hedge, both topple into the snow and watch the biggest rocket lying down | 64.0 |
| [`guten_rutsch`](vorschau/silvester/guten_rutsch_64x16_vorschau.gif) | New Year's Eve | at midnight the lucky pig takes a run-up and belly-slides across the frozen pond, and on the far side the fireworks go whizzing up | 63.3 |
| [`leuchtball`](vorschau/silvester/leuchtball_64x16_vorschau.gif) | New Year's Eve | two children throw a glowing ball to each other, at midnight it flies too high and bursts as fireworks | 51.5 |
| [`moehrenrakete`](vorschau/silvester/moehrenrakete_64x16_vorschau.gif) | New Year's Eve | the snowman's carrot nose whizzes off like a rocket and bursts into a golden star, then a new carrot falls right back into its place | 41.6 |
| [`schneemann_rodelt`](vorschau/winter/schneemann_rodelt_64x16_vorschau.gif) | Winter | two children put the snowman on the sledge, he whizzes down the slope alone, loses his head, which rolls after him and hops back on top | 58.3 |
| [`geweihfang`](vorschau/winter/geweihfang_64x16_vorschau.gif) | Winter | the reindeer catches every one of the child's snowballs with its antlers until they look like a snowy treetop and a robin settles in | 47.3 |
| [`huskytauziehen`](vorschau/winter/huskytauziehen_64x16_vorschau.gif) | Winter | two huskies pull the sledge in opposite directions until a hare hops over them and both dash off after it together | 49.0 |
| [`tiefschnee_hut`](vorschau/winter/tiefschnee_hut_64x16_vorschau.gif) | Winter | the hiker sinks deeper into the snow with every step until only his hat is walking along, and a hare hops lightly past on top | 20.8 |
| [`knaeuelsprung`](vorschau/winter/knaeuelsprung_64x16_vorschau.gif) | Winter | the puppy jumps right into the pile of sleeping huskies, they scatter and then curl up again with him in the middle | 45.2 |
| [`pflugsurfer`](vorschau/winter/pflugsurfer_64x16_vorschau.gif) | Winter | the snowplough pushes a heap of snow along, and a hare rides on top of it like a surfer on a wave before leaping off at the end | 58.3 |
| [`rehsprung_rodel`](vorschau/winter/rehsprung_rodel_64x16_vorschau.gif) | Winter | a deer leaps over the sledging child, who turns round in wonder and lands head first in a snowdrift | 57.3 |
| [`dachlawine_katze`](vorschau/winter/dachlawine_katze_64x16_vorschau.gif) | Winter | the dozing cat slides off the roof with the snow into a snowdrift and simply keeps on sleeping | 72.6 |
| [`funkentreppe`](vorschau/silvester/funkentreppe_64x16_vorschau.gif) | New Year's Eve | the elf hops up ever higher firework stars into the crescent moon and cheers | 38.3 |
| [`tunnel_neujahr`](vorschau/silvester/tunnel_neujahr_64x16_vorschau.gif) | New Year's Eve | the snow-covered engine enters the tunnel before midnight and emerges brightly decorated under the fireworks | 73.0 |
| [`iglu_knall`](vorschau/silvester/iglu_knall_64x16_vorschau.gif) | New Year's Eve | at midnight the igloo dome pops off like a champagne cork and the partying penguins jump out | 67.0 |
| [`mitternachtsfrieden`](vorschau/silvester/mitternachtsfrieden_64x16_vorschau.gif) | New Year's Eve | the tomcat and the mouse pause their chase to watch the fireworks side by side | 42.0 |
| [`geschenkwippe`](vorschau/advent/geschenkwippe_64x16_vorschau.gif) | Advent | an elf jumps on the seesaw and the present flies into the sack on the sleigh, and with the last one the second elf flies in too | 70.0 |
| [`wolkentrampolin`](vorschau/advent/wolkentrampolin_64x16_vorschau.gif) | Advent | the little angel bounces ever higher on a cloud until he nudges a pale star, which lights up brightly | 40.6 |
| [`stubenrodeln`](vorschau/weihnachten/stubenrodeln_64x16_vorschau.gif) | Christmas | the child pulls the new sledge out from under the tree, the dog gives a push, and it whizzes across the room and out of the door into the snow | 71.4 |
| [`falscher_schneemann`](vorschau/winter/falscher_schneemann_64x16_vorschau.gif) | Winter | the child stands still until it is snowed in, grandad wraps his scarf round it, and the fake snowman runs away | 56.4 |
| [`drache_niest`](vorschau/winter/drache_niest_64x16_vorschau.gif) | Winter | the little dragon sneezes the snowman into a puddle and guiltily rolls three new snowballs | 62.0 |
| [`nordlichtwelpe`](vorschau/winter/nordlichtwelpe_64x16_vorschau.gif) | Winter | the husky pup chases a green patch of northern light, leaps into it and turns green himself | 42.0 |
| [`walfontaene`](vorschau/winter/walfontaene_64x16_vorschau.gif) | Winter | the whale blows the curious penguin out of the ice hole onto the iceberg, and the next one queues up at once | 60.5 |
| [`geweihgarderobe`](vorschau/winter/geweihgarderobe_64x16_vorschau.gif) | Winter | the hiker hangs his hat and scarf on bare branches behind a snowdrift, but it is a reindeer and it trots off with them | 41.3 |
| [`schneemann_hundekopf`](vorschau/winter/schneemann_hundekopf_64x16_vorschau.gif) | Winter | the dog snatches the snowman's head, nudges it until it crumbles and then sits on top as the head himself | 47.6 |
| [`rentier_bocksprung`](vorschau/advent/rentier_bocksprung_64x16_vorschau.gif) | Advent | two reindeer play leapfrog and, at Father Christmas's call, land exactly in their places in front of the sleigh | 59.4 |
| [`sternjongleur`](vorschau/advent/sternjongleur_64x16_vorschau.gif) | Advent | the little angel juggles three stars and catches the runaway one with a flying dive | 46.3 |
| [`flummi`](vorschau/weihnachten/flummi_64x16_vorschau.gif) | Christmas | an unwrapped bouncy ball hops round the room, the dog chases it, and in the end it bounces right back into its box | 73.7 |
| [`hase_hilft`](vorschau/winter/hase_hilft_64x16_vorschau.gif) | Winter | the fox gets stuck head first in a snowdrift, of all animals the hare pulls him out by the tail, and both tumble into the snow | 63.5 |
| [`schneebremse`](vorschau/winter/schneebremse_64x16_vorschau.gif) | Winter | the child brakes the sledge with its boots, gets buried by a wave of snow and jumps out of the heap cheering | 39.2 |
| [`frostblase`](vorschau/winter/frostblase_64x16_vorschau.gif) | Winter | the child blows a soap bubble that freezes into an ice ball, rolls up to the snowman and shatters into snowflakes | 59.5 |
| [`ballonpinguin`](vorschau/silvester/ballonpinguin_64x16_vorschau.gif) | New Year's Eve | the penguin chick floats into the fireworks on three balloons, they pop one by one and it flutters back to the grown-ups | 69.4 |
| [`zauberwurf`](vorschau/silvester/zauberwurf_64x16_vorschau.gif) | New Year's Eve | every snowball the child throws sets off a rocket, until the last one lands on its hat | 38.4 |
| [`zylinderzauber`](vorschau/silvester/zylinderzauber_64x16_vorschau.gif) | New Year's Eve | instead of a rabbit a rocket whooshes out of the magician's top hat, then the rabbit hops out and watches too | 59.6 |
| [`funkenblumen`](vorschau/silvester/funkenblumen_64x16_vorschau.gif) | New Year's Eve | firework sparks fall into the snow and sprout, and on New Year's morning the child stands amazed in a colourful flower meadow | 53.2 |
| [`himmelsmaler`](vorschau/silvester/himmelsmaler_64x16_vorschau.gif) | New Year's Eve | the angel paints a firework blossom onto the sky, a cloud wipes it away, and he paints an even bigger one | 46.8 |
| [`korkenschub`](vorschau/silvester/korkenschub_64x16_vorschau.gif) | New Year's Eve | the polar bear pops the champagne cork and the recoil sends him spinning across the ice | 46.9 |
| [`zirkuskugel`](vorschau/winter/zirkuskugel_64x16_vorschau.gif) | Winter | the dog trots like a circus dog on the children's growing snowball until he tumbles off | 54.5 |
| [`iglu_ohne_tuer`](vorschau/winter/iglu_ohne_tuer_64x16_vorschau.gif) | Winter | the polar bear walls himself into his igloo, bursts out, and the penguins move in through the hole | 65.6 |
| [`schneemann_domino`](vorschau/winter/schneemann_domino_64x16_vorschau.gif) | Winter | the dog nudges the first little snowman, they all topple like dominoes, only the big one stays standing | 64.7 |
| [`kitz_sprung`](vorschau/winter/kitz_sprung_64x16_vorschau.gif) | Winter | the fawn gets stuck on the log twice and on the third try leaps right over its mother | 44.4 |
| [`robbenaufzug`](vorschau/winter/robbenaufzug_64x16_vorschau.gif) | Winter | the little penguin keeps flopping back into the water until the seal lifts him onto the floe like a lift | 44.4 |
| [`neugieriger_mond`](vorschau/silvester/neugieriger_mond_64x16_vorschau.gif) | New Year's Eve | the moon sinks towards the fireworks into the snow, and three children push it back up into the sky | 66.6 |
| [`pinguinraketen`](vorschau/silvester/pinguinraketen_64x16_vorschau.gif) | New Year's Eve | three penguins dive into the ice hole and shoot out like rockets at the last bell stroke, right beneath the fireworks | 62.4 |
| [`knall_lawine`](vorschau/silvester/knall_lawine_64x16_vorschau.gif) | New Year's Eve | at the big bang snow slides off the roof onto the snowman, and the children dig out one twice as fat | 75.4 |
| [`raketenslalom`](vorschau/silvester/raketenslalom_64x16_vorschau.gif) | New Year's Eve | the reindeer zigzag the empty sleigh through the fireworks, and the last rocket becomes their colourful tail | 48.6 |
| [`pinguin_fliegt`](vorschau/winter/pinguin_fliegt_64x16_vorschau.gif) | Winter | the penguin belly-slides over the snowy hump, flaps through the air and lands cheering on the polar bear's head | 59.1 |
| [`schneefussball`](vorschau/winter/schneefussball_64x16_vorschau.gif) | Winter | two children kick a snowball that grows with every shot until it no longer fits in the goal and becomes a snowman | 45.1 |
| [`lok_schneeschieber`](vorschau/winter/lok_schneeschieber_64x16_vorschau.gif) | Winter | the little engine gets stuck in the piled-up snowdrift, whistles, and the snow mountain bursts into a cloud of steam | 44.2 |
| [`astbruch`](vorschau/winter/astbruch_64x16_vorschau.gif) | Winter | the branch under the lurking lynx breaks, it tumbles down in front of the deer, and both flee in opposite directions | 37.1 |
| [`zeigerfahrt`](vorschau/silvester/zeigerfahrt_64x16_vorschau.gif) | New Year's Eve | the elf rides the minute hand of the tower clock up to midnight and slides back down after the fireworks | 51.2 |
| [`huskyspurt`](vorschau/silvester/huskyspurt_64x16_vorschau.gif) | New Year's Eve | two huskies pull the child up the hill on a sledge, the fireworks are over at the top, then one last giant rocket rises just for them | 67.9 |
| [`turm_huepft`](vorschau/silvester/turm_huepft_64x16_vorschau.gif) | New Year's Eve | the little church tower hops with every stroke of the bell, throws its snow cap into the air and catches it again on the last stroke | 37.9 |
| [`sackhuepfen`](vorschau/advent/sackhuepfen_64x16_vorschau.gif) | Advent | the elves race in sacks, Father Christmas overtakes with giant leaps and tumbles head first into the snow at the finish | 60.6 |
| [`sternangler`](vorschau/advent/sternangler_64x16_vorschau.gif) | Advent | the little angel fishes for a star from the moon, which pulls him across the sky until both land on a cloud | 52.7 |
| [`schulterwurf`](vorschau/winter/schulterwurf_64x16_vorschau.gif) | Winter | the child shovels snow over its shoulder, a giant snowman grows behind it, and when it turns round it plops into the snow in fright | 41.4 |
| [`nordlichtrutsche`](vorschau/winter/nordlichtrutsche_64x16_vorschau.gif) | Winter | a penguin rides the northern lights up and belly-slides down the glowing arc | 75.2 |
| [`abgehaengt`](vorschau/winter/abgehaengt_64x16_vorschau.gif) | Winter | the sleigh comes loose, the horse trots on alone, notices and comes back for Grandpa | 72.1 |
| [`baer_wacht_auf`](vorschau/silvester/baer_wacht_auf_64x16_vorschau.gif) | New Year's Eve | the bear shuffles out at the first bang, gapes at the fireworks, yawns and falls asleep on the doorstep | 61.1 |
| [`mausesprung`](vorschau/winter/mausesprung_64x16_vorschau.gif) | Winter | the fox dives head-first into the snow while the mouse peeks out of another hole | 29.9 |
| [`futterraufe`](vorschau/winter/futterraufe_64x16_vorschau.gif) | Winter | deer, hare and squirrel feed at the hay rack and freeze when Grandpa looks back | 55.9 |
| [`knallerbse`](vorschau/silvester/knallerbse_64x16_vorschau.gif) | New Year's Eve | the polar bear sleeps through the fireworks until the mouse's tiny snapper wakes him | 46.9 |
| [`ohren_im_schnee`](vorschau/winter/ohren_im_schnee_64x16_vorschau.gif) | Winter | The fox sneaks up on two little white ears in the snow when a huge polar bear rises beneath them | 43.9 |
| [`sternball`](vorschau/winter/sternball_64x16_vorschau.gif) | Winter | A star falls from the sky, the seal balances it on its nose and tosses it back to its place | 61.8 |
| [`schneekatze`](vorschau/winter/schneekatze_64x16_vorschau.gif) | Winter | The children build a cat out of snow, the tomcat is startled at first and then snuggles up to his new friend | 45.4 |
| [`wanderhuegel`](vorschau/winter/wanderhuegel_64x16_vorschau.gif) | Winter | The dog chases a wandering mound of snow, inside is a mole who puts a little snow cap on its nose | 43.4 |
| [`blasenfeuerwerk`](vorschau/silvester/blasenfeuerwerk_64x16_vorschau.gif) | New Year's Eve | The child blows soap bubbles that burst as little fireworks, and the dog snaps up the last one | 48.6 |
| [`lichtgruss`](vorschau/silvester/lichtgruss_64x16_vorschau.gif) | New Year's Eve | A child flashes a lamp across the valley, more and more windows answer until the lights on the slope form a big heart | 75.0 |
| [`hasenherz`](vorschau/winter/hasenherz_64x16_vorschau.gif) | Winter | two sulking hares hop apart in wide arcs, meet nose to nose at the bottom, and their tracks form one big heart | 70.2 |
| [`ochs_am_berg`](vorschau/winter/ochs_am_berg_64x16_vorschau.gif) | Winter | a child counts facing the fir tree, the hare sneaks up and freezes at every turn, but it is the snowman who tags the child first | 75.6 |
| [`eiswippe`](vorschau/winter/eiswippe_64x16_vorschau.gif) | Winter | the big polar bear sits on one end of the seesaw, three mice cannot budge him, but one tiny robin lifts him into the air | 71.3 |
| [`sparschwein`](vorschau/silvester/sparschwein_64x16_vorschau.gif) | New Year's Eve | at midnight the piggy bank jumps for joy, with every leap a gold coin pops out and bursts into fireworks, then it hastily gathers all its coins again | 61.1 |
| [`berg_niest`](vorschau/winter/berg_niest_64x16_vorschau.gif) | Winter | a snowflake tickles the big mountain's nose, he sneezes, and all his snow lands as a far too tall hat on the little mountain opposite | 72.4 |
| [`eisschwan`](vorschau/winter/eisschwan_64x16_vorschau.gif) | Winter | a child chips a swan out of an ice block, then a real one lands beside it, bows, and the two necks form a glowing heart | 66.5 |
| [`schafpulli`](vorschau/winter/schafpulli_64x16_vorschau.gif) | Winter | Grandma knits with yarn straight from the sheep, which gets thinner with every row until it shivers naked and is given the striped sweater | 74.7 |
| [`mondtroete`](vorschau/silvester/mondtroete_64x16_vorschau.gif) | New Year's Eve | the child greets the moon with a party blower, and the moon unrolls his own right across the sky and tickles the child's nose with it | 75.4 |
| [`hauchherz`](vorschau/winter/hauchherz_64x16_vorschau.gif) | Winter | the child draws half a heart in the breath on the window pane, and the snowman outside adds the other half with his twig arm | 74.9 |
| [`igelbommel`](vorschau/winter/igelbommel_64x16_vorschau.gif) | Winter | every hat tears on the hedgehog's spines, so the child puts a colourful pompom on each spine and he rolls off happily | 70.8 |
| [`kissenschlacht`](vorschau/winter/kissenschlacht_64x16_vorschau.gif) | Winter | two clouds have a pillow fight, the feathers fall on the village as thick snow, until both fall asleep on their pillows | 75.7 |
| [`funkenglas`](vorschau/silvester/funkenglas_64x16_vorschau.gif) | New Year's Eve | the child catches the last sparks of the fireworks in a jam jar that glows beside the bed all night long | 51.9 |
| [`schildkroete_spaet`](vorschau/silvester/schildkroete_spaet_64x16_vorschau.gif) | New Year's Eve | everyone overtakes the tortoise and she misses the fireworks, but the hare has saved the most beautiful rocket for her | 74.2 |
| [`pirouettenbohrer`](vorschau/winter/pirouettenbohrer_64x16_vorschau.gif) | Winter | a penguin spins a pirouette faster and faster until it drills through the ice, then pops up dizzy next door with a fish in its beak | 28.6 |
| [`affenbad`](vorschau/winter/affenbad_64x16_vorschau.gif) | Winter | a monkey sits in a steaming bath while snow piles up on its head, and when a bird lands on top it goes under | 47.2 |
| [`riesenspur`](vorschau/winter/riesenspur_64x16_vorschau.gif) | Winter | a hiker follows giant footprints around the rock with trembling knees and finds a tiny mouse in far too big snowshoes | 63.7 |
| [`stinktierfeuerwerk`](vorschau/silvester/stinktierfeuerwerk_64x16_vorschau.gif) | New Year's Eve | the skunk lifts its tail and all the animals run away, but out come colourful fireworks and one by one they return amazed | 74.1 |
| [`eulenschal`](vorschau/winter/eulenschal_64x16_vorschau.gif) | Winter | the owl simply spins its head and winds the long scarf around itself until the mouse is wrapped up too | 53.0 |
| [`schollenklavier`](vorschau/winter/schollenklavier_64x16_vorschau.gif) | Winter | the penguin plays the piano on five ice floes, and the whale blows the deepest note | 55.9 |
| [`schwarzweiss`](vorschau/silvester/schwarzweiss_64x16_vorschau.gif) | New Year's Eve | the black chimney sweep and the white snowman hug, and afterwards one is white in front and the other black | 70.7 |
| [`schneehai`](vorschau/winter/schneehai_64x16_vorschau.gif) | Winter | a shark fin circles through the deep snow, but underneath is only the little dog | 41.3 |
| [`kuehlschrankparty`](vorschau/winter/kuehlschrankparty_64x16_vorschau.gif) | Winter | penguins and a polar bear are partying in the fridge, and the child simply climbs in with them | 54.9 |
| [`schneewand`](vorschau/winter/schneewand_64x16_vorschau.gif) | Winter | dog, child, hare and bear jump through the wall of snow, each leaving a hole in their own shape | 48.5 |
| [`maulwurfbrille`](vorschau/silvester/maulwurfbrille_64x16_vorschau.gif) | New Year's Eve | the mole sees only blurry blobs of the fireworks until the mouse puts glasses on him | 69.6 |
| [`schalwurm`](vorschau/winter/schalwurm_64x16_vorschau.gif) | Winter | the robin pulls and pulls at a red worm, but it is the scarf of a very sleepy bear | 52.2 |
| [`sonnenschnur`](vorschau/winter/sonnenschnur_64x16_vorschau.gif) | Winter | the tired polar bear switches the sun off by its cord, the penguin switches it on again, until the sun falls asleep itself | 71.5 |
| [`spurenbild`](vorschau/winter/spurenbild_64x16_vorschau.gif) | Winter | mouse, hare and dog draw a huge smiling face in the snow with their tracks | 37.4 |
| [`wuerfelkaefer`](vorschau/silvester/wuerfelkaefer_64x16_vorschau.gif) | New Year's Eve | the mouse only ever rolls a one, until ladybirds settle on the die and turn it into a six | 45.5 |
| [`kettenreaktion`](vorschau/silvester/kettenreaktion_64x16_vorschau.gif) | New Year's Eve | dominoes, a ball and a seesaw make the bell ring, and with its sound the fireworks go off | 76.0 |
| [`faultierschaukel`](vorschau/winter/faultierschaukel_64x16_vorschau.gif) | Winter | the sloth becomes a hammock for two mice and tucks them in with its long arms | 72.5 |
| [`regenbogenrutsche`](vorschau/winter/regenbogenrutsche_64x16_vorschau.gif) | Winter | white sheep slide down the rainbow and turn colourful, the black one ends up striped | 72.2 |
| [`tukannase`](vorschau/winter/tukannase_64x16_vorschau.gif) | Winter | the hare eats the carrot nose, so the toucan lends the snowman its colourful beak | 48.2 |
| [`kaleidoskop`](vorschau/silvester/kaleidoskop_64x16_vorschau.gif) | New Year's Eve | fog hides the fireworks, but grandpa's colourful tube shows the child something even better | 51.6 |
| [`reissverschluss`](vorschau/winter/reissverschluss_64x16_vorschau.gif) | Winter | the mouse opens a zip in the snow, and underneath the bear is already asleep in green spring | 66.3 |
| [`wanderloch`](vorschau/winter/wanderloch_64x16_vorschau.gif) | Winter | the penguin tucks his ice hole under his wing, puts it down elsewhere and pulls it shut behind him | 56.7 |
| [`windhose`](vorschau/winter/windhose_64x16_vorschau.gif) | Winter | a little whirlwind borrows trousers and a hat from the washing line and dances through the snow | 71.8 |
| [`himmelsvorhang`](vorschau/silvester/himmelsvorhang_64x16_vorschau.gif) | New Year's Eve | the mouse pulls the golden cord, the night sky opens like a curtain, and behind it the rockets are dancing | 67.4 |
| [`riesenhut`](vorschau/silvester/riesenhut_64x16_vorschau.gif) | New Year's Eve | the giant behind the mountains puts on the snow-capped peak as his party hat | 75.0 |
| [`gaensepfeil`](vorschau/winter/gaensepfeil_64x16_vorschau.gif) | Winter | the wild geese form an arrow in the sky pointing at the lost little one, and together with her a heart | 44.3 |
| [`sonnenangler`](vorschau/winter/sonnenangler_64x16_vorschau.gif) | Winter | in the polar night the penguin casts his line beyond the horizon and pulls up the astonished sun | 66.1 |
| [`wahrsagekugel`](vorschau/silvester/wahrsagekugel_64x16_vorschau.gif) | New Year's Eve | in the crystal ball the mouse sees a cheese and the cat a fish, and together they see a heart | 69.6 |
| [`igelkuschel`](vorschau/winter/igelkuschel_64x16_vorschau.gif) | Winter | Two freezing hedgehogs prick each other until the mouse tosses thick bobble hats over their spines | 56.3 |
| [`schneeraupe`](vorschau/winter/schneeraupe_64x16_vorschau.gif) | Winter | The snowballs are too heavy to stack, so the child lines them up and rides away on a snow caterpillar | 58.6 |
| [`wolkenleine`](vorschau/winter/wolkenleine_64x16_vorschau.gif) | Winter | A little snow cloud on a leash stops at every post like a dog and finally snows the real dog white | 65.6 |
| [`rauchzeichen`](vorschau/winter/rauchzeichen_64x16_vorschau.gif) | Winter | Two houses send each other smoke rings and stars until two halves become one big heart | 65.2 |
| [`zahnklavier`](vorschau/silvester/zahnklavier_64x16_vorschau.gif) | New Year's Eve | The mouse hops across the crocodile's teeth like piano keys, and every note bursts into a colourful spark | 72.3 |
| [`aufziehmaus`](vorschau/silvester/aufziehmaus_64x16_vorschau.gif) | New Year's Eve | The real mouse winds up the tin mouse, and when she gets tired herself, the tin mouse cranks her tail | 68.8 |
| [`roentgenbild`](vorschau/winter/roentgenbild_64x16_vorschau.gif) | Winter | the snowman's tummy rumbles and the owl's X-ray screen shows a little mouse asleep in bed inside | 64.6 |
| [`zweigarme`](vorschau/winter/zweigarme_64x16_vorschau.gif) | Winter | the snowman's twig arms sprout leaves and blossoms; he melts with a smile and leaves two flowering trees | 74.1 |
| [`pfannkuchenmond`](vorschau/winter/pfannkuchenmond_64x16_vorschau.gif) | Winter | a bear tosses his pancake so high that it sticks to the sky and the moon lands in the pan instead | 74.0 |
| [`tablettpinguin`](vorschau/silvester/tablettpinguin_64x16_vorschau.gif) | New Year's Eve | a penguin waiter slips, slides after the flying glasses and catches every one of them on his tray | 74.2 |
| [`schwarmfisch`](vorschau/winter/schwarmfisch_64x16_vorschau.gif) | Winter | hunted little fish form one giant fish together, and the big one flees | 71.5 |
| [`bettmonster`](vorschau/winter/bettmonster_64x16_vorschau.gif) | Winter | two eyes glow under the bed, but the monster is only cold; the child lifts the blanket and both fall asleep | 66.6 |
| [`eisbogen`](vorschau/winter/eisbogen_64x16_vorschau.gif) | Winter | the elephant's jet of water freezes into an arch in mid-air, and the mice slide down it | 70.2 |
| [`hochrad`](vorschau/silvester/hochrad_64x16_vorschau.gif) | New Year's Eve | a mouse rides a penny-farthing; the big wheel comes loose, rolls into the sky and bursts into a giant Catherine wheel | 51.6 |
| [`drachenobst`](vorschau/silvester/drachenobst_64x16_vorschau.gif) | New Year's Eve | a dragon breathes red after a pepper, yellow after a lemon, blue after a blueberry and fireworks after the whole basket | 59.8 |
| [`baumrunde`](vorschau/winter/baumrunde_64x16_vorschau.gif) | Winter | the fox chases the hare round the tree, the hare sits down, and the fox bites his own tail | 62.3 |
| [`fiebermond`](vorschau/winter/fiebermond_64x16_vorschau.gif) | Winter | the moon has a fever, the child puts a snowball on its forehead, and it shines again | 56.9 |
| [`ruesselkanne`](vorschau/winter/ruesselkanne_64x16_vorschau.gif) | Winter | a giant teapot pours for the mice in the steam, then it turns out to be an elephant | 75.4 |
| [`tanzschuhe`](vorschau/silvester/tanzschuhe_64x16_vorschau.gif) | New Year's Eve | two red shoes dance on their own, then with the dog and finally with two little mice | 44.3 |
| [`huehnerfuchs`](vorschau/winter/huehnerfuchs_64x16_vorschau.gif) | Winter | the fox sneaks into the henhouse, but the freezing hens snuggle up to his warm fur | 66.7 |
| [`schneeballfresser`](vorschau/winter/schneeballfresser_64x16_vorschau.gif) | Winter | the snowman swallows every snowball and gets fatter and fatter until they all come out again at once | 60.1 |
| [`schneekraehe`](vorschau/winter/schneekraehe_64x16_vorschau.gif) | Winter | three crows steal hat, carrot and scarf, build themselves a snow crow and bring the snowman a feather in return | 53.0 |
| [`stuhltanz`](vorschau/silvester/stuhltanz_64x16_vorschau.gif) | New Year's Eve | at musical chairs the last chair collapses under the bear, and the mouse wins sitting on his belly | 72.5 |
| [`wegweiser`](vorschau/silvester/wegweiser_64x16_vorschau.gif) | New Year's Eve | the signpost argues with itself about the way to the party and in the end simply hops along | 57.9 |
| [`eiswuerfelhenne`](vorschau/winter/eiswuerfelhenne_64x16_vorschau.gif) | Winter | It is so cold that the hen lays ice cubes instead of eggs, and the chicks build an igloo from them | 53.6 |
| [`handschuhvogel`](vorschau/winter/handschuhvogel_64x16_vorschau.gif) | Winter | The lost red mittens flutter over the fir trees like a bird, following the freezing child | 37.8 |
| [`gugelhupfmann`](vorschau/winter/gugelhupfmann_64x16_vorschau.gif) | Winter | The snowman melts into a cake tin, freezes again overnight and is now a ring cake | 62.0 |
| [`wolfspuste`](vorschau/winter/wolfspuste_64x16_vorschau.gif) | Winter | The wolf blows two houses away but freezes solid in front of the igloo | 74.4 |
| [`schrankenmaus`](vorschau/winter/schrankenmaus_64x16_vorschau.gif) | Winter | Everyone waits at the level crossing for the big train, and along comes the mouse on her toy engine | 74.3 |
| [`blindekuh`](vorschau/winter/blindekuh_64x16_vorschau.gif) | Winter | The blindfolded cow looks for three mice who have been sitting on her back all along | 74.9 |
| [`partyeinhorn`](vorschau/silvester/partyeinhorn_64x16_vorschau.gif) | New Year's Eve | A party hat turns the white pony into a unicorn, and a rainbow bursts out of it | 57.3 |
| [`vampirpunsch`](vorschau/silvester/vampirpunsch_64x16_vorschau.gif) | New Year's Eve | All the mice are afraid of the little vampire, but he only wants cherry juice | 65.3 |
| [`zauberfass`](vorschau/winter/zauberfass_64x16_vorschau.gif) | Winter | The St Bernard pulls a cup, an armchair, a lamp and a whole stove out of his little barrel | 66.6 |
| [`puderzuckerberg`](vorschau/winter/puderzuckerberg_64x16_vorschau.gif) | Winter | The snow tastes sweet, because the mouse is sitting on a cake under a giant sieve | 35.5 |
| [`fernbedienung`](vorschau/winter/fernbedienung_64x16_vorschau.gif) | Winter | With a remote control the child pauses and rewinds winter, until the dog grabs it | 74.1 |
| [`schnickschnack`](vorschau/silvester/schnickschnack_64x16_vorschau.gif) | New Year's Eve | Mouse and cat play rock, paper, scissors for the last doughnut, then the octopus shows all three at once | 66.9 |
| [`ufokuh`](vorschau/silvester/ufokuh_64x16_vorschau.gif) | New Year's Eve | The UFO beams up mouse and hen, but the heavy cow pulls it down instead | 70.4 |
| [`igluofen`](vorschau/winter/igluofen_64x16_vorschau.gif) | Winter | The stove makes the igloo so warm that it melts, and the penguins and the seal sit in the warm water as if in a bathtub | 64.8 |
| [`zaubertafel`](vorschau/winter/zaubertafel_64x16_vorschau.gif) | Winter | On the magic drawing board the drawn snowman melts under the drawn sun, and after a good shake he gets a parasol | 45.3 |
| [`hoehenangst`](vorschau/silvester/hoehenangst_64x16_vorschau.gif) | New Year's Eve | The little rocket is afraid of heights, the mouse lets her float up on a balloon, and at the top she bursts into the biggest heart of all | 40.2 |
| [`himmelswippe`](vorschau/winter/himmelswippe_64x16_vorschau.gif) | Winter | The sun and the moon seesaw between day and night, faster and faster, until the mouse stands in the middle and the sky glows pink | 61.5 |
| [`haengematte`](vorschau/winter/haengematte_64x16_vorschau.gif) | Winter | Hare, bear and elephant lie in the hammock and it holds, until a single tiny snowflake joins them | 75.6 |
| [`radiergummi`](vorschau/winter/radiergummi_64x16_vorschau.gif) | Winter | The pencil draws and the eraser rubs it all out, until the angrily scribbled page turns into a white winter night | 37.2 |
| [`trapezmaus`](vorschau/silvester/trapezmaus_64x16_vorschau.gif) | New Year's Eve | The trapeze mouse somersaults straight towards the tomcat's open mouth, but he catches her with his paws | 64.7 |
| [`kajakrolle`](vorschau/winter/kajakrolle_64x16_vorschau.gif) | Winter | The penguin capsizes his kayak three times, first he comes up with a fish, then with a crab on his head, and the third time the seal is sitting in it | 42.7 |
| [`eulenschraube`](vorschau/winter/eulenschraube_64x16_vorschau.gif) | Winter | The mouse runs round the owl until its neck is twisted like a screw, then the head whirls back and the owl takes off like a helicopter | 38.2 |
| [`flacher_teller`](vorschau/winter/flacher_teller_64x16_vorschau.gif) | Winter | The stork cannot drink from the flat plate nor the fox from the tall vase, so the mouse brings two straws | 64.2 |
| [`kleine_stimme`](vorschau/silvester/kleine_stimme_64x16_vorschau.gif) | New Year's Eve | The huge hippo produces only a tiny little note, but the small mouse sings one that knocks him over and sets off all the rockets | 53.8 |
| [`tuecherzauber`](vorschau/silvester/tuecherzauber_64x16_vorschau.gif) | New Year's Eve | The mouse pulls an endless chain of colourful scarves from the top hat while the moon sinks from the sky, because it is hanging on the other end | 69.1 |
| [`plattkater`](vorschau/winter/plattkater_64x16_vorschau.gif) | Winter | A giant snowball rolls the cat flat as paper, the mouse pumps him up again, but too far, and he whizzes around like a balloon | 40.2 |
| [`chilinase`](vorschau/winter/chilinase_64x16_vorschau.gif) | Winter | The hare keeps stealing the snowman's carrot nose, so the snowman puts on a chilli pepper, and the hare dives bright red head first into the snow | 39.4 |
| [`zitronengesicht`](vorschau/winter/zitronengesicht_64x16_vorschau.gif) | Winter | The cat bites into a lemon and his whole head shrivels up, the mouse calmly eats the rest, and just watching makes his face pucker all over again | 47.1 |
| [`rabenkrug`](vorschau/winter/rabenkrug_64x16_vorschau.gif) | Winter | The thirsty raven drops stones into the jug until the water reaches the top, then a frog in a swim ring jumps in and drinks it all through a straw | 49.7 |
| [`tickkrokodil`](vorschau/silvester/tickkrokodil_64x16_vorschau.gif) | New Year's Eve | The mouse is looking for her alarm clock when she hears ticking inside the crocodile, at midnight it rings mightily and the clock jumps out | 71.2 |
| [`schnarchballon`](vorschau/silvester/schnarchballon_64x16_vorschau.gif) | New Year's Eve | With every snore the sleeping bear inflates a balloon, the mouse floats up to the fireworks on it and lands softly on his belly | 48.5 |
| [`laufgondel`](vorschau/winter/laufgondel_64x16_vorschau.gif) | Winter | the bear is so heavy that his cable car sinks to the ground, so he sticks his legs out and runs off with it | 67.1 |
| [`loewennetz`](vorschau/winter/loewennetz_64x16_vorschau.gif) | Winter | the lion lets the mouse go, skis into a safety net, and she gnaws him free again | 45.9 |
| [`gluckstausch`](vorschau/silvester/gluckstausch_64x16_vorschau.gif) | New Year's Eve | the hare swaps gold for a pig, a goose and a balloon and floats happily into the fireworks | 44.5 |
| [`paarlauf`](vorschau/winter/paarlauf_64x16_vorschau.gif) | Winter | in the pair skating the mouse suddenly lifts the elephant, and the judges fall over | 55.5 |
| [`schneemannliebe`](vorschau/winter/schneemannliebe_64x16_vorschau.gif) | Winter | two snowmen in love hop closer night after night until the child wraps one scarf around both | 47.8 |
| [`gute_nacht`](vorschau/winter/gute_nacht_64x16_vorschau.gif) | Winter | fox and hare keep waving good night in turn until they fall asleep together under one blanket in the middle | 60.8 |
| [`haare_zu_berge`](vorschau/winter/haare_zu_berge_64x16_vorschau.gif) | Winter | a fright makes the old man's white hair stand up like mountains, and tiny skiers are soon racing down the peaks | 68.4 |
| [`haubentaucher`](vorschau/winter/haubentaucher_64x16_vorschau.gif) | Winter | the grebe surfaces from the ice hole with a different hat each time, for under the ice the fish are swapping with him | 46.4 |
| [`hinterm_mond`](vorschau/silvester/hinterm_mond_64x16_vorschau.gif) | New Year's Eve | behind the moon a little bear sits in his armchair, unaware of anything, until a rocket taps him and he marvels at the fireworks from the top of the moon | 63.6 |
| [`frueher_vogel`](vorschau/winter/frueher_vogel_64x16_vorschau.gif) | Winter | the early bird waits outside the wormhole, but the worm simply turns over in bed once more | 40.7 |
| [`birkenzebra`](vorschau/winter/birkenzebra_64x16_vorschau.gif) | Winter | playing hide-and-seek in the birch wood, the mouse finds everyone except the zebra among the black and white trunks | 72.8 |
| [`blitzwolke`](vorschau/silvester/blitzwolke_64x16_vorschau.gif) | New Year's Eve | the sad storm cloud puts out the only rocket with a tear and makes up for it with colourful lightning fireworks | 58.4 |
| [`eis_brechen`](vorschau/winter/eis_brechen_64x16_vorschau.gif) | Winter | a wall of ice grows between two shy bears until the mouse breaks it with her little hammer | 54.6 |
| [`stille_wasser`](vorschau/winter/stille_wasser_64x16_vorschau.gif) | Winter | the elephant jumps into a small puddle and is gone, for there is a deep lake underneath | 47.8 |
| [`seilschlange`](vorschau/winter/seilschlange_64x16_vorschau.gif) | Winter | the hare skips over the rope until the rope gets dizzy, for it is a snake | 54.0 |
| [`aus_dem_haeuschen`](vorschau/silvester/aus_dem_haeuschen_64x16_vorschau.gif) | New Year's Eve | the snail jumps out of her shell with joy at the fireworks, and when she comes back the mouse has moved in | 43.5 |
| [`loch_im_eimer`](vorschau/winter/loch_im_eimer_64x16_vorschau.gif) | Winter | the bear's bucket drips all the way, the trail freezes overnight, and in the morning he slides along it on his belly | 48.6 |
| [`schichtwechsel`](vorschau/silvester/schichtwechsel_64x16_vorschau.gif) | New Year's Eve | owl and rooster share a bed and never meet, until the New Year's Eve fireworks wake the rooster | 67.9 |
| [`computermaus`](vorschau/silvester/computermaus_64x16_vorschau.gif) | New Year's Eve | the mouse falls in love with a computer mouse that never moves, but with every hop fireworks burst on the screen | 61.5 |
| [`gras_wachsen`](vorschau/winter/gras_wachsen_64x16_vorschau.gif) | Winter | The hare puts his ear to the snow and hears the grass grow until the green shoot tickles his ear and opens into a blue flower | 46.7 |
| [`blaues_vom_himmel`](vorschau/winter/blaues_vom_himmel_64x16_vorschau.gif) | Winter | The cat pulls the blue down from the sky and wraps the freezing mouse in it, and behind it the starry night appears | 51.5 |
| [`huetchen_eis`](vorschau/silvester/huetchen_eis_64x16_vorschau.gif) | New Year's Eve | Penguin, bear and mouse turn their party hats upside down, a snowball drops in, the confetti becomes sprinkles, and the ice cream is ready | 71.5 |
| [`schneetoepfer`](vorschau/winter/schneetoepfer_64x16_vorschau.gif) | Winter | The mouse throws a vase of snow on the potter's wheel, the bear nudges it to bits twice, so she spins him tall and slim instead and puts a flower on top | 49.1 |
| [`jahreskurbel`](vorschau/winter/jahreskurbel_64x16_vorschau.gif) | Winter | The mouse turns the crank of the seasons, and whenever the bear falls asleep it is spring again, until he pulls the crank out and takes it to bed | 57.5 |
| [`hamsterbacken`](vorschau/winter/hamsterbacken_64x16_vorschau.gif) | Winter | The hamster stuffs his cheeks so full that he no longer fits through his door, two mice squeeze, and it rains nuts | 66.8 |
| [`sonnenblume`](vorschau/winter/sonnenblume_64x16_vorschau.gif) | Winter | In the middle of dark winter a sunflower grows that really is a little sun, and the bear lies down beneath it in his sunglasses | 41.5 |
| [`tapetenwechsel`](vorschau/silvester/tapetenwechsel_64x16_vorschau.gif) | New Year's Eve | Under the old wallpaper there are fish on which the cat bumps his nose, and under the next one a night sky with real fireworks | 59.1 |
| [`aus_allen_wolken`](vorschau/winter/aus_allen_wolken_64x16_vorschau.gif) | Winter | The little bear falls from one cloud onto the next, and the very last one is a sheep that carries him away | 29.1 |
| [`regenbogenschal`](vorschau/winter/regenbogenschal_64x16_vorschau.gif) | Winter | The mouse throws the end of the rainbow to the freezing bear, and it winds itself around his neck as a colourful scarf | 50.6 |
| [`holzweg`](vorschau/winter/holzweg_64x16_vorschau.gif) | Winter | The bear wants to cross the water with only three planks, the otter keeps moving the last one to the front, and the parcel was for him all along | 49.3 |
| [`kalenderflieger`](vorschau/silvester/kalenderflieger_64x16_vorschau.gif) | New Year's Eve | The mouse folds the last calendar sheet into a paper plane, sails through the fireworks, and back home the new calendar is already on the wall | 42.2 |
| [`eiskugelmann`](vorschau/winter/eiskugelmann_64x16_vorschau.gif) | Winter | The snowman melts, so mouse and bear build a new one from three scoops of ice cream and a cone | 53.2 |
| [`gassi_gehen`](vorschau/winter/gassi_gehen_64x16_vorschau.gif) | Winter | The mouse walks the cat, the cat walks the dog, the dog walks the elephant, and he has to wait for his snail | 56.0 |
| [`fischpendel`](vorschau/winter/fischpendel_64x16_vorschau.gif) | Winter | The penguin swings through the snow gully on his belly, catches the seal's fish on the far side and swings back to his child | 61.4 |
| [`quietscheente`](vorschau/winter/quietscheente_64x16_vorschau.gif) | Winter | A lonely duckling cuddles up to a big squeaky duck, bounces on it and takes it along on a string when its mother comes | 49.1 |
| [`schreibmaschine`](vorschau/silvester/schreibmaschine_64x16_vorschau.gif) | New Year's Eve | The mouse hops across the keys and types coloured stars onto the paper, after the last jump they burst in the sky as fireworks | 65.6 |
| [`leuchtboden`](vorschau/silvester/leuchtboden_64x16_vorschau.gif) | New Year's Eve | Under mouse and hare the tiles only flash, but behind the slow snail the whole dance floor stays lit | 56.2 |
| [`scheibenwischer`](vorschau/winter/scheibenwischer_64x16_vorschau.gif) | Winter | The windscreen snows over completely until a cat's tail hanging from the roof wipes it clean, and the tomcat jumps onto the bonnet and grins in | 64.2 |
| [`pinguinladung`](vorschau/winter/pinguinladung_64x16_vorschau.gif) | Winter | The bear has ordered a load of snow, but the white heap from the tipper truck turns out to be penguins, and he happily slides across their backs | 39.9 |
| [`eisbaerfell`](vorschau/winter/eisbaerfell_64x16_vorschau.gif) | Winter | The polar bear is too warm, unzips his fur coat and goes for a swim, and when he returns three little penguins are asleep in it | 58.5 |
| [`kuchenberg`](vorschau/silvester/kuchenberg_64x16_vorschau.gif) | New Year's Eve | The mouse sledges down the white hill when coloured sprinkles start to fall, for the hill is a big cake, and the bear carries it to the party with the mouse on top | 64.9 |
| [`kippberg`](vorschau/winter/kippberg_64x16_vorschau.gif) | Winter | The sledging hill opens its eyes and kindly tips to the other side, so the mouse never has to climb up again | 45.7 |
| [`zeltschatten`](vorschau/winter/zeltschatten_64x16_vorschau.gif) | Winter | The shadow of a monster grows on the tent wall, but only the mouse comes out, with two twigs | 72.7 |
| [`sternenschirm`](vorschau/silvester/sternenschirm_64x16_vorschau.gif) | New Year's Eve | In the shower of stars the mouse turns her umbrella upside down and catches them, and it glows like a big lamp | 46.1 |
| [`fragehaken`](vorschau/winter/fragehaken_64x16_vorschau.gif) | Winter | The penguin turns a big question mark into a hockey stick, the dot is the puck, and it is a goal | 45.3 |
| [`ohrenwaermer`](vorschau/winter/ohrenwaermer_64x16_vorschau.gif) | Winter | Two mice nibble away the bear's doughnut earmuffs and then warm his cold ears themselves | 51.5 |
| [`wachskater`](vorschau/silvester/wachskater_64x16_vorschau.gif) | New Year's Eve | The mouse pours wax into the water, it becomes a fish, then a heart and then a cat, and the cat opens its eyes | 43.6 |
| [`moehrensteg`](vorschau/winter/moehrensteg_64x16_vorschau.gif) | Winter | The mouse strolls along a long orange walkway, which from afar is the carrot in the face of a giant snowman who has to sneeze | 33.7 |
| [`hosensegel`](vorschau/winter/hosensegel_64x16_vorschau.gif) | Winter | The wind tears off the sail, so the bear takes off his giant polka-dot underpants and hoists them, and the ice yacht shoots away faster than ever | 59.0 |
| [`schneemannsaat`](vorschau/winter/schneemannsaat_64x16_vorschau.gif) | Winter | The mouse plants a carrot in the snow and waters it, a whole snowman grows out of the ground, and a tiny one from the tiny carrot next to it | 42.6 |
| [`punktpunktkomma`](vorschau/silvester/punktpunktkomma_64x16_vorschau.gif) | New Year's Eve | Rockets draw on the sky: dot, dot, comma, dash, and the last one races round in a circle, and there is the smiling moon face | 45.2 |
| [`viererbob`](vorschau/winter/viererbob_64x16_vorschau.gif) | Winter | The fourth penguin misses the bobsleigh and overtakes it on its belly | 70.5 |
| [`mond_am_haken`](vorschau/winter/mond_am_haken_64x16_vorschau.gif) | Winter | The penguin hooks the reflection and pulls the real moon onto the ice | 55.7 |
| [`minus_geklaut`](vorschau/winter/minus_geklaut_64x16_vorschau.gif) | Winter | The mouse borrows the minus sign as a sledge, and minus 8 degrees turns into spring | 49.5 |
| [`comicstreifen`](vorschau/winter/comicstreifen_64x16_vorschau.gif) | Winter | A snowball flies through all four panels of a comic strip, and a giant one comes back | 66.9 |
| [`kleiner_planet`](vorschau/winter/kleiner_planet_64x16_vorschau.gif) | Winter | The mouse walks once around the little planet and meets her own snowman again | 61.4 |
| [`das_dreieck`](vorschau/silvester/das_dreieck_64x16_vorschau.gif) | New Year's Eve | A red triangle is first a roof, then a hat and finally the tip of a rocket | 46.4 |
| [`schielkater`](vorschau/winter/schielkater_64x16_vorschau.gif) | Winter | A snowflake lands on the cat's nose, he squints, sneezes and gets it back in exactly the same spot | 56.9 |
| [`ball_kommt_wieder`](vorschau/winter/ball_kommt_wieder_64x16_vorschau.gif) | Winter | The snowball flies out on the right and comes back in on the left until the child finally catches it | 42.8 |
| [`weiss_auf_weiss`](vorschau/winter/weiss_auf_weiss_64x16_vorschau.gif) | Winter | Three black dots in all the white start to blink, and when night falls they belong to the huge polar bear | 35.0 |
| [`schreck_im_fernglas`](vorschau/winter/schreck_im_fernglas_64x16_vorschau.gif) | Winter | Through her binoculars the mouse sees the moon, a star and suddenly a gigantic green eye | 46.8 |
| [`nullen_schauen`](vorschau/silvester/nullen_schauen_64x16_vorschau.gif) | New Year's Eve | At midnight the clock's four zeros become eyes and the colon two noses, and two faces laugh at each other | 32.1 |
| [`farblichtbaer`](vorschau/silvester/farblichtbaer_64x16_vorschau.gif) | New Year's Eve | With every rocket the polar bear glows in its colour, and in the end the bright stripes stay on him | 38.8 |
| [`tag_gegen_nacht`](vorschau/winter/tag_gegen_nacht_64x16_vorschau.gif) | Winter | Sun and moon push the border between day and night back and forth, until they make up and the sky turns pink | 42.2 |
| [`wer_wirft_da`](vorschau/winter/wer_wirft_da_64x16_vorschau.gif) | Winter | Three times the little bear gets a snowball on the head, and behind the cloud the moon is giggling | 67.2 |
| [`zwei_winde`](vorschau/winter/zwei_winde_64x16_vorschau.gif) | Winter | Two clouds blow the mouse back and forth, until both puff at once and she shoots all the way up to the moon | 51.0 |
| [`feuerwerk_im_auge`](vorschau/silvester/feuerwerk_im_auge_64x16_vorschau.gif) | New Year's Eve | Tiny rockets burst inside two green circles, then the circles blink, and they are the eyes of the giant cat reflecting the fireworks | 44.5 |
| [`null_per_schnecke`](vorschau/silvester/null_per_schnecke_64x16_vorschau.gif) | New Year's Eve | The 3, the 2 and the 1 are already there, but the zero is coming very slowly, because it is a snail's shell | 65.3 |
| [`wer_baut_wen`](vorschau/winter/wer_baut_wen_64x16_vorschau.gif) | Winter | The bear builds a snowman, and at night the snowman builds the bear out of snow | 43.5 |
| [`zug_kommt_zurueck`](vorschau/winter/zug_kommt_zurueck_64x16_vorschau.gif) | Winter | The little penguin has missed the train, so the train backs into the station again and picks him up | 73.2 |
| [`eine_geht_nach_unten`](vorschau/silvester/eine_geht_nach_unten_64x16_vorschau.gif) | New Year's Eve | Two rockets fly up, the third sinks down into the snow, because it was a carrot and the hare has fetched it | 54.5 |
| [`pfuetzen_finden_sich`](vorschau/winter/pfuetzen_finden_sich_64x16_vorschau.gif) | Winter | Two snowmen cannot reach each other, so they melt, flow together and stand arm in arm in the morning | 38.0 |
| [`drei_kekse_bis_null`](vorschau/silvester/drei_kekse_bis_null_64x16_vorschau.gif) | New Year's Eve | With every cookie the bear eats, the big number drops by one, and with the last it is midnight | 53.7 |
| [`minus_wird_plus`](vorschau/winter/minus_wird_plus_64x16_vorschau.gif) | Winter | Mouse plus bear equals a heart, until a sparrow steals a stroke and a carrot saves the sum | 52.2 |
| [`hals_hoert_nicht_auf`](vorschau/winter/hals_hoert_nicht_auf_64x16_vorschau.gif) | Winter | The little head behind the hill belongs to a giraffe | 37.1 |
| [`zweite_sonne`](vorschau/winter/zweite_sonne_64x16_vorschau.gif) | Winter | The second sun of the morning is a yawning lion | 47.3 |
| [`zwei_monde_am_fenster`](vorschau/silvester/zwei_monde_am_fenster_64x16_vorschau.gif) | New Year's Eve | two moons blink through the window, and in the light of the fireworks they turn out to be the eyes of a giant owl | 48.7 |
| [`kugel_nimmt_alles_mit`](vorschau/winter/kugel_nimmt_alles_mit_64x16_vorschau.gif) | Winter | A rolling snowball picks up stones, a carrot and a hat, and in the end everything sits in just the right place | 41.6 |
| [`eins_wird_null`](vorschau/silvester/eins_wird_null_64x16_vorschau.gif) | New Year's Eve | After the 3, the 2 and the 1 the zero is missing, then the mouse nudges the 1, and it was the zero seen from the side | 44.8 |
| [`schafe_decken_zu`](vorschau/winter/schafe_decken_zu_64x16_vorschau.gif) | Winter | The little bear is shivering in the winter night, then two sheep cuddle up to him, a tiny one jumps onto his head as a fur hat, and he falls blissfully asleep | 44.0 |
| [`schneemann_als_wolke`](vorschau/winter/schneemann_als_wolke_64x16_vorschau.gif) | Winter | The snowman melts, rises as a cloud with his hat and carrot, snows himself a new belly and sits down on it | 50.7 |
| [`schornstein_wird_haustuer`](vorschau/winter/schornstein_wird_haustuer_64x16_vorschau.gif) | Winter | It snows until only the chimneys are showing, so the mouse climbs out at the top and visits the bear | 39.0 |
| [`torte_zaehlt_mit`](vorschau/silvester/torte_zaehlt_mit_64x16_vorschau.gif) | New Year's Eve | The bear blows out two candles on the cake, but only the mouse manages the last one with a tiny puff | 70.5 |
| [`schirm_wird_schlitten`](vorschau/winter/schirm_wird_schlitten_64x16_vorschau.gif) | Winter | The wind turns the bear's and mouse's umbrella inside out, so they set it in the snow, climb in and whizz down the slope | 62.8 |
| [`igel_ist_der_besen`](vorschau/silvester/igel_ist_der_besen_64x16_vorschau.gif) | New Year's Eve | The bear sweeps and sweeps the confetti, then the hedgehog rolls right through it and every scrap sticks to his spines | 65.0 |
| [`schnecke_nimmt_sie_mit`](vorschau/winter/schnecke_nimmt_sie_mit_64x16_vorschau.gif) | Winter | The mouse is freezing on a snowy hill when the snail comes by with a lit window in its shell and takes her along | 56.1 |
| [`flamingo_wird_wieder_rosa`](vorschau/winter/flamingo_wird_wieder_rosa_64x16_vorschau.gif) | Winter | The flamingo turns all white from the cold, so the mouse brings him raspberry juice, and with every sip he turns pink again | 45.9 |
| [`pinguin_vertritt_den_kuckuck`](vorschau/winter/pinguin_vertritt_den_kuckuck_64x16_vorschau.gif) | Winter | It is too cold for the cuckoo in the clock, so he flies off to the sun with his suitcase, and at the next call a penguin stands in the little door | 69.7 |
| [`schnee_wandert_weiter`](vorschau/winter/schnee_wandert_weiter_64x16_vorschau.gif) | Winter | One fir tree shakes its snow onto the next, that one onto the third and that one onto the bear, who shakes it right back onto all three | 58.0 |
| [`ruessel_zaehlt_herunter`](vorschau/silvester/ruessel_zaehlt_herunter_64x16_vorschau.gif) | New Year's Eve | The elephant bends its trunk into a 3, a 2 and a 1, and the fireworks burst through the big zero | 61.1 |
| [`huegel_sind_ein_kamel`](vorschau/winter/huegel_sind_ein_kamel_64x16_vorschau.gif) | Winter | The mouse sledges over two snowy hills, which rise up, and it finds itself sitting between the humps of a camel | 49.7 |
| [`kleiner_kopf_grosser_hals`](vorschau/winter/kleiner_kopf_grosser_hals_64x16_vorschau.gif) | Winter | A small head peeks over the hill, but underneath a whole giraffe appears | 53.3 |
| [`vier_berge_ein_dino`](vorschau/winter/vier_berge_ein_dino_64x16_vorschau.gif) | Winter | Four snowy mountains walk away because they are the spikes on a dinosaur's back | 63.4 |
| [`wolke_bringt_die_piste`](vorschau/winter/wolke_bringt_die_piste_64x16_vorschau.gif) | Winter | The mouse's little snow cloud turns the green meadow white, and now the bear can go sledging | 47.5 |
| [`schneegesicht_zaehlt_herunter`](vorschau/silvester/schneegesicht_zaehlt_herunter_64x16_vorschau.gif) | New Year's Eve | A snowman gets three hairs, two eyes, one nose and the zero as its mouth during the countdown | 63.9 |
| [`test_app`](gifs/sonstiges/test_app_64x16.gif) | Test | test GIF from the app capture (used by the tests, not a Christmas animation) | – |


| | | |
|---|---|---|
| ![](vorschau/winter/kamin_64x16_vorschau.gif) | ![](vorschau/advent/zug_64x16_vorschau.gif) | ![](vorschau/advent/advent4_64x16_vorschau.gif) |
| ![](vorschau/winter/winterwald_64x16_vorschau.gif) | ![](vorschau/advent/nikolaus_64x16_vorschau.gif) | ![](vorschau/silvester/feuerwerk_64x16_vorschau.gif) |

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
python3 animationen/erzeugen.py my_motif --bogen   # GIF (gifs/THEME/), preview (vorschau/THEME/) and a contact sheet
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
| [`schaukelschnee`](vorschau/winter/schaukelschnee_64x16_vorschau.gif) | Winter | the child swings under the snowy branch until it is all white, jumps out of its snow shell, and a little snowman keeps swinging on its own |
| [`mitfahrer`](vorschau/winter/mitfahrer_64x16_vorschau.gif) | Winter | the child pulls the sledge, and every time it looks back someone else is riding: the dog, the cat, finally a snowman |
| [`hasenwette`](vorschau/winter/hasenwette_64x16_vorschau.gif) | Winter | the fox races the hare around the fir tree, but a hare is already waiting at each end, because there are two of them |
| [`eisberg_versteck`](vorschau/winter/eisberg_versteck_64x16_vorschau.gif) | Winter | a penguin hides behind an iceberg that drifts away until the seal finds him |
| [`pinguinwaerme`](vorschau/winter/pinguinwaerme_64x16_vorschau.gif) | Winter | three penguins huddle in a blizzard, the outermost keeps moving to the sheltered side |
| [`welcher_haufen`](vorschau/winter/welcher_haufen_64x16_vorschau.gif) | Winter | Grandpa digs into three snow mounds: a snowman, the dog and finally his car |
| [`dampfwerk`](vorschau/silvester/dampfwerk_64x16_vorschau.gif) | New Year's Eve | at midnight the little engine whistles colourful rings from its chimney that burst into fireworks |
| [`pinguindirigent`](vorschau/silvester/pinguindirigent_64x16_vorschau.gif) | New Year's Eve | the penguin conducts the fireworks in time and topples into the water on his bow |
| [`bunter_schwan`](vorschau/silvester/bunter_schwan_64x16_vorschau.gif) | New Year's Eve | the swan flies through the fireworks and lands with shimmering rainbow feathers |
| [`echorakete`](vorschau/silvester/echorakete_64x16_vorschau.gif) | New Year's Eve | an echo rocket bursts over the opposite mountain, the last one twice as big |
| [`sternlaterne`](vorschau/silvester/sternlaterne_64x16_vorschau.gif) | New Year's Eve | a shooting star falls into the night watchman's lantern, which now sparkles in colour |
| [`rentier_verpackt`](vorschau/advent/rentier_verpackt_64x16_vorschau.gif) | Advent | the freshly wrapped giant present stands up and walks off, the reindeer peeking out on top |
| [`weihnachtsmann_ski`](vorschau/advent/weihnachtsmann_ski_64x16_vorschau.gif) | Advent | Santa ski-jumps right into the chimney, only his sack stays on the roof |
| [`keksrueckgabe`](vorschau/weihnachten/keksrueckgabe_64x16_vorschau.gif) | Christmas | the mouse quickly puts the cookie back when the cat blinks, then sneaks off with two |
| [`geschenkstapel_katze`](vorschau/weihnachten/geschenkstapel_katze_64x16_vorschau.gif) | Christmas | the child unpacks the gift pile from the bottom while the cat on top keeps sleeping |
| [`kugelspiegel`](vorschau/weihnachten/kugelspiegel_64x16_vorschau.gif) | Christmas | the cat arches its back at its reflection in a bauble and dashes off |
| [`briefretter`](vorschau/advent/briefretter_64x16_vorschau.gif) | Advent | the robin catches the wind-blown wish list and delivers it to Santa |
| [`nikolausstiefel`](vorschau/advent/nikolausstiefel_64x16_vorschau.gif) | Advent | St Nicholas tosses gifts into the boots, a puppy already sits in the last one |
| [`paketberg`](vorschau/advent/paketberg_64x16_vorschau.gif) | Advent | the reindeer pulls off, the parcels tumble from the sleigh, the top one lands on the elf |
| [`wichtel_fleiss`](vorschau/advent/wichtel_fleiss_64x16_vorschau.gif) | Advent | Santa naps in his armchair while the elves pack the whole sleigh |
| [`schaf_stern`](vorschau/advent/schaf_stern_64x16_vorschau.gif) | Advent | a sheep follows the shining star until it stops above the stable |
| [`baumtraeger`](vorschau/advent/baumtraeger_64x16_vorschau.gif) | Advent | Grandpa, child and dog carry the Christmas tree home, the dog holding the tip |
| [`bauchrutsche`](vorschau/winter/bauchrutsche_64x16_vorschau.gif) | Winter | seal and penguins belly-slide into the water, the last one needs a push |
| [`lawinenball`](vorschau/winter/lawinenball_64x16_vorschau.gif) | Winter | a rolling snowball knocks the snowman over, rebuilt he is twice as plump |
| [`nussversteck`](vorschau/winter/nussversteck_64x16_vorschau.gif) | Winter | the squirrel digs in vain for its nut until the hare points out the spot |
| [`schattenjagd`](vorschau/winter/schattenjagd_64x16_vorschau.gif) | Winter | the puppy chases its moonlit shadow until a cloud swallows it |
| [`schirm_fuer_schneemann`](vorschau/winter/schirm_fuer_schneemann_64x16_vorschau.gif) | Winter | the snowman drips in the sun until the child puts up a colourful umbrella for him |
| [`muetzenflug`](vorschau/winter/muetzenflug_64x16_vorschau.gif) | Winter | while sledding, the child's hat flies right onto the snowman's head |
| [`bonbonkrone`](vorschau/silvester/bonbonkrone_64x16_vorschau.gif) | New Year's Eve | two elves pull a cracker, both tumble over and the paper crown lands on the cat |
| [`fensterschlag`](vorschau/silvester/fensterschlag_64x16_vorschau.gif) | New Year's Eve | every third midnight chime opens a window with an animal, at the twelfth the fireworks start |
| [`konfettipuff`](vorschau/silvester/konfettipuff_64x16_vorschau.gif) | New Year's Eve | the puppy peers into the confetti cannon, puff, and turns all colourful |
| [`neujahrsbad`](vorschau/silvester/neujahrsbad_64x16_vorschau.gif) | New Year's Eve | the penguins jump into the icy water at midnight, the seal nudges the last one in |
| [`jahreszug`](vorschau/silvester/jahreszug_64x16_vorschau.gif) | New Year's Eve | at midnight the little train rolls by with waving animals, rockets rising behind it |
| [`kleeregen`](vorschau/silvester/kleeregen_64x16_vorschau.gif) | New Year's Eve | the last rocket rains four-leaf clovers, the hare catches one and hops in circles |
| [`nordlicht_zugabe`](vorschau/silvester/nordlicht_zugabe_64x16_vorschau.gif) | New Year's Eve | after the fireworks fox and hare turn away, then the northern lights dance as an encore |
| [`kalendermaus`](vorschau/advent/kalendermaus_64x16_vorschau.gif) | Advent | A skinny mouse slips into the first door of the advent calendar, eats its way through all of them and comes out of the last one round as a ball |
| [`muetze_laeuft`](vorschau/advent/muetze_laeuft_64x16_vorschau.gif) | Advent | The wind blows Santa's hat onto a little mouse, and now the hat runs away all by itself |
| [`lichterkettenhund`](vorschau/advent/lichterkettenhund_64x16_vorschau.gif) | Advent | The dog gets tangled in the string of lights and runs around the Christmas tree until it is fully decorated |
| [`wolkenschub`](vorschau/advent/wolkenschub_64x16_vorschau.gif) | Advent | The little angel pushes a snow cloud over the village, roof after roof turns white, and he wears what is left of it as a hat |
| [`moehrenantrieb`](vorschau/advent/moehrenantrieb_64x16_vorschau.gif) | Advent | The dozing reindeer only pulls the sleigh once the elf dangles a carrot from a rod in front of its nose |
| [`kugelbrueter`](vorschau/advent/kugelbrueter_64x16_vorschau.gif) | Advent | Next to a real egg, the penguin tries to hatch a red Christmas bauble until the seal brings a little tree for it |
| [`wandergeschenk`](vorschau/weihnachten/wandergeschenk_64x16_vorschau.gif) | Christmas | A present travels from the child to grandpa, to mum, to the dog and back to the child, and a big heart pops out |
| [`keksangel`](vorschau/weihnachten/keksangel_64x16_vorschau.gif) | Christmas | The mouse fishes for cookies with a candy cane, right past the nose of the sleeping cat |
| [`mausezug`](vorschau/weihnachten/mausezug_64x16_vorschau.gif) | Christmas | The cat leaps after the mouse into the toy train and then peacefully rides along in the last wagon |
| [`geschenk_schnarcht`](vorschau/weihnachten/geschenk_schnarcht_64x16_vorschau.gif) | Christmas | A present is snoring under the Christmas tree, the child lifts the lid, and the cat is asleep inside |
| [`riesenmoehre`](vorschau/winter/riesenmoehre_64x16_vorschau.gif) | Winter | Hare and fox tug at the carrot in vain, only with the little mouse's help does a giant one pop out |
| [`schneeball_zurueck`](vorschau/winter/schneeball_zurueck_64x16_vorschau.gif) | Winter | Every snowball comes back over the hill bigger, until the child is stuck in snow up to the hat, and a tiny bear cub peeks out from behind |
| [`schirmflug`](vorschau/winter/schirmflug_64x16_vorschau.gif) | Winter | The snowstorm carries the penguin with its red umbrella across the water to the other penguins |
| [`muetze_taucht`](vorschau/winter/muetze_taucht_64x16_vorschau.gif) | Winter | The penguin's hat falls into the ice hole, then the seal surfaces wearing it and tosses it back |
| [`opa_schlittert`](vorschau/winter/opa_schlittert_64x16_vorschau.gif) | Winter | Grandpa shakes his head at the sliding children, and as soon as they are gone he slides across the ice cheering himself |
| [`kugelhund`](vorschau/winter/kugelhund_64x16_vorschau.gif) | Winter | The child accidentally rolls the little dog into the giant snowball, until the ball suddenly wags its tail |
| [`fischfeuerwerk`](vorschau/silvester/fischfeuerwerk_64x16_vorschau.gif) | New Year's Eve | The fish under the ice blow bubbles that burst as colorfully and in time with the rockets above |
| [`huettenplatz`](vorschau/silvester/huettenplatz_64x16_vorschau.gif) | New Year's Eve | Dog and cat hide from the bangs in the kennel, and together they dare to watch the fireworks |
| [`monddecke`](vorschau/silvester/monddecke_64x16_vorschau.gif) | New Year's Eve | Before every bang the moon pulls the cloud over its head like a blanket, and only beams at the last rocket |
| [`schornsteinkonfetti`](vorschau/silvester/schornsteinkonfetti_64x16_vorschau.gif) | New Year's Eve | The gnome pours a sack of confetti down the chimney, it rumbles, and at midnight colourful fireworks shoot out |
| [`kleespur`](vorschau/silvester/kleespur_64x16_vorschau.gif) | New Year's Eve | Clover sprouts in the lucky pig's footprints, the hare nibbles it all up and saves only the last leaf for the pig |
| [`raketenbrief`](vorschau/silvester/raketenbrief_64x16_vorschau.gif) | New Year's Eve | The penguin sends the seal its heart in a little rocket, and the seal answers with a giant heart in the sky |
| [`hut_hopst`](vorschau/silvester/hut_hopst_64x16_vorschau.gif) | New Year's Eve | With every bang the snowman's top hat hops off his head, and at the biggest one it lands on the hare with only the ears sticking out |
| [`robbe_duckt_sich`](vorschau/silvester/robbe_duckt_sich_64x16_vorschau.gif) | New Year's Eve | The curious seal ducks under at every bang and only stays up to marvel at the quiet heart rocket |
| [`sternpuster`](vorschau/advent/sternpuster_64x16_vorschau.gif) | Advent | the little angel sneezes and blows out all the stars, so it fetches some light from the moon and lights them again one by one |
| [`kugelwetter`](vorschau/advent/kugelwetter_64x16_vorschau.gif) | Advent | a child shakes the snow globe and it snows outside the window at the very same moment, until everything is snowed in and a hare peeks in through the snow |
| [`baumgiesser`](vorschau/advent/baumgiesser_64x16_vorschau.gif) | Advent | a child waters a tiny fir that shoots up with every pour until its tip meets the star in the sky and the whole tree lights up |
| [`nusshelfer`](vorschau/advent/nusshelfer_64x16_vorschau.gif) | Advent | the squirrel cannot open its nut and tosses it into the nutcracker's mouth, crack, and the kernel lands right at its paws |
| [`mausschatten`](vorschau/advent/mausschatten_64x16_vorschau.gif) | Advent | a huge shadow with round ears frightens the cat, but it shrinks and shrinks until only a tiny mouse stands there waving |
| [`keksversteck`](vorschau/advent/keksversteck_64x16_vorschau.gif) | Advent | the mouse eats a gingerbread man from the row and stands stock-still in the gap when the cat comes, sniffs, shakes its head and leaves |
| [`stiefelkitzel`](vorschau/weihnachten/stiefelkitzel_64x16_vorschau.gif) | Christmas | Santa is stuck in the chimney until the cat tickles his boots from below and he shoots out laughing, and a present drops down as a thank-you |
| [`bartmaus`](vorschau/weihnachten/bartmaus_64x16_vorschau.gif) | Christmas | something tickles in Santa's beard, he looks left and right, and out peek two little mice |
| [`bandtanz`](vorschau/weihnachten/bandtanz_64x16_vorschau.gif) | Christmas | the elf cannot tie up the parcel, so he plays the flute, and the red ribbon dances like a snake and ties itself into a bow |
| [`wackelpudding`](vorschau/weihnachten/wackelpudding_64x16_vorschau.gif) | Christmas | the cat pokes the green jelly and wobbles its head along, until the third time the jelly swings back and knocks it over |
| [`sonnenmuetze`](vorschau/winter/sonnenmuetze_64x16_vorschau.gif) | Winter | the winter sun shivers, ducks behind the mountain and returns with a bobble hat and scarf to beam across the valley |
| [`gaehnkette`](vorschau/winter/gaehnkette_64x16_vorschau.gif) | Winter | the polar bear yawns, which makes the seal and the penguin yawn and fall asleep, and finally even the moon yawns and turns off the light |
| [`mondkaese`](vorschau/winter/mondkaese_64x16_vorschau.gif) | Winter | the mouse takes the full moon for a cheese, climbs the highest roof, nibbles it down to a crescent and falls asleep in it, round as a ball |
| [`badewelle`](vorschau/winter/badewelle_64x16_vorschau.gif) | Winter | hare and fox enjoy their bath until the big bear plops in, all the water sloshes out, and the three of them sit there high and dry |
| [`muetzentausch`](vorschau/winter/muetzentausch_64x16_vorschau.gif) | Winter | two penguins slide into each other, their hats fly up and land swapped, both laugh and waddle on wearing the other's hat |
| [`wolkenschaf`](vorschau/winter/wolkenschaf_64x16_vorschau.gif) | Winter | a little cloud grows a head and legs, copies everything the sheep does and says goodbye with a few snowflakes |
| [`augen_im_wald`](vorschau/winter/augen_im_wald_64x16_vorschau.gif) | Winter | more and more eyes light up in the dark forest and the hare trembles, then the moon rises and it is only the owl, the fox and the squirrel |
| [`zeigerkuss`](vorschau/silvester/zeigerkuss_64x16_vorschau.gif) | New Year's Eve | the clock's big hand chases the little one, at midnight they kiss at the very top while fireworks burst all around |
| [`sonne_feiert_mit`](vorschau/silvester/sonne_feiert_mit_64x16_vorschau.gif) | New Year's Eve | the moon celebrates New Year's Eve all alone until the sun drops by in her nightcap, clinks glasses with him and goes back to bed yawning |
| [`konfettiruessel`](vorschau/silvester/konfettiruessel_64x16_vorschau.gif) | New Year's Eve | the elephant sucks up all the confetti, it tickles, and he sneezes a huge colourful firework into the air |
| [`feuerwerkknaeuel`](vorschau/silvester/feuerwerkknaeuel_64x16_vorschau.gif) | New Year's Eve | the cat pulls the glowing thread of a firework blossom, it unravels ring by ring, and he ends up playing with a colourful ball of yarn |
| [`funkenhund`](vorschau/silvester/funkenhund_64x16_vorschau.gif) | New Year's Eve | a child draws a dog in the night air with a sparkler, it comes to life, romps through the snow and at midnight bursts into stars that stay in the sky as a constellation |
| [`kuerbiskutsche`](vorschau/silvester/kuerbiskutsche_64x16_vorschau.gif) | New Year's Eve | a golden coach with a white horse rides through the night, at the stroke of midnight it goes poof, leaving a pumpkin in the snow, and a little mouse shrugs and rolls it home |
| [`rakete_verschlaeft`](vorschau/silvester/rakete_verschlaeft_64x16_vorschau.gif) | New Year's Eve | two rockets whizz off while the third snores on under its nightcap, only the last bang wakes it, it hurries after them and makes the biggest burst of all |
| [`netzfeuerwerk`](vorschau/silvester/netzfeuerwerk_64x16_vorschau.gif) | New Year's Eve | the little spider marvels at the fireworks and spins them thread by thread, until the hoarfrost makes her web glitter in the very same colours |
| [`winkekatze`](vorschau/silvester/winkekatze_64x16_vorschau.gif) | New Year's Eve | the tomcat waves back at the golden lucky cat, shyly at first, then in time, and at midnight the two high-five so that lucky coins rain down |
| [`stollenrodeln`](vorschau/advent/stollenrodeln_64x16_vorschau.gif) | Advent | icing sugar falls on the Christmas stollen, the mouse takes it for snow, sledges down in a nutshell and pops out of the sugar heap all white |
| [`zipfelbaum`](vorschau/advent/zipfelbaum_64x16_vorschau.gif) | Advent | two mice mistake the sleeping gnome's green pointed hat for a Christmas tree and decorate it, and when he wakes up he laughs and makes it glow |
| [`gluehnase`](vorschau/advent/gluehnase_64x16_vorschau.gif) | Advent | the reindeer's red nose goes out, the gnome screws in a green and then a blue one like light bulbs, and only the red one makes it beam again |
| [`kugelpendel`](vorschau/advent/kugelpendel_64x16_vorschau.gif) | Advent | the tomcat and the dog take turns nudging five hanging baubles, and click clack, only the last one swings out and back |
| [`lebkuchenarzt`](vorschau/advent/lebkuchenarzt_64x16_vorschau.gif) | Advent | the gingerbread man waves so hard that his arm breaks off, the gnome glues it back on with icing and gets a big hug in return |
| [`orgelmaeuse`](vorschau/advent/orgelmaeuse_64x16_vorschau.gif) | Advent | the gnome plays the organ, with every note a little mouse peeps out of a pipe behind him, and at the final chord they all sing along |
| [`spiegeltrick`](vorschau/weihnachten/spiegeltrick_64x16_vorschau.gif) | Christmas | Santa's mirror image copies his every move until its false beard slips off and a gnome is standing in the empty frame |
| [`mondteig`](vorschau/weihnachten/mondteig_64x16_vorschau.gif) | Christmas | the little angel cuts stars out of the full moon like cookies, hangs them in the sky and falls asleep in the crescent that is left |
| [`nickduell`](vorschau/weihnachten/nickduell_64x16_vorschau.gif) | Christmas | the reindeer nods hello to the rocking horse, which nods back and never stops until the reindeer sits down dizzy |
| [`muetzenfaden`](vorschau/weihnachten/muetzenfaden_64x16_vorschau.gif) | Christmas | the tomcat pulls a thread and unravels Santa's hat, then curls up on the cold head as a new hat himself |
| [`ohrensocken`](vorschau/winter/ohrensocken_64x16_vorschau.gif) | Winter | the child pulls colourful socks over the freezing hare's ears, and at once two more hares turn up and hold out theirs |
| [`nase_zu`](vorschau/winter/nase_zu_64x16_vorschau.gif) | Winter | playing hide-and-seek, the polar bear covers his black nose and vanishes in the snow until the penguin's bobble makes him sneeze |
| [`schwanzschal`](vorschau/winter/schwanzschal_64x16_vorschau.gif) | Winter | the squirrel slides over to the shivering robin, wraps its bushy tail around it like a scarf, and both fall asleep in the falling snow |
| [`robbe_am_haken`](vorschau/winter/robbe_am_haken_64x16_vorschau.gif) | Winter | under the ice the seal hangs first a rubber boot, then a starfish on the fishing penguin's hook, and finally pulls him into the water to join her |
| [`mondkonzert`](vorschau/winter/mondkonzert_64x16_vorschau.gif) | Winter | the dog howls so badly that the moon puts on earmuffs, but for the second, very soft song he takes them off and sways to the beat |
| [`kopftausch`](vorschau/winter/kopftausch_64x16_vorschau.gif) | Winter | two snowmen bow so deeply that their heads roll off, and in their hurry each puts on the wrong one |
| [`eisgesicht`](vorschau/winter/eisgesicht_64x16_vorschau.gif) | Winter | seen from above, a child skates a face onto the ice, which suddenly winks, and the child plops down in amazement |
| [`funkenstrauss`](vorschau/silvester/funkenstrauss_64x16_vorschau.gif) | New Year's Eve | the gnome picks firework blossoms from the sky on his ladder and gives Grandma the bouquet, which keeps sparkling in its vase |
| [`sanduhrwende`](vorschau/silvester/sanduhrwende_64x16_vorschau.gif) | New Year's Eve | after the last grain of the year the tomcat and the mouse turn the big hourglass over together, and now colourful sparks trickle down |
| [`viertes_blatt`](vorschau/silvester/viertes_blatt_64x16_vorschau.gif) | New Year's Eve | the lucky pig finds only a three-leaf clover and droops its ears until at midnight a green spark lands on it as the fourth leaf |
| [`geweihballon`](vorschau/silvester/geweihballon_64x16_vorschau.gif) | New Year's Eve | every balloon pops on the reindeer's antlers until at midnight his friends bring theirs and each bang rains colourful confetti |
| [`kopfkreisel`](vorschau/silvester/kopfkreisel_64x16_vorschau.gif) | New Year's Eve | the snowman turns his head after the rockets until his face is stuck at the back, and the hare pushes him round again by his carrot nose |
| [`mitternachtskueken`](vorschau/silvester/mitternachtskueken_64x16_vorschau.gif) | New Year's Eve | with every rocket the egg on the penguin's feet wobbles a little more, at midnight it bursts open and out hops a tiny chick in a party hat |
| [`falsche_luftschlange`](vorschau/silvester/falsche_luftschlange_64x16_vorschau.gif) | New Year's Eve | the mouse pulls one paper streamer after another off the sofa, but the third is the sleeping tabby's tail, and she tucks it in very quietly |
| [`drachenballon`](vorschau/silvester/drachenballon_64x16_vorschau.gif) | New Year's Eve | the little dragon's hot breath makes the balloon grow and grow, it lifts him over the village into the fireworks, then he whizzes back in zigzags |
| [`glaeserklang`](vorschau/silvester/glaeserklang_64x16_vorschau.gif) | New Year's Eve | the mouse taps five glasses with a spoon, a coloured bubble rises from each, and in the end they all burst at once as fireworks |
| [`kaugummi_nuss`](vorschau/advent/kaugummi_nuss_64x16_vorschau.gif) | Advent | the nutcracker cracks nut after nut until the mouse tosses him a pink ball and a huge bubble-gum bubble bursts all over his face |
| [`kerzenhocker`](vorschau/advent/kerzenhocker_64x16_vorschau.gif) | Advent | the first Advent candle has burned right down, so the elf slides a parcel under it and all four shine at the same height |
| [`kugelschirm`](vorschau/advent/kugelschirm_64x16_vorschau.gif) | Advent | the cat keeps shaking the snow globe until the little snowman inside opens an umbrella in time and sticks out his tongue |
| [`bartleine`](vorschau/advent/bartleine_64x16_vorschau.gif) | Advent | the mouse stretches sleeping Santa's long beard across the room as a washing line, and when he laughs all the socks dance |
| [`ersatzstern`](vorschau/advent/ersatzstern_64x16_vorschau.gif) | Advent | one bulb on the string of lights stays dark, so a little star climbs down from the sky and settles beaming into the gap |
| [`baumschal`](vorschau/advent/baumschal_64x16_vorschau.gif) | Advent | the child winds a long red scarf around the shivering fir until it looks like a decorated Christmas tree and waves its branches |
| [`mausesocke`](vorschau/weihnachten/mausesocke_64x16_vorschau.gif) | Christmas | Santa fills the big stockings by the fireplace and squeezes a huge cheese into the mouse's tiny one until it stretches to the floor |
| [`hirten_zaehlen`](vorschau/weihnachten/hirten_zaehlen_64x16_vorschau.gif) | Christmas | the sheep cannot fall asleep and counts shepherds jumping over a fence until the fourth one simply lies down as well |
| [`mondgarderobe`](vorschau/weihnachten/mondgarderobe_64x16_vorschau.gif) | Christmas | Santa hangs his hat on the crescent moon for a nap, the moon drifts off wearing it so proudly that he lets it keep the hat |
| [`zuckerski`](vorschau/weihnachten/zuckerski_64x16_vorschau.gif) | Christmas | the mouse skis down the gingerbread roof on two candy canes right up to the dog, who licks the skis away from under her feet |
| [`kakao_eis`](vorschau/winter/kakao_eis_64x16_vorschau.gif) | Winter | the cocoa is far too hot for the snowman, so he sticks a twig in, blows an icy breath and pulls out a chocolate ice lolly |
| [`walinsel`](vorschau/winter/walinsel_64x16_vorschau.gif) | Winter | two penguins plant their flag on a small dark island, which opens an eye, blows a fountain and swims away with them |
| [`kurze_decke`](vorschau/winter/kurze_decke_64x16_vorschau.gif) | Winter | the bear's blanket covers either his nose or his feet, never both, until the snow gently tucks him in from top to toe |
| [`hundeengel`](vorschau/winter/hundeengel_64x16_vorschau.gif) | Winter | seen from above, the dog makes a snow angel next to the child's, with a big fan drawn by his wagging tail |
| [`dackelpulli`](vorschau/winter/dackelpulli_64x16_vorschau.gif) | Winter | Grandma knits a sweater for the shivering dachshund, who is so long that she has to add stripe after stripe right to the tip of the tail |
| [`russspatzen`](vorschau/winter/russspatzen_64x16_vorschau.gif) | Winter | three sparrows warm themselves on the chimney, a cloud of soot turns them raven-black, and the raven happily joins them |
| [`robbenschneemann`](vorschau/winter/robbenschneemann_64x16_vorschau.gif) | Winter | the seal catches the penguin's snowballs on her nose, and with his hat on top the snowman on the nose is complete |
| [`fliege_fliegt`](vorschau/silvester/fliege_fliegt_64x16_vorschau.gif) | New Year's Eve | the penguin's colourful bow tie starts flapping its wings and flutters off until it sits proudly at the seal's neck |
| [`gaehnuhr`](vorschau/silvester/gaehnuhr_64x16_vorschau.gif) | New Year's Eve | just before midnight the big clock falls asleep, and the mouse pushes the hand back up until it wakes ringing in a shower of sparks |
| [`krakenfeuerwerk`](vorschau/silvester/krakenfeuerwerk_64x16_vorschau.gif) | New Year's Eve | an octopus rises from the ice hole with a sparkler in every arm and whirls them into a colourful wheel of fire |
| [`pusteblume`](vorschau/silvester/pusteblume_64x16_vorschau.gif) | New Year's Eve | the child blows on a giant dandelion clock, and the seeds rise into the night sky and burst as tiny colourful fireworks |
| [`pfauenrad`](vorschau/silvester/pfauenrad_64x16_vorschau.gif) | New Year's Eve | the peacock envies the fireworks and fans out his tail, so colourful that everyone turns round and cheers for him |
| [`chamaeleon`](vorschau/silvester/chamaeleon_64x16_vorschau.gif) | New Year's Eve | the chameleon takes on the colour of every rocket, gets confused by the big finale and suddenly wears rainbow stripes |
| [`discomond`](vorschau/silvester/discomond_64x16_vorschau.gif) | New Year's Eve | at midnight the moon turns into a glittering disco ball, coloured lights wander across the snow and two snowmen dance |
| [`konfettihaufen`](vorschau/silvester/konfettihaufen_64x16_vorschau.gif) | New Year's Eve | the elf sweeps up the confetti, twice the puppy jumps into the pile, and the third time he jumps in himself |
| [`aquariumbaum`](vorschau/advent/aquariumbaum_64x16_vorschau.gif) | Advent | the goldfish blows colourful bubbles onto his water plant as baubles, and the starfish climbs right to the top as the tree star |
| [`zuckerfrisur`](vorschau/advent/zuckerfrisur_64x16_vorschau.gif) | Advent | the elf pipes one icing hairdo after another onto the bald gingerbread man until the tower topples and he likes his bald head best |
| [`sternschluckauf`](vorschau/advent/sternschluckauf_64x16_vorschau.gif) | Advent | the star on the Christmas tree has hiccups, the mouse scares him with a loud boo, and now she has them herself |
| [`schaumbart`](vorschau/advent/schaumbart_64x16_vorschau.gif) | Advent | the reindeer brushes his teeth so thoroughly that the foam hangs down as a white beard just like Santa's |
| [`kloeppelmuetze`](vorschau/advent/kloeppelmuetze_64x16_vorschau.gif) | Advent | the loud bell knocks the puppy out of his basket until the elf pulls a woolly hat over the clapper and it only goes plop |
| [`baum_klopft`](vorschau/advent/baum_klopft_64x16_vorschau.gif) | Advent | the child dreams of a Christmas tree when there is a knock, and a little fir hops in and switches on her own lights |
| [`fluegelwaesche`](vorschau/weihnachten/fluegelwaesche_64x16_vorschau.gif) | Christmas | the little angel's wings shrank in the wash, now he buzzes like a bumblebee and is faster than the big one |
| [`kamelrutsche`](vorschau/weihnachten/kamelrutsche_64x16_vorschau.gif) | Christmas | the lamb slides over the humps of the resting camel, who stretches out extra long to make the slide even better |
| [`kranzufo`](vorschau/weihnachten/kranzufo_64x16_vorschau.gif) | Christmas | a little green alien takes the Advent wreath for a spaceship, greets it politely and flies off with four candles of his own |
| [`mondnase`](vorschau/winter/mondnase_64x16_vorschau.gif) | Winter | a boy throws a snowball into the sky, hits the moon right on the nose, and the laughing moon sends a whole cap of snow back |
| [`maulwurfbesuch`](vorschau/winter/maulwurfbesuch_64x16_vorschau.gif) | Winter | a hare is having tea in its burrow when a mole in a yellow helmet breaks through the wall, blushes and is given a cup too |
| [`schwindelhahn`](vorschau/winter/schwindelhahn_64x16_vorschau.gif) | Winter | the wind spins the golden weathercock until it is dizzy, so the cock crows so loudly that the wind flees |
| [`kuhatem`](vorschau/winter/kuhatem_64x16_vorschau.gif) | Winter | a sparrow sits on a post, blue with cold; the cow breathes warm air on it three times and it snuggles up between her horns |
| [`tausendfuessler`](vorschau/winter/tausendfuessler_64x16_vorschau.gif) | Winter | a millipede puts on one skate after another until the sun has set, then whizzes across the ice by moonlight |
| [`drachenofen`](vorschau/winter/drachenofen_64x16_vorschau.gif) | Winter | two frozen children come indoors, the little dragon lies down, they hang their mittens on its spikes and lean against its warm belly |
| [`zebrastreifen`](vorschau/winter/zebrastreifen_64x16_vorschau.gif) | Winter | no car lets the hedgehogs cross, so a zebra lies down across the road and they walk over the zebra crossing |
| [`kopfueberfest`](vorschau/silvester/kopfueberfest_64x16_vorschau.gif) | New Year's Eve | houses hang from the top and rockets fall down, then the whole picture turns and we see it is the bat that hangs upside down |
| [`leuchtkaefer`](vorschau/silvester/leuchtkaefer_64x16_vorschau.gif) | New Year's Eve | the rocket just goes pfft and topples over, so fireflies rise from the lantern and draw a flower, a heart and a star for the child |
| [`giraffenhals`](vorschau/silvester/giraffenhals_64x16_vorschau.gif) | New Year's Eve | fireworks burst behind the wall; the giraffe lowers its long neck, the little animals climb up to look over and then slide back down |
| [`erdkugel_feiert`](vorschau/silvester/erdkugel_feiert_64x16_vorschau.gif) | New Year's Eve | tiny fireworks burst all around the little globe, and the moon puts a party hat on it |
| [`bauchtrommel`](vorschau/silvester/bauchtrommel_64x16_vorschau.gif) | New Year's Eve | a chubby bear drums on its belly, every boom sends up a rocket, and with the last one a little star hops out of its mouth |
| [`laternentanz`](vorschau/silvester/laternentanz_64x16_vorschau.gif) | New Year's Eve | at midnight two street lamps bow and dance until the dog wakes up; they stand still again, but have swapped their hats |
| [`popcornfeuerwerk`](vorschau/silvester/popcornfeuerwerk_64x16_vorschau.gif) | New Year's Eve | the pot rumbles, the mouse puts a sieve on its head, and popcorn jumps out and bursts in the air like little fireworks |
| [`drachentanz`](vorschau/silvester/drachentanz_64x16_vorschau.gif) | New Year's Eve | a long colourful dragon dances through New Year's night until the wind tears off the cloth and five little mice wave shyly |
| [`uhrenhamster`](vorschau/silvester/uhrenhamster_64x16_vorschau.gif) | New Year's Eve | a hamster wheel drives the big clock, but the hamster dozes off just before midnight; a mouse holds out a carrot, it sprints and the clock strikes twelve |
| [`flammenherz`](vorschau/advent/flammenherz_64x16_vorschau.gif) | Advent | the big candle relights the little one that was blown out, and where their flames touch, a heart appears |
| [`kranzschwimmer`](vorschau/advent/kranzschwimmer_64x16_vorschau.gif) | Advent | the penguin takes the Advent wreath for a swim ring and floats along with four candles around his belly |
| [`baumfriseur`](vorschau/advent/baumfriseur_64x16_vorschau.gif) | Advent | the gnome trims the shaggy Christmas tree until only a tiny one with a giant bauble is left |
| [`kalendergesicht`](vorschau/advent/kalendergesicht_64x16_vorschau.gif) | Advent | behind every door there is just a puzzling piece, until the whole Santa winks out of the Advent calendar |
| [`marshmallowmann`](vorschau/advent/marshmallowmann_64x16_vorschau.gif) | Advent | a marshmallow snowman bathes in the cocoa and melts blissfully until only his smile floats in the foam |
| [`schneckenpost`](vorschau/advent/schneckenpost_64x16_vorschau.gif) | Advent | the snail delivers the Christmas parcel, but by the time she reaches the hare, the flowers are in bloom |
| [`heiligenschein`](vorschau/weihnachten/heiligenschein_64x16_vorschau.gif) | Christmas | the angel's halo rolls away and lands on the dog, who promptly sprouts wings |
| [`chef_vergessen`](vorschau/weihnachten/chef_vergessen_64x16_vorschau.gif) | Christmas | the sleigh passes the full moon without Santa and has to come back in reverse |
| [`eselsohren`](vorschau/weihnachten/eselsohren_64x16_vorschau.gif) | Christmas | the star dazzles the child in the manger, so the donkey uses his long ear as a curtain |
| [`stern_laedt`](vorschau/weihnachten/stern_laedt_64x16_vorschau.gif) | Christmas | the star runs out of light, plugs itself into the socket, recharges and hops back onto the tree |
| [`froschmond`](vorschau/winter/froschmond_64x16_vorschau.gif) | Winter | the frog snaps up snowflakes with its tongue, then the moon, everything goes pitch dark and only its belly glows |
| [`pinguinfrack`](vorschau/winter/pinguinfrack_64x16_vorschau.gif) | Winter | the penguin hangs up his tailcoat to go for a swim, and the seal slips into it and struts away |
| [`storchenstiefel`](vorschau/winter/storchenstiefel_64x16_vorschau.gif) | Winter | the stork's legs are freezing in the snow, the child brings him just one wellington, since he only ever stands on one leg |
| [`kaengurubeutel`](vorschau/winter/kaengurubeutel_64x16_vorschau.gif) | Winter | the child throws a snowball at the kangaroo's nose, and a whole volley comes back out of the pouch |
| [`strausskopf`](vorschau/winter/strausskopf_64x16_vorschau.gif) | Winter | the startled ostrich sticks its head into the snow and pops up again right behind the mouse |
| [`rosa_baer`](vorschau/winter/rosa_baer_64x16_vorschau.gif) | Winter | the polar bear bathes in his red hat, comes out pink all over and shakes himself until the penguin is pink as well |
| [`waeschetanz`](vorschau/winter/waeschetanz_64x16_vorschau.gif) | Winter | pyjamas and nightgown freeze stiff on the line, hop down and dance until the sun turns them soft again |
| [`eisblumenbiene`](vorschau/winter/eisblumenbiene_64x16_vorschau.gif) | Winter | the bee mistakes the frost flowers on the window for real ones and freezes until the child puts a red flower on the sill |
| [`baumrakete`](vorschau/silvester/baumrakete_64x16_vorschau.gif) | New Year's Eve | the old Christmas tree lifts off like a rocket and bursts into a giant tree of lights, and a new little tree sprouts where it stood |
| [`loewenmaehne`](vorschau/silvester/loewenmaehne_64x16_vorschau.gif) | New Year's Eve | the little lion has no mane yet, until the biggest rocket bursts right behind his head |
| [`kraftprobe`](vorschau/silvester/kraftprobe_64x16_vorschau.gif) | New Year's Eve | the hare and the bear fail at the high striker, but one jump by the tiny mouse rings the bell and sets off the fireworks |
| [`punktekaefer`](vorschau/silvester/punktekaefer_64x16_vorschau.gif) | New Year's Eve | at midnight the sparks land on the back of a ladybird without spots, and each one turns into a spot |
| [`feuerwerk_rueckwaerts`](vorschau/silvester/feuerwerk_rueckwaerts_64x16_vorschau.gif) | New Year's Eve | the mouse pushes the clock hand back, all the fireworks run in reverse and then go off again, only bigger |
| [`walfeuerwerk`](vorschau/silvester/walfeuerwerk_64x16_vorschau.gif) | New Year's Eve | the whale swallows a rocket, its belly glows in more and more colours, and fireworks spout from its blowhole |
| [`vulkanfest`](vorschau/silvester/vulkanfest_64x16_vorschau.gif) | New Year's Eve | the rockets wake the little volcano with its cap of snow, and it erupts in colourful stars |
| [`tortenmaus`](vorschau/silvester/tortenmaus_64x16_vorschau.gif) | New Year's Eve | one candle after another vanishes into the New Year's cake, then the lid pops off and three mice are partying inside |
| [`staubsaugerknall`](vorschau/silvester/staubsaugerknall_64x16_vorschau.gif) | New Year's Eve | the gnome vacuums up the confetti until the bag grows huge and bursts, and everything is more colourful than before |
| [`krokokerzen`](vorschau/advent/krokokerzen_64x16_vorschau.gif) | Advent | four toppling Advent candles finally stand firm between the spikes on a crocodile's back |
| [`lebkuchenschnecke`](vorschau/advent/lebkuchenschnecke_64x16_vorschau.gif) | Advent | a snail wears a gingerbread house, the mice nibble it away and give her a red bauble as a new home |
| [`kaktusbaum`](vorschau/advent/kaktusbaum_64x16_vorschau.gif) | Advent | every bauble bursts on the little cactus, so he pops out colourful blossoms all by himself |
| [`teig_geht`](vorschau/advent/teig_geht_64x16_vorschau.gif) | Advent | the yeast dough rises, climbs out of the bowl and walks off, with the elf chasing it with a rolling pin |
| [`fernrohrmaus`](vorschau/advent/fernrohrmaus_64x16_vorschau.gif) | Advent | a huge monster appears in the telescope, but it is only the little mouse sitting in front of the lens |
| [`bartspende`](vorschau/advent/bartspende_64x16_vorschau.gif) | Advent | Santa cuts off his beard to warm a freshly shorn sheep, and a new one pops out |
| [`kronentausch`](vorschau/weihnachten/kronentausch_64x16_vorschau.gif) | Christmas | the three kings bow so low that their crowns land on the donkey, the ox and the sheep |
| [`posaunenmaus`](vorschau/weihnachten/posaunenmaus_64x16_vorschau.gif) | Christmas | a sock, a cookie and a sleepy mouse tumble out of the little angel's silent trombone |
| [`schluesselloch`](vorschau/weihnachten/schluesselloch_64x16_vorschau.gif) | Christmas | through the keyhole you see the Christmas tree and a red hat, until a huge eye looks back |
| [`nilpferdhoehle`](vorschau/winter/nilpferdhoehle_64x16_vorschau.gif) | Winter | three penguins shelter from the snowstorm in a pink cave that turns out to be a yawning hippo's mouth |
| [`panzerkarussell`](vorschau/winter/panzerkarussell_64x16_vorschau.gif) | Winter | a tortoise spins on her back on the ice and her shell becomes a merry-go-round for the mice |
| [`schnarchwind`](vorschau/winter/schnarchwind_64x16_vorschau.gif) | Winter | a snoring bear pulls and blows the hare across the ice until he clips a clothes peg on the bear's nose |
| [`entenparade`](vorschau/winter/entenparade_64x16_vorschau.gif) | Winter | mother duck slips on the ice, and all five ducklings copy every mishap one after another |
| [`yetifoehn`](vorschau/winter/yetifoehn_64x16_vorschau.gif) | Winter | the wet yeti gets blow-dried and puffs up into a giant ball of fur that swallows the elf |
| [`schneepunkte`](vorschau/winter/schneepunkte_64x16_vorschau.gif) | Winter | black dots in the snow start to wander, and suddenly a big Dalmatian stands there |
| [`pantoffelrodeln`](vorschau/winter/pantoffelrodeln_64x16_vorschau.gif) | Winter | two mice sled away in the bear's slippers, and he races after them in his bathtub |
| [`sterntausch`](vorschau/silvester/sterntausch_64x16_vorschau.gif) | New Year's Eve | a tired star drops into the sea to sleep, and the starfish climbs up to shine in its place |
| [`flohfest`](vorschau/silvester/flohfest_64x16_vorschau.gif) | New Year's Eve | under the magnifying glass the mouse sees the fleas on the sleeping dog having their own fireworks |
| [`ballonhund`](vorschau/silvester/ballonhund_64x16_vorschau.gif) | New Year's Eve | a balloon dog plays with the puppy, loses his air in the excitement and gets blown up again |
| [`fernsehrakete`](vorschau/silvester/fernsehrakete_64x16_vorschau.gif) | New Year's Eve | a rocket flies out of the TV into the living room, and in the end the cat waves from the screen |
| [`schirmfeuerwerk`](vorschau/silvester/schirmfeuerwerk_64x16_vorschau.gif) | New Year's Eve | in the New Year's Eve rain, colourful umbrellas seen from above open up like fireworks |
| [`fensterfeuerwerk`](vorschau/silvester/fensterfeuerwerk_64x16_vorschau.gif) | New Year's Eve | the neighbours conjure rockets, blossoms and a heart onto the house front with their window lights |
| [`kaesefenster`](vorschau/silvester/kaesefenster_64x16_vorschau.gif) | New Year's Eve | the genie conjures a cheese so big that the mouse gnaws a window into it to see the fireworks |
| [`buntmilch`](vorschau/silvester/buntmilch_64x16_vorschau.gif) | New Year's Eve | the cow eats up the confetti and gives rainbow milk, which turns the white cat into a rainbow |
| [`schreckeier`](vorschau/silvester/schreckeier_64x16_vorschau.gif) | New Year's Eve | with every bang the startled hen lays a coloured egg, and in the end colourful chicks hatch |
| [`spinnenlametta`](vorschau/advent/spinnenlametta_64x16_vorschau.gif) | Advent | a big spider wraps the bare Christmas tree in silver threads until it glitters like tinsel |
| [`katzenkeks`](vorschau/advent/katzenkeks_64x16_vorschau.gif) | Advent | the cat falls asleep on the soft dough, and its imprint becomes a biscuit that looks exactly like it |
| [`wurmapfel`](vorschau/advent/wurmapfel_64x16_vorschau.gif) | Advent | a worm in a bobble hat turns the red apple on the Christmas tree into a house with window, door and chimney |
| [`schlangenstrumpf`](vorschau/advent/schlangenstrumpf_64x16_vorschau.gif) | Advent | gloves and boots do not fit the shivering snake, so the mouse knits her the longest striped sock in the world |
| [`flamingostange`](vorschau/advent/flamingostange_64x16_vorschau.gif) | Advent | the mouse licks away one candy cane after another, but the last one is the neck of a flamingo |
| [`zitteraal`](vorschau/advent/zitteraal_64x16_vorschau.gif) | Advent | the village lights go out, so the electric eel winds itself around the Christmas tree and glows in every colour |
| [`engelshaar`](vorschau/weihnachten/engelshaar_64x16_vorschau.gif) | Christmas | the little angel combs its long hair, and strand by strand it decorates the Christmas tree down on earth |
| [`sternschlepper`](vorschau/weihnachten/sternschlepper_64x16_vorschau.gif) | Christmas | the camel is on strike, so the three kings throw a rope around the star, and it tows them all to the stable |
| [`mondschlitten`](vorschau/weihnachten/mondschlitten_64x16_vorschau.gif) | Christmas | Santa's sleigh breaks in two, so the crescent moon picks him up like a boat and carries him on |
| [`pelikansack`](vorschau/weihnachten/pelikansack_64x16_vorschau.gif) | Christmas | Santa's sack rips, so the pelican carries all the presents to the Christmas tree in its huge beak |
| [`flockenrad`](vorschau/winter/flockenrad_64x16_vorschau.gif) | Winter | a giant snowflake lands upright in the snow and turns into a Ferris wheel for three mice |
| [`wanderiglu`](vorschau/winter/wanderiglu_64x16_vorschau.gif) | Winter | the penguins build their igloo on a hill that turns out to be a tortoise and walks off with them in the morning |
| [`nashornringe`](vorschau/winter/nashornringe_64x16_vorschau.gif) | Winter | the mice toss coloured rings onto the sleeping rhino's horn, and it flings exactly one back to each of them |
| [`keksschuhe`](vorschau/winter/keksschuhe_64x16_vorschau.gif) | Winter | the mouse walks across deep snow on two big biscuits until it gets hungry and eats its shoes |
| [`froschkuss`](vorschau/winter/froschkuss_64x16_vorschau.gif) | Winter | the princess kisses the frozen frog free, he kisses her back, and suddenly she is a frog with a crown |
| [`vogelkoffer`](vorschau/winter/vogelkoffer_64x16_vorschau.gif) | Winter | the suitcase is far too heavy for the little bird, because the mouse with the sunglasses is hiding inside |
| [`fledermausglocke`](vorschau/silvester/fledermausglocke_64x16_vorschau.gif) | New Year's Eve | the bat sleeps inside the big bell and becomes its clapper at midnight, after that it wears ear muffs |
| [`kugelfisch`](vorschau/silvester/kugelfisch_64x16_vorschau.gif) | New Year's Eve | at the first bang the tiny pufferfish swells into a spiky ball, and the big shark flees in horror |
| [`feuerwehrfontaene`](vorschau/silvester/feuerwehrfontaene_64x16_vorschau.gif) | New Year's Eve | the little fire engine puts out the fireworks by mistake and makes up for it with a rainbow fountain |
| [`himmelswischer`](vorschau/silvester/himmelswischer_64x16_vorschau.gif) | New Year's Eve | after the fireworks the gnome wipes the smoky sky clean with a squeegee until moon and stars shine again |
| [`klapperschlange`](vorschau/silvester/klapperschlange_64x16_vorschau.gif) | New Year's Eve | all the mice hide from the rattlesnake, but she only wants to shake the best beat of New Year's Eve |
| [`funkenigel`](vorschau/silvester/funkenigel_64x16_vorschau.gif) | New Year's Eve | a spark settles on every spine of the hedgehog until it glitters like one giant sparkler |
| [`karussellpferd`](vorschau/silvester/karussellpferd_64x16_vorschau.gif) | New Year's Eve | at midnight the white carousel horse jumps off its pole and gallops right through the fireworks |
| [`stelzenmaus`](vorschau/silvester/stelzenmaus_64x16_vorschau.gif) | New Year's Eve | behind the big bears the mouse cannot see the fireworks, so it fetches stilts and lands in the best seat of all |
| [`zahnwehnuss`](vorschau/advent/zahnwehnuss_64x16_vorschau.gif) | Advent | the nutcracker has a toothache until the mouse pulls a giant nut out of his mouth |
| [`wanderkugel`](vorschau/advent/wanderkugel_64x16_vorschau.gif) | Advent | the prettiest bauble keeps creeping up the tree, because it is a snail |
| [`raupenakkordeon`](vorschau/advent/raupenakkordeon_64x16_vorschau.gif) | Advent | two mice tug at a fat caterpillar, and it sounds just like an accordion |
| [`zuckerzaehne`](vorschau/advent/zuckerzaehne_64x16_vorschau.gif) | Advent | the little walrus has no tusks, gets two candy canes instead and licks them away |
| [`elefantenversteck`](vorschau/advent/elefantenversteck_64x16_vorschau.gif) | Advent | the big elephant hides behind the tiny Christmas tree, and the mouse cannot find him |
| [`krebsgirlande`](vorschau/advent/krebsgirlande_64x16_vorschau.gif) | Advent | the crab snips a piece of paper and unfolds it into a garland of dancing crabs |
| [`matroschka`](vorschau/advent/matroschka_64x16_vorschau.gif) | Advent | inside the doll is a smaller one and a smaller one still, and out of the tiniest jumps a huge bear |
| [`dampferschornstein`](vorschau/weihnachten/dampferschornstein_64x16_vorschau.gif) | Christmas | in the fog Santa climbs into the wrong chimney, it belongs to a steamship at sea |
| [`glockenkleid`](vorschau/weihnachten/glockenkleid_64x16_vorschau.gif) | Christmas | the mouse has no dress for the dance, so she slips into a little golden bell |
| [`heuperuecke`](vorschau/weihnachten/heuperuecke_64x16_vorschau.gif) | Christmas | the baby in the manger cries until the donkey sneezes and the hay lands on the ox as a hairdo |
| [`giraffeniglu`](vorschau/winter/giraffeniglu_64x16_vorschau.gif) | Winter | the freezing giraffe crawls into the penguins' igloo, and her neck pops out through the roof |
| [`gemalte_tuer`](vorschau/winter/gemalte_tuer_64x16_vorschau.gif) | Winter | the hare paints a door on the wall of snow and slips through, the fox bumps his nose |
| [`flockenschirme`](vorschau/winter/flockenschirme_64x16_vorschau.gif) | Winter | three mice float down on snowflake parachutes, the fat bear plops deep into the snow |
| [`netztrampolin`](vorschau/winter/netztrampolin_64x16_vorschau.gif) | Winter | the mice use the spider's web as a trampoline, and the bear flies all the way up to the moon |
| [`zugvoegel`](vorschau/winter/zugvoegel_64x16_vorschau.gif) | Winter | three freezing birds simply take the train south and get off at the beach |
| [`wolfspelz`](vorschau/winter/wolfspelz_64x16_vorschau.gif) | Winter | the wolf sneaks into the flock in sheep's clothing, but they are all wolves underneath |
| [`kuhflecken`](vorschau/winter/kuhflecken_64x16_vorschau.gif) | Winter | the cow sneezes her spots onto the snowman and gets nothing but hearts back |
| [`ampelmaennchen`](vorschau/silvester/ampelmaennchen_64x16_vorschau.gif) | New Year's Eve | at midnight the red and the green traffic light men light up together, climb out and dance |
| [`kokonmitternacht`](vorschau/silvester/kokonmitternacht_64x16_vorschau.gif) | New Year's Eve | the caterpillar wraps itself up, and at midnight a butterfly as colourful as the fireworks hatches |
| [`sternbildbaer`](vorschau/silvester/sternbildbaer_64x16_vorschau.gif) | New Year's Eve | the great star bear climbs down from the sky and dances through the snow with the little bear |
| [`froschklee`](vorschau/silvester/froschklee_64x16_vorschau.gif) | New Year's Eve | the giant four-leaf clover is really four frogs who celebrate with the lucky pig |
| [`hasenzauber`](vorschau/silvester/hasenzauber_64x16_vorschau.gif) | New Year's Eve | the hare makes the magician vanish and pulls him out of the top hat by his beard |
| [`turmgorilla`](vorschau/silvester/turmgorilla_64x16_vorschau.gif) | New Year's Eve | the giant gorilla climbs the tower just to see the fireworks, and it rains bananas |
| [`schattenfest`](vorschau/silvester/schattenfest_64x16_vorschau.gif) | New Year's Eve | cat, dog and mouse are asleep while their shadows throw a party on the wall |
| [`kuhsprung`](vorschau/silvester/kuhsprung_64x16_vorschau.gif) | New Year's Eve | the cow fails twice, so the moon sinks a little lower, and she leaps right over it |
| [`sehrohr`](vorschau/silvester/sehrohr_64x16_vorschau.gif) | New Year's Eve | the mouse's periscope teases the penguin and then lifts him to the best seat for the fireworks |
| [`golfmaus`](vorschau/advent/golfmaus_64x16_vorschau.gif) | Advent | the mouse putts three baubles into the hole with a candy cane, and the mole lifts out a fully decorated little tree |
| [`packmaschine`](vorschau/advent/packmaschine_64x16_vorschau.gif) | Advent | the cat falls asleep on the conveyor of the wrapping machine and comes out as a parcel with ears and a wagging tail |
| [`lebkuchenlang`](vorschau/advent/lebkuchenlang_64x16_vorschau.gif) | Advent | the mouse rolls the little gingerbread man so long that he reaches the star and then bends over into a slide |
| [`laternenfisch`](vorschau/advent/laternenfisch_64x16_vorschau.gif) | Advent | the fearsome anglerfish hangs his light on the coral, which lights up like a Christmas tree |
| [`goldigel`](vorschau/advent/goldigel_64x16_vorschau.gif) | Advent | the hedgehog rolls through gold glitter and lands on the treetop as a prickly star |
| [`kranstern`](vorschau/advent/kranstern_64x16_vorschau.gif) | Advent | the little crane's arm is too short, so the Christmas tree bows down to receive its star |
| [`drei_hoecker`](vorschau/weihnachten/drei_hoecker_64x16_vorschau.gif) | Christmas | there is no room for the third king on the camel until it grows a third hump with a pop |
| [`deckenbeine`](vorschau/weihnachten/deckenbeine_64x16_vorschau.gif) | Christmas | four reindeer legs break through the ceiling, the child puts colourful socks on them, and four presents drop down in return |
| [`sternstoeckchen`](vorschau/weihnachten/sternstoeckchen_64x16_vorschau.gif) | Christmas | instead of the stick the dog brings the shepherd a glowing star, which finds its place above the stable |
| [`elefantenpaket`](vorschau/weihnachten/elefantenpaket_64x16_vorschau.gif) | Christmas | the parcel with ears and a trunk really holds an elephant, but he is only the messenger with a tiny present |
| [`mammutpony`](vorschau/winter/mammutpony_64x16_vorschau.gif) | Winter | the mammoth keeps bumping into things until the mouse ties the hair out of its eyes with a red bow |
| [`schalnudel`](vorschau/winter/schalnudel_64x16_vorschau.gif) | Winter | the goat slurps up the snowman's scarf like a noodle until the two touch noses |
| [`gefrorene_noten`](vorschau/winter/gefrorene_noten_64x16_vorschau.gif) | Winter | the bird's notes freeze into blocks of ice in mid-air until the sun comes out and they all sound at once |
| [`eiswagen`](vorschau/winter/eiswagen_64x16_vorschau.gif) | Winter | the melting snowman climbs into the ice cream van and rides happily through the flowers |
| [`ameisenbett`](vorschau/winter/ameisenbett_64x16_vorschau.gif) | Winter | tiny ants carry the snoring bear out of the snow into his warm cave and tuck him in |
| [`kugelschnecke`](vorschau/winter/kugelschnecke_64x16_vorschau.gif) | Winter | the snail rolls over the sleeping hare as a snowball and wins the race |
| [`hausmuetze`](vorschau/winter/hausmuetze_64x16_vorschau.gif) | Winter | the little house shivers in the snowstorm until a child and a dog give it a giant bobble hat |
| [`tintennacht`](vorschau/silvester/tintennacht_64x16_vorschau.gif) | New Year's Eve | the sun will not set, so the octopus squirts the sky dark with ink and the fireworks can start |
| [`glueckmagnet`](vorschau/silvester/glueckmagnet_64x16_vorschau.gif) | New Year's Eve | the mouse's magnet attracts a coin, a clover and a horseshoe, and finally the lucky pig itself comes flying |
| [`pilzpunkte`](vorschau/silvester/pilzpunkte_64x16_vorschau.gif) | New Year's Eve | the white dots of the toadstool take off as rockets and come back as colourful dots |
| [`schatzkiste`](vorschau/silvester/schatzkiste_64x16_vorschau.gif) | New Year's Eve | the pirate mouse digs up a chest that holds a whole firework display and a piece of cheese |
| [`flaschenschiff`](vorschau/silvester/flaschenschiff_64x16_vorschau.gif) | New Year's Eve | at midnight the cork pops out and the ship sails out of its bottle right into the fireworks |
| [`quallenfeuerwerk`](vorschau/silvester/quallenfeuerwerk_64x16_vorschau.gif) | New Year's Eve | for the sad little seahorse the jellyfish rise from the seabed and glow like rockets |
| [`eulenuhr`](vorschau/silvester/eulenuhr_64x16_vorschau.gif) | New Year's Eve | clock hands turn in the big owl's eyes, and at midnight fireworks sparkle inside them |
| [`wunschbrunnen`](vorschau/silvester/wunschbrunnen_64x16_vorschau.gif) | New Year's Eve | after the mouse's third coin the wishing well sprays a golden fountain into the sky |
| [`knabberherz`](vorschau/advent/knabberherz_64x16_vorschau.gif) | Advent | the mouse nibbles three round gingerbreads into a crescent moon, a star and a heart, and gives the heart to the other mouse |
| [`muetzenzwiebel`](vorschau/advent/muetzenzwiebel_64x16_vorschau.gif) | Advent | under Santa's hat sits a smaller one and under that another, until at last a little mouse tips its own hat |
| [`zimtschnecken`](vorschau/advent/zimtschnecken_64x16_vorschau.gif) | Advent | four cinnamon rolls on the baking tray put out feelers and crawl away, with the mouse riding on the last one |
| [`sockentheater`](vorschau/advent/sockentheater_64x16_vorschau.gif) | Advent | a red and a green sock quarrel behind the chest and make up with a kiss, then the two mice inside them take a bow |
| [`pfotenpapier`](vorschau/advent/pfotenpapier_64x16_vorschau.gif) | Advent | cat and mouse walk across the white wrapping paper with painted paws, and the present turns out the prettiest of all |
| [`paketbaum`](vorschau/advent/paketbaum_64x16_vorschau.gif) | Advent | the mouse waters a planted parcel, a tree full of presents grows, and one drops down for each animal |
| [`igelbuerste`](vorschau/advent/igelbuerste_64x16_vorschau.gif) | Advent | sleepy Santa brushes his beard until the brush starts to giggle, because it is the hedgehog |
| [`schirmbaum`](vorschau/advent/schirmbaum_64x16_vorschau.gif) | Advent | the gnome stacks three green umbrellas on a pole, and there is the glowing Christmas tree |
| [`atemwiege`](vorschau/weihnachten/atemwiege_64x16_vorschau.gif) | Christmas | ox and donkey take turns blowing at the manger, it rocks like a cradle, and the child falls asleep |
| [`glaskugelmaus`](vorschau/weihnachten/glaskugelmaus_64x16_vorschau.gif) | Christmas | the mouse rolls through the room and right over the cat inside a glass bauble, until she hangs waving on the tree |
| [`ohrenpropeller`](vorschau/winter/ohrenpropeller_64x16_vorschau.gif) | Winter | the hare spins his long ears like a propeller and takes off right in front of the fox |
| [`erdmaennchen`](vorschau/winter/erdmaennchen_64x16_vorschau.gif) | Winter | five meerkats look left and right in step, only the smallest looks the wrong way and is the only one to see the snowball coming |
| [`spatzenhotel`](vorschau/winter/spatzenhotel_64x16_vorschau.gif) | Winter | more and more birds slip into the tiny birdhouse, and when the fat owl squeezes in too, they all shoot out of the top |
| [`farbrolle`](vorschau/winter/farbrolle_64x16_vorschau.gif) | Winter | the gnome paints autumn white with a roller, and the hare too, so the hare paints him into a snowman |
| [`dackelbruecke`](vorschau/winter/dackelbruecke_64x16_vorschau.gif) | Winter | the ice floes drift apart, and the dachshund grows longer and longer until the mouse can walk across him |
| [`spiegelfleck`](vorschau/winter/spiegelfleck_64x16_vorschau.gif) | Winter | the cat chases a spot of light until the snowman's head lands on his ears, and on the fence the mouse with the mirror giggles |
| [`yetifoto`](vorschau/winter/yetifoto_64x16_vorschau.gif) | Winter | the child looks for the yeti in vain and takes a selfie, but in the picture the yeti gives him bunny ears |
| [`uhrstriche`](vorschau/silvester/uhrstriche_64x16_vorschau.gif) | New Year's Eve | the glowing bars of the digital clock form a house, a fish and a rocket, and after the bang they drift down as four zeros |
| [`ringelkorken`](vorschau/silvester/ringelkorken_64x16_vorschau.gif) | New Year's Eve | the lucky pig pulls the cork out of the big bottle with its curly tail, and colours spray over everyone |
| [`zweiter_mond`](vorschau/silvester/zweiter_mond_64x16_vorschau.gif) | New Year's Eve | the yellow balloon hangs in the sky like a second moon, the real one squints at it, until a rocket bursts it into stars |
| [`konfettischneemann`](vorschau/silvester/konfettischneemann_64x16_vorschau.gif) | New Year's Eve | on New Year's morning the children roll a snowman out of confetti snow, he sneezes, and now they are the colourful ones |
| [`froschfontaene`](vorschau/silvester/froschfontaene_64x16_vorschau.gif) | New Year's Eve | the fountain is frozen, so five frogs spout colourful arcs of water and finally a rainbow into the night |
| [`teppichflug`](vorschau/silvester/teppichflug_64x16_vorschau.gif) | New Year's Eve | the beaten carpet has to sneeze, breaks loose and flies through the fireworks with the mouse |
| [`gluecksrad`](vorschau/silvester/gluecksrad_64x16_vorschau.gif) | New Year's Eve | three times the wheel of fortune stops on black, at midnight it sprays off all its colours and is pure gold |
| [`nilpferdwalzer`](vorschau/silvester/nilpferdwalzer_64x16_vorschau.gif) | New Year's Eve | the hippo in a pink tutu dances light as a feather, but after the final leap all the mice bounce and the stars tumble down |
| [`knallfrisur`](vorschau/silvester/knallfrisur_64x16_vorschau.gif) | New Year's Eve | with every bang the sheep wears a new colourful hairdo, and the last one lands on the mouse |
| [`zuckerlimbo`](vorschau/advent/zuckerlimbo_64x16_vorschau.gif) | Advent | The hare and the cat limbo under a candy cane until it hangs too low, so the mouse nibbles a gap and strolls right through |
| [`wolkenmilch`](vorschau/advent/wolkenmilch_64x16_vorschau.gif) | Advent | A little angel squeezes a cloud into Santa's dark cocoa, and the last wisp becomes the whipped cream |
| [`lochsocke`](vorschau/advent/lochsocke_64x16_vorschau.gif) | Advent | The big stocking never fills up, because there is a hole in the toe and the mouse loads every present onto her cart |
| [`ofenkino`](vorschau/advent/ofenkino_64x16_vorschau.gif) | Advent | Cat, mouse and hare watch the oven like a cinema until the dancing gingerbread man steps out and takes a bow |
| [`zuckerbart`](vorschau/advent/zuckerbart_64x16_vorschau.gif) | Advent | An elf spins Santa a new beard of pink candy floss, but the reindeer licks it down to a tiny moustache |
| [`keksturm`](vorschau/advent/keksturm_64x16_vorschau.gif) | Advent | The mouse can't reach the star from her cookie tower, eats every cookie and then, round as a ball, bounces up to it |
| [`bandachterbahn`](vorschau/advent/bandachterbahn_64x16_vorschau.gif) | Advent | A red gift ribbon loops through the parlour, and two mice ride it like a roller coaster in a nutshell |
| [`rollkeks`](vorschau/advent/rollkeks_64x16_vorschau.gif) | Advent | Mouse, hare and cat chase a rolling cookie until it turns around, grins and starts chasing them |
| [`sternbesen`](vorschau/weihnachten/sternbesen_64x16_vorschau.gif) | Christmas | The great star sweeps the snowed-in stable clear with its golden tail, and the sheep finds the manger |
| [`strohkitzel`](vorschau/weihnachten/strohkitzel_64x16_vorschau.gif) | Christmas | The gifts of the three kings can't console the crying child, but a mouse makes it laugh with a single straw |
| [`schneeballei`](vorschau/winter/schneeballei_64x16_vorschau.gif) | Winter | The penguin patiently sits on a snowball, and out hatches a tiny snowman |
| [`eisspiegel`](vorschau/winter/eisspiegel_64x16_vorschau.gif) | Winter | The dancing penguin's reflection keeps dancing on its own, because a second penguin is swimming upside down below the ice |
| [`ruessellift`](vorschau/winter/ruessellift_64x16_vorschau.gif) | Winter | The elephant keeps lifting the mouse onto the sledding hill with his trunk until he slides down himself |
| [`maulwurfbahn`](vorschau/winter/maulwurfbahn_64x16_vorschau.gif) | Winter | The mole picks up hare and mouse from the snowstorm and takes them to the sunshine on his underground train |
| [`fuchsfeuer`](vorschau/winter/fuchsfeuer_64x16_vorschau.gif) | Winter | The running fox's tail conjures green northern lights, and the fox cub adds a pink heart |
| [`walfaehre`](vorschau/winter/walfaehre_64x16_vorschau.gif) | Winter | Three penguins cross the sea in the whale's mouth, two get off politely, the third comes out with the spout |
| [`mondseil`](vorschau/silvester/mondseil_64x16_vorschau.gif) | New Year's Eve | The chubby moon skips over a streamer swung by two stars, gets tangled and lands laughing on a roof |
| [`himmelspuzzle`](vorschau/silvester/himmelspuzzle_64x16_vorschau.gif) | New Year's Eve | The night sky is a puzzle, the last piece lies under the sleeping dog, and with it the fireworks come alive |
| [`schneckentroete`](vorschau/silvester/schneckentroete_64x16_vorschau.gif) | New Year's Eve | The snail has no party blower, so at midnight her shell unrolls into a giant one |
| [`raketenmama`](vorschau/silvester/raketenmama_64x16_vorschau.gif) | New Year's Eve | The smallest rocket only fizzles, so its mother takes it along, and together they become the biggest flower with a heart |
| [`kaeseuhr`](vorschau/silvester/kaeseuhr_64x16_vorschau.gif) | New Year's Eve | With every chime the mouse eats a slice of the cheese clock until she sits round in the frame and is the clock herself |
| [`farbwippe`](vorschau/silvester/farbwippe_64x16_vorschau.gif) | New Year's Eve | The bear jumps on the seesaw, paint splashes onto the sky as fireworks, and finally the mouse flies after it and returns multicoloured |
| [`dinotanz`](vorschau/silvester/dinotanz_64x16_vorschau.gif) | New Year's Eve | At midnight the dinosaur skeleton dances in the museum, and when the mouse checks, only the party hat gives it away |
| [`waschtrommel`](vorschau/silvester/waschtrommel_64x16_vorschau.gif) | New Year's Eve | The colourful socks spin faster until fireworks burst behind the washing machine window and the cat wears socks on his ears |
| [`zuckerzebra`](vorschau/advent/zuckerzebra_64x16_vorschau.gif) | Advent | a zebra licks the big candy cane and with every lick a red stripe moves onto its coat, until the mouse licks the zebra |
| [`geweihgirlande`](vorschau/advent/geweihgirlande_64x16_vorschau.gif) | Advent | a reindeer with two tiny stubs gets a bauble on each and is so happy that its antlers grow across the whole picture, full of baubles |
| [`mondbaum`](vorschau/advent/mondbaum_64x16_vorschau.gif) | Advent | an astronaut puts up a Christmas tree on the moon and the rising Earth settles on its tip |
| [`sternbergwerk`](vorschau/advent/sternbergwerk_64x16_vorschau.gif) | Advent | an elf mines golden stars into his cart; outside it tips over and the stars fly up into the empty sky |
| [`wandrentier`](vorschau/advent/wandrentier_64x16_vorschau.gif) | Advent | the reindeer head on the wall steals cookies, and outside stands the whole reindeer that simply stuck its head through |
| [`kehrseite`](vorschau/weihnachten/kehrseite_64x16_vorschau.gif) | Christmas | a proud Christmas tree turns around and its back is bare, so the mouse decorates that side too |
| [`katzenkopie`](vorschau/weihnachten/katzenkopie_64x16_vorschau.gif) | Christmas | an elf photocopies his only present, then the cat jumps on the glass and one cat after another walks out |
| [`schleifenwichtel`](vorschau/weihnachten/schleifenwichtel_64x16_vorschau.gif) | Christmas | the last box grows arms and legs, wraps the elf in red paper and puts him under the tree with a bow |
| [`kranzkarussell`](vorschau/weihnachten/kranzkarussell_64x16_vorschau.gif) | Christmas | three mice hang from the Advent wreath, the cat gives it a push and they fly round like on a chairoplane until the cat is dizzy |
| [`schattenbaum`](vorschau/weihnachten/schattenbaum_64x16_vorschau.gif) | Christmas | a mouse with a tiny twig fetches her lantern and its shadow grows into a huge Christmas tree full of fireflies |
| [`eiswuerfelbaer`](vorschau/winter/eiswuerfelbaer_64x16_vorschau.gif) | Winter | a polar bear drifts on his ice floe while the sea keeps sinking, because it is a glass of lemonade and a child is drinking |
| [`sommerpumpe`](vorschau/winter/sommerpumpe_64x16_vorschau.gif) | Winter | a mouse pumps the thermometer up to summer, the snowman melts, so she lets the air out again and gets his scarf |
| [`muetzenangel`](vorschau/winter/muetzenangel_64x16_vorschau.gif) | Winter | a penguin fishes with woolly hats instead of bait and warms the fish and finally even the whale |
| [`schneestorch`](vorschau/winter/schneestorch_64x16_vorschau.gif) | Winter | the stork brings a bundle to the snowman and his wife, and out peeks a tiny snowman |
| [`mondjojo`](vorschau/winter/mondjojo_64x16_vorschau.gif) | Winter | a yeti plays yo-yo with the moon until it is quite dizzy and jumps back into the sky laughing |
| [`schneesumo`](vorschau/winter/schneesumo_64x16_vorschau.gif) | Winter | two fat snowmen wrestle sumo and out of the snow cloud comes a single one with two heads |
| [`nordpolstange`](vorschau/winter/nordpolstange_64x16_vorschau.gif) | Winter | the pole at the North Pole is a candy cane; the polar bear licks it up, puts the golden ball on his head and becomes the pole himself |
| [`papageienlicht`](vorschau/silvester/papageienlicht_64x16_vorschau.gif) | New Year's Eve | a parrot spreads its wings in front of the lighthouse lamp and a rainbow sweeps over the sea instead of the white beam |
| [`wetterfrosch`](vorschau/silvester/wetterfrosch_64x16_vorschau.gif) | New Year's Eve | a frog climbs the ladder in its jar, the weather outside changes with every rung, and at the very top the fireworks go off |
| [`huetchenspiel`](vorschau/silvester/huetchenspiel_64x16_vorschau.gif) | New Year's Eve | the cat looks for the mouse under three party hats while she is already sitting under the one on his head |
| [`kleinwagen`](vorschau/silvester/kleinwagen_64x16_vorschau.gif) | New Year's Eve | a mouse, a hare, a bear and finally an elephant climb out of a tiny car, and the elephant carries it on his trunk |
| [`hulasaturn`](vorschau/silvester/hulasaturn_64x16_vorschau.gif) | New Year's Eve | Saturn swings his ring like a hula hoop and gives the little moon one that fits |
| [`schneckenplatte`](vorschau/silvester/schneckenplatte_64x16_vorschau.gif) | New Year's Eve | the record breaks, so the snail lies down on the turntable with her round shell and everyone dances on |
| [`brummkreisel`](vorschau/silvester/brummkreisel_64x16_vorschau.gif) | New Year's Eve | a mouse pumps up the colourful spinning top, the cat gets dizzy and at midnight the top takes off with her |
| [`besenblume`](vorschau/silvester/besenblume_64x16_vorschau.gif) | New Year's Eve | a chimney sweep pulls his brush out of three chimneys as a firework flower, and out of the fourth comes a sleepy owl |
| [`aufklappbuch`](vorschau/silvester/aufklappbuch_64x16_vorschau.gif) | New Year's Eve | a mouse leafs through a pop-up book: first a house, then a ship, then a rocket that flies right out of the book |
| [`briefvoegel`](vorschau/advent/briefvoegel_64x16_vorschau.gif) | Advent | the crammed letterbox sets its wish lists free: they grow wings and settle on Santa's cap and arms like birds |
| [`kugelschlange`](vorschau/advent/kugelschlange_64x16_vorschau.gif) | Advent | a long yellow snake swallows four baubles, winds around the bare tree and glows like a string of lights |
| [`greifautomat`](vorschau/advent/greifautomat_64x16_vorschau.gif) | Advent | the claw machine drops the teddy twice; the third time he holds on himself and gets to the child |
| [`langer_baum`](vorschau/advent/langer_baum_64x16_vorschau.gif) | Advent | a little engine hauls a tree that never seems to end; once upright it reaches the moon, which hangs itself on as a bauble |
| [`faltvogel`](vorschau/advent/faltvogel_64x16_vorschau.gif) | Advent | a mouse folds gold paper into a hat, a boat and a bird, which flies off and perches as the tree topper |
| [`lamabaum`](vorschau/weihnachten/lamabaum_64x16_vorschau.gif) | Christmas | a llama spits the baubles right onto the tree, and the star lands on the elf's cap |
| [`wuermchenstern`](vorschau/weihnachten/wuermchenstern_64x16_vorschau.gif) | Christmas | a cloud hides the star, so fireflies form a new one and lead the three kings to the stable |
| [`kreiderentier`](vorschau/weihnachten/kreiderentier_64x16_vorschau.gif) | Christmas | a child draws a reindeer on the blackboard but forgets a leg; it topples, gets its fourth and leaps out of the board |
| [`kugelbahn`](vorschau/weihnachten/kugelbahn_64x16_vorschau.gif) | Christmas | a golden ball rolls down the garland, switches on the lights and flies off the ramp to the top of the tree |
| [`dosentelefon`](vorschau/weihnachten/dosentelefon_64x16_vorschau.gif) | Christmas | a child speaks a wish into a tin-can phone, and a parcel from Santa slides back along the same string |
| [`spechttopf`](vorschau/winter/spechttopf_64x16_vorschau.gif) | Winter | a woodpecker knocks snow onto the hare three times, so the hare puts on a pot, and the woodpecker drums on it |
| [`postkartenstrand`](vorschau/winter/postkartenstrand_64x16_vorschau.gif) | Winter | a penguin hops into a postcard with palm and sun, turns red and escapes steaming back into the snow |
| [`koalabaum`](vorschau/winter/koalabaum_64x16_vorschau.gif) | Winter | a koala looks for something to hug; fir, lamp post and snowman won't do, then a child picks him up |
| [`drachentausch`](vorschau/winter/drachentausch_64x16_vorschau.gif) | Winter | a child flies a kite, a gust turns everything around, and now the kite holds the string while the child flies |
| [`schneewaffel`](vorschau/winter/schneewaffel_64x16_vorschau.gif) | Winter | a child catches snow in an ice-cream cone, the northern lights colour the scoops, and the dog gets the first lick |
| [`maulwurfjagd`](vorschau/winter/maulwurfjagd_64x16_vorschau.gif) | Winter | the mole always pops out of the wrong snow heap, until it carries the dizzy dog on its head |
| [`drahtnoten`](vorschau/winter/drahtnoten_64x16_vorschau.gif) | Winter | birds sit on five wires like notes, and a mouse plays them on the flute until the fat owl lands |
| [`hahnensonne`](vorschau/silvester/hahnensonne_64x16_vorschau.gif) | New Year's Eve | the rooster crows too early and wakes the sun in the middle of the night, then sheepishly pushes it back down |
| [`kartenpaar`](vorschau/silvester/kartenpaar_64x16_vorschau.gif) | New Year's Eve | the king and queen of hearts jump out of their cards and dance, then both end up in the same card |
| [`mondpumpe`](vorschau/silvester/mondpumpe_64x16_vorschau.gif) | New Year's Eve | a mouse pumps the crescent up to a full moon; one stroke too many and it whizzes across the sky |
| [`roter_knopf`](vorschau/silvester/roter_knopf_64x16_vorschau.gif) | New Year's Eve | every press of the red button changes the world: green moon, pink snow, darkness and finally all the fireworks at once |
| [`siebsterne`](vorschau/silvester/siebsterne_64x16_vorschau.gif) | New Year's Eve | in a cellar without windows the big mouse puts a colander over the lamp, and coloured stars wander across the wall |
| [`haeusertanz`](vorschau/silvester/haeusertanz_64x16_vorschau.gif) | New Year's Eve | the houses dance at midnight, and in the morning the smallest one is standing on its roof |
| [`luftschlangenmumie`](vorschau/silvester/luftschlangenmumie_64x16_vorschau.gif) | New Year's Eve | a mummy made of streamers scares the mice; the smallest pulls one end and out comes the dizzy dog |
| [`zerrspiegel`](vorschau/silvester/zerrspiegel_64x16_vorschau.gif) | New Year's Eve | in the funhouse mirrors the cat turns thin, then fat, and runs from the mouse's giant reflection |
| [`nasenampel`](vorschau/advent/nasenampel_64x16_vorschau.gif) | Advent | a car, a bus and a snow plough wait at a red light in the dark until the moon reveals it is a reindeer's nose |
| [`sockenreihe`](vorschau/advent/sockenreihe_64x16_vorschau.gif) | Advent | Santa fills stocking after stocking, the row never ends, and at the end waves the millipede who owns them all |
| [`papageienbaum`](vorschau/advent/papageienbaum_64x16_vorschau.gif) | Advent | a flock of green parrots lands on the bare tree and turns it into a Christmas tree with a golden bird as its star |
| [`tunnelbaum`](vorschau/advent/tunnelbaum_64x16_vorschau.gif) | Advent | a train and the cat come out of the tree tunnel decorated, then the whole tree walks off on a bear's legs |
| [`geweihantenne`](vorschau/advent/geweihantenne_64x16_vorschau.gif) | Advent | the TV only flickers until the reindeer holds its antlers next to it, and for a plate of cookies it stays |
| [`schmalhans`](vorschau/weihnachten/schmalhans_64x16_vorschau.gif) | Christmas | the narrow chimney squeezes Santa as thin as a beanpole, and each cookie from the mouse makes him rounder again |
| [`bartharfe`](vorschau/weihnachten/bartharfe_64x16_vorschau.gif) | Christmas | the mouse plays Santa's frozen beard like a harp until he has to laugh |
| [`engelsfeder`](vorschau/weihnachten/engelsfeder_64x16_vorschau.gif) | Christmas | whatever the lonely mouse draws with the golden angel feather becomes real, and last of all she draws a second mouse |
| [`falscher_stern`](vorschau/weihnachten/falscher_stern_64x16_vorschau.gif) | Christmas | the three kings follow a light that is only the mouse's lantern on her way to the outhouse, then the real star rises behind them |
| [`bauchtrampolin`](vorschau/weihnachten/bauchtrampolin_64x16_vorschau.gif) | Christmas | the mouse bounces higher and higher on sleeping Santa's belly until she can put the star on the tree |
| [`rundumball`](vorschau/winter/rundumball_64x16_vorschau.gif) | Winter | the snowball leaves on the right and hits the child from the left, and in the end the dog catches it |
| [`saegefisch`](vorschau/winter/saegefisch_64x16_vorschau.gif) | Winter | the sawfish saws around the sleeping penguin, but it is the rest of the ice that sinks, polar bear and all |
| [`wolkenschnitt`](vorschau/winter/wolkenschnitt_64x16_vorschau.gif) | Winter | mouse and child give the shaggy cloud a haircut, the clippings turn to snow and the cloud into a pink heart |
| [`angelfisch`](vorschau/winter/angelfisch_64x16_vorschau.gif) | Winter | a fish in a hat hooks the penguin, measures him and throws him back, much too small |
| [`schwarzes_schaf`](vorschau/winter/schwarzes_schaf_64x16_vorschau.gif) | Winter | in the snow the black sheep is always found first, but at night only its eyes can be seen |
| [`kopfroller`](vorschau/winter/kopfroller_64x16_vorschau.gif) | Winter | a tiny beetle rolls a ball uphill to the headless snowman, and the third time the mouse helps |
| [`eimermond`](vorschau/winter/eimermond_64x16_vorschau.gif) | Winter | the hare wants the moon from the bucket, and only when the water freezes can he carry it home |
| [`elefantenangst`](vorschau/silvester/elefantenangst_64x16_vorschau.gif) | New Year's Eve | scared of the rockets, the big elephant jumps into the little mouse's arms |
| [`gespensterstunde`](vorschau/silvester/gespensterstunde_64x16_vorschau.gif) | New Year's Eve | nobody is scared of the little ghost until the rockets light up its sheet in every colour |
| [`tonleiter`](vorschau/silvester/tonleiter_64x16_vorschau.gif) | New Year's Eve | every note of the mouse's flute becomes a coloured step, so she climbs to the moon and slides back down |
| [`wackelzahn`](vorschau/silvester/wackelzahn_64x16_vorschau.gif) | New Year's Eve | the hippo's wobbly tooth won't come out until the midnight bang sends it into the sky as a star |
| [`weisse_flagge`](vorschau/silvester/weisse_flagge_64x16_vorschau.gif) | New Year's Eve | a little alien raises the white flag amid the fireworks until the child shows him a heart |
| [`schlafwandelbaer`](vorschau/silvester/schlafwandelbaer_64x16_vorschau.gif) | New Year's Eve | the bear sleepwalks through the party and wonders about his little hat when he wakes up |
| [`wischmopp`](vorschau/silvester/wischmopp_64x16_vorschau.gif) | New Year's Eve | the elf mops up the confetti, but the mop turns out to be a shaggy dog that shakes it all out again |
| [`jahrestor`](vorschau/silvester/jahrestor_64x16_vorschau.gif) | New Year's Eve | no key fits the gate to the new year, only the mouse's curly tail opens it |
| [`hampelmann`](vorschau/advent/hampelmann_64x16_vorschau.gif) | Advent | the mouse keeps pulling the jumping jack's string until he grabs her tail and makes her jump instead |
| [`baummantel`](vorschau/advent/baummantel_64x16_vorschau.gif) | Advent | the Christmas tree is too hot, takes off its green dress and, startled, slips back into it upside down |
| [`einsame_socke`](vorschau/advent/einsame_socke_64x16_vorschau.gif) | Advent | a lonely striped sock looks for its partner and finds it on the foot of the sleeping bear |
| [`tapetenhirsche`](vorschau/advent/tapetenhirsche_64x16_vorschau.gif) | Advent | in the dark the wallpaper deer run to the biscuits, and afterwards one is upside down and one is as round as a ball |
| [`goldfischglas`](vorschau/advent/goldfischglas_64x16_vorschau.gif) | Advent | the goldfish grows with every bigger bowl until it licks its lips and the tomcat sneaks away |
| [`krippenmobile`](vorschau/weihnachten/krippenmobile_64x16_vorschau.gif) | Christmas | the star hangs moon, angel, sheep and heart on threads and rocks the child in the manger to sleep as a mobile |
| [`delfinschlitten`](vorschau/weihnachten/delfinschlitten_64x16_vorschau.gif) | Christmas | a dolphin pulls Santa's sleigh across the sea to the mouse on her lonely island |
| [`schachfrieden`](vorschau/weihnachten/schachfrieden_64x16_vorschau.gif) | Christmas | the white chess knight gives the purple one a carrot, and all the pieces dance together |
| [`mondsocken`](vorschau/weihnachten/mondsocken_64x16_vorschau.gif) | Christmas | the moon is given striped socks, pulls them over its tips and goes for a walk across the sky |
| [`teppichbaer`](vorschau/weihnachten/teppichbaer_64x16_vorschau.gif) | Christmas | the bearskin rug by the fire secretly nibbles biscuits, yawns, gets up and is a real polar bear |
| [`schaufelelch`](vorschau/winter/schaufelelch_64x16_vorschau.gif) | Winter | the elk clears all the snow with his antlers and ends up buried in it to the antlers himself |
| [`gefrorener_sprung`](vorschau/winter/gefrorener_sprung_64x16_vorschau.gif) | Winter | the salmon freezes in mid-leap in front of the bear's open mouth and, once thawed, flies right over him |
| [`froschflug`](vorschau/winter/froschflug_64x16_vorschau.gif) | Winter | two wild geese carry the frog on a stick until he opens his mouth to say hello and lands on the hare's sledge |
| [`brueckenziegen`](vorschau/winter/brueckenziegen_64x16_vorschau.gif) | Winter | two goats push each other to and fro on the narrow bridge until the small one lies down and the big one climbs over |
| [`schneeballeulen`](vorschau/winter/schneeballeulen_64x16_vorschau.gif) | Winter | the thrown snowball opens its eyes, and the whole pile flies off as a flock of little snowy owls |
| [`maehnennest`](vorschau/winter/maehnennest_64x16_vorschau.gif) | Winter | three freezing birds slip into the lion's mane, he roars them away and then lets them back in |
| [`waschbaerball`](vorschau/winter/waschbaerball_64x16_vorschau.gif) | Winter | the raccoon washes snowballs until nothing is left, and then washes the snowman's carrot sparkling clean |
| [`drehtuer`](vorschau/silvester/drehtuer_64x16_vorschau.gif) | New Year's Eve | going through the revolving door into the new year turns Grandpa into a boy, the dog into a puppy and the hen into an egg |
| [`knallfrosch`](vorschau/silvester/knallfrosch_64x16_vorschau.gif) | New Year's Eve | every leap of the big frog sets off a bang, the little one's only go pff, until he gets the hiccups |
| [`maskenball`](vorschau/silvester/maskenball_64x16_vorschau.gif) | New Year's Eve | the tomcat in a mouse mask flees from the mouse in a cat mask until both take them off at midnight |
| [`gedankenblase`](vorschau/silvester/gedankenblase_64x16_vorschau.gif) | New Year's Eve | the mouse takes the rocket out of her thought bubble, the tomcat a fish and the dog a big heart |
| [`knallpapagei`](vorschau/silvester/knallpapagei_64x16_vorschau.gif) | New Year's Eve | the parrot imitates the bangs and frightens the dog until it really bangs and he flees under the blanket himself |
| [`himmelsflicken`](vorschau/silvester/himmelsflicken_64x16_vorschau.gif) | New Year's Eve | a rocket tears a hole in the night sky, and the mouse sews a chequered patch over it |
| [`pfuetzenfeuerwerk`](vorschau/silvester/pfuetzenfeuerwerk_64x16_vorschau.gif) | New Year's Eve | in the rain mouse, child and bear jump into the puddles, and every splash becomes a bigger firework |
| [`zittergong`](vorschau/silvester/zittergong_64x16_vorschau.gif) | New Year's Eve | the bear strikes the gong and trembles, the mouse trembles, the moon trembles, and the stars tumble from the sky |
| [`memoryspiel`](vorschau/advent/memoryspiel_64x16_vorschau.gif) | Advent | The mouse plays a memory game, and behind the last card with a tomcat's face the real tomcat looks out |
| [`lebkuchenlabyrinth`](vorschau/advent/lebkuchenlabyrinth_64x16_vorschau.gif) | Advent | The mouse gets lost in a gingerbread maze, eats straight through every wall and needs the cheese at the end only as a pillow |
| [`briefmarkenhund`](vorschau/advent/briefmarkenhund_64x16_vorschau.gif) | Advent | The dog licks stamps for the elf, sneezes and finally peeks out of the letterbox himself, covered in stamps |
| [`eingelaufen`](vorschau/advent/eingelaufen_64x16_vorschau.gif) | Advent | Santa's coat has shrunk to a tiny size in the washing machine, but it fits the mouse perfectly |
| [`igelwald`](vorschau/advent/igelwald_64x16_vorschau.gif) | Advent | The mouse decorates bare little trees on a hill, then the hill opens an eye and turns out to be a giant hedgehog |
| [`fahrstuhl`](vorschau/weihnachten/fahrstuhl_64x16_vorschau.gif) | Christmas | Santa takes the lift, and behind the door there is first a beach, then the sea and finally the parlour with the Christmas tree |
| [`sonnenbrillen`](vorschau/weihnachten/sonnenbrillen_64x16_vorschau.gif) | Christmas | The star above the stable is so bright that ox, donkey and sheep put on sunglasses, until it pulls on a nightcap |
| [`weihnachtsgurke`](vorschau/weihnachten/weihnachtsgurke_64x16_vorschau.gif) | Christmas | The child searches the tree for the Christmas pickle and is the only one not to notice that it is sitting on their hat |
| [`rolltreppe`](vorschau/weihnachten/rolltreppe_64x16_vorschau.gif) | Christmas | Santa runs up the down escalator until the mouse presses the button and he shoots out at the top |
| [`nasentausch`](vorschau/weihnachten/nasentausch_64x16_vorschau.gif) | Christmas | Reindeer and snowman collide and swap noses, so now the snowman pulls the sleigh |
| [`ohrenberge`](vorschau/winter/ohrenberge_64x16_vorschau.gif) | Winter | The mouse skis on two pointed mountains that turn out to be the ears of a giant cat |
| [`pandaflecken`](vorschau/winter/pandaflecken_64x16_vorschau.gif) | Winter | The mouse hops from one black spot in the snow to the next, until a chubby panda rises from them |
| [`krakenball`](vorschau/winter/krakenball_64x16_vorschau.gif) | Winter | The child throws a snowball into the ice hole, and the octopus throws back with all its arms at once |
| [`turmzelt`](vorschau/winter/turmzelt_64x16_vorschau.gif) | Winter | The mouse camps on the deep snow, and after the thaw her tent stands on the church roof |
| [`seeflug`](vorschau/winter/seeflug_64x16_vorschau.gif) | Winter | Four ducks frozen to the lake fly off with the whole sheet of ice, while the hare keeps skating on it |
| [`schlafsackraupe`](vorschau/winter/schlafsackraupe_64x16_vorschau.gif) | Winter | The little caterpillar takes the child in the green sleeping bag for a big caterpillar and is allowed to slip in too |
| [`angelduell`](vorschau/winter/angelduell_64x16_vorschau.gif) | Winter | Two penguins fish back to back and pull with all their might, but only their hooks have caught each other |
| [`billardfeuerwerk`](vorschau/silvester/billardfeuerwerk_64x16_vorschau.gif) | New Year's Eve | On the billiard table every pocket sets off a firework in the colour of its ball, and the white one becomes the moon |
| [`wunderlampe`](vorschau/silvester/wunderlampe_64x16_vorschau.gif) | New Year's Eve | The mouse gives her third wish to the genie of the lamp, and he gets legs with red boots to dance with |
| [`pantomime`](vorschau/silvester/pantomime_64x16_vorschau.gif) | New Year's Eve | The mouse mimes an invisible wall, the tomcat laughs and runs into it nose first |
| [`marionetten`](vorschau/silvester/marionetten_64x16_vorschau.gif) | New Year's Eve | The mouse holds a puppet on strings, the tomcat holds the mouse and the moon holds the tomcat, until it lets go in fright |
| [`zauberbowle`](vorschau/silvester/zauberbowle_64x16_vorschau.gif) | New Year's Eve | With every sip the mouse grows and the tomcat shrinks, and after midnight only her party hat stays huge |
| [`geisterbahn`](vorschau/silvester/geisterbahn_64x16_vorschau.gif) | New Year's Eve | Mouse and tomcat come out of the ghost train with their hair standing on end, and the little ghost sits behind them |
| [`erdfeuerwerk`](vorschau/silvester/erdfeuerwerk_64x16_vorschau.gif) | New Year's Eve | The rocket launches upside down into the ground, mole and earthworm celebrate, and flowers sprout above |
| [`brillenfeuerwerk`](vorschau/silvester/brillenfeuerwerk_64x16_vorschau.gif) | New Year's Eve | The fireworks are reflected in the tomcat's huge glasses, and behind them he has stars in his own eyes |
| [`kartenhaus`](vorschau/silvester/kartenhaus_64x16_vorschau.gif) | New Year's Eve | Twice a bang knocks down the mouse's house of cards, and the third time the cards land as a castle all by themselves |
| [`tischdecke`](vorschau/silvester/tischdecke_64x16_vorschau.gif) | New Year's Eve | The mouse pulls the cloth from under the dishes, the tomcat copies her and ends up wearing the cake on his head |
| [`schlittentetris`](vorschau/advent/schlittentetris_64x16_vorschau.gif) | Advent | Parcels drop onto the sleigh like building blocks, and only the cat fits the last gap |
| [`paketpfeifer`](vorschau/advent/paketpfeifer_64x16_vorschau.gif) | Advent | The tired elf plays the flute and the parcels hop into the sack by themselves, in the end even the cat |
| [`sandmann`](vorschau/advent/sandmann_64x16_vorschau.gif) | Advent | The sandman puts everyone to sleep until the mouse sneezes and he gets all the sand himself |
| [`luegennase`](vorschau/advent/luegennase_64x16_vorschau.gif) | Advent | The little wooden boy's nose grows with every fib until the mouse decorates it as a Christmas tree |
| [`kabelende`](vorschau/advent/kabelende_64x16_vorschau.gif) | Advent | The mouse follows the cable of the dark Christmas tree to a tired hare on a bicycle |
| [`rapunzelbart`](vorschau/weihnachten/rapunzelbart_64x16_vorschau.gif) | Christmas | Santa lets his long beard down from the tower, and the mouse brings him a rope ladder |
| [`kamelski`](vorschau/weihnachten/kamelski_64x16_vorschau.gif) | Christmas | The camel carrying the three kings gets skis and races over the ramp right up to the manger |
| [`rollschuhe`](vorschau/weihnachten/rollschuhe_64x16_vorschau.gif) | Christmas | Without snow they carry on with roller skates, and in the end Santa pulls the reindeer |
| [`volles_bett`](vorschau/weihnachten/volles_bett_64x16_vorschau.gif) | Christmas | Santa pushes all the animals out of his bed and then cannot sleep alone |
| [`schneetennis`](vorschau/winter/schneetennis_64x16_vorschau.gif) | Winter | Two penguins play tennis with a snowball that gets bigger with every hit |
| [`siebenmeilenstiefel`](vorschau/winter/siebenmeilenstiefel_64x16_vorschau.gif) | Winter | In giant boots the mouse leaps through desert, sea and moon until the giant wants them back |
| [`broetchendackel`](vorschau/winter/broetchendackel_64x16_vorschau.gif) | Winter | The freezing dachshund sleeps in a bun, and the cat takes him for a sausage |
| [`matratzenigel`](vorschau/winter/matratzenigel_64x16_vorschau.gif) | Winter | Something pricks the bear through all his mattresses, and right at the bottom sleeps a hedgehog |
| [`spurenfreund`](vorschau/winter/spurenfreund_64x16_vorschau.gif) | Winter | Footprints appear by themselves until the snow reveals an invisible friend |
| [`gummibaeren`](vorschau/winter/gummibaeren_64x16_vorschau.gif) | Winter | Five colourful gummy bears tumble out of the bag, and the bear leads them home like ducklings |
| [`bilderski`](vorschau/winter/bilderski_64x16_vorschau.gif) | Winter | The skier races through three paintings and lands on the elegant lady's head |
| [`windmuehle`](vorschau/silvester/windmuehle_64x16_vorschau.gif) | New Year's Eve | A big cloud blows at the windmill until it flies away as a colourful pinwheel |
| [`supermaus`](vorschau/silvester/supermaus_64x16_vorschau.gif) | New Year's Eve | In the phone box the mouse becomes a hero and returns a fallen star to the sky |
| [`besengitarre`](vorschau/silvester/besengitarre_64x16_vorschau.gif) | New Year's Eve | The elf plays guitar on his broom and only notices at the end how many mice are watching |
| [`topfschlagen`](vorschau/silvester/topfschlagen_64x16_vorschau.gif) | New Year's Eve | The blindfolded cat searches for the pot, and fireworks burst out from underneath |
| [`zauberwuerfel`](vorschau/silvester/zauberwuerfel_64x16_vorschau.gif) | New Year's Eve | The mouse scrambles the puzzle cube more and more until a nudge from the cat puts everything right |
| [`hypnosekater`](vorschau/silvester/hypnosekater_64x16_vorschau.gif) | New Year's Eve | The mouse hypnotises the cat, who flaps like a chicken and lays an egg |
| [`blasenhund`](vorschau/silvester/blasenhund_64x16_vorschau.gif) | New Year's Eve | A soap bubble carries the dog up into the fireworks, and he lands on the snowman wearing the top hat |
| [`treppenkater`](vorschau/advent/treppenkater_64x16_vorschau.gif) | Advent | The cat walks down the stairs in arches, just like a coil spring toy |
| [`toaststern`](vorschau/advent/toaststern_64x16_vorschau.gif) | Advent | The mouse nibbles a slice of bread into a star, and the toaster pops it onto the treetop |
| [`maeusemantel`](vorschau/advent/maeusemantel_64x16_vorschau.gif) | Advent | A skinny Santa collects biscuits from the cat, and three mice are hiding in the coat |
| [`keksscanner`](vorschau/advent/keksscanner_64x16_vorschau.gif) | Advent | The parcel scanner reveals who ate all the biscuits: the elf |
| [`stehaufmann`](vorschau/advent/stehaufmann_64x16_vorschau.gif) | Advent | The cat throws himself at the roly-poly toy, it swings back, and he flies into the presents |
| [`kofferband`](vorschau/weihnachten/kofferband_64x16_vorschau.gif) | Christmas | Santa sleeps through his sack on the baggage belt and comes back round riding on it |
| [`verkehrte_tannen`](vorschau/weihnachten/verkehrte_tannen_64x16_vorschau.gif) | Christmas | Two little fir trees decorate the sleeping Santa, and when he wakes up he is all lit up |
| [`schnarchlied`](vorschau/weihnachten/schnarchlied_64x16_vorschau.gif) | Christmas | Neither harp nor donkey song helps, only the snoring ox lulls the child in the manger to sleep |
| [`schrumpfstock`](vorschau/weihnachten/schrumpfstock_64x16_vorschau.gif) | Christmas | The dog licks grandpa's candy cane walking stick, and grandpa stoops lower and lower |
| [`steinzeitrad`](vorschau/weihnachten/steinzeitrad_64x16_vorschau.gif) | Christmas | In the Stone Age Santa brings the wheel, and the caveman first takes it for a hat |
| [`stoepsel`](vorschau/winter/stoepsel_64x16_vorschau.gif) | Winter | The penguin pulls the plug out of the lake, and the fish are left high and dry |
| [`durchhaenger`](vorschau/winter/durchhaenger_64x16_vorschau.gif) | Winter | The bear sits down in the chairlift, the cable sags, and mouse and hare slide towards him |
| [`elchkostuem`](vorschau/winter/elchkostuem_64x16_vorschau.gif) | Winter | Two moose fall in love, but one is really two mice and the other two hares |
| [`knochenfreund`](vorschau/winter/knochenfreund_64x16_vorschau.gif) | Winter | The dog digs up bone after bone, and behind him they become a skeleton that wants to play |
| [`bettrodeln`](vorschau/winter/bettrodeln_64x16_vorschau.gif) | Winter | The bed races downhill with the sleeping child, over the snowman and back into the room |
| [`kopfjongleur`](vorschau/winter/kopfjongleur_64x16_vorschau.gif) | Winter | The snowman juggles snowballs until his own head joins in |
| [`luftspiegelung`](vorschau/winter/luftspiegelung_64x16_vorschau.gif) | Winter | The palm tree and the bathtub are only mirages, but the polar bear with the cocoa is real |
| [`mauerball`](vorschau/silvester/mauerball_64x16_vorschau.gif) | New Year's Eve | Mouse and bear sit alone on either side of a wall until the ball knocks a hole through it |
| [`tandem`](vorschau/silvester/tandem_64x16_vorschau.gif) | New Year's Eve | The mouse pedals while the bear sleeps on the tandem, until a rocket wakes him and they take off |
| [`zauberkasten`](vorschau/silvester/zauberkasten_64x16_vorschau.gif) | New Year's Eve | The two halves of the cat run off and get pushed back together the wrong way round |
| [`krakenkarussell`](vorschau/silvester/krakenkarussell_64x16_vorschau.gif) | New Year's Eve | The octopus replaces the broken carousel and whirls the mice around on its arms |
| [`rauchkatze`](vorschau/silvester/rauchkatze_64x16_vorschau.gif) | New Year's Eve | The mouse draws a smoke cat with her plane, and it snatches at her |
| [`liegestuhl`](vorschau/silvester/liegestuhl_64x16_vorschau.gif) | New Year's Eve | The bear battles the deckchair, and in the end the mouse is lying in it |
| [`baggerballett`](vorschau/silvester/baggerballett_64x16_vorschau.gif) | New Year's Eve | Two excavators bow, dance ballet at midnight and join arms above a heart |
| [`gabelstapler`](vorschau/advent/gabelstapler_64x16_vorschau.gif) | Advent | Instead of the huge parcel, the back of the forklift goes up; two mice act as a counterweight, and when they hop off the elf flies onto the parcel |
| [`stabsprung`](vorschau/advent/stabsprung_64x16_vorschau.gif) | Advent | The mouse pole-vaults over the Christmas tree with a candy cane, puts the star on top and lands on the sleeping cat |
| [`eierbaum`](vorschau/advent/eierbaum_64x16_vorschau.gif) | Advent | The Easter Bunny turns up at Christmas by mistake and is embarrassed, but his coloured eggs become ornaments on the bare tree |
| [`dachboden`](vorschau/advent/dachboden_64x16_vorschau.gif) | Advent | In the torchlight a ghost stands in the dark attic; the cat pulls the sheet away and the forgotten Christmas tree lights up |
| [`drei_wuensche`](vorschau/advent/drei_wuensche_64x16_vorschau.gif) | Advent | At night the cat and the mouse secretly add their own wishes to the child's list, and in the morning ball, fish and cheese lie under the tree |
| [`stockwerkbaum`](vorschau/weihnachten/stockwerkbaum_64x16_vorschau.gif) | Christmas | Two mice build their Christmas tree so tall that it breaks through the ceiling, and the lonely mouse upstairs gets the tip with the star |
| [`zahnfee`](vorschau/weihnachten/zahnfee_64x16_vorschau.gif) | Christmas | Santa and the tooth fairy meet in the nursery at night, and when the child sits up he poses as a floor lamp and she as the tree topper |
| [`doppelpulli`](vorschau/weihnachten/doppelpulli_64x16_vorschau.gif) | Christmas | Cat and dog share one sweater and stretch it until they bump heads and find out how warm it is together |
| [`spieldosenliebe`](vorschau/weihnachten/spieldosenliebe_64x16_vorschau.gif) | Christmas | The tin soldier offers a flower to the music box dancer, but she always faces away until the mouse stops the crank |
| [`huetehund`](vorschau/weihnachten/huetehund_64x16_vorschau.gif) | Christmas | The little sheepdog herds first the sheep, then the three kings and finally even the star to the stable |
| [`nasenlauf`](vorschau/winter/nasenlauf_64x16_vorschau.gif) | Winter | The snowman sneezes and his carrot nose runs away on two legs, until it meets the hungry hare and gladly turns back |
| [`weckerjagd`](vorschau/winter/weckerjagd_64x16_vorschau.gif) | Winter | The alarm clock runs away from the hibernating bear, and under his nightcap it finally falls asleep itself |
| [`kuh_vom_eis`](vorschau/winter/kuh_vom_eis_64x16_vorschau.gif) | Winter | Dog and hare cannot get the cow off the ice, but with four red skates she no longer wants to leave |
| [`zwillingsflocke`](vorschau/winter/zwillingsflocke_64x16_vorschau.gif) | Winter | The little pink snowflake looks for one just like her, first finds only her reflection and then her real twin |
| [`guertelball`](vorschau/winter/guertelball_64x16_vorschau.gif) | Winter | The striped ball unrolls in front of the goal, turns out to be an armadillo and strolls past the baffled cat into the net |
| [`kuehlrucksack`](vorschau/winter/kuehlrucksack_64x16_vorschau.gif) | Winter | The penguin carries a fridge through the desert and turns it into a snowstorm so the exhausted camel can slide down the white dune |
| [`tassenbad`](vorschau/winter/tassenbad_64x16_vorschau.gif) | Winter | The mouse is bathing in the teacup when Santa, reading his newspaper, lifts it to his mouth and both get a fright |
| [`zahnstocher`](vorschau/winter/zahnstocher_64x16_vorschau.gif) | Winter | The beaver gnaws a whole tree trunk down to a tiny toothpick, and the mice sled down the pile of wood chips |
| [`flipperkugel`](vorschau/silvester/flipperkugel_64x16_vorschau.gif) | New Year's Eve | Every pinball hit sets off a firework, and when the ball rolls towards the gap the cat saves it with his long paw |
| [`autoscooter`](vorschau/silvester/autoscooter_64x16_vorschau.gif) | New Year's Eve | Bear and cat crash their bumper cars until sparks fly, and the little mouse lands on the bear's head and steers him from there |
| [`bassgeige`](vorschau/silvester/bassgeige_64x16_vorschau.gif) | New Year's Eve | The tiny mouse on the double bass and the big bear on the tiny violin sound awful until they swap instruments |
| [`knallfolie`](vorschau/silvester/knallfolie_64x16_vorschau.gif) | New Year's Eve | Every hop of the mouse on the bubble wrap sets off a little firework, then the elephant drops onto all the bubbles at once |
| [`erdpflaster`](vorschau/silvester/erdpflaster_64x16_vorschau.gif) | New Year's Eve | The little alien mistakes the fireworks on Earth for pain and sticks plasters on her until she has to laugh |
| [`mondkitzel`](vorschau/silvester/mondkitzel_64x16_vorschau.gif) | New Year's Eve | The astronaut tickles the moon with every step until it sneezes and sends him whirling through the fireworks |
| [`kuckucksmaus`](vorschau/silvester/kuckucksmaus_64x16_vorschau.gif) | New Year's Eve | The cuckoo has lost his voice, so at midnight the mouse calls from the clock wearing a yellow paper beak |
| [`gipsbein`](vorschau/silvester/gipsbein_64x16_vorschau.gif) | New Year's Eve | The bear cannot see the fireworks because of his leg in plaster, so the mice paint some on it, and at midnight they really sparkle |
| [`schweineflug`](vorschau/silvester/schweineflug_64x16_vorschau.gif) | New Year's Eve | The lucky pig ties on clover leaves as wings and flops on its belly twice, but at midnight it really flies through the fireworks |
| [`kranzschlange`](vorschau/advent/kranzschlange_64x16_vorschau.gif) | Advent | A snake swallows red candles that keep burning on her back, bites her own tail and lies there as an Advent wreath |
| [`angsttanne`](vorschau/advent/angsttanne_64x16_vorschau.gif) | Advent | The little fir tree hides trembling from the elf with the big box, but it only holds colourful baubles, and she lets herself be decorated |
| [`gleichschritt`](vorschau/advent/gleichschritt_64x16_vorschau.gif) | Advent | Three proud tin soldiers march off the edge of the table with their noses in the air; the little one who is out of step helps them up and leads the way |
| [`feuerwehrkater`](vorschau/advent/feuerwehrkater_64x16_vorschau.gif) | Advent | The firefighter mouse wants to rescue the tomcat from the fir tree, but he drives off in the fire engine, and she is left shining as the tree topper |
| [`stiefelhaus`](vorschau/advent/stiefelhaus_64x16_vorschau.gif) | Advent | St Nicholas drops a nut into a big red boot, but a mouse lives in there, throws it back and gets a tiny parcel instead |
| [`auspusten`](vorschau/weihnachten/auspusten_64x16_vorschau.gif) | Christmas | The mouse blows out her candle so hard that the windows, lantern, stars and moon go out too, and quickly sucks it all back in |
| [`tarnkappe`](vorschau/weihnachten/tarnkappe_64x16_vorschau.gif) | Christmas | The starry cap makes the child invisible and a biscuit floats off the plate, until the dog steals the cap and all the biscuits vanish |
| [`beide_verschlafen`](vorschau/weihnachten/beide_verschlafen_64x16_vorschau.gif) | Christmas | The child and Santa both fall asleep in their armchairs, tuck each other in one after the other, and in the end the child is wearing his cap |
| [`kamelkuss`](vorschau/weihnachten/kamelkuss_64x16_vorschau.gif) | Christmas | The child in the manger cries despite all the gifts of the three kings, until the camel licks its face and makes it laugh |
| [`skikreuz`](vorschau/winter/skikreuz_64x16_vorschau.gif) | Winter | The pirate mouse digs at the big red cross on her treasure map, but it is the skis of the bear stuck head first in the snow |
| [`blechritter`](vorschau/winter/blechritter_64x16_vorschau.gif) | Winter | The hares hide from the clanking tin knight, then he falls apart, and inside is only a tiny freezing mouse |
| [`stoeckchen`](vorschau/winter/stoeckchen_64x16_vorschau.gif) | Winter | Instead of the stick the dog brings back a log, then a whole fir tree and finally a mammoth, which hands the child the stick |
| [`zauberlehrling`](vorschau/winter/zauberlehrling_64x16_vorschau.gif) | Winter | The mouse enchants the broom to sweep the snow and cannot stop it, and soon four brooms have buried her up to her hat |
| [`klingelstreich`](vorschau/winter/klingelstreich_64x16_vorschau.gif) | Winter | Three mice ring the bear's bell and hide, but the third time he towers behind them with a plate of biscuits |
| [`schneeportraet`](vorschau/winter/schneeportraet_64x16_vorschau.gif) | Winter | The tiny mouse secretly builds a giant snow bear, the big bear a tiny snow mouse, and they fall into each other's arms |
| [`schneeteppich`](vorschau/winter/schneeteppich_64x16_vorschau.gif) | Winter | The elf rolls out winter like a carpet, a bump wanders about underneath, and out comes the brown hare, now completely white |
| [`bananenmond`](vorschau/silvester/bananenmond_64x16_vorschau.gif) | New Year's Eve | The monkey takes the crescent moon for a banana and eats it, then in the pitch dark hangs his own one in the sky |
| [`kinderwagen`](vorschau/silvester/kinderwagen_64x16_vorschau.gif) | New Year's Eve | The old year pushes the new one in a pram, but at midnight the baby puts the tired old man in and dashes off with him |
| [`deckenklopfer`](vorschau/silvester/deckenklopfer_64x16_vorschau.gif) | New Year's Eve | The tired bear bangs on the ceiling, the mice upstairs take it for the beat and dance until they crash through onto his soft belly |
| [`konfettifresser`](vorschau/silvester/konfettifresser_64x16_vorschau.gif) | New Year's Eve | A round cheese gobbles up the confetti and, after the golden ball, even chases the ghosts, but runs away from a tiny mouse |
| [`lampenhuete`](vorschau/silvester/lampenhuete_64x16_vorschau.gif) | New Year's Eve | So that the fireworks can be seen, the mouse puts party hats on all the bright street lamps and finally even on the moon |
| [`roboterherz`](vorschau/silvester/roboterherz_64x16_vorschau.gif) | New Year's Eve | The grey robot cannot be happy until the mouse puts a red heart into his empty chest, and he turns colourful and dances |
| [`ballonhaus`](vorschau/silvester/ballonhaus_64x16_vorschau.gif) | New Year's Eve | In the thick fog the mouse cannot see the fireworks, so she ties balloons to her little house and floats up into the clear sky |
| [`radiomaus`](vorschau/silvester/radiomaus_64x16_vorschau.gif) | New Year's Eve | The old radio falls silent, and when the bear looks inside he finds three hungry mice with instruments who play on for cheese |
| [`goldgans`](vorschau/advent/goldgans_64x16_vorschau.gif) | Advent | A golden goose waddles through the village and whoever touches her gets stuck, until child, dog and cat form a long chain and the sad snowman laughs so hard that everyone comes loose |
| [`winzigpaket`](vorschau/advent/winzigpaket_64x16_vorschau.gif) | Advent | The bear carries a huge parcel with ease but cannot budge the tiny one, until the mouse unties the bow and a whole elephant stands there |
| [`rentierrodeo`](vorschau/advent/rentierrodeo_64x16_vorschau.gif) | Advent | The wild reindeer throws the elf and Santa into the snow, but when the mouse scratches it behind the ear it goes weak at the knees and carries her off |
| [`sahnemaus`](vorschau/advent/sahnemaus_64x16_vorschau.gif) | Advent | The mouse falls into the liquid cream and paddles until she stands on a stiff white mountain, which lands on the cake with her on top |
| [`rotkaeppchen`](vorschau/advent/rotkaeppchen_64x16_vorschau.gif) | Advent | The wolf waits in bed in grandma's bonnet for Little Red Riding Hood, but in comes Santa and gives him a little red cap of his own |
| [`stille_post`](vorschau/weihnachten/stille_post_64x16_vorschau.gif) | Christmas | The child whispers a wish for a tiny ball to the mouse, it grows from ear to ear, and in the end the child sits on a ball that almost reaches the ceiling |
| [`ideenlicht`](vorschau/weihnachten/ideenlicht_64x16_vorschau.gif) | Christmas | The Christmas tree has no lights, so mouse, cat and child simply pick the light bulbs that switch on above their heads with every idea |
| [`holzpferd`](vorschau/weihnachten/holzpferd_64x16_vorschau.gif) | Christmas | The cat is delighted with a big wooden horse with a bow and falls asleep in front of it, then three mice climb out of its belly and roll away with his cheese |
| [`rueckwaertsesel`](vorschau/weihnachten/rueckwaertsesel_64x16_vorschau.gif) | Christmas | The donkey will only walk backwards, so the shepherd simply turns him round and pulls him away from the stable, and he arrives at the manger tail first |
| [`tischlein`](vorschau/weihnachten/tischlein_64x16_vorschau.gif) | Christmas | The little table sets itself when you clap, but the greedy cat claps too often, and the table runs away with all the treats and the feasting mouse |
| [`schon_da`](vorschau/winter/schon_da_64x16_vorschau.gif) | Winter | Every time the hare reaches the finish the hedgehog is already waving, until he collapses and two identical hedgehogs bring him a carrot |
| [`ohrenzieher`](vorschau/winter/ohrenzieher_64x16_vorschau.gif) | Winter | The hare pulls himself out of the deep snow by his own ears and is suddenly floating in the air, so the mouse grabs her own tail and floats too |
| [`schafslawine`](vorschau/winter/schafslawine_64x16_vorschau.gif) | Winter | A white avalanche catches up with child and dog, but little black heads pop out everywhere, because it is a flock of sheep |
| [`rabenkaese`](vorschau/winter/rabenkaese_64x16_vorschau.gif) | Winter | The fox flatters the raven until he sings and drops the cheese, but the mouse whizzes past on her sledge and catches it |
| [`eisfernsehen`](vorschau/winter/eisfernsehen_64x16_vorschau.gif) | Winter | Two penguins watch the fish through a window in the ice like television, and on the other side the fish sit with popcorn watching the penguins |
| [`beinballett`](vorschau/winter/beinballett_64x16_vorschau.gif) | Winter | Three pairs of penguin feet dance a water ballet upside down, then a fourth pair in striped socks kicks in between, and it belongs to the bear in a bathing cap |
| [`seeungeheuer`](vorschau/winter/seeungeheuer_64x16_vorschau.gif) | Winter | The monster in the fog is only the elephant bathing with three hippos, and while everyone laughs a real one looks out behind them and waves |
| [`gestiefelt`](vorschau/silvester/gestiefelt_64x16_vorschau.gif) | New Year's Eve | The cat sings so horribly that boots and a hat come flying from the windows, so he puts them all on and dances under the fireworks as Puss in Boots |
| [`loewentutu`](vorschau/silvester/loewentutu_64x16_vorschau.gif) | New Year's Eve | The big lion gets his tummy stuck while jumping through the hoop, and since he looks like a ballerina he simply dances ballet |
| [`fischhelm`](vorschau/silvester/fischhelm_64x16_vorschau.gif) | New Year's Eve | The little fish wants to see the fireworks, so the mouse brings him a bowl of water and he strolls out of the ice hole in his diving helmet |
| [`drei_affen`](vorschau/silvester/drei_affen_64x16_vorschau.gif) | New Year's Eve | Three monkeys cover their eyes, ears and mouth, but at the biggest fireworks they forget their hands and cheer out loud |
| [`schneckensaal`](vorschau/silvester/schneckensaal_64x16_vorschau.gif) | New Year's Eve | Inside the tiny snail shell the mouse finds a huge ballroom where all the animals are dancing |
| [`kratzkater`](vorschau/silvester/kratzkater_64x16_vorschau.gif) | New Year's Eve | The cat sharpens his claws on the record deck and everyone freezes, but he scratches right on the beat and they dance more wildly than before |
| [`kitzelesel`](vorschau/silvester/kitzelesel_64x16_vorschau.gif) | New Year's Eve | The colourful paper donkey gives up its sweets neither to pulling nor to shaking, only when the feather tickles its tummy does it laugh them all out |
| [`zuckerschwert`](vorschau/advent/zuckerschwert_64x16_vorschau.gif) | Advent | A candy cane is stuck in a block of ice, the bear and Santa pull in vain, then the little mouse draws it out with one paw and is given a golden crown |
| [`kruemelspur`](vorschau/advent/kruemelspur_64x16_vorschau.gif) | Advent | A child scatters cookie crumbs to find the way home, the birds eat them all and grow so round that they waddle home in front of the child |
| [`geblitzt`](vorschau/advent/geblitzt_64x16_vorschau.gif) | Advent | Santa's sleigh is caught by the speed camera, next time it creeps past so slowly that a snail overtakes it and beams proudly from the photo |
| [`himmelsteig`](vorschau/advent/himmelsteig_64x16_vorschau.gif) | Advent | An elf cuts stars and a moon out of the evening sky like cookies, and last of all a stag, which leaps down golden and carries him away |
| [`einsiedler`](vorschau/weihnachten/einsiedler_64x16_vorschau.gif) | Christmas | A little hermit crab looks for a new home, the nutshell is too small, the boot too big, the Christmas bauble fits perfectly, and he hangs himself on the branch in it |
| [`acht_handschuhe`](vorschau/weihnachten/acht_handschuhe_64x16_vorschau.gif) | Christmas | The mouse knits mitten after mitten for a shivering octopus, the wool runs out before the eighth arm, so she snuggles around it herself |
| [`falscher_bart`](vorschau/weihnachten/falscher_bart_64x16_vorschau.gif) | Christmas | Two Santas look exactly alike, the mouse tugs both beards, and behind the fake one sits an embarrassed fox |
| [`kleinste_kerze`](vorschau/weihnachten/kleinste_kerze_64x16_vorschau.gif) | Christmas | The wind blows out one candle after another, only the smallest keeps burning in the shelter of the others and gives them all their light back |
| [`graues_entlein`](vorschau/winter/graues_entlein_64x16_vorschau.gif) | Winter | The grey duckling is left behind and snowed under, a swan bursts out of the snowdrift and warms the freezing ducklings under its wings |
| [`lupenmaus`](vorschau/winter/lupenmaus_64x16_vorschau.gif) | Winter | The mouse holds a magnifying glass in front of her face, the cat flees from the giant teeth, and then her tiny cheese grows huge as well |
| [`schildhirsch`](vorschau/winter/schildhirsch_64x16_vorschau.gif) | Winter | The deer leaps out of the road sign and gallops off, the pig takes its place, and in the end the two of them squeeze in together |
| [`guckpinguine`](vorschau/winter/guckpinguine_64x16_vorschau.gif) | Winter | Four penguins gaze after a plane until they topple onto their backs, the third time they are already waiting in deckchairs |
| [`anzug_am_haken`](vorschau/winter/anzug_am_haken_64x16_vorschau.gif) | Winter | The bear fishes boots, a hat and a scarf out of the ice hole until the walrus surfaces in a striped bathing suit and wants its things back |
| [`dackeltrick`](vorschau/silvester/dackeltrick_64x16_vorschau.gif) | New Year's Eve | The mouse magician splits the long dachshund in two, the back half runs off on its own, and after a second spell there are two little dachshunds wagging their tails |
| [`grinsemond`](vorschau/silvester/grinsemond_64x16_vorschau.gif) | New Year's Eve | The striped cat vanishes except for his grin, it rises into the sky and stays there as a crescent moon, and at midnight two green eyes wink above it |
| [`zungentroete`](vorschau/silvester/zungentroete_64x16_vorschau.gif) | New Year's Eve | A mouse with a party blower and a frog with his tongue compete at unrolling until he swallows the blower and it shoots out of his mouth with every croak |
| [`leiserakete`](vorschau/silvester/leiserakete_64x16_vorschau.gif) | New Year's Eve | The rocket tiptoes away from the sleeping bear and blossoms without a sound, then he snores so loudly that it bursts into a sky full of stars |
| [`tortenfang`](vorschau/silvester/tortenfang_64x16_vorschau.gif) | New Year's Eve | The cat throws cream cakes, the bear catches every one in his mouth and grows rounder and rounder, until he burps and the last one lands in the cat's face |
| [`taktstock`](vorschau/silvester/taktstock_64x16_vorschau.gif) | New Year's Eve | The mouse conducts the fireworks with her baton, then a bee pesters her, she swats wildly about, and the whole sky goes off at once |
| [`fuchstrauben`](vorschau/silvester/fuchstrauben_64x16_vorschau.gif) | New Year's Eve | The fox cannot reach the grapes and turns away in a huff, then the snow weighs the branch down until they hang right in front of his nose |
| [`trommelbein`](vorschau/silvester/trommelbein_64x16_vorschau.gif) | New Year's Eve | The mouse scratches the dog behind the ear, his hind leg starts to thump the big drum, and a rocket bursts with every beat |
| [`flaschenzug`](vorschau/advent/flaschenzug_64x16_vorschau.gif) | Advent | A heavy parcel on a rope shoots down and pulls the elf up, two teddies drop out, and in the end the empty box falls over his head |
| [`briefhunger`](vorschau/advent/briefhunger_64x16_vorschau.gif) | Advent | The hungry letterbox swallows the wish list and the child's cap, turns green, burps the cap back, and the letter flies straight into Santa's hand |
| [`riesenschleife`](vorschau/advent/riesenschleife_64x16_vorschau.gif) | Advent | Tiny mice tie down a huge sleeping bear with red ribbon, he simply gets up, looks like a present and proudly stands under the Christmas tree |
| [`kitzelbaum`](vorschau/weihnachten/kitzelbaum_64x16_vorschau.gif) | Christmas | The ticklish Christmas tree laughs off every bauble until the mouse strokes it to sleep, then it wakes up beautifully decorated and beams |
| [`marzipanschwein`](vorschau/weihnachten/marzipanschwein_64x16_vorschau.gif) | Christmas | The cat and the bear want to eat the marzipan pig, but it gazes at them with big eyes, and in the end they tuck it in on its plate and sing it to sleep |
| [`walbauch`](vorschau/weihnachten/walbauch_64x16_vorschau.gif) | Christmas | A whale swallows the mouse with her boat and tiny Christmas tree, but when she lights it, a penguin, a crab and a fish are already partying in his belly |
| [`laterne_friert`](vorschau/winter/laterne_friert_64x16_vorschau.gif) | Winter | The mouse wraps a long striped scarf around the freezing street lamp, and in return the lamp bends down and warms her with its light |
| [`zweispurig`](vorschau/winter/zweispurig_64x16_vorschau.gif) | Winter | A ski track mysteriously passes a tree on both sides, and the bear is puzzled until the long coat catches on the next branch and reveals two mice on one ski each |
| [`thermolift`](vorschau/winter/thermolift_64x16_vorschau.gif) | Winter | The mouse rides the red column of a thermometer like a lift, and when the bear hugs the cold bulb she shoots out and lands on a cloud in the sun |
| [`schollenriss`](vorschau/winter/schollenriss_64x16_vorschau.gif) | Winter | The ice cracks right between two penguins in love and they drift apart, until a whale makes himself a bridge and they kiss on his back |
| [`discoei`](vorschau/silvester/discoei_64x16_vorschau.gif) | New Year's Eve | A hen broods on a glittering disco egg, at midnight a chick in sunglasses hatches and dances until the hen joins in |
| [`zauberschluckauf`](vorschau/silvester/zauberschluckauf_64x16_vorschau.gif) | New Year's Eve | The wizard mouse has hiccups and every hic changes the bear, into a frog, a cactus and a pig, and the last spark hits her too |
| [`clownsblume`](vorschau/silvester/clownsblume_64x16_vorschau.gif) | New Year's Eve | The clown squirts the cat and the dog with his flower, but the elephant sucks out the water and sprays it right back |
| [`mondei`](vorschau/silvester/mondei_64x16_vorschau.gif) | New Year's Eve | A little bird takes the moon in its nest for an egg, at midnight a brood of stars hatches and flies along behind it in a row |
| [`konfettiwolke`](vorschau/silvester/konfettiwolke_64x16_vorschau.gif) | New Year's Eve | Everyone runs from the sad rain cloud until the mouse shoots confetti into its belly, then it turns pink and rains in colour |
| [`bauchredner`](vorschau/silvester/bauchredner_64x16_vorschau.gif) | New Year's Eve | On stage the bear performs with a mouse puppet, but in the end the mouse takes a bow, packs the bear into a suitcase and carries him off |
| [`papiermaeuse`](vorschau/weihnachten/papiermaeuse_64x16_vorschau.gif) | Christmas | a lonely mouse cuts four white mice from folded paper, and they come alive and dance with her |
| [`porzellanelefant`](vorschau/advent/porzellanelefant_64x16_vorschau.gif) | Advent | the elephant tiptoes through a shop full of glass baubles, then the mouse sneezes, and he saves just one with his trunk |
| [`krakenleuchter`](vorschau/weihnachten/krakenleuchter_64x16_vorschau.gif) | Christmas | in a power cut the octopus hangs from the ceiling as a chandelier, but when the light returns all the plates are empty |
| [`nasenpunkt`](vorschau/advent/nasenpunkt_64x16_vorschau.gif) | Advent | the cat chases a red dot of light until the reindeer with the glowing nose looks in through the window |
| [`bartvogel`](vorschau/advent/bartvogel_64x16_vorschau.gif) | Advent | the nutcracker's moustache flutters from face to face like a bird, and three little moustaches wait in its nest |
| [`steckenpferd`](vorschau/advent/steckenpferd_64x16_vorschau.gif) | Advent | the reindeer has a cold, so Santa flies over the roofs on a hobby horse with the mouse hanging on to the stick |
| [`karpfenwanne`](vorschau/weihnachten/karpfenwanne_64x16_vorschau.gif) | Christmas | the carp in the bathtub squirts the cat until everyone loves it and sets it free in the pond |
| [`augenzimmer`](vorschau/weihnachten/augenzimmer_64x16_vorschau.gif) | Christmas | more and more eyes glow in the dark room, and when the light goes on one last time Santa stands there, caught in the act |
| [`schiefes_bild`](vorschau/weihnachten/schiefes_bild_64x16_vorschau.gif) | Christmas | the bear straightens the crooked picture, and the whole room tilts so that everyone slides into the corner |
| [`kirchturmesel`](vorschau/winter/kirchturmesel_64x16_vorschau.gif) | Winter | the gnome ties his donkey to a post in deep snow, and when it thaws the donkey dangles from the church steeple |
| [`springtannen`](vorschau/winter/springtannen_64x16_vorschau.gif) | Winter | the skiing child's hat slips over its eyes, and every fir tree leaps over it just in time |
| [`siebenbetten`](vorschau/winter/siebenbetten_64x16_vorschau.gif) | Winter | the tired bear lies down across seven little beds, and the gnomes simply sleep on his belly |
| [`kalenderziege`](vorschau/winter/kalenderziege_64x16_vorschau.gif) | Winter | the goat eats the calendar pages, and with every page the season outside jumps ahead |
| [`korkenigel`](vorschau/silvester/korkenigel_64x16_vorschau.gif) | New Year's Eve | every balloon bursts on the hedgehog until the mouse puts corks on his spines and he floats away |
| [`tellerdreher`](vorschau/silvester/tellerdreher_64x16_vorschau.gif) | New Year's Eve | the mouse spins colourful plates on sticks until they take off as little saucers with green guests |
| [`ringdrache`](vorschau/silvester/ringdrache_64x16_vorschau.gif) | New Year's Eve | the mouse jumps through the dragon's smoke rings, then he gets the hiccups and blows a heart |
| [`zeitstopp`](vorschau/silvester/zeitstopp_64x16_vorschau.gif) | New Year's Eve | the mouse ties down the clock hand, the world stands still, and she paints a moustache on the cat |
| [`schirmfledermaus`](vorschau/silvester/schirmfledermaus_64x16_vorschau.gif) | New Year's Eve | the mouse's purple umbrella opens two eyes, for it is a sleeping bat, and flies away with her |
| [`sprungtuch`](vorschau/silvester/sprungtuch_64x16_vorschau.gif) | New Year's Eve | bear and hare catch the fallen star in a jumping sheet and bounce it back up into the sky |
| [`mitternachtslauf`](vorschau/silvester/mitternachtslauf_64x16_vorschau.gif) | New Year's Eve | the mouse keeps running after midnight around the globe until the Earth sneezes and she lands on the moon |
| [`nebelmaschine`](vorschau/silvester/nebelmaschine_64x16_vorschau.gif) | New Year's Eve | after every puff of fog the hats and heads on stage are swapped, and in the end all three sit in the audience |
| [`herzwaage`](vorschau/weihnachten/herzwaage_64x16_vorschau.gif) | Christmas | on the big scales one tiny heart outweighs the fat present, which flies up, pops open and rains hearts |
| [`fadenspiel`](vorschau/weihnachten/fadenspiel_64x16_vorschau.gif) | Christmas | mouse and cat pull a star, a Christmas tree and a house out of a loop of wool until the cat ends up wrapped himself |
| [`kesselliebe`](vorschau/weihnachten/kesselliebe_64x16_vorschau.gif) | Christmas | the toy engine whistles, the red kettle whistles back in love, and the two steam away together |
| [`kranzreifen`](vorschau/advent/kranzreifen_64x16_vorschau.gif) | Advent | Santa's tyre bursts, and the elf fits the wreath from his front door as the new wheel |
| [`tuerloewe`](vorschau/advent/tuerloewe_64x16_vorschau.gif) | Advent | every knock gives the lion door knocker a headache until the mouse ties a soft cushion under his ring |
| [`keksrad`](vorschau/weihnachten/keksrad_64x16_vorschau.gif) | Christmas | the mouse repairs the music box with a jagged cookie as a gear wheel and nibbles it away while it turns |
| [`rohrpost`](vorschau/advent/rohrpost_64x16_vorschau.gif) | Advent | the present gets stuck in the glass tube, so Santa himself whizzes through as a red bulge and tumbles out in front of the mouse |
| [`glockenkater`](vorschau/weihnachten/glockenkater_64x16_vorschau.gif) | Christmas | the little bell gives the cat away every time he sneaks up, until the mice start dancing to it |
| [`baumdurst`](vorschau/weihnachten/baumdurst_64x16_vorschau.gif) | Christmas | the Christmas tree secretly drinks the milk bowl and the goldfish bowl dry, gets the hiccups and spouts it all back |
| [`windkleid`](vorschau/winter/windkleid_64x16_vorschau.gif) | Winter | the invisible wind puts on hat, scarf and gloves because it is freezing, and only the snow makes it visible |
| [`schneckenbahn`](vorschau/winter/schneckenbahn_64x16_vorschau.gif) | Winter | the snail's trail freezes into a slide for everyone, and in the end she whizzes down fastest of all |
| [`eisberg_taucht`](vorschau/winter/eisberg_taucht_64x16_vorschau.gif) | Winter | the little iceberg holds its breath under an endlessly long ship and pops up with a penguin in a dinghy on its head |
| [`dackeltunnel`](vorschau/winter/dackeltunnel_64x16_vorschau.gif) | Winter | an endlessly long dachshund in a striped jumper comes out of the snow hill, and underneath there are four little ones |
| [`schlangenslalom`](vorschau/winter/schlangenslalom_64x16_vorschau.gif) | Winter | hare and bear knock down every slalom pole, only the snake winds through without a fault and wins gold |
| [`curlingkroete`](vorschau/winter/curlingkroete_64x16_vorschau.gif) | Winter | the curling stone stops just short of the target, grows legs and walks the rest of the way as a turtle |
| [`purzelbaum`](vorschau/winter/purzelbaum_64x16_vorschau.gif) | Winter | the little fir tree copies the children's somersaults and gets stuck upside down in the snow |
| [`altersuhr`](vorschau/silvester/altersuhr_64x16_vorschau.gif) | New Year's Eve | the mouse turns the clock hand, and the bear becomes a baby and then an old man until it is exactly midnight |
| [`ruesselknoten`](vorschau/silvester/ruesselknoten_64x16_vorschau.gif) | New Year's Eve | the elephant has a knot in his trunk, and when the mouse undoes it he trumpets out all the fireworks |
| [`wurmtanz`](vorschau/silvester/wurmtanz_64x16_vorschau.gif) | New Year's Eve | the worm accidentally dances with his own tail until a real lady worm turns up |
| [`tresormaus`](vorschau/silvester/tresormaus_64x16_vorschau.gif) | New Year's Eve | the masked mouse cracks the safe, and inside her friends are waiting with a cake |
| [`froschimhals`](vorschau/silvester/froschimhals_64x16_vorschau.gif) | New Year's Eve | the bear cannot sing because he has a frog in his throat, and the mouse lures it out with a fly |
| [`baumschule`](vorschau/advent/baumschule_64x16_vorschau.gif) | Advent | at tree school one little fir after another grows a star, except the smallest, until the star drawn on the blackboard hops onto her tip |
| [`spitzbuben`](vorschau/weihnachten/spitzbuben_64x16_vorschau.gif) | Christmas | two cookies in burglar masks steal the jam jar, slip in front of the police mouse and end up stuck together as a jam sandwich cookie |
| [`rosinenmine`](vorschau/weihnachten/rosinenmine_64x16_vorschau.gif) | Christmas | two mice mine a giant stollen for raisins and strike a vein of marzipan, whereupon the hollow cake collapses |
| [`kugelplanet`](vorschau/weihnachten/kugelplanet_64x16_vorschau.gif) | Christmas | the mouse lands her rocket on a red planet, then two green moons blink on the horizon, for it is a bauble and the cat is sitting right in front of it |
| [`katzenfaenger`](vorschau/weihnachten/katzenfaenger_64x16_vorschau.gif) | Christmas | with her flute the mouse lures three lurking cats into the big gift box, ties a bow around it, and the mice celebrate |
| [`knusperhaus`](vorschau/weihnachten/knusperhaus_64x16_vorschau.gif) | Christmas | two children nibble the gingerbread house from both sides while the baker elf keeps putting up new walls, until he takes a bite himself |
| [`katzenbuckel`](vorschau/winter/katzenbuckel_64x16_vorschau.gif) | Winter | no sledging hill far and wide, so the cat arches his back into a huge hump and the mice race down it |
| [`schneebesen`](vorschau/winter/schneebesen_64x16_vorschau.gif) | Winter | the mouse sweeps with a whisk, the snow turns into a mountain of whipped cream, and the bear swaps his broom for a spoon |
| [`skiwachs`](vorschau/winter/skiwachs_64x16_vorschau.gif) | Winter | the ski wax makes the hare's skis grow right across the gorge, and everyone walks over them to the warm hut |
| [`wintermantel`](vorschau/winter/wintermantel_64x16_vorschau.gif) | Winter | the old man unbuttons his coat and the whole winter whirls out, and when he buttons it up again even the snowman flies back in |
| [`schneckenschloss`](vorschau/winter/schneckenschloss_64x16_vorschau.gif) | Winter | the freezing mouse slips into the tiny snail shell, and inside there is a huge banqueting hall with a chandelier and a fireplace |
| [`mueckenelefant`](vorschau/silvester/mueckenelefant_64x16_vorschau.gif) | New Year's Eve | the mouse pumps a mosquito up into a bird, then a pig, then an elephant that hovers through the ring on mosquito wings |
| [`wolke_sieben`](vorschau/silvester/wolke_sieben_64x16_vorschau.gif) | New Year's Eve | two mice hop from cloud to cloud towards each other and land on pink cloud nine, which turns into a heart |
| [`feuerwerkskoerper`](vorschau/silvester/feuerwerkskoerper_64x16_vorschau.gif) | New Year's Eve | the chubby little rocket cannot take off, trains with a barbell and a skipping rope and bursts into the biggest firework of all |
| [`grosser_wagen`](vorschau/silvester/grosser_wagen_64x16_vorschau.gif) | New Year's Eve | seven stars join up into the Big Dipper as a real wagon that rolls down from the sky and carries mouse and hare up to the fireworks |
| [`katzenmusik`](vorschau/silvester/katzenmusik_64x16_vorschau.gif) | New Year's Eve | the cat sings so dreadfully that the neighbour throws a slipper at him, so he keeps singing until he has the second one too |
| [`umkleide`](vorschau/advent/umkleide_64x16_vorschau.gif) | Advent | the bare fir tries on beach things and a top hat in the changing room until she steps out dressed in lights |
| [`topfstern`](vorschau/weihnachten/topfstern_64x16_vorschau.gif) | Christmas | the red poinsettia lifts out of its pot, spinning its leaves like a propeller, and now hangs among the golden stars |
| [`fuenftes_rad`](vorschau/advent/fuenftes_rad_64x16_vorschau.gif) | Advent | a little red wheel trails uselessly behind the cart until one of the others breaks and it gets to step in |
| [`breiflut`](vorschau/weihnachten/breiflut_64x16_vorschau.gif) | Christmas | the magic pot will not stop cooking, the mice row through the sweet porridge until the bear slurps it all up |
| [`unter_einer_decke`](vorschau/weihnachten/unter_einer_decke_64x16_vorschau.gif) | Christmas | one paw after another reaches out from the blanket with three humps to grab a cookie, and in the end there are four humps |
| [`schlauchsteher`](vorschau/winter/schlauchsteher_64x16_vorschau.gif) | Winter | the elf waits in vain for water for the ice rink, because the elephant is standing on the hose |
| [`kopf_durch_wand`](vorschau/winter/kopf_durch_wand_64x16_vorschau.gif) | Winter | the ram wants to go headfirst through the wall until the mouse simply opens the door and he ends up in the snow pile |
| [`brillenschlange`](vorschau/winter/brillenschlange_64x16_vorschau.gif) | Winter | the short-sighted snake falls in love with the snowman's striped scarf until the mouse gives her a pair of glasses |
| [`heisser_brei`](vorschau/winter/heisser_brei_64x16_vorschau.gif) | Winter | the cat keeps circling the hot porridge, and meanwhile the mouse spoons the bowl empty |
| [`buecherwurm`](vorschau/winter/buecherwurm_64x16_vorschau.gif) | Winter | the bookworm eats its way through three books and comes out as a pirate, a king and an astronaut |
| [`katzenklappe`](vorschau/winter/katzenklappe_64x16_vorschau.gif) | Winter | the bear wants to come in through the cat flap too and ends up wearing the whole door around his neck |
| [`korbballon`](vorschau/silvester/korbballon_64x16_vorschau.gif) | New Year's Eve | all the mouse gets for his flower is an empty basket, but with a red balloon it becomes a ride for two through the fireworks |
| [`morgenstund`](vorschau/silvester/morgenstund_64x16_vorschau.gif) | New Year's Eve | on New Year's morning the rooster crows gold coins, and there is chocolate inside |
| [`palmenbaer`](vorschau/silvester/palmenbaer_64x16_vorschau.gif) | New Year's Eve | the mouse's horn drives the sleepy bear up a palm tree, and from up there he sees all the fireworks |
| [`zeigerschere`](vorschau/silvester/zeigerschere_64x16_vorschau.gif) | New Year's Eve | nobody has scissors for the red ribbon, so at midnight the hands jump out of the clock and cut it |
| [`loewenanteil`](vorschau/silvester/loewenanteil_64x16_vorschau.gif) | New Year's Eve | the lion eats four slices of the cake, but the fireworks are hidden in the smallest one, which is left for the mice |
| [`halber_dackel`](vorschau/silvester/halber_dackel_64x16_vorschau.gif) | New Year's Eve | the magician mouse splits the long dachshund into two halves, and her second spell turns them into two short ones |
| [`katze_im_sack`](vorschau/weihnachten/katze_im_sack_64x16_vorschau.gif) | Christmas | the mouse buys a wobbling sack at the market, under the Christmas tree the tomcat looks out of it and gives her a cheese |
| [`bart_in_der_suppe`](vorschau/weihnachten/bart_in_der_suppe_64x16_vorschau.gif) | Christmas | the bear finds a long hair in the soup and pulls until Santa is stuck to the pot by his beard |
| [`lampenfieber`](vorschau/advent/lampenfieber_64x16_vorschau.gif) | Advent | the little floor lamp trembles before her show and turns bright red, the mouse holds on to her, and she lights up the whole stage |
| [`laufband`](vorschau/advent/laufband_64x16_vorschau.gif) | Advent | chubby Santa runs on the treadmill after a cookie on a fishing rod and gets quite slim, until he catches it |
| [`wandteufel`](vorschau/weihnachten/wandteufel_64x16_vorschau.gif) | Christmas | the tomcat paints a little devil on the wall that steals the cookies, so the mouse paints an angel, and the two of them dance |
| [`nur_bahnhof`](vorschau/weihnachten/nur_bahnhof_64x16_vorschau.gif) | Christmas | the mouse talks about the tree and the cake, the bear only thinks of trains, and then one really drives through the room |
| [`mikadostern`](vorschau/weihnachten/mikadostern_64x16_vorschau.gif) | Christmas | the bear sneezes during pick-up sticks, all the sticks whirl up and stay in the air as a colourful star |
| [`stehendes_ei`](vorschau/winter/stehendes_ei_64x16_vorschau.gif) | Winter | bear and hare cannot get the egg to stand, then the mouse knocks and it grows two little feet |
| [`wenn_zwei_streiten`](vorschau/winter/wenn_zwei_streiten_64x16_vorschau.gif) | Winter | two dogs quarrel over a sausage, and meanwhile the mouse pulls it down into her hole |
| [`grosses_gebell`](vorschau/winter/grosses_gebell_64x16_vorschau.gif) | Winter | there is a mighty barking behind the fence, but it is only a tiny puppy with a big funnel |
| [`teebeutel`](vorschau/winter/teebeutel_64x16_vorschau.gif) | Winter | the little bear hangs a giant tea bag into the hot spring, and everybody sips through straws |
| [`knetkugel`](vorschau/winter/knetkugel_64x16_vorschau.gif) | Winter | the green ball of clay turns into a cat and a fir tree to find a friend, until the mouse makes two balls out of it |
| [`steinloewe`](vorschau/winter/steinloewe_64x16_vorschau.gif) | Winter | the stone lion steals the mouse's cookies whenever she looks away, until she catches him with one in his mouth |
| [`nasentanz`](vorschau/silvester/nasentanz_64x16_vorschau.gif) | New Year's Eve | the mice dance on the sleeping polar bear's nose until he has to sneeze |
| [`geisterwaesche`](vorschau/silvester/geisterwaesche_64x16_vorschau.gif) | New Year's Eve | the little ghost ends up in the washing machine with a red sock and comes out pink, and now the others want colours too |
| [`fensterputzer`](vorschau/silvester/fensterputzer_64x16_vorschau.gif) | New Year's Eve | the mouse wipes the grey window clean, behind it the fireworks shine, and the tomcat presses his nose against the pane |
| [`lange_bank`](vorschau/silvester/lange_bank_64x16_vorschau.gif) | New Year's Eve | the bear pushes all his parcels along the bench until it tips like a seesaw and throws him right onto the pile |
| [`zwei_stuehle`](vorschau/silvester/zwei_stuehle_64x16_vorschau.gif) | New Year's Eve | the bear cannot choose between two chairs and plumps to the floor, so the mice push them together |
| [`dampf_ablassen`](vorschau/silvester/dampf_ablassen_64x16_vorschau.gif) | New Year's Eve | the angry bull blows up balloons with his steam and gets calmer with every one |
| [`honigglocke`](vorschau/weihnachten/honigglocke_64x16_vorschau.gif) | Christmas | the bear gets his head stuck in the honey pot, the mouse taps it like a bell, and the mice dance until it breaks in two |
| [`aufblasmann`](vorschau/advent/aufblasmann_64x16_vorschau.gif) | Advent | the mouse pumps up an inflatable Santa, the real one hugs him too hard, and off he whizzes across the sky |
| [`glasschuh`](vorschau/weihnachten/glasschuh_64x16_vorschau.gif) | Christmas | the glass slipper fits neither elephant nor duck nor stork, so the mouse jumps in and rides it like a sledge |
| [`wollmaus`](vorschau/advent/wollmaus_64x16_vorschau.gif) | Advent | a dust bunny rolls out from under the sofa, sneezes itself into three and becomes the softest bed in the world |
| [`strickleiter`](vorschau/weihnachten/strickleiter_64x16_vorschau.gif) | Christmas | the mouse knits a ladder up to the star, the cat pulls the yarn, and she plumps down onto his soft belly |
| [`nadeloehr`](vorschau/weihnachten/nadeloehr_64x16_vorschau.gif) | Christmas | the camel makes itself as thin as a thread and slips through the eye of the needle, but its two humps have to be thrown after it |
| [`waermflasche`](vorschau/winter/waermflasche_64x16_vorschau.gif) | Winter | the red hot-water bottle warms mouse, cat and bear until it is all blue itself, and then the three of them warm it up |
| [`eiertanz`](vorschau/winter/eiertanz_64x16_vorschau.gif) | Winter | the little bear dances over the eggs to the honey pot without breaking one, then three chicks hatch and copy his dance |
| [`magnetliebe`](vorschau/winter/magnetliebe_64x16_vorschau.gif) | Winter | two magnets in love keep pushing each other apart until the mouse turns one around, and click, they stick together |
| [`flaschendrehen`](vorschau/silvester/flaschendrehen_64x16_vorschau.gif) | New Year's Eve | the bottle points at the bear, who does a headstand, then at the mouse, who turns a cartwheel, and finally straight up at the sky |
| [`kaltes_buffet`](vorschau/silvester/kaltes_buffet_64x16_vorschau.gif) | New Year's Eve | cheese, cupcake, sausage and pudding shiver on the cold buffet until the mouse gives them hats and everybody dances |
| [`brezelbrille`](vorschau/silvester/brezelbrille_64x16_vorschau.gif) | New Year's Eve | the owl sees the fireworks only as a blur, a pretzel on her nose makes them sharp, until she eats one half of it |
| [`bauklotz_staunen`](vorschau/silvester/bauklotz_staunen_64x16_vorschau.gif) | New Year's Eve | with every rocket the amazed bear drops a building block from his mouth, and the mouse builds a castle out of them |
| [`mauerbluemchen`](vorschau/silvester/mauerbluemchen_64x16_vorschau.gif) | New Year's Eve | nobody dances with the wallflower, so the frog takes off his flowerpot hat, pots it and whirls away with it |
| [`katzenaugen`](vorschau/silvester/katzenaugen_64x16_vorschau.gif) | New Year's Eve | the lamp breaks in the middle of the dance, so the cat's eyes light up the dance floor like two headlights |
| [`mondschnuller`](vorschau/silvester/mondschnuller_64x16_vorschau.gif) | New Year's Eve | the little moon cries because of the rockets until the mouse floats up on a balloon and brings him a pacifier |
| [`zaunpfahl`](vorschau/weihnachten/zaunpfahl_64x16_vorschau.gif) | Christmas | A broad hint: the mouse wants a kiss under the mistletoe and waves a fence post, but the little bear just waves back until she waves half the fence |
| [`schneekoenig`](vorschau/weihnachten/schneekoenig_64x16_vorschau.gif) | Christmas | The snowman is so happy about his crown that he jumps right out of the picture, three snowballs drop back down, and each becomes a little king |
| [`baumkrone`](vorschau/weihnachten/baumkrone_64x16_vorschau.gif) | Christmas | The wind blows the king's crown onto the smallest fir tree, the big ones bow to it, and when it bows too, the crown slides back onto his head |
| [`gaensehaut`](vorschau/weihnachten/gaensehaut_64x16_vorschau.gif) | Christmas | The mouse plays the violin so beautifully that the cat and the bear get goosebumps and turn into two honking geese with cat and bear ears |
| [`schleifenfalter`](vorschau/weihnachten/schleifenfalter_64x16_vorschau.gif) | Christmas | The ribbons flutter off the presents like butterflies and settle on the Christmas tree, and the third one carries the mouse up to the top |
| [`birnenlicht`](vorschau/advent/birnenlicht_64x16_vorschau.gif) | Advent | The mouse tosses a yellow pear into the broken lamp and it glows, the cat eats it, and now his belly glows and he gets the lampshade as a hat |
| [`beine_im_bauch`](vorschau/winter/beine_im_bauch_64x16_vorschau.gif) | Winter | The stork waits so long for the bus that his legs sink into his belly, and when the bus drives past they pop out again and he runs after it |
| [`hinter_den_ohren`](vorschau/winter/hinter_den_ohren_64x16_vorschau.gif) | Winter | The elephant is still green behind the ears: behind one the freezing mouse finds a flower meadow, behind the other sits the hare in sunglasses |
| [`loch_in_den_bauch`](vorschau/winter/loch_in_den_bauch_64x16_vorschau.gif) | Winter | The mouse asks so many questions that they bore a hole in the big bear's belly, his cookie falls right through, and in the end she curls up in it to sleep |
| [`konzertfluegel`](vorschau/silvester/konzertfluegel_64x16_vorschau.gif) | New Year's Eve | The mouse plays the big white grand piano, whose lid starts to flap like a wing and carries her up among the fireworks |
| [`zwei_feste`](vorschau/silvester/zwei_feste_64x16_vorschau.gif) | New Year's Eve | The little bear runs back and forth between two New Year's parties until the wall falls over and they become one big party |
| [`zwei_linke_fuesse`](vorschau/silvester/zwei_linke_fuesse_64x16_vorschau.gif) | New Year's Eve | The bear with two left feet dances away from the mouse and out of the picture on the left, then comes back in behind her on the right |
| [`boxenstopp`](vorschau/silvester/boxenstopp_64x16_vorschau.gif) | New Year's Eve | Just before midnight the tired clock makes a pit stop, two mice change its wheels, and it races into the new year on colorful pinwheels |
| [`dicke_luft`](vorschau/silvester/dicke_luft_64x16_vorschau.gif) | New Year's Eve | The air between bear and cat is so thick that a purple block stands in the room, the mouse cuts it into cubes that burst into stars, and the two make up |
| [`stempelkater`](vorschau/weihnachten/stempelkater_64x16_vorschau.gif) | Christmas | The stamped cat: the mouse stamps a star on every parcel on the conveyor, then the sleeping cat rides under the stamp and ends up on the full sack with a star on his fur |
| [`zahnpastatube`](vorschau/advent/zahnpastatube_64x16_vorschau.gif) | Advent | The mouse jumps on the big tube and out comes a candy cane, the cat licks it, foams at the mouth and then beams with sparkling white teeth |
| [`schubladenkater`](vorschau/weihnachten/schubladenkater_64x16_vorschau.gif) | Christmas | The mouse pulls out the drawers as a staircase to reach the cookies, then the cat pops up from the bottom one and gets a cookie too |
| [`duftfahne`](vorschau/advent/duftfahne_64x16_vorschau.gif) | Advent | Follow your nose: the little bear and the mouse float along a pink ribbon of scent towards the cookies, drop into the snow when the rabbit covers the plate, and then float on |
| [`lockenwickler`](vorschau/weihnachten/lockenwickler_64x16_vorschau.gif) | Christmas | Two mice pull the curlers out of Santa's beard, every strand springs up as a curl, until one mouse sleeps in the frizzy beard like in a nest |
| [`paketschlagzeug`](vorschau/weihnachten/paketschlagzeug_64x16_vorschau.gif) | Christmas | The mouse drums on her parcels, then the biggest one drums back from inside, and out pops the little bear with two pot lids as cymbals |
| [`wolkenreibe`](vorschau/advent/wolkenreibe_64x16_vorschau.gif) | Advent | No snow for Christmas, so the mouse grates a cloud on the kitchen grater until everything is white, and the bear nurses the tiny cloud back with hot soup |
| [`kugelfaenger`](vorschau/weihnachten/kugelfaenger_64x16_vorschau.gif) | Christmas | The cat catches all the baubles the mouse throws, with ears, tail and paws, gets the star on his head and is now the Christmas tree himself |
| [`haengebruecke`](vorschau/winter/haengebruecke_64x16_vorschau.gif) | Winter | The suspension bridge sags under the little bear, so he bounces higher and higher until it flings him right next to the mouse |
| [`ufoscheibe`](vorschau/winter/ufoscheibe_64x16_vorschau.gif) | Winter | The dog brings the flying disc back every time, but the third time it is a tiny UFO with a little green fellow looking out |
| [`baerenhunger`](vorschau/winter/baerenhunger_64x16_vorschau.gif) | Winter | Bear and mouse swap plates, the little mouse devours the whole tower of pancakes until she is round as a ball, and the bear is full after one crumb |
| [`flamingotrick`](vorschau/winter/flamingotrick_64x16_vorschau.gif) | Winter | Mouse and bear stand on one leg like the flamingo, then he pulls up the other one too and floats, and when they copy him they plop into the snow |
| [`schneeschieber_streit`](vorschau/winter/schneeschieber_streit_64x16_vorschau.gif) | Winter | Cat and dog shovel their snow over the fence at each other until it sticks to the mouse and turns her into a little snowman, she sneezes and everyone laughs |
| [`igel_im_tor`](vorschau/winter/igel_im_tor_64x16_vorschau.gif) | Winter | The hedgehog in goal catches every snowball on his spines until he is so white and fluffy that a sheep falls in love with him |
| [`huepfball`](vorschau/winter/huepfball_64x16_vorschau.gif) | Winter | The space hopper goes pfft under the hedgehog and whizzes through the air with him, so the mouse rolls him a snowball that cannot burst |
| [`fotoautomat`](vorschau/silvester/fotoautomat_64x16_vorschau.gif) | New Year's Eve | First the mouse, then the cat, then the big bear squeeze into the photo booth, and the last picture shows nothing but bear belly |
| [`lautsprecher`](vorschau/silvester/lautsprecher_64x16_vorschau.gif) | New Year's Eve | The mouse squeaks into the microphone and the speaker blows the little bear away, so he secretly turns it round, and at the next song the mouse goes flying herself |
| [`raketenbeet`](vorschau/silvester/raketenbeet_64x16_vorschau.gif) | New Year's Eve | The rabbit sows and waters, little rockets grow on the stems, they bloom in the sky as giant flowers, and their sparks turn into real ones |
| [`elefantenhaus`](vorschau/silvester/elefantenhaus_64x16_vorschau.gif) | New Year's Eve | The elephant squeezes into the mouse's little house, the house grows four thick feet and a trunk and strolls off towards the fireworks |
| [`strohhalm`](vorschau/silvester/strohhalm_64x16_vorschau.gif) | New Year's Eve | The elephant sips so hard that the mouse is sucked through her straw into the empty glass, then he blows it all back and she floats on the slice of lemon |
| [`hirschkaefer`](vorschau/advent/hirschkaefer_64x16_vorschau.gif) | Advent | The reindeer is ill, so a tiny stag beetle with splendid antlers harnesses itself to the sleigh and flies Santa up among the stars |
| [`an_die_decke`](vorschau/weihnachten/an_die_decke_64x16_vorschau.gif) | Christmas | The mouse snatches the cat's cookie, he hits the ceiling with rage and sits there upside down, so the whole room simply turns until he is back on the floor |
| [`klangtreppe`](vorschau/weihnachten/klangtreppe_64x16_vorschau.gif) | Christmas | Every step up to the cookie plate rings like a little bell, and since that wakes the cat, the mouse hops him a lullaby on the stairs |
| [`bienenkerze`](vorschau/advent/bienenkerze_64x16_vorschau.gif) | Advent | Three bees build a thick wax candle, and as they have no light for it, a firefly sits down on the wick as the flame |
| [`zwei_schornsteine`](vorschau/advent/zwei_schornsteine_64x16_vorschau.gif) | Advent | Santa jumps into one chimney and pops out of the other again and again, until the mouse puts a pan lid on it |
| [`schaefchen_trocken`](vorschau/winter/schaefchen_trocken_64x16_vorschau.gif) | Winter | The mouse brings her wet sheep in from the rain, where they fluff up so much that she is pushed out herself, until the last one pulls her into its wool |
| [`seifenrennen`](vorschau/winter/seifenrennen_64x16_vorschau.gif) | Winter | The cat roars off in his racing car, but the mouse catches up on her bar of soap, he spins on the trail of suds, and she wins |
| [`lichtschalter`](vorschau/winter/lichtschalter_64x16_vorschau.gif) | Winter | The hare switches the day on and the bear switches it off again, so the mouse pushes the big switch to the middle, and it becomes sunset |
| [`jahresring`](vorschau/silvester/jahresring_64x16_vorschau.gif) | New Year's Eve | At midnight the moon throws the old tree its new annual ring, and the tree spins it around its trunk like a hula hoop |
| [`spiegelei`](vorschau/silvester/spiegelei_64x16_vorschau.gif) | New Year's Eve | The little egg looks into the mirror and a fried egg sticks its tongue out, so it flees under the hen and comes back as a chick |
| [`floetenzauber`](vorschau/silvester/floetenzauber_64x16_vorschau.gif) | New Year's Eve | To the mouse's flute first the snake in the basket dances, then the cat's tail and the bear's scarf, and finally even the rockets wriggle along |
| [`anspitzer`](vorschau/advent/anspitzer_64x16_vorschau.gif) | Advent | The fir is quite blunt at the top, so the little bear puts it into a giant pencil sharpener until the star sits right on its tip |
| [`unter_dem_teppich`](vorschau/weihnachten/unter_dem_teppich_64x16_vorschau.gif) | Christmas | The mouse simply sweeps needles and baubles under the rug until the bump moves and the tomcat sits up, decorated like a Christmas tree |
| [`hase_im_pfeffer`](vorschau/advent/hase_im_pfeffer_64x16_vorschau.gif) | Advent | The mouse grinds pepper for the gingerbread, the hare pops out of the heap, one after another they sneeze, and the bear sneezes it all away |
| [`pralinenmaus`](vorschau/weihnachten/pralinenmaus_64x16_vorschau.gif) | Christmas | The tomcat snacks his way through a box of chocolates, and the last one blinks and gives him a kiss |
| [`zuckerseilbahn`](vorschau/weihnachten/zuckerseilbahn_64x16_vorschau.gif) | Christmas | The mouse zips along the fairy lights on her candy cane to the plate of cookies, but under the tomcat they sag right down to the floor |
| [`baumkuchen`](vorschau/advent/baumkuchen_64x16_vorschau.gif) | Advent | The giant fir has a trunk of tree cake, mouse and bear munch ring after ring until a small tree is left to decorate |
| [`kartonreise`](vorschau/weihnachten/kartonreise_64x16_vorschau.gif) | Christmas | Mouse and bear sit in an empty box and travel across the sea and through space until the fat tomcat wants to come along too |
| [`buegeleisen`](vorschau/winter/buegeleisen_64x16_vorschau.gif) | Winter | The mouse irons the bumpy snowy meadow flat, and the mole's crumpled scarf as well |
| [`von_allein`](vorschau/winter/von_allein_64x16_vorschau.gif) | Winter | Two snowballs roll into the valley and hop on top of each other, the raven lets go of his carrot, and there stands a snowman nobody built |
| [`sonne_im_sack`](vorschau/winter/sonne_im_sack_64x16_vorschau.gif) | Winter | The mouse fills a sack with sunshine and carries it into the pitch-dark cave to the little bear |
| [`nebelsuppe`](vorschau/winter/nebelsuppe_64x16_vorschau.gif) | Winter | The fog is as thick as soup, so the bear simply spoons it up until firs, house and mouse are back |
| [`flockenspinne`](vorschau/winter/flockenspinne_64x16_vorschau.gif) | Winter | It will not snow, so the spider weaves big snowflakes until the meadow is white, and the last one becomes the mouse's bonnet |
| [`katzensprung`](vorschau/winter/katzensprung_64x16_vorschau.gif) | Winter | The mouse trudges over the mountains with her cake, but for the tomcat it is just one leap |
| [`spechtschlag`](vorschau/silvester/spechtschlag_64x16_vorschau.gif) | New Year's Eve | At midnight the bell loses its clapper, so the woodpecker hammers out the twelve strokes with his beak |
| [`lichterschiffe`](vorschau/silvester/lichterschiffe_64x16_vorschau.gif) | New Year's Eve | Three paper boats with lights drift down the dark river, the mouse's boat sinks, and the frog carries it on on his head |
| [`himmelswatte`](vorschau/silvester/himmelswatte_64x16_vorschau.gif) | New Year's Eve | The mouse spins the coloured smoke of the fireworks into candyfloss, and now their tummies sparkle |
| [`sternenstreuer`](vorschau/silvester/sternenstreuer_64x16_vorschau.gif) | New Year's Eve | The lid falls off the little bear's star shaker, the mouse blows the heap apart, and it becomes the Milky Way |
| [`zwoelf_kueken`](vorschau/silvester/zwoelf_kueken_64x16_vorschau.gif) | New Year's Eve | With every stroke of the bell a chick hatches, only the twelfth keeps everyone waiting and turns up in a party hat |
| [`gurkenglas`](vorschau/weihnachten/gurkenglas_64x16_vorschau.gif) | Christmas | Bear and elephant cannot open the pickle jar, the mouse taps it once, and the lid lands on the bear's head |
| [`tannenruecken`](vorschau/advent/tannenruecken_64x16_vorschau.gif) | Advent | The mouse decorates five firs on a snowy hill until it wakes up, for it is a dragon and the firs are its spikes |
| [`nudelkuss`](vorschau/weihnachten/nudelkuss_64x16_vorschau.gif) | Christmas | Two mice slurp away at the same mountain of spaghetti until a single noodle is left and they kiss |
| [`himmelsleiter`](vorschau/advent/himmelsleiter_64x16_vorschau.gif) | Advent | The mouse carries the fallen star back to the sky along the beam of a big lamp and slides down again on its golden light |
| [`schubkarre`](vorschau/advent/schubkarre_64x16_vorschau.gif) | Advent | The gnome pushes the present until he drops, then a bear climbs out of it and pushes him instead |
| [`geheimpost`](vorschau/advent/geheimpost_64x16_vorschau.gif) | Advent | The card is completely blank until the mouse holds her lantern behind it and the secret picture with the heart appears |
| [`lamettadusche`](vorschau/weihnachten/lamettadusche_64x16_vorschau.gif) | Christmas | The mouse tips tinsel into the shower pipe, and the bear under the shower turns into a glittering Christmas bear |
| [`rueckenkratzer`](vorschau/weihnachten/rueckenkratzer_64x16_vorschau.gif) | Christmas | The bear scratches his back on the Christmas tree, and afterwards all the baubles hang on him |
| [`engelsgeduld`](vorschau/weihnachten/engelsgeduld_64x16_vorschau.gif) | Christmas | Three times the angel hangs the bauble back up, then ties it to the tomcat's own tail |
| [`eigenfang`](vorschau/winter/eigenfang_64x16_vorschau.gif) | Winter | The fish hooks the penguin's own scarf from behind, and the penguin catches himself |
| [`starke_maus`](vorschau/winter/starke_maus_64x16_vorschau.gif) | Winter | The mouse pulls the elephant's sledge and never notices that he is secretly pushing with his trunk |
| [`huerdenlauf`](vorschau/winter/huerdenlauf_64x16_vorschau.gif) | Winter | The hare jumps every hurdle until he gets stuck on the last one, the mouse simply runs underneath and wins |
| [`letzte_flocke`](vorschau/winter/letzte_flocke_64x16_vorschau.gif) | Winter | The bench holds pig, bear and elephant, but one single snowflake is too much |
| [`kopf_im_wind`](vorschau/winter/kopf_im_wind_64x16_vorschau.gif) | Winter | The dog sticks his head out of the car roof until it is one big snowball, then shakes it all onto the tomcat |
| [`halber_schlitten`](vorschau/winter/halber_schlitten_64x16_vorschau.gif) | Winter | Mouse and bear each have only half a sledge, together they whizz down the slope |
| [`nachtkoenigin`](vorschau/silvester/nachtkoenigin_64x16_vorschau.gif) | New Year's Eve | Everyone waits for the cactus to bloom and falls asleep, at midnight it opens and sprays golden sparks |
| [`schwein_gehabt`](vorschau/silvester/schwein_gehabt_64x16_vorschau.gif) | New Year's Eve | Snow and snowballs only just miss the pig, and in the end it rains gold exactly where it stands |
| [`kaugummimond`](vorschau/silvester/kaugummimond_64x16_vorschau.gif) | New Year's Eve | The mouse floats up to the moon on her bubble gum, it pops, and now the moon blows a much bigger one |
| [`elefantensprung`](vorschau/silvester/elefantensprung_64x16_vorschau.gif) | New Year's Eve | At midnight the elephant jumps too, and when he lands the others fly up among the rockets |
| [`sternentaxi`](vorschau/silvester/sternentaxi_64x16_vorschau.gif) | New Year's Eve | A shooting star gives mouse, hare and bear a lift to the party on its tail |
| [`haus_vom_nikolaus`](vorschau/advent/haus_vom_nikolaus_64x16_vorschau.gif) | Advent | A little star draws the house of Saint Nicholas in eight strokes for the mouse, the light goes on, and out he comes with a present |
| [`tangram`](vorschau/weihnachten/tangram_64x16_vorschau.gif) | Christmas | From four tiles the mouse lays a fish for the bear, then a sailing boat, and at last the Christmas tree he wished for |
| [`klecksbild`](vorschau/weihnachten/klecksbild_64x16_vorschau.gif) | Christmas | The bear spills paint on his Christmas card, the mouse folds it, stamps on it, and the blot becomes a Christmas tree |
| [`rechenrahmen`](vorschau/weihnachten/rechenrahmen_64x16_vorschau.gif) | Christmas | The bear struggles with the abacus, the mouse pushes the beads to the middle, and they make a Christmas tree |
| [`paternoster`](vorschau/weihnachten/paternoster_64x16_vorschau.gif) | Christmas | Mouse, bare fir and an old man in pyjamas ride up on the left and come down on the right with a hat, with decorations and as Santa |
| [`naehmaschine`](vorschau/advent/naehmaschine_64x16_vorschau.gif) | Advent | The mouse sews stars onto a blue cloth, the bear throws it over the empty sky, and a golden button becomes the moon |
| [`lichterranke`](vorschau/weihnachten/lichterranke_64x16_vorschau.gif) | Christmas | The mouse plants and waters a little bulb, and a vine full of lights grows around the bare tree up to the star |
| [`rollo`](vorschau/weihnachten/rollo_64x16_vorschau.gif) | Christmas | The bear raises the blind and is startled by a squashed red nose, the second time the reindeer is already behind him with a present |
| [`zauberstrumpf`](vorschau/weihnachten/zauberstrumpf_64x16_vorschau.gif) | Christmas | The bear reaches into the left stocking, his paw comes out of the right one and steals the mouse's cookie, the second time she gives it a present |
| [`haferflocken`](vorschau/advent/haferflocken_64x16_vorschau.gif) | Advent | The reindeer likes the snow so much that it grows perfectly round, because up on the cloud the mouse is pouring out oat flakes |
| [`windsack`](vorschau/winter/windsack_64x16_vorschau.gif) | Winter | The mouse sleeps in the windsock, the wind blows her right through into a snowdrift, and she climbs straight back in |
| [`spatzenpulli`](vorschau/winter/spatzenpulli_64x16_vorschau.gif) | Winter | The freezing bear gets a jumper made of colourful birds that tickles so much he has to laugh |
| [`bauchklatscher`](vorschau/winter/bauchklatscher_64x16_vorschau.gif) | Winter | Two penguins dive neatly into the ice hole, then comes the elephant, and afterwards the hole is empty and a fish wriggles on his head |
| [`flockenwaage`](vorschau/winter/flockenwaage_64x16_vorschau.gif) | Winter | The little elephant waits on the seesaw until so many snowflakes lie on the other side that they lift him up |
| [`wattepusten`](vorschau/winter/wattepusten_64x16_vorschau.gif) | Winter | In the cotton-blowing game the bear breathes in too deeply, the cotton sticks to his chin, the red hat lands on his head, and he looks like Santa |
| [`stiefelauto`](vorschau/winter/stiefelauto_64x16_vorschau.gif) | Winter | The little car is stuck in the snow, the mouse puts red boots on it, and off it stomps and hops |
| [`mondwechsel`](vorschau/silvester/mondwechsel_64x16_vorschau.gif) | New Year's Eve | The elephant lifts the mouse up, she unscrews the old flickering moon and screws in a brand-new one |
| [`kaffeemuehle`](vorschau/silvester/kaffeemuehle_64x16_vorschau.gif) | New Year's Eve | Three old stars go into the coffee mill, the bear turns the crank, and the mouse blows the coloured dust into the sky as fireworks |
| [`maisharmonika`](vorschau/silvester/maisharmonika_64x16_vorschau.gif) | New Year's Eve | The mouse nibbles along a corn cob as if it were a mouth organ, bear and hare dance, and popcorn blossoms in the sky |
| [`erste_seite`](vorschau/silvester/erste_seite_64x16_vorschau.gif) | New Year's Eve | The old book is full, in the new one all pages are blank until the mouse walks across with coloured paws and they turn into fireworks |
| [`pinselschwanz`](vorschau/silvester/pinselschwanz_64x16_vorschau.gif) | New Year's Eve | The cat waits for the fireworks and does not notice that he is painting them onto the sky behind him with his tail |
| [`kaugummiautomat`](vorschau/silvester/kaugummiautomat_64x16_vorschau.gif) | New Year's Eve | Two balls from the gumball machine burst as fireworks, the third rises, opens its eyes and is the moon |
| [`eimerkette`](vorschau/silvester/eimerkette_64x16_vorschau.gif) | New Year's Eve | The stars have fallen from the sky, and a bucket chain passes them to the elephant, who flings them back up |
| [`lavalampe`](vorschau/silvester/lavalampe_64x16_vorschau.gif) | New Year's Eve | The cat sleepily watches the bubbles in the lamp, then the mouse jumps on the button, and they float out and turn into fireworks |
| [`laterne_geht_mit`](vorschau/advent/laterne_geht_mit_64x16_vorschau.gif) | Advent | The mouse is too scared to walk home in the dark, so the street lamp pulls its foot out of the snow and hops along beside her, lighting the way to her door |
| [`waeschespinne`](vorschau/weihnachten/waeschespinne_64x16_vorschau.gif) | Christmas | The mouse has nowhere to hang her wet socks until a spider comes down, takes one sock on each leg and spins like a rotary clothes dryer |
| [`sternenangst`](vorschau/advent/sternenangst_64x16_vorschau.gif) | Advent | The little star is afraid of the dark until it opens one eye and finds it is glowing itself, and its light reaches the mouse, the hare and the bear |
| [`strampelbaum`](vorschau/weihnachten/strampelbaum_64x16_vorschau.gif) | Christmas | The Christmas tree only shines while the little bear is pedalling, and when he falls asleep the mouse dangles a pot of honey in front of his nose |
| [`kaese_mit_hunger`](vorschau/weihnachten/kaese_mit_hunger_64x16_vorschau.gif) | Christmas | The mouse cuts a slice from the round cheese, which now has a mouth, rolls off and gobbles up all the cookies until she pushes the slice back in |
| [`schnappblume`](vorschau/weihnachten/schnappblume_64x16_vorschau.gif) | Christmas | The hungry potted flower snaps up all the baubles and the star from the Christmas tree, then rumbles and grows into a decorated tree itself |
| [`kassenzebra`](vorschau/advent/kassenzebra_64x16_vorschau.gif) | Advent | Parcel, bauble and candy cane beep their way along the checkout belt, but the striped zebra drives the scanner mad and it spits out stars |
| [`flockenbesuch`](vorschau/weihnachten/flockenbesuch_64x16_vorschau.gif) | Christmas | A little snowflake comes in to see the Christmas tree and starts to melt in the warm room, so the mouse quickly carries it back out into the cold |
| [`fuenfte_zacke`](vorschau/advent/fuenfte_zacke_64x16_vorschau.gif) | Advent | The star in the snow has lost a point; it shakes off a carrot and a fir twig, but the mouse's wedge of cheese fits perfectly and it rises back into the sky |
| [`mauseloch`](vorschau/weihnachten/mauseloch_64x16_vorschau.gif) | Christmas | Santa does not fit into the mouse hole, so a giant hand reaches in through the little door, sets down a parcel for the sleeping mouse and waves |
| [`wettergrenze`](vorschau/winter/wettergrenze_64x16_vorschau.gif) | Winter | Hot summer with the mouse on the left, deep winter with the penguin on the right; they meet at the border and a rainbow rises above them |
| [`eckige_raeder`](vorschau/winter/eckige_raeder_64x16_vorschau.gif) | Winter | The mouse's little cart bumps along on ice-cube wheels until every corner has chipped off, and then she whizzes away on round ones |
| [`schlittschuhpaar`](vorschau/winter/schlittschuhpaar_64x16_vorschau.gif) | Winter | Two flamingos quarrel over a single pair of skates until they remember that they stand on one leg anyway, and each of them takes one |
| [`luftmatratze`](vorschau/winter/luftmatratze_64x16_vorschau.gif) | Winter | The mouse pulls the plug from the air bed, and the bear in sunglasses whizzes across the sky on it until he lands in a heap of snow |
| [`wolkenhund`](vorschau/winter/wolkenhund_64x16_vorschau.gif) | Winter | The mouse whistles and the little cloud turns into a dog that fetches the stick from the air, shakes snow from its coat and falls asleep as the white mountain top |
| [`falsch_gelandet`](vorschau/winter/falsch_gelandet_64x16_vorschau.gif) | Winter | The snowman jumps off the ski ramp, comes apart into three balls in mid-air and lands upside down, and the penguins still award him full marks |
| [`schmales_bild`](vorschau/silvester/schmales_bild_64x16_vorschau.gif) | New Year's Eve | Two shy bears stand far apart until the picture itself grows narrower and pushes them together, and after the kiss it opens up again with fireworks |
| [`klangsaeulen`](vorschau/silvester/klangsaeulen_64x16_vorschau.gif) | New Year's Eve | Coloured bars bounce to the music and toss three mice into the air, and on the last big note each of them grabs a star from the sky |
| [`ampelfeuerwerk`](vorschau/silvester/ampelfeuerwerk_64x16_vorschau.gif) | New Year's Eve | The bear waits at the red light on New Year's Eve until the three lights hop out and burst as fireworks, and three little birds move into the traffic light |
| [`bommelraketen`](vorschau/silvester/bommelraketen_64x16_vorschau.gif) | New Year's Eve | Threads whizz up from three balls of wool and quietly burst into fluffy pompoms that float down onto the hats of the mouse, the penguin and the bear |
| [`bonbonlicht`](vorschau/silvester/bonbonlicht_64x16_vorschau.gif) | New Year's Eve | The mouse holds coloured sweet wrappers in front of the lamp until the wall glows red, green and blue, and the bear and the hare dance as if at a disco |
| [`raketenpaar`](vorschau/silvester/raketenpaar_64x16_vorschau.gif) | New Year's Eve | Two rockets in love take off together, dance around each other and paint one single big heart across the sky |
| [`zuckergleis`](vorschau/weihnachten/zuckergleis_64x16_vorschau.gif) | Christmas | The rails end in front of the little engine, so the mouse lays one candy cane after another under its wheels at the very last moment, all the way to the Christmas tree |
| [`karton_im_karton`](vorschau/weihnachten/karton_im_karton_64x16_vorschau.gif) | Christmas | Inside the big parcel is a smaller one and in that a smaller one still, and out of the tiniest jumps the mouse with a bow on her head, right to the bear |
| [`lichterlasso`](vorschau/advent/lichterlasso_64x16_vorschau.gif) | Advent | The mouse swings the string of lights like a lasso around the treetop and runs round and round the fir until it glows from top to bottom |
| [`tuerchenpaket`](vorschau/weihnachten/tuerchenpaket_64x16_vorschau.gif) | Christmas | The cat pulls a parcel out of the tiny door, it stretches like rubber, and pop, it is bigger than he is |
| [`abgeschleppt`](vorschau/advent/abgeschleppt_64x16_vorschau.gif) | Advent | The tow truck wants to pull the sleigh out of the no-stopping zone, but the reindeer wakes up and flies off with the truck dangling behind |
| [`rutschstange`](vorschau/advent/rutschstange_64x16_vorschau.gif) | Advent | The red light flashes, three mice slide down the pole into the fire engine and bring the Christmas tree its star |
| [`dachbaum`](vorschau/advent/dachbaum_64x16_vorschau.gif) | Advent | The little tree in the mouse's house grows and grows until it wears the whole roof on its top like a hat |
| [`mehlgespenst`](vorschau/weihnachten/mehlgespenst_64x16_vorschau.gif) | Christmas | The bag of flour falls on the mouse's head and the cat takes her for a ghost, then she sneezes, and now he is the white one |
| [`garderobenhirsch`](vorschau/advent/garderobenhirsch_64x16_vorschau.gif) | Advent | The guests take the reindeer in the hall for a coat rack and toss it their hat, cap and scarf, and it strolls off with the lot |
| [`atembilder`](vorschau/winter/atembilder_64x16_vorschau.gif) | Winter | In the cold the mouse breathes a cheese, the hare a carrot and the cat a mouse, so he quickly breathes a heart as well |
| [`heizpilz`](vorschau/winter/heizpilz_64x16_vorschau.gif) | Winter | The mouse knocks on the big red mushroom, it starts to glow and thaws the meadow, and everyone warms up at their patio heater |
| [`hosenschlitten`](vorschau/winter/hosenschlitten_64x16_vorschau.gif) | Winter | The trousers on the line are frozen stiff, so the mouse uses them as a sledge |
| [`glockenbluemchen`](vorschau/winter/glockenbluemchen_64x16_vorschau.gif) | Winter | The snowdrop really rings, and bear, hedgehog and hare peep out from under their lids of snow, for spring is coming |
| [`eisblume_verschenkt`](vorschau/winter/eisblume_verschenkt_64x16_vorschau.gif) | Winter | The mouse gives the bear an ice flower, it melts in his paws, and from the drop in the flowerpot grows a real one |
| [`fruehes_winterfell`](vorschau/winter/fruehes_winterfell_64x16_vorschau.gif) | Winter | The hare has his white winter coat too early and hides from the fox as a ball among the sheep until it finally snows |
| [`abrissball`](vorschau/silvester/abrissball_64x16_vorschau.gif) | New Year's Eve | Everyone ducks from the big grey ball on the crane, then the lights go on and it is a disco ball |
| [`sardinenfest`](vorschau/silvester/sardinenfest_64x16_vorschau.gif) | New Year's Eve | The hungry cat rolls open the tin of fish, but inside four fish are celebrating New Year's Eve and give him a party hat |
| [`zettfeuerwerk`](vorschau/silvester/zettfeuerwerk_64x16_vorschau.gif) | New Year's Eve | The bear sleeps through New Year's Eve, but every Z he snores bursts into fireworks at midnight |
| [`mondschnur`](vorschau/silvester/mondschnur_64x16_vorschau.gif) | New Year's Eve | The moon is too bright for the fireworks, so the mouse pulls its cord, click, and it is off |
| [`waschstrasse`](vorschau/silvester/waschstrasse_64x16_vorschau.gif) | New Year's Eve | The elephant comes sparkling clean out of the car wash, then sneezes one more load of confetti from his trunk |
| [`vierundzwanzig`](vorschau/advent/vierundzwanzig_64x16_vorschau.gif) | Advent | The mouse knocks on the door with the number 24, and the 2 turns into a swan and the 4 into a sailing boat that carry her across the lake at night |
| [`faltschlitten`](vorschau/advent/faltschlitten_64x16_vorschau.gif) | Advent | The parking space is too small, so Santa folds his sleigh smaller and smaller and puts it in his pocket |
| [`kreuz_und_kringel`](vorschau/weihnachten/kreuz_und_kringel_64x16_vorschau.gif) | Christmas | Cat and mouse play noughts and crosses, and because the cat has almost won, the mouse simply eats one of his noughts |
| [`leuchtkirsche`](vorschau/weihnachten/leuchtkirsche_64x16_vorschau.gif) | Christmas | The mouse nibbles one cherry after another off the festive cake, but the last one is stuck, because it is the reindeer's nose |
| [`wasserski`](vorschau/winter/wasserski_64x16_vorschau.gif) | Winter | The whale pulls the penguin on water skis through the waves, leaps high into the air, and the penguin lands on his back |
| [`handtuchscholle`](vorschau/winter/handtuchscholle_64x16_vorschau.gif) | Winter | Three penguins reserve the ice floe with towels, then the walrus lies down on it, so now the towels simply go on top of the walrus |
| [`sturmfahne`](vorschau/winter/sturmfahne_64x16_vorschau.gif) | Winter | In the storm bear, hare and mouse flutter sideways from the lamp post, while the snail calmly crawls against the wind below |
| [`baerentausch`](vorschau/winter/baerentausch_64x16_vorschau.gif) | Winter | The brown bear rolls himself white, the polar bear bathes himself brown in cocoa, then both shake themselves, and now both have patches |
| [`muetzenberge`](vorschau/winter/muetzenberge_64x16_vorschau.gif) | Winter | The mouse climbs red mountains with white peaks, then they rise, and they are the hats of three giant gnomes |
| [`mauszeiger`](vorschau/silvester/mauszeiger_64x16_vorschau.gif) | New Year's Eve | Just before midnight the hand falls off the big clock, so the mouse stretches out and points to twelve herself |
| [`eckiges_feuerwerk`](vorschau/silvester/eckiges_feuerwerk_64x16_vorschau.gif) | New Year's Eve | The mouse launches a round firework, the little alien a square one, and together they make the most beautiful of all |
| [`dachschuettler`](vorschau/silvester/dachschuettler_64x16_vorschau.gif) | New Year's Eve | With each stroke of the bell the snow slides off a colourful roof, and under the last white heap sits the bear |
| [`nullenauto`](vorschau/silvester/nullenauto_64x16_vorschau.gif) | New Year's Eve | At midnight the four zeros roll out of the digital clock, the mouse whistles them back and turns them into wheels for her car |
| [`malbuch`](vorschau/silvester/malbuch_64x16_vorschau.gif) | New Year's Eve | In the colouring book New Year's Eve is still colourless, the mouse colours in the fireworks and the bear, and he paints her a big red heart in return |
| [`achtmann`](vorschau/advent/achtmann_64x16_vorschau.gif) | Advent | The big 8 hops off its calendar door into the snow and gets snowed in, the mouse throws it a carrot and a hat, and the eight has become a snowman |
| [`pfeilbaum`](vorschau/advent/pfeilbaum_64x16_vorschau.gif) | Advent | The mouse follows three green arrows and finds nothing at the end, then the arrows turn upwards, stack up and are the Christmas tree |
| [`neunballon`](vorschau/advent/neunballon_64x16_vorschau.gif) | Advent | The giant Christmas tree has no star, so the mouse pulls at the big 9, which turns into a blue balloon and carries her up to the very top |
| [`kranzlenkrad`](vorschau/advent/kranzlenkrad_64x16_vorschau.gif) | Advent | The mouse turns the door wreath like a steering wheel and the whole house drives off until it stands next to the bear's house |
| [`bartpiste`](vorschau/weihnachten/bartpiste_64x16_vorschau.gif) | Christmas | The mouse sledges down a steep white mountain, which from afar turns out to be the long beard of the sleeping Santa |
| [`apfelstern`](vorschau/weihnachten/apfelstern_64x16_vorschau.gif) | Christmas | The mouse jumps on the apple, it splits in two, there is a star in each half, and one of them flies to the top of the Christmas tree |
| [`stangenherz`](vorschau/weihnachten/stangenherz_64x16_vorschau.gif) | Christmas | Tomcat and mouse push their candy canes together, the canes lean towards each other and become a big red and white heart |
| [`sternenkiste`](vorschau/weihnachten/sternenkiste_64x16_vorschau.gif) | Christmas | Too many clouds to see a single star, so the tomcat pokes holes into a cardboard box, and inside mouse and little bear have a starry sky of their own |
| [`zackenwald`](vorschau/winter/zackenwald_64x16_vorschau.gif) | Winter | The mouse strolls through a little fir wood, then the snow slides off and the firs are the spikes on the back of a sleeping dragon |
| [`schneerechnung`](vorschau/winter/schneerechnung_64x16_vorschau.gif) | Winter | Big ball plus small ball plus carrot equals snowman, and snowman plus snow-woman equals one big heart |
| [`sonnenball`](vorschau/winter/sonnenball_64x16_vorschau.gif) | Winter | The seal catches the setting sun on its nose and nudges it back into the sky, until the sun is tired and the moon plops onto its nose |
| [`alle_gleich_gross`](vorschau/winter/alle_gleich_gross_64x16_vorschau.gif) | Winter | Four heads look out of the snow at the same height, but when it melts, the penguin is standing on a stool and the mouse on a wobbly tower of parcels |
| [`pinguinstoss`](vorschau/winter/pinguinstoss_64x16_vorschau.gif) | Winter | The penguins keep bumping each other to and fro on the ice until the fat bear comes sliding in and sends them all flying at once |
| [`wolkenwaesche`](vorschau/winter/wolkenwaesche_64x16_vorschau.gif) | Winter | The dirty grey cloud goes into the washing machine, floats out sparkling white, and now it snows until everything is white |
| [`eins_hebt_ab`](vorschau/silvester/eins_hebt_ab_64x16_vorschau.gif) | New Year's Eve | The digits hop in, 3, 2 and 1, the one lifts off like a rocket and bursts into a giant colourful zero in the sky |
| [`nachtloecher`](vorschau/silvester/nachtloecher_64x16_vorschau.gif) | New Year's Eve | Every rocket punches a round hole into the night with bright day behind it, until the whole night has burst away and the New Year's sun is shining |
| [`ladebalken`](vorschau/silvester/ladebalken_64x16_vorschau.gif) | New Year's Eve | The new year is loading but the last block stays empty, so the mouse squeezes into the gap herself, and the full bar goes up as fireworks |
| [`herzklee`](vorschau/silvester/herzklee_64x16_vorschau.gif) | New Year's Eve | Four friends each have a green heart, and together the hearts become a giant four-leaf clover |
| [`ziffernwalzer`](vorschau/silvester/ziffernwalzer_64x16_vorschau.gif) | New Year's Eve | At midnight the 1 and the 2 jump off the clock and waltz, and afterwards they stand the wrong way round and the clock shows 21 |
| [`zischballon`](vorschau/silvester/zischballon_64x16_vorschau.gif) | New Year's Eve | The mouse's balloon whizzes off in loops, the bear blows up a giant one, forgets to let go and whizzes through the night himself |
| [`huetchenstart`](vorschau/silvester/huetchenstart_64x16_vorschau.gif) | New Year's Eve | At midnight the party hats lift off like rockets, two burst into colour, and the third one lands on the moon's head |
| [`troetenhaus`](vorschau/silvester/troetenhaus_64x16_vorschau.gif) | New Year's Eve | The quiet house opens its window eyes, a long striped party blower unrolls from its door, the chimney spits confetti, and the mouse toots back with a tiny one |
| [`vierstuhl`](vorschau/advent/vierstuhl_64x16_vorschau.gif) | Advent | The big 4 from the calendar door lands upside down and becomes a chair for the freezing bear |
| [`zehnerkranz`](vorschau/advent/zehnerkranz_64x16_vorschau.gif) | Advent | The 0 turns into an Advent wreath and the 1 into the candle inside it |
| [`nasensonne`](vorschau/advent/nasensonne_64x16_vorschau.gif) | Advent | Something red rises behind the hill, but it is the reindeer's nose and not the sun |
| [`dreikamel`](vorschau/weihnachten/dreikamel_64x16_vorschau.gif) | Christmas | The 3 tips off the door, becomes a camel, and the mouse rides it to the manger |
| [`linienbaum`](vorschau/weihnachten/linienbaum_64x16_vorschau.gif) | Christmas | The mouse follows a pencil line until it becomes a Christmas tree |
| [`blinzelduell`](vorschau/winter/blinzelduell_64x16_vorschau.gif) | Winter | Owl and cat hold a staring contest, but the owl has been asleep all along |
| [`aneinander_vorbei`](vorschau/winter/aneinander_vorbei_64x16_vorschau.gif) | Winter | Two mice set out to visit each other, one over the hill and one through the tunnel below |
| [`dackelkloetze`](vorschau/winter/dackelkloetze_64x16_vorschau.gif) | Winter | Three mixed-up blocks form a dachshund that jumps out of the picture |
| [`sprechblasen`](vorschau/winter/sprechblasen_64x16_vorschau.gif) | Winter | Mouse and bear talk at once until their bubbles burst and each has half a heart left |
| [`noch_einer`](vorschau/winter/noch_einer_64x16_vorschau.gif) | Winter | Three fit on the ice floe, but the tiny mouse sinks it |
| [`mondohren`](vorschau/silvester/mondohren_64x16_vorschau.gif) | New Year's Eve | Fireworks give the moon mouse ears, cat ears and rabbit ears |
| [`zwei_schwaene`](vorschau/advent/zwei_schwaene_64x16_vorschau.gif) | Advent | The 22 hops off the calendar door into the water, the twos become two swans, and their necks frame a heart |
| [`siebenrutsche`](vorschau/advent/siebenrutsche_64x16_vorschau.gif) | Advent | The 7 tips off its door and becomes a slide, and after the little bear has had his turn it is a 1 |
| [`achterbahn`](vorschau/advent/achterbahn_64x16_vorschau.gif) | Advent | The 8 lies down and becomes a race track with two loops, and one car lets the other go first at the crossing |
| [`tuer_in_tuer`](vorschau/advent/tuer_in_tuer_64x16_vorschau.gif) | Advent | Behind every little door there is a smaller one, and a big green eye looks out of the last |
| [`ausgelaufen`](vorschau/advent/ausgelaufen_64x16_vorschau.gif) | Advent | A star, a fir and a bauble fill up with colour, but the bauble has a hole in it |
| [`tonbalken`](vorschau/weihnachten/tonbalken_64x16_vorschau.gif) | Christmas | The coloured bars of the music bounce to the beat and end up as a Christmas tree |
| [`plus_und_mal`](vorschau/weihnachten/plus_und_mal_64x16_vorschau.gif) | Christmas | The plus and the times sign quarrel over the treetop and together become a star |
| [`farbkuss`](vorschau/weihnachten/farbkuss_64x16_vorschau.gif) | Christmas | A blue and a yellow blob hug and become a green Christmas tree, and the red one bursts into baubles |
| [`klammergesicht`](vorschau/winter/klammergesicht_64x16_vorschau.gif) | Winter | Two dots, a dash and a bracket make a sad face until the mouse turns the bracket around |
| [`alleskoenner`](vorschau/winter/alleskoenner_64x16_vorschau.gif) | Winter | One red bowl is first a roof, then an umbrella and finally a boat |
| [`eiswuerfel`](vorschau/winter/eiswuerfel_64x16_vorschau.gif) | Winter | The bear carves a huge block of ice until only one cube is left for the mouse's drink |
| [`grosse_kloetze`](vorschau/winter/grosse_kloetze_64x16_vorschau.gif) | Winter | A picture of huge blocks gets sharper with every hop of the mouse until the cat looks out |
| [`mondrutsche`](vorschau/winter/mondrutsche_64x16_vorschau.gif) | Winter | The mouse climbs higher than the moon and whizzes down the longest slide in the world into a pudding |
| [`treffer`](vorschau/winter/treffer_64x16_vorschau.gif) | Winter | A snowball splats right onto our screen, and the mouse wipes herself a peephole |
| [`drei_geht`](vorschau/silvester/drei_geht_64x16_vorschau.gif) | New Year's Eve | At midnight the 3 of the 31 puts on its hat and leaves, and what remains is 1 January |
| [`zwei_uhren`](vorschau/silvester/zwei_uhren_64x16_vorschau.gif) | New Year's Eve | One clock celebrates far too early, shyly turns back and waits for the other |
| [`zwei_lichter`](vorschau/silvester/zwei_lichter_64x16_vorschau.gif) | New Year's Eve | Two lights come out of the dark like giant eyes, and they are two mice with lanterns |
| [`schwanenei`](vorschau/advent/schwanenei_64x16_vorschau.gif) | Advent | The 20 on the calendar door becomes a swan and an egg, and out hatches a tiny 2 that turns into a little swan |
| [`vierzehn_auf_see`](vorschau/advent/vierzehn_auf_see_64x16_vorschau.gif) | Advent | The 4 becomes a sailing boat that loses its way in the dark until the 1 lights up as a lighthouse |
| [`elferleiter`](vorschau/advent/elferleiter_64x16_vorschau.gif) | Advent | The two ones of the 11 form a ladder so that the mouse can put the star on the Christmas tree |
| [`geteiltes_licht`](vorschau/advent/geteiltes_licht_64x16_vorschau.gif) | Advent | A single little flame hops across four sad candles until they share it with a kiss and all of them shine |
| [`balkenhaus`](vorschau/advent/balkenhaus_64x16_vorschau.gif) | Advent | The mouse pulls bar after bar out of the 8 and builds a house with them until only a 1 is left |
| [`dreizehnfalter`](vorschau/advent/dreizehnfalter_64x16_vorschau.gif) | Advent | The 13 turns into a butterfly in the middle of winter, and the mouse gives it her scarf |
| [`fuenf_im_spiegel`](vorschau/weihnachten/fuenf_im_spiegel_64x16_vorschau.gif) | Christmas | The 5 sees a 2 in the mirror, it steps out, and together they make 25 |
| [`sternampel`](vorschau/weihnachten/sternampel_64x16_vorschau.gif) | Christmas | The star turns into a traffic light, and the three kings wait until the duck family has crossed the path |
| [`kuckuck_da`](vorschau/weihnachten/kuckuck_da_64x16_vorschau.gif) | Christmas | The big bear plays peekaboo behind his paws, and in the end the mouse sits on his nose |
| [`hochhausbaum`](vorschau/weihnachten/hochhausbaum_64x16_vorschau.gif) | Christmas | The windows of a tower block light up as a Christmas tree, only the star is missing because the little bear is asleep at the top |
| [`falscher_pinguin`](vorschau/winter/falscher_pinguin_64x16_vorschau.gif) | Winter | The third penguin waddles the wrong way round because he is the cat, and then everybody wears cat ears |
| [`baum_geht_heim`](vorschau/winter/baum_geht_heim_64x16_vorschau.gif) | Winter | The little Christmas tree gives back its baubles and brings a small red light home to the dark forest |
| [`notenroller`](vorschau/winter/notenroller_64x16_vorschau.gif) | Winter | A note with two heads becomes a scooter that only rolls as long as the bear plays his trumpet |
| [`pfeil_sagt_wo`](vorschau/silvester/pfeil_sagt_wo_64x16_vorschau.gif) | New Year's Eve | Everybody runs after the big arrow until it points upwards and takes off as a rocket itself |
| [`farblichter`](vorschau/silvester/farblichter_64x16_vorschau.gif) | New Year's Eve | Red, green and blue light mix and together become the white moon amid the fireworks |
| [`fuenf_spatzen`](vorschau/silvester/fuenf_spatzen_64x16_vorschau.gif) | New Year's Eve | Five sparrows count down, and at zero they come back to the smallest one with party hats |
| [`rakete_in_rakete`](vorschau/silvester/rakete_in_rakete_64x16_vorschau.gif) | New Year's Eve | Inside the fat rocket there is a smaller one and inside that another, and the last tiny dot becomes the biggest blossom |
| [`licht_aus`](vorschau/silvester/licht_aus_64x16_vorschau.gif) | New Year's Eve | House by house the mouse turns off the lights until the whole sky is full of stars and the houses gaze up in wonder |
| [`achterbrille`](vorschau/advent/achterbrille_64x16_vorschau.gif) | Advent | The bear sees everything blurred until the 8 from the calendar door tips over and becomes his glasses, and there stand the mouse and the Christmas tree in perfect focus |
| [`fuenf_wird_sechs`](vorschau/advent/fuenf_wird_sechs_64x16_vorschau.gif) | Advent | The mouse feeds the 5 on the calendar door three cookies until its belly closes, and as a round 6 it welcomes Saint Nicholas |
| [`herz_aus_drei`](vorschau/advent/herz_aus_drei_64x16_vorschau.gif) | Advent | A red corner and the 3 from the calendar door move together, tip over and become a big heart for the bear |
| [`zuckerbrauen`](vorschau/advent/zuckerbrauen_64x16_vorschau.gif) | Advent | Two strokes of icing make the gingerbread face angry, then sad and finally cheerful with a moustache |
| [`siebenbumerang`](vorschau/advent/siebenbumerang_64x16_vorschau.gif) | Advent | The mouse throws the 7 from the calendar door like a boomerang, and the second time it nudges the star onto the treetop |
| [`drei_gaeste`](vorschau/weihnachten/drei_gaeste_64x16_vorschau.gif) | Christmas | Bunny ears, a hat and antlers peek out from behind the present, but it is only the little bear, and he eats all three cookies |
| [`kugel_ohne_ende`](vorschau/weihnachten/kugel_ohne_ende_64x16_vorschau.gif) | Christmas | The view flies into the bauble, inside is another tree with another bauble, and so it goes on forever |
| [`strich_lacht`](vorschau/winter/strich_lacht_64x16_vorschau.gif) | Winter | A white line is first a slide, then a hammock and finally the laughing mouth of a big face |
| [`zwei_halbe`](vorschau/winter/zwei_halbe_64x16_vorschau.gif) | Winter | The mouse plays with a yellow half-disc in the snow until she notices it is the very half the moon is missing |
| [`mutige_maus`](vorschau/winter/mutige_maus_64x16_vorschau.gif) | Winter | The little mouse squeaks the cat into flight and does not notice the huge bear roaring behind her |
| [`zelttausch`](vorschau/winter/zelttausch_64x16_vorschau.gif) | Winter | Behind the magic tent the chasing cat turns tiny and the mouse huge, and afterwards they are friends |
| [`zusammengerutscht`](vorschau/winter/zusammengerutscht_64x16_vorschau.gif) | Winter | Four freezing sparrows slide along the wire to the fat owl in the middle and cuddle up warm |
| [`unterwasserflug`](vorschau/winter/unterwasserflug_64x16_vorschau.gif) | Winter | The penguin cannot fly like the seagull, but under water he flies more beautifully than any bird |
| [`null_fehlt`](vorschau/silvester/null_fehlt_64x16_vorschau.gif) | New Year's Eve | Three, two, one, but the zero is asleep under the snow until the mouse rolls it into place and the fireworks begin |
| [`leuchtkater`](vorschau/silvester/leuchtkater_64x16_vorschau.gif) | New Year's Eve | A spark draws a cat of light, hops into its heart and makes it glow from within |
| [`raketenmosaik`](vorschau/silvester/raketenmosaik_64x16_vorschau.gif) | New Year's Eve | Each rocket sets one piece of a picture in the sky until a huge lucky pig winks down |
| [`hulazehn`](vorschau/silvester/hulazehn_64x16_vorschau.gif) | New Year's Eve | The 0 of the ten becomes the 1's hula hoop, and afterwards the two first line up the wrong way round |
| [`neunlutscher`](vorschau/advent/neunlutscher_64x16_vorschau.gif) | Advent | The big 9 hops off its little door and turns into a lollipop, the cat licks it away, and the leftover stick is a 1 |
| [`neun_kopfstand`](vorschau/advent/neun_kopfstand_64x16_vorschau.gif) | Advent | The mouse slept through Saint Nicholas Day and turns the 9 upside down, so it is the sixth again and he fills the empty boot |
| [`mundsuche`](vorschau/advent/mundsuche_64x16_vorschau.gif) | Advent | The cat has no mouth and tries on the digits from the little door, and only the tipped-over 3 fits right under its nose |
| [`gerecht_geteilt`](vorschau/advent/gerecht_geteilt_64x16_vorschau.gif) | Advent | A hungry mouth always snaps where there are more cookies, until the mouse adds her own and it becomes an equals sign |
| [`knabberbaum`](vorschau/weihnachten/knabberbaum_64x16_vorschau.gif) | Christmas | The mouse nibbles a hole in the white sheet, the bear slides a green one behind it, and the hole is a Christmas tree |
| [`rollentausch`](vorschau/weihnachten/rollentausch_64x16_vorschau.gif) | Christmas | The little Christmas tree throws its baubles onto the bear's fur and the star onto his head and is now quite bare itself |
| [`freigeleckt`](vorschau/winter/freigeleckt_64x16_vorschau.gif) | Winter | Outside a dog's muzzle licks the frozen window clear strip by strip, and then a huge dog smiles at the mouse |
| [`falsches_vogelhaus`](vorschau/winter/falsches_vogelhaus_64x16_vorschau.gif) | Winter | Two sparrows land on the new birdhouse, then its round windows blink, because it is the cat |
| [`tropfenreise`](vorschau/winter/tropfenreise_64x16_vorschau.gif) | Winter | A drop rises from the sea as a cloud, falls on the mountain as a snowflake and, melted, slides back into the sea |
| [`tuer_in_den_sommer`](vorschau/winter/tuer_in_den_sommer_64x16_vorschau.gif) | Winter | Behind the blue door in the snow it is summer, the mouse fetches the frozen bear, and flowers open all around them |
| [`zieh_mal`](vorschau/winter/zieh_mal_64x16_vorschau.gif) | Winter | Mouse and cat pull at either side of the snow mound, then it shakes itself, and it is an elephant |
| [`nasenkelch`](vorschau/silvester/nasenkelch_64x16_vorschau.gif) | New Year's Eve | A golden goblet in the dark, eyes open on either side, and it is a bear and a cat rubbing noses |
| [`wuerfel_schaut`](vorschau/silvester/wuerfel_schaut_64x16_vorschau.gif) | New Year's Eve | The dots on the giant die are eyes and a mouth, and on the six they fly off as fireworks |
| [`mond_spielt_mit`](vorschau/silvester/mond_spielt_mit_64x16_vorschau.gif) | New Year's Eve | The mouse is missing the fourth yellow disc in the row, so the moon hops from the sky into the gap |
| [`null_trampolin`](vorschau/silvester/null_trampolin_64x16_vorschau.gif) | New Year's Eve | The mouse hops down across 3, 2 and 1, and the 0 lies down and is a trampoline all the way to the moon |
| [`mond_hinter_steinen`](vorschau/silvester/mond_hinter_steinen_64x16_vorschau.gif) | New Year's Eve | With every throw the mouse knocks bricks out of the colourful wall, and behind it lives the moon |
| [`knall_fuer_knall`](vorschau/silvester/knall_fuer_knall_64x16_vorschau.gif) | New Year's Eve | Two green eyes come closer in the dark, at every bang the cat looks innocent, and then he only brings a party hat |
| [`raketenuhr`](vorschau/silvester/raketenuhr_64x16_vorschau.gif) | New Year's Eve | At every stroke one of the twelve rockets shoots off the clock, until it is blank and white and as round as the moon |
| [`beckenschlag`](vorschau/silvester/beckenschlag_64x16_vorschau.gif) | New Year's Eve | At the New Year's concert the mouse dozes off with her cymbals and then sets off the fireworks with a single clash |
| [`mond_zaehlt`](vorschau/silvester/mond_zaehlt_64x16_vorschau.gif) | New Year's Eve | The moon counts 3, 2, 1, 0, getting thinner each time until it is pitch dark, then pops back out wearing a party hat |
| [`elferohren`](vorschau/advent/elferohren_64x16_vorschau.gif) | Advent | The mouse tickles the big 11 on the little door, it slides down, and the two ones turn out to be the ears of a giant rabbit |
| [`ausrufkerze`](vorschau/advent/ausrufkerze_64x16_vorschau.gif) | Advent | The mouse gets a fright in the dark, her exclamation mark falls down, and turned upside down it is a candle, and the rustling was only the bear with her present |
| [`achterschleife`](vorschau/advent/achterschleife_64x16_vorschau.gif) | Advent | The 8 hops off its little door, lies down on the parcel and becomes a red bow, and then the cat inside the box wears it on his head |
| [`rote_nasen`](vorschau/advent/rote_nasen_64x16_vorschau.gif) | Advent | Everyone giggles at the reindeer's red nose, until red berries plop onto the noses of the mouse, the rabbit and the bear too, and the reindeer beams |
| [`halber_baum`](vorschau/weihnachten/halber_baum_64x16_vorschau.gif) | Christmas | The mouse is alone with half a Christmas tree, she puts a mirror next to it, and the mouse in the mirror hops out and brings her a present |
| [`ofengesicht`](vorschau/weihnachten/ofengesicht_64x16_vorschau.gif) | Christmas | A spooky face glows in the dark kitchen, but when the mouse switches on the light it is only the stove with biscuits baking inside |
| [`taubenfluegel`](vorschau/weihnachten/taubenfluegel_64x16_vorschau.gif) | Christmas | The little bear cannot reach the top of the giant Christmas tree with the star, so two white doves settle on his shoulders and become his wings |
| [`brille_beschlaegt`](vorschau/winter/brille_beschlaegt_64x16_vorschau.gif) | Winter | The big bear's glasses fog up in the warm room, so the mouse paints two funny eyes on the lenses |
| [`horizontseil`](vorschau/winter/horizontseil_64x16_vorschau.gif) | Winter | Bear and cat pick up the white line on the ground and swing it as a skipping rope, and mouse, fir tree and moon jump over it |
| [`huetchenboot`](vorschau/silvester/huetchenboot_64x16_vorschau.gif) | New Year's Eve | The mouse turns her paper hat upside down and sails in it to the party on the island, where she puts it back on for the fireworks |
| [`haus_duckt_sich`](vorschau/silvester/haus_duckt_sich_64x16_vorschau.gif) | New Year's Eve | The tall house blocks the little mouse's view of the fireworks, so it ducks right down and they both watch |
| [`stern_bleibt`](vorschau/silvester/stern_bleibt_64x16_vorschau.gif) | New Year's Eve | Next to the colourful rockets nobody looks at the little star, but when the sky goes dark he is the only one still there |
| [`kruemel_weckt`](vorschau/silvester/kruemel_weckt_64x16_vorschau.gif) | New Year's Eve | Drum, trumpet and fireworks do not wake the giant dog, only when the mouse quietly nibbles a biscuit is he wide awake |
| [`haus_zaehlt`](vorschau/silvester/haus_zaehlt_64x16_vorschau.gif) | New Year's Eve | The windows of the giant house light up as 3, 2, 1 and 0, and then they turn into a laughing face |
| [`freier_stuhl`](vorschau/weihnachten/freier_stuhl_64x16_vorschau.gif) | Christmas | One chair is empty at the Christmas table while a little penguin stands alone in the snow, so the mouse lets him in |
| [`kekse_im_dunkeln`](vorschau/advent/kekse_im_dunkeln_64x16_vorschau.gif) | Advent | Each time it goes dark a cookie is missing, until the mouse flips the light on and catches the Christmas tree chewing |
| [`paketroboter`](vorschau/weihnachten/paketroboter_64x16_vorschau.gif) | Christmas | The presents hop on top of each other and become a robot that puts the star on the tree and tumbles apart again |
| [`wand_dazwischen`](vorschau/weihnachten/wand_dazwischen_64x16_vorschau.gif) | Christmas | The bear has a tree without a star, the mouse next door a star without a tree, so she nibbles a hole in the wall |
| [`zwei_bleiben_an`](vorschau/advent/zwei_bleiben_an_64x16_vorschau.gif) | Advent | The mouse switches off the tree lights, but two green ones stay on, because they are the big cat's eyes |
| [`bommel_huegel`](vorschau/weihnachten/bommel_huegel_64x16_vorschau.gif) | Christmas | The mouse settles on the white ball on top of a red hill, then the hill rises and Santa looks out from under it, because it is his hat |
| [`fest_nach_draussen`](vorschau/weihnachten/fest_nach_draussen_64x16_vorschau.gif) | Christmas | The snowman stands sad and alone outside and cannot come into the warm room, so bear and mouse push the whole Christmas tree out to him |
| [`licht_von_haus_zu_haus`](vorschau/advent/licht_von_haus_zu_haus_64x16_vorschau.gif) | Advent | The bear throws a string of lights to the mouse in the house across the way, one light after another comes on, and the two meet beneath it |
| [`baum_zieht_baer`](vorschau/advent/baum_zieht_baer_64x16_vorschau.gif) | Advent | The tired bear falls asleep on the way home, so the Christmas tree hops off the sled and pulls him home instead |
| [`baum_mit_zwei_spitzen`](vorschau/weihnachten/baum_mit_zwei_spitzen_64x16_vorschau.gif) | Christmas | Star and angel keep pushing each other off the treetop, so the tree simply grows a second one |
| [`haende_werden_geweih`](vorschau/advent/haende_werden_geweih_64x16_vorschau.gif) | Advent | Two brown handprints on white paper, then the brush adds a head, eyes and a big red nose, and a reindeer is laughing |
| [`frei_gewischt`](vorschau/weihnachten/frei_gewischt_64x16_vorschau.gif) | Christmas | The mouse wipes the frozen window clear, first two eyes look in, then nose, beard and hat, and it is Santa |
| [`fenster_fuehren_heim`](vorschau/winter/fenster_fuehren_heim_64x16_vorschau.gif) | Winter | The lost mouse cries in the dark, then the lights go on in one house after another and lead her to her mum |
| [`zwei_nasen`](vorschau/winter/zwei_nasen_64x16_vorschau.gif) | Winter | Bear and mouse both give the snowman a carrot at the same moment, now he has two noses and gives one to the hungry hare |
| [`schlange_zaehlt`](vorschau/silvester/schlange_zaehlt_64x16_vorschau.gif) | New Year's Eve | The long green snake curls into a 3, a 2 and a 1, and inside her big round 0 the fireworks burst |
| [`augen_ueberall`](vorschau/silvester/augen_ueberall_64x16_vorschau.gif) | New Year's Eve | In the dark room lots of eyes stare at the mouse, and when the light comes on they are her friends, come to celebrate with her |
| [`sterne_zaehlen_mit`](vorschau/silvester/sterne_zaehlen_mit_64x16_vorschau.gif) | New Year's Eve | The stars fly together and count 3, 2, 1, 0 in the sky, burst apart and finally form a heart |
| [`zwei_tuerme_laeuten`](vorschau/silvester/zwei_tuerme_laeuten_64x16_vorschau.gif) | New Year's Eve | Two towers ring notes to each other, and at midnight they meet in the middle and become a heart of fireworks |
| [`zwei_halbe_herzen`](vorschau/weihnachten/zwei_halbe_herzen_64x16_vorschau.gif) | Christmas | Mouse and bear each hold only half a heart, and only together does it become the top of the Christmas tree |
| [`kugel_zuckt_weg`](vorschau/weihnachten/kugel_zuckt_weg_64x16_vorschau.gif) | Christmas | The cat jumps for the red bauble, and the giggling Christmas tree keeps pulling it away |
| [`drei_tuerchen_weiter`](vorschau/advent/drei_tuerchen_weiter_64x16_vorschau.gif) | Advent | Behind the first door the bear is taking a bath, behind the second lurk two eyes, and only the third hides the Christmas tree |
| [`jeder_zieht_woanders`](vorschau/weihnachten/jeder_zieht_woanders_64x16_vorschau.gif) | Christmas | Two reindeer pull the sleigh left and right until they notice why it does not move |
| [`baum_aus_dem_hut`](vorschau/advent/baum_aus_dem_hut_64x16_vorschau.gif) | Advent | From her hat the mouse conjures a bauble, a star and finally a whole Christmas tree |
| [`baum_schuettelt_sich`](vorschau/advent/baum_schuettelt_sich_64x16_vorschau.gif) | Advent | The snowy tree shakes itself like a wet dog, and now mouse and bear are white |
| [`pakete_auf_fuessen`](vorschau/weihnachten/pakete_auf_fuessen_64x16_vorschau.gif) | Christmas | A swaying stack of parcels walks through the snow all by itself, and underneath is the tiny mouse |
| [`wolke_lernt_schneien`](vorschau/winter/wolke_lernt_schneien_64x16_vorschau.gif) | Winter | The sad cloud can only rain until the winter storm blows on it and fat flakes fall |
| [`pinguin_wohnt_im_eis`](vorschau/winter/pinguin_wohnt_im_eis_64x16_vorschau.gif) | Winter | The mouse frees the penguin from a block of ice, but he was only sleeping there and fetches a new one |
| [`drei_punkte_im_schnee`](vorschau/winter/drei_punkte_im_schnee_64x16_vorschau.gif) | Winter | The mouse taps one of three black dots in the snow, and it is the polar bear's nose |
| [`ohrenschuetzer_fuer_den_mond`](vorschau/silvester/ohrenschuetzer_fuer_den_mond_64x16_vorschau.gif) | New Year's Eve | The fireworks are too loud for the moon, so the mouse fetches a big pair of pink earmuffs and throws them up |
| [`igel_zaehlt_herunter`](vorschau/silvester/igel_zaehlt_herunter_64x16_vorschau.gif) | New Year's Eve | The hedgehog pops the balloons 3, 2 and 1, and then it is midnight |
| [`jede_rakete_ein_gesicht`](vorschau/silvester/jede_rakete_ein_gesicht_64x16_vorschau.gif) | New Year's Eve | One rocket becomes a bear's head, one a mouse's, and the tiny chick gets the biggest face in the sky |
| [`rakete_bringt_farbe`](vorschau/silvester/rakete_bringt_farbe_64x16_vorschau.gif) | New Year's Eve | Everything is grey until a red, a green, a yellow and a blue rocket bring the colours back |
| [`haus_mit_schleife`](vorschau/weihnachten/haus_mit_schleife_64x16_vorschau.gif) | Christmas | The bear wraps a whole house in a red ribbon and gives it to the homeless mouse |
| [`grosse_tuer_kleine_tuer`](vorschau/weihnachten/grosse_tuer_kleine_tuer_64x16_vorschau.gif) | Christmas | A tiny chick comes out of the huge door, and the big elephant squeezes out of the tiny one |
| [`rot_und_blau_tauschen`](vorschau/weihnachten/rot_und_blau_tauschen_64x16_vorschau.gif) | Christmas | Two Christmas trees swap red and blue baubles, and the mouse gets the purple one |
| [`knopf_wird_stern`](vorschau/weihnachten/knopf_wird_stern_64x16_vorschau.gif) | Christmas | Three cookies burst Santa's belt, and its star buckle lands on top of the tree |
| [`fragezeichen_schmeckt`](vorschau/weihnachten/fragezeichen_schmeckt_64x16_vorschau.gif) | Christmas | Beneath the snow the giant question mark turns out to be a candy cane |
| [`kater_mit_schneebart`](vorschau/weihnachten/kater_mit_schneebart_64x16_vorschau.gif) | Christmas | Snow gives the big cat a Santa beard until he sneezes it all over the mouse |
| [`paket_nur_aus_band`](vorschau/weihnachten/paket_nur_aus_band_64x16_vorschau.gif) | Christmas | The parcel is nothing but ribbon, with a rabbit sitting in the middle |
| [`dach_wie_ein_deckel`](vorschau/weihnachten/dach_wie_ein_deckel_64x16_vorschau.gif) | Christmas | The parcel won't fit the chimney, so Santa lifts the roof off and wears it as a hat |
| [`haus_ueber_das_paket`](vorschau/weihnachten/haus_ueber_das_paket_64x16_vorschau.gif) | Christmas | The present is too big for the door, so the bear tips the house over it |
| [`vergessene_nuss`](vorschau/winter/vergessene_nuss_64x16_vorschau.gif) | Winter | The squirrel forgets where its nut is, and in spring it grows into a tree full of nuts |
| [`schal_wird_bruecke`](vorschau/winter/schal_wird_bruecke_64x16_vorschau.gif) | Winter | The scarf sags across the gap until a cold cloud freezes it into a bridge |
| [`zwei_ohren_zwei_hasen`](vorschau/winter/zwei_ohren_zwei_hasen_64x16_vorschau.gif) | Winter | Two ears far apart are not one giant rabbit but two tiny ones |
| [`beide_schieben`](vorschau/winter/beide_schieben_64x16_vorschau.gif) | Winter | Bear and penguin push the same snowball from opposite sides |
| [`hund_schiebt_schlitten`](vorschau/winter/hund_schiebt_schlitten_64x16_vorschau.gif) | Winter | The rope snaps, the dog runs all the way round and pushes the sleigh from behind |
| [`zahlen_fliegen_davon`](vorschau/silvester/zahlen_fliegen_davon_64x16_vorschau.gif) | New Year's Eve | The 3 turns into a bird, the 2 into a swan, the 1 into a rocket, and it bursts inside the 0 |
| [`faust_geht_auf`](vorschau/silvester/faust_geht_auf_64x16_vorschau.gif) | New Year's Eve | A giant glove counts down on its fingers, and fireworks burst from the fist |
| [`feuerwerk_wird_palme`](vorschau/silvester/feuerwerk_wird_palme_64x16_vorschau.gif) | New Year's Eve | The rocket grows into a palm tree, and the snow becomes a beach |
| [`loewe_piepst`](vorschau/silvester/loewe_piepst_64x16_vorschau.gif) | New Year's Eve | The big lion only squeaks, and the little mouse roars his mane right back |
| [`himmel_laechelt`](vorschau/silvester/himmel_laechelt_64x16_vorschau.gif) | New Year's Eve | Two stars and a crescent moon form a face and smile at the sad mouse |
| [`maus_tanzt_mit_elefant`](vorschau/silvester/maus_tanzt_mit_elefant_64x16_vorschau.gif) | New Year's Eve | At the ball the smallest and the biggest are left over and dance together |
| [`drei_huete_fuer_eine`](vorschau/silvester/drei_huete_fuer_eine_64x16_vorschau.gif) | New Year's Eve | With every bang the party hats hop one head on, until the mouse wears them all |
| [`raupe_frisst_zahlen`](vorschau/silvester/raupe_frisst_zahlen_64x16_vorschau.gif) | New Year's Eve | The caterpillar eats 3, 2 and 1, curls into a 0 and becomes a giant butterfly |
| [`gar_nicht_allein`](vorschau/weihnachten/gar_nicht_allein_64x16_vorschau.gif) | Christmas | the mouse thinks she is alone in the dark, but with every candle on the Advent wreath one more friend appears, and finally the Christmas tree |
| [`was_frisst_das_paket`](vorschau/weihnachten/was_frisst_das_paket_64x16_vorschau.gif) | Christmas | the parcel with two eyes throws out the carrot and the cheese, only the bone stays in, because there is a dog inside |
| [`koenige_folgen_dem_baum`](vorschau/weihnachten/koenige_folgen_dem_baum_64x16_vorschau.gif) | Christmas | the three kings follow the star behind the hill, and it sits on the Christmas tree the bear is carrying home |
| [`zwei_baeume_ein_dach`](vorschau/weihnachten/zwei_baeume_ein_dach_64x16_vorschau.gif) | Christmas | two Christmas trees lean together to make a roof over the snowed-in mouse, and a star lights up at the top |
| [`zwei_muetzen_vertauscht`](vorschau/weihnachten/zwei_muetzen_vertauscht_64x16_vorschau.gif) | Christmas | the mouse vanishes under a giant hat while the elephant wears a dot, until they swap |
| [`nur_ein_spatz`](vorschau/winter/nur_ein_spatz_64x16_vorschau.gif) | Winter | the snowy branch can bear everything except one little sparrow, and all the snow slides onto the sleeping bear |
| [`bank_ist_die_eins`](vorschau/silvester/bank_ist_die_eins_64x16_vorschau.gif) | New Year's Eve | the countdown is missing its 1, but the mouse is already sitting on it, because the yellow bench is the fallen 1 |
| [`mond_als_zifferblatt`](vorschau/silvester/mond_als_zifferblatt_64x16_vorschau.gif) | New Year's Eve | the tower clock has lost its face, so the moon slides behind it and the hands jump to twelve |
| [`wolke_schluckt_feuerwerk`](vorschau/silvester/wolke_schluckt_feuerwerk_64x16_vorschau.gif) | New Year's Eve | a cloud slides in front of the fireworks, the rockets burst in its belly, and it snows in every colour |
| [`pakete_werden_treppe`](vorschau/weihnachten/pakete_werden_treppe_64x16_vorschau.gif) | Christmas | The mouse is too small for the treetop, so it pushes three parcels together as stairs and puts the star on the tree |
| [`baum_packt_aus`](vorschau/weihnachten/baum_packt_aus_64x16_vorschau.gif) | Christmas | Everyone got a new hat except the Christmas tree, so they push a parcel over to it, and inside is a tiny little tree |
| [`himmel_ist_eine_decke`](vorschau/weihnachten/himmel_ist_eine_decke_64x16_vorschau.gif) | Christmas | The starry sky rises and falls, for it is the blanket of a sleeping bear, and the mouse slips underneath |
| [`niemand_vor_der_tuer`](vorschau/weihnachten/niemand_vor_der_tuer_64x16_vorschau.gif) | Christmas | A tiny chick knocks at the bear's door, but he looks right over it until it climbs onto its little parcel |
| [`noch_immer_winter`](vorschau/winter/noch_immer_winter_64x16_vorschau.gif) | Winter | The bear sleeps through spring, summer and autumn, and when he wakes up it is snowing again |
| [`schneemann_schaut_falsch`](vorschau/silvester/schneemann_schaut_falsch_64x16_vorschau.gif) | New Year's Eve | The fireworks burst on the right and the snowman looks to the left, until the mouse pushes his carrot nose around |
| [`ohren_zaehlen_herunter`](vorschau/silvester/ohren_zaehlen_herunter_64x16_vorschau.gif) | New Year's Eve | Behind the hill three rabbit ears count down the last seconds, then the fireworks burst and two rabbits pop up |
| [`kleinste_rakete`](vorschau/silvester/kleinste_rakete_64x16_vorschau.gif) | New Year's Eve | The huge rocket makes just a tiny dot, but the smallest one fills the whole sky |
| [`zwei_kerzen_gleich_gross`](vorschau/weihnachten/zwei_kerzen_gleich_gross_64x16_vorschau.gif) | Christmas | The tall candle laughs at the short one, but once it is lit it burns down until both are the same size, and then the little one moves over and they glow together |
| [`muetze_am_geweih`](vorschau/weihnachten/muetze_am_geweih_64x16_vorschau.gif) | Christmas | Santa looks everywhere for his hat while it hangs on the antlers behind him, and when he sits down sadly the reindeer lowers its head and the hat slides right onto his bald head |
| [`igel_als_christbaum`](vorschau/weihnachten/igel_als_christbaum_64x16_vorschau.gif) | Christmas | Hare, chick and mouse toss their baubles onto a prickly mound and put a star on top, then the tree opens its eyes and walks away, for it is the hedgehog, and everyone hops after it |
| [`berg_fuer_die_maus`](vorschau/winter/berg_fuer_die_maus_64x16_vorschau.gif) | Winter | The mouse's sledge will not move on the flat meadow, then a hill grows up beneath her, she whizzes down, and the mole who made it peeks out at the top |
| [`wolke_nur_fuer_die_maus`](vorschau/winter/wolke_nur_fuer_die_maus_64x16_vorschau.gif) | Winter | A little snow cloud follows the mouse and snows only on her, so she brings it to the sad bear on the green meadow, everything turns white, and he pulls her away on the sledge |
| [`sturm_in_der_wanne`](vorschau/winter/sturm_in_der_wanne_64x16_vorschau.gif) | Winter | The mouse's sailing boat dances on high waves, then the view pulls back: the sea is a bathtub, and the waves come from the big bear splashing in it |
| [`elefant_im_schneeklotz`](vorschau/winter/elefant_im_schneeklotz_64x16_vorschau.gif) | Winter | The mouse runs around a huge block of snow with her shovel, piece after piece flies off, and out comes an elephant made of snow that amazes the real one |
| [`null_verpasst_den_zug`](vorschau/silvester/null_verpasst_den_zug_64x16_vorschau.gif) | New Year's Eve | The train brings the 3, the 2 and the 1, but the last wagon is empty, then the zero comes rolling after it, hops onto its place, and the fireworks go off |
| [`pinguine_springen_herunter`](vorschau/silvester/pinguine_springen_herunter_64x16_vorschau.gif) | New Year's Eve | With every penguin that jumps into the water the number in the sky counts down, only the last one does not dare, then the others hop and call him, and his splash sets off the fireworks |
| [`maus_troestet_den_hund`](vorschau/silvester/maus_troestet_den_hund_64x16_vorschau.gif) | New Year's Eve | The big dog trembles at every bang, so the tiny mouse climbs onto his head, folds his ears down and holds them tight, and now they watch the fireworks together |
| [`kueken_im_knallbonbon`](vorschau/silvester/kueken_im_knallbonbon_64x16_vorschau.gif) | New Year's Eve | Bear and mouse tug at a giant Christmas cracker in vain, only with the hare's help does it go bang, confetti rains down, and in the middle stands a tiny chick with a golden crown |
| [`roter_punkt_im_nebel`](vorschau/weihnachten/roter_punkt_im_nebel_64x16_vorschau.gif) | Christmas | The mouse is lost in the fog and follows a red dot, and when the fog lifts it is the nose of the reindeer that has led her home |
| [`wer_wohnt_im_kalender`](vorschau/weihnachten/wer_wohnt_im_kalender_64x16_vorschau.gif) | Christmas | A trunk, an eye and a little tail appear behind the doors of the big Advent calendar, until it swings open and the elephant stands there |
| [`kugel_wird_kloeppel`](vorschau/weihnachten/kugel_wird_kloeppel_64x16_vorschau.gif) | Christmas | The golden bell has no clapper, so the mouse hangs the red bauble from the tree inside, and it rings |
| [`schlitten_angebunden`](vorschau/weihnachten/schlitten_angebunden_64x16_vorschau.gif) | Christmas | The reindeer pulls in vain because the sleigh is tied to a tree, until the mouse nibbles through the rope |
| [`hut_mit_weihnachtsmann`](vorschau/weihnachten/hut_mit_weihnachtsmann_64x16_vorschau.gif) | Christmas | Santa climbs into the chimney on the white roof, but it is the hat of a giant snowman |
| [`bart_rutscht_herunter`](vorschau/weihnachten/bart_rutscht_herunter_64x16_vorschau.gif) | Christmas | The beard of the Santa with brown ears slips down, and it is the bear, so the mouse puts the beard on herself |
| [`teig_schaut_zurueck`](vorschau/weihnachten/teig_schaut_zurueck_64x16_vorschau.gif) | Christmas | The mouse cuts out two cookies and a moon, and the holes turn into eyes and a mouth, and the dough smiles at her |
| [`stern_ist_zu_schwer`](vorschau/weihnachten/stern_ist_zu_schwer_64x16_vorschau.gif) | Christmas | The giant star squashes the little tree and so does the medium one, only with the tiny one it stands up straight and shines |
| [`gezeichnete_katze`](vorschau/winter/gezeichnete_katze_64x16_vorschau.gif) | Winter | The mouse skates one long line into the ice, and suddenly it is a cat that opens its eyes |
| [`eule_schaut_hinterher`](vorschau/winter/eule_schaut_hinterher_64x16_vorschau.gif) | Winter | The giant owl watches the mouse run back and forth, faster and faster, until her eyes go round in circles |
| [`eisbaer_als_floss`](vorschau/winter/eisbaer_als_floss_64x16_vorschau.gif) | Winter | The ice floe melts, so the polar bear lies on his back, and penguin and mouse travel on on his belly |
| [`schwanz_als_schirm`](vorschau/winter/schwanz_als_schirm_64x16_vorschau.gif) | Winter | The mouse gets covered in snow, so the squirrel holds its bushy tail over both of them like an umbrella |
| [`schnee_bis_zum_hals`](vorschau/winter/schnee_bis_zum_hals_64x16_vorschau.gif) | Winter | The tiny mouse rises higher and higher with the snow, until she can look the giraffe in the eye |
| [`null_ist_ein_ei`](vorschau/silvester/null_ist_ein_ei_64x16_vorschau.gif) | New Year's Eve | 3, 2, 1, and the zero is an egg from which a chick with a party hat hatches at midnight |
| [`null_ist_eine_blase`](vorschau/silvester/null_ist_eine_blase_64x16_vorschau.gif) | New Year's Eve | The fish blows bubbles with 3, 2 and 1, and the empty one is the zero that bursts into fireworks above the sea |
| [`null_bekommt_ein_gesicht`](vorschau/silvester/null_bekommt_ein_gesicht_64x16_vorschau.gif) | New Year's Eve | The mouse draws 3, 2, 1 and 0 in the air and gives the zero a face, and it becomes the laughing moon |
| [`schafe_zaehlen_rueckwaerts`](vorschau/silvester/schafe_zaehlen_rueckwaerts_64x16_vorschau.gif) | New Year's Eve | Three sheep jump the fence with 3, 2 and 1, and with each one the sleeping bear's eyes open a little more |
| [`baer_ist_zu_nah`](vorschau/silvester/baer_ist_zu_nah_64x16_vorschau.gif) | New Year's Eve | The bear presses the self-timer and runs, but the New Year's photo shows only his giant face |
| [`sterne_statt_blaetter`](vorschau/winter/sterne_statt_blaetter_64x16_vorschau.gif) | Winter | The tree blossoms, turns green and red and stands bare in winter, until the stars come down from the sky and settle on its branches |
| [`schornstein_schenkt_zurueck`](vorschau/weihnachten/schornstein_schenkt_zurueck_64x16_vorschau.gif) | Christmas | Santa drops two presents down the chimney, and a big blue one flies back out with a scarf for him |
| [`durch_die_null_hindurch`](vorschau/silvester/durch_die_null_hindurch_64x16_vorschau.gif) | New Year's Eve | After 3, 2 and 1 the zero becomes a gate, the mouse hops through and lands right in the party with her friends |
| [`tasten_haben_augen`](vorschau/winter/tasten_haben_augen_64x16_vorschau.gif) | Winter | The mouse plays a big piano, then the lid goes up and the keys turn out to be a row of singing penguins |
| [`schornstein_pustet_zahlen`](vorschau/silvester/schornstein_pustet_zahlen_64x16_vorschau.gif) | New Year's Eve | The little house puffs 3, 2, 1 and a round smoke ring for the zero out of its chimney, and the fireworks burst inside it |
| [`mond_wird_weihnachtsmann`](vorschau/weihnachten/mond_wird_weihnachtsmann_64x16_vorschau.gif) | Christmas | The wind carries the mouse's hat up to the moon, a cloud becomes his beard, and there he is as Santa |
| [`eine_geht_nicht_aus`](vorschau/silvester/eine_geht_nicht_aus_64x16_vorschau.gif) | New Year's Eve | All the rockets fade except the last golden one, which sinks down to the snow and becomes the first sun of the new year |
| [`baum_huepft_seil`](vorschau/weihnachten/baum_huepft_seil_64x16_vorschau.gif) | Christmas | The bare little tree skips over the bear's and hare's colourful ribbon, gets tangled and so becomes the loveliest Christmas tree |
| [`schnecke_rutscht_nicht`](vorschau/winter/schnecke_rutscht_nicht_64x16_vorschau.gif) | Winter | The hare dashes up the ice hill and slides back down every time, while the snail sticks tight and reaches the flag first |
| [`maulwurf_macht_den_berg`](vorschau/winter/maulwurf_macht_den_berg_64x16_vorschau.gif) | Winter | The mouse's sled gets stuck on the flat meadow, so the mole pushes up a hill right underneath her |
| [`bild_haengt_verkehrt`](vorschau/weihnachten/bild_haengt_verkehrt_64x16_vorschau.gif) | Christmas | The grim bearded man in the round picture scares the mouse until the bear turns it around, and now he smiles, because it was hanging upside down |
| [`drei_loecher_ein_bild`](vorschau/weihnachten/drei_loecher_ein_bild_64x16_vorschau.gif) | Christmas | The mouse puts three colourful blocks into their holes, and circle, triangle and star become a winter night with a moon and a Christmas tree |
| [`keksmann_geht_ins_bett`](vorschau/weihnachten/keksmann_geht_ins_bett_64x16_vorschau.gif) | Christmas | The gingerbread man climbs out of the dough and dances with the mouse, then he lies back down in his hole, because it is his bed, and she tucks him in |
| [`spuren_werden_sterne`](vorschau/weihnachten/spuren_werden_sterne_64x16_vorschau.gif) | Christmas | Every step of the mouse leaves a golden star in the snow, and in the end they all rise into the empty sky |
| [`haus_knabbert_zurueck`](vorschau/weihnachten/haus_knabbert_zurueck_64x16_vorschau.gif) | Christmas | The mouse secretly nibbles at the roof of the gingerbread house, then the house wakes up and bites off half of her cookie in return |
| [`dorf_steht_auf_der_torte`](vorschau/weihnachten/dorf_steht_auf_der_torte_64x16_vorschau.gif) | Christmas | The mouse strolls through a snowy village until the ground ends, because it stands on a cake, and the snow is the bear's icing sugar |
| [`pinguin_leiht_sich_fluegel`](vorschau/weihnachten/pinguin_leiht_sich_fluegel_64x16_vorschau.gif) | Christmas | The little penguin cannot get off the ground, so the angel gives him its big white wings, and he zooms across the sky |
| [`giraffe_bekommt_keksflecken`](vorschau/winter/giraffe_bekommt_keksflecken_64x16_vorschau.gif) | Winter | The wind blows away all the giraffe's spots, so the mouse throws round cookies onto her coat, and they stick there as new spots |
| [`zaun_hat_zaehne`](vorschau/winter/zaun_hat_zaehne_64x16_vorschau.gif) | Winter | The old fence in the snow turns out to be the teeth of a huge crocodile, and the mouse brushes them sparkling clean |
| [`sonne_im_eisblock`](vorschau/winter/sonne_im_eisblock_64x16_vorschau.gif) | Winter | Mouse and bear breathe on a block of ice until the frozen sun jumps out, and the night becomes a spring day |
| [`wolke_hat_schnupfen`](vorschau/winter/wolke_hat_schnupfen_64x16_vorschau.gif) | Winter | The cloud has a cold and twice sneezes the mouse under a pile of snow, so the mouse gives it a red scarf and it smiles again |
| [`schimmel_im_schlafanzug`](vorschau/winter/schimmel_im_schlafanzug_64x16_vorschau.gif) | Winter | The white horse takes something striped off the line and puts it on, and now it is a zebra, because the stripes are its pyjamas |
| [`vier_pinguine_drehen_sich_um`](vorschau/silvester/vier_pinguine_drehen_sich_um_64x16_vorschau.gif) | New Year's Eve | Three penguins turn around and show 3, 2 and 1 on their bellies, only the last one is asleep on his feet until the mouse tickles him |
| [`funken_wachsen_zu_blumen`](vorschau/silvester/funken_wachsen_zu_blumen_64x16_vorschau.gif) | New Year's Eve | Where the rockets' sparks fall into the snow, colourful flowers grow, and the bear comes out of his cave, because he thinks it is spring |
| [`eins_versteckt_sich`](vorschau/silvester/eins_versteckt_sich_64x16_vorschau.gif) | New Year's Eve | The 1 is missing between the 2 and the 0, because it is hiding behind the thin lamp post, until the mouse finds it and the fireworks burst |
| [`schneemann_zaehlt_seine_kugeln`](vorschau/silvester/schneemann_zaehlt_seine_kugeln_64x16_vorschau.gif) | New Year's Eve | The snowman counts down with his three snowballs, one after another rolls away, and the fireworks come out of his hat |
| [`bart_und_bommel_schlafen`](vorschau/weihnachten/bart_und_bommel_schlafen_64x16_vorschau.gif) | Christmas | The white bobble is a mouse and the beard is a sheep, and both run off until Santa shivers with a bare chin and they snuggle up again |
| [`weihnachtsmann_eingeschneit`](vorschau/weihnachten/weihnachtsmann_eingeschneit_64x16_vorschau.gif) | Christmas | The mouse gives a snowman a carrot nose, he shakes himself, and out of the snow comes Santa, who had fallen asleep standing up |
| [`spitze_schaut_heraus`](vorschau/weihnachten/spitze_schaut_heraus_64x16_vorschau.gif) | Christmas | The huge Christmas tree does not fit into the little house, so its tip pokes out of the chimney and the mouse puts the golden star on it |
| [`baum_gibt_die_haelfte_ab`](vorschau/weihnachten/baum_gibt_die_haelfte_ab_64x16_vorschau.gif) | Christmas | The big Christmas tree tosses one bauble after another to the bare little one, and finally its star, and a new one falls to it from the sky |
| [`schleife_ist_eine_schlange`](vorschau/weihnachten/schleife_ist_eine_schlange_64x16_vorschau.gif) | Christmas | The mouse pulls the green bow, which opens its eyes and slithers off as a long snake, and inside the parcel is a huge cheese |
| [`maus_beschenkt_den_weihnachtsmann`](vorschau/weihnachten/maus_beschenkt_den_weihnachtsmann_64x16_vorschau.gif) | Christmas | Santa is asleep after the long night, so the mouse in a red hat and white beard brings a present to his bed |
| [`schaf_zaehlt_weihnachtsmaenner`](vorschau/weihnachten/schaf_zaehlt_weihnachtsmaenner_64x16_vorschau.gif) | Christmas | The sheep cannot sleep and counts Santas jumping over the fence, until the last one stays on top and snores along |
| [`pflug_macht_schneemaenner`](vorschau/winter/pflug_macht_schneemaenner_64x16_vorschau.gif) | Winter | The orange snow plough swallows the deep snow in front, and one finished snowman after another plops out at the back, until they all wave |
| [`elefant_saugt_den_schnee`](vorschau/winter/elefant_saugt_den_schnee_64x16_vorschau.gif) | Winter | The elephant sucks the snow off the mouse's path and gets fatter and fatter, until his trunk tickles and he blows it all back onto the mouse's head |
| [`baer_rollt_im_schlaf`](vorschau/winter/baer_rollt_im_schlaf_64x16_vorschau.gif) | Winter | The sleeping bear rolls down the slope and becomes a giant snowball, until it bursts against the fir tree and he simply sleeps on |
| [`baum_bekommt_handschuhe`](vorschau/winter/baum_bekommt_handschuhe_64x16_vorschau.gif) | Winter | The bare tree shivers in the snow, so the mouse brings four colourful mittens for its branches, and it waves with all of them at once |
| [`streifen_zaehlen_herunter`](vorschau/silvester/streifen_zaehlen_herunter_64x16_vorschau.gif) | New Year's Eve | The zebra's stripes slide together into a 3, a 2 and a 1, and at midnight they glow in every colour |
| [`vier_zahlen_vier_tiere`](vorschau/silvester/vier_zahlen_vier_tiere_64x16_vorschau.gif) | New Year's Eve | The 3 is a snake, the 2 a flamingo, the 1 a giraffe and the 0 a curled-up cat, and together they dance into the new year |
| [`wuerfel_zaehlt_herunter`](vorschau/silvester/wuerfel_zaehlt_herunter_64x16_vorschau.gif) | New Year's Eve | The mouse nudges the big dice, and it shows three dots, then two, then one, and at zero it opens its eyes and laughs |
| [`geweih_haengt_voller_socken`](vorschau/weihnachten/geweih_haengt_voller_socken_64x16_vorschau.gif) | Christmas | The mice hang stockings on the sleeping reindeer's antlers, and Santa fills them |
| [`zweige_sind_ein_geweih`](vorschau/weihnachten/zweige_sind_ein_geweih_64x16_vorschau.gif) | Christmas | The mouse decorates two bare bushes, but they are the antlers of a reindeer under the snow |
| [`eine_muetze_fuer_drei`](vorschau/weihnachten/eine_muetze_fuer_drei_64x16_vorschau.gif) | Christmas | The tip of the bear's hat is so long that hare and mouse fit under it too |
| [`drei_muetzen_hinter_der_mauer`](vorschau/weihnachten/drei_muetzen_hinter_der_mauer_64x16_vorschau.gif) | Christmas | Three Santa hats pass behind the wall, but out comes one single long dachshund |
| [`kleiner_stern_sucht_platz`](vorschau/weihnachten/kleiner_stern_sucht_platz_64x16_vorschau.gif) | Christmas | The little star only finds room on the tiniest tree, which grows with joy |
| [`spatzen_wohnen_im_bart`](vorschau/weihnachten/spatzen_wohnen_im_bart_64x16_vorschau.gif) | Christmas | Four freezing birds move into Santa's big beard |
| [`nase_ist_das_nachtlicht`](vorschau/weihnachten/nase_ist_das_nachtlicht_64x16_vorschau.gif) | Christmas | The mouse is afraid of the dark, so the reindeer at the window lights the room with its nose |
| [`muetze_voller_sterne`](vorschau/weihnachten/muetze_voller_sterne_64x16_vorschau.gif) | Christmas | The mouse catches falling stars in its hat and throws them onto the dark Christmas tree |
| [`bild_hat_kruemel_am_mund`](vorschau/weihnachten/bild_hat_kruemel_am_mund_64x16_vorschau.gif) | Christmas | One cookie after another disappears because the cat in the picture leans out of its frame |
| [`bank_hat_vier_beine`](vorschau/winter/bank_hat_vier_beine_64x16_vorschau.gif) | Winter | Mouse, chick and hare sit down on a snowy bench that turns out to be a very long dachshund |
| [`hut_fuer_die_blume`](vorschau/winter/hut_fuer_die_blume_64x16_vorschau.gif) | Winter | The snowman protects a freezing flower with his hat, and it lifts the hat as it grows |
| [`schneemann_schmilzt_nicht`](vorschau/winter/schneemann_schmilzt_nicht_64x16_vorschau.gif) | Winter | The snowman does not melt in the sun because he is made of three sheep |
| [`ball_und_mond_vertauscht`](vorschau/winter/ball_und_mond_vertauscht_64x16_vorschau.gif) | Winter | The seal throws its ball too high, so the moon lands on its nose and the ball stays in the sky |
| [`schneemann_laeuft_davon`](vorschau/winter/schneemann_laeuft_davon_64x16_vorschau.gif) | Winter | The snowman is in a different place each time because the stone beneath him is a turtle |
| [`feuerwerk_zum_anbeissen`](vorschau/silvester/feuerwerk_zum_anbeissen_64x16_vorschau.gif) | New Year's Eve | The sky shows a carrot for the hare, a fish for the cat and a giant cheese for the mouse |
| [`ballons_werden_feuerwerk`](vorschau/silvester/ballons_werden_feuerwerk_64x16_vorschau.gif) | New Year's Eve | The mouse lets go of three balloons, and they become a flower, a star and a heart |
| [`null_fliegt_von_der_schanze`](vorschau/silvester/null_fliegt_von_der_schanze_64x16_vorschau.gif) | New Year's Eve | 3, 2 and 1 sledge over the ski jump, and the zero flies so high that it turns into fireworks |
| [`pinguin_faehrt_zahlen`](vorschau/silvester/pinguin_faehrt_zahlen_64x16_vorschau.gif) | New Year's Eve | The penguin skates 3, 2, 1 and 0 into the ice, and the zero smiles |
| [`spatz_frisst_konfetti`](vorschau/silvester/spatz_frisst_konfetti_64x16_vorschau.gif) | New Year's Eve | The grey sparrow pecks at colourful sprinkles and turns as colourful as a parrot, and the little sparrows do the same |
| [`ente_eis`](vorschau/winter/ente_eis_64x16_vorschau.gif) | Winter | a duck lands on the frozen pond, spins round and round into the reeds and then slides back on its belly just for fun |
| [`heimlich_fuettern`](vorschau/weihnachten/heimlich_fuettern_64x16_vorschau.gif) | Christmas | Grandma says no, but Grandpa secretly drops a drumstick for the begging dog, and as soon as he dozes off she does exactly the same |
| [`wunschballons`](vorschau/silvester/wunschballons_64x16_vorschau.gif) | New Year's Eve | two children release balloons painted with a snowflake and a snowman, the cloud gets the message, and it snows |
| [`pferd_waelzt`](vorschau/winter/pferd_waelzt_64x16_vorschau.gif) | Winter | the horse rolls in the snow until it is white all over, then shakes itself until the mouse disappears under the snow |
| [`wm_fussbad`](vorschau/weihnachten/wm_fussbad_64x16_vorschau.gif) | Christmas | Santa dips his cold feet into the steaming tub and nods off, and the mouse with its swim ring simply joins the bath |
| [`pinguin_silvester`](vorschau/silvester/pinguin_silvester_64x16_vorschau.gif) | New Year's Eve | four penguins count down at the ice hole, and at midnight colourful fish leap into the sky as fireworks |
| [`schwein_schnee`](vorschau/winter/schwein_schnee_64x16_vorschau.gif) | Winter | the snow covers the mud puddle, so the pig wallows in the snow until it is as white as a sheep |
| [`pferdedecke`](vorschau/winter/pferdedecke_64x16_vorschau.gif) | Winter | the freezing horse shakes its snow all over the stable boy and then wraps him in its own blanket |
| [`engel_backen`](vorschau/advent/engel_backen_64x16_vorschau.gif) | Advent | two angels bake on their cloud, the spilled flour arrives below as snow, and a star cookie comes sailing after it |
| [`deckenbaum`](vorschau/weihnachten/deckenbaum_64x16_vorschau.gif) | Christmas | the Christmas tree is too tall, its tip whips round, and the star lands on the tomcat's head |
| [`reh_skispur`](vorschau/winter/reh_skispur_64x16_vorschau.gif) | Winter | the fawn slips onto its belly in the icy ski track and gets its own little skis from the child |
| [`gaemse_schanze`](vorschau/winter/gaemse_schanze_64x16_vorschau.gif) | Winter | the child on skis jumps as far as the flag, but the chamois leaps much farther without skis and gets the medal |
| [`ski_ausreisser`](vorschau/winter/ski_ausreisser_64x16_vorschau.gif) | Winter | the yellow ski runs off, the girl chases it on one leg until it sticks in a snow pile and the two are back together |
| [`gegenwind`](vorschau/winter/gegenwind_64x16_vorschau.gif) | Winter | the cloud blows in the child's face until it notices how sad it is, and then blows it all the way home from behind |
| [`drachenschlitten`](vorschau/winter/drachenschlitten_64x16_vorschau.gif) | Winter | the kite pulls the child away on the sledge until it gets caught on top of a fir tree like a star |
| [`falsche_seite`](vorschau/silvester/falsche_seite_64x16_vorschau.gif) | New Year's Eve | the child waits with its back to the fireworks until the dog grabs its jacket and turns it round |
| [`pinguin_eislauf`](vorschau/winter/pinguin_eislauf_64x16_vorschau.gif) | Winter | the wobbly penguin gets a push from the seal, spins a dizzying pirouette and scores a ten |
| [`spiegelfeuerwerk`](vorschau/silvester/spiegelfeuerwerk_64x16_vorschau.gif) | New Year's Eve | the fox pounces on the reflections of the fireworks in the ice until it finally looks up |
| [`bumerangpaket`](vorschau/weihnachten/bumerangpaket_64x16_vorschau.gif) | Christmas | the elf's present keeps coming back until the paper tears off and reveals a boomerang |
| [`krakenschleife`](vorschau/advent/krakenschleife_64x16_vorschau.gif) | Advent | the octopus wraps presents with all its arms at once until they are tied into one big bow |
| [`schwanzbesen`](vorschau/winter/schwanzbesen_64x16_vorschau.gif) | Winter | the fox sweeps away its tracks with its tail, and the dog simply follows the clean path |
| [`sternfresser`](vorschau/silvester/sternfresser_64x16_vorschau.gif) | New Year's Eve | the hungry moon swallows all the stars and gets hiccups of colourful fireworks |
| [`strickuhr`](vorschau/silvester/strickuhr_64x16_vorschau.gif) | New Year's Eve | the grandfather clock knits a long scarf with its hands that covers mouse and tomcat by midnight |
| [`kaesefaden`](vorschau/weihnachten/kaesefaden_64x16_vorschau.gif) | Christmas | the string of cheese will not break and becomes a garland on the Christmas tree until the tomcat licks it off |
| [`hantelballon`](vorschau/silvester/hantelballon_64x16_vorschau.gif) | New Year's Eve | a little bird pecks the bear's giant barbell, it pops, and the mouse floats away with the other ball |
| [`weltsprung`](vorschau/winter/weltsprung_64x16_vorschau.gif) | Winter | the goose jumps off the ramp right round the whole world and lands with sunglasses and a flower garland |
| [`lichtfleck`](vorschau/silvester/lichtfleck_64x16_vorschau.gif) | New Year's Eve | the mouse sweeps up the pool of light on the stage, puts it under its hat and pulls out fireworks |
| [`schokosanta`](vorschau/weihnachten/schokosanta_64x16_vorschau.gif) | Christmas | the chocolate Santa melts by the stove, the mouse pushes him to the open window, and he sets in the middle of a dance |
| [`buntstiftraketen`](vorschau/silvester/buntstiftraketen_64x16_vorschau.gif) | New Year's Eve | five crayons shoot off as rockets and draw a rainbow, and the little yellow stub adds the sun |
| [`wunschzettelrutsche`](vorschau/advent/wunschzettelrutsche_64x16_vorschau.gif) | Advent | the longest wish list rolls down the hill to Santa, and the mouse slides down it right into his sack |
| [`nadelfeuerwerk`](vorschau/silvester/nadelfeuerwerk_64x16_vorschau.gif) | New Year's Eve | the mouse embroiders three flowers on a dark cloth, tugs the thread, and they burst into fireworks |
| [`eckiger_schneemann`](vorschau/winter/eckiger_schneemann_64x16_vorschau.gif) | Winter | two round snowmen laugh at the square one until the wind rolls them away and only he can stop them |
| [`weihnachtsmann_kamin`](vorschau/advent/weihnachtsmann_kamin_64x16_vorschau.gif) | Advent | his big belly is stuck in the chimney, the reindeer pushes, and with a jolt Santa is down and covered in soot |
| [`weihnachtsmann_schlaf`](vorschau/weihnachten/weihnachtsmann_schlaf_64x16_vorschau.gif) | Christmas | Santa snores big bubbles, the cat swats one away, and his hat slips over his face |
| [`geschenk_bellt`](vorschau/weihnachten/geschenk_bellt_64x16_vorschau.gif) | Christmas | the present hops and barks, two husky puppies jump out and tug at the same bone |
| [`amaryllis`](vorschau/advent/amaryllis_64x16_vorschau.gif) | Advent | The mouse sleeps on the amaryllis bulb, the cat reaches out its paw, then the stem shoots up and carries her away, and she wakes up inside the red blossom |
| [`wuerstchen`](vorschau/weihnachten/wuerstchen_64x16_vorschau.gif) | Christmas | Two sausages flee from the fork, line up behind the dachshund, wag and pant just like him, and the puzzled fork leaves again |
| [`plaetzchen_verbrannt`](vorschau/advent/plaetzchen_verbrannt_64x16_vorschau.gif) | Advent | Mouse and alarm clock both doze off by the oven and the cookies burn black, but on the second tray the clock stays awake and rings right on time |
| [`keks_tunken`](vorschau/advent/keks_tunken_64x16_vorschau.gif) | Advent | The mouse's cookie breaks off in the cocoa, the cat fishes out the sunken half with a long spoon, and each of them gets one |
| [`karton_spiel`](vorschau/weihnachten/karton_spiel_64x16_vorschau.gif) | Christmas | A child unwraps a robot but would rather climb into the empty box, which turns into a rocket, and the robot gets to come along |
| [`futterdieb`](vorschau/winter/futterdieb_64x16_vorschau.gif) | Winter | The squirrel stuffs all the seeds from the bird feeder into its cheeks, plops into the snow, and the seeds fly out again, so tits and squirrel eat together |
| [`zylinder_nest`](vorschau/winter/zylinder_nest_64x16_vorschau.gif) | Winter | A little bird carries straw after straw under the snowman's top hat, and when he raises it to greet a child, there is a nest with three chicks on his head |
| [`pfuetze_gefroren`](vorschau/winter/pfuetze_gefroren_64x16_vorschau.gif) | Winter | A child jumps into the puddle and soaks the cat, overnight it freezes over, and next morning the cat is ready with an umbrella, but the child just slides across the ice on its bottom |
| [`tiger_schnee`](vorschau/winter/tiger_schnee_64x16_vorschau.gif) | Winter | A tiger from the jungle sees snow for the first time, the hare is already trembling, but the tiger only leaps into the big pile of snow and rolls around in it like a kitten |
| [`orgelbauer`](vorschau/heimat/orgelbauer_64x16_vorschau.gif) | Home region | While the organ builder plays a scale, the smallest pipe pops out and flies away, so the dog sits down in the gap and howls exactly the missing highest note |
| [`hund_tanne`](vorschau/weihnachten/hund_tanne_64x16_vorschau.gif) | Christmas | The dog sniffs at the Christmas tree and has to sneeze, a bauble drops and bounces like a ball, and because that was such fun he sneezes again on purpose until all the baubles are down |
| [`fahrrad_schnee`](vorschau/winter/fahrrad_schnee_64x16_vorschau.gif) | Winter | A child wobbles through the snow on a bicycle and flops into a snow pile, the two skis stuck in it whirl through the air and land right under the wheels, and now the bike glides off in a perfectly straight line |
| [`eisbaer_kissen`](vorschau/winter/eisbaer_kissen_64x16_vorschau.gif) | Winter | The bear cub falls asleep on the big polar bear's back until the penguin's trumpet wakes it and makes it cry, so he puts the trumpet down and snuggles up to them, and the snow tucks all three in |
| [`schneemann_tanzt`](vorschau/silvester/schneemann_tanzt_64x16_vorschau.gif) | New Year's Eve | The fireworks wake the sleeping snowman and he dances hand in hand with the child, then he sleeps again as if nothing had happened, but his hat sits crooked and he winks behind the child's back |
| [`katerauto`](vorschau/weihnachten/katerauto_64x16_vorschau.gif) | Christmas | The cat jumps onto the remote-controlled car and rides lap after lap around the Christmas tree until it crashes into the presents and he tumbles into the empty box, from which he peeks out beaming |
| [`staffelfisch`](vorschau/winter/staffelfisch_64x16_vorschau.gif) | Winter | Three penguins run a relay with a fat fish as the baton, but each takes a bite on the way until the third carries only the bones across the finish line, where the prize is a fish bigger than all three of them |
| [`nussbauch`](vorschau/winter/nussbauch_64x16_vorschau.gif) | Winter | The squirrel tosses all its acorns into the snowman's mouth until his belly is perfectly round, and when the spring sun melts him away, the whole store is lying under his hat |
| [`knopfflug`](vorschau/weihnachten/knopfflug_64x16_vorschau.gif) | Christmas | Santa nibbles cookie after cookie until the golden button pops off his coat, sails in a high arc against the bell and lands right in the face of the snowman who was missing a nose |
| [`kaktusfreund`](vorschau/winter/kaktusfreund_64x16_vorschau.gif) | Winter | The little cactus would so love a hug, but the cat and the bear only get pricked, until along comes the hedgehog, who knows the problem, and the cactus is so happy that a pink blossom pops out of its head |
| [`schneckenumzug`](vorschau/winter/schneckenumzug_64x16_vorschau.gif) | Winter | The snail is moving house, and the mouse fetches a lamp, a bed, a grandfather clock and finally even a whole piano out of its tiny old shell and pushes them all into the new red one, until she crawls wearily into the empty old shell and falls asleep |
| [`guter_vorsatz`](vorschau/silvester/guter_vorsatz_64x16_vorschau.gif) | New Year's Eve | The tomcat vows never to snack on cookies again and sits there with a halo, but his own tail secretly feeds him one after the other until the mouse bursts out laughing |
| [`kurzer_tag`](vorschau/winter/kurzer_tag_64x16_vorschau.gif) | Winter | On the shortest day the sleepy sun in her nightcap will not get up even though the rooster crows; only the mouse's cocoa wakes her, and she shines |
| [`himmelskegel`](vorschau/silvester/himmelskegel_64x16_vorschau.gif) | New Year's Eve | The bear goes bowling, and the pins shoot up into the sky and turn into colourful blossoms, the last one stays put until the mouse rolls her tiny ball against it, and it becomes the biggest of all |
| [`sack_ohne_boden`](vorschau/weihnachten/sack_ohne_boden_64x16_vorschau.gif) | Christmas | Santa searches the very bottom of his sack, vanishes into it head first and pops out of the striped sock across the room, with the parcel for the mouse |
| [`riesenschneemaus`](vorschau/winter/riesenschneemaus_64x16_vorschau.gif) | Winter | The cat chases the mouse, she turns the snow pile into a giant snow mouse, he runs away from it and brings it a cheese, and up between its ears the little mouse sits and laughs |
| [`baum_streckt_sich`](vorschau/weihnachten/baum_streckt_sich_64x16_vorschau.gif) | Christmas | The little Christmas tree is the only one without a star, it stretches past the owl and the cloud right up into the sky, grabs one and snaps back like a rubber band |
| [`wackelturm`](vorschau/winter/wackelturm_64x16_vorschau.gif) | Winter | Mouse and bear pull block after block out of the wobbly tower, it holds to the very end, then the bear jumps for joy so high that the thud brings it all down |
| [`nur_ein_zweig`](vorschau/weihnachten/nur_ein_zweig_64x16_vorschau.gif) | Christmas | Hare and cat take the big Christmas trees, only a tiny one is left for the bear, but to the mouse it is huge, she hangs a bauble on it, and now he beams too |
| [`fuchsschwanz_decke`](vorschau/winter/fuchsschwanz_decke_64x16_vorschau.gif) | Winter | Mouse and hare snuggle up under the sleeping fox's tail, but the hedgehog prickles, so the fox throws his woolly hat over the spines, and everyone fits underneath |
| [`kopf_rollt_ins_tal`](vorschau/winter/kopf_rollt_ins_tal_64x16_vorschau.gif) | Winter | The snowman sneezes so hard that his head rolls down the slope and grows huge on the way, then his little belly slides after it with the hat, and the giant head hops back on top |
| [`kueken_zieht_mit`](vorschau/silvester/kueken_zieht_mit_64x16_vorschau.gif) | New Year's Eve | Bear, hare and mouse tug in vain at the rope of the big bell, only when the tiny chick joins in does it swing and ring, and the fireworks burst |
| [`immer_einer_zu_viel`](vorschau/winter/immer_einer_zu_viel_64x16_vorschau.gif) | Winter | There is only room for three on the sledge, and whenever the fourth jumps on, another one tumbles off, until the mouse hops onto the bear's head and all four whizz away |
| [`sonne_rodelt_ins_tal`](vorschau/winter/sonne_rodelt_ins_tal_64x16_vorschau.gif) | Winter | The winter sun sledges down into the valley with a cheer while the sky behind her turns gold and red, she sets at the bottom, and the moon climbs onto the empty sledge and rides on |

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
| `gifs/` | finished GIFs (64×16) for uploading, by theme: `advent/`, `weihnachten/` (Christmas), `winter/`, `silvester/` (New Year), `heimat/` (Black Forest and Ore Mountains), `szenen/` (scenes), `sonstiges/` (other) — flat in `/opt/matrix/gifs` on the Pi |
| `vorschau/` | 8× enlarged preview GIFs, same theme folders |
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
