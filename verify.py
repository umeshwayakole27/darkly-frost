"""Check output without launching or reconfiguring Plasma."""
import configparser
import json
from pathlib import Path
import sys
from xml.etree import ElementTree as ET

from generate import CONTROL_RIMS, FILES, SLICES, SOLID, STYLES, WIDGET


def index(path):
    return {node.get("id"): node for node in ET.parse(path).iter() if "id" in node.attrib}


def css(node):
    return dict(item.split(":", 1) for item in node.get("style", "").split(";") if item)


def verify(root, output):
    source = root / "desktoptheme"
    assert set(p.name for p in output.iterdir()) == set(STYLES)
    count = 0
    for ident, (_, values) in STYLES.items():
        dest = output / ident
        assert json.loads((dest / "metadata.json").read_text())["KPlugin"]["Id"] == ident
        config = configparser.ConfigParser()
        config.read(dest / "plasmarc")
        for section in ("BlurBehindEffect", "AdaptiveTransparency"):
            assert config.getboolean(section, "enabled") == (values != SOLID)
        for original in source.glob("*/*.svg*"):
            path = original.relative_to(source)
            if str(path) in CONTROL_RIMS:
                before, after = index(original), index(dest / path)
                removed = CONTROL_RIMS[str(path)][1]
                assert set(before) - set(after) == removed, path
                for key, node in after.items():
                    assert before[key].attrib == node.attrib, (path, key)
                    assert [n.get("id") for n in node] == [
                        n.get("id") for n in before[key] if n.get("id") not in removed
                    ], (path, key)
            elif str(path) not in FILES:
                assert original.read_bytes() == (dest / path).read_bytes(), path
        for path, normal in zip(FILES, values, strict=True):
            original = index(source / path)
            for prefix in ("", "translucent", "solid", "opaque"):
                target = dest / prefix / path
                nodes = index(target)
                alpha = "1" if prefix in ("solid", "opaque") else normal
                for key in SLICES:
                    part = nodes[key]
                    shapes = list(part) or [part]
                    bodies = [css(n) for n in shapes if not css(n).get("fill", "").startswith("url(")]
                    assert len(bodies) == 1, (target, key)
                    assert bodies[0]["fill"] == "currentColor" and bodies[0]["opacity"] == alpha
                if path != WIDGET:
                    assert "mask-center" in nodes
                if "thick-center" in original:
                    assert css(nodes["thick-center"])["fill-opacity"] == alpha
                for name, node in original.items():
                    if name.startswith(("hint-", "thick-hint-", "shadow-", "mask-")):
                        assert ET.tostring(nodes[name]) == ET.tostring(node), (path, name)
                count += 1
    print(f"Verified {count} SVG frames, metadata, masks, margins and untouched assets.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization")
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
