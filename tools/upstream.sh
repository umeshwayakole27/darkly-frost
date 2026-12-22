#!/usr/bin/env bash
# Report new upstream revisions without editing pins or running upstream code.
set -euo pipefail
cd "$(dirname "$0")/.."
pin=$(sed -n 's/^_commit=//p' PKGBUILD)
url=$(sed -n 's/^source=.*::git+\([^#]*\)#.*/\1/p' PKGBUILD)
[[ $pin =~ ^[a-f0-9]{40}$ && $url == https://github.com/* ]] || exit 1
refs=$(git ls-remote --sort=-version:refname "$url" HEAD 'refs/tags/*')
head=$(awk '$2=="HEAD"{print $1}' <<<"$refs")
tag=$(awk '$2 ~ /^refs\/tags\/v?[0-9]+\.[0-9]+\.[0-9]+$/ {print $2;exit}' <<<"$refs")
printf 'Pinned %s\nUpstream HEAD %s\nLatest stable tag %s\n' "$pin" "$head" "${tag:-unknown}"
if [[ -n $tag ]]; then
    commit=$(awk -v t="$tag" '$2==t{ref=$1} $2==t"^{}"{peeled=$1} END{print peeled?peeled:ref}' <<<"$refs")
    echo "Release commit $commit"
    if [[ $pin != "$commit" ]]; then
        echo "Review ${url%.git}/compare/$pin...$commit"
        if [[ ${1:-} == --check ]]; then exit 3; fi
    fi
elif [[ ${1:-} == --check ]]; then
    echo "No stable tag detected. Review tags manually." >&2
    exit 2
fi
