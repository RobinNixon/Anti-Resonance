# Carrier-Period Anti-Resonance in Cellular Automata

**Why Temporal Sampling at Period Multiples Minimizes Information Distinguishability on Oscillatory Backgrounds**

## Overview

This repository contains the paper, code, and data for research demonstrating carrier-period anti-resonance in cellular automata under temporal filtering.

**Key Finding**: When information is encoded as a defect on an oscillatory carrier, distinguishability is minimized at depths d ≡ 0 (mod P), where P is the carrier period. This is the opposite of what intuition might suggest—sampling in sync with the carrier reduces, rather than enhances, information visibility.

## Repository Structure

```
├── paper.pdf                    # Compiled paper
├── README.md                    # This file
├── figures/                     # Paper figures
├── data/                        # Experimental results (CSV)
├── code/                        # Simulation and analysis code
└── discussion/                  # Extended discussion topics
```

## Quick Summary

| Carrier Period | Worst Depth | Best Depth | Effect Size |
|---------------|-------------|------------|-------------|
| P = 2         | d = 0 (mod 2) | d = 1 (mod 2) | ~2.6x Hamming ratio |
| P = 4         | d = 0 (mod 4) | d = 2 (mod 4) | -3.2 distinguishability |

## Key Concepts

- **Carrier**: An oscillatory background pattern (e.g., Rule 54's ether)
- **Defect**: A localized perturbation encoding information
- **Anti-resonance**: Reduced distinguishability at period-multiple depths
- **Phase normalization**: Subtracting the expected carrier to isolate defect signal

## Running the Code

```bash
cd code
python analysis.py
```

This generates CSV files in `data/` with experimental results.

## Research Series

This paper is part of a seven-paper research series exploring computation, self-organization, and robustness in discrete dynamical systems.

| # | Paper | Repository | Key Contribution |
|---|-------|------------|------------------|
| 1 | The Five-Bit Threshold | [UCT](https://github.com/RobinNixon/UCT) | Minimum complexity for universal computation |
| 2 | Stickiness and Control | [Stickiness](https://github.com/RobinNixon/Stickiness) | Hidden state as mechanism for Control |
| 3 | Self-Maintenance | [Self-Maintenance](https://github.com/RobinNixon/Self-Maintenance) | 83.7% of ECA rules are life-like under stickiness |
| 4 | Substrate Leakiness | [Leakiness](https://github.com/RobinNixon/Leakiness) | Two-axis predictive framework (R² = 0.96) |
| 5 | Structural Invariants | [Invariants](https://github.com/RobinNixon/Invariants) | Basin criterion for survival under filtering |
| **6** | **Anti-Resonance** | **[Anti-Resonance](https://github.com/RobinNixon/Anti-Resonance)** | Carrier-period modulation of visibility |
| 7 | Orthogonal Robustness | [Robustness](https://github.com/RobinNixon/Robustness) | Unified framework: four independent axes |

## Citation

If you use this work, please cite the paper (see anti-resonance.pdf for full reference).

## License

MIT License
