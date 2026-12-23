# Bayesian Spatial Modelling with C++ and Python

This workflow simulates six spatial datasets and fits a Bayesian model to each with two birth–death Markov chains. C++ runs the sampler. Python compiles the native code, checks the saved draws and summarises the traces.

Each chain runs for 96,000 iterations. After a burn-in of 24,000 iterations, the sampler retains every 12th draw. That gives 6,000 draws per chain and 72,000 across all twelve chains.

Dr Zohreh Kaheh designed and supervised the project, taught the methods and contributed to subsequent development. Jingxuan Hu wrote the initial implementation as an undergraduate researcher. [Contributor details](ATTRIBUTION.md)

[Run the workflow](#run) · [Verification](VERIFICATION.md) · [Software DOI](https://doi.org/10.5281/zenodo.23312496) · [Reuse terms](LICENSE_STATUS.md)

## Run

The native workflow was verified on Linux with GCC 13.3.0 and Python 3.12.14. The wrapper expects `g++` on PATH; use `--compiler` to select a compatible compiler. Other operating systems and compilers are outside the documented verification scope. Install `requirements.txt` in an isolated environment, then run from this directory:

```bash
python -m pip install -r requirements.txt
python run_pipeline.py --output outputs
```

The wrapper compiles and runs the native tests, simulates the datasets, runs the chains and summarises the results and checks the generated traces.

Source files:

- `bd_secr_core.hpp`: sampler and input validation.
- `test_bd_secr_core.cpp`: synthetic native checks.
- `run_multidataset_recovery.cpp`: data simulation and sampling.
- `summarize_recovery.py`: summaries and diagnostics of generated outputs.
- `run_pipeline.py`: compilation, execution and integrity checks.

## Scope of the published version

This release covers the native C++ sampler and its Python workflow. The [verification record](VERIFICATION.md) documents the full simulation run. Finite draws and consistent cached calculations alone cannot establish convergence or parameter identifiability. The repository excludes the R/Rcpp interfaces and extended research experiments.

## Continuous checks

[GitHub Actions](https://github.com/DR-ZohrehKaheh/bayesian-spatial-modelling/actions/workflows/checks.yml) compiles the Python sources and runs the C++ tests on synthetic data. These check the retained draw count, the prior-only mean, the intensity cache and rejection of invalid inputs. Use the command above to run the full six-dataset experiment.

## Citation

Kaheh, Z., & Hu, J. (2026). *Bayesian Spatial Modelling with C++ and Python* (Version snapshot-717b3bc) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.23312496

[GitHub citation](CITATION.cff) · [BibTeX](CITATION.bib) · [Archived source commit](https://github.com/DR-ZohrehKaheh/bayesian-spatial-modelling/tree/717b3bc1e143587203edcdd56f2aeb8ae257c6f1) · [Archive checksums](ZENODO_DEPOSIT.md)

Include the commit identifier when citing a later revision. See [reuse terms](LICENSE_STATUS.md) and [contribution requirements](CONTRIBUTOR_RIGHTS.md).

## Questions and corrections

[Report an issue](https://github.com/DR-ZohrehKaheh/bayesian-spatial-modelling/issues) with the version, environment, command and a minimal example. Omit private data, credentials and unpublished results.
