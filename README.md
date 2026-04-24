# Z₁₂ Inverse Filter for Nuclear Fusion

**A Geometric Design Principle for Coulomb Coupling Reduction via Z₁₂ Mode Selectivity in Graphene Moiré Supercells**

Johan Hägglund | Independent Researcher, Sweden | April 2026

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

---

## Overview

This repository contains the source code, simulations, and data for the Z₁₂ inverse filter mechanism proposed for nuclear fusion applications. The mechanism uses non-coprime twist angles in twisted bilayer graphene (TBG) to selectively suppress the electromagnetic mode class mediating Coulomb coupling, while leaving the strong nuclear force sector unchanged.

**Key result:** The dual pincer mechanism — simultaneous reduction of α(eff) and increase of α_s/α(eff) — predicts ignition temperatures below the solar core (2.0 MK at M=5 layers) for the optimal composite (TBG θ₄ + Be + D/Pd x=0.667).

## Publications

- **Framework:** [From Weber's Force to Spacetime (Hägglund 2026)](https://doi.org/10.5281/zenodo.19069294)
- **Forward filter (qubits):** Patent filed PRV Sweden 2026
- **Inverse filter (fusion):** This repository (CC BY 4.0)

## Repository Structure

```
z12-inverse-filter-fusion/
├── src/                    # Core library
│   ├── z12_modes.py        # Z₁₂ mode classification and coprimality
│   ├── dual_pincer.py      # Dual pincer equations (α_eff, α_s/α_eff, T_ign)
│   ├── composite.py        # Multi-layer composite screening model
│   └── element_table.py    # Z₁₂ element classification
├── simulations/            # Simulation scripts
│   ├── ignition_scaling.py # T_ign vs M for all substrate configurations
│   ├── loading_ratio.py    # D/Pd loading ratio Z₁₂ classification
│   └── reactor_geometry.py # Spherical reactor filter coverage model
├── tests/                  # Unit tests
│   └── test_z12.py         # Tests for Z₁₂ mode classification
├── data/                   # Reference data and outputs
├── figures/                # Generated figures
├── docs/                   # Documentation and article source
│   └── Hagglund_2026_Inverse_Filter_Fusion.tex
├── requirements.txt
└── LICENSE
```

## Quick Start

```bash
pip install -r requirements.txt
python simulations/ignition_scaling.py
python simulations/loading_ratio.py
```

## Five Falsifiable Predictions

| # | Prediction | Infrastructure |
|---|-----------|---------------|
| P1 | D-D coupling peaks at x=0.333, 0.667; trough at x=0.417 | Pd-D calorimetry |
| P2 | T₂(TBG θ₅) > T₂(TBG θ₄) by ≥2× in superconducting qubit | Existing dilution fridge |
| P3 | Crystal orientation dependence in Pd-D | Single-crystal electrochemistry |
| P4 | TBG θ₄/Be reduces D-T neutron yield vs uncoated Be | Small plasma experiment |
| P5 | Berlinguette Pd-D at x=0.667 > x=0.833 | Existing infrastructure |

**P2 is the critical test** — it validates Z₁₂ mode selectivity without fusion infrastructure.

## License

CC BY 4.0 — free to use, adapt, and implement.

## Contact

Johan Hägglund — jhvardkonsultab@gmail.com
GitHub: [github.com/jhvardkonsultab-hue](https://github.com/jhvardkonsultab-hue)
