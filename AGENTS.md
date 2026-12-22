# Scope

Build one data-only Arch package. Keep the upstream checkout read-only and
retain attribution. Never write to Darkly, KWin, the user's config or another
package's directories. Keep all style IDs independent of the legacy ZIPs.

## Editing

- Keep makepkg sources local. Refresh the compact snapshot only during a reviewed upstream change. Run bash tests/offline.sh.
- Change opacity in STYLES in generate.py. Keep all nine frame slices uniform.
- Limit edge removal to reviewed body overlays. Preserve color scheme classes,
  shadow geometry, hints, masks and unrelated SVG assets. No global replacements.
- Preserve the solid/widgets/panel-background.svg path used by Plasma 6.8.
- Update verify.py and tests when the contract changes. Read docs/maintenance.md
  before changing the commit pin. Update PKGBUILD hashes and release number.
- Run bash tests/run.sh against a clean Darkly checkout and build with makepkg.
  Report which checks actually ran and whether Plasma was tested interactively.
