#!/bin/bash
# ══════════════════════════════════════════════════════════════════
#  launch.sh — ~/.config/polybar/launch.sh
#  Inicia uma barra por monitor detectado via xrandr
# ══════════════════════════════════════════════════════════════════

# Matar instâncias anteriores
killall -q polybar
while pgrep -u "$UID" -x polybar > /dev/null; do sleep 0.1; done

CFG="$HOME/.config/polybar/config.ini"
LOG="/tmp/polybar.log"
> "$LOG"

# Listar monitores conectados
mapfile -t MONITORS < <(xrandr --query | awk '/ connected/ {print $1}')

# Identificar monitor primário
PRIMARY=$(xrandr --query | awk '/ connected primary/ {print $1}')
[ -z "$PRIMARY" ] && PRIMARY="${MONITORS[0]}"

for MON in "${MONITORS[@]}"; do
    if [ "$MON" = "$PRIMARY" ]; then
        MONITOR_PRIMARY="$MON" MONITOR_SECONDARY="" \
            polybar primary --config="$CFG" >> "$LOG" 2>&1 & disown
    else
        MONITOR_PRIMARY="" MONITOR_SECONDARY="$MON" \
            polybar secondary --config="$CFG" >> "$LOG" 2>&1 & disown
    fi
done

echo "Polybar iniciado em: ${MONITORS[*]}"
