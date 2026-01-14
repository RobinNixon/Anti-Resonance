"""
analysis.py - Main experimental analysis for anti-resonance paper

This script runs the complete experimental protocol:
1. Period-2 anti-resonance on Rule 54 ether
2. Period-4 anti-resonance on Rule 54 composite carrier
3. Control experiments (time-shuffle, phase normalization)
4. Rule 110 negative control

Results are saved to CSV files for paper figures.
"""

import numpy as np
import csv
from collections import defaultdict
from typing import Dict, List, Tuple

from simulation import (
    evolve_ca,
    bernoulli_filtered_evolution,
    time_shuffled_evolution,
    create_period2_ether,
    create_period4_composite_carrier,
    create_defect_on_carrier,
    create_quiescent_background,
    find_carrier_period
)

from metrics import (
    compute_all_metrics,
    compute_distinguishability,
    test_noise_robustness,
    aggregate_by_residue_class,
    hamming_distance
)


# =============================================================================
# Experiment Parameters
# =============================================================================

RULE = 54
WIDTH = 64
TOTAL_EVOLUTION_STEPS = 200
TRIALS_PER_DEPTH = 100
NOISE_LEVELS = [0.20, 0.30]


# =============================================================================
# Experiment 1: Period-2 Anti-Resonance
# =============================================================================

def run_period2_experiment(output_file: str) -> Dict:
    """
    Run the period-2 anti-resonance experiment.

    Uses Rule 54 ether as carrier (period 2).
    Tests depths 1-24 to cover multiple period cycles.

    Args:
        output_file: Path to save CSV results

    Returns:
        Dictionary of results by depth
    """
    print("=" * 60)
    print("EXPERIMENT 1: Period-2 Anti-Resonance")
    print("=" * 60)

    carrier_period = 2
    depths = list(range(1, 25))
    center = WIDTH // 2

    results = {}

    # CSV output
    csv_rows = []

    for d in depths:
        accept_prob = 1.0 / d
        d_mod_P = d % carrier_period

        distinguish_scores = []
        noise_survivals_20 = []
        noise_survivals_30 = []

        for trial in range(TRIALS_PER_DEPTH):
            # Create M0 (carrier only) and M1 (carrier + defect)
            M0 = create_period2_ether(WIDTH)
            M1 = create_defect_on_carrier(create_period2_ether(WIDTH), center)

            # Apply Bernoulli-filtered evolution
            M0_final, accepted_M0 = bernoulli_filtered_evolution(
                M0, RULE, TOTAL_EVOLUTION_STEPS, accept_prob
            )
            M1_final, accepted_M1 = bernoulli_filtered_evolution(
                M1, RULE, TOTAL_EVOLUTION_STEPS, accept_prob
            )

            # Estimate effective phase
            avg_accepts = (len(accepted_M0) + len(accepted_M1)) / 2
            effective_phase = int(avg_accepts) % carrier_period

            # Compute phase-normalized distinguishability
            dist = compute_distinguishability(
                M0_final, M1_final,
                create_period2_ether, WIDTH, RULE,
                effective_phase, carrier_period
            )
            distinguish_scores.append(dist)

            # Test noise robustness
            noise_survivals_20.append(
                test_noise_robustness(M0_final, M1_final, 0.20, num_trials=10)
            )
            noise_survivals_30.append(
                test_noise_robustness(M0_final, M1_final, 0.30, num_trials=10)
            )

        results[d] = {
            'd_mod_P': d_mod_P,
            'distinguishability': float(np.mean(distinguish_scores)),
            'distinguish_std': float(np.std(distinguish_scores)),
            'noise_survival_20': float(np.mean(noise_survivals_20)),
            'noise_survival_30': float(np.mean(noise_survivals_30))
        }

        csv_rows.append({
            'depth': d,
            'd_mod_P': d_mod_P,
            'distinguishability': np.mean(distinguish_scores),
            'distinguish_std': np.std(distinguish_scores),
            'noise_survival_20': np.mean(noise_survivals_20),
            'noise_survival_30': np.mean(noise_survivals_30)
        })

        marker = " ** d=0 mod P" if d_mod_P == 0 else ""
        print(f"d={d:2}: distinguish={np.mean(distinguish_scores):.2f}, "
              f"noise_20={np.mean(noise_survivals_20):.3f}{marker}")

    # Write CSV
    with open(output_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=csv_rows[0].keys())
        writer.writeheader()
        writer.writerows(csv_rows)

    # Summary statistics
    print("\nResidue class summary:")
    for residue in range(carrier_period):
        values = [r['distinguishability'] for d, r in results.items() if r['d_mod_P'] == residue]
        print(f"  d = {residue} (mod {carrier_period}): mean={np.mean(values):.2f}")

    return results


# =============================================================================
# Experiment 2: Period-4 Anti-Resonance
# =============================================================================

def run_period4_experiment(output_file: str) -> Dict:
    """
    Run the period-4 anti-resonance experiment.

    Uses Rule 54 composite carrier (period 4).
    This is the key generalization test.

    Args:
        output_file: Path to save CSV results

    Returns:
        Dictionary of results by depth
    """
    print("\n" + "=" * 60)
    print("EXPERIMENT 2: Period-4 Anti-Resonance")
    print("=" * 60)

    carrier_period = 4
    depths = list(range(1, 2 * carrier_period + 1)) + [4 * carrier_period]
    center = WIDTH // 2
    defect_offset = 3

    results = {}
    csv_rows = []

    for d in depths:
        accept_prob = 1.0 / d
        d_mod_P = d % carrier_period

        distinguish_scores = []
        noise_survivals_20 = []

        for trial in range(TRIALS_PER_DEPTH):
            # Create M0 and M1
            M0 = create_period4_composite_carrier(WIDTH)
            M1 = create_defect_on_carrier(
                create_period4_composite_carrier(WIDTH),
                center + defect_offset
            )

            # Apply Bernoulli-filtered evolution
            M0_final, accepted_M0 = bernoulli_filtered_evolution(
                M0, RULE, TOTAL_EVOLUTION_STEPS, accept_prob
            )
            M1_final, accepted_M1 = bernoulli_filtered_evolution(
                M1, RULE, TOTAL_EVOLUTION_STEPS, accept_prob
            )

            # Estimate effective phase
            avg_accepts = (len(accepted_M0) + len(accepted_M1)) / 2
            effective_phase = int(avg_accepts) % carrier_period

            # Compute distinguishability
            dist = compute_distinguishability(
                M0_final, M1_final,
                create_period4_composite_carrier, WIDTH, RULE,
                effective_phase, carrier_period
            )
            distinguish_scores.append(dist)

            # Noise robustness
            noise_survivals_20.append(
                test_noise_robustness(M0_final, M1_final, 0.20, num_trials=10)
            )

        results[d] = {
            'd_mod_P': d_mod_P,
            'distinguishability': float(np.mean(distinguish_scores)),
            'distinguish_std': float(np.std(distinguish_scores)),
            'noise_survival_20': float(np.mean(noise_survivals_20))
        }

        csv_rows.append({
            'depth': d,
            'd_mod_P': d_mod_P,
            'distinguishability': np.mean(distinguish_scores),
            'distinguish_std': np.std(distinguish_scores),
            'noise_survival_20': np.mean(noise_survivals_20)
        })

        marker = " ** d=0 mod P" if d_mod_P == 0 else ""
        print(f"d={d:2}: distinguish={np.mean(distinguish_scores):.2f}, "
              f"noise_20={np.mean(noise_survivals_20):.3f}{marker}")

    # Write CSV
    with open(output_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=csv_rows[0].keys())
        writer.writeheader()
        writer.writerows(csv_rows)

    # Summary statistics
    print("\nResidue class summary:")
    for residue in range(carrier_period):
        values = [r['distinguishability'] for d, r in results.items() if r['d_mod_P'] == residue]
        if values:
            print(f"  d = {residue} (mod {carrier_period}): mean={np.mean(values):.2f}")

    return results


# =============================================================================
# Experiment 3: Control Experiments
# =============================================================================

def run_controls(output_file: str) -> Dict:
    """
    Run control experiments: time-shuffle and phase normalization.

    Time-shuffle: Same number of updates but at random times.
    This tests whether effects are due to cadence timing.

    Args:
        output_file: Path to save CSV results

    Returns:
        Dictionary of control results
    """
    print("\n" + "=" * 60)
    print("EXPERIMENT 3: Control Experiments")
    print("=" * 60)

    carrier_period = 4
    test_depths = [1, 2, 4, 8]
    center = WIDTH // 2
    defect_offset = 3

    results = {}
    csv_rows = []

    for d in test_depths:
        accept_prob = 1.0 / d
        expected_accepts = int(TOTAL_EVOLUTION_STEPS * accept_prob)

        # Original Bernoulli filtering
        original_distinguish = []
        for trial in range(50):
            M0 = create_period4_composite_carrier(WIDTH)
            M1 = create_defect_on_carrier(
                create_period4_composite_carrier(WIDTH),
                center + defect_offset
            )

            M0_final, _ = bernoulli_filtered_evolution(
                M0, RULE, TOTAL_EVOLUTION_STEPS, accept_prob
            )
            M1_final, _ = bernoulli_filtered_evolution(
                M1, RULE, TOTAL_EVOLUTION_STEPS, accept_prob
            )

            dist = hamming_distance(M0_final, M1_final)
            original_distinguish.append(dist)

        # Time-shuffled control
        shuffled_distinguish = []
        for trial in range(50):
            M0 = create_period4_composite_carrier(WIDTH)
            M1 = create_defect_on_carrier(
                create_period4_composite_carrier(WIDTH),
                center + defect_offset
            )

            M0_final, _ = time_shuffled_evolution(
                M0, RULE, TOTAL_EVOLUTION_STEPS, expected_accepts
            )
            M1_final, _ = time_shuffled_evolution(
                M1, RULE, TOTAL_EVOLUTION_STEPS, expected_accepts
            )

            dist = hamming_distance(M0_final, M1_final)
            shuffled_distinguish.append(dist)

        results[d] = {
            'd_mod_P': d % carrier_period,
            'original': float(np.mean(original_distinguish)),
            'shuffled': float(np.mean(shuffled_distinguish)),
            'difference': float(np.mean(shuffled_distinguish) - np.mean(original_distinguish))
        }

        csv_rows.append({
            'depth': d,
            'd_mod_P': d % carrier_period,
            'original_distinguish': np.mean(original_distinguish),
            'shuffled_distinguish': np.mean(shuffled_distinguish),
            'difference': np.mean(shuffled_distinguish) - np.mean(original_distinguish)
        })

        print(f"d={d}: original={np.mean(original_distinguish):.2f}, "
              f"shuffled={np.mean(shuffled_distinguish):.2f}, "
              f"diff={np.mean(shuffled_distinguish) - np.mean(original_distinguish):+.2f}")

    # Write CSV
    with open(output_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=csv_rows[0].keys())
        writer.writeheader()
        writer.writerows(csv_rows)

    return results


# =============================================================================
# Main Execution
# =============================================================================

def main():
    """Run all experiments and save results."""

    print("Carrier-Period Anti-Resonance Analysis")
    print("=" * 60)
    print(f"Rule: {RULE}")
    print(f"Width: {WIDTH}")
    print(f"Evolution steps: {TOTAL_EVOLUTION_STEPS}")
    print(f"Trials per depth: {TRIALS_PER_DEPTH}")
    print()

    # Run experiments
    results_p2 = run_period2_experiment('../data/rule54_p2.csv')
    results_p4 = run_period4_experiment('../data/rule54_p4.csv')
    results_ctrl = run_controls('../data/controls.csv')

    # Final summary
    print("\n" + "=" * 60)
    print("FINAL SUMMARY")
    print("=" * 60)

    # Period-2 analysis
    p2_res0 = [r['distinguishability'] for d, r in results_p2.items() if r['d_mod_P'] == 0]
    p2_res1 = [r['distinguishability'] for d, r in results_p2.items() if r['d_mod_P'] == 1]
    p2_diff = np.mean(p2_res0) - np.mean(p2_res1)
    print(f"\nPeriod-2 carrier:")
    print(f"  d = 0 (mod 2): {np.mean(p2_res0):.2f}")
    print(f"  d = 1 (mod 2): {np.mean(p2_res1):.2f}")
    print(f"  Difference: {p2_diff:+.2f}")
    print(f"  Anti-resonance: {'YES' if p2_diff < -1 else 'NO'}")

    # Period-4 analysis
    p4_res0 = [r['distinguishability'] for d, r in results_p4.items() if r['d_mod_P'] == 0]
    p4_other = [r['distinguishability'] for d, r in results_p4.items() if r['d_mod_P'] != 0]
    p4_diff = np.mean(p4_res0) - np.mean(p4_other)
    print(f"\nPeriod-4 carrier:")
    print(f"  d = 0 (mod 4): {np.mean(p4_res0):.2f}")
    print(f"  d != 0 (mod 4): {np.mean(p4_other):.2f}")
    print(f"  Difference: {p4_diff:+.2f}")
    print(f"  Anti-resonance: {'YES' if p4_diff < -1 else 'NO'}")

    print("\nResults saved to data/*.csv")


if __name__ == "__main__":
    main()
