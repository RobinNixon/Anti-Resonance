"""
simulation.py - Core cellular automaton simulation for anti-resonance experiments

This module provides the fundamental CA evolution functions and carrier/defect
construction utilities used throughout the anti-resonance experiments.

The key insight is that temporal filtering affects information VISIBILITY,
not just survival. This simulation framework supports testing that hypothesis.
"""

import numpy as np
from typing import Tuple, List, Optional


def apply_rule(rule_num: int, left: int, center: int, right: int) -> int:
    """
    Apply elementary CA rule to a single cell.

    Args:
        rule_num: Wolfram rule number (0-255)
        left: Left neighbor state (0 or 1)
        center: Center cell state (0 or 1)
        right: Right neighbor state (0 or 1)

    Returns:
        New state of center cell (0 or 1)
    """
    # Compute index into rule lookup table
    idx = (left << 2) | (center << 1) | right
    return (rule_num >> idx) & 1


def evolve_one_step(state: np.ndarray, rule: int) -> np.ndarray:
    """
    Evolve CA state by one timestep using periodic boundary conditions.

    Args:
        state: Current CA state as 1D numpy array of 0s and 1s
        rule: Wolfram rule number

    Returns:
        New CA state after one evolution step
    """
    n = len(state)
    new_state = np.zeros(n, dtype=np.uint8)

    for i in range(n):
        left = state[(i - 1) % n]
        center = state[i]
        right = state[(i + 1) % n]
        new_state[i] = apply_rule(rule, left, center, right)

    return new_state


def evolve_ca(state: np.ndarray, rule: int, steps: int) -> np.ndarray:
    """
    Evolve CA state for multiple timesteps.

    Args:
        state: Initial CA state
        rule: Wolfram rule number
        steps: Number of evolution steps

    Returns:
        Final CA state after evolution
    """
    current = state.copy()
    for _ in range(steps):
        current = evolve_one_step(current, rule)
    return current


def bernoulli_filtered_evolution(
    state: np.ndarray,
    rule: int,
    total_steps: int,
    accept_prob: float
) -> Tuple[np.ndarray, List[int]]:
    """
    Evolve CA with Bernoulli acceptance temporal filtering.

    At each timestep, the update is accepted with probability p = accept_prob.
    This implements stochastic temporal filtering as described in the paper.

    Args:
        state: Initial CA state
        rule: Wolfram rule number
        total_steps: Total number of timesteps to simulate
        accept_prob: Probability of accepting each update (typically 1/d)

    Returns:
        Tuple of (final_state, list_of_accepted_timesteps)
    """
    current = state.copy()
    accepted_times = []

    for t in range(1, total_steps + 1):
        next_state = evolve_one_step(current, rule)

        # Bernoulli acceptance: accept update with probability p
        if np.random.random() < accept_prob:
            current = next_state
            accepted_times.append(t)

    return current, accepted_times


def time_shuffled_evolution(
    state: np.ndarray,
    rule: int,
    total_steps: int,
    num_accepts: int
) -> Tuple[np.ndarray, List[int]]:
    """
    Control: Apply same number of updates but at random times.

    This control tests whether anti-resonance effects are due to
    cadence timing or structural properties.

    Args:
        state: Initial CA state
        rule: Wolfram rule number
        total_steps: Total number of timesteps
        num_accepts: Number of updates to accept (at random times)

    Returns:
        Tuple of (final_state, list_of_accepted_timesteps)
    """
    current = state.copy()

    # Choose random timesteps to accept
    all_times = list(range(1, total_steps + 1))
    accepted_times = sorted(
        np.random.choice(all_times, size=min(num_accepts, total_steps), replace=False)
    )

    for t in range(1, total_steps + 1):
        next_state = evolve_one_step(current, rule)
        if t in accepted_times:
            current = next_state

    return current, list(accepted_times)


# =============================================================================
# Carrier Construction Functions
# =============================================================================

def create_period2_ether(width: int, phase: int = 0) -> np.ndarray:
    """
    Create Rule 54's period-2 ether background.

    The ether is an alternating pattern 10101010... that oscillates
    between two states with period 2 under Rule 54 evolution.

    Args:
        width: Width of the pattern
        phase: Phase offset (0 or 1)

    Returns:
        Ether pattern as numpy array
    """
    pattern = np.zeros(width, dtype=np.uint8)
    for i in range(width):
        pattern[i] = (i + phase) % 2
    return pattern


def create_period4_composite_carrier(width: int) -> np.ndarray:
    """
    Create a period-4 composite carrier for Rule 54.

    This carrier consists of two ether regions with different phases,
    creating a boundary that oscillates with period 4.

    Args:
        width: Width of the pattern

    Returns:
        Composite carrier pattern
    """
    boundary_pos = width // 2
    pattern = np.zeros(width, dtype=np.uint8)

    # Left region: even-phase ether
    for i in range(boundary_pos):
        pattern[i] = i % 2

    # Right region: odd-phase ether (creates boundary oscillation)
    for i in range(boundary_pos, width):
        pattern[i] = (i + 1) % 2

    return pattern


def create_defect_on_carrier(
    carrier: np.ndarray,
    defect_position: int
) -> np.ndarray:
    """
    Create a carrier pattern with a single-bit defect.

    The defect is a localized perturbation that propagates as a glider-like
    structure against the carrier background.

    Args:
        carrier: Base carrier pattern
        defect_position: Position to inject defect

    Returns:
        Carrier pattern with defect
    """
    pattern = carrier.copy()
    pattern[defect_position] = 1 - pattern[defect_position]  # Flip bit
    return pattern


def create_quiescent_background(width: int) -> np.ndarray:
    """
    Create a quiescent (all-zeros) background.

    Used for Rule 110 experiments as a control. Unlike oscillatory
    carriers, quiescent backgrounds show no anti-resonance effects.

    Args:
        width: Width of the pattern

    Returns:
        All-zeros pattern
    """
    return np.zeros(width, dtype=np.uint8)


# =============================================================================
# Carrier Period Detection
# =============================================================================

def find_carrier_period(
    carrier: np.ndarray,
    rule: int,
    max_period: int = 20
) -> Optional[int]:
    """
    Empirically determine the period of a carrier pattern.

    Args:
        carrier: Carrier pattern to test
        rule: Wolfram rule number
        max_period: Maximum period to search for

    Returns:
        Period if found, None otherwise
    """
    states = [carrier.tobytes()]
    current = carrier.copy()

    for t in range(1, max_period + 1):
        current = evolve_one_step(current, rule)
        state_bytes = current.tobytes()

        if state_bytes == states[0]:
            return t

        states.append(state_bytes)

    return None


def get_carrier_at_phase(
    carrier_constructor,
    width: int,
    rule: int,
    phase: int
) -> np.ndarray:
    """
    Get the carrier state at a specific phase within its period.

    Args:
        carrier_constructor: Function that creates the base carrier
        width: Width of the pattern
        rule: Wolfram rule number
        phase: Phase index (0 to period-1)

    Returns:
        Carrier state at the specified phase
    """
    base = carrier_constructor(width)
    return evolve_ca(base, rule, phase)
