#!/bin/bash
# Start a virtual display if no display is available
if [ -z "$DISPLAY" ]; then
    Xvfb :99 -screen 0 1000x800x24 &
    XVFB_PID=$!
    export DISPLAY=:99
    sleep 0.5
fi

cd "$(dirname "$0")"
python3 "Main Game.py"

# Clean up virtual display if we started it
if [ -n "$XVFB_PID" ]; then
    kill $XVFB_PID 2>/dev/null
fi
