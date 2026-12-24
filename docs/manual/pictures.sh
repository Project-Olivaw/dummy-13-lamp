#!/usr/bin/env bash
# Draws the manual's pictures. The figure and lamp parts are other people's designs and are not in
# this repository (see LICENSES.md): this script reads them from your own plate files.
#   LAMP_PLATES="/path/to/Dummy 13 Lamp" ./pictures.sh [picture names]
# Needs Blender (BLENDER=... if it is not in /Applications) and uv. Then: ./build.sh docs
set -euo pipefail
cd "$(dirname "$0")"
: "${LAMP_PLATES:?set LAMP_PLATES to the folder with the five 3MF plate files}"
BLENDER="${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}"
WORK="$(mktemp -d)"                 # a fresh folder each run; the system clears it
export LAMP_PARTS="${LAMP_PARTS:-$WORK/parts}" LAMP_RAW="$WORK/raw"
mkdir -p "$LAMP_RAW" img
[[ -f "$LAMP_PARTS/HD.stl" ]] || uv run -q --with trimesh,numpy,scipy,networkx python -I tools/lamp_parts.py "$LAMP_PLATES" "$LAMP_PARTS"
for s in tools/lamp_shots_a.py tools/lamp_shots_b.py tools/lamp_shots_c.py; do
  "$BLENDER" -b --python-exit-code 1 -P "$s" -- "$@" >"$WORK/log" 2>&1 || { grep -E "Error|File \"" "$WORK/log" >&2; exit 1; }
done
[[ $# -gt 0 ]] || uv run -q --with matplotlib,numpy python tools/lamp_diagrams.py img
if compgen -G "$LAMP_RAW/*.png" >/dev/null; then uv run -q --with pillow python tools/lamp_labels.py "$LAMP_RAW" img; fi
