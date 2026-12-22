"""Maintainers only. Pack reviewed Darkly inputs from an existing source tree."""
import hashlib
import io
from pathlib import Path
import re
import sys
import tarfile

repo = Path(__file__).resolve().parents[1]
pin = re.search(r"^_commit=([a-f0-9]{40})$", (repo / "PKGBUILD").read_text(), re.M)[1]
root = Path(sys.argv[1])
paths = [Path("COPYING"), Path("desktoptheme/metadata.json.in"), Path("desktoptheme/plasmarc")]
paths += sorted(p.relative_to(root) for p in (root / "desktoptheme").glob("*/*.svg*")
                if p.parent.name in ("widgets", "dialogs") and p.suffix in (".svg", ".svgz"))
files = {str(p): (root / p).read_bytes() for p in paths}
if any((root / p).is_symlink() for p in paths):
    raise ValueError("Review unexpected symlink")
files["UPSTREAM"] = (pin + "\n").encode()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode="w:xz", format=tarfile.USTAR_FORMAT) as tar:
    for name, data in files.items():
        entry = tarfile.TarInfo("frost-artwork/" + name)
        entry.size = len(data)
        tar.addfile(entry, io.BytesIO(data))
archive = buf.getvalue()
if len(archive) > 256 * 1024:
    raise ValueError("Review unusually large artwork bundle before updating")
(repo / "frost-artwork.tar.xz").write_bytes(archive)
print(len(paths), "files,", len(archive), "bytes,", hashlib.sha256(archive).hexdigest())
