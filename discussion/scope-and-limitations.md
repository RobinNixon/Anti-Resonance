# Scope and Limitations

This document explicitly states the boundaries of the anti-resonance findings to prevent overgeneralization.

## What This Paper Does Claim

1. **Carrier-period anti-resonance exists** in Rule 54 under temporal filtering with oscillatory carriers.

2. **The effect generalizes** from period-2 to period-4 carriers within Rule 54.

3. **Distinguishability is minimized** at depths d ≡ 0 (mod P), where P is the carrier period.

4. **The effect is structural**, not purely a cadence artifact, as it survives phase normalization.

5. **Quiescent backgrounds do not exhibit anti-resonance**, as demonstrated with Rule 110.

## What This Paper Does Not Claim

### Not All CA Exhibit Anti-Resonance

The effect requires an oscillatory carrier. Rules with quiescent or chaotic backgrounds are not expected to show this phenomenon. We tested only Rules 54 and 110; generalization to other rules requires further investigation.

### Not Universal Across Carrier Types

We tested two specific carriers:
- Period-2 ether (standard Rule 54 background)
- Period-4 composite carrier (phase-boundary construction)

Other carrier constructions may behave differently.

### Does Not Preserve Trajectories

Anti-resonance describes information visibility, not trajectory preservation. The temporal filtering still disrupts the detailed evolution of the CA; we measure only whether the defect signal remains distinguishable from the carrier.

### Does Not Apply to Chaotic Regimes

Rule 54's oscillatory ether is a regular, predictable background. Chaotic rules (e.g., Rule 30) have no stable carrier against which to measure defect visibility. The anti-resonance framework does not apply to such systems.

### Does Not Imply Channel Capacity Bounds

While we observe reduced distinguishability at period multiples, we do not compute formal channel capacities or error rates. The connection to information-theoretic quantities remains to be established.

## Boundary Conditions

### Periodic Boundaries

All experiments used periodic boundary conditions. Effects at boundaries in finite systems are not addressed.

### Finite Width

Experiments used width 64. Very narrow or very wide systems may behave differently.

### Bernoulli Filtering Only

We used stochastic (Bernoulli) acceptance with p = 1/d. Deterministic filtering (every d-th step) was not tested and may yield different results.

## Negative Result: Rule 110

Rule 110 showed no anti-resonance in our experiments. This is consistent with the theory (no oscillatory carrier), but does not prove that Rule 110 cannot exhibit anti-resonance under different encodings.

## Falsifiability

The anti-resonance hypothesis is falsifiable:
- Find an oscillatory carrier in Rule 54 that does not show anti-resonance at period multiples
- Find a quiescent carrier that does show anti-resonance
- Demonstrate that time-shuffled controls completely eliminate the residue-class effect

None of these falsifications occurred in our experiments, but they remain possible.
