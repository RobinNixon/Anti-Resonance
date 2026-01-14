"""
generate_figures.py - Generate all figures for the anti-resonance paper

Run this script to generate PNG figures from the experimental data.
Requires matplotlib and numpy.
"""

import numpy as np
import matplotlib.pyplot as plt
import csv
import os

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['axes.titlesize'] = 12

def load_csv(filename):
    """Load CSV file into dictionary of lists."""
    data = {}
    with open(filename, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            for key, value in row.items():
                if key not in data:
                    data[key] = []
                try:
                    data[key].append(float(value))
                except ValueError:
                    data[key].append(value)
    return data


def fig_rule54_p2():
    """
    Figure 1: Period-2 Anti-Resonance Results

    Shows distinguishability vs depth for Rule 54 with period-2 ether carrier.
    Even depths (d mod 2 = 0) show lower distinguishability.
    """
    data = load_csv('../data/rule54_p2.csv')

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

    depths = data['depth']
    distinguish = data['distinguishability']
    d_mod_P = data['d_mod_P']

    # Left panel: Distinguishability vs Depth
    colors = ['#d62728' if m == 0 else '#1f77b4' for m in d_mod_P]
    ax1.bar(depths, distinguish, color=colors, alpha=0.7, edgecolor='black', linewidth=0.5)
    ax1.set_xlabel('Depth (d)')
    ax1.set_ylabel('Phase-Normalized Distinguishability')
    ax1.set_title('Period-2 Carrier: Distinguishability by Depth')

    # Add legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='#d62728', alpha=0.7, label='d ≡ 0 (mod 2)'),
        Patch(facecolor='#1f77b4', alpha=0.7, label='d ≡ 1 (mod 2)')
    ]
    ax1.legend(handles=legend_elements, loc='upper left')

    # Right panel: Residue class comparison
    res0 = [d for d, m in zip(distinguish, d_mod_P) if m == 0]
    res1 = [d for d, m in zip(distinguish, d_mod_P) if m == 1]

    ax2.bar([0, 1], [np.mean(res0), np.mean(res1)],
            color=['#d62728', '#1f77b4'], alpha=0.7, edgecolor='black')
    ax2.errorbar([0, 1], [np.mean(res0), np.mean(res1)],
                 yerr=[np.std(res0), np.std(res1)], fmt='none', color='black', capsize=5)
    ax2.set_xticks([0, 1])
    ax2.set_xticklabels(['d ≡ 0 (mod 2)\n(WORST)', 'd ≡ 1 (mod 2)\n(BEST)'])
    ax2.set_ylabel('Mean Distinguishability')
    ax2.set_title('Residue Class Comparison')

    # Annotate difference
    diff = np.mean(res0) - np.mean(res1)
    ax2.annotate(f'Δ = {diff:.1f}', xy=(0.5, max(np.mean(res0), np.mean(res1)) + 2),
                 ha='center', fontsize=11, fontweight='bold')

    plt.tight_layout()
    plt.savefig('rule54_p2_results.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Generated: rule54_p2_results.png")


def fig_rule54_p4():
    """
    Figure 2: Period-4 Anti-Resonance Results

    Shows distinguishability vs depth for Rule 54 with period-4 composite carrier.
    Demonstrates that anti-resonance generalizes beyond period-2.
    """
    data = load_csv('../data/rule54_p4.csv')

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

    depths = [int(d) for d in data['depth']]
    distinguish = data['distinguishability']
    d_mod_P = [int(m) for m in data['d_mod_P']]

    # Left panel: Distinguishability vs Depth
    colors = ['#d62728' if m == 0 else '#2ca02c' if m == 1 else '#1f77b4' if m == 2 else '#9467bd'
              for m in d_mod_P]
    ax1.bar(range(len(depths)), distinguish, color=colors, alpha=0.7, edgecolor='black', linewidth=0.5)
    ax1.set_xticks(range(len(depths)))
    ax1.set_xticklabels(depths)
    ax1.set_xlabel('Depth (d)')
    ax1.set_ylabel('Phase-Normalized Distinguishability')
    ax1.set_title('Period-4 Carrier: Distinguishability by Depth')

    # Right panel: Residue class comparison
    from matplotlib.patches import Patch
    residue_means = {}
    residue_stds = {}
    for r in range(4):
        vals = [d for d, m in zip(distinguish, d_mod_P) if m == r]
        if vals:
            residue_means[r] = np.mean(vals)
            residue_stds[r] = np.std(vals)

    colors_bar = ['#d62728', '#2ca02c', '#1f77b4', '#9467bd']
    x_pos = list(residue_means.keys())
    means = [residue_means[r] for r in x_pos]
    stds = [residue_stds[r] for r in x_pos]

    ax2.bar(x_pos, means, color=[colors_bar[r] for r in x_pos], alpha=0.7, edgecolor='black')
    ax2.errorbar(x_pos, means, yerr=stds, fmt='none', color='black', capsize=5)
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels([f'd ≡ {r} (mod 4)' for r in x_pos])
    ax2.set_ylabel('Mean Distinguishability')
    ax2.set_title('Residue Class Comparison')

    # Mark worst
    worst_idx = np.argmin(means)
    ax2.annotate('WORST', xy=(x_pos[worst_idx], means[worst_idx]),
                 xytext=(x_pos[worst_idx], means[worst_idx] - 5),
                 ha='center', fontsize=9, fontweight='bold', color='#d62728')

    plt.tight_layout()
    plt.savefig('rule54_p4_results.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Generated: rule54_p4_results.png")


def fig_control_shuffle():
    """
    Figure 3: Time-Shuffle Control Results

    Compares original Bernoulli filtering with time-shuffled control.
    Shows that absolute values change but residue-class pattern is preserved.
    """
    data = load_csv('../data/controls.csv')

    fig, ax = plt.subplots(figsize=(8, 5))

    depths = [int(d) for d in data['depth']]
    original = data['original_distinguish']
    shuffled = data['shuffled_distinguish']

    x = np.arange(len(depths))
    width = 0.35

    bars1 = ax.bar(x - width/2, original, width, label='Original (Bernoulli)',
                   color='#1f77b4', alpha=0.7, edgecolor='black')
    bars2 = ax.bar(x + width/2, shuffled, width, label='Time-Shuffled Control',
                   color='#ff7f0e', alpha=0.7, edgecolor='black')

    ax.set_xlabel('Depth (d)')
    ax.set_ylabel('Distinguishability')
    ax.set_title('Time-Shuffle Control: Effect of Cadence Randomization')
    ax.set_xticks(x)
    ax.set_xticklabels([f'd={d}' for d in depths])
    ax.legend()

    # Annotate d mod P
    for i, d in enumerate(depths):
        mod = d % 4
        if mod == 0:
            ax.annotate(f'd≡0', xy=(i, max(original[i], shuffled[i]) + 2),
                       ha='center', fontsize=8, color='#d62728')

    plt.tight_layout()
    plt.savefig('control_shuffle.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Generated: control_shuffle.png")


def fig_phase_normalization():
    """
    Figure 4: Phase Normalization Concept

    Illustrates the phase normalization process:
    1. Observed state
    2. Expected carrier at phase
    3. Residual (difference)
    """
    fig, axes = plt.subplots(1, 3, figsize=(12, 3))

    width = 32
    np.random.seed(42)

    # Simulate carrier and defect
    carrier = np.array([i % 2 for i in range(width)])
    defect_pos = width // 2
    observed = carrier.copy()
    observed[defect_pos-2:defect_pos+3] = 1 - observed[defect_pos-2:defect_pos+3]  # Flip region

    expected = carrier.copy()
    residual = (observed != expected).astype(int)

    # Plot
    for ax, data, title in [
        (axes[0], observed, 'Observed State'),
        (axes[1], expected, 'Expected Carrier (at phase)'),
        (axes[2], residual, 'Residual (Defect Signal)')
    ]:
        ax.imshow(data.reshape(1, -1), cmap='binary', aspect='auto', interpolation='nearest')
        ax.set_title(title)
        ax.set_xticks([])
        ax.set_yticks([])

        if 'Residual' in title:
            # Highlight defect region
            defect_idx = np.where(residual > 0)[0]
            if len(defect_idx) > 0:
                ax.axvspan(defect_idx[0] - 0.5, defect_idx[-1] + 0.5,
                          alpha=0.3, color='red')

    axes[2].set_xlabel('← Defect visible after carrier subtraction')

    plt.tight_layout()
    plt.savefig('phase_normalization.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Generated: phase_normalization.png")


def fig_summary():
    """
    Figure 5: Summary Plot

    Combined view showing anti-resonance for both period-2 and period-4 carriers.
    """
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    # Period-2 data
    p2_data = load_csv('../data/rule54_p2.csv')
    p2_d = p2_data['d_mod_P']
    p2_dist = p2_data['distinguishability']

    res0_p2 = [d for d, m in zip(p2_dist, p2_d) if m == 0]
    res1_p2 = [d for d, m in zip(p2_dist, p2_d) if m == 1]

    axes[0].bar([0, 1], [np.mean(res0_p2), np.mean(res1_p2)],
               color=['#d62728', '#1f77b4'], alpha=0.7, edgecolor='black')
    axes[0].set_xticks([0, 1])
    axes[0].set_xticklabels(['d ≡ 0\n(mod 2)', 'd ≡ 1\n(mod 2)'])
    axes[0].set_ylabel('Mean Distinguishability')
    axes[0].set_title('Period-2 Carrier')

    diff_p2 = np.mean(res0_p2) - np.mean(res1_p2)
    axes[0].annotate(f'Δ = {diff_p2:.1f}\nANTI-RESONANCE',
                    xy=(0.5, 1), ha='center', fontsize=10,
                    color='#d62728', fontweight='bold')

    # Period-4 data
    p4_data = load_csv('../data/rule54_p4.csv')
    p4_d = [int(m) for m in p4_data['d_mod_P']]
    p4_dist = p4_data['distinguishability']

    res0_p4 = [d for d, m in zip(p4_dist, p4_d) if m == 0]
    other_p4 = [d for d, m in zip(p4_dist, p4_d) if m != 0]

    axes[1].bar([0, 1], [np.mean(res0_p4), np.mean(other_p4)],
               color=['#d62728', '#2ca02c'], alpha=0.7, edgecolor='black')
    axes[1].set_xticks([0, 1])
    axes[1].set_xticklabels(['d ≡ 0\n(mod 4)', 'd ≢ 0\n(mod 4)'])
    axes[1].set_ylabel('Mean Distinguishability')
    axes[1].set_title('Period-4 Carrier')

    diff_p4 = np.mean(res0_p4) - np.mean(other_p4)
    axes[1].annotate(f'Δ = {diff_p4:.1f}\nANTI-RESONANCE',
                    xy=(0.5, 25), ha='center', fontsize=10,
                    color='#d62728', fontweight='bold')

    plt.suptitle('Carrier-Period Anti-Resonance: Generalization from P=2 to P=4',
                fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig('summary_plot.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("Generated: summary_plot.png")


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    print("Generating figures for anti-resonance paper...")
    print()

    fig_rule54_p2()
    fig_rule54_p4()
    fig_control_shuffle()
    fig_phase_normalization()
    fig_summary()

    print()
    print("All figures generated successfully.")
