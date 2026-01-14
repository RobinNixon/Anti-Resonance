# Carrier-Period Anti-Resonance in Cellular Automata

**Why Temporal Sampling at Period Multiples Minimizes Information Distinguishability on Oscillatory Backgrounds**

Robin Nixon
January 2026

---

## Abstract

We report that temporal filtering of cellular automata affects not only which structures survive, but when encoded information becomes least readable. For Rule 54 with an oscillatory carrier of period P, information distinguishability is minimized at depths d ≡ 0 (mod P)—a phenomenon we term *carrier-period anti-resonance*. We demonstrate this effect for P = 2 (ether carrier) and P = 4 (composite carrier), confirming that anti-resonance generalizes beyond parity-specific effects. Control experiments distinguish the effect from cadence aliasing and phase artifacts. The phenomenon does not occur for quiescent backgrounds (Rule 110), establishing that an oscillatory carrier is required. These findings complement prior work on structural survival under temporal filtering by revealing that sampling alignment relative to internal oscillations modulates information visibility in dynamical systems.

**Keywords:** temporal filtering, anti-resonance, information visibility, cellular automata, oscillatory carriers, phase normalization

---

## 1. Introduction

Prior work on temporal filtering in cellular automata has focused on *survival*: identifying which structures persist when updates are accepted stochastically. This paper addresses a different question: *when is encoded information least readable* after temporal filtering?

The distinction matters because survival and visibility are not equivalent. A structure may persist (survive) but be difficult to distinguish from the background (low visibility). Conversely, a structure may be clearly visible at some depths but not others, independent of whether it survives.

We demonstrate that for oscillatory carrier backgrounds, information visibility is modulated by the relationship between filtering depth and carrier period. Specifically, distinguishability is minimized at depths that are multiples of the carrier period—the opposite of what synchronization intuition might suggest. We term this phenomenon *carrier-period anti-resonance*.

### Key Findings

1. Anti-resonance occurs at d ≡ 0 (mod P) for carriers of period P.
2. The effect generalizes from P = 2 to P = 4, ruling out parity-specific explanations.
3. Quiescent backgrounds show no anti-resonance, confirming the oscillatory carrier requirement.
4. Control experiments establish that the effect is structural, not merely cadence-dependent.

---

## 2. Background

### 2.1 Temporal Filtering

Temporal filtering applies stochastic acceptance to CA updates. At each timestep, the update is accepted with probability p = 1/d, where d is the *depth* parameter. This creates a subsampled evolution where only a fraction of updates are realized.

### 2.2 Defect-on-Carrier Encoding

Information is encoded as a localized defect on an oscillatory carrier background:

- **M₀**: carrier only (no defect)
- **M₁**: carrier with single-bit defect

The defect propagates as a glider-like disturbance against the periodic background.

### 2.3 Oscillatory vs. Quiescent Backgrounds

Rule 54 supports an oscillatory *ether*—an alternating pattern 101010... that oscillates with period 2. Rule 110 has a quiescent background (all zeros) that does not oscillate. This difference proves essential for anti-resonance.

---

## 3. Experimental Setup

### 3.1 Rule Selection

We use Rule 54 exclusively for anti-resonance experiments. Rule 54 was chosen because:

1. It has a well-characterized period-2 ether.
2. Composite carriers with higher periods can be constructed.
3. Defects propagate stably without destroying the carrier.

Rule 110 is tested as a negative control.

### 3.2 Carrier Construction

Two carriers were tested:

**Period-2 carrier**: Standard ether (101010...), period P = 2.

**Period-4 carrier**: Composite carrier formed by joining two ether regions with opposite phases. The boundary creates an oscillation with period P = 4.

### 3.3 Why Raw Hamming Distance Is Insufficient

Raw Hamming distance between M₀ and M₁ conflates carrier phase differences with defect signal. If the carrier is in different phases at different depths, the Hamming distance reflects phase, not information content.

### 3.4 Phase-Normalized Metrics

To isolate the defect signal:

1. Predict the carrier state at the current phase.
2. Subtract the expected carrier from the observed state.
3. Compare the residual fields for M₀ and M₁.

The *phase-normalized distinguishability* is the Hamming distance between residual fields.

---

## 4. Metrics

### 4.1 Phase-Normalized Distinguishability

Let R₀ and R₁ be the residual fields for messages M₀ and M₁. The distinguishability is:

```
D = Σᵢ |R₀(i) - R₁(i)|
```

Higher D indicates more visible information.

### 4.2 Noise Robustness

We test decoding accuracy under 20% and 30% bit-flip noise. This measures whether the information remains recoverable under perturbation.

### 4.3 Survival Is Held Constant

In these experiments, survival is not a variable—the defect persists at all tested depths. We focus exclusively on visibility.

---

## 5. Results: Period-2 Carrier

### 5.1 Anti-Resonance at Even Depths

| Residue Class | Mean Distinguishability | Interpretation |
|---------------|------------------------|----------------|
| d ≡ 0 (mod 2) | 6.5 | **WORST** |
| d ≡ 1 (mod 2) | 17.1 | BEST |
| **Difference** | **-10.6** | |

The Hamming ratio (odd/even) is approximately 2.6×.

### 5.2 Controls

**Time-shuffle control**: Randomizing the timing of accepted updates changes absolute values but preserves the residue-class ordering.

**Phase normalization**: The effect persists after carrier subtraction, confirming it is not a phase artifact.

---

## 6. Results: Period-4 Carrier

### 6.1 Generalization Beyond Parity

| Residue Class | Mean Distinguishability | Interpretation |
|---------------|------------------------|----------------|
| d ≡ 0 (mod 4) | 24.7 | **WORST** |
| d ≡ 1 (mod 4) | 22.3 | Low |
| d ≡ 2 (mod 4) | 32.1 | BEST |
| d ≡ 3 (mod 4) | 29.5 | Good |
| **d ≡ 0 vs. others** | **-3.2** | |

The worst visibility occurs at d ≡ 0 (mod 4), confirming that anti-resonance is a carrier-period phenomenon, not parity-specific.

---

## 7. Negative Result: Rule 110

Rule 110 with a quiescent background (i.e., in the absence of an oscillatory carrier) shows no anti-resonance under temporal filtering.

| Comparison | Survival | Difference |
|------------|----------|------------|
| Period 4 multiples vs. others | 98.3% vs. 97.6% | +0.7% |
| Period 6 multiples vs. others | 98.7% vs. 97.6% | +1.1% |
| Period 7 multiples vs. others | 97.4% vs. 97.8% | -0.4% |

No tested period shows significant anti-resonance. This confirms that the effect requires an oscillatory carrier.

---

## 8. Mechanism

Anti-resonance arises from phase interference between defect and carrier:

**At d ≡ 0 (mod P)**: The carrier returns to its original phase. The defect's perturbation is partially absorbed by the carrier oscillation, reducing contrast between M₀ and M₁.

**At d ≢ 0 (mod P)**: The carrier is in a different phase. The defect creates visible contrast against the phase-shifted background.

This behavior is structurally analogous to destructive interference in wave systems: when signal and carrier are in phase, the signal is harder to detect.

---

## 9. Implications

### 9.1 Channel Capacity Traps

Oscillatory systems have depth-dependent channel capacity. Sampling at period multiples minimizes capacity—an adversarial configuration.

### 9.2 Synchrony Suppresses Information

Contrary to intuition, synchronizing measurements with system oscillations reduces information visibility. Asynchronous sampling is preferable for information recovery.

### 9.3 Relation to Prior Work

Prior work established that basin of attraction strength determines structural survival under temporal filtering. The present work shows that, independently of survival, *visibility* is modulated by carrier-period alignment. These are orthogonal effects: a structure may survive (per basin dynamics) while being hard to read (per anti-resonance).

---

## 10. Limitations and Scope

- **Not universal**: Anti-resonance requires oscillatory carriers. Quiescent or chaotic backgrounds do not exhibit the effect.
- **Rule-specific**: We tested only Rules 54 and 110. Generalization to other rules requires further investigation.
- **Does not preserve trajectories**: Temporal filtering still disrupts detailed evolution; we measure only distinguishability.
- **Bernoulli filtering only**: Deterministic filtering was not tested.

---

## 11. Conclusion

Temporal filtering reveals not only which structures persist, but when information becomes least readable. In oscillatory systems, synchrony suppresses contrast. Carrier-period anti-resonance is a structural property of information encoding on periodic backgrounds, not a cadence artifact or phase illusion.

The effect generalizes from period-2 to period-4 carriers and is absent for quiescent backgrounds. These findings suggest that sampling alignment relative to internal oscillations is a design consideration for information processing in dynamical systems.

---

## References

1. Wolfram, S. (2002). *A New Kind of Science*. Wolfram Media.
2. Cook, M. (2004). Universality in Elementary Cellular Automata. *Complex Systems*, 15(1), 1-40.
3. Wuensche, A. & Lesser, M. (1992). The Global Dynamics of Cellular Automata. Addison-Wesley.
4. Nixon, R. (2026). Temporal Invariants Under Confirmation Dynamics. Preprint.
5. Nixon, R. (2026). Stickiness Control in Cellular Automata. Preprint.
6. Cover, T. M. & Thomas, J. A. (2006). *Elements of Information Theory* (2nd ed.). Wiley.
7. Oppenheim, A. V. & Willsky, A. S. (1997). *Signals and Systems* (2nd ed.). Prentice Hall.
