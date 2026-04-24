"""
Dual pincer mechanism for Coulomb barrier reduction.

The Z₁₂ inverse filter creates two simultaneous effects:
  Arm 1: α_eff = α × (1 − s_H)           → Coulomb barrier reduction
  Arm 2: α_s / α_eff = 16 / (1 − s_H)    → Nuclear force dominance

Ignition temperature scales as T_ign ∝ (1 − s_H)².

Reference: Hägglund 2026, doi:10.5281/zenodo.19069294
"""

import numpy as np

# Physical constants
ALPHA = 1 / 137.036  # Fine-structure constant
ALPHA_S = 4 * np.pi / 108  # Strong coupling from P₁₂ framework
T_IGN_STANDARD = 150.0  # Standard D-T ignition temperature (MK)
RATIO_STANDARD = ALPHA_S / ALPHA  # ≈ 16


def alpha_eff(s_H: float) -> float:
    """Effective electromagnetic coupling after Z₁₂ screening.

    α_eff = α × (1 − s_H)

    Args:
        s_H: Hydrogen-basis screening fraction [0, 1)

    Returns:
        Effective fine-structure constant
    """
    if s_H < 0 or s_H >= 1:
        raise ValueError(f"s_H must be in [0, 1), got {s_H}")
    return ALPHA * (1 - s_H)


def force_ratio(s_H: float) -> float:
    """Nuclear-to-electromagnetic force ratio under screening.

    α_s / α_eff = 16 / (1 − s_H)

    Standard value (s_H=0): 16
    At s_H=0.95: 320

    Args:
        s_H: Hydrogen-basis screening fraction

    Returns:
        Force ratio α_s / α_eff
    """
    return RATIO_STANDARD / (1 - s_H)


def ignition_temperature(s_H: float, T0: float = T_IGN_STANDARD) -> float:
    """Predicted ignition temperature under Z₁₂ screening.

    T_ign = T₀ × (1 − s_H)²

    Args:
        s_H: Hydrogen-basis screening fraction
        T0: Standard ignition temperature in MK (default: 150 MK)

    Returns:
        Predicted ignition temperature in MK
    """
    return T0 * (1 - s_H) ** 2


def coulomb_barrier(s_H: float, V0: float = 48.0) -> float:
    """Coulomb barrier height under screening.

    V_C = V₀ × (1 − s_H)

    Args:
        s_H: Screening fraction
        V0: Standard barrier height in keV (default: 48 keV for D-T at 30 fm)

    Returns:
        Effective barrier height in keV
    """
    return V0 * (1 - s_H)


def screening_fraction_multilayer(s1_eff: float, M: int) -> float:
    """Total screening fraction for M-layer composite.

    s_H(M) = 1 − (1 − s₁_eff)^M

    Args:
        s1_eff: Per-layer effective screening fraction
        M: Number of TBG layers

    Returns:
        Total screening fraction s_H
    """
    return 1 - (1 - s1_eff) ** M


def critical_layer_count(s1_eff: float, s_target: float = 0.95) -> float:
    """Critical layer count M_c for target screening fraction.

    M_c = log(1 − s_target) / log(1 − s₁_eff)

    Args:
        s1_eff: Per-layer screening fraction
        s_target: Target screening fraction (default: 0.95)

    Returns:
        Critical layer count (float)
    """
    if s1_eff <= 0 or s1_eff >= 1:
        raise ValueError(f"s1_eff must be in (0, 1), got {s1_eff}")
    return np.log(1 - s_target) / np.log(1 - s1_eff)


if __name__ == "__main__":
    print("Dual Pincer Mechanism — Key Values")
    print("=" * 60)
    print(f"α = 1/{1/ALPHA:.3f}")
    print(f"α_s = 4π/108 = {ALPHA_S:.4f}")
    print(f"Standard ratio α_s/α = {RATIO_STANDARD:.1f}")
    print(f"Standard T_ign = {T_IGN_STANDARD} MK")
    print()

    print(f"{'s_H':>6s}  {'α_eff':>10s}  {'α_s/α_eff':>10s}  "
          f"{'T_ign (MK)':>10s}  {'V_C (keV)':>10s}")
    print("-" * 55)
    for s in [0.0, 0.28, 0.50, 0.80, 0.884, 0.95]:
        a = alpha_eff(s)
        r = force_ratio(s)
        T = ignition_temperature(s)
        V = coulomb_barrier(s)
        print(f"{s:6.3f}  {a:10.6f}  {r:10.1f}  {T:10.2f}  {V:10.2f}")
