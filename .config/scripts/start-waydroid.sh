#!/bin/bash

# 1. Mata sessões e janelas anteriores para evitar conflito de socket
waydroid session stop 2>/dev/null
pkill -9 weston 2>/dev/null

# 2. Garante que o container está ativo
sudo waydroid container start &

# 3. Limpa sockets antigos do Wayland para o Weston não subir como 'wayland-2', 'wayland-3'
rm -f /run/user/$(id -u)/wayland-1*

# 4. Inicia o Weston (Ajuste a resolução fina aqui)
weston --width=420 --height=840 &

# 5. Espera o Weston criar o socket
sleep 2

# 6. Força a UI a se conectar no socket correto
export WAYLAND_DISPLAY=wayland-1
waydroid show-full-ui &
