#!/usr/bin/env python3
"""
Ignition temperature scaling as function of TBG θ₄ layer count M.

Reproduces Table V from the paper: T_ign vs M for three substrate
configurations (TBG only, +Be, full optimal composite).

Output: figures/ignition_scaling.png
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np
import matplotlib.pyplot as plt
from src.dual_pincer import ignition_temperature, force_ratio
from src.composite import CompositeStack, SUBSTRATE_NEUTRAL, SUBSTRATE_BE, SUBSTRATE_FULL

# Configuration
M_range = np.arange(0, 16)
configs = [
    ("TBG θ₄ only", SUBSTRATE_NEUTRAL, "C0", "-"),
    ("+ Be wall (k̃=4)", SUBSTRATE_BE, "C1", "--"),
    ("Full optimal (Be + D/Pd)", SUBSTRATE_FULL, "C2", "-"),
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Left panel: T_ign vs M
for label, sub, color, ls in configs:
    T_vals = []
    for M in M_range:
        stack = CompositeStack(int(M), substrate_score=sub)
        T_vals.append(stack.T_ign)
    ax1.semilogy(M_range, T_vals, label=label, color=color, linestyle=ls, linewidth=2)

ax1.axhline(y=15, color="orange", linestyle=":", linewidth=1.5, label="Solar core (15 MK)")
ax1.axhline(y=150, color="red", linestyle=":", linewidth=1.5, label="Standard D-T (150 MK)")
ax1.set_xlabel("Number of TBG θ₄ layers M", fontsize=12)
ax1.set_ylabel("Predicted ignition temperature (MK)", fontsize=12)
ax1.set_title("Ignition Temperature Scaling", fontsize=13, fontweight="bold")
ax1.legend(fontsize=9)
ax1.set_xlim(0, 15)
ax1.set_ylim(0.001, 300)
ax1.grid(True, alpha=0.3)

# Right panel: α_s / α_eff ratio vs M
for label, sub, color, ls in configs:
    ratio_vals = []
    for M in M_range:
        stack = CompositeStack(int(M), substrate_score=sub)
        ratio_vals.append(stack.ratio)
    ax2.semilogy(M_range, ratio_vals, label=label, color=color, linestyle=ls, linewidth=2)

ax2.axhline(y=16, color="grey", linestyle=":", linewidth=1, label="Standard ratio (16×)")
ax2.set_xlabel("Number of TBG θ₄ layers M", fontsize=12)
ax2.set_ylabel("α_s / α_eff", fontsize=12)
ax2.set_title("Nuclear/EM Force Ratio", fontsize=13, fontweight="bold")
ax2.legend(fontsize=9)
ax2.set_xlim(0, 15)
ax2.grid(True, alpha=0.3)

plt.tight_layout()

# Save
os.makedirs(os.path.join(os.path.dirname(__file__), "..", "figures"), exist_ok=True)
outpath = os.path.join(os.path.dirname(__file__), "..", "figures", "ignition_scaling.png")
plt.savefig(outpath, dpi=150, bbox_inches="tight")
print(f"Saved: {outpath}")

# Also print table
print()
print("Table V — Predicted ignition temperatures")
print(f"{'M':>3s}  {'s_H(TBG)':>8s}  {'T(TBG)':>10s}  {'T(+Be)':>10s}  "
      f"{'T(full)':>10s}  {'α_s/α_eff':>10s}")
print("-" * 60)
for M in [0, 1, 3, 5, 7, 14]:
    stacks = {
        "tbg": CompositeStack(M, substrate_score=SUBSTRATE_NEUTRAL),
        "be": CompositeStack(M, substrate_score=SUBSTRATE_BE),
        "full": CompositeStack(M, substrate_score=SUBSTRATE_FULL),
    }
    print(f"{M:3d}  {stacks['tbg'].s_H:8.3f}  {stacks['tbg'].T_ign:8.2f} MK  "
          f"{stacks['be'].T_ign:8.2f} MK  {stacks['full'].T_ign:8.2f} MK  "
          f"{stacks['full'].ratio:8.0f}×")

plt.show()
