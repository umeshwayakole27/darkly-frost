# Maintenance and migration

## Keep the floating titlebar while switching to an AUR build

The Frost package owns only three Plasma style directories. Changing the application style package is optional. Keep your working Darkly package archive for rollback. Confirm your AUR recipe builds both the decoration and the KWin effect before switching.

For the darkly-qt6-git package, fetch the current AUR recipe into a fresh directory. Inspect PKGBUILD and any scripts. In that directory run `makepkg -Cs` to build without installing the result. List the output paths with `makepkg --packagelist`. From this repository run the following with the actual non-debug archive path.

```sh
bash tools/check-aur.sh /path/to/darkly-qt6-git.pkg.tar.zst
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
4. Update _commit and bump pkgver or pkgrel. Use `updpkgsums` from pacman-contrib when local sources change. Review checksums. Run `makepkg -Cfs` and test in Plasma. Keep source edits outside makepkg's src directory. Generate .SRCINFO with `makepkg --printsrcinfo > .SRCINFO` if publishing an AUR recipe.
5. Compare a floating panel and an attached panel at 100% and 125% scale against bright and dark wallpapers. Inspect all sides, launcher, tray popup, desktop widget and tooltip. Check the three panel choices and confirm Adaptive both with and without a touching window. Verify Air is more transparent than Frost. Switch back to stock Darkly for comparison.

After a default makepkg build, run `bash tests/render.sh src/styles` with qt6-svg and pkgconf installed. The pixel check covers the straight runs of panel, dialog and tooltip frames. Widget frames include an exterior shadow, so use the XML checks and inspect those visually.
