"""
tauobservatory.cli
Command-line interface (`tauobservatory`) to verify, launch, export, or locally serve
the air-gapped WebAssembly workbench `TauObservatory v1.0.0` (`10.5281/zenodo.25028499`).
"""

from __future__ import annotations

import argparse
from pathlib import Path

from . import (
    __version__,
    export_standalone_html,
    get_standalone_html_path,
    get_wasm_kernel_bytes,
    launch,
    serve_localhost,
    verify_integrity,
)


def cmd_verify() -> None:
    rep = verify_integrity(raise_on_mismatch=True)
    wasm_len = len(get_wasm_kernel_bytes())
    html_kb = get_standalone_html_path().stat().st_size / 1024.0
    print("=" * 78)
    print(f"  TauObservatory v{__version__} — SHA-256 Air-Gapped Asset Verification (Apache-2.0)")
    print("  Author: Johel Padilla-Villanueva, DrPH | DOI: 10.5281/zenodo.25028499")
    print("=" * 78)
    for name, info in rep.items():
        print(f"  [VERIFIED] {name}")
        print(f"             SHA-256: {info['actual_sha256']}")
    print(f"  Standalone Offline HTML Size : {html_kb:,.1f} KiB (CSP: connect-src 'none')")
    print(f"  64-Bit i64.popcnt WASM Kernel: {wasm_len} bytes (WebAssembly 1.0 magic \\x00asm)")
    print("=" * 78)


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="tauobservatory",
        description="TauObservatory v1.0.0 — Offline Air-Gapped WebAssembly Workbench Launcher",
    )
    parser.add_argument("--version", action="version", version=f"tauobservatory {__version__}")
    sub = parser.add_subparsers(dest="cmd")

    p_launch = sub.add_parser("launch", help="Verify SHA-256 and open TauObservatory in default browser")
    p_launch.add_argument("--no-browser", action="store_true", help="Print file:// URI without opening browser")

    sub.add_parser("verify", help="Verify SHA-256 digests of bundled HTML workbench and 602-byte WASM kernel")

    p_export = sub.add_parser("export", help="Export standalone offline HTML file to a target path")
    p_export.add_argument("output", type=Path, help="Destination file or directory path")

    p_serve = sub.add_parser("serve", help="Serve offline workbench on 127.0.0.1:<port>")
    p_serve.add_argument("--port", type=int, default=8765, help="Localhost port (default: 8765)")
    p_serve.add_argument("--no-browser", action="store_true", help="Do not auto-open browser")

    args = parser.parse_args()
    if args.cmd == "verify":
        cmd_verify()
    elif args.cmd == "export":
        dst = export_standalone_html(args.output)
        print(f"Exported SHA-256 verified standalone workbench to: {dst}")
    elif args.cmd == "serve":
        serve_localhost(port=args.port, open_browser=not args.no_browser)
    else:
        no_browser = getattr(args, "no_browser", False)
        uri = launch(open_browser=not no_browser)
        print(f"TauObservatory v{__version__} ready (SHA-256 verified): {uri}")


if __name__ == "__main__":
    main()
