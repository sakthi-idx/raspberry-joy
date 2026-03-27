#!/bin/bash

PHONE_MAC="XX:XX:XX:XX:XX:XX"

while true; do
    bluetoothctl connect "$PHONE_MAC"
    sleep 5
done