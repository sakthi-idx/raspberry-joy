#!/bin/bash
set -e

hciconfig hci0 up
hciconfig hci0 piscan

sdptool add --xml=config/ds4_sdp.xml

python3 src/main.py