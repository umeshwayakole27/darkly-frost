# Continuous integration

Use a disposable Arch container with read-only repository permissions. Keep
makepkg unprivileged and avoid secrets, auto-publishing or pushing version bumps.
Keep the dependency list aligned with PKGBUILD. A release notification must
not modify the source pin. Test YAML changes with a manual workflow run.
