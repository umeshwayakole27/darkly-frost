#!/usr/bin/env bash
# Check the complete set of makepkg inputs and reproduce the build in an empty directory.
set -euo pipefail
cd "$(dirname "$0")/.."
source ./PKGBUILD
[[ ${#source[@]} == 3 && ${#sha256sums[@]} == 3 ]]
[[ ${source[*]} == 'frost-artwork.tar.xz generate.py verify.py' ]]
[[ $(stat -c '%s' frost-artwork.tar.xz) -le 262144 ]]
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for i in "${!source[@]}"; do
    printf '%s  %s\n' "${sha256sums[i]}" "${source[i]}" | sha256sum -c -
    cp "${source[i]}" "$tmp/"
done
cd "$tmp"
srcdir="$tmp"
pkgdir="$tmp/pkg"
tar -xJf frost-artwork.tar.xz
prepare
build
check
package
diff -qr styles pkg/usr/share/plasma/desktoptheme
echo 'Local sources verified. No upstream checkout needed.'
