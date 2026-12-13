"""Fetch the public ROBOTIS X330 reference into a local, ignored cache."""

import argparse
import hashlib
from pathlib import Path
import tempfile
import urllib.request


CACHE = Path(__file__).resolve().parent / ".cache"
STEP = CACHE / "XL,XC-330.stp"
DRAWING = CACHE / "XL,XC-330.pdf"
# The targets of ROBOTIS downloads 1987 and 1986. See README.md for provenance.
SOURCES = {
    STEP: (
        "https://www.dropbox.com/s/qlzmp8mlvzrxmzu/XL,XC-330.stp?dl=1",
        "e2f7b060801a1d6a21f23bca2554f29a402f7d73b8498cb201c9e6adf3139eb6",
    ),
    DRAWING: (
        "https://www.dropbox.com/s/gxgye7wt5sbt4i4/XL,XC-330.pdf?dl=1",
        "948b707cb26a64501c03fc45b1a9557b69a554dd5d6934f02e8e6f86cf2b46c2",
    ),
}


def verify(path, data):
    """Reject changed STEP revisions, HTML error pages and corrupt downloads."""
    digest = hashlib.sha256(data).hexdigest()
    if digest != SOURCES[path][1]:
        raise ValueError(f"Unexpected SHA-256 {digest} for {path.name}. Verify the vendor revision before use.")


def download(path):
    with urllib.request.urlopen(SOURCES[path][0], timeout=60) as response:
        data = response.read(2_000_000)
    verify(path, data)
    return data


def fetch(path):
    if path.exists():
        verify(path, path.read_bytes())
    else:
        data = download(path)
        CACHE.mkdir(exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=CACHE, delete=False) as handle:
            handle.write(data)
        Path(handle.name).replace(path)
    print(f"Verified {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--drawing", action="store_true", help="Also fetch the dimensioned reference drawing")
    args = parser.parse_args()
    fetch(STEP)
    if args.drawing:
        fetch(DRAWING)
