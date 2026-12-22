#!/usr/bin/env bash
# Run against a *built* Arch package before confirming any replacement.
set -euo pipefail
if (( $# != 1 )); then echo "Usage: bash tools/check-aur.sh /path/to/darkly-qt6-git-....pkg.tar.zst"; exit 2; fi
files=$(pacman -Qlpq "$1" | sed "s|^/||")
for end in org.kde.kdecoration3/org.kde.darkly.so kwin/effects/plugins/floatingTitlebar.so styles/darkly6.so; do
    if ! grep -Fqx "usr/lib/qt6/plugins/$end" <<<"$files"; then
        echo "Missing $end. Keep the working Darkly build." >&2
        exit 1
    fi
done
echo "Found Qt style, decoration and floatingTitlebar. This checks paths only. Verify loading after login."
