# Execution verification

**Project supervisor: Dr. Zohreh Kaheh.**

The released `run_pipeline.py` compiled and ran the synthetic native checks and the full six-dataset/two-chain native simulation. The supplied 96,000 iterations per chain were retained. Trace completeness, finite values, parameter support and intensity-cache checks passed, and the summary script completed.

Execution receipt: private log `native_final.log`, SHA-256 `8934c96f8ea30aa34487c8c05fc2dee87ae3e10d651441374d0d23c7d1359cc7`. No traces or generated plots are distributed.

These checks cover the inputs and configuration documented here. The results apply to this run only.

R/Rcpp interfaces and extended research experiments are outside this published edition and its verification scope.

## Environment

Python 3.12.14 on Linux. Native code was compiled with GCC 13.3.0 using C++17. Verified Python dependencies are pinned in `requirements.txt`: `matplotlib==3.10.8`, `numpy==2.3.5`, `pandas==2.2.3`, `scipy==1.17.0`.

## Version and archive

[Zenodo archive details](ZENODO_DEPOSIT.md) identify the source commit, version DOI and checksums for the archived release.

## Diagnostic safeguards — 27 December 2026

The Python summaries now mark R-hat and bulk ESS as undefined when a chain or a split chain is constant. Non-finite draws and insufficient chain dimensions are rejected. Undefined diagnostics remain visible in per-dataset CSV status fields and the JSON `undefined_diagnostics` list. JSON aggregate diagnostics use `null`, and CSV aggregate diagnostics are empty, if any contributing diagnostic is undefined; aggregation does not discard those cases.

Eight synthetic Python regression tests cover constant and partially stuck chains, invalid traces, a hand-calculated R-hat reference, ordinary non-degenerate chains, odd-length splitting, and JSON/CSV reporting across healthy and degenerate datasets. These tests and the existing native synthetic checks passed with the pinned Python dependencies on Linux. CI now runs the Python regression suite alongside the native checks. This update did not rerun or alter the archived six-dataset experiment, its contributor credits, or its checksums.
