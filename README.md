# InterVelo_py311

This repository is a compatibility-oriented fork of the original InterVelo project.

The purpose of this fork is to support installation, execution, and reproducibility in a modern software environment, especially for:

- Python 3.10 / 3.11
- newer `anndata`, `scanpy`, and `scvelo` versions
- reproducible Docker-based deployment and benchmarking

## Benchmarking context

This fork is used to support the integration and reproducible execution of InterVelo in the team benchmarking project `VelocityBenchmarking`:

- https://github.com/vikkihuangkexin/VelocityBenchmarking

This statement is provided for provenance and reproducibility only. It should not be interpreted as a methodological modification of InterVelo.

## What was changed in this fork

This fork only updates the compatibility and reproducibility layer around the original project. The main categories of changes are:

- relaxed packaging constraints such as `python_requires`
- updated dependency ranges for newer Python and single-cell analysis libraries
- adjusted example scripts for compatibility with preprocessing API changes in newer `scvelo`, where steps such as `log1p` and highly variable gene selection are no longer bundled into `scv.pp.filter_and_normalize(...)`
- added and maintained Docker/environment setup files for reproducible testing

## What was not changed

This fork does **not** intentionally modify:

- the core InterVelo model design
- the main scientific method
- the original modeling objective
- the primary training logic inside the core package

In other words, this fork is intended for environment compatibility, packaging maintenance, and deployment/testing convenience rather than algorithmic alteration.

For the reviewer-facing benchmark baseline, the scientific core under `InterVelo/*.py` is intended to remain aligned with the upstream implementation, while compatibility work is concentrated in packaging, installation, and example/runtime setup. This separation is intentional for fair method comparison.

## Note on local benchmarking worktrees

During local large-scale benchmarking, small execution-layer adjustments were occasionally tested in separate private working copies for infrastructure troubleshooting only, for example:

- optional `persistent_workers` handling in the PyTorch `DataLoader`, to reduce repeated worker teardown/restart under large-input and memory-constrained runs
- optional execution controls for `scvelo.tl.velocity_graph`, such as `n_jobs`, `backend`, and `show_progress_bar`, to avoid repeated `.nfs*` cleanup errors on network-mounted filesystems when the default parallel backend creates temporary files

These adjustments are runtime or infrastructure-level changes only. They do **not** change the InterVelo model, loss, kinetic parameterization, or the underlying scientific method. Importantly, they are **not included** in this public compatibility fork and are **not required** for the reviewer-facing benchmark release.

## Recommendation for public benchmark release

For public release and reviewer inspection, this repository is intended to serve as the clean compatibility fork. In other words, the public benchmark release keeps the compatibility-related packaging and example updates, while excluding the separate environment-specific runtime patches described above.

## Upstream project

The original upstream repository is:

- https://github.com/yurouwang-rosie/InterVelo

This fork exists to support practical installation and validation in newer software stacks.
