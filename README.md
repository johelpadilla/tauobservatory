# `tauobservatory` — Zero-Install, Air-Gapped Client-Side 64-Bit WebAssembly Workbench

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-0B2545.svg)](https://opensource.org/licenses/Apache-2.0)
[![SHA-256 & Pages CI](https://github.com/johelpadilla/tauobservatory/actions/workflows/ci_lean_and_pages.yml/badge.svg)](https://github.com/johelpadilla/tauobservatory/actions/workflows/ci_lean_and_pages.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25028499.svg)](https://doi.org/10.5281/zenodo.25028499)
[![WebAssembly](https://img.shields.io/badge/WASM_1.0-602_B_i64.popcnt-B6862C.svg)](https://doi.org/10.5281/zenodo.25028499)
[![Launch Live Workbench](https://img.shields.io/badge/Launch_Live_in_Browser-Air--Gapped_WASM-1E8449.svg)](https://johelpadilla.github.io/tauobservatory/)

**Author:** Johel Padilla-Villanueva, DrPH (`ORCID: 0000-0002-5797-6931`)  
Department of Environmental Health, Graduate School of Public Health, Medical Sciences Campus, University of Puerto Rico, San Juan, PR, USA (`joel.padilla2@upr.edu`)

> **Launch Live in Browser (Zero Install, 100% Client-Side `CSP: connect-src 'none'`):** [**johelpadilla.github.io/tauobservatory**](https://johelpadilla.github.io/tauobservatory/)

`tauobservatory` distributes and cryptographically verifies (**SHA-256**) the standalone offline scientific workbench **TauObservatory v1.0.0** (`DOI: 10.5281/zenodo.25028499`) with **zero external Python dependencies**:

- **100% Air-Gapped Privacy (`CSP: connect-src 'none'`)**: Zero telemetry, zero cloud uploads, works completely offline via `file://` or `127.0.0.1`.
- **Native 64-Bit WebAssembly `i64.popcnt` Kernel (`taucore_kernel.wasm`, `602 bytes`)**: Evaluates 12.5M–37.5M triads/s directly in the browser (`SHA-256: 23babac60cf7464940d382ebc8c6533cb65654d07674de04b3ff53cf5b672239`).
- **Bilingual (`EN / ES`) & WCAG 2.1 AA Audited Dual Theme (`Light / Dark`)**: Includes 5 pre-loaded real-world SHA-256 benchmark datasets, local `CSV` / `Excel` / `JSON` data ingestion, exact $O(W)$ tridiagonal Wijsman $\Lambda_M$ ceiling, $C^1$ biofouling invariance stress-testing, and 10 one-click guided experiments.

---

## Installation & Usage

```bash
pip install tauobservatory

# Verify SHA-256 digests against Zenodo DOI 10.5281/zenodo.25028499
tauobservatory verify

# Open the air-gapped workbench in your default browser
tauobservatory

# Or export a standalone single-file HTML copy anywhere
tauobservatory export ./TauObservatory_Offline.html

# Or serve locally on 127.0.0.1:8765
tauobservatory serve --port 8765
```

---

## Python API

```python
import tauobservatory

report = tauobservatory.verify_integrity()
wasm_bytes = tauobservatory.get_wasm_kernel_bytes()  # 602-byte WebAssembly i64.popcnt module
uri = tauobservatory.launch(open_browser=False)
```

---

## Citation

```bibtex
@software{padilla_villanueva_2026_tauobservatory,
  author    = {Padilla-Villanueva, Johel},
  title     = {{TauObservatory: A Zero-Install, Air-Gapped Client-Side WebAssembly Workbench for Systemic Tau, Relational-Clock Early Warning, Ordinal Information Limits, and 64-Bit Bitwise Triadic Synergy (v1.0.0)}},
  year      = {2026},
  publisher = {Zenodo},
  version   = {1.0.0},
  doi       = {10.5281/zenodo.25028499},
  url       = {https://doi.org/10.5281/zenodo.25028499}
}
```
