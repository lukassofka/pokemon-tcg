#!/usr/bin/env bash
# Export every draw.io diagram in this folder to PNG and SVG.
#
# Usage:  design/export.sh
# Needs:  the draw.io desktop app, which includes a command-line exporter:
#         sudo pacman -S drawio-desktop
#
# Output is written next to each diagram: pokemon_tcg.drawio  ->  pokemon_tcg.png, pokemon_tcg.svg


set -euo pipefail                # stop on errors, unset variables and failed pipes

cd "$(dirname "$0")"             # work inside design/

shopt -s nullglob
diagrams=(*.drawio)
if ((${#diagrams[@]} == 0)); then
    echo "error: no .drawio files in $(pwd)" >&2
    exit 1
fi

for diagram in "${diagrams[@]}"; do
    name="${diagram%.drawio}"    # strip the extension: pokemon_tcg.drawio -> pokemon_tcg
    echo "exporting $diagram"
    # 2>/dev/null hides draw.io's harmless graphics warnings; set -e still stops on a real failure
    drawio --export --format png --scale 2 --border 10 --output "$name.png" "$diagram" 2>/dev/null
    drawio --export --format svg --border 10 --output "$name.svg" "$diagram" 2>/dev/null
done

echo "done"
