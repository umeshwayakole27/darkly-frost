<div align="center">

# Darkly Frost

Three Plasma styles with flat edges, soft shadows and your KDE color scheme.

[![Arch package](https://github.com/umeshwayakole27/darkly-frost/actions/workflows/arch.yml/badge.svg?branch=main)](https://github.com/umeshwayakole27/darkly-frost/actions/workflows/arch.yml)
![Platform](https://img.shields.io/badge/KDE%20Plasma-6-1D99F3?logo=kde&logoColor=white)
[![License](https://img.shields.io/badge/license-GPL--2.0-64748B)](LICENSE)

[Choose a style](#choose-a-style) · [Install](#install) · [Panel settings](#panel-settings) · [Maintenance](docs/maintenance.md) · [Report an issue](https://github.com/umeshwayakole27/darkly-frost/issues/new)

</div>

## Choose a style

Start with **Frost** for everyday use. Choose **Air** to see more of your wallpaper, or **Opaque** to keep text readable over busy backgrounds.

| Plasma Style | Panel | Popups | Widgets | Tooltips |
| --- | ---: | ---: | ---: | ---: |
| Darkly Frost (Adaptive) | 64% | 74% | 76% | 82% |
| Darkly Frost Air (Adaptive) | 46% | 51% | 62% | 70% |
| Darkly Frost (Opaque) | 100% | 100% | 100% | 100% |

These percentages show **background opacity**. Both adaptive styles also include fully opaque panel artwork.

Frost removes bright top edges and dark side strips from Plasma backgrounds. Task buttons, tabs, sliders and switches lose their white bevels while keeping state colors and progress indicators.

You can use Frost with any application style or window decoration. [Darkly](https://github.com/Bali10050/Darkly) is optional. For browser window corners, see [KWin Undecorated Corners](https://github.com/umeshwayakole27/kwin-undecorated-corners).

## Install

### Arch Linux

With Git and `base-devel` installed, review the [PKGBUILD](PKGBUILD) and run these commands as your regular user.

```sh
git clone --depth 1 https://github.com/umeshwayakole27/darkly-frost.git
cd darkly-frost
makepkg -si
```

> [!TIP]
> **On a metered connection?** The artwork and license fit in a 34 KB archive inside this repository. Since `1.0.1-2`, building Frost never clones Darkly. Once the build dependencies are installed, you can rebuild offline with `makepkg -Cf`.

### Manual install on Plasma 6

1. Open the [main branch builds](https://github.com/umeshwayakole27/darkly-frost/actions/workflows/arch.yml?query=branch%3Amain) and select a successful run. Download **darkly-frost-styles** under **Artifacts**.
2. Extract the three style folders directly into `~/.local/share/plasma/desktoptheme/`. Each folder should contain its own `metadata.json`.
3. Reopen System Settings. If you later install the Arch package, move these manual copies outside the theme directory so they don't override package updates.

The **darkly-frost-arch** artifact contains the Arch package instead. GitHub retains both downloads for 30 days after each successful main build.

## Panel settings

1. Open **System Settings → Colors & Themes → Plasma Style**. Select a Frost style and click **Apply**.
2. For either adaptive style, enable **Blur** under **Desktop Effects**. KWin controls the blur strength.
3. Right-click the panel, choose **Enter Edit Mode**, then open the panel's **Opacity** settings.

| Panel mode | What you'll see |
| --- | --- |
| Adaptive | The panel becomes solid when a window touches it and translucent when the window moves away. |
| Translucent | The panel keeps the selected style's base opacity. |
| Opaque | The panel stays solid. Popups and widgets keep their own opacity. |

Set each panel independently. To make **all four backgrounds** solid, choose **Darkly Frost (Opaque)** in Plasma Style.

<details>
<summary><strong>Troubleshooting</strong></summary>

- **Panel always solid** — Check that you selected an adaptive style. Set the panel to Translucent and move any maximized window away.
- **Background transparent but sharp** — Check the KWin Blur effect. Plasma can draw desktop widgets directly on the wallpaper without a separate blur surface.
- **An update looks unchanged** — Check for duplicate style folders under `~/.local/share/plasma/desktoptheme/`. Select another style and switch back.
- **A line remains inside an app** — Applications and individual widgets can draw their own borders and separators independently of the Plasma theme.

</details>

## Update or remove

From your existing clone, use the following command. The guard stops an old checkout from downloading the full Darkly repository if the update fails.

```sh
git pull --ff-only && grep -q 'frost-artwork.tar.xz' PKGBUILD && makepkg -Csi
```

To uninstall, switch to another Plasma Style first. For the Arch package, run `sudo pacman -R darkly-frost`. For a manual install, remove only the three folders you extracted.

## Development

[generate.py](generate.py) defines the opacity profiles. Run `bash tests/offline.sh` to verify the bundled sources and package layout. The [maintenance guide](docs/maintenance.md) covers artwork updates, rendering tests and migrating the optional Darkly installation to `darkly-git`.

Based on [Darkly v0.6.1 by Bali10050](https://github.com/Bali10050/Darkly/tree/v0.6.1/desktoptheme). Upstream credits Nostrum – Future Retro, ChromeOS Plasma, Breeze and Andromeda Plasma. Distributed under [GPL-2.0](LICENSE).
