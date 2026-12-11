#!/bin/zsh
# KI für die Matrix (pi/KI.md: Tagesregie, Szene des Tages, Blindtest) auf den Raspberry Pi bringen.
#
#   werkzeug/ki_einspielen.sh            Programme kopieren, Timer einschalten, Wächter neu starten
#   werkzeug/ki_einspielen.sh zurueck    Timer aus, Programm löschen: es gilt wieder nur der Wechselplan
#
# Braucht lokal/matrix.env (PI=ssh-Ziel) und den KI-Zugang aus werkzeug/wunsch_einspielen.sh (pi/WUNSCH.md).
# Der Wächter lädt nach dem Neustart neu; am besten ausführen, wenn die Matrix aus ist.
set -euo pipefail
cd "$(dirname "$0")/.."
PI=$(grep '^PI=' lokal/matrix.env | cut -d= -f2-)
DIENSTE=(matrix-szene.service matrix-szene.timer matrix-regie.service matrix-regie.timer)
PROGRAMME=(matrix_ki.py matrix_blindtest.py matrix_szene.py matrix_regie.py matrix_waechter.py)
ssh -o ConnectTimeout=5 $PI true || { echo "Pi $PI nicht erreichbar (nur im Heimnetz)"; exit 1; }

case "${1:-}" in
zurueck)
    ssh $PI 'systemctl disable --now matrix-szene.timer matrix-regie.timer 2>/dev/null
        systemctl stop matrix-szene.service matrix-regie.service 2>/dev/null
        rm -f /var/lib/matrix-waechter/regie.json /var/lib/matrix-waechter/szene.json'
    echo "KI aus, es gilt der Wechselplan (der Wächter braucht dafür keinen Neustart)."
    ;;
"")
    ssh $PI 'test -f /etc/matrix-wunsch.env' || { echo "Erst: werkzeug/wunsch_einspielen.sh zugang"; exit 1; }
    for p in $PROGRAMME; do scp -q pi/$p $PI:/opt/matrix/; done
    for p in basis figuren baukasten; do scp -q animationen/$p.py $PI:/opt/matrix/animationen/; done
    scp -q gifs/README.md $PI:/opt/matrix/gifs/
    for d in $DIENSTE; do scp -q pi/$d $PI:/etc/systemd/system/; done
    ssh $PI 'systemctl daemon-reload && systemctl restart matrix-waechter && systemctl enable --now matrix-szene.timer matrix-regie.timer && systemctl --no-pager list-timers "matrix-*"'
    ;;
*) sed -n '2,8p' "$0"; exit 2;;
esac
