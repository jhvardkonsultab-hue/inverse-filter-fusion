"""
Multi-layer composite screening model.

The optimal composite combines three Z₁₂ inverse filter contributions:
  1. Structural layer (Be, k̃=4): s₁_elem = 0.20
  2. Geometric filter (TBG θ₄): s₁_geom = 0.28 per layer
  3. Fuel lattice (D/Pd x=0.667): s₁_elem = 0.50

Reference: Hägglund 2026
"""

import numpy as np
from .dual_pincer import (
    screening_fraction_multilayer,
    ignition_temperature,
    force_ratio,
    critical_layer_count,
)


# Per-layer screening contributions
S1_GEOM_TBG = 0.28  # Geometric: TBG θ₄ per layer (neutral substrate)
S1_ELEM_BE = 0.20  # Elemental: Be (k̃=4, He-projection)
S1_ELEM_DPD = 0.50  # Elemental: D/Pd x=0.667 (k̃=8, He-projection)

# Substrate inverse scores
SUBSTRATE_NEUTRAL = 0.0
SUBSTRATE_BE = S1_ELEM_BE
SUBSTRATE_FULL = S1_ELEM_BE + S1_ELEM_DPD  # Be + D/Pd = 0.70

# TBG layer thickness
TBG_BILAYER_THICKNESS_NM = 0.7  # nm per twisted bilayer pair


class CompositeStack:
    """Multi-layer composite for Z₁₂ inverse filter."""

    def __init__(
        self,
        M: int,
        s1_geom: float = S1_GEOM_TBG,
        substrate_score: float = SUBSTRATE_FULL,
    ):
        """
        Args:
            M: Number of TBG bilayer pairs
            s1_geom: Geometric screening per TBG layer
            substrate_score: Elemental substrate contribution to s₁_eff
        """
        self.M = M
        self.s1_geom = s1_geom
        self.substrate_score = substrate_score
        self.s1_eff = s1_geom + substrate_score / max(M, 1)

    @property
    def s_H(self) -> float:
        """Total screening fraction."""
        # Geometric contribution accumulates per layer;
        # substrate is a one-time elemental shift
        s_geom = screening_fraction_multilayer(self.s1_geom, self.M)
        s_total = 1 - (1 - s_geom) * (1 - self.substrate_score)
        return min(s_total, 0.999)

    @property
    def T_ign(self) -> float:
        """Predicted ignition temperature in MK."""
        return ignition_temperature(self.s_H)

    @property
    def ratio(self) -> float:
        """α_s / α_eff ratio."""
        return force_ratio(self.s_H)

    @property
    def thickness_nm(self) -> float:
        """Total TBG thickness in nm."""
        return self.M * TBG_BILAYER_THICKNESS_NM

    def summary(self) -> str:
        return (
            f"M={self.M} layers ({self.thickness_nm:.1f} nm): "
            f"s_H={self.s_H:.3f}, T_ign={self.T_ign:.2f} MK, "
            f"α_s/α_eff={self.ratio:.0f}×"
        )


def scan_configurations(M_values=None):
    """Compute ignition parameters for three substrate configurations."""
    if M_values is None:
        M_values = [0, 1, 3, 5, 7, 14]

    results = []
    for M in M_values:
        configs = {
            "TBG only": CompositeStack(M, substrate_score=SUBSTRATE_NEUTRAL),
            "+Be": CompositeStack(M, substrate_score=SUBSTRATE_BE),
            "Full optimal": CompositeStack(M, substrate_score=SUBSTRATE_FULL),
        }
        row = {"M": M}
        for name, stack in configs.items():
            row[f"s_H_{name}"] = stack.s_H
            row[f"T_ign_{name}"] = stack.T_ign
            row[f"ratio_{name}"] = stack.ratio
        row["thickness_nm"] = M * TBG_BILAYER_THICKNESS_NM
        results.append(row)
    return results


if __name__ == "__main__":
    print("Composite Stack Analysis")
    print("=" * 70)

    for M in [0, 1, 3, 5, 7, 14]:
        stack = CompositeStack(M)
        print(stack.summary())

    print()
    print(f"Critical layer count (neutral): "
          f"{critical_layer_count(S1_GEOM_TBG):.1f}")
    print(f"Critical layer count (full):    "
          f"{critical_layer_count(S1_GEOM_TBG + SUBSTRATE_FULL / 6):.1f}")
