# Bayesian Spatial Modelling with C++ and Python

How many animals might live in an area when a survey detects only some of them? A detector close to an animal’s usual location is more likely to record it than a distant detector. Survey effort and habitat also matter. The model uses counts from multiple locations to estimate population size and the distance over which detection declines.

In a simulation we know the true population and spatial scale. That makes it possible to check how well an estimation method recovers them before interpreting field data. The example below uses simulated counts only.

This workflow simulates six spatial datasets and fits a Bayesian model to each with two birth–death Markov chains. C++ runs the sampler. Python compiles the native code, checks the saved draws and summarises the traces.

Each chain runs for 96,000 iterations. After a burn-in of 24,000 iterations, the sampler retains every 12th draw. That gives 6,000 draws per chain and 72,000 across all twelve chains.

Dr Zohreh Kaheh designed and supervised the project, taught the methods and contributed to subsequent development. Jingxuan Hu wrote the initial implementation as an undergraduate researcher. [Contributor details](ATTRIBUTION.md)

[Run the workflow](#run) · [Verification](VERIFICATION.md) · [Software DOI](https://doi.org/10.5281/zenodo.23312496) · [Reuse terms](LICENSE_STATUS.md)

## Simulation diagnostics

![Two sigma traces and a posterior interval for the first simulated dataset](examples/sampler-check.svg)

The panel shows every 30th retained draw of the spatial scale parameter in simulated dataset 1. Its rank-normalised split R-hat and interval use all 12,000 retained draws for that dataset. Compare the posterior mean with the known generating value, then examine both chains and the other parameters. A single diagnostic cannot establish convergence. Constant chains or split chains produce an explicit undefined diagnostic rather than a reassuring R-hat or ESS value.

For sigma in this example, the generating value was 0.1000, the posterior mean was 0.1064 and the central 95% posterior interval was 0.0840 to 0.1323. Rank-normalised split R-hat was 1.00024 and the estimated bulk effective sample size was about 1,077. These diagnostics describe this run only.

The example was generated from the repository’s C++17 simulation and [Python summaries](summarize_recovery.py) on Windows using LLVM-MinGW and the repository’s pinned Python packages. The compiler option `-D_USE_MATH_DEFINES` enabled the mathematical constants in the supplied header. The archived verification below describes a separate Linux run. The exact random draws can vary with the C++ standard library.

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

The [GitHub Actions workflow](.github/workflows/checks.yml) compiles the Python sources, runs the Python diagnostic regression tests and runs the C++ tests on synthetic data. These check the retained draw count, the prior-only mean, the intensity cache and rejection of invalid inputs. Use the command above to run the full six-dataset experiment.

## Citation

Kaheh, Z., & Hu, J. (2026). *Bayesian Spatial Modelling with C++ and Python* (Version snapshot-717b3bc) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.23312496

[GitHub citation](CITATION.cff) · [BibTeX](CITATION.bib) · [Archive details and checksums](ZENODO_DEPOSIT.md)

Include the commit identifier when citing a later revision. See [reuse terms](LICENSE_STATUS.md) and [contribution requirements](CONTRIBUTOR_RIGHTS.md).

## Questions and corrections

[Report an issue](https://github.com/DR-ZohrehKaheh/bayesian-spatial-modelling/issues) with the version, environment, command and a minimal example. Omit private data, credentials and unpublished results.

