#!/bin/bash
set -e

hciconfig hci0 up
hciconfig hci0 piscan

sdptool add --xml=/root/ds4-pi-controller/config/ds4_sdp.xml

export PYTHONPATH=/root/ds4-pi-controller/src

/root/ds4-pi-controller/venv/bin/python /root/ds4-pi-controller/src/main.py