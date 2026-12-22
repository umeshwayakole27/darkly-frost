#!/usr/bin/env bash
set -euo pipefail
repo=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for build in first second; do
    python "$repo/generate.py" "$1" "$tmp/$build" 1.0.0
    python "$repo/verify.py" "$1" "$tmp/$build"
done
diff -qr "$tmp/first" "$tmp/second"
mkdir "$tmp/bad"
cp -r "$1/desktoptheme" "$1/COPYING" "$tmp/bad/"
sed -i 's/opacity:0.15;fill:#ffffff/opacity:0.42;fill:#ffffff/g' "$tmp/bad/desktoptheme/widgets/panel-background.svg"
if python "$repo/generate.py" "$tmp/bad" "$tmp/drift" 1.0.0 2>"$tmp/err"; then
    echo 'Unexpectedly accepted modified panel artwork.' >&2
    exit 1
fi
grep -q 'Review new artwork' "$tmp/err"
echo "Reproducibility and unexpected artwork checks passed."
