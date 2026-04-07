# InterVelo_py311

This repository is a compatibility-oriented fork of the original InterVelo project.

Its goal is to make the package easier to build, install, and test in a modern Python environment, especially for:

- Python 3.10 / 3.11
- newer `anndata`, `scanpy`, and `scvelo` versions
- reproducible Docker-based deployment and benchmarking

## What was changed in this fork

This fork only updates the compatibility and reproducibility layer around the original project. The main changes are:

- relaxed packaging constraints such as `python_requires`
- updated dependency ranges for newer Python and single-cell analysis libraries
- adjusted example scripts to match newer preprocessing APIs
- added and maintained Docker/environment setup files for reproducible testing

## What was not changed

This fork does **not** intentionally modify:

- the core InterVelo model design
- the main scientific method
- the original modeling objective
- the primary training logic inside the core package

In other words, this fork is intended for environment compatibility, packaging maintenance, and deployment/testing convenience rather than algorithmic modification.

## Upstream project

The original upstream repository is:

- https://github.com/yurouwang-rosie/InterVelo

This fork exists to support practical installation and validation in newer software stacks.
