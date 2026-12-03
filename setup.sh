#!/usr/bin/env bash
set -e
for c in python3 node npm ffmpeg; do command -v $c >/dev/null || echo "Missing: $c"; done
command -v google-chrome >/dev/null || command -v chromium >/dev/null || command -v chromium-browser >/dev/null || echo "Missing: Chrome/Chromium"
command -v hyperframes >/dev/null || npm install -g hyperframes || echo "HyperFrames install manually karo aur HYPERFRAMES env set karo"
command -v espeak-ng >/dev/null || echo "Optional: espeak-ng install karo local TTS ke liye"
echo "Setup check done. Run: python3 auto/make_video.py auto/test-script.txt demo"
