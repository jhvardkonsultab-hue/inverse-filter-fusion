"""
Z₁₂ mode classification and coprimality analysis.

The cyclic group Z₁₂ partitions modes k ∈ {0,...,11} into:
  - Coprime class {1,5,7,11}: GCD(k,12)=1, full 1728-mode orbit
  - Non-coprime class {0,2,3,4,6,8,9,10}: GCD(k,12)>1, sub-orbits

Reference: Hägglund 2026, doi:10.5281/zenodo.19069294
"""

import numpy as np
from math import gcd

N = 12  # Base resonance integer


def is_coprime(k: int, n: int = N) -> bool:
    """Check if mode k is coprime to n."""
    return gcd(k % n, n) == 1


def mode_class(k: int, n: int = N) -> str:
    """Classify mode k under Z_n.

    Returns:
        'coprime': GCD(k,n) = 1 — H-basis electromagnetic coupling
        'he-projection': k mod n ∈ {4,8} — strong nuclear coupling
        'compactified': non-coprime, not He-projection — neutral
    """
    k_mod = k % n
    if gcd(k_mod, n) == 1:
        return "coprime"
    elif k_mod in {4, 8}:
        return "he-projection"
    else:
        return "compactified"


def element_class(Z: int) -> dict:
    """Classify an element by atomic number under Z₁₂.

    Args:
        Z: Atomic number

    Returns:
        Dictionary with k_tilde, class, and filter_role
    """
    k_tilde = Z % N
    cls = mode_class(k_tilde)

    if cls == "coprime":
        role = "counteracts"
    elif cls == "he-projection":
        role = "reinforces"
    else:
        role = "neutral"

    return {"Z": Z, "k_tilde": k_tilde, "class": cls, "filter_role": role}


def quality_factor(k: int, n: int = N) -> float:
    """Resonance quality factor Q(k) = k·(1 − k²/2N²)·𝟙[GCD(k,N)=1].

    Peaks at k=5 (Q=4.566) for N=12.
    """
    if not is_coprime(k, n):
        return 0.0
    return k * (1 - k**2 / (2 * n**2))


def coprime_set(n: int = N) -> set:
    """Return the set of coprime residues mod n."""
    return {k for k in range(n) if gcd(k, n) == 1}


def non_coprime_set(n: int = N) -> set:
    """Return the set of non-coprime residues mod n."""
    return {k for k in range(n) if gcd(k, n) > 1}


def he_projection_set(n: int = N) -> set:
    """Return the He-projection subset {4, 8} for N=12."""
    return {k for k in range(n) if k % n in {4, 8}}


# Fundamental constants from Z₁₂ framework
N_MODES = N**3  # 1728 = 12³ modes in Moiré supercell
N_HE = 108  # He-perturbation sector modes
MU_PROTON = N_MODES + N_HE  # 1836 = proton-to-electron mass ratio
ALPHA_S = 4 * np.pi / N_HE  # Strong coupling: 4π/108 ≈ 0.1164
THETA_MAGIC = 1.1  # Magic angle in degrees
THETA_4 = (4 / 12) * THETA_MAGIC  # Non-coprime angle ≈ 0.367°
THETA_5 = (5 / 12) * THETA_MAGIC  # Coprime angle ≈ 0.458°


if __name__ == "__main__":
    print("Z₁₂ Mode Classification")
    print("=" * 50)
    print(f"N = {N}, N³ = {N_MODES}, N_He = {N_HE}")
    print(f"Coprime set: {sorted(coprime_set())}")
    print(f"Non-coprime set: {sorted(non_coprime_set())}")
    print(f"He-projection set: {sorted(he_projection_set())}")
    print()

    print("Quality factors Q(k):")
    for k in range(N):
        Q = quality_factor(k)
        cls = mode_class(k)
        print(f"  k={k:2d}: Q={Q:.3f}  ({cls})")
    print()

    print("Element classification:")
    elements = [
        ("Be", 4), ("Zr", 40), ("Pd", 46), ("W", 74),
        ("C", 6), ("D/T", 1), ("B", 5), ("Al", 13),
    ]
    for name, Z in elements:
        info = element_class(Z)
        print(f"  {name:4s} (Z={Z:2d}): k̃={info['k_tilde']:2d}, "
              f"{info['class']:14s}, {info['filter_role']}")
