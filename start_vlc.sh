#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMAGE_PATH="$SCRIPT_DIR/lilith.JPG"
VLC_OPTS="--fullscreen --loop --random --aout=alsa --alsa-audio-device=default"

is_running() { pgrep -x "$1" > /dev/null; }

show_fallback() {
    is_running fbi || fbi -T 1 -noverbose "$IMAGE_PATH" &
}

hide_fallback() {
    pkill fbi 2>/dev/null || true
}

while true; do
    # Re-scan each iteration so USB drives inserted after startup are detected
    mapfile -t MEDIA_FILES < <(find /media/ -maxdepth 2 -type f 2>/dev/null)

    if [ ${#MEDIA_FILES[@]} -eq 0 ]; then
        show_fallback
    elif ! is_running vlc; then
        hide_fallback
        # Run VLC in the foreground; loop restarts it when it exits
        vlc $VLC_OPTS "${MEDIA_FILES[@]}" > /dev/null 2>&1
    fi

    sleep 1
done
