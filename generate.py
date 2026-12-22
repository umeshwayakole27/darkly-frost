"""Generate independent Plasma styles from the pinned Darkly source tree."""
import configparser
import json
import shutil
import sys
from pathlib import Path
from xml.dom import minidom

PANEL = "widgets/panel-background.svg"
WIDGET = "widgets/background.svg"
FILES = (PANEL, "dialogs/background.svg", WIDGET, "widgets/tooltip.svg")
SOLID = ("1",) * 4
STYLES = {
    "darkly-frost-adaptive": ("Darkly Frost (Adaptive)", ("0.64", "0.74", "0.76", "0.82")),
    "darkly-frost-air-adaptive": ("Darkly Frost Air (Adaptive)", ("0.46", "0.51", "0.62", "0.70")),
    "darkly-frost-opaque": ("Darkly Frost (Opaque)", SOLID),
}
SLICES = "center top bottom left right topleft topright bottomleft bottomright".split()


def properties(node):
    return dict(item.strip().split(":", 1) for item in node.getAttribute("style").split(";") if item.strip())


def paint(node, **values):
    style = properties(node)
    style.update(values)
    node.setAttribute("style", ";".join(f"{k}:{v}" for k, v in style.items()))


def transform(source, path, alpha):
    doc = minidom.parse(str(source / path))
    ids = {n.getAttribute("id"): n for n in doc.getElementsByTagName("*") if n.hasAttribute("id")}
    doc.insertBefore(doc.createComment(" Modified 2026-12-22 for Darkly Frost. Flat frame fills. "), doc.documentElement)
    for key in SLICES:
        part = ids[key]
        shapes = [c for c in part.childNodes if c.nodeType == c.ELEMENT_NODE] if part.localName == "g" else [part]
        fills, edges = [], []
        for shape in shapes:
            css = properties(shape)
            color = css.get("fill", "")
            opacity = float(css.get("opacity", 1))
            if color.startswith("url(") and path == WIDGET:
                continue  # Outside the body, used to draw the soft widget shadow.
            if color == "currentColor" and opacity == 1 and shape.getAttribute("class") == "ColorScheme-Background":
                fills.append(shape)
            elif (color == "#ffffff" and key.startswith("top") and opacity in (0.15, 0.2, 0.3)) or (
                color == "currentColor" and key in ("left", "right", "bottom") and opacity in (0.5, 0.85)
            ):
                edges.append(shape)
            else:
                raise ValueError(f"Review new artwork in {path} {key}: {css}")
        expected = key.startswith("top") or (path != WIDGET and key in ("left", "right", "bottom"))
        if len(fills) != 1 or len(edges) != int(expected):
            raise ValueError(f"Upstream changed {path} {key}. Recheck fills and rim removal.")
        for edge in edges:
            part.removeChild(edge)
        paint(fills[0], opacity=alpha)
    if "thick-center" in ids:
        paint(ids["thick-center"], **{"fill-opacity": alpha})
    if path == WIDGET:
        paint(ids["stop1"], **{"stop-opacity": "0.18"})
    return doc.toxml(encoding="UTF-8")


# Decorative white overlays only. Retain task state colors, progress, expander
# glyphs, tab accents, handle bodies and the geometry of every public SVG ID.
CONTROL_RIMS = {
    "widgets/tasks.svg": ("0.2", {
        "path1", "rect1", "path34", "path1-2", "rect1-3", "path34-2",
        "path1-4", "rect1-5", "path34-5", "path1-6", "rect1-1", "path34-9",
    }),
    "widgets/tabbar.svg": ("0.3", {"rect21", "path22", "path1", "rect21-0", "path22-5", "path1-3"}),
    "widgets/slider.svg": ("0.2", {"path1", "path2"}),
    "widgets/switch.svg": ("0.3", {"circle13", "path15"}),
}


def flatten_control(asset, relative):
    opacity, expected = CONTROL_RIMS[relative]
    doc = minidom.parse(str(asset))
    ids = {n.getAttribute("id"): n for n in doc.getElementsByTagName("*") if n.hasAttribute("id")}
    doc.insertBefore(doc.createComment(" Modified 2026-12-22 for Darkly Frost. Flat controls. "), doc.documentElement)
    for key in sorted(expected):
        node = ids[key]
        style = properties(node)
        fill = style.get("fill", "")
        white = fill == "#ffffff"
        if fill.startswith("url(#") and fill.endswith(")"):
            gradient = ids[fill[5:-1]]
            ref = gradient.getAttribute("xlink:href")
            if ref.startswith("#"):
                gradient = ids[ref[1:]]
            stops = gradient.getElementsByTagName("stop")
            white = bool(stops) and all(properties(stop).get("stop-color") == "#ffffff" for stop in stops)
        if node.localName not in ("rect", "path") or not white or style.get("opacity") != opacity:
            raise ValueError(f"Review control overlay in {relative} {key}")
        node.parentNode.removeChild(node)
    return doc.toxml(encoding="UTF-8")


def generate(root, output, version):
    source = root / "desktoptheme"
    config = configparser.ConfigParser()
    config.optionxform = str
    config.read(source / "plasmarc")
    metadata = json.loads((source / "metadata.json.in").read_text())
    for ident, (name, values) in STYLES.items():
        dest = output / ident
        dest.mkdir(parents=True)
        opaque = values == SOLID
        metadata["KPlugin"].update(Id=ident, Name=name, Version=version,
            Description="Flat-edged Plasma backgrounds derived from Darkly by Bali10050.",
            Website="https://github.com/umeshwayakole27/darkly-frost")
        (dest / "metadata.json").write_text(json.dumps(metadata, indent=4) + "\n")
        config["BlurBehindEffect"]["enabled"] = str(not opaque).lower()
        config["AdaptiveTransparency"]["enabled"] = str(not opaque).lower()
        with (dest / "plasmarc").open("w") as stream:
            config.write(stream, space_around_delimiters=False)
        shutil.copyfile(root / "COPYING", dest / "COPYING")
        for directory in ("widgets", "dialogs"):
            for asset in (source / directory).glob("*.svg*"):
                if asset.suffix not in (".svg", ".svgz") or str(asset.relative_to(source)) in FILES:
                    continue
                target = dest / asset.relative_to(source)
                target.parent.mkdir(parents=True, exist_ok=True)
                relative = str(asset.relative_to(source))
                if relative in CONTROL_RIMS:
                    target.write_bytes(flatten_control(asset, relative))
                else:
                    shutil.copyfile(asset, target)
        for path, alpha in zip(FILES, values, strict=True):
            normal = transform(source, path, alpha)
            solid = transform(source, path, "1")
            for prefix in ("", "translucent", "solid", "opaque"):
                target = dest / prefix / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(solid if prefix in ("solid", "opaque") else normal)


if __name__ == "__main__":
    generate(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3])
