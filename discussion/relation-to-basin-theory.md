# Relation to Basin Theory

This document clarifies the relationship between carrier-period anti-resonance and the basin-based survival analysis from prior work on temporal filtering.

## Prior Work: Basin Theory of Survival

Previous research on temporal filtering in cellular automata focused on **survival**: which structures persist under stochastic acceptance of updates. The key findings were:

1. Structures in large attractor basins are more likely to survive temporal filtering.
2. Survival probability depends on basin geometry, not just structure properties.
3. Deep temporal filtering (low acceptance probability) selects for basin-stable structures.

## This Work: Distinguishability Under Filtering

This paper asks a different question: **when is encoded information most readable** after temporal filtering?

We do not measure whether the defect survives, but whether it remains distinguishable from the carrier background. These are orthogonal concerns:

| Concept | Basin Theory | Anti-Resonance |
|---------|--------------|----------------|
| Question | Does structure survive? | Is information readable? |
| Metric | Survival probability | Phase-normalized distinguishability |
| Depth effect | More filtering → basin selection | d ≡ 0 (mod P) → reduced visibility |
| Mechanism | Attractor dynamics | Phase interference |

## No Contradiction

The two frameworks are complementary, not contradictory:

- **Survival can be high while visibility is low**: A defect might persist (survive) but be absorbed into the carrier phase at period multiples, making it hard to detect.

- **Visibility can be high while survival is uncertain**: A defect might be clearly visible at off-period depths even if its long-term survival is not guaranteed.

## Example: Rule 54 Ether Defect

Consider a single-bit defect in Rule 54's ether:

- **Survival**: The defect creates a propagating disturbance that persists indefinitely (high survival).
- **Visibility at d = 2 (mod 2 = 0)**: The carrier returns to original phase; defect is partially absorbed; low distinguishability.
- **Visibility at d = 3 (mod 2 = 1)**: The carrier is in opposite phase; defect creates contrast; high distinguishability.

Both effects are real and independent.

## Theoretical Implications

Basin theory explains **why some structures persist** under temporal filtering.

Anti-resonance explains **when persisting information is hardest to read**.

Together, they suggest that temporal filtering affects both:
1. The selection of surviving structures (basin dynamics)
2. The phase alignment of surviving information (carrier interference)

## What Remains Unaddressed

The interaction between basin dynamics and anti-resonance is not explored in this paper:

- Do structures in large basins show weaker or stronger anti-resonance?
- Does basin geometry affect the magnitude of the anti-resonance effect?
- Can anti-resonance be used to infer basin properties?

These questions are left for future investigation.

## Summary

Basin theory and anti-resonance address different aspects of temporal filtering:

- **Basin theory**: Survival selection
- **Anti-resonance**: Visibility modulation

There is no contradiction between them. Both contribute to understanding how temporal filtering affects information in dynamical systems.
