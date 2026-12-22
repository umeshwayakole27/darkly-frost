# Darkly Frost

One independent Arch package for Plasma 6. Based on [Darkly by Bali10050](https://github.com/Bali10050/Darkly), initially v0.6.1. The generator removes the bright strip across the top of each frame and the darker side and bottom strips. It retains the rounded geometry, color scheme, mask and soft outer shadow. It also softens the desktop widget shadow and removes the white bevels on task buttons, tabs, slider handles and switches. Task state colors, progress indicators and group arrows remain visible. The result aims for Breeze's quieter edges.

| Plasma Style | Panel | Popups | Widget background | Tooltip |
| --- | ---: | ---: | ---: | ---: |
| Darkly Frost (Adaptive) | 64% | 74% | 76% | 82% |
| Darkly Frost Air (Adaptive) | 46% | 51% | 62% | 70% |
| Darkly Frost (Opaque) | 100% | 100% | 100% | 100% |

Values are base opacity. The two adaptive styles also include full opacity artwork. The third entry combines the two identical opaque variants. Only Plasma backgrounds change. App-drawn borders, widget-specific QML separators and the Darkly window decoration have separate controls.

## Data usage

Starting with 1.0.1-2, the source includes a small compressed snapshot of the
artwork and its license. Building and rebuilding Frost requires no Darkly
checkout or remote sources. Pacman can still download missing dependencies.
The developer release check runs separately. It never runs during installation.

For an existing clone, run this inside the darkly-frost directory.

```sh
git pull --ff-only && grep -q 'frost-artwork.tar.xz' PKGBUILD && makepkg -Csi
```

The guard prevents running the old large download if updating fails. With
dependencies already installed, a local rebuild can use `makepkg -Cf` offline.
Old darkly-upstream caches can be left alone. Never place personal files
under src because clean builds replace it.

## Install on Arch

The [Arch workflow](https://github.com/umeshwayakole27/darkly-frost/actions/workflows/arch.yml) retains two downloadable artifacts for 30 days after successful main builds. Use the Arch package or the standalone styles. For the standalone ZIP, extract the three style folders into `~/.local/share/plasma/desktoptheme/`. Avoid keeping a second copy of the same ID there if you later use the Arch package, since the per-user copy will take priority.

Use a fully updated Arch system with base-devel and Git. Review the recipe and run as your usual user.

```sh
git clone --depth 1 https://github.com/umeshwayakole27/darkly-frost.git
cd darkly-frost
makepkg -si
```

If using the source ZIP, run just the last command in the extracted darkly-frost directory.

1. Reopen System Settings → Colors & Themes → Plasma Style. Choose one of the two entries marked **Adaptive**. The older per-user Frost styles use different IDs and can stay installed.
2. Right-click the panel → Enter Edit Mode → panel settings → Opacity. Pick **Opaque**, **Adaptive** or **Translucent**. Adaptive switches to solid when a window touches the panel. Check each panel separately.
3. Enable the standard **Blur** desktop effect. The theme requests blur where Plasma supports it. KWin controls strength. Try Frost first if text shows through Air.
4. To make the popup and widget surfaces solid too, choose **Darkly Frost (Opaque)**. This entry stays opaque in every panel mode.

No Darkly app style, decoration, KWin binary, desktop settings or user files are installed or changed by the package. To undo, select another Plasma Style and run `sudo pacman -R darkly-frost`.

## Darkly updates

Your regular Darkly installation can track [darkly-git](https://aur.archlinux.org/packages/darkly-git) independently. The old darkly-qt6-git name now points to a migration package. See [maintenance and migration](docs/maintenance.md) before replacing a build that supplies the floating titlebar. To pick up reviewed changes here, use `git pull --ff-only` and `makepkg -Csi` in this directory.

The upstream artwork is GPLv2. Darkly credits Nostrum - Future Retro, ChromeOS Plasma, Breeze and Andromeda Plasma. Generated SVGs include a modification notice. The editable source and license ship with the styles. This is an independent derivative.
