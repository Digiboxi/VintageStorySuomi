#!/usr/bin/env bash
# Tarkistaa, pakkaa ja asentaa käännösmodin.
#   tools/build.sh            tarkista + pakkaa dist/-kansioon
#   tools/build.sh --install  lisäksi kopioi pelin Mods-kansioon (Flatpak ei näe ~/dev-kansiota)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MODS_DIR="${VS_DATA_DIR:-$HOME/.var/app/at.vintagestory.VintageStory/config/VintagestoryData}/Mods"

python3 -I "$ROOT/tools/validate.py" --errors-only --max 20

VERSION=$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"])' "$ROOT/mod/modinfo.json")
ZIP="$ROOT/dist/suomikaannos_${VERSION}.zip"
mkdir -p "$ROOT/dist"
rm -f "$ZIP"
(cd "$ROOT/mod" && zip -q -r -X "$ZIP" modinfo.json assets $( [ -f modicon.png ] && echo modicon.png ))
echo "Pakattu: ${ZIP#$ROOT/} ($(unzip -l "$ZIP" | tail -1 | awk '{print $2}') tiedostoa)"

if [[ "${1:-}" == "--install" ]]; then
	[[ -d "$MODS_DIR" ]] || { echo "Mods-kansiota ei löydy: $MODS_DIR" >&2; exit 1; }
	rm -f "$MODS_DIR"/suomikaannos_*.zip
	cp "$ZIP" "$MODS_DIR/"
	echo "Asennettu: $MODS_DIR/$(basename "$ZIP")"
fi
