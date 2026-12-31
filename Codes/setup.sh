#!/bin/bash
# Raspberry Pi OS 64-bit (Bookworm / Trixie)
set -e
cd "$(dirname "$0")"
[ "$(uname -m)" = aarch64 ] || { echo "64-bit Raspberry Pi OS is required"; exit 1; }
sudo apt update
sudo apt install -y python3-picamera2 python3-opencv python3-flask python3-venv
python3 -m venv --system-site-packages venv
venv/bin/pip install ai-edge-litert
sudo tee /etc/systemd/system/nailguard.service >/dev/null <<S
[Unit]
Description=NailGuard
After=network.target
[Service]
User=$USER
WorkingDirectory=$PWD
ExecStart="$PWD/venv/bin/python" app.py
Restart=on-failure
[Install]
WantedBy=multi-user.target
S
sudo systemctl daemon-reload
sudo systemctl enable nailguard
sudo systemctl restart nailguard
echo "NailGuard is running. Open on your phone: http://$(hostname -I | awk '{print $1}'):8000"
