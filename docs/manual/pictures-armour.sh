#!/usr/bin/env bash
# Draws the pictures of the armour kits, one Blender run at a time: a 16 GB computer has crashed on this work.
#   LAMP_PARTS=/tmp/lamp-parts ./pictures-armour.sh [picture names]
# Build the kits first (hardware/armour/README.md). LAMP_DEVICE=CPU is slower and needs several GB less memory.
set -euo pipefail
cd "$(dirname "$0")"
: "${LAMP_PARTS:?set LAMP_PARTS to the folder that lamp_parts.py made}"
BLENDER="${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}"
WORK="$(mktemp -d)"
export LAMP_PARTS LAMP_RAW="$WORK/raw" ARMOUR_OUT="${ARMOUR_OUT:-$PWD/../../hardware/armour/out}" SAMPLES="${SAMPLES:-56}"
mkdir -p "$LAMP_RAW" img
if [[ $# -eq 0 ]]; then
  set -- duo line-up accessories
  for k in cathedral kitsune ronin drake halcyon nautilus solflor anubis; do set -- "$@" "kit-$k" "kit-$k-back" "stage-$k" "parts-$k"; done
fi
for n in "$@"; do
  "$BLENDER" -b --python-exit-code 1 -P tools/lamp_armour.py -- "$n" >"$WORK/log" 2>&1 || { grep -E "Error|File \"" "$WORK/log" >&2; exit 1; }
done
uv run -q --with pillow python tools/armour_pics.py "$LAMP_RAW" img
