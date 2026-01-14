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

## Citation

If you use this work, please cite the paper (see anti-resonance.pdf for full reference).

## License

Research code provided for academic use.
