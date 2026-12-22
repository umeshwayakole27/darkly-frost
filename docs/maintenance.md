# Maintenance and migration

## Keep the floating titlebar while switching to an AUR build

The Frost package owns only three Plasma style directories. Changing the application style package is optional. Keep your working Darkly package archive for rollback. Confirm your AUR recipe builds both the decoration and the KWin effect before switching.

Use **darkly-git**. The [old darkly-qt6-git recipe](https://github.com/archlinux/aur/blob/d3205dd012ee14dac3998f042334fa304d0ed8af/PKGBUILD) is a migration package that depends on [darkly-git](https://github.com/archlinux/aur/blob/31d0e9d716d9f9f5f279132df2e28b4bfd9e4390/PKGBUILD). The old archive does not contain the plugins. The new recipe builds the upstream Git checkout and relies on Darkly's CMake defaults for the decoration and floating-titlebar effect.

In a fresh directory next to the darkly-frost clone, run the following one command at a time. Review the PKGBUILD before building. Use your regular account. The build can install dependencies and leaves your current decoration installed.

```sh
git clone https://aur.archlinux.org/darkly-git.git
cd darkly-git
less PKGBUILD
makepkg -Cs
makepkg --packagelist
```

Use the exact non-debug file path printed above in place of the example path below.

```sh
bash ../darkly-frost/tools/check-aur.sh /path/to/darkly-git.pkg.tar.zst
```

If the helper reports a missing file, keep your working installation. Inspect the recipe for both WITH_DECORATIONS and WITH_KWIN_EFFECT and check CMake output for skipped KWin dependencies. A file check cannot establish ABI compatibility.

If the check succeeds, save work, select Breeze temporarily under Window Decorations and close System Settings. Install the exact reviewed archive using `sudo pacman -U /path/to/package.pkg.tar.zst`. Review pacman's proposed conflict removal. Stop if unrelated packages would be removed. Never force an overwrite. Log out fully, log in, select Darkly again and check Desktop Effects. Run the following in a Wayland session.

```sh
busctl --user call org.kde.KWin /Effects org.kde.kwin.Effects isEffectLoaded s floatingTitlebar
```

Expect `b true` with the effect enabled. Reinstall your saved working build if necessary. Check development packages for actual Git changes with your AUR helper's development update feature. Rebuild native plugins after incompatible KWin changes. Frost itself is SVG data and needs no KWin ABI rebuild.

## Refresh the artwork

1. Run `bash tools/upstream.sh`. Compare the pinned commit with the latest stable release, especially desktoptheme, plasmarc, metadata and new selector directories. The scheduled workflow flags a changed stable tag via a failed check. No automatic merge or installation occurs.
2. If upstream already meets the need, test the stock style before retiring a transformation. When both opacity settings produce the same output, retain just the shared opaque profile. Keep existing style IDs stable across updates.
3. Check out the proposed Darkly commit elsewhere. Run `bash tests/run.sh /path/to/Darkly`. An unfamiliar edge must stop generation for manual review. Inspect any new gradient, mask or margin instead of loosening the check. Update the expected artwork and drift fixture together.
4. Update _commit and bump pkgver or pkgrel. From this repo run
   `python tools/snapshot.py /path/to/Darkly` against the reviewed clean tree at
   that exact revision. Compare `git -C /path/to/Darkly rev-parse HEAD` to _commit
   first. Inspect `tar -tJf frost-artwork.tar.xz` and commit the refreshed archive.
   Keep the archive small and preserve COPYING. No Git clone or remote source
   belongs in the package build. Run `bash tests/offline.sh` after refreshing hashes.
   Use `updpkgsums` from pacman-contrib when local sources change. Review checksums. Run `makepkg -Cfs` and test in Plasma. Keep source edits outside makepkg's src directory. Generate .SRCINFO with `makepkg --printsrcinfo > .SRCINFO` if publishing an AUR recipe.
5. Compare a floating panel and an attached panel at 100% and 125% scale against bright and dark wallpapers. Inspect all sides, launcher, tray popup, desktop widget and tooltip. Check the three panel choices and confirm Adaptive both with and without a touching window. Verify Air is more transparent than Frost. Switch back to stock Darkly for comparison.

After a default makepkg build, run `bash tests/render.sh src/styles` with qt6-svg and pkgconf installed. The pixel check covers the straight runs of panel, dialog and tooltip frames. Widget frames include an exterior shadow, so use the XML checks and inspect those visually.
