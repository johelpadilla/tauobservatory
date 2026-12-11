from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import tauobservatory


def test_sha256_integrity_and_wasm_header() -> None:
    report = tauobservatory.verify_integrity(raise_on_mismatch=True)
    assert all(bool(v["verified"]) for v in report.values())

    wasm = tauobservatory.get_wasm_kernel_bytes()
    assert len(wasm) == 602
    assert wasm[:4] == b"\x00asm"

    html_text = tauobservatory.get_standalone_html_path().read_text(encoding="utf-8")
    assert "connect-src 'none'" in html_text
    assert "TauObservatory" in html_text


def test_export_and_cli_verify(tmp_path: Path) -> None:
    exported = tauobservatory.export_standalone_html(tmp_path / "out.html")
    assert exported.exists()
    assert tauobservatory.sha256_file(exported) == tauobservatory.EXPECTED_SHA256[tauobservatory.STANDALONE_HTML_FILENAME]

    proc = subprocess.run(
        [sys.executable, "-m", "tauobservatory", "verify"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "[VERIFIED]" in proc.stdout
    assert "602 bytes" in proc.stdout

    proc_launch = subprocess.run(
        [sys.executable, "-m", "tauobservatory", "launch", "--no-browser"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "file://" in proc_launch.stdout
