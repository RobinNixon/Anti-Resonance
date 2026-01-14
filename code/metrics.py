"""
metrics.py - Phase-normalized distinguishability metrics

This module implements the metrics used to measure information visibility
under temporal filtering. The key insight is that raw Hamming distance
is insufficient; phase normalization is required to isolate the defect
signal from the carrier oscillation.

Why Phase Normalization Matters:
--------------------------------
The carrier oscillates with period P. At different timesteps, the carrier
is in different phases. A naive Hamming comparison conflates carrier phase
differences with defect signal differences.

By subtracting the expected carrier state at each phase, we isolate the
residual defect field, which represents the actual information content.
"""

import numpy as np
from typing import Dict, Tuple, Callable
from simulation import evolve_ca, create_period2_ether, create_period4_composite_carrier


def hamming_distance(a: np.ndarray, b: np.ndarray) -> int:
    """
    Compute Hamming distance between two binary arrays.

    Args:
        a: First binary array
        b: Second binary array

    Returns:
        Number of positions where arrays differ
    """
    return int(np.sum(a != b))


def compute_residual(
    observed: np.ndarray,
    carrier_constructor: Callable,
    width: int,
    rule: int,
    carrier_phase: int,
    carrier_period: int
) -> np.ndarray:
    """
    Compute residual defect field by subtracting expected carrier.

    This is the key phase-normalization step. We predict what the carrier
    should look like at the current phase and subtract it, leaving only
    the defect-induced perturbation.

    Args:
        observed: Observed CA state
        carrier_constructor: Function that creates base carrier
        width: Width of pattern
        rule: Wolfram rule number
        carrier_phase: Current phase within carrier period
        carrier_period: Period of the carrier

    Returns:
        Residual field (1 where observed differs from expected carrier)
    """
    # Get expected carrier state at this phase
    base_carrier = carrier_constructor(width)
    expected_carrier = evolve_ca(base_carrier, rule, carrier_phase % carrier_period)

    # Residual is the XOR of observed and expected
    residual = (observed != expected_carrier).astype(np.uint8)

    return residual


def compute_residual_energy(residual: np.ndarray) -> int:
    """
    Compute total energy (number of active cells) in residual field.

    Higher energy indicates more visible defect signal.

    Args:
        residual: Residual defect field

    Returns:
        Sum of active cells in residual
    """
    return int(np.sum(residual))


def compute_spatial_compactness(residual: np.ndarray) -> float:
    """
    Measure spatial compactness of residual defect field.

    A compact defect (low standard deviation of positions) is typically
    more recoverable than a diffuse one.

    Args:
        residual: Residual defect field

    Returns:
        Standard deviation of active cell positions (0 if no active cells)
    """
    positions = np.where(residual > 0)[0]

    if len(positions) == 0:
        return 0.0

    if len(positions) == 1:
        return 0.0

    return float(np.std(positions))


def compute_distinguishability(
    M0_final: np.ndarray,
    M1_final: np.ndarray,
    carrier_constructor: Callable,
    width: int,
    rule: int,
    carrier_phase: int,
    carrier_period: int
) -> int:
    """
    Compute phase-normalized distinguishability between M0 and M1.

    This is the primary metric for anti-resonance experiments.
    It measures how different the residual fields are after subtracting
    the carrier contribution.

    Args:
        M0_final: Final state of message 0 (carrier only)
        M1_final: Final state of message 1 (carrier + defect)
        carrier_constructor: Function that creates base carrier
        width: Width of pattern
        rule: Wolfram rule number
        carrier_phase: Current phase within carrier period
        carrier_period: Period of the carrier

    Returns:
        Hamming distance between residual fields
    """
    residual_M0 = compute_residual(
        M0_final, carrier_constructor, width, rule, carrier_phase, carrier_period
    )
    residual_M1 = compute_residual(
        M1_final, carrier_constructor, width, rule, carrier_phase, carrier_period
    )

    return hamming_distance(residual_M0, residual_M1)


def compute_all_metrics(
    M0_final: np.ndarray,
    M1_final: np.ndarray,
    carrier_constructor: Callable,
    width: int,
    rule: int,
    carrier_phase: int,
    carrier_period: int
) -> Dict:
    """
    Compute all phase-normalized metrics for a single trial.

    Args:
        M0_final: Final state of message 0
        M1_final: Final state of message 1
        carrier_constructor: Function that creates base carrier
        width: Width of pattern
        rule: Wolfram rule number
        carrier_phase: Current phase within carrier period
        carrier_period: Period of the carrier

    Returns:
        Dictionary containing all metrics:
        - energy_M0: Residual energy for M0
        - energy_M1: Residual energy for M1
        - energy_diff: Difference in residual energy
        - compactness_M0: Spatial compactness for M0
        - compactness_M1: Spatial compactness for M1
        - distinguishability: Hamming distance between residuals
    """
    # Compute residuals
    residual_M0 = compute_residual(
        M0_final, carrier_constructor, width, rule, carrier_phase, carrier_period
    )
    residual_M1 = compute_residual(
        M1_final, carrier_constructor, width, rule, carrier_phase, carrier_period
    )

    # Compute all metrics
    energy_M0 = compute_residual_energy(residual_M0)
    energy_M1 = compute_residual_energy(residual_M1)

    return {
        'energy_M0': energy_M0,
        'energy_M1': energy_M1,
        'energy_diff': energy_M1 - energy_M0,
        'compactness_M0': compute_spatial_compactness(residual_M0),
        'compactness_M1': compute_spatial_compactness(residual_M1),
        'distinguishability': hamming_distance(residual_M0, residual_M1)
    }


def test_noise_robustness(
    M0_final: np.ndarray,
    M1_final: np.ndarray,
    noise_level: float,
    num_trials: int = 100
) -> float:
    """
    Test distinguishability robustness under injected noise.

    This metric tests whether the information encoded in M0 vs M1
    can be recovered after noise corruption.

    Args:
        M0_final: Reference state for message 0
        M1_final: Reference state for message 1
        noise_level: Probability of each bit being flipped
        num_trials: Number of trials to average over

    Returns:
        Fraction of trials where correct message was decoded
    """
    width = len(M0_final)
    correct = 0

    for _ in range(num_trials):
        # Choose random message
        true_bit = np.random.randint(0, 2)
        test_state = M1_final.copy() if true_bit == 1 else M0_final.copy()

        # Add noise
        noise_mask = np.random.random(width) < noise_level
        noisy_state = np.where(noise_mask, 1 - test_state, test_state)

        # Decode by nearest reference
        dist_to_M0 = hamming_distance(noisy_state, M0_final)
        dist_to_M1 = hamming_distance(noisy_state, M1_final)

        decoded_bit = 0 if dist_to_M0 < dist_to_M1 else 1

        if decoded_bit == true_bit:
            correct += 1

    return correct / num_trials


# =============================================================================
# Raw (Non-Phase-Normalized) Metrics for Comparison
# =============================================================================

def compute_raw_hamming(M0_final: np.ndarray, M1_final: np.ndarray) -> int:
    """
    Compute raw Hamming distance without phase normalization.

    This metric is provided for comparison but is NOT recommended
    for anti-resonance analysis because it conflates carrier phase
    with defect signal.

    Args:
        M0_final: Final state of message 0
        M1_final: Final state of message 1

    Returns:
        Raw Hamming distance
    """
    return hamming_distance(M0_final, M1_final)


# =============================================================================
# Aggregate Statistics
# =============================================================================

def aggregate_by_residue_class(
    results: Dict[int, Dict],
    period: int,
    metric_key: str
) -> Dict[int, Dict]:
    """
    Aggregate results by depth residue class (d mod P).

    Args:
        results: Dictionary mapping depth to metrics dictionary
        period: Carrier period P
        metric_key: Key of metric to aggregate

    Returns:
        Dictionary mapping residue class to aggregated statistics
    """
    from collections import defaultdict

    residue_groups = defaultdict(list)

    for d, metrics in results.items():
        residue = d % period
        residue_groups[residue].append(metrics[metric_key])

    aggregated = {}
    for residue, values in residue_groups.items():
        aggregated[residue] = {
            'mean': float(np.mean(values)),
            'std': float(np.std(values)),
            'n': len(values)
        }

    return aggregated
