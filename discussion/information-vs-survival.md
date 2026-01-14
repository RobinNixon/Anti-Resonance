# Information vs Survival

This document clarifies the conceptual distinction between information survival and information visibility, which is central to understanding anti-resonance.

## Three Related but Distinct Concepts

### 1. Structural Survival

**Definition**: A structure survives if it persists through temporal filtering without being destroyed.

**Metric**: Binary (present/absent) or probability of presence.

**Example**: A glider in Game of Life either survives filtering or is destroyed.

### 2. Information Survival

**Definition**: Information survives if the original message can be recovered from the filtered state.

**Metric**: Decoding accuracy, mutual information, or error rate.

**Example**: A bit encoded as presence/absence of a defect can be recovered if the defect is detectable.

### 3. Information Visibility (Distinguishability)

**Definition**: Information is visible if different messages produce distinguishable states.

**Metric**: Phase-normalized Hamming distance between message states.

**Example**: Two encoded messages are distinguishable if their residual fields differ.

## Relationship Between Concepts

```
Structural Survival → necessary for → Information Survival
Information Survival → requires → Information Visibility
```

But the converse does not hold:

- High survival does not guarantee high visibility
- High visibility at one depth does not guarantee visibility at another

## Anti-Resonance Affects Visibility, Not Survival

In our experiments, **survival is constant**: the defect persists at all tested depths. What varies is **visibility**: how distinguishable the defect is from the carrier.

| Depth | Survival | Visibility |
|-------|----------|------------|
| d = 1 (mod 2) | High | High |
| d = 0 (mod 2) | High | Low |

The anti-resonance effect is purely about visibility modulation, not survival selection.

## Why This Distinction Matters

### For Encoding Design

If you care only about survival, any depth suffices for defect-based encoding.

If you care about visibility (readability), avoid period-multiple depths.

### For Channel Capacity

Channel capacity depends on distinguishability, not just survival. Anti-resonance implies that capacity is depth-dependent even when survival is constant.

### For Measurement

Measuring survival (does the defect exist?) is different from measuring visibility (can we tell M0 from M1?). The latter requires comparison against a reference, while the former does not.

## Phase Normalization

The key technical insight is that raw Hamming distance conflates carrier phase with defect signal. To isolate visibility:

1. Predict the carrier state at the current phase
2. Subtract it from the observed state
3. Compare the residuals for M0 and M1

This phase-normalized distinguishability is the correct metric for visibility.

## Practical Implications

### For Error Correction

Error correction codes work better when information is more visible. At anti-resonance depths, more redundancy is needed to achieve the same reliability.

### For Decoding

Decoders should account for depth when estimating message confidence. Depth-dependent calibration may be necessary.

### For System Design

Systems that sample at period multiples of their carrier inadvertently minimize information visibility. This is an adversarial configuration that should be avoided.

## Summary

| Concept | Definition | Affected by Anti-Resonance? |
|---------|------------|----------------------------|
| Structural Survival | Structure persists | No |
| Information Survival | Message recoverable | Indirectly (via visibility) |
| Information Visibility | Messages distinguishable | **Yes** |

Anti-resonance is a visibility phenomenon. Survival may be unaffected while visibility is modulated by depth.
