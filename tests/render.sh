#!/usr/bin/env bash
# Optional regression check using Arch qt6-svg, qt6-base and pkgconf.
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
flags=$(pkg-config --cflags --libs Qt6Svg Qt6Gui)
c++ -std=c++20 -fPIC "$(dirname "$0")/render.cpp" -o "$tmp/render" $flags
"$tmp/render" "$1"/darkly-frost-*/{,solid/,opaque/,translucent/}{widgets/{panel-background,tooltip},dialogs/background}.svg
