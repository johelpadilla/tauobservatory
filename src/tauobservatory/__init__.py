"""
tauobservatory: Offline Air-Gapped WebAssembly Workbench Launcher & SHA-256 Verifier
Author: Johel Padilla-Villanueva, DrPH (ORCID: 0000-0002-5797-6931)
DOI: 10.5281/zenodo.25028499 | License: Apache-2.0 (Patent-Free, see NOTICE)

Bundles the verified single-file air-gapped workbench
`TauObservatory_v1.0.0_Standalone_Offline.html` (`CSP: connect-src 'none'`, bilingual EN/ES,
WCAG 2.1 AA light/dark modes, 5 real-world SHA-256 benchmark datasets, local CSV/Excel/JSON
loader, and native 602-byte 64-bit WebAssembly `i64.popcnt` kernel `taucore_kernel.wasm`)
with zero external Python dependencies.
"""

from __future__ import annotations

import hashlib
import http.server
import shutil
import socketserver
import webbrowser
from pathlib import Path
from typing import Dict

__version__ = "1.0.0"

STANDALONE_HTML_FILENAME = "TauObservatory_v1.0.0_Standalone_Offline.html"
WASM_KERNEL_FILENAME = "taucore_kernel.wasm"

EXPECTED_SHA256: Dict[str, str] = {
    STANDALONE_HTML_FILENAME: "848ee75d305ac13a94880c4a366705d79b8dc84b85a32bf6b8c41bd7917290aa",
    WASM_KERNEL_FILENAME: "23babac60cf7464940d382ebc8c6533cb65654d07674de04b3ff53cf5b672239",
}


def _assets_dir() -> Path:
    return Path(__file__).resolve().parent / "assets"


def get_standalone_html_path() -> Path:
    """Returns the filesystem path to the bundled air-gapped HTML workbench."""
    path = _assets_dir() / STANDALONE_HTML_FILENAME
    if not path.exists():
        raise FileNotFoundError(f"Missing bundled workbench asset: {path}")
    return path


def get_wasm_kernel_path() -> Path:
    """Returns the filesystem path to the bundled 602-byte 64-bit `i64.popcnt` WebAssembly kernel."""
    path = _assets_dir() / WASM_KERNEL_FILENAME
    if not path.exists():
        raise FileNotFoundError(f"Missing bundled WebAssembly kernel: {path}")
    return path


def get_wasm_kernel_bytes() -> bytes:
    """Returns the raw 602-byte WebAssembly binary (`taucore_kernel.wasm`)."""
    return get_wasm_kernel_path().read_bytes()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_integrity(raise_on_mismatch: bool = True) -> Dict[str, Dict[str, str | bool]]:
    """
    Cryptographically verifies the bundled standalone HTML workbench and 602-byte
    WebAssembly `i64.popcnt` kernel against their Zenodo DOI (`10.5281/zenodo.25028499`) SHA-256 digests.
    """
    report: Dict[str, Dict[str, str | bool]] = {}
    for fname, exp in EXPECTED_SHA256.items():
        fpath = _assets_dir() / fname
        act = sha256_file(fpath)
        ok = act == exp
        report[fname] = {
            "expected_sha256": exp,
            "actual_sha256": act,
            "verified": ok,
        }
        if not ok and raise_on_mismatch:
            raise RuntimeError(f"SHA-256 integrity check failed for {fname}: {act} != {exp}")
    return report


def export_standalone_html(destination: str | Path) -> Path:
    """Verifies SHA-256 integrity and copies the standalone offline HTML workbench to `destination`."""
    verify_integrity(raise_on_mismatch=True)
    src = get_standalone_html_path()
    dst = Path(destination).expanduser().resolve()
    if dst.is_dir():
        dst = dst / STANDALONE_HTML_FILENAME
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return dst


def launch(open_browser: bool = True) -> str:
    """Verifies SHA-256 integrity and opens `TauObservatory` directly via `file://` in the default browser."""
    verify_integrity(raise_on_mismatch=True)
    uri = get_standalone_html_path().as_uri()
    if open_browser:
        webbrowser.open(uri)
    return uri


def serve_localhost(host: str = "127.0.0.1", port: int = 8765, open_browser: bool = True) -> None:
    """Serves the verified offline workbench strictly on `127.0.0.1` for local browser sessions."""
    verify_integrity(raise_on_mismatch=True)
    assets = _assets_dir()
    url = f"http://{host}:{port}/{STANDALONE_HTML_FILENAME}"

    class _QuietHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(assets), **kwargs)

    with socketserver.TCPServer((host, port), _QuietHandler) as httpd:
        print(f"TauObservatory v{__version__} serving air-gapped workbench at: {url}")
        print("Press Ctrl+C to stop.")
        if open_browser:
            webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped TauObservatory local server.")


__all__ = [
    "__version__",
    "STANDALONE_HTML_FILENAME",
    "WASM_KERNEL_FILENAME",
    "EXPECTED_SHA256",
    "get_standalone_html_path",
    "get_wasm_kernel_path",
    "get_wasm_kernel_bytes",
    "verify_integrity",
    "export_standalone_html",
    "launch",
    "serve_localhost",
]
