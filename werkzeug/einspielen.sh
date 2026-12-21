#!/bin/zsh
# Animationen und Wechselplan auf den Raspberry Pi bringen.
#
#   werkzeug/einspielen.sh            alle mit Stand „gebaut“ in ideen/IDEEN.md (sonst nur der Plan)
#   werkzeug/einspielen.sh NAME …     nur diese
#
# Braucht lokal/matrix.env (nicht versioniert, Vorlage werkzeug/matrix.env.beispiel): PI=ssh-Ziel und
# die privaten MATRIX_…-Werte. Sie ersetzen beim Kopieren die gleichnamigen Zeilen aus
# pi/matrix-waechter.default, das Ergebnis wird /etc/default/matrix-waechter auf dem Pi.
# Danach: Vorrat anlegen, Dienst matrix-waechter neu starten (den Pi nie neu booten),
# in IDEEN.md „gebaut“ → „eingespielt“. Committet nicht.
# Takt: MATRIX_WECHSEL_MINUTEN (Vorlage, lokal/matrix.env geht vor). Hat sich der Takt gegenüber dem Pi
# geändert, stellt die Tagesregie das Programm für heute im Hintergrund neu zusammen; bis dahin gilt dort
# der neue Wechselplan (ein Programm aus dem alten Takt übergeht der Wächter).
set -e
cd "$(dirname "$0")/.."
[ -f lokal/matrix.env ] || { echo "lokal/matrix.env fehlt (Vorlage: werkzeug/matrix.env.beispiel)"; exit 1; }
PI=$(grep '^PI=' lokal/matrix.env | cut -d= -f2-)
if [ $# -gt 0 ]; then namen=("$@"); else
    namen=(${(f)"$(python3 -c "
for z in open('ideen/IDEEN.md', encoding='utf-8'):
    s = [x.strip() for x in z.strip().strip('|').split('|')]
    if len(s) >= 7 and s[-1] == 'gebaut': print(s[1])")"})
fi
ssh -o ConnectTimeout=5 $PI true || { echo "Pi $PI nicht erreichbar (nur im Heimnetz)"; exit 1; }

# Einstellungen: Plan mit den privaten Koordinaten erzeugen (die Einschaltzeiten hängen am
# Sonnenuntergang des Orts), dann Vorlage + private Werte; die versionierte Vorlage bleibt unverändert.
conf=$(mktemp); vorlage=$(mktemp)
cp pi/matrix-waechter.default "$vorlage"
env $(grep '^MATRIX_' lokal/matrix.env | tr '\n' ' ') python3 pi/plan_erzeugen.py
python3 - "$conf" <<'PY'
import re, sys
s = open("pi/matrix-waechter.default", encoding="utf-8").read()
for z in open("lokal/matrix.env", encoding="utf-8"):
    m = re.match(r"(MATRIX_[A-Z_0-9]+)=(.*)", z.strip())
    if m:
        s, n = re.subn(rf"^{m.group(1)}=.*$", lambda _: f"{m.group(1)}={m.group(2)}", s, flags=re.M)
        if not n:
            s += f"\n{m.group(1)}={m.group(2)}\n"
open(sys.argv[1], "w", encoding="utf-8").write(s)
PY
cp "$vorlage" pi/matrix-waechter.default; rm -f "$vorlage"

echo "Einspielen: ${namen[*]:-(nur Plan und Einstellungen)}"
for n in $namen; do scp -q "$(python3 animationen/ablage.py gif $n)" $PI:/opt/matrix/gifs/; scp -q animationen/$n.py $PI:/opt/matrix/animationen/; done   # im Repo gifs/THEMA/, auf dem Pi flach
scp -q gifs/README.md $PI:/opt/matrix/gifs/    # Beschreibungen für Wunsch, Ansage und Regie: ohne sie sind neue Motive nicht wünschbar
scp -q animationen/erzeugen.py animationen/basis.py $PI:/opt/matrix/animationen/
alt=$(ssh $PI "grep '^MATRIX_GIF_WECHSEL=' /etc/default/matrix-waechter" || true)
neu=$(grep '^MATRIX_GIF_WECHSEL=' "$conf")
scp -q "$conf" $PI:/etc/default/matrix-waechter; rm -f "$conf"
vorrat=""; for n in $namen; do vorrat+=" gifs/${n}_64x16.gif"; done
ssh $PI "cd /opt/matrix && { [ -z '$vorrat' ] || surplife-matrix-ble/.venv/bin/python matrix_upload.py --vorrat$vorrat; } && systemctl restart matrix-waechter"
python3 - $namen <<'PY'
import re, sys
p = "ideen/IDEEN.md"; s = open(p, encoding="utf-8").read()
for n in sys.argv[1:]:
    s = re.sub(rf"^(\| \d+ \| {n} \|.*\| )gebaut( \|)$", r"\1eingespielt\2", s, flags=re.M)
open(p, "w", encoding="utf-8").write(s)
PY
if [ "$alt" != "$neu" ]; then
    echo "Takt geändert: Tagesregie für heute neu (im Hintergrund, Journal: journalctl -u matrix-regie)"
    ssh $PI "systemctl is-enabled --quiet matrix-regie.timer && systemctl start --no-block matrix-regie.service || true"
fi
echo "fertig"
