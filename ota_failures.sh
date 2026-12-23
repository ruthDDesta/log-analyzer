#!/bin/bash
echo "OTA failures in $1:"
grep "ERROR" "$1" | grep -c "ota update"

echo "Failed devices:"
grep "ERROR" "$1" | grep "ota update" | grep -o "#[0-9]*"

echo "Firmware versions of failed devices:"
for dev in $(grep "ERROR" "$1" | grep "ota update" | grep -o "#[0-9]*"); do
echo -n "$dev "
grep "$dev firmware" "$1" | grep -o "firmware=[0-9.]*"
done
